"""LLM provider implementations behind a shared interface."""

from typing import Protocol

import httpx

from agentic_ai_research_assistant.core.exceptions import (
    LLMConfigurationError,
    LLMProviderError,
)
from agentic_ai_research_assistant.llm.models import TokenUsage
from agentic_ai_research_assistant.llm.prompts import build_messages


class LLMProvider(Protocol):
    name: str
    model: str

    async def generate(
        self,
        message: str,
        system_prompt: str | None,
        temperature: float,
        max_tokens: int,
    ) -> tuple[str, TokenUsage]:
        """Generate a chat completion and normalized usage metadata."""


class MockLLMProvider:
    name = "mock"
    model = "deterministic-v1"

    async def generate(
        self,
        message: str,
        system_prompt: str | None,
        temperature: float,
        max_tokens: int,
    ) -> tuple[str, TokenUsage]:
        del system_prompt, temperature, max_tokens
        content = f"Mock response: {message}"
        input_tokens = max(1, len(message) // 4)
        output_tokens = max(1, len(content) // 4)
        usage = TokenUsage(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
            estimated_cost_usd=0.0,
        )
        return content, usage


class OpenAICompatibleProvider:
    name = "openai"

    def __init__(
        self,
        api_key: str,
        model: str,
        base_url: str,
        timeout_seconds: float = 30.0,
        input_cost_per_million: float = 0.15,
        output_cost_per_million: float = 0.60,
    ) -> None:
        self.api_key = api_key
        self.model = model
        self.base_url = base_url
        self.timeout_seconds = timeout_seconds
        self.input_cost_per_million = input_cost_per_million
        self.output_cost_per_million = output_cost_per_million

    async def generate(
        self,
        message: str,
        system_prompt: str | None,
        temperature: float,
        max_tokens: int,
    ) -> tuple[str, TokenUsage]:
        if not self.api_key:
            raise LLMConfigurationError(
                "OPENAI_API_KEY is required when LLM_PROVIDER=openai"
            )

        payload = {
            "model": self.model,
            "messages": build_messages(message, system_prompt),
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        try:
            async with httpx.AsyncClient(
                timeout=self.timeout_seconds,
                follow_redirects=False,
            ) as client:
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers=headers,
                    json=payload,
                )
        except httpx.TimeoutException as exc:
            raise LLMProviderError("The LLM provider timed out") from exc
        except httpx.RequestError as exc:
            raise LLMProviderError("Could not connect to the LLM provider") from exc

        if response.status_code >= 400:
            raise LLMProviderError(
                f"The LLM provider returned HTTP {response.status_code}"
            )

        try:
            data = response.json()
            content = data["choices"][0]["message"]["content"]
            usage_data = data.get("usage", {})
            input_tokens = int(usage_data.get("prompt_tokens", 0))
            output_tokens = int(usage_data.get("completion_tokens", 0))
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise LLMProviderError(
                "The LLM provider returned an invalid response"
            ) from exc

        total_tokens = int(usage_data.get("total_tokens", input_tokens + output_tokens))
        estimated_cost = (
            input_tokens * self.input_cost_per_million
            + output_tokens * self.output_cost_per_million
        ) / 1_000_000
        usage = TokenUsage(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=total_tokens,
            estimated_cost_usd=round(estimated_cost, 8),
        )
        return content, usage
