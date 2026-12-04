
from functools import lru_cache

import torch
import whisper


@lru_cache(maxsize=1)
def load_model():
    device = "cuda" if torch.cuda.is_available() else "cpu"

    print(f"Loading Whisper on {device}...")

    return whisper.load_model("small", device=device)


def transcribe_english(audio_path: str) -> dict:
    model = load_model()

    result = model.transcribe(
        audio_path,
        language="en",
        task="transcribe",
        fp16=torch.cuda.is_available(),
        temperature=0
    )

    return {
        "text": result["text"].strip(),
        "language": result["language"]
    }
