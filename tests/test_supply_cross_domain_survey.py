import random

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.backward_tree_row_supply import ReverseState, score_state
from tools.supply_cross_domain_survey import run_survey
from tools.tailored_trace_reverse_probe import (
    candidate_from_reverse_score,
    write_forward_csv,
)


def test_run_survey_scores_saved_forward_candidate(tmp_path) -> None:
    row = (5, 3)
    word = (1, 1, 0, 0, 1)
    state = ReverseState(
        current=19,
        terminal=17,
        depth=5,
        odd_steps=3,
        min_value=17,
        reverse_bits=tuple(reversed(word)),
    )
    candidate = candidate_from_reverse_score(
        score_state(state, (row,)),
        row=row,
        ab_word=uniform_ab_parity_vector(*row),
        ab_weight=minimum_reciprocal_prefix_weight(uniform_ab_parity_vector(*row)),
    )
    assert candidate is not None
    path = tmp_path / "forward.csv"
    write_forward_csv(path, (candidate,))

    records = run_survey(
        forward_csv=path,
        random_samples=2,
        random_swap_depth=1,
        rng=random.Random(1),
    )

    assert {record.source for record in records} == {"AB", "random", "supplied"}
    assert any(record.return_bits is not None for record in records)
