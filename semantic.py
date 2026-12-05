from functools import lru_cache
from sentence_transformers import SentenceTransformer
import numpy as np

@lru_cache(maxsize=1)
def obtener_modelo():
    return SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

def similitud_semantica(query, documents):
    if not documents:
        return np.array([])
    model = obtener_modelo()
    vectors = model.encode([query] + documents, normalize_embeddings=True)
    return np.clip(vectors[1:] @ vectors[0], 0, 1)
