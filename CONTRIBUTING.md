# Contributing

## Development Setup

Use Python 3.11 or newer:

```bash
python3.11 -m venv .venv311
source .venv311/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

## Working Rules

- Use feature branches and conventional commit messages.
- Keep changes type-safe and focused.
- Add or update tests for behavior changes.
- Update directly related documentation.
- Never commit `.env`, credentials or private data.
- Implement only the next approved milestone.
- Record verified results; do not claim untested behavior is complete.
