from app.engine.phonetic import phonetic_similarity


def test_phonetic_similarity():
    score = phonetic_similarity("Smith", "Smyth")
    assert score == 1.0


def test_empty_input():
    score = phonetic_similarity("", "Smith")
    assert score == 0.0