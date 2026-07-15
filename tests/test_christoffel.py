import pytest

from collatz.christoffel import (
    AffineWordSummary,
    concatenate_summaries,
    lower_mechanical_parity_summary,
    mechanical_ab_numerator,
    mechanical_ab_numerator_mod,
    mechanical_interval_weight_sum,
    minimum_eligible_singleton,
    repeat_summary,
)
from collatz.cycles import cyclic_numerator


def expanded_lower_mechanical_word(odd_steps: int, zero_steps: int) -> tuple[int, ...]:
    length = odd_steps + zero_steps
    one_positions = {(phase * length) // odd_steps for phase in range(odd_steps)}
    return tuple(int(position in one_positions) for position in range(length))


def test_affine_summary_concatenation_and_repetition() -> None:
    left_word = (1, 0, 1)
    right_word = (1, 0)
    left = AffineWordSummary(len(left_word), sum(left_word), cyclic_numerator(left_word))
    right = AffineWordSummary(len(right_word), sum(right_word), cyclic_numerator(right_word))

    combined = concatenate_summaries(left, right)
    assert combined.numerator == cyclic_numerator(left_word + right_word)

    repeated = repeat_summary(left, 5)
    assert repeated.numerator == cyclic_numerator(left_word * 5)
    assert repeat_summary(left, 0) == AffineWordSummary(0, 0, 0)


def test_compressed_christoffel_summary_matches_expansion() -> None:
    for odd_steps in range(2, 18):
        for zero_steps in range(1, odd_steps + 1):
            word = expanded_lower_mechanical_word(odd_steps, zero_steps)
            summary = lower_mechanical_parity_summary(odd_steps, zero_steps)
            assert summary.length == len(word)
            assert summary.odd_steps == sum(word)
            assert summary.numerator == cyclic_numerator(word)
            assert mechanical_ab_numerator(odd_steps, zero_steps) == cyclic_numerator(word)


def test_modular_evaluation_matches_exact_numerator() -> None:
    for odd_steps, zero_steps in ((5, 2), (8, 5), (15, 9), (21, 13)):
        exact = mechanical_ab_numerator(odd_steps, zero_steps)
        for modulus in (7, 19, 257, 1009):
            assert mechanical_ab_numerator_mod(odd_steps, zero_steps, modulus) == exact % modulus


def test_compressed_interval_weight_sums_match_explicit_weights() -> None:
    for odd_steps in range(2, 16):
        for zero_steps in range(1, odd_steps + 1):
            weights = tuple(
                2 ** (phase + (phase * zero_steps) // odd_steps) * 3 ** (odd_steps - 1 - phase)
                for phase in range(odd_steps)
            )
            for start in range(odd_steps):
                for stop in range(start + 1, odd_steps + 1):
                    expected = sum(weights[start:stop])
                    assert (
                        mechanical_interval_weight_sum(
                            odd_steps,
                            zero_steps,
                            start,
                            stop,
                        )
                        == expected
                    )
                    assert (
                        mechanical_interval_weight_sum(
                            odd_steps,
                            zero_steps,
                            start,
                            stop,
                            modulus=257,
                        )
                        == expected % 257
                    )


def test_invalid_christoffel_dimensions_are_rejected() -> None:
    with pytest.raises(ValueError):
        lower_mechanical_parity_summary(0, 1)
    with pytest.raises(ValueError):
        lower_mechanical_parity_summary(3, 0)
    with pytest.raises(ValueError):
        lower_mechanical_parity_summary(3, 4)
    with pytest.raises(ValueError):
        mechanical_ab_numerator_mod(3, 2, 0)
    with pytest.raises(ValueError):
        mechanical_interval_weight_sum(3, 2, 2, 2)
    with pytest.raises(ValueError):
        mechanical_interval_weight_sum(3, 2, 0, 4)
    with pytest.raises(ValueError):
        mechanical_interval_weight_sum(3, 2, 0, 1, modulus=0)


def test_compressed_singleton_minimum_matches_explicit_weights() -> None:
    for odd_steps in range(2, 22):
        for zero_steps in range(1, odd_steps + 1):
            increments = tuple(
                ((phase + 1) * zero_steps) // odd_steps - (phase * zero_steps) // odd_steps
                for phase in range(odd_steps)
            )
            candidates = tuple(
                (
                    2 ** (phase + (phase * zero_steps) // odd_steps) * 3 ** (odd_steps - 1 - phase),
                    phase,
                )
                for phase in range(1, odd_steps)
                if increments[phase - 1] == 1
            )
            if not candidates:
                with pytest.raises(ArithmeticError):
                    minimum_eligible_singleton(odd_steps, zero_steps)
                continue
            expected_weight, expected_phase = min(candidates)
            observed = minimum_eligible_singleton(odd_steps, zero_steps)
            assert observed.phase == expected_phase
            assert observed.weight == expected_weight
            assert observed.loss == expected_weight // 2
