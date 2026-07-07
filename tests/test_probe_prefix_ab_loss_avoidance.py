from fractions import Fraction

from tools.probe_prefix_ab_loss_avoidance import (
    parse_fraction,
    scan_seed,
    trajectory_word,
)


def test_parse_fraction_accepts_decimal_threshold() -> None:
    assert parse_fraction("0.05") == Fraction(1, 20)


def test_trajectory_word_uses_accelerated_parity_bits() -> None:
    assert trajectory_word(7, 5) == (1, 1, 1, 0, 1)


def test_scan_seed_returns_first_crossing_and_best_loss() -> None:
    result = scan_seed(
        27,
        steps=64,
        max_window_length=32,
        thresholds=(Fraction(1, 20),),
        progress_interval=0,
        stop_after_all_crossed=False,
    )

    first_crossings = [record for record in result.records if record.record_type == "first_crossing"]
    best_losses = [record for record in result.records if record.record_type == "best_loss"]

    assert result.windows_seen > 0
    assert result.comparable_windows > 0
    assert len(first_crossings) == 1
    assert len(best_losses) == 1
    assert best_losses[0].crossed
    assert Fraction(best_losses[0].loss_over_ab) >= 0
