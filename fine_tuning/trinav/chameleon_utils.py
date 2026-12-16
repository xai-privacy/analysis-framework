"""Shared Colab/CUDA helpers for Trinav LEET-Arg experiments."""

from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAUL_MODEL_ID = "Equall/SaulLM-54B-Instruct"
SAUL_CHAT_TEMPLATE = (
    "{%- if messages[0]['role'] == 'system' -%}"
    "{{ bos_token }}[INST] {{ messages[0]['content'] }}\n\n"
    "{{ messages[1]['content'] }} [/INST]"
    "{%- else -%}"
    "{{ bos_token }}[INST] {{ messages[0]['content'] }} [/INST]"
    "{%- endif -%}"
)


def find_repo_root(start: Path = HERE) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / "benchmarks").is_dir():
            return candidate
    return HERE


REPO = find_repo_root()
DATA_DIR = HERE / "data"

def read_jsonl(path: Path):
    rows = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_number}: invalid JSON: {exc}") from exc
    return rows


def read_json_or_jsonl(path: Path):
    if path.suffix == ".jsonl":
        return read_jsonl(path)
    if path.suffix != ".json":
        raise ValueError(f"Expected a .json or .jsonl file: {path}")
    with path.open("r", encoding="utf-8") as handle:
        rows = json.load(handle)
    if not isinstance(rows, list):
        raise ValueError(f"Expected a JSON array in {path}")
    return rows


def render_prompt(template: str, values: dict[str, str]) -> str:
    try:
        rendered = template.format_map(values)
    except KeyError as error:
        raise ValueError(f"Missing prompt value for placeholder {{{error.args[0]}}}") from error
    return rendered


def prepare_chat_inputs(
    tokenizer,
    messages: list[dict[str, str]],
    model_id: str,
    device,
    *,
    disable_thinking: bool = False,
):
    if "deepseek-v4" in model_id.lower():
        parts = ["<｜begin▁of▁sentence｜>"]
        for message in messages:
            if message["role"] == "system":
                parts.append(message["content"])
            elif message["role"] == "user":
                parts.extend(("<｜User｜>", message["content"]))
            else:
                raise ValueError(
                    f"Unsupported DeepSeek-V4 message role: {message['role']}"
                )
        parts.append("<｜Assistant｜>")
        parts.append("</think>" if disable_thinking else "<think>")
        rendered_prompt = "".join(parts)
        inputs = tokenizer(rendered_prompt, return_tensors="pt")
    else:
        template_kwargs = {"enable_thinking": False} if disable_thinking else {}
        rendered_prompt = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
            **template_kwargs,
        )
        inputs = tokenizer.apply_chat_template(
            messages,
            tokenize=True,
            add_generation_prompt=True,
            return_tensors="pt",
            return_dict=True,
            **template_kwargs,
        )
    return rendered_prompt, {
        key: value.to(device) for key, value in inputs.items()
    }


def write_question_markdown(
    output_dir: Path, question_id: str, prompt: str, response: str
) -> None:
    longest_fence = max(
        (
            len(match)
            for text in (prompt, response)
            for match in re.findall(r"`+", text)
        ),
        default=2,
    )
    fence = "`" * max(3, longest_fence + 1)
    content = (
        f"# Question {question_id}\n\n"
        f"## Exact prompt received by the model\n\n{fence}text\n"
        f"{prompt}\n{fence}\n\n"
        f"## Model response\n\n{fence}text\n{response}\n{fence}\n"
    )
    temporary = output_dir / f"{question_id}.md.tmp"
    temporary.write_text(content, encoding="utf-8")
    temporary.replace(output_dir / f"{question_id}.md")


def validate_data_split(train_rows, valid_rows, split_path: Path):
    with split_path.open("r", encoding="utf-8") as handle:
        split = json.load(handle)

    train_ids = [str(row.get("id", "")) for row in train_rows]
    valid_ids = [str(row.get("id", "")) for row in valid_rows]
    if not all(train_ids) or not all(valid_ids):
        raise ValueError("Every training and validation record must have an id")
    if len(train_ids) != len(set(train_ids)) or len(valid_ids) != len(set(valid_ids)):
        raise ValueError("Duplicate IDs found in train or validation JSONL")
    if set(train_ids) != set(split.get("train", [])):
        raise ValueError("Training JSONL IDs do not match split.json")
    if set(valid_ids) != set(split.get("valid", [])):
        raise ValueError("Validation JSONL IDs do not match split.json")

    test_ids = set(map(str, split.get("test_ids", [])))
    if not test_ids:
        test_ids = {
            qid for qid, reason in split.get("excluded", {}).items()
            if reason == "final test question"
        }
    leaked = test_ids & (set(train_ids) | set(valid_ids))
    if leaked:
        raise ValueError(f"Final test questions found in train/valid data: {sorted(leaked)}")

    overlap = set(train_ids) & set(valid_ids)
    if overlap:
        raise ValueError(f"Train/validation overlap: {sorted(overlap)}")

    for row in train_rows + valid_rows:
        messages = row.get("messages")
        if not isinstance(messages, list) or [m.get("role") for m in messages] != [
            "system", "user", "assistant"
        ]:
            raise ValueError(f"{row['id']}: expected system/user/assistant messages")
        if not all(isinstance(m.get("content"), str) and m["content"].strip()
                   for m in messages):
            raise ValueError(f"{row['id']}: message content cannot be blank")

    return split


