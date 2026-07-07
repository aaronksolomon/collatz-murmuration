from fractions import Fraction

from tools.probe_prefix_ab_effective_loss import (
    build_loss_record,
    hamming_distance,
    nearest_ab_rotation,
)


def test_hamming_distance_requires_equal_length() -> None:
    assert hamming_distance((1, 0, 1), (1, 1, 1)) == 1


def test_nearest_ab_rotation_finds_exact_ab_word() -> None:
    distance, word, _shift = nearest_ab_rotation((1, 1, 0, 1, 1, 0, 1, 0), 5)

    assert distance == 0
    assert word == (1, 1, 0, 1, 1, 0, 1, 0)


def test_build_loss_record_compares_effective_window_to_ab() -> None:
    record = build_loss_record(
        {
            "source": "effective_window_best",
            "label": "seed_100_steps_10",
            "start": "0",
            "stop": "8",
            "length": "8",
            "odd_steps": "5",
            "ceiling": "319/13",
            "word": "11011010",
            "limiting_prefix_length": "8",
            "limiting_prefix_word": "11011010",
        }
    )

    assert record is not None
    assert record.ab_ceiling == "319/13"
    assert record.loss == "0/1"
    assert Fraction(record.trajectory_over_ab) == 1
    assert record.rotation_match
    assert record.min_ab_hamming == 0
