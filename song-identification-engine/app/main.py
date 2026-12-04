
from app.data.songs import SONGS
from app.engine.matcher import match_songs
from app.engine.confidence import evaluate_confidence
from app.speech.transcriber import transcribe_english
from app.engine.intent import extract_intent


def identify_song(query: str) -> dict:
    if not query.strip():
        return {"action": "no_match"}

    parsed = extract_intent(query)

    song_query = parsed["song_title"]
    intent = parsed["intent"]

    results = match_songs(song_query, SONGS)
    decision = evaluate_confidence(results, song_query)

    decision["intent"] = intent
    decision["original_query"] = query

    return decision

def identify_from_audio(audio_path: str) -> dict:
    transcription = transcribe_english(audio_path)

    print("\nRecognized speech:", transcription["text"])

    result = identify_song(transcription["text"])

    return result


if __name__ == "__main__":
    print("\n===== SongSense =====")
    print("Voice-based Song Identification Engine")
    print("Type 'exit' to quit.")

    while True:
        query = input("\nEnter song name: ").strip()

        if query.lower() == "exit":
            print("Exiting SongSense...")
            break

        result = identify_song(query)

        if result["action"] == "auto_add":
            song = result["selected"]

            print("\nSong identified!")
            print("Title:", song["name"])
            print("Artist:", ", ".join(song["artists"]))
            print("Album:", song["album"])
            print("Similarity:", result["similarity"])
            print("Action: Automatically selected")

        elif result["action"] == "ask_confirmation":
            print("\nMultiple possible matches:")

            for index, candidate in enumerate(
                result["candidates"], start=1
            ):
                song = candidate["song"]

                print(
                    f"{index}. {song['name']} "
                    f"- {', '.join(song['artists'])} "
                    f"(Similarity: {candidate['title_score']})"
                )

            print("Action: User confirmation required")

        else:
            print("\nNo matching song found.")

print("\n===== Voice Identification Test =====")

result = identify_from_audio("test_english.mp3")
print("\nIdentification result:", result)
