import uuid
from datetime import datetime

from pgvector.sqlalchemy import Vector
from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ATS.app.database import Base


class Job(Base):
    __tablename__ = "jobs"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    department: Mapped[str] = mapped_column(String(100), nullable=False)
    location: Mapped[str] = mapped_column(String(200), nullable=False)
    salary_range: Mapped[str | None] = mapped_column(String(100), nullable=True)
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default=text("'open'")
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP"),
    )

    embedding: Mapped[list[float] | None] = mapped_column(
        Vector(384),
        nullable=True,
    )

    applications: Mapped[list["Application"]] = relationship(
        back_populates="job",
        passive_deletes="all",
    )
    job_skills: Mapped[list["JobSkill"]] = relationship(
        back_populates="job",
        passive_deletes=True,
    )

    __table_args__ = (
        CheckConstraint("TRIM(title) <> ''", name="jobs_title_check"),
        CheckConstraint("TRIM(description) <> ''", name="jobs_description_check"),
        CheckConstraint("TRIM(department) <> ''", name="jobs_department_check"),
        CheckConstraint("TRIM(location) <> ''", name="jobs_location_check"),
        CheckConstraint(
            "status IN ('open', 'closed')",
            name="jobs_status_check",
        ),
    )


class Candidate(Base):
    __tablename__ = "candidates"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(150), nullable=False)
    phone: Mapped[str | None] = mapped_column(String(30))
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    embedding: Mapped[list[float] | None] = mapped_column(
        Vector(384),
        nullable=True,
    )

    applications: Mapped[list["Application"]] = relationship(
        back_populates="candidate",
        passive_deletes="all",
    )
    candidate_skills: Mapped[list["CandidateSkill"]] = relationship(
        back_populates="candidate",
        passive_deletes=True,
    )

    __table_args__ = (
        Index("candidates_email_unique", func.lower(email), unique=True),
        CheckConstraint("TRIM(name) <> ''", name="candidates_name_not_blank"),
        CheckConstraint("TRIM(email) <> ''", name="candidates_email_not_blank"),
    )


class Skill(Base):
    __tablename__ = "skills"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    name: Mapped[str] = mapped_column(String(100), nullable=False)

    candidate_skills: Mapped[list["CandidateSkill"]] = relationship(
        back_populates="skill",
        passive_deletes="all",
    )
    job_skills: Mapped[list["JobSkill"]] = relationship(
        back_populates="skill",
        passive_deletes="all",
    )

    __table_args__ = (
        CheckConstraint(
            "TRIM(name) <> ''",
            name="skills_name_not_blank",
        ),
        Index("skills_name_unique", func.lower(name), unique=True),
    )


class CandidateSkill(Base):
    __tablename__ = "candidate_skills"

    candidate_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey(
            "candidates.id",
            name="candidate_skills_candidate_fk",
            ondelete="CASCADE",
        ),
        primary_key=True,
    )

    skill_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey(
            "skills.id",
            name="candidate_skills_skill_fk",
            ondelete="RESTRICT",
        ),
        primary_key=True,
    )

    candidate: Mapped["Candidate"] = relationship(back_populates="candidate_skills")
    skill: Mapped["Skill"] = relationship(back_populates="candidate_skills")


class JobSkill(Base):
    __tablename__ = "job_skills"

    job_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey(
            "jobs.id",
            name="job_skills_job_fk",
            ondelete="CASCADE",
        ),
        primary_key=True,
    )

    skill_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey(
            "skills.id",
            name="job_skills_skill_fk",
            ondelete="RESTRICT",
        ),
        primary_key=True,
    )

    job: Mapped["Job"] = relationship(back_populates="job_skills")
    skill: Mapped["Skill"] = relationship(back_populates="job_skills")


class Application(Base):
    __tablename__ = "applications"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )
    job_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("jobs.id", name="applications_job_fk", ondelete="RESTRICT"),
        nullable=False,
    )
    candidate_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey(
            "candidates.id",
            name="applications_candidate_fk",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )
    stage: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default=text("'applied'")
    )
    date_applied: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP"),
    )

    job: Mapped["Job"] = relationship(back_populates="applications")
    candidate: Mapped["Candidate"] = relationship(back_populates="applications")

    __table_args__ = (
        UniqueConstraint(
            "job_id",
            "candidate_id",
            name="applications_job_candidate_unique",
        ),
        CheckConstraint(
            "stage IN ('applied', 'screening', 'interview', 'offer', "
            "'hired', 'rejected')",
            name="applications_stage_check",
        ),
    )
