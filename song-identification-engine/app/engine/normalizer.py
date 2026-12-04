
import re
import unicodedata
from unidecode import unidecode


def normalize(text: str) -> str:
    # Standardize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Convert to lowercase
    text = text.lower()

    # Convert Unicode characters into ASCII approximations
    text = unidecode(text)

    # Remove special characters
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text
