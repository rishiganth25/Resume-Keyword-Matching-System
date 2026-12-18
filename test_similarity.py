
from modules.similarity_engine import analyze_similarity


resume_text = """
M.Tech graduate in Artificial Intelligence and Machine Learning.

Technical Skills:
Python, SQL, Power BI, Pandas, NumPy,
Machine Learning, MySQL and Streamlit.

Experience in data analysis, data visualization
and developing machine learning projects.
"""


job_description = """
We are looking for a Data Analyst with experience in
Python, SQL, Power BI, Excel, Machine Learning,
Pandas, NumPy and AWS.

The candidate should have knowledge of data analysis,
data visualization and database management.
"""


result = analyze_similarity(resume_text, job_description)


print("\n========== TF-IDF SIMILARITY RESULTS ==========")

print("\nSimilarity Percentage:")
print(f"{result['similarity_percentage']}%")

print("\nTF-IDF Matrix Shape:")
print(result["tfidf_matrix_shape"])

print("\nTotal Unique Features:")
print(result["feature_count"])

print("\n========== SIMILARITY ANALYSIS COMPLETED ==========")
