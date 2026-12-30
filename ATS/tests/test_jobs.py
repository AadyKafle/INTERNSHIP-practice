import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from ATS.app.db_models import Job
from ATS.app.main import app
from ATS.app.models import JobCreate, JobUpdate
from ATS.app.services.job_service import create_job, update_job

client = TestClient(app)


def test_create_job():
    response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "description": "Build and maintain software applications.",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )

    assert response.status_code == 201
    data = response.json()

    assert data["title"] == "Python Developer"
    assert data["department"] == "Engineering"
    assert data["description"] == "Build and maintain software applications."
    assert data["location"] == "Lalitpur"
    assert data["status"] == "open"
    assert "id" in data


def test_create_job_missing_title_returns_422():
    response = client.post(
        "/jobs/",
        json={
            "description": "Build and maintain software applications.",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )

    assert response.status_code == 422


def test_get_all_jobs():
    client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "description": "Build and maintain software applications.",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )

    response = client.get("/jobs/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["title"] == "Python Developer"


def test_get_job_by_id():
    create_response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "description": "Build and maintain software applications.",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )

    job_id = create_response.json()["id"]

    response = client.get(f"/jobs/{job_id}")

    assert response.status_code == 200
    assert response.json()["id"] == job_id


def test_get_nonexistent_job_returns_404():
    response = client.get("/jobs/00000000-0000-0000-0000-000000000000")

    assert response.status_code == 404


def test_update_job():
    create_response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "description": "Build and maintain software applications.",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )

    job_id = create_response.json()["id"]

    response = client.patch(
        f"/jobs/{job_id}",
        json={"location": "Kathmandu"},
    )

    assert response.status_code == 200
    assert response.json()["location"] == "Kathmandu"
    assert response.json()["title"] == "Python Developer"


def test_update_nonexistent_job_returns_404():
    response = client.patch(
        "/jobs/00000000-0000-0000-0000-000000000000",
        json={"location": "Kathmandu"},
    )

    assert response.status_code == 404


def test_delete_job():
    create_response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "description": "Build and maintain software applications.",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )

    job_id = create_response.json()["id"]

    response = client.delete(f"/jobs/{job_id}")

    assert response.status_code == 204

    get_response = client.get(f"/jobs/{job_id}")
    assert get_response.status_code == 404


def test_delete_nonexistent_job_returns_404():
    response = client.delete("/jobs/00000000-0000-0000-0000-000000000000")

    assert response.status_code == 404


def test_filter_jobs_by_status():
    client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "description": "Build and maintain software applications.",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )

    response = client.get("/jobs/?status_filter=open")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "open"

    closed_response = client.get("/jobs/?status_filter=closed")

    assert closed_response.status_code == 200
    assert len(closed_response.json()) == 0


def test_filter_jobs_with_invalid_status():
    response = client.get("/jobs/?status_filter=pending")

    assert response.status_code == 422


def test_cannot_delete_job_with_existing_application():
    job_response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "description": "Build and maintain software applications.",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )
    job_id = job_response.json()["id"]

    candidate_response = client.post(
        "/candidates/",
        json={
            "name": "Alex Smith",
            "email": "alex@example.com",
            "phone": "9800000000",
            "skills": ["Python"],
        },
    )
    candidate_id = candidate_response.json()["id"]

    application_response = client.post(
        f"/jobs/{job_id}/applications",
        json={"candidate_id": candidate_id},
    )

    assert application_response.status_code == 201

    delete_response = client.delete(f"/jobs/{job_id}")

    assert delete_response.status_code == 409

    get_response = client.get(f"/jobs/{job_id}")
    assert get_response.status_code == 200


def create_test_job():
    response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "description": "Build and maintain software applications.",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def test_update_job_with_empty_body_returns_422():
    job_id = create_test_job()

    response = client.patch(f"/jobs/{job_id}", json={})

    assert response.status_code == 422
    error = response.json()["error"]
    assert error["code"] == "VALIDATION_ERROR"
    assert "At least one field" in error["details"][0]["message"]


