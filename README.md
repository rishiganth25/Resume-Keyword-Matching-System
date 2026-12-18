# Resume Keyword Matching System

An intelligent Resume Keyword Matching System that analyzes resumes against job descriptions using Natural Language Processing (NLP), keyword extraction, TF-IDF, and cosine similarity.

The application helps candidates identify relevant skills, discover missing skills, and understand how closely their resumes align with job requirements.

## Project Overview

The Resume Keyword Matching System is a Python-based web application built with Streamlit. It extracts information from uploaded resumes, analyzes job descriptions, identifies technical skills, and calculates matching scores.

It also stores analysis results in a MySQL database so users can review previous analyses.

## Key Features

- **Resume Upload:** Supports PDF and DOCX resume formats.
- **Text Extraction:** Extracts resume content using PyMuPDF and python-docx.
- **Text Preprocessing:** Performs lowercase conversion, text cleaning, tokenization, stopword removal, stemming, and lemmatization.
- **Job Description Analysis:** Extracts technical skills and categorizes them.
- **Keyword Matching:** Identifies matched and missing skills.
- **TF-IDF Analysis:** Converts resume and job description text into numerical representations.
- **Cosine Similarity:** Calculates textual similarity between a resume and job description.
- **MySQL Integration:** Stores resumes, job descriptions, extracted skills, and matching results.
- **Interactive Dashboard:** Displays analysis summaries, matching scores, charts, and historical records.
- **Transaction Management:** Uses database transactions to maintain data consistency.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Database | MySQL |
| NLP | NLTK, Regular Expressions |
| Machine Learning | Scikit-learn |
| Text Vectorization | TF-IDF |
| Similarity Measurement | Cosine Similarity |
| Data Processing | Pandas |
| Data Visualization | Matplotlib |
| Resume Parsing | PyMuPDF, python-docx |
| Version Control | Git, GitHub |

## Project Architecture

```text
Resume_Keyword_Matching_System/
│
├── app.py
│
├── modules/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── preprocessing.py
│   ├── jd_analyzer.py
│   ├── resume_matcher.py
│   ├── similarity_engine.py
│   └── database.py
│
├── uploads/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Project Workflow

1. Upload a candidate's resume in PDF or DOCX format.
2. Extract text from the uploaded resume.
3. Preprocess the extracted text using NLP techniques.
4. Enter the job title, company name, and job description.
5. Extract technical skills from the job description.
6. Identify technical skills present in the resume.
7. Compare resume skills with job description skills.
8. Calculate the keyword matching percentage.
9. Calculate TF-IDF cosine similarity.
10. Display matching results and visualizations.
11. Save the analysis results in MySQL.
12. Retrieve previous analyses through the dashboard.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rishiganth25/Resume-Keyword-Matching-System.git
```

### 2. Navigate to the project directory

```bash
cd Resume-Keyword-Matching-System
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

For macOS/Linux:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

Create a MySQL database named:

```sql
CREATE DATABASE resume_matching_db;
```

Create the required database tables using the project's database schema.

### 7. Configure environment variables

Set your MySQL connection details in your terminal:

```bash
export MYSQL_HOST=localhost
export MYSQL_PORT=3306
export MYSQL_USER=root
export MYSQL_PASSWORD='your_mysql_password'
export MYSQL_DATABASE=resume_matching_db
```

Do not commit database passwords or other credentials to GitHub.

### 8. Download NLTK resources

Run:

```bash
python -c "import nltk; nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

### 9. Run the application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## Database Design

The application uses four primary MySQL tables:

| Table | Purpose |
|---|---|
| resumes | Stores candidate and resume information |
| job_descriptions | Stores job descriptions |
| resume_skills | Stores extracted resume skills |
| matching_results | Stores matching scores and analysis results |

## Matching Techniques

### Keyword Matching

Compares the technical skills extracted from the resume with the skills identified in the job description.

**Formula:**

Keyword Match Percentage = (Matched Skills / Total Job Description Skills) × 100

### TF-IDF

Term Frequency-Inverse Document Frequency represents the importance of words in the resume and job description.

### Cosine Similarity

Measures the similarity between the TF-IDF vectors of the resume and job description.

The keyword matching percentage and TF-IDF similarity percentage represent different measurements. Neither should be interpreted as a guaranteed ATS score or hiring probability.

## Future Enhancements

- Advanced skill extraction using NLP models.
- Support for additional resume formats.
- OCR support for scanned resumes.
- Semantic similarity using transformer-based models.
- Resume improvement recommendations.
- Cloud deployment and secure database hosting.
- User authentication and role-based access.

## Author

**Rishi Ganth S**

M.Tech – Artificial Intelligence and Machine Learning

Vellore Institute of Technology (VIT)

## Project Repository

[GitHub – Resume Keyword Matching System](https://github.com/rishiganth25/Resume-Keyword-Matching-System)

---

*This project was developed to explore NLP-based resume analysis, technical skill matching, text similarity, and database integration.*