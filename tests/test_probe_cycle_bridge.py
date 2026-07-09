"""Focused tests for the arbitrary-word cycle bridge probe."""

from fractions import Fraction

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import canonical_parity_vector, cyclic_rotations, uniform_ab_parity_vector
from tools.probe_cycle_bridge import (
    alignment_choices,
    analyze_word,
    centered_ga_minus,
    cyclic_interval_discrepancy,
    envelope_rows,
    green_reconstruct,
)
from tools.probe_floor_cokernel import exact_necklaces
from tools.probe_weighted_recovery_profiles import ab_profile_context


def test_green_reconstruction_matches_exact_profiles_exhaustively() -> None:
    mismatch_types: set[tuple[int, int]] = set()
    for n, u in ((6, 3), (7, 4), (8, 5)):
        ab_word = canonical_parity_vector(uniform_ab_parity_vector(n, u))
        for word in exact_necklaces(n, u, primitive_only=False):
            profile = cyclic_cocycle_profile(word)
            ga_choice, _, _ = alignment_choices(word, ab_word)
            aligned_ab = cyclic_rotations(ab_word)[ga_choice.rotation]
            ab_profile = cyclic_cocycle_profile(aligned_ab)
            reconstructed = green_reconstruct(
                word,
                aligned_ab,
                ab_profile=ab_profile,
            )
            expected = tuple(
                value - reference
                for value, reference in zip(
                    profile.fixed_points,
                    ab_profile.fixed_points,
                    strict=True,
                )
            )
            assert reconstructed == expected
            mismatch_types.update(
                (bit, reference) for bit, reference in zip(word, aligned_ab, strict=True) if bit != reference
            )
    assert mismatch_types == {(0, 1), (1, 0)}


def test_integer_rho_ga_alignment_matches_fraction_profile_definition() -> None:
    for n, u in ((7, 4), (8, 5)):
        ab_word = canonical_parity_vector(uniform_ab_parity_vector(n, u))
        for word in exact_necklaces(n, u, primitive_only=False):
            profile = cyclic_cocycle_profile(word)
            expected = min(
                (
                    centered_ga_minus(
                        profile,
                        cyclic_cocycle_profile(rotation),
                    ),
                    shift,
                )
                for shift, rotation in enumerate(cyclic_rotations(ab_word))
            )
            choice, _, _ = alignment_choices(word, ab_word)
            assert (choice.value, choice.rotation) == expected


def test_alignment_choices_are_metric_specific_minima() -> None:
    word = (0, 1, 1, 0, 1, 0, 1, 0)
    ab_word = canonical_parity_vector(uniform_ab_parity_vector(8, 4))
    ga_choice, hamming_choice, discrepancy_choice = alignment_choices(word, ab_word)

    hamming_values = [
        sum(left != right for left, right in zip(word, rotation, strict=True)) for rotation in cyclic_rotations(ab_word)
    ]
    discrepancy_values = [cyclic_interval_discrepancy(word, rotation) for rotation in cyclic_rotations(ab_word)]
    assert hamming_choice.value == min(hamming_values)
    assert hamming_choice.rotation == hamming_values.index(min(hamming_values))
    assert discrepancy_choice.value == min(discrepancy_values)
    assert discrepancy_choice.rotation == discrepancy_values.index(min(discrepancy_values))
    assert isinstance(ga_choice.value, Fraction)


def test_ab_word_has_zero_loss_and_zero_aligned_defects() -> None:
    ab_word = canonical_parity_vector(uniform_ab_parity_vector(8, 5))
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    record = analyze_word(
        ab_word,
        source="test",
        ab_word=ab_word,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
    )
    assert record.floor_loss == "0/1"
    assert record.normalized_floor_loss == "0/1"
    assert record.ga_minus == "0/1"
    assert record.hamming_distance == 0
    assert record.exchange_distance == 0
    assert record.cyclic_interval_discrepancy == 0
    assert record.green_exact_match == 1


def test_envelope_rows_use_all_words_at_or_above_threshold() -> None:
    ab_word = canonical_parity_vector(uniform_ab_parity_vector(8, 5))
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    records = [
        analyze_word(
            word,
            source="test",
            ab_word=ab_word,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
        )
        for word in exact_necklaces(8, 5, primitive_only=False)
    ]
    rows = envelope_rows(records)
    assert rows[0]["discrepancy_at_least"] == 0
    assert rows[0]["eligible_count"] == len(records)
    assert rows[-1]["eligible_count"] > 0
    assert all(left["eligible_count"] >= right["eligible_count"] for left, right in zip(rows, rows[1:], strict=False))
