# Trinav Fine-Tuning Data

This folder prepares LEET-Arg fine-tuning data in the per-statement rationale
format used by Jun's experiment. Each assistant target contains the rationale
summary, reasoning, and a `CORRECT` or `INCORRECT` verdict for every statement.
The answer-choice list is removed from the model input.

The source is
`benchmarks/LEET_Arg_Questions_cleaned_and_rationale_by_statement.json`.
The 16 final-test questions, three diagram questions without per-statement
rationales, and inconsistent question `2025_16` are excluded before splitting.

The current source has 94 questions, while Jun's run used the earlier 93-question
snapshot. The only added ID is `2021_13`; it has complete rationales now, but is
excluded here to reproduce Jun's cohort and exact split. The split therefore
contains the same 58 training and 15 validation question IDs as Jun's seed-42
split. The extra snapshot exclusion is recorded in `data/split.json`.

Regenerate the data from the repository root or this directory:

```bash
python3 fine_tuning/trinav/prepare_data.py
```

The script writes `data/train.jsonl`, `data/valid.jsonl`, and `data/split.json`.
The ID-only validation and test manifests are also written under `data/`; no
test examples are included in the training or validation JSONL. Keep the test
set untouched when comparing checkpoints and select checkpoints using
validation results.

## Chameleon LEET-Arg Workflow

Run this workflow on your Chameleon Tesla P100 (compute capability 6.0), not
in the local WSL environment. It uses NF4 4-bit base-model weights and LoRA
adapters. The commands below use the original `Qwen/Qwen3-4B` weights, quantized to NF4
at load time. This replaces Jun's earlier MLX-format
`mlx-community/Llama-3.2-3B-Instruct-4bit` checkpoint, which cannot be loaded
by this Transformers/bitsandbytes CUDA workflow.

Authenticate with Hugging Face before starting if the environment or model
requires it. The model is downloaded by Transformers when a run starts; no
model weights need to be copied to the VM.

Skip any setup, upload, or data-preparation step below if its environment or
output files are already available. Do not overwrite an existing split or
trained adapter unless you intend to regenerate it.

### Set up the Chameleon VM

From `analysis-framework/fine_tuning/chameleon` on your local machine, upload
the Trinav folder. Replace the key and IP with your own:

```bash
ssh -i fine_tuning/karimm_lease1.pem cc@129.114.26.200 'mkdir -p ~/xai'
scp -i fine_tuning/karimm_lease1.pem -r fine_tuning/trinav/ cc@129.114.26.200:~/xai/
```

Log in, create the environment, and install the pinned dependencies:

```bash
ssh -i fine_tuning/karimm_lease1.pem cc@129.114.26.200
cd ~/xai/trinav
nvidia-smi
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-chameleon.txt
python - <<'PY'
import torch
print("PyTorch:", torch.__version__, "CUDA runtime:", torch.version.cuda)
print("GPU:", torch.cuda.get_device_name(0))
print("Compute capability:", torch.cuda.get_device_capability(0))
print("Supported architectures:", torch.cuda.get_arch_list())
assert torch.cuda.is_available(), "CUDA is unavailable"
assert torch.cuda.get_device_capability(0) == (6, 0), "Expected a Tesla P100"
assert "sm_60" in torch.cuda.get_arch_list(), "PyTorch build lacks P100 support"
PY
hf auth login
```

The runners need their source and baseline files on the VM. The LEET-Arg
adapter test also needs its final-test ID list. From the repository root on
your local machine, copy them once (skip this if the files are already on the VM):

