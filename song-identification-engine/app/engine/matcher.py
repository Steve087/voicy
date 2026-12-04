
from rapidfuzz import fuzz

from app.engine.normalizer import normalize
from app.engine.query_expansion import generate_variants
from app.engine.phonetic import phonetic_similarity


def similarity(query: str, candidate: str) -> float:
    q = normalize(query)
    c = normalize(candidate)

    if not q or not c:
        return 0.0

    fuzzy_score = max(
        fuzz.ratio(q, c),
        fuzz.token_sort_ratio(q, c),
        fuzz.WRatio(q, c)
    ) / 100

    phonetic_score = phonetic_similarity(q, c)

    # Fuzzy matching remains the primary signal.
    combined_score = max(
        fuzzy_score,
        fuzzy_score * 0.85 + phonetic_score * 0.15
    )

    return round(combined_score, 3)


def match_songs(query: str, songs: list) -> list:
    variants = generate_variants(query)

    if not variants:
        return []

    results = []

    for song in songs:
        candidates = [song["name"]] + song.get("aliases", [])

        title_score = max(
            similarity(variant, candidate)
            for variant in variants
            for candidate in candidates
        )

        results.append({
            "song": song,
            "title_score": title_score
        })

    return sorted(
        results,
        key=lambda item: item["title_score"],
        reverse=True
    )
