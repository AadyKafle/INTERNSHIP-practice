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


def create_test_candidate():
    response = client.post(
        "/candidates/",
        json={
            "name": "Alex Smith",
            "phone": "9800000000",
            "email": "alex@example.com",
            "skills": ["Python", "FastAPI"],
        },
    )
    return response.json()["id"]


def submit_application(job_id, candidate_id):
    return client.post(
        f"/jobs/{job_id}/applications",
        json={"candidate_id": candidate_id},
    )


def test_submit_application():
    job_id = create_test_job()
    candidate_id = create_test_candidate()

    response = submit_application(job_id, candidate_id)

    assert response.status_code == 201
    assert response.json()["job_id"] == job_id
    assert response.json()["candidate_id"] == candidate_id
    assert response.json()["stage"] == "applied"
    assert "date_applied" in response.json()


def test_cannot_apply_twice_to_same_job():
    job_id = create_test_job()
    candidate_id = create_test_candidate()

    first_response = submit_application(job_id, candidate_id)
    second_response = submit_application(job_id, candidate_id)

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_cannot_apply_to_closed_job():
    job_id = create_test_job()
    candidate_id = create_test_candidate()

    update_response = client.patch(
        f"/jobs/{job_id}",
        json={"status": "closed"},
    )

    assert update_response.status_code == 200

    response = submit_application(job_id, candidate_id)

    assert response.status_code == 409


def test_application_with_nonexistent_job():
    candidate_id = create_test_candidate()

    response = submit_application(
        "00000000-0000-0000-0000-000000000001",
        candidate_id,
    )

    assert response.status_code == 404


def test_application_with_nonexistent_candidate():
    job_id = create_test_job()

    response = submit_application(
        job_id,
        "00000000-0000-0000-0000-000000000001",
    )

    assert response.status_code == 404


def test_list_applications_for_job():
    job_id = create_test_job()
    candidate_id = create_test_candidate()

    submit_application(job_id, candidate_id)

    response = client.get(f"/jobs/{job_id}/applications")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["candidate_id"] == candidate_id


def test_advance_application_stage():
    job_id = create_test_job()
    candidate_id = create_test_candidate()

    application = submit_application(job_id, candidate_id).json()
    application_id = application["id"]

    response = client.patch(
        f"/applications/{application_id}/stage",
        json={"stage": "screening"},
    )

    assert response.status_code == 200
    assert response.json()["stage"] == "screening"


def test_cannot_skip_application_stage():
    job_id = create_test_job()
    candidate_id = create_test_candidate()

    application = submit_application(job_id, candidate_id).json()

    response = client.patch(
        f"/applications/{application['id']}/stage",
        json={"stage": "interview"},
    )

    assert response.status_code == 409


def test_reject_application():
    job_id = create_test_job()
    candidate_id = create_test_candidate()

    application = submit_application(job_id, candidate_id).json()

    response = client.patch(
        f"/applications/{application['id']}/stage",
        json={"stage": "rejected"},
    )

    assert response.status_code == 200
    assert response.json()["stage"] == "rejected"


def test_cannot_advance_rejected_application():
    job_id = create_test_job()
    candidate_id = create_test_candidate()

    application = submit_application(job_id, candidate_id).json()

    client.patch(
        f"/applications/{application['id']}/stage",
        json={"stage": "rejected"},
    )

    response = client.patch(
        f"/applications/{application['id']}/stage",
        json={"stage": "screening"},
    )

    assert response.status_code == 409


def test_nonexistent_application_returns_404():
    from uuid import uuid4

    response = client.patch(
        f"/applications/{uuid4()}/stage",
        json={"stage": "screening"},
    )

    assert response.status_code == 404


def test_list_applications_with_invalid_job_id():
    response = client.get("/jobs/not-a-uuid/applications")

    assert response.status_code == 422


def test_get_existing_application():
    job_id = create_test_job()
    candidate_id = create_test_candidate()

    application = submit_application(job_id, candidate_id).json()

    response = client.get(f"/applications/{application['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == application["id"]


def test_get_nonexistent_application():
    from uuid import uuid4

    response = client.get(f"/applications/{uuid4()}")

    assert response.status_code == 404


def test_list_applications_for_nonexistent_job():
    from uuid import uuid4

    response = client.get(f"/jobs/{uuid4()}/applications")

    assert response.status_code == 404
