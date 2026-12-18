
from modules.database import (
    insert_resume,
    insert_resume_skills
)

from modules.resume_matcher import extract_resume_skills


candidate_name = "Test Candidate"

file_name = "test_resume.pdf"

extracted_text = """
M.Tech graduate in Artificial Intelligence and Machine Learning.

Technical Skills:
Python, SQL, Power BI, Pandas, NumPy,
Machine Learning, MySQL and Streamlit.
"""


# Step 1: Extract skills
resume_skills = extract_resume_skills(extracted_text)

print("Extracted Skills:", resume_skills)


# Step 2: Insert resume
resume_id = insert_resume(
    candidate_name,
    file_name,
    extracted_text
)


# Step 3: Insert skills
if resume_id is not None:

    success = insert_resume_skills(
        resume_id,
        resume_skills
    )

    if success:
        print("Database insertion completed!")
        print("Resume ID:", resume_id)
