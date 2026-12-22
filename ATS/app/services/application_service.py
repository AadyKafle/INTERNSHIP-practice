from datetime import datetime, timezone
from uuid import UUID, uuid4

from ATS.app.models import (
    ApplicationCreate,
    ApplicationResponse,
    ApplicationStage,
)
from ATS.app.storage import applications, candidates, jobs


def create_application(data: ApplicationCreate) -> ApplicationResponse:
    job = jobs.get(data.job_id)
    candidate = candidates.get(data.candidate_id)

    if job is None:
        raise LookupError("Job not found")

    if candidate is None:
        raise LookupError("Candidate not found")

    if job.status != "open":
        raise ValueError("Cannot apply to a closed job")

    for application in applications.values():
        if (
            application.job_id == data.job_id
            and application.candidate_id == data.candidate_id
        ):
            raise ValueError("Candidate has already applied to this job")

    application = ApplicationResponse(
        id=uuid4(),
        job_id=data.job_id,
        candidate_id=data.candidate_id,
        stage=ApplicationStage.APPLIED,
        date_applied=datetime.now(timezone.utc),
    )

    applications[application.id] = application
    return application


def get_applications_for_job(
    job_id: UUID,
) -> list[ApplicationResponse] | None:
    if job_id not in jobs:
        return None

    return [
        application
        for application in applications.values()
        if application.job_id == job_id
    ]


def update_application_stage(
    application_id: UUID,
    new_stage: ApplicationStage,
) -> ApplicationResponse | None:
    application = applications.get(application_id)

    if application is None:
        return None

    stages = [
        ApplicationStage.APPLIED,
        ApplicationStage.SCREENING,
        ApplicationStage.INTERVIEW,
        ApplicationStage.OFFER,
        ApplicationStage.HIRED,
    ]

    if application.stage in (ApplicationStage.HIRED, ApplicationStage.REJECTED):
        raise ValueError("Application is already in a terminal stage")

    current_index = stages.index(application.stage)

    if new_stage == ApplicationStage.REJECTED:
        pass
    elif current_index + 1 < len(stages) and new_stage == stages[current_index + 1]:
        pass
    else:
        raise ValueError("Invalid stage transition")

    updated = application.model_copy(update={"stage": new_stage})
    applications[application_id] = updated

    return updated


def get_application_by_id(
    application_id: UUID,
) -> ApplicationResponse | None:
    return applications.get(application_id)