def get_lora_target_modules(model) -> list[str]:
    """Dynamically determine appropriate LoRA target linear modules based on model architecture.

    Supports:
    - Phi-3, Phi-4, Phi-4-mini (fused qkv_proj and gate_up_proj with o_proj and down_proj)
    - LLaMA, Mistral, Qwen (split attention projections q, k, v, o and MLP gate, up, down)
    - Fallback: available linear projection layers detected in the model
    """
    # Extract the short names of all parameter-bearing leaf modules
    leaf_modules = {
        name.split(".")[-1]
        for name, mod in model.named_modules()
        if hasattr(mod, "weight")
    }

    # 1. Phi-3 / Phi-4 / Phi-4-mini family (fused attention and MLP projections)
    if "qkv_proj" in leaf_modules or "gate_up_proj" in leaf_modules:
        phi_targets = [
            m for m in ["qkv_proj", "o_proj", "gate_up_proj", "down_proj"]
            if m in leaf_modules
        ]
        if phi_targets:
            return phi_targets

    # 2. LLaMA / Mistral / Qwen family (split attention and MLP projections)
    llama_targets = [
        m for m in [
            "q_proj", "k_proj", "v_proj", "o_proj",
            "gate_proj", "up_proj", "down_proj",
        ]
        if m in leaf_modules
    ]
    if llama_targets:
        return llama_targets

    # 3. Fallback: return standard projection names
    return ["q_proj", "v_proj"]


def load_cuda_model(
    model_id: str,
    adapter_path: str | None = None,
    *,
    multi_gpu: bool = False,
):
    import torch
    from transformers import (
        AutoConfig,
        AutoModelForCausalLM,
        AutoTokenizer,
        BitsAndBytesConfig,
    )

    if model_id == "mlx-community/Llama-3.2-3B-Instruct-4bit":
        raise ValueError(
            "Jun's exact checkpoint is MLX-quantized and cannot be loaded by this "
            "Transformers/bitsandbytes CUDA trainer. Use its original "
            "meta-llama/Llama-3.2-3B-Instruct checkpoint (or a local Transformers-format "
            "copy) as the compatible base; this is not the identical 4-bit checkpoint."
        )

    if not torch.cuda.is_available():
        raise RuntimeError(
            "CUDA GPU not detected. In Colab, select Runtime > Change runtime type > GPU."
        )

    tokenizer = AutoTokenizer.from_pretrained(model_id, use_fast=True)
    model_config = AutoConfig.from_pretrained(model_id)
    is_saul_model = SAUL_MODEL_ID.lower() in model_id.lower()
    if is_saul_model and not tokenizer.chat_template:
        tokenizer.chat_template = SAUL_CHAT_TEMPLATE
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    compute_dtype = (
        torch.float16
        if is_saul_model or not torch.cuda.is_bf16_supported()
        else torch.bfloat16
    )
    device_map = "auto" if multi_gpu else {"": torch.cuda.current_device()}
    load_kwargs = {"config": model_config}
    if getattr(model_config, "quantization_config", None) is None:
        load_kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=compute_dtype,
        )
    if multi_gpu:
        load_kwargs["max_memory"] = {
            gpu_index: int(
                torch.cuda.get_device_properties(gpu_index).total_memory * 0.95
            )
            for gpu_index in range(torch.cuda.device_count())
        }
    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        torch_dtype=compute_dtype,
        device_map=device_map,
        low_cpu_mem_usage=True,
        **load_kwargs,
    )
    model.config.use_cache = True
    if multi_gpu and is_saul_model:
        device_map = getattr(model, "hf_device_map", None)
        if device_map is not None:
            print(f"Model device map: {device_map}", flush=True)

    if adapter_path:
        from peft import PeftModel

        model = PeftModel.from_pretrained(model, adapter_path)

    model.config.pad_token_id = tokenizer.pad_token_id
    return model, tokenizer, compute_dtype


__all__ = [
    "DATA_DIR",
    "HERE",
    "REPO",
    "get_lora_target_modules",
    "find_repo_root",
    "load_cuda_model",
    "prepare_chat_inputs",
    "read_json_or_jsonl",
    "read_jsonl",
    "render_prompt",
    "validate_data_split",
    "write_question_markdown",
]