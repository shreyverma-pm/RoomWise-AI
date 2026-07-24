# RoomWise AI – AI Interior Design Agent

## Overview

RoomWise AI is an AI-powered Interior Design Agent built as part of the Interior Company Associate Product Manager assessment.

The agent understands a user's room requirements, searches a furniture catalog, recommends products within budget, validates layout feasibility, and explains every recommendation in natural language.

The project combines deterministic business logic (catalog search, budget validation, and layout checks) with an LLM for understanding user intent and generating personalized design recommendations.

---

## Features

- AI-powered room design recommendations
- Furniture catalog search using SQLite
- Budget-aware product selection
- Spatial fit validation
- Natural language explanations for recommendations
- FastAPI backend with React frontend
- Evaluation harness with test cases and results

---

## Tech Stack

| Layer | Technology |
|--------|------------|
| Frontend | React, Vite, Tailwind CSS |
| Backend | Python, FastAPI |
| Database | SQLite |
| AI | OpenAI API |

---

## Project Structure

```
RoomWise-AI/
├── backend/
├── frontend/
├── database/
├── docs/
│   └── decision_log.md
├── evals/
│   ├── test_cases.md
│   └── results.md
└── README.md
```

---

## Prerequisites

- Python 3.11+
- Node.js 18+
- OpenAI API Key

---

## Environment Variables

Create a `.env` file inside the `backend` folder:

```env
OPENAI_API_KEY=YOUR_OPENAI_API_KEY
```

---

## Backend Setup

```bash
cd backend

python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload --port 8000
```

Backend:

```
http://localhost:8000
```

API Docs:

```
http://localhost:8000/docs
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend:

```
http://localhost:5173
```

---

## Evaluation

Evaluation artifacts are available in the `evals` folder:

- `test_cases.md`
- `results.md`

These demonstrate how the agent was tested against representative user scenarios.

---

## Decision Log

Product decisions, trade-offs, assumptions, and future improvements are documented in:

```
docs/decision_log.md
```

---

## Known Limitations

- Uses a sample furniture catalog.
- Spatial validation is rule-based rather than true 3D layout planning.
- Requires a valid OpenAI API key.
- Recommendations depend on the available catalog.
