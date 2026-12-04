from metaphone import doublemetaphone
from app.engine.normalizer import normalize


def phonetic_similarity(query: str, candidate: str) -> float:
    query = normalize(query)
    candidate = normalize(candidate)

    if not query or not candidate:
        return 0.0

    query_codes = set(filter(None, doublemetaphone(query)))
    candidate_codes = set(filter(None, doublemetaphone(candidate)))

    if not query_codes or not candidate_codes:
        return 0.0

    return 1.0 if query_codes.intersection(candidate_codes) else 0.0