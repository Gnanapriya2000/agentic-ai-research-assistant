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

## Tests

```bash
python -m pytest
```

## Configuration

Copy `.env.example` to `.env` when adding local configuration. Keep real credentials in `.env`; it is ignored by Git.
