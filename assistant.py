import re
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download("stopwords", quiet=True)
from nltk.corpus import stopwords

STOPWORDS = set(stopwords.words("english"))


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    words = text.split()
    words = [word for word in words if word not in STOPWORDS]
    return " ".join(words)


def search_knowledge(query: str, knowledge_rows: list):
    """
    knowledge_rows format:
    [(id, title, content, category, created_at), ...]
    """
    if not knowledge_rows:
        return None, []

    documents = []
    meta = []

    for row in knowledge_rows:
        note_id, title, content, category, created_at = row
        combined_text = f"{title} {content} {category if category else ''}"
        documents.append(clean_text(combined_text))
        meta.append({
            "id": note_id,
            "title": title,
            "content": content,
            "category": category,
            "created_at": created_at
        })

    query_clean = clean_text(query)

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents + [query_clean])

    query_vector = tfidf_matrix[-1]
    doc_vectors = tfidf_matrix[:-1]

    similarities = cosine_similarity(query_vector, doc_vectors)[0]

    ranked = sorted(
        zip(meta, similarities),
        key=lambda x: x[1],
        reverse=True
    )

    best_match = ranked[0] if ranked else None
    top_matches = ranked[:5]

    return best_match, top_matches