```bash
ssh -i fine_tuning/karimm_lease1.pem cc@129.114.26.200 \
	'mkdir -p ~/xai/trinav/benchmarks'
scp -i fine_tuning/karimm_lease1.pem \
	benchmarks/LEET_Arg_Questions_cleaned_and_rationale_by_statement.json \
	benchmarks/LEET_Arg_Questions_cleaned_and_rationale_by_statement_baseline.json \
	benchmarks/MBE-exam-questions_distilled_dataset_cleaned.json \
	benchmarks/MBE-exam-questions_distilled_dataset_cleaned_baseline.json \
	benchmarks/LegalBench_legal_reasoning_causality_cleaned.json \
	benchmarks/LegalBench_legal_reasoning_causality_cleaned_baseline.json \
	benchmarks/LegalBench_privacy_policy_entailment_cleaned.json \
	benchmarks/LegalBench_privacy_policy_entailment_cleaned_baseline.json \
	cc@129.114.26.200:~/xai/trinav/benchmarks/
```

### 1. Baseline and CoT testing

Baseline inputs use JSON arrays stored in `benchmarks/`. Each baseline and CoT
prompt is a template populated from the corresponding JSON record at runtime.
LEET-Arg passes the `question` field, including retained answer choices for the
eight documented exceptions. MBE passes the `question` field and all four
answer options. LegalBench passes the policy or passage text and, for privacy
entailment, its statement. Inference does not load gold answers for scoring.
Each run saves the fully rendered prompt and raw model response for each
question to `results.json`, keyed by question ID with only `prompt` and
`response` fields. It also writes one `<question-id>.md` file per question
containing those same two values. Hugging Face runs save the rendered
chat-template input; Claude API runs save the exact system/user message payload
as JSON and save effort, output-token limit, SDK version, and start time in
`run_metadata.json`. The terminal shows only a concise progress line with the
question number and ID, not the prompt or response.
No answers are parsed or scored.
The Markdown sections are `Exact prompt received by the model` and
`Model response`. This applies to both baseline and CoT runs for LEET-Arg,
MBE, and LegalBench.
Existing reports are not updated automatically; rerun with `--overwrite` (or
use a new `--run-name`) to regenerate them with the current format.

Base-model baseline and CoT runs process every row in the supplied input file
in file order. They do not read `split.json`, filter on split labels, or require
`--all-data`. The `--split` argument is only used for adapter evaluation.

Built-in baseline and CoT prompt templates include a `{question}` placeholder.
The runner fills it from the `question` field in the JSON file. Use
`--prompt path/to/prompt.md` for a custom prompt template; built-in baseline
and CoT prompts already include the answer format:

```bash
python run_hf_questions.py \
	--input benchmarks/LEET_Arg_Questions_cleaned_and_rationale_by_statement_baseline.json \
	--prompt-type baseline \
	--model Qwen/Qwen3-4B \
	--run-name qwen3-base \
	--output-root testing/baseline/huggingface
```

For a CoT run, replace `--prompt-type baseline` with `--prompt-type cot`, output dir to cot, and change the run name to qwen3-cot to put the results in a separate directory.
The matching full prompt template is loaded and populated automatically. The
available types are `baseline` and `cot`; use `--prompt path/to/file.md` for a
custom prompt template. `--prompt` and `--prompt-type` cannot be used together.
For Qwen3, add `--disable-thinking` to either command to turn off the model's
thinking mode via its chat template. Thinking remains enabled by default.

The runner fills the prompt template with the `question` field from each input
record. For final-test adapter runs, use `--adapter-path`, `--split`, and
optionally `--test-ids`; those runs retain the training/validation overlap
guard.
Existing `results.json` files are not resumed; use a new `--run-name` or pass
`--overwrite` to replace one. Do not use final-test outputs to choose training
steps or adapters; use validation loss for those decisions.

#### Claude Sonnet 5.5 API runs

The three runners also support Anthropic's Messages API for
`claude-sonnet-5-5`. This is API inference: it does not load model weights or
use a GPU. The Anthropic SDK is included in `requirements-chameleon.txt`.
If this is an existing VM, install the SDK in its active environment and copy
`claude_api.py` with the updated runners:

```bash
python -m pip install "anthropic>=0.84,<1"
```

Set the key in the shell that will run the commands; this prompts without
echoing the key or putting it in shell history:

```bash
read -s -p "Anthropic API key: " ANTHROPIC_API_KEY
export ANTHROPIC_API_KEY
printf '\n'
```

