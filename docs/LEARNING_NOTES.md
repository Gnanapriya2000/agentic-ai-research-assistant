# Learning Notes

## Phase 0: Engineering Foundation

### Concept

Engineering foundation establishes a reproducible environment before agent and model complexity.

### Why It Matters

Tests and implementation results must be reproducible, and repository state must clearly distinguish implemented behavior from planned behavior.

### What We Verified

- Python 3.11.18 is available.
- The project can run in an isolated Python 3.11 environment.
- The initial health endpoint is tested successfully.
- Development dependencies are declared in `pyproject.toml`.

### Common Interview Questions

- Why is separation of configuration, application code and infrastructure important?
- Why should mock providers and deterministic tests come before paid provider integrations?
- Why are health endpoints insufficient for production readiness?

### Practical Exercises

1. Run the test suite in a fresh virtual environment.
2. Add an unrelated endpoint test only after identifying the expected contract.
3. Explain the difference between an API health check and a provider readiness check.

## Phase 1: LLM Application Foundation

### Concept

An LLM provider abstraction separates application contracts from a vendor SDK. The API receives a validated chat request and returns a validated chat response regardless of provider.

### Why It Matters

It prevents FastAPI routes and future agent code from depending directly on OpenAI. Mock mode provides deterministic tests without API costs.

### How It Works

1. `ChatRequest` validates the message and model parameters.
2. Settings select `mock` or `openai`.
3. The provider implementation calls the selected backend.
4. Usage is normalized into a Pydantic response.
5. Provider and upstream errors become explicit HTTP errors.

### Alternatives

- Direct SDK calls are simpler initially but increase vendor coupling.
- LangChain is useful as abstractions grow, but it is not required for the first provider boundary.
- OpenAI may be replaced by another chat-completions-compatible provider without changing route contracts.

### Verified Behavior

- Mock chat succeeds under the default configuration.
- Empty messages return HTTP 422.
- Missing OpenAI credentials return a configuration error.
- Unknown provider names are rejected.
