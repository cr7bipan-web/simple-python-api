from fastapi import FastAPI

app = FastAPI(
    title="Simple Python API",
    description="A beginner-friendly API built with FastAPI.",
    version="1.0.0",
)


@app.get("/")
def read_root():
    return {
        "message": "Hello from your Simple Python API!",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}
