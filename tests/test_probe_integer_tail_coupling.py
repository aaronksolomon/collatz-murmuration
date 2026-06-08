import pytest

from tools.probe_integer_tail_coupling import (
    IntegerTailRecord,
    build_tasks,
    pearson,
    row_summary,
)
from tools.survey_integer_near_cycles import BitScan


def record(floor: float, q: float, loss: float) -> IntegerTailRecord:
    return IntegerTailRecord(
        row=(10, 6),
        floor_ratio=floor,
        return_bits=q,
        local_minima=4,
        weighted_loss_bits=loss,
        deficit_area=0.3,
        share32=0.2,
        xi_ratio=0.01,
        xi_gap=-10.0,
        xi_top1_share=0.5,
        xi_top5_share=0.9,
        height_bits=20.0,
        green_share=0.7,
        black_share=0.2,
        white_share=0.4,
    )


def test_pearson_detects_linear_relationship() -> None:
    assert pearson((1.0, 2.0, 3.0), (2.0, 4.0, 6.0)) == pytest.approx(1.0)
    assert pearson((1.0, 2.0, 3.0), (6.0, 4.0, 2.0)) == pytest.approx(-1.0)


def test_row_summary_builds_intersection_cohorts() -> None:
    summary = row_summary(
        row=(10, 6),
        seen=10,
        eligible=8,
        records=(
            record(0.1, -1.0, 3.0),
            record(0.2, 1.0, 2.0),
            record(0.3, 3.0, 1.0),
        ),
        floor_thresholds=(0.2,),
        max_losses=(2.0,),
        min_returns=(2.0,),
    )

    counts = {cohort.label: cohort.count for cohort in summary.cohorts}
    assert counts["all"] == 3
    assert counts["floor>=0.2"] == 2
    assert counts["loss<=2"] == 2
    assert counts["Q>=2"] == 1
    assert counts["floor>=0.2 & Q>=2"] == 1
    assert counts["loss<=2 & Q>=2"] == 1
    assert summary.corr_floor_return == pytest.approx(1.0)
    assert summary.corr_loss_return == pytest.approx(-1.0)


def test_build_tasks_chunks_by_row() -> None:
    tasks = build_tasks(
        rows=((10, 6), (12, 7)),
        scans=(BitScan(8, 10, samples=12),),
        max_steps=100,
        floor_bits=4,
        odd_only=True,
        seed=1,
        chunk_size=5,
    )

    assert len(tasks) == 6
    assert [len(task.seeds) for task in tasks] == [5, 5, 2, 5, 5, 2]
    assert {task.row for task in tasks} == {(10, 6), (12, 7)}
