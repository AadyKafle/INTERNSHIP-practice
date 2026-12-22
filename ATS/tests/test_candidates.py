from uuid import uuid4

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


def test_create_candidate():
    response = client.post(
        "/candidates/",
        json={
            "name": "Alex Smith",
            "phone": "9800000000",
            "email": "alex@example.com",
            "skills": ["Python", "FastAPI"],
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Alex Smith"
    assert response.json()["phone"] == "9800000000"
    assert response.json()["email"] == "alex@example.com"
    assert response.json()["skills"] == ["Python", "FastAPI"]
    assert "id" in response.json()


def test_create_candidate_missing_field():
    response = client.post(
        "/candidates/",
        json={
            "name": "Alex Smith",
            "skills": ["Python"],
        },
    )

    assert response.status_code == 422


def test_get_nonexistent_candidate():
    response = client.get(f"/candidates/{uuid4()}")

    assert response.status_code == 404


def test_get_existing_candidate():
    create_response = client.post(
        "/candidates/",
        json={
            "name": "Alex Smith",
            "email": "alex@example.com",
            "phone": "9800000000",
            "skills": ["Python"],
        },
    )

    candidate_id = create_response.json()["id"]

    response = client.get(f"/candidates/{candidate_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Alex Smith"


def test_duplicate_candidate_email_returns_409():
    candidate_data = {
        "name": "Alex Smith",
        "email": "alex@example.com",
        "phone": "9800000000",
        "skills": ["Python"],
    }

    first = client.post("/candidates/", json=candidate_data)
    second = client.post("/candidates/", json=candidate_data)

    assert first.status_code == 201
    assert second.status_code == 409


def test_candidate_email_uniqueness_is_case_insensitive():
    first = client.post(
        "/candidates/",
        json={
            "name": "Alex",
            "email": "alex@example.com",
            "phone": "9800000000",
            "skills": ["Python"],
        },
    )

    second = client.post(
        "/candidates/",
        json={
            "name": "Another Alex",
            "email": "ALEX@example.com",
            "phone": "9811111111",
            "skills": ["Java"],
        },
    )

    assert first.status_code == 201
    assert second.status_code == 409


def test_candidates_with_different_emails_can_both_register():
    first = client.post(
        "/candidates/",
        json={
            "name": "Alex",
            "email": "alex@example.com",
            "phone": "9800000000",
            "skills": ["Python"],
        },
    )
    second = client.post(
        "/candidates/",
        json={
            "name": "Sam",
            "email": "sam@example.com",
            "phone": "9811111111",
            "skills": ["Java"],
        },
    )

    assert first.status_code == 201
    assert second.status_code == 201
