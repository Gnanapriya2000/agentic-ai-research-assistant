"""Application service for provider-independent chat operations."""

from agentic_ai_research_assistant.core.config import Settings
from agentic_ai_research_assistant.core.exceptions import LLMConfigurationError
from agentic_ai_research_assistant.llm.models import ChatRequest, ChatResponse
from agentic_ai_research_assistant.llm.providers import (
    LLMProvider,
    MockLLMProvider,
    OpenAICompatibleProvider,
)


def create_llm_provider(settings: Settings) -> LLMProvider:
    if settings.llm_provider == "mock":
        return MockLLMProvider()
    if settings.llm_provider == "openai":
        if not settings.openai_api_key:
            raise LLMConfigurationError(
                "OPENAI_API_KEY is required when LLM_PROVIDER=openai"
            )
        return OpenAICompatibleProvider(
            api_key=settings.openai_api_key,
            model=settings.openai_model,
            base_url=settings.openai_base_url,
        )
    raise LLMConfigurationError(
        f"Unsupported LLM provider: {settings.llm_provider}"
    )


async def chat(
    request: ChatRequest,
    provider: LLMProvider,
) -> ChatResponse:
    content, usage = await provider.generate(
        message=request.message,
        system_prompt=request.system_prompt,
        temperature=request.temperature,
        max_tokens=request.max_tokens,
    )
    return ChatResponse(
        content=content,
        provider=provider.name,
        model=provider.model,
        usage=usage,
    )
