
from modules.preprocessing import preprocess_resume_text


sample_text = """
I am skilled in Python and SQL.
I have experience in Machine Learning
and Power BI.

I also have knowledge of C++, C#, .NET,
Node.js, Data Analytics and Deep Learning.
"""


# Execute the complete preprocessing pipeline
result = preprocess_resume_text(sample_text)


# Display results
print("\n========== NLP PREPROCESSING RESULTS ==========")

print("\n1. Original Text:")
print(sample_text)

print("\n2. Cleaned Text:")
print(result["cleaned_text"])

print("\n3. Tokens:")
print(result["tokens"])

print("\n4. After Stopword Removal:")
print(result["filtered_tokens"])

print("\n5. After Stemming:")
print(result["stemmed_tokens"])

print("\n6. After Lemmatization:")
print(result["lemmatized_tokens"])

print("\n========== PREPROCESSING COMPLETED ==========")
