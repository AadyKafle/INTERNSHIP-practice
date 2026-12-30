from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ATS.app.database import get_db
from ATS.app.db_models import Application
from ATS.app.models import (
    ApplicationCreate,
    ApplicationResponse,
    ApplicationStageUpdate,
    ApplicationSubmit,
)
from ATS.app.services.application_service import (
    create_application,
    get_application_by_id,
    get_applications_for_job,
    update_application_stage,
)

router = APIRouter()


@router.post(
    "/jobs/{job_id}/applications",
    response_model=ApplicationResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Submit a job application",
    description=(
        "Submit a candidate's application for a job. The job and candidate "
        "must exist, the job must be open, and the candidate must not have "
        "already applied. New applications start at the 'applied' stage."
    ),
    responses={
        404: {"description": "Job or candidate not found"},
        409: {"description": "Job is closed or candidate has already applied"},
        422: {"description": "Invalid request data"},
    },
)
def create_application_endpoint(
    job_id: UUID,
    data: ApplicationSubmit,
    db: Session = Depends(get_db),
) -> Application:
    try:
        return create_application(
            db,
            ApplicationCreate(
                job_id=job_id,
                candidate_id=data.candidate_id,
            ),
        )
    except LookupError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc


@router.get(
    "/jobs/{job_id}/applications",
    response_model=list[ApplicationResponse],
    summary="List applications for a job",
    description="Retrieve all applications submitted for a specific job.",
    responses={
        404: {"description": "Job not found"},
        422: {"description": "Invalid job UUID"},
    },
)
def get_job_applications_endpoint(
    job_id: UUID,
    db: Session = Depends(get_db),
) -> list[Application]:
    result = get_applications_for_job(db, job_id)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    return result


@router.get(
    "/applications/{application_id}",
    response_model=ApplicationResponse,
    summary="Get an application",
    description="Retrieve an individual application using its UUID.",
    responses={
        404: {"description": "Application not found"},
        422: {"description": "Invalid application UUID"},
    },
)
def get_application_endpoint(
    application_id: UUID,
    db: Session = Depends(get_db),
) -> Application:
    application = get_application_by_id(db, application_id)

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found",
        )

    return application


@router.patch(
    "/applications/{application_id}/stage",
    response_model=ApplicationResponse,
    summary="Update application stage",
    description=(
        "Move an application to its next permitted stage: "
        "applied → screening → interview → offer → hired. "
        "An application can also be rejected from any active stage. "
        "Stages cannot be skipped or reversed, and hired/rejected "
        "applications are terminal."
    ),
    responses={
        404: {"description": "Application not found"},
        409: {"description": "Invalid stage transition"},
        422: {"description": "Invalid stage value"},
    },
)
def update_application_stage_endpoint(
    application_id: UUID,
    data: ApplicationStageUpdate,
    db: Session = Depends(get_db),
) -> Application:
    try:
        application = update_application_stage(
            db,
            application_id,
            data.stage,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found",
        )

    return application