Run commands from `~/xai/trinav` (or this directory in a local checkout):

```bash
python run_hf_questions.py \
	--input benchmarks/LEET_Arg_Questions_cleaned_and_rationale_by_statement_baseline.json \
	--prompt-type baseline \
	--model claude-sonnet-5-5 \
	--effort high \
	--max-tokens 8192 \
	--run-name claude-sonnet-5-5-baseline \
	--output-root testing/baseline/huggingface

python run_hf_mbe.py \
	--input benchmarks/MBE-exam-questions_distilled_dataset_cleaned_baseline.json \
	--prompt-type baseline \
	--model claude-sonnet-5-5 \
	--effort high \
	--max-tokens 8192 \
	--run-name claude-sonnet-5-5-baseline \
	--output-root testing/baseline/huggingface/mbe

python run_hf_legalbench.py \
	--task legal_reasoning_causality \
	--prompt-type baseline \
	--model claude-sonnet-5-5 \
	--effort high \
	--max-tokens 8192 \
	--run-name claude-sonnet-5-5-baseline \
	--output-root testing/baseline/huggingface/legalbench

python run_hf_legalbench.py \
	--task privacy_policy_entailment \
	--prompt-type baseline \
	--model claude-sonnet-5-5 \
	--effort high \
	--max-tokens 8192 \
	--run-name claude-sonnet-5-5-baseline \
	--output-root testing/baseline/huggingface/legalbench
```

For CoT, change `--prompt-type baseline` to `--prompt-type cot`, use a distinct
`--run-name`, and write under `testing/cot/huggingface` (and its `mbe` or
`legalbench` subdirectory as appropriate). `--effort` accepts `low`, `medium`,
`high`, `xhigh`, or `max`; it defaults to `high`. The runners do not set a
temperature. `--max-tokens` limits the full API output, including any thinking
tokens, so increase it if responses are truncated. API runs require
`ANTHROPIC_API_KEY` and do not support adapters, `--multi-gpu`, or
`--disable-thinking`. They process every row in the input file just like
base-model Hugging Face runs.

### 2. Fine-tuning

Train for 60 steps, evaluating and saving every 15 steps. Validation loss is
used during training to select the best checkpoint. The final adapter is saved
to `adapters_chameleon/`.

```bash
python train_chameleon.py \
	--model Qwen/Qwen3-4B \
	--train-data data/train.jsonl \
	--valid-data data/valid.jsonl \
	--split data/split.json \
	--output-dir adapters_chameleon \
	--max-steps 60 \
	--checkpoint-steps 15 \
	--learning-rate 1e-4 \
	--max-seq-length 4096
```

The trainer uses batch size 1, LoRA rank 8, and a constant learning rate. If an
example exceeds the sequence length, it stops with that example's ID rather
than truncating the rationale. After training completes, `trainer_state.json`
is saved under the output directory. To plot the metrics for the command above
on Chameleon:

```bash
python plot_training_metrics.py \
	--trainer-state adapters_chameleon/trainer_state.json
```

To inspect generated validation responses from the trained adapter:

```bash
python evaluate_chameleon.py \
	--adapter-path adapters_chameleon \
	--out testing/validation/adapters_chameleon.json
```

This prints and saves only the rendered model input and response for each
validation question. It does not parse answers or calculate accuracy; the
trainer's validation loss remains available for checkpoint selection.

For Phi-4-mini, substitute `microsoft/Phi-4-mini-instruct` for the model ID and
use `adapters_phi4` as the output directory. The trainer detects Phi-4's fused
projection layers automatically.

### 3. Upload the adapter to Hugging Face

The training output is a PEFT adapter, not a standalone model. Upload its
configuration and weights; the base model is loaded separately at inference.
Keep the Hugging Face repo private unless you intend to publish it. From the
VM, replace `YOUR_HF_USERNAME` with your account or organization:

