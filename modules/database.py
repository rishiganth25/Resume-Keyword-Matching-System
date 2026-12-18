
import os
import json
import mysql.connector
from mysql.connector import Error


# ==========================================
# STEP 1: CONNECT TO MYSQL
# ==========================================
def connect_db():

    try:
        connection = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "localhost"),
            port=int(os.getenv("MYSQL_PORT", "3306")),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE", "resume_matching_db")
        )

        return connection

    except Error as e:
        print("MySQL connection failed:", e)
        return None


# ==========================================
# STEP 2: SAVE COMPLETE ANALYSIS
# ALL OPERATIONS USE ONE TRANSACTION
# ==========================================

def save_analysis_transaction(
    candidate_name,
    file_name,
    extracted_text,
    resume_skills,
    job_title,
    company_name,
    job_description,
    matched_skills,
    missing_skills,
    keyword_percentage,
    similarity_percentage
):

    connection = connect_db()

    if connection is None:
        return None

    cursor = None

    try:

        cursor = connection.cursor()

        # Start transaction
        connection.start_transaction()

        # ==================================
        # 1. GET OR CREATE RESUME
        # ==================================

        query = """
            SELECT resume_id
            FROM resumes
            WHERE candidate_name = %s
            AND file_name = %s
            AND extracted_text = %s
            ORDER BY resume_id ASC
            LIMIT 1
        """

        cursor.execute(
            query,
            (candidate_name, file_name, extracted_text)
        )

        result = cursor.fetchone()

        if result:

            resume_id = result[0]

            print("Existing resume found.")

        else:

            query = """
                INSERT INTO resumes
                (candidate_name, file_name, extracted_text)
                VALUES (%s, %s, %s)
            """

            cursor.execute(
                query,
                (candidate_name, file_name, extracted_text)
            )

            resume_id = cursor.lastrowid

            print("New resume inserted.")


        # ==================================
        # 2. INSERT MISSING RESUME SKILLS
        # ==================================

        query = """
            SELECT skill_name
            FROM resume_skills
            WHERE resume_id = %s
        """

        cursor.execute(query, (resume_id,))

        existing_skills = {
            row[0].lower()
            for row in cursor.fetchall()
        }

        new_skills = [
            (resume_id, skill)
            for skill in resume_skills
            if skill.lower() not in existing_skills
        ]

        if new_skills:

            query = """
                INSERT INTO resume_skills
                (resume_id, skill_name)
                VALUES (%s, %s)
            """

            cursor.executemany(query, new_skills)

            print("New resume skills inserted.")

        else:

            print("Resume skills already exist.")


        # ==================================
        # 3. GET OR CREATE JOB DESCRIPTION
        # ==================================

        query = """
            SELECT job_id
            FROM job_descriptions
            WHERE job_title = %s
            AND company_name = %s
            AND job_description = %s
            ORDER BY job_id ASC
            LIMIT 1
        """

        cursor.execute(
            query,
            (job_title, company_name, job_description)
        )

        result = cursor.fetchone()

        if result:

            job_id = result[0]

            print("Existing job description found.")

        else:

            query = """
                INSERT INTO job_descriptions
                (job_title, company_name, job_description)
                VALUES (%s, %s, %s)
            """

            cursor.execute(
                query,
                (job_title, company_name, job_description)
            )

            job_id = cursor.lastrowid

            print("New job description inserted.")


        # ==================================
        # 4. INSERT OR UPDATE MATCHING RESULT
        # ==================================

        query = """
            SELECT result_id
            FROM matching_results
            WHERE resume_id = %s
            AND job_id = %s
            ORDER BY result_id ASC
            LIMIT 1
        """

        cursor.execute(query, (resume_id, job_id))

        result = cursor.fetchone()

        matched_json = json.dumps(matched_skills)
        missing_json = json.dumps(missing_skills)

        if result:

            result_id = result[0]

            query = """
                UPDATE matching_results
                SET matched_skills = %s,
                    missing_skills = %s,
                    keyword_match_percentage = %s,
                    tfidf_similarity_percentage = %s,
                    analyzed_at = CURRENT_TIMESTAMP
                WHERE result_id = %s
            """

            values = (
                matched_json,
                missing_json,
                keyword_percentage,
                similarity_percentage,
                result_id
            )

            cursor.execute(query, values)

            print("Existing matching result updated.")

        else:

            query = """
                INSERT INTO matching_results (
                    resume_id,
                    job_id,
                    matched_skills,
                    missing_skills,
                    keyword_match_percentage,
                    tfidf_similarity_percentage
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                resume_id,
                job_id,
                matched_json,
                missing_json,
                keyword_percentage,
                similarity_percentage
            )

            cursor.execute(query, values)

            result_id = cursor.lastrowid

            print("New matching result inserted.")


        # ==================================
        # 5. COMMIT TRANSACTION
        # ==================================

        connection.commit()

        print("All database operations committed successfully.")

        return {
            "resume_id": resume_id,
            "job_id": job_id,
            "result_id": result_id
        }


    except Exception as e:

        # Roll back all changes if any operation fails
        connection.rollback()

        print("Database transaction failed:", e)

        return None


    finally:

        if cursor:
            cursor.close()

        connection.close()


# ==========================================
# STEP 3: RETRIEVE RESUME TEXT
# ==========================================

def get_resume_text(resume_id):

    connection = connect_db()

    if connection is None:
        return None

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
            SELECT extracted_text
            FROM resumes
            WHERE resume_id = %s
        """

        cursor.execute(query, (resume_id,))

        result = cursor.fetchone()

        return result[0] if result else None

    except Error as e:

        print("Resume retrieval error:", e)

        return None

    finally:

        if cursor:
            cursor.close()

        connection.close()


# ==========================================
# STEP 4: RETRIEVE JOB DESCRIPTION
# ==========================================

def get_job_description(job_id):

    connection = connect_db()

    if connection is None:
        return None

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
            SELECT job_description
            FROM job_descriptions
            WHERE job_id = %s
        """

        cursor.execute(query, (job_id,))

        result = cursor.fetchone()

        return result[0] if result else None

    except Error as e:

        print("Job retrieval error:", e)

        return None

    finally:

        if cursor:
            cursor.close()

        connection.close()


# ==========================================
# STEP 5: RETRIEVE ANALYSIS HISTORY
# ==========================================

def get_analysis_history():

    connection = connect_db()

    if connection is None:
        return None

    cursor = None

    try:

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                mr.result_id,
                r.candidate_name,
                r.file_name,
                jd.job_title,
                jd.company_name,
                mr.keyword_match_percentage,
                mr.tfidf_similarity_percentage,
                mr.analyzed_at

            FROM matching_results mr

            INNER JOIN resumes r
                ON mr.resume_id = r.resume_id

            INNER JOIN job_descriptions jd
                ON mr.job_id = jd.job_id

            ORDER BY mr.analyzed_at DESC
        """

        cursor.execute(query)

        results = cursor.fetchall()

        return results

    except Error as e:

        print("Analysis history retrieval error:", e)

        return None

    finally:

        if cursor:
            cursor.close()

        connection.close()
