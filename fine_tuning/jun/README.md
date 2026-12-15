# Fine-tuning Mistral-Small-24B and SaulLM-54B with QLoRA

QLoRA fine-tuning of Mistral-Small-24B-Instruct-2501 and SaulLM-54B-Instruct on all four benchmarks, run on the Chameleon NVLink node (4 x P100). The fine-tuned test answers are in `experimental_results/fine-tuning/<benchmark>/<model>/`, and the baselines are in `experimental_results/baseline/`.

**Result:** fine-tuning changed little. Mistral improved on privacy and got worse on the other three. Saul improved slightly on LEET-Arg and MBE, stayed the same on causality, and dropped by one question on privacy.

## Setup

- **Data, training and testing:** the same as for Qwen3 below (same splits, QLoRA with r=8 and alpha 20, learning rate 1e-4 (constant), batch size 1, 3 epochs, seed 42, lowest validation loss kept, loss only on the assistant turn, greedy decoding). Neither model has a thinking mode, so there is one result file per benchmark.
- **LoRA layers:** Mistral trains the attention and MLP projections, the same as Qwen3. Saul trains only the attention projections (`q_proj`, `k_proj`, `v_proj`, `o_proj`), because its MLP is a mixture of experts with differently named layers that the shared target finder does not pick up.
- **GPUs:** Mistral used two GPUs per run, with two runs in parallel. Saul used all four GPUs. Saul ran on `transformers` 4.57.6, because version 5 does not quantize its expert layers to 4-bit. Mistral ran on 5.27.0.
- **Memory:** peak GPU memory was 16,033 MiB for Mistral (GPU 1) and 10,435 MiB for Saul (GPU 3). No run ran out of memory.
- **Training time, summed over the four runs:** 7.4 hours for Mistral and 3.0 hours for Saul.

## Scoring

The same as for Qwen3 below. `score_results.py` applies the rules:

```bash
python3 fine_tuning/jun/score_results.py mistral-small-24b-instruct-2501 saullm-54b-instruct
```

## Results

| Benchmark | Mistral fine-tuned | Mistral baseline | Saul fine-tuned | Saul baseline |
|---|---|---|---|---|
| Causality (18) | 15 | 18 | 17 | 17 |
| Privacy (32) | 31 | 26 | 29 | 30 |
| LEET-Arg (28) | 8 | 10 | 6 | 4 |
| MBE (133) | 70 | 74 | 66 | 63 |

Unparsed answers: Saul baseline LEET-Arg 4, MBE 3. None in the other columns.

Validation loss was lowest after epoch 1 on all four Mistral runs. For Saul it was lowest after epoch 1 on LEET-Arg and after epoch 2 on the other three.

**What the results show:**

- **Fine-tuning fixed Saul’s answer format.** The Saul baseline often ends with “Final Answer:” instead of “Final Answer Option”. Fine-tuned Saul used the requested line in all 211 answers. One of them (LEET-Arg 2023_02) says “None”, which isn’t one of the choices, so it counts as wrong.
- **Mistral got worse on causality.** It answered No on 19, 24 and 32, where the gold answer is Yes.
- **LEET-Arg stays low for both models**, at 4 to 10 of 28.

## Limitations

- **The test sets are small** (18 and 28 questions for causality and LEET-Arg). A difference of one or two questions is noise.
- **The checkpoint is picked by validation loss, not accuracy.**
- **Saul’s adapters cover fewer layers than Mistral’s and Qwen3’s**, so the fine-tuning conditions aren’t fully the same across models.

# Fine-tuning Qwen3-4B and Qwen3-8B with QLoRA

QLoRA fine-tuning of Qwen3-4B and Qwen3-8B on all four benchmarks, run on the Chameleon P100 node (2 x P100, one model per GPU). The fine-tuned test answers are in `experimental_results/fine-tuning/<benchmark>/<model>/`, and the baselines are in `experimental_results/baseline/`.

**Result:** fine-tuning on the explanations improved both LegalBench sets. It made LEET-Arg worse on both models, and 8B MBE worse with thinking off.

## Setup

