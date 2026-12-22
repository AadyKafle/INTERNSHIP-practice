
# Applicant Tracking System (ATS) API Design

## 1. Jobs API

Jobs represent positions that candidates can apply for.

### Job fields

| Field | Type | Required | Description |
|---|---|---|---|
| id | Integer | Generated | Unique job identifier |
| title | String | Yes | Job title |
| department | String | Yes | Department offering the job |
| location | String | Yes | Job location |
| status | String | Generated | open or closed |

### Endpoints

| Method | URL | Request Body | Success Status | Error Statuses |
|---|---|---|---|---|
| GET | /jobs | None | 200 OK | 500 Internal Server Error |
| GET | /jobs/{job_id} | None | 200 OK | 404 Not Found, 422 Unprocessable Content |
| POST | /jobs | title, department, location | 201 Created | 422 Unprocessable Content |
| PATCH | /jobs/{job_id} | Fields to update | 200 OK | 404 Not Found, 422 Unprocessable Content |
| DELETE | /jobs/{job_id} | None | 204 No Content | 404 Not Found, 422 Unprocessable Content |



## 2. Candidates API

Candidates represent people who register in the ATS to apply for jobs.

### Candidate fields

| Field | Type | Required | Description |
|---|---|---|---|
| id | Integer | Generated | Unique candidate identifier |
| name | String | Yes | Candidate's full name |
| email | String | Yes | Candidate's email address |
| phone | String | Yes | Candidate's phone number |

### Endpoints

| Method | URL | Request Body | Success Status | Error Statuses |
|---|---|---|---|---|
| POST | /candidates | name, email, phone | 201 Created | 409 Conflict, 422 Unprocessable Content |
