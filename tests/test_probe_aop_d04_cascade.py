from __future__ import annotations

import csv
from decimal import Decimal
from fractions import Fraction

from tools.probe_aop_d04_cascade import (
    audit_small_profile_classifier,
    balanced_profile,
    build_window_states,
    first_hit_diagnostic,
    profile_product,
    same_face_runner_up,
    scale_panel,
    select_near_margin_rows,
    window_accepts,
)
from tools.verify_aop_d04_outputs import adjacent_cylinder as verifier_adjacent_cylinder
from tools.verify_aop_d04_outputs import window_states as verifier_window_states
from tools.verify_aop_dir02 import adjacent_cylinder


def test_first_hit_replay_recovers_exact_empty_lattice_record() -> None:
    row = {
        "rho": "23",
        "D_K": "5",
        "lift": "4",
        "K": "3",
        "N": "5",
        "branch": "strict_K_lt_u",
        "completion_bound": "299/1631",
        "two_epsilon": "8192/6561",
        "mechanical_envelope": "23/27",
        "mechanical_defect": "0/1",
    }

    diagnostic = first_hit_diagnostic(row)

    assert diagnostic.x_max == -21
    assert diagnostic.q_x == -1
    assert diagnostic.q_completion == -1
    assert diagnostic.q_max == -1
    assert diagnostic.budget_residual == 0


def test_profile_classifier_matches_exhaustive_small_partition_domain() -> None:
    u, z, x_min = 8, 5, 48
    optimizer = profile_product(balanced_profile(u, z), x_min)
    same_face = profile_product(same_face_runner_up(u, z), x_min)
    cross_face = max(profile_product(balanced_profile(u, rank), x_min) for rank in range(1, z))

    assert optimizer > same_face
    assert same_face > cross_face
    assert audit_small_profile_classifier(u, z, x_min, same_face)


def test_scale_panel_is_positive_deduplicated_and_label_complete() -> None:
    epsilon, panel = scale_panel(29, 17)

    assert epsilon > 0
    assert all(value >= 1 for value, _labels in panel)
    assert len({value for value, _labels in panel}) == len(panel)
    assert {label for _value, labels in panel for label in labels} == {"unit", "six_u", "return", "pair"}


def test_radius_two_candidates_satisfy_exact_successor_cylinders() -> None:
    word = (1, 2, 1)
    build = build_window_states(word, x_min=20, radius=2, scan_cap=10_000)

    assert build.states is not None
    assert not build.exhausted
    for index, state in enumerate(build.states):
        assert len(state.candidates) == len(word)
        assert tuple(sorted(state.candidates)) == state.candidates
        assert all(window_accepts(word, index, value, 20, 2) for value in state.candidates)


def test_scan_cap_is_reported_without_partial_state_claim() -> None:
    build = build_window_states((1, 2, 1), x_min=20, radius=4, scan_cap=1)

    assert build.states is None
    assert build.exhausted


def test_near_margin_selection_uses_certified_upper_band(tmp_path) -> None:
    source = tmp_path / "source.csv"
    fields = ("phase", "u", "z", "x_min", "feasible_margin", "certified_upper_margin")
    rows = (
        ("joint", 29, 17, 174, "0.006", "0.006"),
        ("joint", 29, 17, 174, "0.005", "0.0055"),
        ("joint", 29, 17, 174, "0.004", "0.0049"),
        ("optimizer", 29, 17, 174, "1", "1"),
    )
    with source.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        writer.writerows(rows)

    count, selected = select_near_margin_rows(source, Decimal("0.001"))

    assert count == 3
    assert [ordinal for ordinal, _row in selected] == [1, 2]
    assert Fraction(selected[0][1]["feasible_margin"]) == Fraction(3, 500)


def test_independent_window_verifier_reconstructs_probe_candidates() -> None:
    word = (1, 2, 1)
    probe = build_window_states(word, x_min=174, radius=2, scan_cap=10_000)
    verified, scans = verifier_window_states(word, radius=2, scan_cap=10_000)

    assert probe.states == verified
    assert probe.scans == scans
    for previous in range(1, 5):
        for current in range(1, 5):
            assert verifier_adjacent_cylinder(previous, current) == adjacent_cylinder(previous, 1, current, 1)
