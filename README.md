\# Resume Keyword Matching System

An intelligent Resume Keyword Matching System that analyzes resumes against job descriptions using Natural Language Processing (NLP), keyword extraction, TF-IDF, and cosine similarity.

The application helps candidates identify relevant skills, discover missing skills, and understand how closely their resumes align with job requirements.

---

## Project Overview

The Resume Keyword Matching System is a Python-based web application developed using Streamlit. It extracts information from uploaded resumes, analyzes job descriptions, identifies technical skills, and calculates matching scores.

The application also integrates MySQL to store candidate information, job descriptions, extracted skills, and matching results for future reference.

## Application Screenshots

### 1. Dashboard

Displays overall analysis statistics, matching performance, candidate information, and recent analysis records.

![Dashboard](screenshots/dashboard.png)

### 2. Resume Analysis

Allows users to upload resumes, enter job descriptions, and perform resume-to-job matching.

![Resume Analysis](screenshots/resume_analysis.png)

### 3. Analysis History

Displays previously completed resume analyses with matching scores and historical records.

![Analysis History](screenshots/analysis_history.png)

### 4. About Project

Provides information about the project, its technologies, modules, and functionality.

![About Project](screenshots/about_page.png)

---

## Key Features

- **Resume Upload:** Supports PDF and DOCX resume formats.
- **Text Extraction:** Extracts resume content using PyMuPDF and python-docx.
- **Text Preprocessing:** Performs lowercase conversion, text cleaning, tokenization, stopword removal, stemming, and lemmatization.
- **Job Description Analysis:** Extracts technical skills from job descriptions.
- **Skill Categorization:** Organizes identified technical skills into categories.
- **Keyword Matching:** Identifies matched and missing skills.
- **TF-IDF Analysis:** Converts resume and job description text into numerical representations.
- **Cosine Similarity:** Calculates textual similarity between resume and job description.
- **MySQL Integration:** Stores resumes, job descriptions, extracted skills, and matching results.
- **Interactive Dashboard:** Displays analysis summaries, matching scores, charts, and historical records.
- **Transaction Management:** Uses database transactions to maintain data consistency.

---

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

---

## Project Architecture

```text
Resume-Keyword-Matching-System/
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
├── screenshots/
│   ├── dashboard.png
│   ├── resume_analysis.png
│   ├── matching_results.png
│   ├── analysis_history.png
│   └── about_page.png
│
├── uploads/
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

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
11. Save analysis results in MySQL.
12. Retrieve previous analyses through the dashboard.

---

## Project Modules

| Module | Description |
|---|---|
| `resume_parser.py` | Extracts text from PDF and DOCX resumes. |
| `preprocessing.py` | Performs NLP text preprocessing. |
| `jd_analyzer.py` | Extracts technical skills from job descriptions. |
| `resume_matcher.py` | Compares resume skills with job requirements. |
| `similarity_engine.py` | Calculates TF-IDF and cosine similarity. |
| `database.py` | Handles MySQL connectivity and database operations. |
| `app.py` | Provides the Streamlit application interface. |

---

## Matching Techniques

### 1. Keyword Matching

Compares technical skills extracted from the resume with the skills identified in the job description.

**Formula:**

Keyword Match Percentage = (Matched Skills / Total Job Description Skills) × 100

### 2. TF-IDF

Term Frequency-Inverse Document Frequency represents the importance of words in the resume and job description.

### 3. Cosine Similarity

Measures the similarity between the TF-IDF vectors of the resume and job description.

**Note:** Keyword matching percentage and TF-IDF similarity percentage are different measurements. They should not be interpreted as guaranteed ATS scores or hiring probabilities.

---

## Database Design

The application uses four primary MySQL tables.

| Table | Purpose |
|---|---|
| `resumes` | Stores candidate and resume information. |
| `job_descriptions` | Stores job descriptions and company information. |
| `resume_skills` | Stores extracted technical skills. |
| `matching_results` | Stores matched skills, missing skills, and matching scores. |

### Database Name

`resume_matching_db`

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rishiganth25/Resume-Keyword-Matching-System.git
```

### 2. Navigate to the Project Directory

```bash
cd Resume-Keyword-Matching-System
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

For macOS/Linux:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

Create a MySQL database:

```sql
CREATE DATABASE resume_matching_db;
```

Create the required database tables using the project's database schema.

### 7. Configure Environment Variables

Set your MySQL connection details:

```bash
export MYSQL_HOST=localhost
export MYSQL_PORT=3306
export MYSQL_USER=root
export MYSQL_PASSWORD='your_mysql_password'
export MYSQL_DATABASE=resume_matching_db
```

**Security:** Never commit database credentials, passwords, or private configuration files to GitHub.

### 8. Download NLTK Resources

Run:

```bash
python -c "import nltk; nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

### 9. Run the Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## Testing

The project includes individual test scripts for validating core functionality:

- Resume preprocessing
- Job description skill extraction
- Resume skill matching
- TF-IDF similarity calculation
- MySQL database connectivity
- Database insertion
- Analysis history retrieval
- Transaction rollback

Run individual tests using Python:

```bash
python test_preprocessing.py
```

Replace the filename to execute another test.

---

## Future Enhancements

- Advanced NLP-based skill extraction.
- OCR support for scanned resumes.
- Semantic similarity using transformer-based models.
- Automated resume improvement recommendations.
- Resume ranking against multiple job descriptions.
- User authentication and role-based access.
- Cloud deployment and secure database hosting.

---

## Author

**Rishi Ganth S**

M.Tech – Artificial Intelligence and Machine Learning

Vellore Institute of Technology (VIT)

---

## Project Repository

GitHub: https://github.com/rishiganth25/Resume-Keyword-Matching-System

---

*This project was developed to explore NLP-based resume analysis, technical skill matching, text similarity, and database integration.*