```bash
hf auth login
python - <<'PY'
from pathlib import Path
from huggingface_hub import HfApi

adapter_dir = Path("adapters_chameleon")
repo_id = "YOUR_HF_USERNAME/leetarg-qwen3-lora"
config = adapter_dir / "adapter_config.json"
weights = next((adapter_dir / name for name in (
    "adapter_model.safetensors", "adapter_model.bin"
) if (adapter_dir / name).is_file()), None)

if not config.is_file() or weights is None:
    raise SystemExit(f"Adapter config/weights not found in {adapter_dir}")

api = HfApi()
api.create_repo(repo_id=repo_id, repo_type="model", private=True, exist_ok=True)
for path in (config, weights):
    api.upload_file(
        path_or_fileobj=str(path),
        path_in_repo=path.name,
        repo_id=repo_id,
        repo_type="model",
    )
print(f"Uploaded adapter to https://huggingface.co/{repo_id}")
PY
```

Preserve the adapter locally and copy it off the VM before the lease ends.

### 4. Test using the uploaded adapter

Run the same test IDs with the same base model and prompt format. You need
Hugging Face access to both the gated base model and the adapter repository.
Replace the adapter placeholder with the repo ID used during upload:

```bash
python run_hf_questions.py \
	--input data/LEET_Arg_Questions_cleaned_and_rationale_by_statement.json \
	--test-ids data/LEET_Arg_Questions_Test_Set.json \
	--split data/split.json \
	--model Qwen/Qwen3-4B \
	--adapter-path YOUR_HF_USERNAME/leetarg-qwen3-lora \
	--run-name qwen3-adapter-hf \
	--output-root testing/baseline/huggingface
```

Each run is saved under
`testing/baseline/huggingface/<run-name>/results.json`. Each question entry
contains the exact rendered model input and decoded response. Compare the
baseline and adapter prompts and responses.

#### Troubleshooting CUDA errors

The P100 requires a PyTorch build that includes `sm_60`. The requirements file
pins `torch==2.14.1+cu126`; after installation, confirm the architecture check
in the setup step passes. If a previous environment has a different Torch
version, rerun the `python -m pip install -r requirements-chameleon.txt`
command from setup. If PyTorch reports `sm_60` support but bitsandbytes still
fails, capture the error along with the GPU name, `torch.__version__`,
`torch.version.cuda`, and bitsandbytes version.

#### Troubleshooting chat-template errors

If `tokenizer.apply_chat_template` reports that Jinja2 must be at least 3.1.6,
upgrade it in the active environment:

```bash
python -m pip install -U "jinja2>=3.1.6,<4"
```

Jinja2 is also pinned in `requirements-chameleon.txt` for new installations.

#### Troubleshooting SentencePiece tokenizer errors

Some models, including SaulLM, need SentencePiece and Protocol Buffers to
convert their tokenizer. Install both in the active environment if tokenizer
loading reports either library missing:

```bash
python -m pip install --upgrade "sentencepiece>=0.2,<1" "protobuf>=7.36.1,<8"
```

Both are included in `requirements-chameleon.txt` for new installations.

## MBE Dataset

The MBE split is kept separate under `fine_tuning/trinav/mbe/data/`. It uses
`benchmarks/MBE-exam-questions_distilled_dataset_cleaned.json` (1,280
questions), reserves 30 questions for testing, and splits the remaining 1,250
at the same approximate 58:15 train/validation ratio as LEET-Arg. With seed 42,
the result is 993 training and 257 validation questions. Allocation is
stratified by legal domain.

Each train/validation line is a chat example: the user message contains the
question and four choices, and the assistant target contains the answer letter
and the source IRAC explanation. Test lines contain only system/user messages,
with no evaluation metadata or answer key.

Regenerate the split from the repository root (SKIP IF THIS EXISTS!):

```bash
python fine_tuning/trinav/mbe/prepare_mbe_data.py
```

The script writes `train.jsonl`, `valid.jsonl`, `test.jsonl`, `split.json`, and
ID lists under `fine_tuning/trinav/mbe/data/`. The same trainer can fine-tune on
the MBE chat data by pointing it at the MBE train, validation, and split files:

