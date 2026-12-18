
from modules.database import get_analysis_history

history = get_analysis_history()

if history is None:

    print("Failed to retrieve analysis history.")

elif not history:

    print("No analysis history found.")

else:

    print("ANALYSIS HISTORY")
    print("-" * 80)

    for record in history:

        print("Result ID:", record["result_id"])
        print("Candidate:", record["candidate_name"])
        print("Resume:", record["file_name"])
        print("Job Title:", record["job_title"])
        print("Company:", record["company_name"])
        print(
            "Keyword Match:",
            record["keyword_match_percentage"], "%"
        )
        print(
            "TF-IDF Similarity:",
            record["tfidf_similarity_percentage"], "%"
        )
        print("Analyzed At:", record["analyzed_at"])

        print("-" * 80)
