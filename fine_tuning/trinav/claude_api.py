"""Anthropic Messages API helpers for baseline and CoT inference."""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path
from typing import Any

CLAUDE_MODEL_ID = "claude-sonnet-5-5"


def is_claude_model(model_id: str) -> bool:
    return model_id.startswith("claude-")


def create_anthropic_client():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise RuntimeError(
            "ANTHROPIC_API_KEY is not set. Export your Anthropic API key in the shell."
        )
    try:
        from anthropic import Anthropic
    except ImportError as error:
        raise RuntimeError(
            "The Anthropic SDK is missing. Install requirements-chameleon.txt."
        ) from error
    return Anthropic()


def save_run_metadata(
    output_dir: Path, model_id: str, effort: str, max_tokens: int
) -> None:
    metadata = {
        "provider": "anthropic",
        "model": model_id,
        "effort": effort,
        "max_tokens": max_tokens,
        "temperature": "omitted; API default",
        "anthropic_sdk_version": version("anthropic"),
        "started_at": datetime.now(timezone.utc).isoformat(),
    }
    path = output_dir / "run_metadata.json"
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary.replace(path)


def call_claude(
    client: Any,
    model_id: str,
    messages: list[dict[str, str]],
    max_tokens: int,
    effort: str,
) -> tuple[str, str]:
    system_messages = [message for message in messages if message["role"] == "system"]
    user_messages = [message for message in messages if message["role"] == "user"]
    if (
        len(system_messages) > 1
        or len(user_messages) != 1
        or len(system_messages) + len(user_messages) != len(messages)
    ):
        raise ValueError("Claude runs require at most one system and exactly one user message")

    api_messages = [
        {"role": "user", "content": user_messages[0]["content"]}
    ]
    request: dict[str, Any] = {
        "model": model_id,
        "max_tokens": max_tokens,
        "messages": api_messages,
        "output_config": {"effort": effort},
    }
    if system_messages:
        request["system"] = system_messages[0]["content"]

    prompt_payload = {
        key: request[key]
        for key in ("system", "messages")
        if key in request
    }
    rendered_prompt = json.dumps(prompt_payload, ensure_ascii=False, indent=2)

    response = client.messages.create(**request)
    text = "\n".join(
        block.text
        for block in response.content
        if getattr(block, "type", None) == "text"
    )
    if not text:
        raise RuntimeError("Claude API response contained no text output")
    return rendered_prompt, text
