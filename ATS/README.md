
# Applicant Tracking System (ATS)

A REST API for managing job openings, candidate profiles, job applications, and application stages. The system uses PostgreSQL for persistent storage and semantic embeddings to find candidates whose profiles are relevant to a job description.

## Features

- Create, retrieve, update, filter, and delete job openings.
- Register candidates with their contact information, summaries, and skills.
- Submit applications to open jobs.
- Prevent duplicate applications and applications to closed jobs.
- Manage application stages with validation of permitted transitions.
- Persist application data using PostgreSQL and SQLAlchemy.
- Manage database schema changes using Alembic migrations.
- Generate candidate and job embeddings locally using Sentence Transformers.
- Find semantically matching candidates using pgvector cosine distance.
- Return consistent JSON error responses.
- Validate API requests using Pydantic.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Programming language |
| FastAPI | REST API framework |
| Pydantic | Request and response validation |
| SQLAlchemy 2.x | ORM and database access |
| PostgreSQL | Persistent relational database |
| psycopg 3 | PostgreSQL driver |
| Alembic | Database migrations |
| pgvector | Vector storage and similarity search |
| Sentence Transformers | Local text embedding generation |
| Pytest | Automated testing |
| Ruff | Linting and formatting |
| Mypy | Static type checking |
| uv | Dependency and environment management |

The embedding model used is `sentence-transformers/all-MiniLM-L6-v2`. It generates 384-dimensional embeddings and runs locally without requiring an external embedding API key.

## Project Structure

```text
ATS/
├── app/
│   ├── routes/
│   │   ├── applications.py
│   │   ├── candidates.py
│   │   └── jobs.py
│   ├── services/
│   │   ├── application_service.py
│   │   ├── candidate_service.py
│   │   ├── embedding_service.py
│   │   └── job_service.py
│   ├── database.py
│   ├── db_models.py
│   ├── main.py
│   └── models.py
├── migrations/
│   ├── versions/
│   └── env.py
├── tests/
│   ├── conftest.py
│   ├── test_applications.py
│   ├── test_candidates.py
│   ├── test_error_format.py
│   ├── test_jobs.py
│   └── test_services.py
├── docs/
│   └── api.md
└── README.md
```

## Setup

### 1. Install dependencies

From the repository root:

```bash
uv sync
```

### 2. Configure environment variables

Create a `.env` file in the repository root:

```env
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/ats_dev
```

Replace the connection details with those of your local PostgreSQL instance.

The application loads `DATABASE_URL` using Pydantic Settings.

### 3. Prepare PostgreSQL

Ensure PostgreSQL is running and that the development database exists.

The database must support the pgvector extension. The migration creates the extension and the required database schema.

For a fresh development database, apply the migrations:

```bash
uv run alembic upgrade head
```

To inspect the current migration revision:

```bash
uv run alembic current
```

To inspect available migrations:

```bash
uv run alembic history
```

**Database safety:** Use a dedicated development database such as `ats_dev`. Do not run development migrations against an existing database containing unrelated or older ATS data.

### 4. Run the API

```bash
uv run uvicorn ATS.app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## Database and Migrations

The application uses SQLAlchemy models and a PostgreSQL database.

- SQLAlchemy models define jobs, candidates, skills, applications, and their relationships.
- A database session is provided to API routes through the `get_db` dependency.
- Alembic manages schema changes through versioned migration scripts.
- Database constraints enforce important data-integrity rules, including unique job-candidate applications.
- PostgreSQL stores job and candidate embeddings using the `vector(384)` type.

To apply all migrations:

```bash
uv run alembic upgrade head
```

To downgrade one migration:

```bash
uv run alembic downgrade -1
```

## Semantic Candidate Matching

The system generates embeddings for job and candidate information using:

```text
sentence-transformers/all-MiniLM-L6-v2
```

Each embedding contains 384 floating-point values.

The model is loaded once and reused. Embeddings are generated when job or candidate profiles are created, and job embeddings are regenerated when relevant job information is updated.

Candidate matching uses pgvector's cosine distance operator to rank candidates by similarity to a job.

Endpoint:

```http
GET /jobs/{job_id}/matches?limit=5
```

The response includes candidate information and a `similarity_score`.

The default result limit is 5. The accepted range is 1–100.

## Testing

Tests use a separate PostgreSQL database named `ats_test`.

The default test database URL is:

```text
postgresql+psycopg://postgres:postgres@localhost:5432/ats_test
```

You can override it using `TEST_DATABASE_URL`.

Before running tests, ensure the test database exists and has been migrated to the current schema. The test fixture includes a safety check to prevent tests from running against a database other than `ats_test`.

Run the test suite:

```bash
uv run pytest
```

The test setup uses database transactions and savepoints so that changes made by individual tests are rolled back.

Embedding generation is mocked in tests where appropriate, avoiding repeated model inference.

## Code Quality Checks

Run the following commands from the repository root:

```bash
uv run ruff check ATS/
uv run ruff format --check ATS/
uv run mypy ATS/
uv run pytest
```

### Semantic Matching Observations

The matching endpoint was tested against three jobs and four candidate
profiles using the `sentence-transformers/all-MiniLM-L6-v2` model.

1. **Python Backend Developer:** Candidate Python ranked first with a
   similarity score of 0.752. Candidate Data followed at 0.506.
   This is expected because Candidate Python's profile contains closely
   related backend technologies such as Python, FastAPI, PostgreSQL,
   and SQLAlchemy.

2. **Data Engineer:** Candidate Data ranked first with a score of 0.736.
   Candidate Python ranked second at 0.521. Both profiles mention Python
   and SQL, but Candidate Data has stronger overlap with ETL, Pandas,
   and Airflow.

3. **Frontend Developer:** Candidate Frontend ranked first with a score
   of 0.737. Candidate Python ranked second at 0.465. The frontend
   candidate's React, JavaScript, HTML, and CSS experience closely
   matches the job description.

These scores represent cosine similarity between text embeddings,
not probabilities of candidate suitability. Some candidates receive
moderate scores because embeddings capture broader semantic similarities,
not just exact skill matches.


## Query Performance and N+1 Investigation

Query performance was investigated for candidate listing and application listing to identify potential N+1 query problems.

### Candidate listing

The candidate listing endpoint includes each candidate's associated skills.

Initially, lazy loading caused additional SQL queries when accessing candidate skills.

The service was optimized using SQLAlchemy eager-loading strategies:

- `selectinload()` loads candidate-skill relationships efficiently.
- `joinedload()` loads the associated skill records.

For four candidates, the query count changed as follows:

| Scenario | SELECT Queries |
|---|---:|
| Before optimization | 19 |
| After optimization | 2 |

This reduced the number of SELECT queries by approximately 89.5%.

### Application listing

Application listing was also tested with different numbers of applications.

The endpoint first checks whether the requested job exists and then retrieves its applications.

The response schema uses application fields directly and does not access the related job or candidate objects, so additional relationship queries are unnecessary.

The query count remained constant:

| Scenario | SELECT Queries |
|---|---:|
| Listing 1 application | 2 |
| Listing 5 applications | 2 |

This confirms that the number of SELECT queries does not increase as the number of applications grows.

### Conclusion

Eager loading was used where related records were needed, while unnecessary relationship loading was avoided where it was not required.

These changes help keep query counts predictable as the number of records increases.

## API Documentation

Detailed API design, endpoint descriptions, request conventions, business rules, database information, and error responses are documented in [API Documentation](docs/api.md).

Interactive API documentation is available through FastAPI Swagger UI at `/docs` when the application is running.