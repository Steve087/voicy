
from app.engine.intent import extract_intent


def test_play_song():
    result = extract_intent("Play Perfect by Ed Sheeran")

    assert result["intent"] == "play"
    assert result["song_title"] == "perfect"
    assert result["artist"] == "ed sheeran"


def test_add_song():
    result = extract_intent("Add Malare to my playlist")

    assert result["intent"] == "add"
    assert result["song_title"] == "malare"


def test_listen_to_song():
    result = extract_intent("I want to listen to Tum Hi Ho")

    assert result["intent"] == "play"
    assert result["song_title"] == "tum hi ho"
