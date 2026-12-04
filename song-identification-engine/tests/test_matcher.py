
from app.data.songs import SONGS
from app.engine.matcher import match_songs
from app.engine.confidence import evaluate_confidence


def test_exact_match():
    results = match_songs("Malare", SONGS)
    assert results[0]["song"]["id"] == "track_002"


def test_spelling_variation():
    results = match_songs("Pavizhamazha", SONGS)
    assert results[0]["song"]["id"] == "track_001"


def test_clear_exact_match_auto_add():
    results = match_songs("Malare", SONGS)
    decision = evaluate_confidence(results, "Malare")
    assert decision["action"] == "auto_add"


def test_short_fragment_requires_confirmation():
    results = match_songs("vasee", SONGS)
    decision = evaluate_confidence(results, "vasee")
    assert decision["action"] == "ask_confirmation"


def test_unknown_song():
    results = match_songs("xyz", SONGS)
    decision = evaluate_confidence(results, "xyz")
    assert decision["action"] == "no_match"
    
def test_pronunciation_variation():
    results = match_songs("Pavisha Mazha", SONGS)

    assert results[0]["song"]["id"] == "track_001"