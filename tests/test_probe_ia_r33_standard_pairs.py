from collatz.christoffel import AffineWordSummary, concatenate_summaries
from tools.probe_ia_r33_standard_pairs import node_record


def test_r33_node_record_classifies_base_update() -> None:
    left = AffineWordSummary(1, 1, 1)
    right = concatenate_summaries(left, AffineWordSummary(2, 1, 1))
    record = node_record(5, 3, 1, "right_update", left, right)
    assert record.n_u == 1
    assert record.n_v == 3
    assert record.disposition in {
        "b_nonzero",
        "no_modulus_domination",
        "no_odd_count_domination",
        "r33_divisibility_survives",
        "size_exclusion",
    }
