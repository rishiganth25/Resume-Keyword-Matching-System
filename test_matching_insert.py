
from modules.database import (
    get_resume_text,
    get_job_description,
    insert_matching_result
)

from modules.resume_matcher import (
    extract_resume_skills,
    compare_skills,
    calculate_match_percentage
)

from modules.jd_analyzer import extract_technical_skills

from modules.similarity_engine import analyze_similarity


# Existing database record IDs
resume_id = 1
job_id = 1


# Step 1: Retrieve data from MySQL
resume_text = get_resume_text(resume_id)
job_description = get_job_description(job_id)

if not resume_text or not job_description:
    raise ValueError("Resume or job description not found!")


# Step 2: Extract skills
resume_skills = extract_resume_skills(resume_text)

jd_skills = extract_technical_skills(job_description)


# Step 3: Compare skills
comparison = compare_skills(resume_skills, jd_skills)


# Step 4: Calculate keyword percentage
keyword_percentage = calculate_match_percentage(
    resume_skills,
    jd_skills
)


# Step 5: Calculate TF-IDF similarity
similarity_result = analyze_similarity(
    resume_text,
    job_description
)

similarity_percentage = similarity_result[
    "similarity_percentage"
]


# Step 6: Save matching results in MySQL
success = insert_matching_result(
    resume_id,
    job_id,
    comparison["matched_skills"],
    comparison["missing_skills"],
    keyword_percentage,
    similarity_percentage
)


# Step 7: Display results
print("\n========== FINAL MATCHING RESULTS ==========")

print("\nResume Skills:")
print(resume_skills)

print("\nJob Description Skills:")
print(jd_skills)

print("\nMatched Skills:")
print(comparison["matched_skills"])

print("\nMissing Skills:")
print(comparison["missing_skills"])

print("\nKeyword Match Percentage:")
print(f"{keyword_percentage}%")

print("\nTF-IDF Similarity:")
print(f"{similarity_percentage}%")

print("\nDatabase Storage:", success)

print("\n========== COMPLETED ==========")
