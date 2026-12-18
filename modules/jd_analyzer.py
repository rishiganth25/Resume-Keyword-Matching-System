import re


# Technical skills dictionary
TECHNICAL_SKILLS = [
    # Programming Languages
    "python", "java", "c", "c++", "c#",
    "javascript", "typescript", "r", "sql",

    # Data Analytics
    "data analytics", "data analysis",
    "data visualization", "power bi",
    "tableau", "excel", "pandas", "numpy",

    # AI and Machine Learning
    "machine learning", "deep learning",
    "artificial intelligence", "generative ai",
    "natural language processing", "nlp",
    "computer vision", "neural networks",
    "scikit-learn", "tensorflow", "pytorch",

    # Databases
    "mysql", "postgresql", "mongodb",
    "oracle", "sql server",

    # Cloud and DevOps
    "aws", "azure", "google cloud",
    "docker", "kubernetes", "git", "github",

    # Web Development
    "html", "css", "react", "node.js",
    "django", "flask", "streamlit",

    # Big Data
    "hadoop", "spark", "pyspark", "airflow"
]


# Skill categories
SKILL_CATEGORIES = {
    "Programming Languages": [
        "python", "java", "c", "c++", "c#",
        "javascript", "typescript", "r", "sql"
    ],

    "Data Analytics": [
        "data analytics", "data analysis",
        "data visualization", "power bi",
        "tableau", "excel"
    ],

    "AI and Machine Learning": [
        "machine learning", "deep learning",
        "artificial intelligence", "generative ai",
        "natural language processing", "nlp",
        "computer vision", "neural networks"
    ],

    "Libraries and Frameworks": [
        "pandas", "numpy", "scikit-learn",
        "tensorflow", "pytorch", "django",
        "flask", "streamlit", "react"
    ],

    "Databases": [
        "mysql", "postgresql", "mongodb",
        "oracle", "sql server"
    ],

    "Cloud and DevOps": [
        "aws", "azure", "google cloud",
        "docker", "kubernetes", "git", "github"
    ],

    "Web Technologies": [
        "html", "css", "node.js"
    ],

    "Big Data": [
        "hadoop", "spark", "pyspark", "airflow"
    ]
}


# Step 1: Extract technical skills
def extract_technical_skills(job_description):

    extracted_skills = []

    jd_text = job_description.lower()

    for skill in TECHNICAL_SKILLS:

        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"

        if re.search(pattern, jd_text):
            extracted_skills.append(skill)

    return extracted_skills


# Step 2: Categorize extracted skills
def categorize_skills(extracted_skills):

    categorized_skills = {}

    for category, skills in SKILL_CATEGORIES.items():

        matched_skills = []

        for skill in extracted_skills:

            if skill in skills:
                matched_skills.append(skill)

        if matched_skills:
            categorized_skills[category] = matched_skills

    return categorized_skills
