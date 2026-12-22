from uuid import uuid4

import pytest

from ATS.app.models import (
    ApplicationCreate,
    ApplicationStage,
    CandidateCreate,
    JobCreate,
    JobStatus,
    JobUpdate,
)
from ATS.app.services.application_service import (
    create_application,
    update_application_stage,
)
from ATS.app.services.candidate_service import create_candidate
from ATS.app.services.job_service import create_job, update_job
from ATS.app.storage import applications, candidates, jobs


@pytest.fixture(autouse=True)
def clear_storage():
    jobs.clear()
    candidates.clear()
    applications.clear()
    yield
    jobs.clear()
    candidates.clear()
    applications.clear()


def create_test_records():
    job = create_job(
        JobCreate(
            title="Python Developer",
            department="Engineering",
            location="Lalitpur",
        )
    )

    candidate = create_candidate(
        CandidateCreate(
            name="Alex Smith",
            phone="9800000000",
            email="alex@example.com",
            skills=["Python", "FastAPI"],
        )
    )

    return job, candidate


def test_create_application_directly():
    job, candidate = create_test_records()

    application = create_application(
        ApplicationCreate(
            job_id=job.id,
            candidate_id=candidate.id,
        )
    )

    assert application.stage == ApplicationStage.APPLIED
    assert application.job_id == job.id
    assert application.candidate_id == candidate.id


def test_service_rejects_duplicate_application():
    job, candidate = create_test_records()

    data = ApplicationCreate(
        job_id=job.id,
        candidate_id=candidate.id,
    )

    create_application(data)

    with pytest.raises(ValueError, match="already applied"):
        create_application(data)


def test_service_rejects_closed_job():
    job, candidate = create_test_records()

    update_job(
        job.id,
        JobUpdate(status=JobStatus.CLOSED),
    )

    with pytest.raises(ValueError, match="closed job"):
        create_application(
            ApplicationCreate(
                job_id=job.id,
                candidate_id=candidate.id,
            )
        )


def test_service_rejects_nonexistent_job():
    _, candidate = create_test_records()

    with pytest.raises(LookupError, match="Job not found"):
        create_application(
            ApplicationCreate(
                job_id=uuid4(),
                candidate_id=candidate.id,
            )
        )


def test_service_advances_application_stage():
    job, candidate = create_test_records()

    application = create_application(
        ApplicationCreate(
            job_id=job.id,
            candidate_id=candidate.id,
        )
    )

    updated = update_application_stage(
        application.id,
        ApplicationStage.SCREENING,
    )

    assert updated is not None
    assert updated.stage == ApplicationStage.SCREENING


def test_service_rejects_skipping_stages():
    job, candidate = create_test_records()

    application = create_application(
        ApplicationCreate(
            job_id=job.id,
            candidate_id=candidate.id,
        )
    )

    with pytest.raises(ValueError, match="Invalid stage transition"):
        update_application_stage(
            application.id,
            ApplicationStage.INTERVIEW,
        )


def test_service_rejects_changes_after_hired():
    job, candidate = create_test_records()

    application = create_application(
        ApplicationCreate(
            job_id=job.id,
            candidate_id=candidate.id,
        )
    )

    for stage in (
        ApplicationStage.SCREENING,
        ApplicationStage.INTERVIEW,
        ApplicationStage.OFFER,
        ApplicationStage.HIRED,
    ):
        application = update_application_stage(application.id, stage)
        assert application is not None

    with pytest.raises(ValueError, match="terminal stage"):
        update_application_stage(
            application.id,
            ApplicationStage.REJECTED,
        )