```bash
python fine_tuning/trinav/train_chameleon.py \
	--model Qwen/Qwen3-4B \
	--train-data fine_tuning/trinav/mbe/data/train.jsonl \
	--valid-data fine_tuning/trinav/mbe/data/valid.jsonl \
	--split fine_tuning/trinav/mbe/data/split.json \
	--output-dir fine_tuning/trinav/mbe/adapters_qwen3 \
	--max-steps 180 \
	--checkpoint-steps 20 \
	--learning-rate 1e-4 \
	--max-seq-length 4096
```

To train on Chameleon, copy the `mbe/` folder to the VM as well as the shared
trainer scripts. Use paths relative to `~/xai/trinav`, for example `mbe/data/`
and `mbe/adapters_qwen3/`. Keep `test.jsonl` out of training and validation.

### Run the MBE workflow on Chameleon

The commands below assume the Chameleon VM, `.venv`, and Hugging Face access
were set up as described above. From the repository root on your local machine,
copy the MBE data, evaluator, shared trainer files, and source benchmark to the
VM. Replace the key and IP with your own (SKIP IF DONE DURING SETUP):

```bash
ssh -i fine_tuning/karimm_lease1.pem cc@129.114.26.200 \
	'mkdir -p ~/xai/trinav/benchmarks'
scp -i fine_tuning/karimm_lease1.pem -r fine_tuning/trinav/mbe \
	cc@129.114.26.200:~/xai/trinav/
scp -i fine_tuning/karimm_lease1.pem \
	fine_tuning/trinav/run_hf_mbe.py \
	fine_tuning/trinav/prompt_selector.py \
	fine_tuning/trinav/mbe-baseline-prompt.md \
	fine_tuning/trinav/mbe-cot-prompt.md \
	fine_tuning/trinav/claude_api.py \
	fine_tuning/trinav/chameleon_utils.py \
	fine_tuning/trinav/train_chameleon.py \
	cc@129.114.26.200:~/xai/trinav/
scp -i fine_tuning/karimm_lease1.pem \
	benchmarks/MBE-exam-questions_distilled_dataset_cleaned.json \
	benchmarks/MBE-exam-questions_distilled_dataset_cleaned_baseline.json \
	cc@129.114.26.200:~/xai/trinav/benchmarks/
```

Log in to the VM, activate the environment, and prepare the split:

```bash
ssh -i fine_tuning/karimm_lease1.pem cc@129.114.26.200
cd ~/xai/trinav
source .venv/bin/activate
python mbe/prepare_mbe_data.py \
	--source benchmarks/MBE-exam-questions_distilled_dataset_cleaned.json \
	--out mbe/data
```

Run the base model on the full MBE dataset before fine-tuning. The baseline input at
`benchmarks/MBE-exam-questions_distilled_dataset_cleaned_baseline.json` contains
the question and four options but no correct answer or rationale. The source
benchmark is not read for scoring. Built-in prompt templates populate the
question and option placeholders from each baseline record.

```bash
python run_hf_mbe.py \
	--input benchmarks/MBE-exam-questions_distilled_dataset_cleaned_baseline.json \
	--prompt-type baseline \
	--model Qwen/Qwen3-4B \
	--run-name mbe-qwen3-base \
	--output-root testing/baseline/huggingface/mbe
```

Choose the MBE prompt with `--prompt-type baseline` or `--prompt-type cot`, output dir to cot, and choose a separate run name to add the results in a different directory. The
runner loads the corresponding full prompt template and fills in the
question and option placeholders automatically. Use `--prompt path/to/file.md`
for a custom prompt template; do not pass both prompt options. An explicit
`--format-hint` reinforces answer-format instructions; use the
same prompt type and hint settings when comparing runs. For example, replace
`--prompt-type baseline` with `--prompt-type cot` for an MBE CoT run.
For Qwen3, add `--disable-thinking` to either run to disable thinking through
the tokenizer chat template; it is enabled by default.
Base-model baseline and CoT runs process every row in the supplied input file
in file order, without reading `split.json` or checking train/test labels. The
split is used only for adapter test runs.

