import asyncio
import json

from fastapi.testclient import TestClient
from starlette.requests import Request

from ATS.app.main import app, unexpected_exception_handler

client = TestClient(app)


def test_not_found_error_format():
    response = client.get("/jobs/00000000-0000-0000-0000-000000000001")

    assert response.status_code == 404
    assert response.json() == {
        "success": False,
        "error": {
            "code": "NOT_FOUND",
            "message": "Job not found",
        },
    }


def test_validation_error_format():
    response = client.post(
        "/jobs/",
        json={
            "title": "Python Developer",
            "description": "Build and maintain software applications.",
        },
    )

    assert response.status_code == 422
    assert response.json() == {
        "success": False,
        "error": {
            "code": "VALIDATION_ERROR",
            "message": "Request validation failed",
            "details": [
                {
                    "field": "body.department",
                    "message": "Field required",
                },
                {
                    "field": "body.location",
                    "message": "Field required",
                },
            ],
        },
    }


def test_business_rule_error_format():
    response = client.post(
        "/jobs/00000000-0000-0000-0000-000000000001/applications",
        json={
            "candidate_id": "00000000-0000-0000-0000-000000000002",
        },
    )

    assert response.status_code == 404
    assert response.json() == {
        "success": False,
        "error": {
            "code": "NOT_FOUND",
            "message": "Job not found",
        },
    }


def test_internal_server_error_format():
    scope = {
        "type": "http",
        "method": "GET",
        "path": "/test",
        "headers": [],
        "query_string": b"",
        "server": ("testserver", 80),
        "client": ("testclient", 50000),
        "scheme": "http",
    }

    request = Request(scope)

    response = asyncio.run(
        unexpected_exception_handler(
            request,
            RuntimeError("Sensitive internal details"),
        )
    )

    assert response.status_code == 500

    assert json.loads(response.body) == {
        "success": False,
        "error": {
            "code": "INTERNAL_SERVER_ERROR",
            "message": "An unexpected server error occurred",
        },
    }
