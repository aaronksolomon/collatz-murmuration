from tools.probe_xi_descent_obstruction import (
    XiDescentRecord,
    local_minimum_values,
    max_drawdown_bits,
    top_fraction,
)


def record(xi_ratio: float) -> XiDescentRecord:
    return XiDescentRecord(
        row=(5, 3),
        seed=1,
        left_index=0,
        word_int=0b11010,
        start_bits=4.0,
        end_bits=3.0,
        floor_ratio=0.1,
        weighted_loss_bits=2.0,
        return_bits=-1.0,
        xi_ratio=xi_ratio,
        xi_gap=-10.0,
        xi_top1_share=0.5,
        xi_top5_share=0.9,
        odd_min_bits=2.0,
        odd_min_rel_start_bits=-2.0,
        max_drawdown_bits=3.0,
        endpoint_drop_bits=1.0,
        local_minima=2,
        local_min_min_bits=2.0,
        local_min_rel_start_bits=-2.0,
    )


def test_max_drawdown_bits_tracks_later_drop() -> None:
    assert max_drawdown_bits((8, 16, 4, 32, 16)) == 2.0


def test_local_minimum_values_uses_one_run_starts() -> None:
    assert local_minimum_values((10, 5, 8, 4, 7), (0, 1, 1, 0)) == (5,)


def test_top_fraction_keeps_highest_xi_records() -> None:
    selected = top_fraction((record(0.1), record(0.3), record(0.2)), 0.5)

    assert [item.xi_ratio for item in selected] == [0.3, 0.2]
