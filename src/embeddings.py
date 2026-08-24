
from sentence_transformers import SentenceTransformer


def get_embedding_model():
    return SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )
