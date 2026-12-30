from uuid import uuid4

import pytest
from sqlalchemy.orm import Session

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


def create_test_records(db: Session):
    job = create_job(
        db,
        JobCreate(
            title="Python Developer",
            description="Build and maintain software applications.",
            department="Engineering",
            location="Lalitpur",
        ),
    )

    candidate = create_candidate(
        db,
        CandidateCreate(
            name="Alex Smith",
            phone="9800000000",
            email="alex@example.com",
            skills=["Python", "FastAPI"],
        ),
    )

    return job, candidate


def test_create_application_directly(db_session: Session):
    job, candidate = create_test_records(db_session)

    application = create_application(
        db_session,
        ApplicationCreate(
            job_id=job.id,
            candidate_id=candidate.id,
        ),
    )

    assert application.stage == ApplicationStage.APPLIED.value
    assert application.job_id == job.id
    assert application.candidate_id == candidate.id


def test_service_rejects_duplicate_application(db_session: Session):
    job, candidate = create_test_records(db_session)

    data = ApplicationCreate(
        job_id=job.id,
        candidate_id=candidate.id,
    )

    create_application(db_session, data)

    with pytest.raises(ValueError, match="already applied"):
        create_application(db_session, data)


def test_service_rejects_closed_job(db_session: Session):
    job, candidate = create_test_records(db_session)

    update_job(
        db_session,
        job.id,
        JobUpdate(status=JobStatus.CLOSED),
    )

    with pytest.raises(ValueError, match="closed job"):
        create_application(
            db_session,
            ApplicationCreate(
                job_id=job.id,
                candidate_id=candidate.id,
            ),
        )


def test_service_rejects_nonexistent_job(db_session: Session):
    _, candidate = create_test_records(db_session)

    with pytest.raises(LookupError, match="Job not found"):
        create_application(
            db_session,
            ApplicationCreate(
                job_id=uuid4(),
                candidate_id=candidate.id,
            ),
        )


def test_service_advances_application_stage(db_session: Session):
    job, candidate = create_test_records(db_session)

    application = create_application(
        db_session,
        ApplicationCreate(
            job_id=job.id,
            candidate_id=candidate.id,
        ),
    )

    updated = update_application_stage(
        db_session,
        application.id,
        ApplicationStage.SCREENING,
    )

    assert updated is not None
    assert updated.stage == ApplicationStage.SCREENING.value


def test_service_rejects_skipping_stages(db_session: Session):
    job, candidate = create_test_records(db_session)

    application = create_application(
        db_session,
        ApplicationCreate(
            job_id=job.id,
            candidate_id=candidate.id,
        ),
    )

    with pytest.raises(ValueError, match="Invalid stage transition"):
        update_application_stage(
            db_session,
            application.id,
            ApplicationStage.INTERVIEW,
        )


def test_service_rejects_changes_after_hired(db_session: Session):
    job, candidate = create_test_records(db_session)

    application = create_application(
        db_session,
        ApplicationCreate(
            job_id=job.id,
            candidate_id=candidate.id,
        ),
    )

    for stage in (
        ApplicationStage.SCREENING,
        ApplicationStage.INTERVIEW,
        ApplicationStage.OFFER,
        ApplicationStage.HIRED,
    ):
        updated_application = update_application_stage(
            db_session, application.id, stage
        )
        assert updated_application is not None
    with pytest.raises(ValueError, match="terminal stage"):
        update_application_stage(
            db_session,
            application.id,
            ApplicationStage.REJECTED,
        )
