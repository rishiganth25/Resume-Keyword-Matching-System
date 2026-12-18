
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Step 1: Convert text into TF-IDF vectors
def calculate_tfidf(resume_text, job_description):

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    return tfidf_matrix, vectorizer


# Step 2: Calculate cosine similarity
def calculate_cosine_similarity(tfidf_matrix):

    similarity_matrix = cosine_similarity(tfidf_matrix)

    similarity_score = similarity_matrix[0][1]

    return round(similarity_score * 100, 2)


# Step 3: Complete similarity analysis
def analyze_similarity(resume_text, job_description):

    tfidf_matrix, vectorizer = calculate_tfidf(
        resume_text,
        job_description
    )

    similarity_score = calculate_cosine_similarity(tfidf_matrix)

    return {
        "similarity_percentage": similarity_score,
        "tfidf_matrix_shape": tfidf_matrix.shape,
        "feature_count": len(vectorizer.get_feature_names_out())
    }
