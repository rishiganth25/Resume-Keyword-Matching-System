import re

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer


# Initialize NLP tools
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

stop_words = set(stopwords.words("english"))

# Preserve negation words
stop_words.difference_update({"no", "not", "nor"})


# Step 1: Convert text to lowercase
def convert_lowercase(text):
    return text.lower()


# Step 2: Remove unwanted special characters
def clean_special_characters(text):
    text = re.sub(r"[^a-zA-Z0-9\s+#./-]", " ", text)
    return text


# Step 3: Tokenization
def tokenize_text(text):
    pattern = r"\.net|c\+\+|c#|[a-z0-9]+(?:[.+/#-][a-z0-9]+)*"
    tokens = re.findall(pattern, text.lower())
    return tokens


# Step 4: Remove stopwords
def remove_stopwords(tokens):
    filtered_tokens = []

    for word in tokens:
        if word.lower() not in stop_words:
            filtered_tokens.append(word)

    return filtered_tokens


# Step 5: Stemming
def perform_stemming(tokens):
    stemmed_tokens = []

    for word in tokens:
        stemmed_tokens.append(stemmer.stem(word))

    return stemmed_tokens


# Step 6: Lemmatization
def perform_lemmatization(tokens):
    lemmatized_tokens = []

    for word in tokens:
        lemmatized_tokens.append(lemmatizer.lemmatize(word))

    return lemmatized_tokens


# Step 7: Combined preprocessing function
def preprocess_resume_text(text):

    lowercase_text = convert_lowercase(text)

    cleaned_text = clean_special_characters(lowercase_text)

    tokens = tokenize_text(cleaned_text)

    filtered_tokens = remove_stopwords(tokens)

    stemmed_tokens = perform_stemming(filtered_tokens)

    lemmatized_tokens = perform_lemmatization(filtered_tokens)

    return {
        "cleaned_text": cleaned_text,
        "tokens": tokens,
        "filtered_tokens": filtered_tokens,
        "stemmed_tokens": stemmed_tokens,
        "lemmatized_tokens": lemmatized_tokens
    }