Fine-tune on the training data, using validation loss to select the adapter:

```bash
python train_chameleon.py \
	--model Qwen/Qwen3-4B \
	--train-data mbe/data/train.jsonl \
	--valid-data mbe/data/valid.jsonl \
	--split mbe/data/split.json \
	--output-dir mbe/adapters_qwen3 \
	--max-steps 60 \
	--checkpoint-steps 15 \
	--learning-rate 1e-4 \
	--max-seq-length 4096
```

Upload the resulting PEFT adapter to Hugging Face. This uploads the adapter
configuration and weights; the base model is still loaded separately during
evaluation. Replace `YOUR_HF_USERNAME` with your account or organization:

```bash
hf auth login
python - <<'PY'
from pathlib import Path
from huggingface_hub import HfApi

adapter_dir = Path("mbe/adapters_qwen3")
repo_id = "YOUR_HF_USERNAME/mbe-qwen3-lora"
config = adapter_dir / "adapter_config.json"
weights = next((adapter_dir / name for name in (
    "adapter_model.safetensors", "adapter_model.bin"
) if (adapter_dir / name).is_file()), None)

if not config.is_file() or weights is None:
    raise SystemExit(f"Adapter config/weights not found in {adapter_dir}")

api = HfApi()
api.create_repo(repo_id=repo_id, repo_type="model", private=True, exist_ok=True)
for path in (config, weights):
    api.upload_file(
        path_or_fileobj=str(path),
        path_in_repo=path.name,
        repo_id=repo_id,
        repo_type="model",
    )
print(f"Uploaded adapter to https://huggingface.co/{repo_id}")
PY
```

Evaluate the uploaded adapter on the same held-out test questions. You need
Hugging Face access to both the gated base model and the adapter repository:

```bash
python run_hf_mbe.py \
	--input mbe/data/test.jsonl \
	--split mbe/data/split.json \
	--model Qwen/Qwen3-4B \
	--adapter-path YOUR_HF_USERNAME/mbe-qwen3-lora \
	--run-name mbe-qwen3-adapter-hf \
	--output-root testing/baseline/huggingface/mbe
```

Each run saves `results.json` and one `<question-id>.md` file per question
under `testing/baseline/huggingface/mbe/<run-name>/`. The JSON is keyed by
question ID and stores only the rendered prompt and response. The runner checks
that test IDs match `split.json` and refuses training or validation questions.
Use validation loss to choose training settings; do not use held-out test
outputs for checkpoint selection.

## LegalBench Baseline, CoT, and Fine-Tuning

The LegalBench workflow supports `legal_reasoning_causality` and
`privacy_policy_entailment`. Base-model baseline and CoT runs process every row
in the supplied input file's order, ignoring the `original_split` field.
Fine-tuned adapter runs continue to use only official test rows. The runner
saves the rendered input and raw model response without printing per-question
output, parsing labels, or calculating accuracy. `--prompt-type cot` selects
the structured reasoning prompt.

The cleaned and baseline JSON files should be copied to
`~/xai/trinav/benchmarks/` as described in setup above. If you already copied
them, skip that step. If you are updating an existing VM with this workflow,
also copy the new scripts and prompt files:

The LegalBench runner and preparation script locate the `benchmarks/` folder
either in the repository checkout or directly under `~/xai/trinav/` on the VM.

```bash
scp -i fine_tuning/karimm_lease1.pem \
	fine_tuning/trinav/run_hf_legalbench.py \
	fine_tuning/trinav/claude_api.py \
	fine_tuning/trinav/prepare_legalbench_data.py \
	fine_tuning/trinav/chameleon_utils.py \
	fine_tuning/trinav/prompt_selector.py \
	fine_tuning/trinav/legalbench-causality-baseline-prompt.md \
	fine_tuning/trinav/legalbench-causality-cot-prompt.md \
	fine_tuning/trinav/legalbench-privacy-baseline-prompt.md \
	fine_tuning/trinav/legalbench-privacy-cot-prompt.md \
	cc@129.114.26.200:~/xai/trinav/
```

