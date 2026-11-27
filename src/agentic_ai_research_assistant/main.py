"""FastAPI application entry point."""

from functools import lru_cache

from fastapi import FastAPI, HTTPException

from agentic_ai_research_assistant.core.config import Settings
from agentic_ai_research_assistant.core.exceptions import (
    LLMConfigurationError,
    LLMProviderError,
)
from agentic_ai_research_assistant.llm.models import ChatRequest, ChatResponse
from agentic_ai_research_assistant.llm.providers import LLMProvider
from agentic_ai_research_assistant.llm.service import chat, create_llm_provider

app = FastAPI(
    title="Agentic AI Research Assistant",
    version="0.1.0",
    description="An API for an agentic AI research assistant.",
)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    """Report that the API is running."""
    return {"status": "ok"}


@lru_cache
def get_settings() -> Settings:
    return Settings.from_env()


@lru_cache
def get_llm_provider() -> LLMProvider:
    try:
        return create_llm_provider(get_settings())
    except (LLMConfigurationError, ValueError) as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@app.post("/chat", response_model=ChatResponse, tags=["llm"])
async def chat_completion(request: ChatRequest) -> ChatResponse:
    """Generate a chat completion through the configured LLM provider."""
    try:
        return await chat(request, get_llm_provider())
    except LLMConfigurationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except LLMProviderError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
