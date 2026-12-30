from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from ATS.app.database import get_db
from ATS.app.db_models import Job
from ATS.app.models import (
    CandidateMatchResponse,
    JobCreate,
    JobResponse,
    JobStatus,
    JobUpdate,
)
from ATS.app.services.job_service import (
    create_job,
    delete_job,
    get_all_jobs,
    get_job_by_id,
    get_job_matches,
    update_job,
)

router = APIRouter()


@router.post(
    "/",
    response_model=JobResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a job",
    description="Create a new job opening. New jobs are open by default.",
    responses={422: {"description": "Invalid job data"}},
)
def create_job_endpoint(
    job_data: JobCreate,
    db: Session = Depends(get_db),
) -> Job:
    return create_job(db, job_data)


@router.get(
    "/",
    response_model=list[JobResponse],
    summary="List all jobs",
    description="Retrieve all jobs. Optionally filter jobs by open or closed status.",
)
def get_all_jobs_endpoint(
    status_filter: JobStatus | None = None,
    db: Session = Depends(get_db),
) -> list[Job]:
    return get_all_jobs(db, status_filter)


@router.get(
    "/{job_id}",
    response_model=JobResponse,
    summary="Get a job",
    description="Retrieve a single job using its UUID.",
    responses={
        404: {"description": "Job not found"},
        422: {"description": "Invalid job UUID"},
    },
)
def get_job_by_id_endpoint(
    job_id: UUID,
    db: Session = Depends(get_db),
) -> Job:
    job = get_job_by_id(db, job_id)

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    return job


@router.patch(
    "/{job_id}",
    response_model=JobResponse,
    summary="Update a job",
    description="Update one or more fields of an existing job.",
    responses={
        404: {"description": "Job not found"},
        422: {"description": "Invalid update data"},
    },
)
def update_job_endpoint(
    job_id: UUID,
    job_data: JobUpdate,
    db: Session = Depends(get_db),
) -> Job:
    job = update_job(db, job_id, job_data)

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    return job


@router.delete(
    "/{job_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a job",
    description="Delete a job. Jobs with existing applications cannot be deleted.",
    responses={
        204: {"description": "Job successfully deleted"},
        404: {"description": "Job not found"},
        409: {"description": "Job has existing applications"},
    },
)
def delete_job_endpoint(
    job_id: UUID,
    db: Session = Depends(get_db),
) -> None:
    try:
        deleted = delete_job(db, job_id)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )


@router.get(
    "/{job_id}/matches",
    response_model=list[CandidateMatchResponse],
    summary="Find matching candidates",
    description=(
        "Find candidates whose profiles are semantically similar "
        "to the specified job description."
    ),
    responses={
        404: {"description": "Job not found"},
        422: {"description": "Invalid job UUID or limit"},
    },
)
def get_job_matches_endpoint(
    job_id: UUID,
    limit: int = Query(default=5, ge=1, le=100),
    db: Session = Depends(get_db),
) -> list[CandidateMatchResponse]:
    matches = get_job_matches(db, job_id, limit)

    if matches is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    return matches
