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
