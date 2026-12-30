# Simple Python API

A small REST API built with [FastAPI](https://fastapi.tiangolo.com/).

## Endpoints

- `GET /` — welcome message and useful links.
- `GET /health` — health check.

Interactive API documentation is available at `/docs` when the app is running.

## Run locally

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

2. Activate it:

   Windows PowerShell:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies and start the API:

   ```bash
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```

4. Visit http://127.0.0.1:8000 and http://127.0.0.1:8000/docs.

## Run tests

```bash
pytest -q
```

## Deploy

The included `render.yaml` is a Render Blueprint configuration. In Render, create a new Blueprint deployment and select this GitHub repository.
