
from modules.database import connect_db
import uuid

# Generate unique test values so existing records are untouched.
test_id = str(uuid.uuid4())

candidate_name = "ROLLBACK_TEST_" + test_id
file_name = "rollback_test.pdf"
job_title = "ROLLBACK_TEST_JOB"
company_name = "ROLLBACK_TEST_COMPANY"
job_description = "Temporary job description for rollback testing."

connection = connect_db()

if connection is None:
    print("Database connection failed.")
    raise SystemExit

cursor = None

try:
    cursor = connection.cursor()

    # Start a transaction
    connection.start_transaction()

    # STEP 1: Insert temporary resume
    cursor.execute(
        """
        INSERT INTO resumes
        (candidate_name, file_name, extracted_text)
        VALUES (%s, %s, %s)
        """,
        (candidate_name, file_name, "Temporary resume text")
    )

    print("Temporary resume inserted.")

    # STEP 2: Insert temporary job description
    cursor.execute(
        """
        INSERT INTO job_descriptions
        (job_title, company_name, job_description)
        VALUES (%s, %s, %s)
        """,
        (job_title, company_name, job_description)
    )

    print("Temporary job description inserted.")

    # STEP 3: Deliberately trigger a database error
    print("Simulating a database error...")

    cursor.execute("INSERT INTO invalid_test_table VALUES (1)")

    # This should never execute
    connection.commit()

except Exception as e:

    print("Expected database error:", e)

    # Roll back all uncommitted inserts
    connection.rollback()

    print("Transaction rolled back.")

finally:

    if cursor:
        cursor.close()

    connection.close()


# STEP 4: Verify whether the records were rolled back
verify_connection = connect_db()

if verify_connection is None:
    print("Could not connect for rollback verification.")
    raise SystemExit

verify_cursor = None

try:
    verify_cursor = verify_connection.cursor()

    verify_cursor.execute(
        """
        SELECT COUNT(*)
        FROM resumes
        WHERE candidate_name = %s
        AND file_name = %s
        """,
        (candidate_name, file_name)
    )

    resume_count = verify_cursor.fetchone()[0]

    verify_cursor.execute(
        """
        SELECT COUNT(*)
        FROM job_descriptions
        WHERE job_title = %s
        AND company_name = %s
        AND job_description = %s
        """,
        (job_title, company_name, job_description)
    )

    job_count = verify_cursor.fetchone()[0]

    print("\n--- ROLLBACK VERIFICATION ---")
    print("Temporary resume records:", resume_count)
    print("Temporary job records:", job_count)

    if resume_count == 0 and job_count == 0:
        print("SUCCESS: Transaction rollback verified.")
    else:
        print("FAILED: Temporary records still exist.")

finally:

    if verify_cursor:
        verify_cursor.close()

    verify_connection.close()
