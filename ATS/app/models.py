from datetime import datetime
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, model_validator

# class BaseModel:
#     def __init__(self, **data):
# inheritance from pydantic BaseModel to
# automatically handle data validation and serialization


class JobStatus(str, Enum):
    OPEN = "open"
    CLOSED = "closed"


class JobCreate(BaseModel):
    title: str
    department: str
    description: str
    location: str
    salary_range: str | None = None

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "Python Developer",
                    "department": "Engineering",
                    "location": "Lalitpur",
                }
            ]
        }
    }


class JobResponse(BaseModel):
    id: UUID
    title: str
    description: str
    department: str
    location: str
    status: JobStatus
    salary_range: str | None

    model_config = {"from_attributes": True}


class JobUpdate(BaseModel):
    title: str | None = None
    department: str | None = None
    location: str | None = None
    description: str | None = None
    status: JobStatus | None = None
    salary_range: str | None = None

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "location": "Kathmandu",
                    "status": "closed",
                }
            ]
        }
    }

    @model_validator(mode="after")
    def validate_patch(self) -> "JobUpdate":
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")

        for field_name in self.model_fields_set:
            if getattr(self, field_name) is None:
                raise ValueError(f"{field_name} cannot be null")

        return self


class ApplicationStage(str, Enum):
    APPLIED = "applied"
    SCREENING = "screening"
    INTERVIEW = "interview"
    OFFER = "offer"
    HIRED = "hired"
    REJECTED = "rejected"


class CandidateCreate(BaseModel):
    name: str
    email: str
    phone: str
    summary: str | None = None
    skills: list[str]

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Alex Smith",
                    "email": "alex@example.com",
                    "phone": "9800000000",
                    "skills": ["Python", "FastAPI", "SQL"],
                }
            ]
        }
    }


class CandidateResponse(BaseModel):
    id: UUID
    name: str
    email: str
    phone: str
    summary: str | None
    skills: list[str]


class CandidateMatchResponse(CandidateResponse):
    similarity_score: float


class ApplicationResponse(BaseModel):
    id: UUID
    job_id: UUID
    candidate_id: UUID
    stage: ApplicationStage
    date_applied: datetime

    model_config = {"from_attributes": True}


class ApplicationCreate(BaseModel):
    job_id: UUID
    candidate_id: UUID


class ApplicationStageUpdate(BaseModel):
    stage: ApplicationStage

    model_config = {"json_schema_extra": {"examples": [{"stage": "screening"}]}}


class ApplicationSubmit(BaseModel):
    candidate_id: UUID

    model_config = {
        "json_schema_extra": {
            "examples": [{"candidate_id": "00000000-0000-0000-0000-000000000001"}]
        }
    }