Run baseline and CoT inference on every row in the input file, in file order.
Training/test split labels are ignored. These runs record prompts and
responses only and do not calculate metrics. Use distinct run names so the
results are saved separately. For Qwen3, add `--disable-thinking` to any
command to disable thinking via its tokenizer chat template; thinking is
enabled by default.

```bash
python run_hf_legalbench.py \
	--task legal_reasoning_causality \
	--prompt-type baseline \
	--model Qwen/Qwen3-4B \
	--run-name causality-qwen3-baseline \
	--output-root testing/baseline/huggingface/legalbench

python run_hf_legalbench.py \
	--task legal_reasoning_causality \
	--prompt-type cot \
	--model Qwen/Qwen3-4B \
	--run-name causality-qwen3-cot \
	--output-root testing/cot/huggingface/legalbench

python run_hf_legalbench.py \
	--task privacy_policy_entailment \
	--prompt-type baseline \
	--model Qwen/Qwen3-4B \
	--run-name privacy-qwen3-baseline \
	--output-root testing/baseline/huggingface/legalbench

python run_hf_legalbench.py \
	--task privacy_policy_entailment \
	--prompt-type cot \
	--model Qwen/Qwen3-4B \
	--run-name privacy-qwen3-cot \
	--output-root testing/cot/huggingface/legalbench
```

Prompt/response pairs for every input row are saved under
`testing/baseline/huggingface/legalbench/<task>/<run-name>/results.json`, with
one `<question-id>.md` file beside it for each question. Add `--limit N` with
a separate `--run-name` for a smoke test before running all rows.

### Prepare and fine-tune on LegalBench

LegalBench has only four official training examples for causality and eight for
privacy-policy entailment. The preparation script reserves one example from
each answer class for validation, using only the official training rows. This
leaves two causality and six privacy-policy examples for training; the official
test rows are not used in training or validation. The dataset has no gold
rationales, so the fine-tuning targets contain only the final answer label.
Treat results from these very small fine-tuning sets as exploratory.

Prepare each task once; skip a preparation command if its generated files
already exist and you intend to reuse that split:

```bash
python prepare_legalbench_data.py --task legal_reasoning_causality
python prepare_legalbench_data.py --task privacy_policy_entailment
```

Train separate adapters for each task:

```bash
python train_chameleon.py \
	--model Qwen/Qwen3-4B \
	--train-data legalbench/data/legal_reasoning_causality/train.jsonl \
	--valid-data legalbench/data/legal_reasoning_causality/valid.jsonl \
	--split legalbench/data/legal_reasoning_causality/split.json \
	--output-dir legalbench/adapters_causality \
	--max-steps 20 \
	--checkpoint-steps 5 \
	--learning-rate 1e-4 \
	--max-seq-length 4096

python train_chameleon.py \
	--model Qwen/Qwen3-4B \
	--train-data legalbench/data/privacy_policy_entailment/train.jsonl \
	--valid-data legalbench/data/privacy_policy_entailment/valid.jsonl \
	--split legalbench/data/privacy_policy_entailment/split.json \
	--output-dir legalbench/adapters_privacy \
	--max-steps 20 \
	--checkpoint-steps 5 \
	--learning-rate 1e-4 \
	--max-seq-length 4096
```

Inspect adapter responses on the official test rows, using the same prompt
type as the corresponding base-model run. The optional `--few-shot` flag adds
official training examples to each test prompt:

```bash
python run_hf_legalbench.py \
	--task legal_reasoning_causality \
	--prompt-type baseline \
	--model Qwen/Qwen3-4B \
	--adapter-path legalbench/adapters_causality \
	--run-name causality-qwen3-finetuned

python run_hf_legalbench.py \
	--task privacy_policy_entailment \
	--prompt-type baseline \
	--model Qwen/Qwen3-4B \
	--adapter-path legalbench/adapters_privacy \
	--run-name privacy-qwen3-finetuned
```

