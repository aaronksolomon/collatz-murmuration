from __future__ import annotations

from tools.probe_eis_conditional_information import (
    build_cells,
    conditional_metrics,
    mask_name,
    polynomial_stats,
    trim,
)


def test_polynomial_stats_and_trim() -> None:
    assert trim((1, 0, -2, 0, 0)) == (1, 0, -2)
    assert polynomial_stats((-1, 0, 3, -2, 0)) == {
        "support": 3,
        "degree": 3,
        "span": 3,
        "sign_changes": 2,
    }


def test_conditional_collision_and_entropy_signature() -> None:
    records = [
        {
            "role": "plus",
            "reuse_class": "critical",
            "outcome": 0,
            "critical": (0,),
            "cyclic": (),
            "jet_carry": (),
            "core": "a",
        },
        {
            "role": "plus",
            "reuse_class": "critical",
            "outcome": 0,
            "critical": (1,),
            "cyclic": (),
            "jet_carry": (),
            "core": "b",
        },
        {
            "role": "plus",
            "reuse_class": "critical",
            "outcome": 1,
            "critical": (1,),
            "cyclic": (),
            "jet_carry": (),
            "core": "c",
        },
    ]
    baseline = conditional_metrics(build_cells(records, 0))
    refined = conditional_metrics(build_cells(records, 1))
    assert baseline["collision"] == 5
    assert refined["collision"] == 3
    assert baseline["cell_size_hist"] == {3: 1}
    assert refined["cell_size_hist"] == {1: 1, 2: 1}
    assert refined["joint_count_hist"] == {1: 3}
    assert baseline["zero_count"] == 2


def test_mask_names_are_stable() -> None:
    assert mask_name(0) == "baseline"
    assert mask_name(5) == "critical+jet_carry"


def test_reuse_class_is_common_conditioning_context() -> None:
    records = [
        {
            "role": "plus",
            "reuse_class": reuse_class,
            "outcome": 7,
            "critical": (),
            "cyclic": (),
            "jet_carry": (),
            "core": "same",
        }
        for reuse_class in ("critical", "residue")
    ]
    metrics = conditional_metrics(build_cells(records, 0))
    assert metrics["cells"] == 2
    assert metrics["collision"] == 2
