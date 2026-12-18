from modules.jd_analyzer import (
    extract_technical_skills,
    categorize_skills
)


job_description = """
We are looking for a Data Analyst with experience in
Python, SQL, Power BI, Excel, Machine Learning,
Pandas, NumPy and AWS.

Knowledge of MySQL, Tableau and Data Visualization
is an added advantage.
"""


# Step 1: Extract skills
extracted_skills = extract_technical_skills(job_description)

# Step 2: Categorize skills
categorized_skills = categorize_skills(extracted_skills)


print("\n========== JOB DESCRIPTION ANALYSIS ==========")

print("\nExtracted Technical Skills:")
print(extracted_skills)

print("\nCategorized Technical Skills:")

for category, skills in categorized_skills.items():

    print(f"\n{category}:")

    for skill in skills:
        print("-", skill)


print("\nTotal Skills Found:", len(extracted_skills))

print("\n========== ANALYSIS COMPLETED ==========")
