from tools.probe_wall_gap_carry_geometry import score_record, word_from_gaps


def test_word_from_gaps_round_trips_length_and_weight() -> None:
    word = word_from_gaps((0, 2, 1))
    assert word == (1, 1, 0, 0, 1, 0)
    assert sum(word) == 3


def test_score_record_matches_exact_identities() -> None:
    source = {
        "ordinal": "4",
        "n": "4",
        "u": "2",
        "z": "2",
        "primitive": "True",
        "rooted_g": "[0, 2]",
        "bridge_L": "[0, 1, 0]",
        "bridge_support": "1",
        "bridge_area": "1",
        "bridge_max_height": "1",
        "first_positive_phase": "1",
    }
    row = score_record(source)
    assert row["source_identity_match"] == 1
    assert row["local_bridge_match"] == 1
    assert int(row["gap_digit_support"]) >= 1
