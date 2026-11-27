# Technology Stack

## Implemented

| Technology | Status | Purpose |
|---|---|---|
| Python 3.11+ | Implemented | Runtime and package compatibility |
| FastAPI | Implemented | HTTP API and OpenAPI |
| Pydantic | Dependency present | Request and response validation |
| pytest | Implemented | Unit testing |

## Planned

| Technology | When It Is Needed | Purpose |
|---|---|---|
| LangChain | Phase 1 | Provider abstraction and prompt/tool integration |
| LangGraph | After a bounded single agent works | Stateful orchestration and checkpointing |
| Sentence Transformers | RAG foundation | Local embeddings |
| Chroma | RAG foundation | Initial local vector index |
| PostgreSQL | Durable state and production | Research sessions and audit records |
| MCP SDK | MCP phase | Standardized tool and resource integration |
| A2A SDK | Interoperability phase | Independent agent communication |
| OpenTelemetry | Observability phase | Tracing and metrics |
| Docker | Production phase | Reproducible deployment |

Technology is introduced only when the preceding architectural prerequisite exists.
