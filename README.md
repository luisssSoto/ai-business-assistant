# AI Business Assistant

An AI assistant for companies. Employees upload documents
and ask questions. The AI answers with citations.

## What it is:
A FastAPI backend for an AI business assistant, companies CRUD on a SQLAlchemy database

## Goals
- Upload and search company documents
- Answer questions with citations
- Create support tickets with AI tools
- Measure answer quality with evaluations

## Tech stack
Python, FastAPI, SQLAlchemy, SQLite, pytest
(planned: PostgreSQL, React, TypeScript, Docker)

## Status
Day 20 of 60. Backend complete: FastAPI companies CRUD on a
SQLAlchemy database, 13 automated tests passing.
Next: AI features (Days 21–30).

## How to run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Then open http://127.0.0.1:8000/docs

## How to test
```bash
pytest -v
```
13 tests

## The endpoints
- `GET /companies` — list companies, optional industry and min_employees filters
- `GET /companies/{name}` — one company
- `POST /companies` — create a company
- `PATCH /companies/{name}` — update a company
- `DELETE /companies/{name}` — delete a company