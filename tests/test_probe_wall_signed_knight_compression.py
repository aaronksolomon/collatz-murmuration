from tools.probe_wall_signed_knight_compression import derivative_support, score_record


def test_derivative_support_collects_adjacent_cancellation() -> None:
    assert derivative_support((1, 1, 1), (0, 0, 0)) == 2
    assert derivative_support((1, -1, 0), (0, 0, 0)) == 3


def test_score_record_emits_coprime_metrics() -> None:
    source = {
        "ordinal": "3",
        "n": "5",
        "u": "2",
        "rooted_g": "[0, 3]",
        "bridge_L": "[0, 1, 0]",
        "bridge_support": "1",
        "bridge_max_height": "1",
    }
    row = score_record(source)
    assert row is not None
    assert row["unsigned_polynomial_support"] == 2
    assert int(row["signed_derivative_support"]) >= 0