@pytest.mark.parametrize("field", ["title", "department", "location", "status"])
def test_update_job_with_null_field_returns_422(field):
    job_id = create_test_job()

    response = client.patch(f"/jobs/{job_id}", json={field: None})

    assert response.status_code == 422
    message = response.json()["error"]["details"][0]["message"]
    assert f"{field} cannot be null" in message


def test_rejected_update_changes_nothing():
    job_id = create_test_job()

    response = client.patch(
        f"/jobs/{job_id}",
        json={"location": "Kathmandu", "title": None},
    )

    assert response.status_code == 422
    job = client.get(f"/jobs/{job_id}").json()
    assert job["location"] == "Lalitpur"
    assert job["title"] == "Python Developer"


def test_create_job_persists_embedding(db_session: Session) -> None:
    job_data = JobCreate(
        title="Python Developer",
        description="Build backend applications using Python.",
        department="Engineering",
        location="Lalitpur",
    )

    created_job = create_job(db_session, job_data)

    saved_job = db_session.get(Job, created_job.id)

    assert saved_job is not None
    assert saved_job.embedding is not None
    assert len(saved_job.embedding) == 384


def test_update_job_regenerates_embedding(
    db_session: Session,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    embeddings = iter(
        [
            [0.1] * 384,
            [0.2] * 384,
        ]
    )

    def fake_generate_embedding(text: str) -> list[float]:
        return next(embeddings)

    monkeypatch.setattr(
        "ATS.app.services.job_service.generate_embedding",
        fake_generate_embedding,
    )

    job_data = JobCreate(
        title="Python Developer",
        description="Build backend applications.",
        department="Engineering",
        location="Lalitpur",
    )

    created_job = create_job(db_session, job_data)
    assert created_job.embedding is not None
    original_embedding = list(created_job.embedding)

    updated_job = update_job(
        db_session,
        created_job.id,
        JobUpdate(description="Build backend and API applications."),
    )

    assert updated_job is not None
    assert updated_job.embedding is not None
    assert updated_job.embedding != original_embedding
    assert updated_job.embedding == [0.2] * 384


def test_job_matches_rank_candidates_by_similarity(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_job_embedding(_text: str) -> list[float]:
        return [1.0] + [0.0] * 383

    def fake_candidate_embedding(text: str) -> list[float]:
        if "FastAPI" in text:
            return [1.0] + [0.0] * 383

        return [0.0, 1.0] + [0.0] * 382

    monkeypatch.setattr(
        "ATS.app.services.job_service.generate_embedding",
        fake_job_embedding,
    )
    monkeypatch.setattr(
        "ATS.app.services.candidate_service.generate_embedding",
        fake_candidate_embedding,
    )

    job_id = create_test_job()

    # Create relevant candidate
    client.post(
        "/candidates/",
        json={
            "name": "Alex Smith",
            "email": "alex@example.com",
            "phone": "9800000000",
            "summary": "Python and FastAPI backend developer.",
            "skills": ["Python", "FastAPI"],
        },
    )

    # Create unrelated candidate
    client.post(
        "/candidates/",
        json={
            "name": "Sam Wilson",
            "email": "sam@example.com",
            "phone": "9800000001",
            "summary": "Graphic designer and illustrator.",
            "skills": ["Design", "Illustration"],
        },
    )

    response = client.get(f"/jobs/{job_id}/matches")

    assert response.status_code == 200, response.text

    matches = response.json()

    assert len(matches) == 2
    assert matches[0]["name"] == "Alex Smith"
    assert matches[1]["name"] == "Sam Wilson"
    assert matches[0]["similarity_score"] == pytest.approx(1.0)
    assert matches[1]["similarity_score"] == pytest.approx(0.0)


def test_job_matches_nonexistent_job_returns_404():
    from uuid import uuid4

    response = client.get(f"/jobs/{uuid4()}/matches")

    assert response.status_code == 404


def test_job_matches_invalid_limit_returns_422():
    job_id = create_test_job()

    response = client.get(f"/jobs/{job_id}/matches?limit=0")

    assert response.status_code == 422
