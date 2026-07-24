# Backend

FastAPI application for the RoomWise AI interior design agent.

## Setup

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

- API: `http://localhost:8000`
- Interactive docs: `http://localhost:8000/docs`

## Structure

```
app/
├── main.py          # FastAPI app entry point
├── config.py        # Settings & environment
├── routers/         # API route handlers
├── models/          # Data models
└── services/        # Business logic & AI agent
```
