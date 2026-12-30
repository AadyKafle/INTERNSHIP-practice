from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ATS.app.db_models import Application, Candidate, Job
from ATS.app.models import ApplicationCreate, ApplicationStage


def create_application(
    db: Session,
    data: ApplicationCreate,
) -> Application:
    job = db.get(Job, data.job_id)

    if job is None:
        raise LookupError("Job not found")

    candidate = db.get(Candidate, data.candidate_id)

    if candidate is None:
        raise LookupError("Candidate not found")

    if job.status != "open":
        raise ValueError("Cannot apply to a closed job")

    existing = db.scalar(
        select(Application.id).where(
            Application.job_id == data.job_id,
            Application.candidate_id == data.candidate_id,
        )
    )

    if existing is not None:
        raise ValueError("Candidate has already applied to this job")

    application = Application(
        job_id=data.job_id,
        candidate_id=data.candidate_id,
        stage=ApplicationStage.APPLIED.value,
    )

    db.add(application)

    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("Candidate has already applied to this job") from exc

    db.refresh(application)
    return application


def get_applications_for_job(
    db: Session,
    job_id: UUID,
) -> list[Application] | None:
    job = db.get(Job, job_id)

    if job is None:
        return None

    statement = select(Application).where(Application.job_id == job_id)

    return list(db.scalars(statement).all())


def update_application_stage(
    db: Session,
    application_id: UUID,
    new_stage: ApplicationStage,
) -> Application | None:
    application = db.get(Application, application_id)

    if application is None:
        return None

    terminal_stages = {
        ApplicationStage.HIRED.value,
        ApplicationStage.REJECTED.value,
    }

    if application.stage in terminal_stages:
        raise ValueError("Application is already in a terminal stage")

    stages = [
        ApplicationStage.APPLIED,
        ApplicationStage.SCREENING,
        ApplicationStage.INTERVIEW,
        ApplicationStage.OFFER,
        ApplicationStage.HIRED,
    ]

    current_stage = ApplicationStage(application.stage)
    current_index = stages.index(current_stage)

    if new_stage == ApplicationStage.REJECTED:
        pass
    elif current_index + 1 < len(stages) and new_stage == stages[current_index + 1]:
        pass
    else:
        raise ValueError("Invalid stage transition")

    application.stage = new_stage.value

    db.commit()
    db.refresh(application)

    return application


def get_application_by_id(
    db: Session,
    application_id: UUID,
) -> Application | None:
    return db.get(Application, application_id)
