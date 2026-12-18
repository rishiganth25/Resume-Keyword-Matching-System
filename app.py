
import streamlit as st
import pandas as pd

from modules.resume_parser import extract_resume_text
from modules.preprocessing import preprocess_resume_text

from modules.jd_analyzer import (
    extract_technical_skills,
    categorize_skills
)

from modules.resume_matcher import (
    extract_resume_skills,
    compare_skills,
    calculate_match_percentage
)

from modules.similarity_engine import analyze_similarity

from modules.database import (
    connect_db,
    save_analysis_transaction,
    get_analysis_history
)


# ==================================================
# STEP 1: PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Resume Intelligence Dashboard",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# STEP 2: CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

[data-testid="stSidebar"] {
    background-color: #101B35;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #14213D;
}

.subtitle {
    color: #64748B;
    font-size: 15px;
}

div[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E2E8F0;
    padding: 16px;
    border-radius: 12px;
}

div.stButton > button[kind="primary"] {
    background-color: #0D9488;
    border: none;
}

div.stButton > button[kind="primary"]:hover {
    background-color: #0F766E;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# STEP 3: SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    st.title("📄 Resume AI")

    st.caption("Resume Keyword Matching System")

    st.divider()

    st.subheader("Navigation")

    selected_page = st.radio(
        "Select Section",
        [
            "Dashboard",
            "Resume Analysis",
            "Analysis History",
            "About Project"
        ],
        key="navigation"
    )

    st.divider()

    st.markdown("### Technology Stack")

    st.write("🐍 Python")
    st.write("🧠 NLP")
    st.write("📊 Machine Learning")
    st.write("🗄️ MySQL")
    st.write("🌐 Streamlit")

    st.divider()

    st.caption("AI-powered resume evaluation")


# ==================================================
# STEP 4: APPLICATION HEADER
# ==================================================

st.markdown(
    '<div class="main-title">'
    'Resume Intelligence Dashboard'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Analyze resumes, identify skill gaps, and measure '
    'job-description similarity using NLP and Machine Learning.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==================================================
# STEP 5: DASHBOARD PAGE
# ==================================================

if selected_page == "Dashboard":

    st.header("📊 Dashboard Overview")

    st.write(
        "Monitor overall resume analysis performance "
        "and candidate matching statistics."
    )

    if st.button("🔄 Refresh Dashboard"):

        st.rerun()

    with st.spinner("Loading dashboard analytics..."):

        history = get_analysis_history()

    if history is None:

        st.error(
            "Unable to retrieve dashboard data. "
            "Please check your MySQL connection."
        )

    elif not history:

        st.info(
            "No analysis records available. "
            "Go to Resume Analysis to analyze your first resume."
        )

    else:

        dashboard_df = pd.DataFrame(history)

        # ------------------------------------------
        # CALCULATE DASHBOARD METRICS
        # ------------------------------------------

        total_analyses = len(dashboard_df)

        total_candidates = dashboard_df[
            "candidate_name"
        ].nunique()

        average_keyword = dashboard_df[
            "keyword_match_percentage"
        ].mean()

        average_similarity = dashboard_df[
            "tfidf_similarity_percentage"
        ].mean()

        # ------------------------------------------
        # KPI CARDS
        # ------------------------------------------

        st.subheader("Key Performance Indicators")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Analyses",
            total_analyses
        )

        col2.metric(
            "Total Candidates",
            total_candidates
        )

        col3.metric(
            "Average Keyword Match",
            f"{average_keyword:.2f}%"
        )

        col4.metric(
            "Average TF-IDF Similarity",
            f"{average_similarity:.2f}%"
        )

        st.divider()

        # ------------------------------------------
        # MATCHING PERFORMANCE CHART
        # ------------------------------------------

        st.subheader("Matching Performance")

        chart_df = dashboard_df[
            [
                "result_id",
                "keyword_match_percentage",
                "tfidf_similarity_percentage"
            ]
        ].copy()

        chart_df["result_id"] = chart_df[
            "result_id"
        ].astype(str)

        chart_df = chart_df.rename(
            columns={
                "result_id": "Analysis ID",
                "keyword_match_percentage": "Keyword Match",
                "tfidf_similarity_percentage": "TF-IDF Similarity"
            }
        )

        chart_df = chart_df.set_index("Analysis ID")

        st.bar_chart(chart_df)

        st.divider()

        # ------------------------------------------
        # RECENT ANALYSES
        # ------------------------------------------

        st.subheader("Recent Resume Analyses")

        recent_df = dashboard_df.head(5).copy()

        recent_df = recent_df.rename(
            columns={
                "result_id": "Result ID",
                "candidate_name": "Candidate",
                "job_title": "Job Title",
                "company_name": "Company",
                "keyword_match_percentage": "Keyword Match (%)",
                "tfidf_similarity_percentage": "TF-IDF Similarity (%)",
                "analyzed_at": "Analyzed At"
            }
        )

        st.dataframe(
            recent_df[
                [
                    "Result ID",
                    "Candidate",
                    "Job Title",
                    "Company",
                    "Keyword Match (%)",
                    "TF-IDF Similarity (%)",
                    "Analyzed At"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Showing the five most recent analysis records."
        )

        st.divider()

        # ------------------------------------------
        # COMPANY-WISE ANALYSIS
        # ------------------------------------------

        st.subheader("Company-wise Analysis")

        company_summary = dashboard_df.groupby(
            "company_name"
        ).agg(
            total_analyses=("result_id", "count"),
            average_keyword_match=(
                "keyword_match_percentage",
                "mean"
            )
        ).reset_index()

        company_summary = company_summary.rename(
            columns={
                "company_name": "Company",
                "total_analyses": "Total Analyses",
                "average_keyword_match": "Average Keyword Match (%)"
            }
        )

        company_summary[
            "Average Keyword Match (%)"
        ] = company_summary[
            "Average Keyword Match (%)"
        ].round(2)

        st.dataframe(
            company_summary,
            use_container_width=True,
            hide_index=True
        )


# ==================================================
# STEP 6: RESUME ANALYSIS PAGE
# ==================================================

elif selected_page == "Resume Analysis":

    st.header("📄 Resume Analysis")

    st.write(
        "Upload a candidate resume and compare it "
        "against a job description."
    )

    # ----------------------------------------------
    # CANDIDATE INFORMATION
    # ----------------------------------------------

    with st.container(border=True):

        st.subheader("1. Candidate Information")

        col1, col2 = st.columns(2)

        with col1:

            candidate_name = st.text_input(
                "Candidate Name",
                placeholder="Enter candidate name",
                key="candidate_name"
            )

        with col2:

            uploaded_file = st.file_uploader(
                "Upload Resume",
                type=["pdf", "docx"],
                key="resume_upload"
            )

        st.divider()

        # ------------------------------------------
        # JOB DESCRIPTION INFORMATION
        # ------------------------------------------

        st.subheader("2. Job Description Information")

        col3, col4 = st.columns(2)

        with col3:

            job_title = st.text_input(
                "Job Title",
                placeholder="Example: Machine Learning Engineer",
                key="job_title"
            )

        with col4:

            company_name = st.text_input(
                "Company Name",
                placeholder="Example: Codemonk",
                key="company_name"
            )

        job_description = st.text_area(
            "Paste Job Description",
            height=200,
            placeholder="Paste the complete job description here...",
            key="job_description"
        )

        analyze_button = st.button(
            "🚀 Analyze Resume",
            type="primary",
            use_container_width=True
        )

    # ----------------------------------------------
    # INPUT VALIDATION AND ANALYSIS
    # ----------------------------------------------

    if analyze_button:

        if not candidate_name.strip():

            st.error("Please enter the candidate name.")

        elif uploaded_file is None:

            st.error("Please upload your resume.")

        elif not job_title.strip():

            st.error("Please enter the job title.")

        elif not company_name.strip():

            st.error("Please enter the company name.")

        elif not job_description.strip():

            st.error("Please enter the job description.")

        else:

            try:

                with st.spinner(
                    "Analyzing resume using NLP and Machine Learning..."
                ):

                    # STEP 1: DATABASE CONNECTION

                    db_connection = connect_db()

                    if db_connection is None:

                        raise RuntimeError(
                            "Unable to connect to MySQL. "
                            "Please check your database connection."
                        )

                    db_connection.close()

                    # STEP 2: RESUME TEXT EXTRACTION

                    file_name = uploaded_file.name

                    file_type = file_name.rsplit(
                        ".", 1
                    )[-1].lower()

                    file_bytes = uploaded_file.getvalue()

                    resume_text = extract_resume_text(
                        file_bytes,
                        file_type
                    )

                    if not resume_text.strip():

                        raise ValueError(
                            "No readable text found in the resume."
                        )

                    # STEP 3: NLP PREPROCESSING

                    preprocessing_result = preprocess_resume_text(
                        resume_text
                    )

                    # STEP 4: RESUME SKILL EXTRACTION

                    resume_skills = extract_resume_skills(
                        resume_text
                    )

                    # STEP 5: JOB DESCRIPTION SKILL EXTRACTION

                    jd_skills = extract_technical_skills(
                        job_description
                    )

                    if not jd_skills:

                        raise ValueError(
                            "No recognized technical skills found "
                            "in the job description."
                        )

                    categorized_skills = categorize_skills(
                        jd_skills
                    )

                    # STEP 6: SKILL COMPARISON

                    comparison = compare_skills(
                        resume_skills,
                        jd_skills
                    )

                    matched_skills = comparison[
                        "matched_skills"
                    ]

                    missing_skills = comparison[
                        "missing_skills"
                    ]

                    # STEP 7: KEYWORD MATCH PERCENTAGE

                    keyword_percentage = calculate_match_percentage(
                        resume_skills,
                        jd_skills
                    )

                    # STEP 8: TF-IDF SIMILARITY

                    similarity_result = analyze_similarity(
                        resume_text,
                        job_description
                    )

                    similarity_percentage = similarity_result[
                        "similarity_percentage"
                    ]

                    # STEP 9: DATABASE TRANSACTION

                    database_result = save_analysis_transaction(

                        candidate_name=candidate_name.strip(),

                        file_name=file_name,

                        extracted_text=resume_text,

                        resume_skills=resume_skills,

                        job_title=job_title.strip(),

                        company_name=company_name.strip(),

                        job_description=job_description,

                        matched_skills=matched_skills,

                        missing_skills=missing_skills,

                        keyword_percentage=keyword_percentage,

                        similarity_percentage=similarity_percentage
                    )

                    if database_result is None:

                        raise RuntimeError(
                            "Database transaction failed. "
                            "All database changes have been rolled back."
                        )

                    # STEP 10: STORE RESULTS IN SESSION STATE

                    st.session_state["analysis_results"] = {

                        "candidate_name": candidate_name.strip(),

                        "file_name": file_name,

                        "job_title": job_title.strip(),

                        "company_name": company_name.strip(),

                        "resume_id": database_result["resume_id"],

                        "job_id": database_result["job_id"],

                        "result_id": database_result["result_id"],

                        "resume_skills": resume_skills,

                        "jd_skills": jd_skills,

                        "matched_skills": matched_skills,

                        "missing_skills": missing_skills,

                        "categorized_skills": categorized_skills,

                        "keyword_percentage": keyword_percentage,

                        "similarity_percentage": similarity_percentage,

                        "preprocessing_result": preprocessing_result,

                        "similarity_result": similarity_result
                    }

                st.success(
                    "Resume analysis completed successfully!"
                )

            except Exception as e:

                st.error(f"Analysis failed: {str(e)}")

    # ----------------------------------------------
    # DISPLAY ANALYSIS RESULTS
    # ----------------------------------------------

    if "analysis_results" in st.session_state:

        result = st.session_state["analysis_results"]

        st.divider()

        st.header("3. Analysis Overview")

        st.caption(
            f"Resume ID: {result['resume_id']} | "
            f"Job ID: {result['job_id']} | "
            f"Result ID: {result['result_id']}"
        )

        # ------------------------------------------
        # CANDIDATE AND JOB INFORMATION
        # ------------------------------------------

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Candidate Information")

            st.write(
                f"**Name:** {result['candidate_name']}"
            )

            st.write(
                f"**Resume:** {result['file_name']}"
            )

        with col2:

            st.subheader("Job Information")

            st.write(
                f"**Position:** {result['job_title']}"
            )

            st.write(
                f"**Company:** {result['company_name']}"
            )

        st.divider()

        # ------------------------------------------
        # KPI METRICS
        # ------------------------------------------

        st.header("4. Performance Metrics")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Keyword Match",
            f"{result['keyword_percentage']}%"
        )

        col2.metric(
            "TF-IDF Similarity",
            f"{result['similarity_percentage']}%"
        )

        col3.metric(
            "Matched Skills",
            len(result["matched_skills"])
        )

        col4.metric(
            "Missing Skills",
            len(result["missing_skills"])
        )

        # ------------------------------------------
        # MATCHING PROGRESS
        # ------------------------------------------

        st.subheader("Keyword Matching Progress")

        st.progress(
            min(
                max(result["keyword_percentage"] / 100, 0.0),
                1.0
            )
        )

        st.caption(
            f"{result['keyword_percentage']}% of recognized "
            "job description skills are present in the resume."
        )

        st.divider()

        # ------------------------------------------
        # MATCHED AND MISSING SKILLS
        # ------------------------------------------

        st.header("5. Skill Matching Analysis")

        matched_col, missing_col = st.columns(2)

        with matched_col:

            st.subheader("✅ Matched Skills")

            if result["matched_skills"]:

                for skill in result["matched_skills"]:

                    st.success(skill)

            else:

                st.info("No matching skills found.")

        with missing_col:

            st.subheader("⚠️ Missing Skills")

            if result["missing_skills"]:

                for skill in result["missing_skills"]:

                    st.warning(skill)

            else:

                st.success("No missing skills found.")

        st.divider()

        # ------------------------------------------
        # SKILL DISTRIBUTION CHART
        # ------------------------------------------

        st.header("6. Skill Distribution")

        chart_data = pd.DataFrame({
            "Skill Type": [
                "Matched Skills",
                "Missing Skills"
            ],
            "Count": [
                len(result["matched_skills"]),
                len(result["missing_skills"])
            ]
        })

        st.bar_chart(
            chart_data.set_index("Skill Type")
        )

        st.divider()

        # ------------------------------------------
        # JOB SKILL CATEGORIES
        # ------------------------------------------

        st.header("7. Job Description Skill Categories")

        for category, skills in result[
            "categorized_skills"
        ].items():

            if skills:

                with st.expander(
                    f"{category} ({len(skills)} skills)"
                ):

                    st.write(", ".join(skills))

        # ------------------------------------------
        # EXTRACTED RESUME SKILLS
        # ------------------------------------------

        st.header("8. Extracted Resume Skills")

        if result["resume_skills"]:

            st.write(
                ", ".join(result["resume_skills"])
            )

        else:

            st.info("No recognized resume skills found.")

        # ------------------------------------------
        # NLP PREPROCESSING DETAILS
        # ------------------------------------------

        with st.expander("9. NLP Preprocessing Details"):

            preprocessing = result["preprocessing_result"]

            col1, col2 = st.columns(2)

            col1.metric(
                "Original Tokens",
                len(preprocessing["tokens"])
            )

            col2.metric(
                "Filtered Tokens",
                len(preprocessing["filtered_tokens"])
            )

            col1.metric(
                "Stemmed Tokens",
                len(preprocessing["stemmed_tokens"])
            )

            col2.metric(
                "Lemmatized Tokens",
                len(preprocessing["lemmatized_tokens"])
            )

            st.write("**Cleaned Text Preview**")

            st.text(
                preprocessing["cleaned_text"][:1500]
            )

        # ------------------------------------------
        # TF-IDF DETAILS
        # ------------------------------------------

        with st.expander("10. TF-IDF Technical Details"):

            similarity = result["similarity_result"]

            st.write(
                "**TF-IDF Matrix Shape:**",
                similarity["tfidf_matrix_shape"]
            )

            st.write(
                "**Unique Features:**",
                similarity["feature_count"]
            )

            st.write(
                "**Cosine Similarity:**",
                f"{result['similarity_percentage']}%"
            )

        # ------------------------------------------
        # DATABASE CONFIRMATION
        # ------------------------------------------

        st.divider()

        st.success(
            "Analysis saved successfully. "
            "All database operations were committed in one transaction."
        )

        st.info(
            f"Resume ID: {result['resume_id']} | "
            f"Job ID: {result['job_id']} | "
            f"Result ID: {result['result_id']}"
        )


# ==================================================
# STEP 7: ANALYSIS HISTORY PAGE
# ==================================================

elif selected_page == "Analysis History":

    st.header("📊 Analysis History")

    st.write(
        "View previously analyzed resumes and their matching results."
    )

    if st.button("🔄 Refresh History"):

        st.rerun()

    with st.spinner("Retrieving analysis history from MySQL..."):

        history = get_analysis_history()

    if history is None:

        st.error(
            "Unable to retrieve analysis history. "
            "Please check MySQL."
        )

    elif not history:

        st.info("No analysis history found.")

    else:

        history_df = pd.DataFrame(history)

        st.success(
            f"Successfully retrieved {len(history_df)} analysis records."
        )

        # ------------------------------------------
        # HISTORY TABLE
        # ------------------------------------------

        st.subheader("Analysis Records")

        display_df = history_df.rename(
            columns={
                "result_id": "Result ID",
                "candidate_name": "Candidate",
                "file_name": "Resume",
                "job_title": "Job Title",
                "company_name": "Company",
                "keyword_match_percentage": "Keyword Match (%)",
                "tfidf_similarity_percentage": "TF-IDF Similarity (%)",
                "analyzed_at": "Analyzed At"
            }
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        # ------------------------------------------
        # HISTORY SUMMARY
        # ------------------------------------------

        st.subheader("History Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Analyses",
            len(history_df)
        )

        col2.metric(
            "Average Keyword Match",
            f"{history_df['keyword_match_percentage'].mean():.2f}%"
        )

        col3.metric(
            "Average TF-IDF Similarity",
            f"{history_df['tfidf_similarity_percentage'].mean():.2f}%"
        )

        st.divider()

        # ------------------------------------------
        # SCORE DISTRIBUTION
        # ------------------------------------------

        st.subheader("Matching Score Overview")

        score_data = history_df[
            [
                "result_id",
                "keyword_match_percentage",
                "tfidf_similarity_percentage"
            ]
        ].copy()

        score_data["result_id"] = score_data[
            "result_id"
        ].astype(str)

        score_data = score_data.rename(
            columns={
                "result_id": "Analysis ID",
                "keyword_match_percentage": "Keyword Match",
                "tfidf_similarity_percentage": "TF-IDF Similarity"
            }
        )

        score_data = score_data.set_index("Analysis ID")

        st.bar_chart(score_data)

        st.divider()

        # ------------------------------------------
        # CSV EXPORT
        # ------------------------------------------

        st.subheader("Export Analysis History")

        csv_data = display_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download History as CSV",
            data=csv_data,
            file_name="resume_analysis_history.csv",
            mime="text/csv"
        )


# ==================================================
# STEP 8: ABOUT PROJECT PAGE
# ==================================================

elif selected_page == "About Project":

    st.header("About the Project")

    st.write(
        """
        The Resume Keyword Matching System is an AI-powered
        application that evaluates a candidate's resume against
        a job description.

        It uses Natural Language Processing, technical skill
        extraction, keyword matching, TF-IDF vectorization,
        and cosine similarity.
        """
    )

    st.subheader("Project Modules")

    project_modules = {

        "Resume Parser":
            "Extracts text from PDF and DOCX resumes.",

        "NLP Preprocessing":
            "Cleans text, tokenizes words, removes stopwords, "
            "and performs stemming and lemmatization.",

        "Job Description Analyzer":
            "Identifies technical skills from job descriptions.",

        "Resume Matcher":
            "Compares resume skills with job requirements.",

        "Similarity Engine":
            "Calculates TF-IDF cosine similarity.",

        "Database":
            "Stores resumes, skills, job descriptions, "
            "and matching results.",

        "Streamlit Dashboard":
            "Displays analysis results and historical analytics."
    }

    for module, description in project_modules.items():

        with st.expander(module):

            st.write(description)

    st.divider()

    st.subheader("Technology Stack")

    technologies = [
        "Python",
        "Streamlit",
        "Natural Language Processing",
        "NLTK",
        "Scikit-learn",
        "TF-IDF",
        "Cosine Similarity",
        "MySQL",
        "Pandas",
        "PyMuPDF",
        "python-docx"
    ]

    for technology in technologies:

        st.write(f"• {technology}")


# ==================================================
# STEP 9: FOOTER
# ==================================================

st.divider()

st.caption(
    "Resume Keyword Matching System | "
    "Python | NLP | Machine Learning | MySQL | Streamlit"
)
