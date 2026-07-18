from fractions import Fraction

from tools.probe_wall_lift_gap_sharpness import gap_of, score_record


def source(gaps: list[int], *, ordinal: int = 1, primitive: bool = True) -> dict[str, str]:
    return {
        "ordinal": str(ordinal),
        "n": str(sum(gaps) + len(gaps)),
        "u": str(len(gaps)),
        "rooted_g": str(gaps),
        "primitive": str(primitive),
    }


def test_score_record_uses_exact_gap_and_skips_repetitions() -> None:
    assert score_record(source([1], primitive=False)) is None
    row = score_record(source([2, 1], ordinal=7))
    assert row is not None
    assert gap_of(row) >= Fraction(1, 5)
    assert row["ordinal"] == "7"


def test_gap_of_reconstructs_fraction() -> None:
    assert gap_of({"gap_numerator": 3, "gap_denominator": 10}) == Fraction(3, 10)
