
from modules.database import insert_job_description


job_title = "Data Analyst"

company_name = "ABC Technologies"

job_description = """
We are looking for a Data Analyst.

Required Technical Skills:
Python, SQL, Power BI, Excel,
Machine Learning, Pandas, NumPy and AWS.

Responsibilities:
Perform data analysis, create dashboards,
identify trends and generate business insights.
"""


job_id = insert_job_description(
    job_title,
    company_name,
    job_description
)


if job_id is not None:

    print("\nJob Description Stored Successfully!")

    print("Job ID:", job_id)

else:

    print("Job Description Insertion Failed!")
