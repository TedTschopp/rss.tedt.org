"""Provider-specific defaults; explicit per-task model overrides take precedence."""

from typing import Any


OPENAI_CHAT_MODEL = "openai/gpt-6-luna"
GITHUB_CHAT_MODEL = "openai/gpt-4.1-mini"


def chat_model(config: dict[str, Any], key: str) -> str:
    override = str(config.get(key) or "").strip()
    if override:
        return override
    provider = str(config.get("llm_provider") or "github_models").strip().lower().replace("-", "_")
    return OPENAI_CHAT_MODEL if provider in {"openai", "openai_api", "openai_wif"} else GITHUB_CHAT_MODEL
