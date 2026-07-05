from tools.run_abc_layer2_entrance_block_sequential import (
    build_catalog_all_shift_cases,
    build_catalog_baseline_cases,
    build_catalog_shift_cases,
    build_mechanics_handoff_cases,
    build_theory_handoff_cases,
    in_layer0_survivor_band,
    interesting_detail_rows,
    parse_parent_filter,
)


def test_parse_parent_filter() -> None:
    assert parse_parent_filter("") is None
    assert parse_parent_filter("1054:665") == (1054, 665)


def test_build_catalog_shift_cases_finds_shifted_positive_defect_chain() -> None:
    cases = build_catalog_shift_cases(
        min_n=4_701,
        max_n=25_000,
        u_shift=1,
        require_wide_window=True,
        parent_filter=(1054, 665),
    )

    assert cases
    assert cases[0].n == 22_619
    assert cases[0].u == 14_270
    assert cases[0].baseline_u == 14_271
    assert cases[0].defect == 1_055
    assert cases[0].margin_m > cases[0].defect
    assert all(case.parent_p == 1054 and case.parent_j == 665 for case in cases)
    assert all(case.defect > 1 for case in cases)
    assert not any(case.layer0_survivor for case in cases)


def test_layer0_survivor_gate_starts_at_barina_boundary_scale() -> None:
    assert not in_layer0_survivor_band(485, 306)
    assert in_layer0_survivor_band(114_208_327_604, 72_057_431_991)


def test_catalog_baseline_cases_split_main_cylinder_rows_from_layer0_survivors() -> None:
    all_cases = build_catalog_baseline_cases(
        min_n=1,
        max_n=10**23,
        require_layer0_survivor=False,
        parent_filter=None,
    )
    survivor_cases = build_catalog_baseline_cases(
        min_n=1,
        max_n=10**23,
        require_layer0_survivor=True,
        parent_filter=None,
    )

    assert len(all_cases) == 97
    assert len(survivor_cases) == 58
    assert survivor_cases[0].n == 114_208_327_604
    assert survivor_cases[0].u == 72_057_431_991
    assert all(case.defect == 1 for case in survivor_cases)
    assert all(case.layer0_survivor for case in survivor_cases)


def test_shifted_window_cases_are_layer15_diagnostics_not_layer0_survivors() -> None:
    shifted = build_catalog_all_shift_cases(
        min_n=1,
        max_n=10**23,
        max_u_shift=0,
        require_wide_window=True,
        require_layer0_survivor=False,
        parent_filter=None,
    )
    shifted_hot = build_catalog_all_shift_cases(
        min_n=1,
        max_n=10**23,
        max_u_shift=0,
        require_wide_window=True,
        require_layer0_survivor=True,
        parent_filter=None,
    )

    assert [(case.n, case.u, case.u_shift) for case in shifted] == [
        (22_619, 14_270, 1),
        (23_673, 14_935, 1),
        (24_727, 15_600, 1),
    ]
    assert shifted_hot == []


def test_theory_handoff_cases_are_layer0_surviving_baseline_frontier() -> None:
    handoff = build_theory_handoff_cases(
        min_n=1,
        max_n=10**23,
        max_u_shift=0,
        parent_filter=None,
    )

    assert len(handoff) == 58
    assert handoff[0].n == 114_208_327_604
    assert handoff[-1].n == 49_373_105_075_258_054_570_781
    assert {case.source_mode for case in handoff} == {"catalog_baseline"}


def test_mechanics_handoff_can_ignore_barina_gate_above_artificial_floor() -> None:
    handoff = build_mechanics_handoff_cases(
        min_n=10_000,
        max_n=10**23,
        max_u_shift=0,
        parent_filter=None,
    )

    assert len(handoff) == 84
    assert handoff[0].n == 11_025
    assert handoff[0].source_mode == "catalog_baseline"
    assert sum(case.source_mode == "catalog_baseline" for case in handoff) == 81
    assert [(case.n, case.u, case.u_shift) for case in handoff if case.source_mode == "shifted_strict"] == [
        (22_619, 14_270, 1),
        (23_673, 14_935, 1),
        (24_727, 15_600, 1),
    ]
    assert any(not case.layer0_survivor for case in handoff)
    assert any(case.layer0_survivor for case in handoff)


def test_interesting_detail_rows_keeps_survivors_mixed_failures_and_near_misses() -> None:
    detail_rows = [
        {"h": 0, "stage": "primary", "state": "alpha_gt_beta_center_cap", "alpha_minus_beta": 50, "selector_gap": ""},
        {"h": 1, "stage": "primary", "state": "alpha_gt_beta_center_cap", "alpha_minus_beta": 7, "selector_gap": ""},
        {"h": 2, "stage": "primary", "state": "alpha_gt_beta_other", "alpha_minus_beta": 80, "selector_gap": ""},
        {"h": 3, "stage": "primary", "state": "other_failure", "alpha_minus_beta": -5, "selector_gap": ""},
        {"h": 4, "stage": "primary", "state": "survive_center_cap", "alpha_minus_beta": -30, "selector_gap": "9"},
    ]

    kept = interesting_detail_rows(
        detail_rows=detail_rows,
        near_margin_threshold=10,
        top_near_miss_k=2,
        max_failure_examples_per_state=1,
    )

    kept_h = {(row["h"], row["state"]) for row in kept}
    assert (4, "survive_center_cap") in kept_h
    assert (2, "alpha_gt_beta_other") in kept_h
    assert (3, "other_failure") in kept_h
    assert (1, "alpha_gt_beta_center_cap") in kept_h
