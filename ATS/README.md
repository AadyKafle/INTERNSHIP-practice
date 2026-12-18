# Applicant Tracking System (ATS) API

A RESTful Applicant Tracking System API built with **Python**, **FastAPI**, and **Pydantic**.

The API supports job management, candidate registration, job applications, and application-stage tracking.

## Features

- Create, retrieve, update, and delete jobs.
- Register candidates and retrieve candidate details.
- Submit applications for open jobs.
- Prevent duplicate applications.
- Track application stages: `applied`, `screening`, `interview`, `offer`, `hired`, and `rejected`.
- Enforce business rules for application-stage transitions.
- Return consistent JSON error responses.
- Generate interactive API documentation using OpenAPI.

## Tech Stack

- Python 3.13+
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- Ruff
- Mypy

## Project Structure

```text
ATS/
├── app/
│   ├── routes/
│   ├── services/
│   ├── models.py
│   ├── storage.py
│   └── main.py
├── tests/
├── docs/
│   └── api.md
└── README.md
```

## Setup

Run these commands from the repository root:

```bash
uv sync
```

## Run the API

```bash
uv run uvicorn ATS.app.main:app --reload
```

The API will be available at:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Run Tests

```bash
uv run pytest
```

## Code Quality Checks

Run Ruff:

```bash
uv run ruff check ATS/
```

Check formatting:

```bash
uv run ruff format --check ATS/
```

Run Mypy:

```bash
uv run mypy ATS/
```

## Storage

This project currently uses in-memory dictionaries for storing jobs, candidates, and applications.

**Important:** All stored data is temporary and will be lost when the API process stops or restarts. A database can be integrated in a future iteration.

## API Documentation

For endpoint details, request and response examples, status codes, and business rules, see [`docs/api.md`](docs/api.md).