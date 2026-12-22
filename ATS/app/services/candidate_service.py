from uuid import UUID, uuid4

from ATS.app.models import CandidateCreate, CandidateResponse
from ATS.app.storage import candidates


def create_candidate(data: CandidateCreate) -> CandidateResponse:
    for existing_candidate in candidates.values():
        if existing_candidate.email.casefold() == data.email.casefold():
            raise ValueError("Email address is already registered")

    candidate = CandidateResponse(
        id=uuid4(),
        name=data.name,
        email=data.email,
        phone=data.phone,
        skills=data.skills,
    )

    candidates[candidate.id] = candidate
    return candidate


def get_candidate_by_id(candidate_id: UUID) -> CandidateResponse | None:
    return candidates.get(candidate_id)
