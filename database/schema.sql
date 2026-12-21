
CREATE DATABASE IF NOT EXISTS resume_matching_db;

USE resume_matching_db;

-- 1. Resumes table
CREATE TABLE IF NOT EXISTS resumes (
    resume_id INT AUTO_INCREMENT PRIMARY KEY,
    candidate_name VARCHAR(255) NOT NULL,
    file_name VARCHAR(255) NOT NULL,
    extracted_text LONGTEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 2. Job descriptions table
CREATE TABLE IF NOT EXISTS job_descriptions (
    job_id INT AUTO_INCREMENT PRIMARY KEY,
    job_title VARCHAR(255) NOT NULL,
    company_name VARCHAR(255),
    job_description LONGTEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 3. Resume skills table
CREATE TABLE IF NOT EXISTS resume_skills (
    skill_id INT AUTO_INCREMENT PRIMARY KEY,
    resume_id INT NOT NULL,
    skill_name VARCHAR(255) NOT NULL,

    CONSTRAINT fk_resume_skills_resume
        FOREIGN KEY (resume_id)
        REFERENCES resumes(resume_id)
        ON DELETE CASCADE
) ENGINE=InnoDB;

-- 4. Matching results table
CREATE TABLE IF NOT EXISTS matching_results (
    result_id INT AUTO_INCREMENT PRIMARY KEY,
    resume_id INT NOT NULL,
    job_id INT NOT NULL,
    matched_skills JSON,
    missing_skills JSON,
    keyword_match_percentage DECIMAL(5,2),
    tfidf_similarity_percentage DECIMAL(5,2),
    analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_matching_resume
        FOREIGN KEY (resume_id)
        REFERENCES resumes(resume_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_matching_job
        FOREIGN KEY (job_id)
        REFERENCES job_descriptions(job_id)
        ON DELETE CASCADE
) ENGINE=InnoDB;