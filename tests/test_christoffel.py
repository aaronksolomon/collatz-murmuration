import pytest

from collatz.christoffel import (
    AffineWordSummary,
    concatenate_summaries,
    gap_numerator_profile,
    lower_mechanical_parity_summary,
    mechanical_ab_numerator,
    mechanical_ab_numerator_mod,
    mechanical_interval_weight_sum,
    minimum_eligible_singleton,
    ordered_christoffel_grammar_trace,
    repeat_summary,
    singleton_dipole_response,
)
from collatz.cycles import cyclic_numerator


def expanded_lower_mechanical_word(odd_steps: int, zero_steps: int) -> tuple[int, ...]:
    length = odd_steps + zero_steps
    one_positions = {(phase * length) // odd_steps for phase in range(odd_steps)}
    return tuple(int(position in one_positions) for position in range(length))


def expanded_word_from_gaps(gaps: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(bit for gap in gaps for bit in (1, *(0 for _ in range(gap))))


def independently_expanded_gap_profile(gaps: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(cyclic_numerator(expanded_word_from_gaps(gaps[root:] + gaps[:root])) for root in range(len(gaps)))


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


def test_gap_numerator_profile_matches_independent_binary_expansion() -> None:
    for gaps in ((0,), (0, 2), (1, 1), (0, 2, 1, 0), (1, 0, 1, 1, 0)):
        assert gap_numerator_profile(gaps) == independently_expanded_gap_profile(gaps)


def test_singleton_dipole_response_identities_exhaustively() -> None:
    checked = 0
    for odd_steps in range(2, 18):
        for zero_steps in range(1, odd_steps + 1):
            if 2 ** (odd_steps + zero_steps) <= 3**odd_steps:
                continue
            increments = tuple(
                ((index + 1) * zero_steps) // odd_steps - (index * zero_steps) // odd_steps
                for index in range(odd_steps)
            )
            denominator = 2 ** (odd_steps + zero_steps) - 3**odd_steps
            for phase in range(1, odd_steps):
                if increments[phase - 1] != 1:
                    continue
                response = singleton_dipole_response(odd_steps, zero_steps, phase)
                checked += 1

                assert response.mechanical_profile == independently_expanded_gap_profile(response.mechanical_gaps)
                assert response.singleton_profile == independently_expanded_gap_profile(response.singleton_gaps)
                assert response.rooted_loss == (
                    2 ** (phase + (phase * zero_steps) // odd_steps - 1) * 3 ** (odd_steps - 1 - phase)
                )

                finite_contrasts = tuple(value for value in response.contrasts if value is not None)
                assert response.mechanical_trough - response.singleton_minimum == max(finite_contrasts)
                assert response.rotation_loss == max(finite_contrasts) - response.rooted_loss

                for root in range(odd_steps):
                    next_root = (root + 1) % odd_steps
                    if root in {phase - 1, phase}:
                        continue
                    amplitude = response.transported_amplitudes[root]
                    next_amplitude = response.transported_amplitudes[next_root]
                    contrast = response.contrasts[root]
                    next_contrast = response.contrasts[next_root]
                    assert amplitude is not None and next_amplitude is not None
                    assert contrast is not None and next_contrast is not None
                    scale = 2 ** (response.mechanical_gaps[root] + 1)
                    assert scale * next_amplitude == 3 * amplitude
                    assert (
                        scale * next_contrast == 3 * contrast + (scale - 3) * response.mechanical_trough - denominator
                    )
    assert checked > 500


def test_singleton_dipole_response_rejects_invalid_domains() -> None:
    with pytest.raises(ValueError, match="at least two"):
        singleton_dipole_response(1, 1, 0)
    with pytest.raises(ValueError, match="positive-denominator"):
        singleton_dipole_response(3, 1, 1)
    with pytest.raises(ValueError, match="phase must satisfy"):
        singleton_dipole_response(3, 2, 0)
    with pytest.raises(ValueError, match="not legal"):
        singleton_dipole_response(5, 4, 1)


def test_ordered_grammar_trace_matches_exact_cross_determinants() -> None:
    for odd_steps, zero_steps in ((5, 2), (8, 5), (15, 9), (21, 13)):
        left = AffineWordSummary(1, 1, 1)
        right = AffineWordSummary(2, 1, 1)
        trace = ordered_christoffel_grammar_trace(odd_steps, zero_steps)
        for step in trace:
            if step.move == "right_update":
                right = concatenate_summaries(left, right)
            else:
                left = concatenate_summaries(left, right)
            d_left = 2**left.length - 3**left.odd_steps
            d_right = 2**right.length - 3**right.odd_steps
            omega = d_right * left.numerator - d_left * right.numerator
            assert omega == 2**step.omega_v2 * 3**step.omega_v3
            assert step.omega_v2 == step.right_length - 1
            assert step.omega_v3 == step.left_ones - 1
            assert (left.length, left.odd_steps) == (
                step.left_length,
                step.left_ones,
            )
            assert (right.length, right.odd_steps) == (
                step.right_length,
                step.right_ones,
            )
