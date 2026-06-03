from tools.run_adversarial_trace_grid import TracePool, summarize_pool


class DummyModular:
    green_share = 0.5
    black_share = 0.25
    white_share = 0.25


class DummyCandidate:
    def __init__(self, floor: float, m: int) -> None:
        self.ab_floor_ratio = floor
        self.local_minima = m
        self.return_bits = 1.0
        self.height_bits = 10.0
        self.modular = DummyModular()
        self.relative_gap = 0.1


def test_summarize_pool_applies_nested_m_filters_to_same_candidates() -> None:
    pool = TracePool(
        row=(10, 6),
        seen=3,
        eligible=3,
        candidates=(
            DummyCandidate(0.9, 2),
            DummyCandidate(0.7, 4),
            DummyCandidate(0.5, 6),
        ),
    )

    all_summary = summarize_pool(
        pool,
        min_local_minima=None,
        max_local_minima=None,
        min_return_bits=None,
    )
    filtered_summary = summarize_pool(
        pool,
        min_local_minima=4,
        max_local_minima=None,
        min_return_bits=None,
    )

    assert all_summary.matched == 3
    assert all_summary.floor_top == 0.9
    assert filtered_summary.matched == 2
    assert filtered_summary.floor_top == 0.7
