# Agentic AI Research Assistant

An intelligent research assistant built with Python, FastAPI, LLMs, retrieval-augmented generation, and agent orchestration.

## Requirements

- Python 3.11 or newer

## Local setup

Activate your virtual environment, then install the project and development dependencies:

```bash
python3.11 -m venv .venv311
source .venv311/bin/activate
python -m pip install -e '.[dev]'
```

Start the API from the project root:

```bash
uvicorn agentic_ai_research_assistant.main:app --reload --app-dir src
```

Check `http://127.0.0.1:8000/health` for the health response. Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

The chat endpoint defaults to deterministic mock mode:

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H 'Content-Type: application/json' \
  -d '{"message":"Explain embeddings","temperature":0.2,"max_tokens":512}'
```

Set `LLM_PROVIDER=openai` and provide `OPENAI_API_KEY` to use an OpenAI-compatible chat completions endpoint. Model and base URL are configurable with `OPENAI_MODEL` and `OPENAI_BASE_URL`.

## Tests

```bash
python -m pytest
```

## Configuration

Copy `.env.example` to `.env` when adding local configuration. Keep real credentials in `.env`; it is ignored by Git.
