
import sys

from app.speech.transcriber import transcribe_english


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m app.speech.transcribe_file <audio_file>")
        sys.exit(1)

    audio_path = sys.argv[1]

    result = transcribe_english(audio_path)

    print("\n===== SongSense Transcription =====")
    print("Language:", result["language"])
    print("Recognized text:", result["text"])
