
-- ==========================================
-- WEEK 3 - MONDAY: ATS DATABASE SQL PRACTICE
-- ==========================================

-- 1. Create the initial jobs table
CREATE TABLE jobs (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL
);

-- 2. Add the remaining columns
ALTER TABLE jobs
ADD COLUMN department VARCHAR(100),
ADD COLUMN location VARCHAR(100),
ADD COLUMN status VARCHAR(20) NOT NULL DEFAULT 'open',
ADD COLUMN created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP;

-- 3. Update the first three jobs
UPDATE jobs
SET department = 'Engineering',
    location = 'Lalitpur'
WHERE id = 1;

UPDATE jobs
SET department = 'Engineering',
    location = 'Kathmandu'
WHERE id = 2;

UPDATE jobs
SET department = 'Analytics',
    location = 'Bhaktapur'
WHERE id = 3;

-- 4. Insert two more jobs
INSERT INTO jobs (title, department, location, status)
VALUES
    ('Frontend Developer', 'Engineering', 'Kathmandu', 'open'),
    ('QA Engineer', 'Quality Assurance', 'Lalitpur', 'closed');

-- 5. View all jobs
SELECT * FROM jobs ORDER BY id;

-- 6. Find all open jobs
SELECT *
FROM jobs
WHERE status = 'open';

-- 7. Find the newest job
SELECT *
FROM jobs
ORDER BY created_at DESC, id DESC
LIMIT 1;

-- 8. Count jobs in each location
SELECT location, COUNT(*) AS total_jobs
FROM jobs
GROUP BY location
ORDER BY location;

