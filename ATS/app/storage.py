from uuid import UUID

from ATS.app.models import (
    ApplicationResponse,
    CandidateResponse,
    JobResponse,
)

jobs: dict[UUID, JobResponse] = {}
candidates: dict[UUID, CandidateResponse] = {}
applications: dict[UUID, ApplicationResponse] = {}
