# ADR 0001: Incremental Agentic Architecture

## Status

Accepted.

## Context

The product roadmap is broad and includes many rapidly evolving technologies. The repository is an initial FastAPI scaffold.

## Decision

Implement capabilities incrementally:

1. Establish a provider-independent application foundation.
2. Add document and RAG capabilities.
3. Build a bounded single-agent workflow.
4. Introduce LangGraph.
5. Build specialized agents only after the workflow proves useful.
6. Add MCP and A2A only after their architectural use cases are established.

## Consequences

- The repository remains understandable during implementation.
- Expensive integrations are introduced only when needed.
- Some planned technologies are not yet installed.
- Documentation must distinguish implemented behavior from planned behavior.
