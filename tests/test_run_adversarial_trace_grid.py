import argparse

import pytest

from tools.run_adversarial_trace_grid import (
    TracePool,
    build_jobs,
    parse_m_band,
    summarize_pool,
    write_csv,
)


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


def test_summarize_pool_labels_closed_m_band() -> None:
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

    summary = summarize_pool(
        pool,
        min_local_minima=3,
        max_local_minima=5,
        min_return_bits=None,
    )

    assert summary.label == "m=3-5"
    assert summary.matched == 1
    assert summary.floor_top == 0.7


def test_parse_m_band_rejects_bad_ranges() -> None:
    assert parse_m_band("60:70") == (60, 70)
    with pytest.raises(argparse.ArgumentTypeError):
        parse_m_band("70:60")


def test_build_jobs_chunks_sampled_scan_by_row() -> None:
    from tools.survey_integer_near_cycles import BitScan

    jobs = build_jobs(
        rows=((10, 6), (12, 7)),
        scans=(BitScan(8, 10, samples=25),),
        max_steps=100,
        floor_bits=4,
        odd_only=True,
        seed=1,
        chunk_size=10,
    )

    assert len(jobs) == 6
    assert [len(job.seeds) for job in jobs] == [10, 10, 5, 10, 10, 5]
    assert {job.row for job in jobs} == {(10, 6), (12, 7)}


def test_write_csv_overwrites_with_partial_summary(tmp_path) -> None:
    path = tmp_path / "grid.csv"
    pool = TracePool(
        row=(10, 6),
        seen=3,
        eligible=3,
        candidates=(DummyCandidate(0.7, 4),),
    )
    summary = summarize_pool(
        pool,
        min_local_minima=None,
        max_local_minima=None,
        min_return_bits=None,
    )

    write_csv(path, (summary,))

    text = path.read_text()
    assert "length,odd_steps,filter" in text
    assert "10,6,unfiltered" in text
