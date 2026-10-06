from pathlib import Path

import pytest

from tools.trajectory_structure_classifier import (
    GridSummaryRow,
    binary_kl_half,
    collect_structures,
    cyclic_run_band_probability,
    cyclic_run_count_probability,
    m_band_upper,
)


def test_binary_kl_half_is_zero_at_half() -> None:
    assert binary_kl_half(0.5) == pytest.approx(0.0)
    assert binary_kl_half(0.63) > 0.0


def test_m_band_upper_parses_closed_band() -> None:
    assert m_band_upper("m=80-99") == 99
    assert m_band_upper("m=80-99,Q>=2") == 99
    assert m_band_upper("unfiltered") == -1


def test_return_filter_is_row_level_summary() -> None:
    row = GridSummaryRow(
        source_file="demo.csv",
        row=(10, 6),
        label="Q>=2",
        min_m=None,
        max_m=None,
        seen=100,
        eligible=50,
        matched=5,
        floor_q50=None,
        floor_q90=None,
        floor_top=None,
        top_m=None,
        top_return_bits=None,
        avg_m=None,
        avg_floor=None,
        avg_green_share=None,
        avg_black_share=None,
        avg_white_share=None,
    )

    assert row.is_unfiltered


def test_cyclic_run_count_probability_matches_small_case() -> None:
    assert cyclic_run_count_probability(4, 2, 1) == pytest.approx(4 / 6)
    assert cyclic_run_count_probability(4, 2, 2) == pytest.approx(2 / 6)
    assert cyclic_run_band_probability(4, 2, 1, 2) == pytest.approx(1.0)


def test_collect_structures_classifies_best_unfiltered_and_band(tmp_path: Path) -> None:
    path = tmp_path / "grid.csv"
    path.write_text(
        "\n".join(
            (
                "length,odd_steps,filter,min_m,max_m,min_return_bits,seen,eligible,"
                "matched,floor_q0,floor_q50,floor_q90,floor_top,top_m,"
                "top_return_bits,top_height_bits,top_green_share,top_black_share,"
                "top_white_share,avg_m,avg_return_bits,avg_floor,avg_green_share,"
                "avg_black_share,avg_white_share",
                "10,6,unfiltered,,,,100,50,5,0.1,0.2,0.3,0.4,3,1.0,8,"
                "0.7,0.2,0.4,2.5,1.0,0.2,0.7,0.2,0.4",
                "10,6,m=3-5,3,5,,100,50,2,0.1,0.2,0.3,0.5,4,1.0,8,"
                "0.7,0.2,0.4,4.0,1.0,0.2,0.7,0.2,0.4",
            )
        )
    )

    (structure,) = collect_structures((path,))

    assert structure.row == (10, 6)
    assert structure.max_band_label == "m=3-5"
    assert structure.max_band_to_ab_range == pytest.approx((0.75, 1.25))
    assert structure.max_band_hits == 2
    assert structure.match_rate_per_seed == pytest.approx(0.05)
    assert structure.ab_local_minima == 4
