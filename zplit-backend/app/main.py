from fastapi import FastAPI

app = FastAPI(title="Zplit API", version="0.1.0")


@app.get("/health")
async def health() -> dict[str, str]:
    """Liveness check — confirms the API process is up and serving."""
    return {"status": "ok"}
