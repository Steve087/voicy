
from app.engine.normalizer import normalize


def evaluate_confidence(results: list, query: str) -> dict:

    if not results:
        return {"action": "no_match"}

    best = results[0]
    best_score = best["title_score"]

    second_score = (
        results[1]["title_score"]
        if len(results) > 1
        else 0
    )

    margin = best_score - second_score
    query_length = len(normalize(query).replace(" ", ""))

    # Reject very weak matches
    if best_score < 0.60:
        return {"action": "no_match"}

    # Automatically select only sufficiently strong matches
    if (
        best_score >= 0.90
        and margin >= 0.12
        and query_length >= 6
    ):
        return {
            "action": "auto_add",
            "selected": best["song"],
            "similarity": round(best_score, 3)
        }

    # Ask the user when identification is uncertain
    return {
        "action": "ask_confirmation",
        "candidates": results[:3],
        "similarity": round(best_score, 3)
    }
