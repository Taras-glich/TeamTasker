# TeamTasker

Base project for a FastAPI application with PostgreSQL, SQLAlchemy, and Alembic.

## Setup

```bash
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
alembic upgrade head
uvicorn app.main:app --reload
```

## Project layout

```text
app/
├── api/
├── auth/
├── core/
├── db/
├── models/
├── repositories/
├── schemas/
├── services/
└── main.py
```
