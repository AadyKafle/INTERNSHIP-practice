from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from ATS.app.db_models import Candidate, CandidateSkill, Skill
from ATS.app.models import CandidateCreate, CandidateResponse
from ATS.app.services.embedding_service import generate_embedding


def _to_response(candidate: Candidate) -> CandidateResponse:
    return CandidateResponse(
        id=candidate.id,
        name=candidate.name,
        email=candidate.email,
        phone=candidate.phone,
        summary=candidate.summary,
        skills=[link.skill.name for link in candidate.candidate_skills],
    )


def create_candidate(
    db: Session,
    data: CandidateCreate,
) -> CandidateResponse:
    existing = db.scalar(
        select(Candidate.id).where(func.lower(Candidate.email) == data.email.casefold())
    )

    if existing is not None:
        raise ValueError("Email address is already registered")

    candidate = Candidate(
        name=data.name,
        email=data.email,
        phone=data.phone,
        summary=data.summary,
    )
    db.add(candidate)

    # Avoid linking the same skill twice.
    unique_skills = {skill.casefold(): skill for skill in data.skills}

    for skill_name in unique_skills.values():
        skill = db.scalar(
            select(Skill).where(func.lower(Skill.name) == skill_name.casefold())
        )

        if skill is None:
            skill = Skill(name=skill_name)
            db.add(skill)
            db.flush()

        link = CandidateSkill(candidate=candidate, skill=skill)
        db.add(link)

    # Build professional information for semantic matching.
    embedding_text = (
        f"Candidate: {data.name}\n"
        f"Summary: {data.summary or ''}\n"
        f"Skills: {', '.join(unique_skills.values())}"
    )

    candidate.embedding = generate_embedding(embedding_text)

    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("Email address is already registered") from exc

    db.refresh(candidate)
    return _to_response(candidate)


def get_candidate_by_id(
    db: Session,
    candidate_id: UUID,
) -> CandidateResponse | None:
    statement = (
        select(Candidate)
        .where(Candidate.id == candidate_id)
        .options(
            selectinload(Candidate.candidate_skills).joinedload(CandidateSkill.skill)
        )
    )

    candidate = db.scalar(statement)

    if candidate is None:
        return None

    return _to_response(candidate)


def get_candidates(db: Session) -> list[CandidateResponse]:
    statement = (
        select(Candidate)
        .options(
            selectinload(Candidate.candidate_skills).joinedload(CandidateSkill.skill)
        )
        .order_by(Candidate.name)
    )

    candidates = db.scalars(statement).all()

    return [_to_response(candidate) for candidate in candidates]
