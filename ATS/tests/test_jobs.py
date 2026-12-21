import pytest
from fastapi.testclient import TestClient

from ATS.app.main import app
from ATS.app.storage import applications, candidates, jobs

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_storage():
    jobs.clear()
    candidates.clear()
    applications.clear()
    yield
    jobs.clear()
    candidates.clear()
    applications.clear()


def test_create_job():
    response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )

    assert response.status_code == 201
    data = response.json()

    assert data["title"] == "Python Developer"
    assert data["department"] == "Engineering"
    assert data["location"] == "Lalitpur"
    assert data["status"] == "open"
    assert "id" in data


def test_create_job_missing_title_returns_422():
    response = client.post(
        "/jobs/",
        json={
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
            "department": "Engineering",
            "location": "Lalitpur",
        },
    )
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
