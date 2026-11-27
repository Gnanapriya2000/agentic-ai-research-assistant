"""Prompt templates for LLM requests."""


DEFAULT_SYSTEM_PROMPT = (
    "You are a careful research assistant. Answer directly, identify uncertainty, "
    "and do not invent sources or citations."
)


def build_messages(
    message: str,
    system_prompt: str | None = None,
) -> list[dict[str, str]]:
    """Build a standard system-and-user message sequence."""
    return [
        {"role": "system", "content": system_prompt or DEFAULT_SYSTEM_PROMPT},
        {"role": "user", "content": message},
    ]
