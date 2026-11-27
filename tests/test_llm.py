from fastapi.testclient import TestClient
import pytest
import asyncio

from agentic_ai_research_assistant.core.config import Settings
from agentic_ai_research_assistant.core.exceptions import LLMConfigurationError
from agentic_ai_research_assistant.llm.models import ChatRequest
from agentic_ai_research_assistant.llm.providers import MockLLMProvider
from agentic_ai_research_assistant.llm.service import chat, create_llm_provider
from agentic_ai_research_assistant.main import app, get_llm_provider, get_settings


client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_provider_caches(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("LLM_PROVIDER", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    get_settings.cache_clear()
    get_llm_provider.cache_clear()
    yield
    get_settings.cache_clear()
    get_llm_provider.cache_clear()


def test_mock_provider_returns_typed_usage() -> None:
    provider = MockLLMProvider()
    response = asyncio.run(
        chat(
            ChatRequest(message="Compare RAG strategies"),
            provider,
        )
    )

    assert response.provider == "mock"
    assert response.model == "deterministic-v1"
    assert response.content == "Mock response: Compare RAG strategies"
    assert response.usage.total_tokens == (
        response.usage.input_tokens + response.usage.output_tokens
    )
    assert response.usage.estimated_cost_usd == 0.0


def test_chat_endpoint_uses_mock_provider_by_default() -> None:
    response = client.post(
        "/chat",
        json={"message": "Explain embeddings", "temperature": 0.1},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["provider"] == "mock"
    assert body["content"] == "Mock response: Explain embeddings"
    assert body["usage"]["total_tokens"] >= 1


def test_chat_endpoint_rejects_empty_message() -> None:
    response = client.post("/chat", json={"message": ""})

    assert response.status_code == 422


def test_openai_provider_requires_api_key() -> None:
    settings = Settings(
        llm_provider="openai",
        openai_api_key=None,
        openai_model="gpt-4o-mini",
        openai_base_url="https://api.openai.com/v1",
    )

    with pytest.raises(LLMConfigurationError):
        create_llm_provider(settings)


def test_provider_selection_rejects_unknown_value(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "unsupported")
    get_settings.cache_clear()

    with pytest.raises(ValueError):
        Settings.from_env()
