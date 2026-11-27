"""FastAPI application entry point."""

from fastapi import FastAPI

app = FastAPI(
    title="Agentic AI Research Assistant",
    version="0.1.0",
    description="An API for an agentic AI research assistant.",
)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    """Report that the API is running."""
    return {"status": "ok"}