- **Data:** the train/validation/test splits from Sebastian. LegalBench training uses his `*_cleaned_baseline_with_explanations.json` files. Training examples: causality 29, privacy 54, LEET-Arg 47, MBE 220.
- **Training:** QLoRA with r=8 and alpha 20, learning rate 1e-4 (constant), batch size 1, 3 epochs. Validation runs after every epoch, and the checkpoint with the lowest validation loss is kept. The loss covers only the assistant turn.
- **Testing:** each model is tested on the test split with thinking on and with thinking off.
- **Memory:** peak GPU memory for 8B was 16,231 MiB on GPU 0 and 12,589 MiB on GPU 1. No run ran out of memory.

## Scoring

- Take the text after `</think>`. A thinking-on answer with no `</think>` was cut off, and it counts as wrong.
- Take the last line that contains “Final Answer Option(s):” or “Final Answer:”. If the answer is on the next line, use that line. Markdown bold and angle brackets around the answer (“<B>”) are ignored.
- LEET-Arg options are sorted before comparing. For MBE, only the first letter counts.
- Answers that can’t be parsed count as wrong.
- `score_results.py` applies these rules: `python3 fine_tuning/jun/score_results.py qwen3-8b qwen3-4b`. Gold labels for LegalBench come from Sebastian’s `*_cleaned_baseline_with_explanations.json` files.

## Results

Test split, thinking on / off:

| Benchmark | 8B fine-tuned | 8B baseline | 4B fine-tuned | 4B baseline |
|---|---|---|---|---|
| Causality (18) | 17 / 17 | 17 / 16 | 18 / 18 | 16 / 16 |
| Privacy (32) | 31 / 30 | 25 / 24 | 29 / 29 | 26 / 23 |
| LEET-Arg (28) | 3 / 3 | 10 / 7 | 6 / 5 | 8 / 8 |
| MBE (133) | 60 / 58 | 61 / 71 | 69 / 63 | 38 / 63 |

Cut-off answers in the thinking-on baselines: 8B LEET-Arg 8, 8B MBE 21, 4B causality 1, 4B LEET-Arg 12, 4B MBE 54.

Validation loss was lowest after epoch 1 on LEET-Arg and MBE, and after epoch 2 on both LegalBench sets, for both models. For 8B, LEET-Arg went 1.068, 1.071, 1.186 over the three epochs, and MBE went 0.732, 0.754, 0.852.

**What the results show:**

- **LegalBench improved on both models.** 8B privacy went from 25 / 24 to 31 / 30.
- **LEET-Arg got worse on both models**, also when comparing thinking off with thinking off. With thinking off, fine-tuned 8B answers “(a), (b), (c)” for 15 of 28 questions. That is the gold answer for only 4 of the 28.
- **MBE got worse on 8B with thinking off, and better on 4B only with thinking on.** 8B dropped from 71 to 58 with thinking off and stayed about the same with thinking on (61 to 60). 4B improved with thinking on (38 to 69) and stayed the same with thinking off (63 to 63). The 4B thinking-on baseline is low partly because 54 of its 133 answers were cut off.
- **More epochs would not help.** On LEET-Arg and MBE the best validation loss was after epoch 1, and that is the checkpoint tested. The small training sets are the more likely cause.
- **The think block is empty in every fine-tuned answer.** The training prompt was built with `add_generation_prompt=True`, so the empty think block that the Qwen3 chat template adds is part of the training target. The model learns to close it right away. The explanation still comes after it, in the answer.

## Limitations

- **The test sets are small** (18 and 28 questions for causality and LEET-Arg). A difference of one or two questions is noise.
# Fine-tuning Llama 3.2 3B Instruct with expert rationales

