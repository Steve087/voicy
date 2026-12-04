
from app.engine.normalizer import normalize


def generate_variants(query: str) -> list[str]:
    normalized = normalize(query)

    if not normalized:
        return []

    variants = {
        normalized,
        normalized.replace(" ", "")
    }

    return sorted(variants)
