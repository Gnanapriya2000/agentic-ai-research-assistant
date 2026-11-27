# ADR 0002: Provider-Independent Chat Boundary

## Status

Accepted.

## Context

Phase 1 requires chat functionality without creating an immediate dependency on LangChain or a paid provider.

## Decision

- Define Pydantic chat request and response contracts.
- Use a protocol-style provider interface.
- Provide a deterministic mock provider.
- Provide an OpenAI-compatible HTTP provider.
- Configure provider selection through environment variables.
- Normalize token usage and estimated cost in the response.

## Consequences

- Routes and future services can depend on `chat()` without OpenAI types.
- Tests do not require credentials or network access.
- Cost metadata depends on provider-returned usage or explicit defaults.
- More provider-specific features require a later provider contract extension.
