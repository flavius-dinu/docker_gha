from fastapi import FastAPI

app = FastAPI(title="docker-gha")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
