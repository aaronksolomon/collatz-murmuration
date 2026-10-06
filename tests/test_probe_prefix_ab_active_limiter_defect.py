from fractions import Fraction

from collatz.prefix_ceiling import EffectiveCeilingWindow, effective_no_drop_ceiling
from tools.probe_prefix_ab_active_limiter_defect import (
    best_ab_envelope,
    build_record,
    prefix_width,
    scan_seed,
    trajectory,
    transport_defect,
)


def test_best_ab_envelope_returns_active_limiter_times() -> None:
    envelope = best_ab_envelope(8, 5)

    assert envelope is not None
    assert envelope.word[-1] == 0
    assert envelope.active_times


def test_ab_word_has_zero_active_and_migration_defect() -> None:
    envelope = best_ab_envelope(8, 5)
    assert envelope is not None
    ceiling = effective_no_drop_ceiling(envelope.word)
    assert ceiling is not None
    window = EffectiveCeilingWindow(kind="window", start=0, stop=8, ceiling=ceiling)
    values = (1,) * 9

    record = build_record(seed=1, steps=8, values=values, window=window, envelope=envelope)

    assert record.split_valid
    assert record.actual_loss == "0/1"
    assert record.active_defect == "0/1"
    assert record.migration_defect == "0/1"
    assert record.limiter_overlap


def test_transport_and_prefix_width_are_zero_on_identical_words() -> None:
    word = (1, 0, 1, 0)

    assert transport_defect(word, word) == 0
    assert prefix_width(word) == Fraction(1, 2)


def test_scan_seed_streams_selected_records() -> None:
    summary, records = scan_seed(
        27,
        steps=64,
        max_window_length=32,
        min_ratio=Fraction(1, 2),
        max_hamming=2,
        min_length=1,
        min_loss_over_ab=Fraction(0),
        require_valid_split=False,
        require_lossy=False,
        selection_mode="first",
        max_records=20,
        progress_interval=0,
    )

    assert summary.windows_seen > 0
    assert records
    assert summary.selected_windows == len(records)
    assert all(record.active_total_count > 0 for record in records)


def test_trajectory_returns_expected_accelerated_prefix() -> None:
    values, bits = trajectory(7, 4)

    assert bits == (1, 1, 1, 0)
    assert values == (7, 11, 17, 26, 13)
