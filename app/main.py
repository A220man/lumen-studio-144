"""FastAPI application for lumen-studio-144."""

from fastapi import FastAPI

app = FastAPI(
    title="lumen-studio-144",
    description="AI/ML developer tools",
    version="0.1.0",
)


@app.get("/api/health", tags=["api"])
async def health() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "ok", "version": "0.1.0"}


@app.get("/api/info", tags=["api"])
async def info() -> dict[str, str]:
    """Product info endpoint."""
    return {
        "name": "lumen-studio-144",
        "description": "AI/ML developer tools",
    }
