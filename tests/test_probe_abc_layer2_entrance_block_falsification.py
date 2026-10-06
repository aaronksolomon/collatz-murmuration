from tools.probe_abc_layer2_entrance_block_falsification import (
    build_blocks,
    build_rows,
)


def test_build_blocks_groups_adjacent_equal_states() -> None:
    blocks = build_blocks(
        [
            (0, "a"),
            (1, "a"),
            (2, "b"),
            (4, "b"),
            (5, "b"),
            (6, "a"),
        ]
    )

    assert [(block.state, block.start_h, block.end_h) for block in blocks] == [
        ("a", 0, 1),
        ("b", 2, 2),
        ("b", 4, 5),
        ("a", 6, 6),
    ]


def test_build_rows_baseline_and_defect_block_status() -> None:
    detail_rows, summary_rows, family_rows = build_rows(
        cases_spec="485:306:84:53,1997:1259:84:53",
        h_mode="dense",
        h_values=tuple(range(0, 17)),
        max_h=16,
        sample_h_count=32,
        sample_seed=20260704,
        adversarial_top_k=4,
        adversarial_radius=3,
        skip_baseline_refine=False,
        refine_margin_threshold=0,
        include_rows=None,
        progress_every=0,
    )

    assert detail_rows
    assert len(summary_rows) == 2
    assert len(family_rows) == 1

    baseline = next(row for row in summary_rows if int(row["n"]) == 485)
    defect = next(row for row in summary_rows if int(row["n"]) == 1997)

    assert baseline["hypothesis_status"] == "baseline_block_supported"
    assert baseline["longest_survive_center_cap_block"] == 17
    assert baseline["has_survive_center_cap"] == 1
    assert baseline["has_alpha_gt_beta_center_cap"] == 0
    assert baseline["lemma_f_reachability_status"] == "baseline_control_not_applicable"
    assert baseline["lemma_f_reachability_flag"] == 0
    assert baseline["h_mode"] == "dense"
    assert baseline["survive_count"] == 17
    assert baseline["alpha_gt_beta_center_cap_count"] == 0
    assert baseline["nearest_counterexample_state"] == "survive_center_cap"

    assert defect["hypothesis_status"] == "defect_penalty_supported"
    assert defect["longest_survive_center_cap_block"] == 0
    assert defect["longest_alpha_gt_beta_center_cap_block"] == 17
    assert defect["has_survive_center_cap"] == 0
    assert defect["has_alpha_gt_beta_center_cap"] == 1
    assert defect["lemma_f_reachability_status"] == "unreachable_after_layer2_in_sample"
    assert defect["lemma_f_reachability_flag"] == 0
    assert defect["survive_count"] == 0
    assert defect["closure_count"] == 17
    assert defect["alpha_gt_beta_center_cap_count"] == 17
    assert int(defect["alpha_gt_beta_center_cap_min"]) > 0
    assert int(defect["alpha_gt_beta_center_cap_min"]) <= int(defect["alpha_gt_beta_center_cap_median"])
    assert int(defect["alpha_gt_beta_center_cap_median"]) <= int(defect["alpha_gt_beta_center_cap_max"])
    assert defect["nearest_counterexample_state"] == "alpha_gt_beta_center_cap"

    family = family_rows[0]
    assert family["baseline_supported_count"] == 1
    assert family["defect_penalty_supported_count"] == 1
    assert family["defect_counterexample_count"] == 0
    assert family["lemma_f_potentially_reachable_count"] == 0
    assert family["defect_min_alpha_margin_nondecreasing_flag"] == 1
    assert family["defect_median_alpha_margin_nondecreasing_flag"] == 1


def test_build_rows_sample_and_adversarial_modes() -> None:
    _, sample_summary_rows, _ = build_rows(
        cases_spec="1997:1259:84:53",
        h_mode="sample",
        h_values=None,
        max_h=16,
        sample_h_count=12,
        sample_seed=20260704,
        adversarial_top_k=4,
        adversarial_radius=3,
        skip_baseline_refine=True,
        refine_margin_threshold=0,
        include_rows=None,
        progress_every=0,
    )
    sample_row = sample_summary_rows[0]
    assert sample_row["h_mode"] == "sample"
    assert sample_row["sampled_h_count"] == 12
    assert sample_row["sample_coverage_ratio"] == "12/1997"

    detail_rows, adversarial_summary_rows, _ = build_rows(
        cases_spec="1997:1259:84:53",
        h_mode="adversarial",
        h_values=None,
        max_h=16,
        sample_h_count=12,
        sample_seed=20260704,
        adversarial_top_k=3,
        adversarial_radius=2,
        skip_baseline_refine=False,
        refine_margin_threshold=0,
        include_rows=None,
        progress_every=0,
    )
    adversarial_row = adversarial_summary_rows[0]
    assert adversarial_row["h_mode"] == "adversarial"
    assert adversarial_row["sampled_h_count"] >= 12
    assert any(row["stage"] == "refine" for row in detail_rows)


def test_build_rows_skips_baseline_refine_when_enabled() -> None:
    detail_rows, summary_rows, _ = build_rows(
        cases_spec="485:306:84:53",
        h_mode="adversarial",
        h_values=None,
        max_h=16,
        sample_h_count=12,
        sample_seed=20260704,
        adversarial_top_k=3,
        adversarial_radius=2,
        skip_baseline_refine=True,
        refine_margin_threshold=0,
        include_rows=None,
        progress_every=0,
    )
    assert summary_rows[0]["sampled_h_count"] == 12
    assert all(row["stage"] == "primary" for row in detail_rows)
