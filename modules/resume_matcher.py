
from modules.jd_analyzer import extract_technical_skills


# Step 1: Extract skills from resume
def extract_resume_skills(resume_text):

    resume_skills = extract_technical_skills(resume_text)

    return resume_skills


# Step 2: Compare resume skills with job description skills
def compare_skills(resume_skills, jd_skills):

    resume_skill_set = set(resume_skills)
    jd_skill_set = set(jd_skills)

    matched_skills = resume_skill_set.intersection(jd_skill_set)

    missing_skills = jd_skill_set.difference(resume_skill_set)

    return {
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills)
    }


# Step 3: Calculate keyword matching percentage
def calculate_match_percentage(resume_skills, jd_skills):

    if not jd_skills:
        return 0.0

    resume_skill_set = set(resume_skills)
    jd_skill_set = set(jd_skills)

    matched_count = len(resume_skill_set.intersection(jd_skill_set))

    total_jd_skills = len(jd_skill_set)

    match_percentage = (matched_count / total_jd_skills) * 100

    return round(match_percentage, 2)
