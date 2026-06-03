from pathlib import Path

from tools.probe_integer_diffusion_supply import rank_windows
from tools.rescore_integer_near_cycle_frontiers import SavedNearReturn, rescore_record


def test_rank_windows_scores_integer_window_against_word_baseline() -> None:
    saved = SavedNearReturn(
        source=Path("unit.md"),
        seed=19,
        left_index=0,
        right_index=5,
        left_value=19,
        right_value=17,
        stop_below=1,
    )
    window = rescore_record(saved)
    assert window is not None

    (ranked,) = rank_windows(
        ((Path("unit.md"), window),),
        samples=20,
        seed=1,
        row_filter=None,
        m_radius=1,
        run_radius=1,
    )

    assert ranked.window == window
    assert ranked.record.word == (1, 1, 1, 0, 0)
    assert ranked.baseline_count == 2
    assert ranked.peer_count == 2
    assert ranked.effective_percentile == 1
    assert ranked.peer_effective_percentile == 1
