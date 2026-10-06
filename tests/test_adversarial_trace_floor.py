from collatz.bridge_analysis import accelerated_integer_excursion
from collatz.colorint import ColInt
from collatz.cycles import uniform_ab_parity_vector
from tools.adversarial_trace_floor import (
    candidate_for_window,
    candidate_key,
    local_minimum_offsets,
    modular_trace_summary,
)


def test_local_minimum_offsets_track_starts_of_one_runs() -> None:
    assert local_minimum_offsets((1, 1, 0, 1, 0, 0, 1)) == (0, 3, 6)
    assert local_minimum_offsets((0, 0, 1, 1, 0, 1)) == (2, 5)
    assert local_minimum_offsets((0, 0, 0)) == ()


def test_modular_trace_summary_counts_colors_and_local_minima() -> None:
    values = (5, 8, 4, 2, 1)
    word = tuple(value & 1 for value in values[:-1])

    summary = modular_trace_summary(values, word)

    assert dict(summary.color_counts)[ColInt.WHITE] == 1
    assert dict(summary.color_counts)[ColInt.DEEPGREEN] == 1
    assert dict(summary.local_minimum_color_counts)[ColInt.WHITE] == 1
    assert summary.local_minimum_mod6 == ((5, 1),)
    assert summary.local_minimum_mod9 == ((5, 1),)


def test_candidate_for_window_scores_actual_trace_window() -> None:
    values, _ = accelerated_integer_excursion(27, max_steps=80)
    row = (5, 3)
    ab_word = uniform_ab_parity_vector(*row)

    candidate = candidate_for_window(
        seed=27,
        values=values,
        left_index=6,
        row=row,
        ab_word=ab_word,
        ab_weight=1.0,
    )

    assert candidate is not None
    assert candidate.seed == 27
    assert candidate.word == (1, 1, 0, 1, 0)
    assert candidate.local_minima >= 1
    assert candidate.modular.color_counts


def test_candidate_key_prefers_higher_floor_before_return_quality() -> None:
    values, _ = accelerated_integer_excursion(27, max_steps=80)
    row = (5, 3)
    ab_word = uniform_ab_parity_vector(*row)
    candidate = candidate_for_window(
        seed=27,
        values=values,
        left_index=6,
        row=row,
        ab_word=ab_word,
        ab_weight=1.0,
    )
    better_floor = candidate_for_window(
        seed=27,
        values=values,
        left_index=7,
        row=row,
        ab_word=ab_word,
        ab_weight=0.5,
    )

    assert candidate is not None
    assert better_floor is not None
    assert candidate_key(better_floor) > candidate_key(candidate)
