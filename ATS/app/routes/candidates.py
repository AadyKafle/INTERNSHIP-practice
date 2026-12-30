from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ATS.app.database import get_db
from ATS.app.models import CandidateCreate, CandidateResponse
from ATS.app.services.candidate_service import (
    create_candidate,
    get_candidate_by_id,
    get_candidates,
)

router = APIRouter()


@router.post(
    "/",
    response_model=CandidateResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a candidate",
    description=(
        "Create a candidate profile with name, email, phone number, "
        "and skills. Email addresses must be unique."
    ),
    responses={
        409: {"description": "Email address is already registered"},
        422: {"description": "Invalid candidate data"},
    },
)
def create_candidate_endpoint(
    data: CandidateCreate,
    db: Session = Depends(get_db),
) -> CandidateResponse:
    try:
        return create_candidate(db, data)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc


@router.get(
    "/",
    response_model=list[CandidateResponse],
    summary="List candidates",
    description="Retrieve all candidate profiles, including their skills.",
)
def get_candidates_endpoint(
    db: Session = Depends(get_db),
) -> list[CandidateResponse]:
    return get_candidates(db)


@router.get(
    "/{candidate_id}",
    response_model=CandidateResponse,
    summary="Get a candidate",
    description="Retrieve a candidate profile using its UUID.",
    responses={
        404: {"description": "Candidate not found"},
        422: {"description": "Invalid candidate UUID"},
    },
)
def get_candidate_endpoint(
    candidate_id: UUID,
    db: Session = Depends(get_db),
) -> CandidateResponse:
    candidate = get_candidate_by_id(db, candidate_id)

    if candidate is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found",
        )

    return candidate
