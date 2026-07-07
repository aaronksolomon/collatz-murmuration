from fractions import Fraction

from tools.probe_prefix_ab_handoff_falsifier import (
    residue_agreement_bits,
    select_records_for_seed,
    trajectory,
)


def test_trajectory_returns_values_and_bits() -> None:
    values, bits = trajectory(7, 4)

    assert bits == (1, 1, 1, 0)
    assert values[:3] == (7, 11, 17)


def test_residue_agreement_bits_counts_low_shared_bits() -> None:
    assert residue_agreement_bits(0b101000, 0b001000, max_bits=6) == 5
    assert residue_agreement_bits(0b101001, 0b001000, max_bits=6) == 0
    assert residue_agreement_bits(0b101000, 0b101000, max_bits=6) == 6


def test_select_records_residue_matches_actual_local_start() -> None:
    summary, records, _pairs = select_records_for_seed(
        27,
        steps=64,
        max_window_length=32,
        min_ratio=Fraction(1, 2),
        max_hamming=2,
        max_records=20,
        progress_interval=0,
    )

    assert summary.windows_seen > 0
    assert records
    assert all(record.residue_match for record in records)
