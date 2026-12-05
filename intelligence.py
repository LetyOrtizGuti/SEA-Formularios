from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from semantic import similitud_semantica
import numpy as np

def buscar_perfiles(query, profiles, profile_type="Todos"):
    if not query.strip():
        return []
    if profile_type != "Todos":
        profiles = [p for p in profiles if p["type"] == profile_type]
    if not profiles:
        return []
    documents = [" ".join(str(p.get(k) or "") for k in ("university", "degree", "description")) for p in profiles]
    vectorizer = TfidfVectorizer(lowercase=True, strip_accents="unicode", ngram_range=(1,2))
    vectors = vectorizer.fit_transform([query] + documents)
    lexical = cosine_similarity(vectors[0:1], vectors[1:])[0]
    semantic = similitud_semantica(query, documents)
    scores = 0.3 * lexical + 0.7 * semantic
    results = []
    for profile, lex, sem, score in zip(profiles, lexical, semantic, scores):
        if score < 0.20:
            continue
        result = profile.copy()
        result["score"] = round(float(score) * 100, 1)
        result["lexical_score"] = round(float(lex) * 100, 1)
        result["semantic_score"] = round(float(sem) * 100, 1)
        results.append(result)
    return sorted(results, key=lambda p: p["score"], reverse=True)[:10]
