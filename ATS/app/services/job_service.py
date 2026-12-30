from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ATS.app.db_models import Application, Candidate, CandidateSkill, Job
from ATS.app.models import (
    CandidateMatchResponse,
    JobCreate,
    JobStatus,
    JobUpdate,
)
from ATS.app.services.embedding_service import generate_embedding


def _generate_job_embedding(job: Job) -> list[float]:
    embedding_text = (
        f"Job Title: {job.title}\n"
        f"Department: {job.department}\n"
        f"Description: {job.description}\n"
        f"Location: {job.location}"
    )

    return generate_embedding(embedding_text)


def create_job(db: Session, job_data: JobCreate) -> Job:
    new_job = Job(**job_data.model_dump())

    new_job.embedding = _generate_job_embedding(new_job)

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job


def get_all_jobs(
    db: Session,
    status_filter: JobStatus | None = None,
) -> list[Job]:
    statement = select(Job)

    if status_filter is not None:
        statement = statement.where(Job.status == status_filter.value)

    return list(db.scalars(statement).all())


def get_job_by_id(db: Session, job_id: UUID) -> Job | None:
    return db.get(Job, job_id)


def update_job(
    db: Session,
    job_id: UUID,
    job_data: JobUpdate,
) -> Job | None:
    existing_job = db.get(Job, job_id)

    if existing_job is None:
        return None

    update_data = job_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(
            existing_job, field, value.value if isinstance(value, JobStatus) else value
        )

    embedding_fields = {"title", "department", "description", "location"}

    if embedding_fields.intersection(update_data):
        existing_job.embedding = _generate_job_embedding(existing_job)

    db.commit()
    db.refresh(existing_job)

    return existing_job


def delete_job(db: Session, job_id: UUID) -> bool:
    existing_job = db.get(Job, job_id)

    if existing_job is None:
        return False

    has_applications = db.scalar(
        select(Application.id).where(Application.job_id == job_id).limit(1)
    )

    if has_applications is not None:
        raise ValueError("Cannot delete a job with existing applications")

    db.delete(existing_job)
    db.commit()

    return True


def get_job_matches(
    db: Session,
    job_id: UUID,
    limit: int = 5,
) -> list[CandidateMatchResponse] | None:
    job = db.get(Job, job_id)

    if job is None:
        return None

    if job.embedding is None:
        return []

    distance = Candidate.embedding.cosine_distance(job.embedding)

    statement = (
        select(Candidate, distance.label("distance"))
        .where(Candidate.embedding.is_not(None))
        .options(
            selectinload(Candidate.candidate_skills).joinedload(CandidateSkill.skill)
        )
        .order_by(distance.asc())
        .limit(limit)
    )

    results = db.execute(statement).all()

    matches = []

    for candidate, cosine_distance in results:
        similarity = 1.0 - cosine_distance

        matches.append(
            CandidateMatchResponse(
                id=candidate.id,
                name=candidate.name,
                email=candidate.email,
                phone=candidate.phone,
                summary=candidate.summary,
                skills=[link.skill.name for link in candidate.candidate_skills],
                similarity_score=similarity,
            )
        )

    return matches
