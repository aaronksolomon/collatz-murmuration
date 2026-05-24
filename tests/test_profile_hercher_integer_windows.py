from pathlib import Path

from tools.profile_hercher_integer_windows import (
    actual_odd_reciprocal_sum,
    discover_paths,
    profile_window,
    residual_for_window,
)
from tools.rescore_integer_near_cycle_frontiers import SavedNearReturn, rescore_record


def test_actual_odd_reciprocal_sum_uses_non_endpoint_values() -> None:
    assert actual_odd_reciprocal_sum((19, 29, 44, 22, 11, 17)) == (
        __import__("fractions").Fraction(1, 19)
        + __import__("fractions").Fraction(1, 29)
        + __import__("fractions").Fraction(1, 11)
    )


def test_profile_window_matches_small_saved_near_return() -> None:
    saved = SavedNearReturn(
        source=Path("unit.md"),
        seed=19,
        left_index=0,
        right_index=5,
        left_value=19,
        right_value=17,
        stop_below=1,
    )
    window = rescore_record(saved)
    assert window is not None

    profile = profile_window(window)

    assert profile.row == (5, 3)
    assert profile.local_minima == 1
    assert residual_for_window(window) == -64
    assert profile.residual_bits == 7
    assert profile.return_bits > 3
    assert profile.actual_normalized_odd_load > 0


def test_discover_paths_expands_markdown_reports(tmp_path: Path) -> None:
    report = tmp_path / "report.md"
    ignored = tmp_path / "ignored.txt"
    report.write_text("")
    ignored.write_text("")

    assert discover_paths((tmp_path,)) == (report,)
