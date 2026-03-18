from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from functools import lru_cache


@lru_cache(maxsize=1)
def get_model() -> SentenceTransformer:
    """
    Load and cache the sentence transformer model.
    """

    return SentenceTransformer("all-MiniLM-L6-v2")


def calculate_semantic_similarity(resume_text: str, job_text: str) -> float:
    """
    Calculate semantic similarity between resume text and job description
    using sentence embeddings and cosine similarity.
    """

    if not resume_text.strip() or not job_text.strip():
        return 0.0
    model = get_model()
    text_embeddings = model.encode([resume_text, job_text])
    resume_vector = text_embeddings[0].reshape(1, -1)
    job_vector = text_embeddings[1].reshape(1, -1)

    similarity = cosine_similarity(resume_vector, job_vector)[0][0]
    return float(similarity * 100) # Convert similarity to percentage scale (0–100)