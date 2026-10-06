from tools.beam_mass_supply_search import (
    MassSupplyScore,
    best_row_density_progress,
    initial_seeds_from_args,
    retained_candidates,
    row_contexts,
    score_seed,
)
from tools.tailored_trace_reverse_probe import write_forward_csv


def test_score_seed_finds_small_exact_row_candidate() -> None:
    contexts = row_contexts(((5, 3),))

    score = score_seed(
        19,
        rows=((5, 3),),
        contexts=contexts,
        max_steps=8,
        floor_bits=0,
    )

    assert score.best_candidate is not None
    assert score.best_candidate.row == (5, 3)
    assert score.best_weighted_loss is not None
    assert score.best_deficit_area is not None


def test_best_row_density_progress_uses_sliding_windows() -> None:
    progress, error = best_row_density_progress((0, 0, 1, 1, 1), (3, 3))

    assert progress == 1.0
    assert error == 0.0


def test_retained_candidates_dedupes_missing_candidates() -> None:
    score = MassSupplyScore(
        seed=1,
        survival_steps=1,
        best_progress=0.0,
        best_prefix_error=1.0,
        best_candidate=None,
        best_weighted_loss=None,
        best_deficit_area=None,
        best_share32=None,
    )

    assert retained_candidates([score]) == ()


def test_initial_seeds_from_forward_csv(tmp_path) -> None:
    score = score_seed(
        19,
        rows=((5, 3),),
        contexts=row_contexts(((5, 3),)),
        max_steps=8,
        floor_bits=0,
    )
    assert score.best_candidate is not None
    path = tmp_path / "forward.csv"
    write_forward_csv(path, (score.best_candidate,))

    class Args:
        initial_seed = [19]
        initial_forward_csv = path

    assert initial_seeds_from_args(Args()) == (19, score.best_candidate.near_return.left_value)