The adapter runner uses only the official test rows. Outputs are for
prompt/response inspection only, not checkpoint selection.

### Using Multiple GPUs for Inference

The three inference runners use one GPU by default. If the quantized model
weights and inference memory do not fit on one GPU, add `--multi-gpu` to
automatically dispatch model layers across the GPUs visible to the process:

```bash
CUDA_VISIBLE_DEVICES=2,3 python run_hf_questions.py \
	--input benchmarks/LEET_Arg_Questions_cleaned_and_rationale_by_statement_baseline.json \
	--prompt-type baseline \
	--model Qwen/Qwen3-4B \
	--multi-gpu \
	--run-name qwen3-multi-gpu
```

The same `--multi-gpu` option is available in `run_hf_mbe.py` and
`run_hf_legalbench.py`. `device_map="auto"` places layers across available
devices; Transformers and PyTorch honor `CUDA_VISIBLE_DEVICES`, so only the
listed GPUs are used, in the order listed. For example, `CUDA_VISIBLE_DEVICES=2,3`
makes physical GPUs 2 and 3 visible to the process as devices 0 and 1.
Without `CUDA_VISIBLE_DEVICES`, all GPUs available to the process may be used.
When updating a VM, copy `chameleon_utils.py` along with the runners; it defines
the shared loader that accepts `multi_gpu`.
For `--multi-gpu`, the loader limits automatic model placement to 95% of each
visible GPU's reported VRAM. On an 80-GiB GPU this is about 76 GiB, leaving
headroom for runtime allocations. This is a placement budget for loading the
model, not a hard cap on all CUDA allocations; activations and the generation
cache can still cause out-of-memory errors.
If a model checkpoint already declares a Hugging Face quantization format, the
loader preserves that configuration instead of overriding it with NF4.
DeepSeek-V4 checkpoints do not include a Jinja chat template, so the shared
loader formats prompts using DeepSeek's published message encoding. Thinking
mode is enabled by default; pass `--disable-thinking` to use chat mode instead.
The model still needs enough combined memory for its weights, activations, and
generation cache; sharding does not guarantee that every out-of-memory
condition can be avoided. This option applies to inference only, not
fine-tuning.

For SaulLM-54B on Tesla P100, the loader explicitly uses NF4 4-bit weights
with float16 compute (P100 does not support native bfloat16). It enables the
generation KV cache and prints `model.hf_device_map` after a successful
multi-GPU load so you can confirm placement. Set `CUDA_VISIBLE_DEVICES` to the
physical GPUs you intend to use; for example, `CUDA_VISIBLE_DEVICES=0,1,3`
exposes those three GPUs as process-local devices 0, 1, and 2.
SaulLM's tokenizer does not provide a chat template, so the shared loader
supplies its Mistral-style single-turn `[INST] ... [/INST]` format when none is
present. Copy the updated `chameleon_utils.py` to the VM before running SaulLM.

Multi-GPU `device_map="auto"` is primarily a way to fit a large model, not a
promise of faster generation. Transformers dispatches successive layers to
their assigned GPUs; autoregressive token generation still proceeds
sequentially and incurs cross-device transfers. It is normal for utilization
to be uneven in a snapshot, and throughput may be limited by the slowest P100
or the most heavily loaded shard. Reduce `--max-tokens` for shorter outputs;
that can reduce CoT runtime, but changes the output budget.

To run independent jobs in parallel instead, assign each process a separate
GPU with `CUDA_VISIBLE_DEVICES` and omit `--multi-gpu`, avoiding contention:

```bash
# Terminal 1
CUDA_VISIBLE_DEVICES=0 python run_hf_questions.py <arguments>

# Terminal 2
CUDA_VISIBLE_DEVICES=1 python run_hf_mbe.py <arguments>