First fine-tuning round for [issue #13](https://github.com/xai-privacy/analysis-framework/issues/13). The model is trained to give a CORRECT/INCORRECT verdict for each statement, with the expert rationale from the benchmark as its reasoning. The setup follows the [fine-tuning README](../README.md).

**Result:** fine-tuning taught the model the answer format, but it did not improve accuracy over the base model on the 15 validation questions.

## Files

Everything for this run is in `fine_tuning/jun/`, so it doesn’t overwrite other team members’ data or adapters. The shared `fine_tuning/data/train.jsonl` and `valid.jsonl` are left empty. The scripts find the repo root on their own, so they run from any folder.

| File | What it does |
|---|---|
| `leet_arg_format.py` | Shared helpers: builds the prompt for each question, derives the per-statement gold labels, builds the training answers, and reads verdicts out of model answers |
| `prepare_leet_arg.py` | Builds `data/train.jsonl`, `data/valid.jsonl` and `data/split.json` from the benchmark, with the final test questions removed |
| `evaluate_leet_arg.py` | Runs the base or a fine-tuned model on `data/valid.jsonl` and saves every answer with its scores |
| `rescore_results.py` | Re-scores saved results without running the model again, with a strict and a lenient parser |
| `data/train.jsonl`, `data/valid.jsonl` | 58 training and 15 validation questions in MLX chat format |
| `data/split.json` | The question IDs in each split, and the reason each excluded question was left out |

`fine_tuning/data/train_arg_framework_structure.jsonl` and the committed `fine_tuning/adapters/` folder are not used here. Adapters trained in this folder are kept out of the repo by `.gitignore`.

## Data

**Source:** `benchmarks/LEET_Arg_Questions_cleaned_and_rationale_by_statement.json` (93 questions).

**Excluded (20 questions):**

- the 16 final test questions in `testing/final_testing/test_set/LEET_Arg_Questions_Test_Set.json`, removed before anything else
- 2023_19, 2024_25 and 2025_21: diagram questions with no per-statement rationale to train on
- 2025_16: the choice list says ② = (b), but the rationale says only (c) is correct and that the answer is ② ([#14](https://github.com/xai-privacy/analysis-framework/issues/14))

**Split:** the remaining 73 questions are split 80/20 by question, stratified by category, with seed 42. That gives 58 training and 15 validation questions. `prepare_leet_arg.py` checks that no final test question ends up in either file.

**Input:** the passage, the question and the statements. The model never sees the ① to ⑤ options.

**Labels:** one CORRECT/INCORRECT label per statement. The dataset has no per-statement label field, so the labels are derived from the gold answer, the choice list and the question wording. For example, in 2021_02 the answer is ② and ② is “(b)”, so (b) is CORRECT and (a) and (c) are INCORRECT. For single-answer questions, each option counts as one statement. For “NOT” questions (“Which of the following is NOT a correct analysis?”), the chosen option is the INCORRECT one; this matches how `train_arg_framework_structure.jsonl` labels them. Every derived label set maps back to the gold answer, and the labels agree with the wording of the expert rationales except for 2025_16.

**Training answer:** a summary of the debate from the rationale’s preliminaries, then reasoning and a verdict for each statement:

```
Summary: Alice, Bob, and Charlie are debating whether obscene materials ...

Statement (a)
Reasoning: (a) Alice’s position is to exclude moral standards such as obscenity ...
Verdict: INCORRECT

Statement (b)
...
```

Sentences that name the final choice (“so the correct answer is ②”) are removed from the rationales, since the model never sees the choices.

The reasoning is the expert rationale text, not the Premise/Inference Rule structure in the fine-tuning README example, because the translation of the benchmark into that structure is still in progress.

**Format:** each line uses MLX’s chat format (`{"messages": [system, user, assistant]}`), not hand-written `"text"` with Llama tags. With `"text"`, MLX adds a second `<|begin_of_text|>` token, and `mlx_lm.generate` applies the chat template again on top of the hand-written one, so testing would not match training. With the chat format, MLX applies the Llama 3.2 template the same way in both.

## How to reproduce

From `fine_tuning/jun/`, with the virtual environment from the [fine-tuning README](../README.md) active:

```bash
pip install mlx-lm
python3 prepare_leet_arg.py

mlx_lm.lora \
  --model mlx-community/Llama-3.2-3B-Instruct-4bit \
  --train --data ./data --mask-prompt \
  --iters 180 --batch-size 1 --num-layers 16 --learning-rate 1e-4 \
  --steps-per-eval 20 --save-every 20 \
  --adapter-path ./adapters_leet

python3 evaluate_leet_arg.py --out results/base.json
python3 evaluate_leet_arg.py --adapter-path ./adapters_leet --out results/finetuned.json
python3 rescore_results.py results/base.json results/finetuned.json
```

`--mask-prompt` computes the loss only on the answer, not on the passage ([mlx-lm docs](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md)). Without it, about half of each training example would be the passage text. Training starts from the base model; it does not load an existing adapter.

To evaluate a saved checkpoint, copy it into its own folder:

```bash
mkdir -p adapters_leet_0000020
cp adapters_leet/adapter_config.json adapters_leet_0000020/
cp adapters_leet/0000020_adapters.safetensors adapters_leet_0000020/adapters.safetensors
python3 evaluate_leet_arg.py --adapter-path ./adapters_leet_0000020 --out results/finetuned_0000020.json
```

`evaluate_leet_arg.py` saves after every question. If it is stopped, the same command continues where it left off.

## Results

Training ran on a MacBook Pro at about 0.2 to 0.27 iterations per second, with peak memory of 10.2 GB.

| Iteration | 1 | 20 | 40 | 60 | 80 | 100 | 120 | 140 | 160 | 180 |
|---|---|---|---|---|---|---|---|---|---|---|
| Validation loss | 1.423 | **1.265** | 1.284 | 1.287 | 1.421 | 1.369 | 1.531 | 1.667 | 1.748 | 1.727 |

Training loss went from about 1.25 to 0.25. It dropped sharply between iterations 60 and 70, right after the second pass over the 58 training questions began, so from there the model was memorizing the training answers. This is why I did not go up to the fine-tuning README’s 600 iterations.

Results on the 15 validation questions (51 statements):

| Model | Parse rate | Statements | Questions |
|---|---|---|---|
| Base | 0.93 | 27/51 | 3/15 |
| Fine-tuned, iteration 20 | 0.67 | 15/51 | 1/15 |
| Fine-tuned, iteration 60 | 0.53 | 12/51 | 0/15 |
| Fine-tuned, iteration 180 | 1.00 | 26/51 | 3/15 |

- **Parse rate** is the share of questions where every statement got a verdict.
- **Statements** counts per-statement verdicts that match the gold label. A missing verdict counts as wrong.
- **Questions** maps the verdicts back to ① to ⑤ and compares with the gold answer.

For reference, always answering INCORRECT gets 30/51 statements, and always answering ① gets 8/15 questions on this split.

**What the results show:**

- **Only the format improved.** At iteration 180 the model always answers in the training format (parse rate 1.00), but its accuracy is the same as the base model’s. Both are around coin-flip on statements, and each got a different 3 questions right.
- **The fine-tuned model says CORRECT too often:** 36 of 51 verdicts, while the gold labels have 21. It often restates the statement and concludes that it is correct.
- **The earlier checkpoints are worse because they often give no verdict at all.** At iteration 60, 6 of the 7 answers with missing verdicts got stuck repeating text until they hit the token limit.
- **Lower validation loss did not mean better verdicts.** The loss covers the whole answer, about 540 tokens on average, and the verdicts are only a few of those tokens. So it measures how closely the model copies the expert wording, not whether its verdicts are right.

**Scoring the base model:** the base model often writes verdicts in its own format, for example “(a) **INCORRECT**” or “Correctness: CORRECT”. The strict parser in `evaluate_leet_arg.py` only reads the training format and scores the base model at 0/15. The base row above uses the lenient parser in `rescore_results.py`, which accepts any clear upper-case CORRECT/INCORRECT. The lenient scores match a manual read of all 15 base outputs. The fine-tuned results are the same with either parser.

## Limitations

- **15 validation questions is a small sample.** A difference of one or two questions is noise.
- **The same 15 questions were used to look at checkpoints and to report results.** The clean comparison will come from the final test set.
- **“NOT” questions are a weak spot.** The question asks for the option that is NOT correct, but the training answer gives a verdict on every option. There are 3 such questions in training and 1 in validation (2024_05).
- **The reported adapters were trained on a slightly earlier `train.jsonl`.** In that version, record 2023_25 still had a stray “<Choices> Analysis” tag in its summary. The current file has it removed; it is the only difference.

## Next steps

- When the translation of the benchmark into the Premise/Inference Rule structure is ready, retrain on it with the same split and the 16 final test questions removed. That shows whether a structured answer helps where the rationale text did not.
- Fine-tuning may still be useful for format. Frontier APIs get format compliance from constrained decoding (structured outputs). On a local model, fine-tuning could do a similar job for the extraction format the solver needs, even if it does not improve the reasoning.
