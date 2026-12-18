
from modules.resume_matcher import (
    extract_resume_skills,
    compare_skills,
    calculate_match_percentage
)

from modules.jd_analyzer import extract_technical_skills


resume_text = """
M.Tech graduate in Artificial Intelligence and Machine Learning.

Technical Skills:
Python, SQL, Power BI, Machine Learning,
Pandas, NumPy, Streamlit and MySQL.
"""

job_description = """
We are looking for a candidate with experience in
Python, SQL, Power BI, AWS, Machine Learning,
Tableau and Excel.
"""


# Step 1: Extract skills
resume_skills = extract_resume_skills(resume_text)

jd_skills = extract_technical_skills(job_description)


# Step 2: Compare skills
comparison = compare_skills(resume_skills, jd_skills)


# Step 3: Calculate percentage
match_percentage = calculate_match_percentage(
    resume_skills,
    jd_skills
)


# Display results
print("\n========== RESUME MATCHING RESULTS ==========")

print("\nResume Skills:")
print(resume_skills)

print("\nJob Description Skills:")
print(jd_skills)

print("\nMatched Skills:")
print(comparison["matched_skills"])

print("\nMissing Skills:")
print(comparison["missing_skills"])

print("\nMatch Percentage:")
print(f"{match_percentage}%")

print("\n========== MATCHING COMPLETED ==========")
