CREATE TABLE jobs (
    -- Every job receives a unique UUID automatically.
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    -- A job must have a non-empty title.
    title VARCHAR(100) NOT NULL
        CHECK (TRIM(title) <> ''),

    -- Recruiters must provide job responsibilities and requirements.
    description TEXT NOT NULL
        CHECK (TRIM(description) <> ''),

    -- Every job must belong to a department.
    department VARCHAR(100) NOT NULL
        CHECK (TRIM(department) <> ''),

    -- Every job must have a specific work location.
    location VARCHAR(200) NOT NULL
        CHECK (TRIM(location) <> ''),

    -- A job can only be open or closed.
    status VARCHAR(20) NOT NULL DEFAULT 'open'
        CHECK (status IN ('open', 'closed')),

    -- Automatically records when the job is created.
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE candidates (
    -- Each candidate receives a unique UUID automatically.
    id UUID DEFAULT gen_random_uuid(),

    -- A candidate must have a name.
    name VARCHAR(100) NOT NULL,

    -- Every candidate must have an email, and it must be unique.
    email VARCHAR(150) NOT NULL,

    -- Phone number is optional.
    phone VARCHAR(30),

    -- Optional summary of the candidate's experience and background.
    summary TEXT,

    -- Prevents two candidates from sharing the same ID.
    CONSTRAINT candidates_pkey PRIMARY KEY (id),

    -- Prevents duplicate email addresses.
    CONSTRAINT candidates_email_unique UNIQUE (email),

    -- Prevents names containing only whitespace.
    CONSTRAINT candidates_name_not_blank CHECK (TRIM(name) <> ''),

    -- Prevents emails containing only whitespace.
    CONSTRAINT candidates_email_not_blank CHECK (TRIM(email) <> '')
);


CREATE TABLE skills (
    -- Each skill receives a unique UUID automatically.
    id UUID DEFAULT gen_random_uuid(),

    -- Every skill must have a name.
    name VARCHAR(100) NOT NULL,

    -- Prevents duplicate skill IDs.
    CONSTRAINT skills_pkey PRIMARY KEY (id),

    -- Prevents duplicate skill names, ignoring uppercase/lowercase differences.
    -- CONSTRAINT skills_name_unique UNIQUE (LOWER(name)),

    -- Prevents empty or whitespace-only skill names.
    CONSTRAINT skills_name_not_blank CHECK (TRIM(name) <> '')
);

-- Skill names must be unique regardless of uppercase/lowercase.
CREATE UNIQUE INDEX skills_name_unique
ON skills (LOWER(name));

CREATE TABLE candidate_skills (
    -- Identifies the candidate.
    candidate_id UUID NOT NULL,

    -- Identifies the skill.
    skill_id UUID NOT NULL,

    -- Candidate must exist in candidates table.
    CONSTRAINT candidate_skills_candidate_fk
        FOREIGN KEY (candidate_id)
        REFERENCES candidates(id)
        ON DELETE CASCADE,

    -- Skill must exist in skills table.
    CONSTRAINT candidate_skills_skill_fk
        FOREIGN KEY (skill_id)
        REFERENCES skills(id)
        ON DELETE RESTRICT,

    -- A candidate cannot have the same skill assigned twice.
    CONSTRAINT candidate_skills_pkey
        PRIMARY KEY (candidate_id, skill_id)
);


CREATE TABLE job_skills (
    -- Identifies the job.
    job_id UUID NOT NULL,

    -- Identifies the required skill.
    skill_id UUID NOT NULL,

    -- Job must exist in jobs table.
    CONSTRAINT job_skills_job_fk
        FOREIGN KEY (job_id)
        REFERENCES jobs(id)
        ON DELETE CASCADE,

    -- Skill must exist in skills table.
    CONSTRAINT job_skills_skill_fk
        FOREIGN KEY (skill_id)
        REFERENCES skills(id)
        ON DELETE RESTRICT,

    -- A job cannot have the same required skill twice.
    CONSTRAINT job_skills_pkey
        PRIMARY KEY (job_id, skill_id)
);

CREATE TABLE applications (
    -- Every application gets a unique UUID.
    id UUID DEFAULT gen_random_uuid(),

    -- Identifies the job being applied for.
    job_id UUID NOT NULL,

    -- Identifies the candidate applying.
    candidate_id UUID NOT NULL,

    -- Every application starts at the applied stage.
    stage VARCHAR(20) NOT NULL DEFAULT 'applied',

    -- Records when the application was submitted.
    date_applied TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    -- Every application must have a unique ID.
    CONSTRAINT applications_pkey PRIMARY KEY (id),

    -- The referenced job must exist; prevent deleting jobs with applications.
    CONSTRAINT applications_job_fk
        FOREIGN KEY (job_id)
        REFERENCES jobs(id)
        ON DELETE RESTRICT,

    -- The referenced candidate must exist; preserve application history.
    CONSTRAINT applications_candidate_fk
        FOREIGN KEY (candidate_id)
        REFERENCES candidates(id)
        ON DELETE RESTRICT,

    -- A candidate cannot apply to the same job twice.
    CONSTRAINT applications_job_candidate_unique
        UNIQUE (job_id, candidate_id),

    -- Only these application stages are allowed.
    CONSTRAINT applications_stage_check
        CHECK (stage IN (
            'applied',
            'screening',
            'interview',
            'offer',
            'hired',
            'rejected'
        ))
);