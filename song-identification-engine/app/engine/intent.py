
import re


def extract_intent(query: str) -> dict:
    text = query.lower().strip()

    # Identify user action
    if re.search(r"\b(add|save)\b", text):
        intent = "add"
    elif re.search(r"\b(play|listen)\b", text):
        intent = "play"
    else:
        intent = "search"

    # Remove common command phrases
    patterns = [
    r"\bi want to listen to\b",
    r"\bi want to hear\b",
    r"\blisten to\b",
    r"\bplease\b",
    r"\bplay\b",
    r"\badd\b",
    r"\bsave\b",
    r"\bput\b",
    r"\bto my playlist\b",
    r"\bto playlist\b",
]

    cleaned = text

    for pattern in patterns:
        cleaned = re.sub(pattern, " ", cleaned)

    # Extract artist if query contains "by"
    artist = None

    if " by " in cleaned:
        parts = cleaned.split(" by ", 1)
        cleaned = parts[0]
        artist = parts[1].strip()

    song_title = re.sub(r"\s+", " ", cleaned).strip()

    return {
        "intent": intent,
        "song_title": song_title,
        "artist": artist
    }
