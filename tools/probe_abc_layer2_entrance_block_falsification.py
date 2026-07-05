"""Layer 2 entrance-block falsification / inheritance probe."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import random
import sys
import time
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import recurrence_rho_vector
from collatz.cycles import cycle_denominator, uniform_ab_parity_vector
from tools.probe_ab_sturmian_layer import DEFAULT_CENTERED_GATE
from tools.probe_abc_layer2_active_channel_failure_audit import (
    build_entrance_context,
    candidate_interval_audit,
)
from tools.probe_abc_layer2_p1_endpoint_spectrum import (
    CaseSpec,
    parse_cases_spec,
    parse_h_values,
    parse_row_filter,
)
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter

DEFAULT_OUTPUT_PREFIX = (
    "working_data/abc_layer2/abc_layer2_entrance_block_falsification_20260704"
)
DEFAULT_CASES = (
    "485:306:84:53,"
    "1539:971:1054:665,"
    "4701:2966:1054:665,"
    "1997:1259:84:53,"
    "3929:2477:84:53,"
    "7205:4545:84:53"
)


@dataclass(frozen=True)
class EntranceBlock:
    state: str
    start_h: int
    end_h: int

    @property
    def length(self) -> int:
        return self.end_h - self.start_h + 1


@dataclass(frozen=True)
class FastRowStatic:
    word: tuple[int, ...]
    floor_coordinate: Fraction
    threshold_pairs: tuple[tuple[int, int], ...]


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def choose_h_values(*, h_values: tuple[int, ...] | None, max_h: int) -> tuple[int, ...]:
    if h_values is not None:
        return h_values
    if max_h < 0:
        raise ValueError("max_h must be nonnegative")
    return tuple(range(max_h + 1))


def choose_sample_h_values(
    *,
    n: int,
    sample_h_count: int,
    sample_seed: int,
) -> tuple[int, ...]:
    if sample_h_count <= 0:
        return ()
    if sample_h_count >= n:
        return tuple(range(n))
    rng = random.Random(sample_seed)
    anchors = [h for h in (0, n // 2, n - 1) if 0 <= h < n]
    chosen = list(dict.fromkeys(anchors))
    need = max(0, sample_h_count - len(chosen))
    available = [h for h in range(n) if h not in chosen]
    if need > 0:
        chosen.extend(rng.sample(available, k=min(need, len(available))))
    return tuple(sorted(chosen[:sample_h_count]))


def classify_h_state(
    *,
    interval_valid: int,
    lower_winner_type: str,
    upper_winner_type: str,
    alpha_minus_beta: object,
) -> str:
    is_center_cap = lower_winner_type == "center" and upper_winner_type == "cap"
    if interval_valid == 1:
        return "survive_center_cap" if is_center_cap else "survive_other"
    if alpha_minus_beta != "" and int(alpha_minus_beta) > 0:
        return "alpha_gt_beta_center_cap" if is_center_cap else "alpha_gt_beta_other"
    return "other_failure"


def adversarial_score(row: dict[str, object]) -> tuple[int, int, int, int]:
    state = str(row["state"])
    alpha_minus_beta = row["alpha_minus_beta"]
    selector_gap = row["selector_gap"]
    ranking = {
        "survive_center_cap": 0,
        "survive_other": 1,
        "alpha_gt_beta_center_cap": 2,
        "alpha_gt_beta_other": 3,
        "other_failure": 4,
    }
    return (
        ranking[state],
        10**18 if alpha_minus_beta == "" else int(alpha_minus_beta),
        10**18 if selector_gap == "" else abs(int(selector_gap)),
        int(row["h"]),
    )


def build_blocks(h_states: list[tuple[int, str]]) -> tuple[EntranceBlock, ...]:
    if not h_states:
        return ()
    blocks: list[EntranceBlock] = []
    start_h, state = h_states[0]
    prev_h = start_h
    for h, next_state in h_states[1:]:
        if h == prev_h + 1 and next_state == state:
            prev_h = h
            continue
        blocks.append(EntranceBlock(state=state, start_h=start_h, end_h=prev_h))
        start_h = h
        prev_h = h
        state = next_state
    blocks.append(EntranceBlock(state=state, start_h=start_h, end_h=prev_h))
    return tuple(blocks)


def block_ranges(blocks: tuple[EntranceBlock, ...], state: str) -> tuple[tuple[int, int], ...]:
    return tuple((block.start_h, block.end_h) for block in blocks if block.state == state)


def longest_block_length(blocks: tuple[EntranceBlock, ...], state: str) -> int:
    return max((block.length for block in blocks if block.state == state), default=0)


def summarize_integer_values(values: list[int]) -> dict[str, object]:
    if not values:
        return {"count": 0, "min": "", "median": "", "max": ""}
    ordered = sorted(values)
    return {
        "count": len(ordered),
        "min": ordered[0],
        "median": ordered[len(ordered) // 2],
        "max": ordered[-1],
    }


def row_hypothesis_status(
    *,
    defect: int,
    has_survive_center_cap: bool,
    has_survive_other: bool,
    has_alpha_gt_beta_center_cap: bool,
    has_other_failure: bool,
) -> str:
    if defect == 1:
        if has_survive_other:
            return "baseline_counterexample_survive_other"
        if has_other_failure:
            return "baseline_counterexample_failure_gap"
        if has_survive_center_cap:
            return "baseline_block_supported"
        return "baseline_counterexample_no_survival"
    if has_survive_center_cap or has_survive_other:
        return "defect_counterexample_survival"
    if has_alpha_gt_beta_center_cap and not has_other_failure:
        return "defect_penalty_supported"
    if has_alpha_gt_beta_center_cap:
        return "defect_mixed_failure_shape"
    return "defect_other_failure_shape"


def lemma_f_reachability_status(
    *,
    defect: int,
    has_survive_center_cap: bool,
    has_survive_other: bool,
) -> str:
    if defect == 1:
        return "baseline_control_not_applicable"
    if has_survive_center_cap or has_survive_other:
        return "potentially_reachable_after_layer2"
    return "unreachable_after_layer2_in_sample"


def layer0_survivor_flag(*, n: int, u: int) -> int:
    z = n - u
    epsilon = n - u * 1.5849625007211561815
    return int(0 < epsilon <= z / (2**71))


def layer1_family_class(*, defect: int, margin_m: int) -> str:
    if defect == 1:
        return "determinant_one_baseline"
    if defect <= 0:
        return "outside_positive_defect_scope"
    if defect < margin_m:
        return "positive_defect_wide_window"
    return "positive_defect_cf_small_or_outside_window"


def choose_case_h_values(
    *,
    case: CaseSpec,
    h_mode: str,
    h_values: tuple[int, ...] | None,
    max_h: int,
    sample_h_count: int,
    sample_seed: int,
) -> tuple[int, ...]:
    if h_values is not None:
        return h_values
    if h_mode == "dense":
        return choose_h_values(h_values=None, max_h=min(max_h, case.n - 1))
    if h_mode in {"sample", "adversarial"}:
        return choose_sample_h_values(
            n=case.n,
            sample_h_count=min(case.n, sample_h_count),
            sample_seed=sample_seed + 17 * case.n + 31 * case.u,
        )
    raise ValueError(f"unknown h_mode: {h_mode}")


def build_fast_row_static(n: int, u: int) -> FastRowStatic:
    word = uniform_ab_parity_vector(n, u)
    denominator = cycle_denominator(word)
    if denominator <= 0:
        raise ValueError(f"row ({n},{u}) does not have positive cycle denominator")
    rho_values = recurrence_rho_vector(word)
    floor_numerator = min(rho_values)
    floor_coordinate = Fraction(floor_numerator, denominator)
    gate_numerator = DEFAULT_CENTERED_GATE.numerator
    gate_denominator = DEFAULT_CENTERED_GATE.denominator
    threshold_pairs = tuple(
        (
            gate_denominator * n * (rho_numerator - floor_numerator)
            - gate_numerator * floor_numerator,
            gate_denominator * n * denominator,
        )
        for rho_numerator in rho_values
    )
    return FastRowStatic(
        word=word,
        floor_coordinate=floor_coordinate,
        threshold_pairs=threshold_pairs,
    )


def evaluate_h(
    *,
    case: CaseSpec,
    row_static: FastRowStatic,
    defect: int,
    delta_param: int | None,
    margin_m: int,
    layer1_class: str,
    phase_p: int,
    comparison_t: int,
    h: int,
    stage: str,
) -> dict[str, object]:
    entrance = (phase_p + h) % case.n
    entrance_context = build_entrance_context(
        word=row_static.word,
        entrance=entrance,
        floor_coordinate=row_static.floor_coordinate,
        threshold_pairs=row_static.threshold_pairs,
    )
    audit = candidate_interval_audit(
        phase_p=phase_p,
        comparison_t=comparison_t,
        entrance_context=entrance_context,
    )
    state = classify_h_state(
        interval_valid=int(audit["interval_valid"]),
        lower_winner_type=str(audit["lower_winner_type"]),
        upper_winner_type=str(audit["upper_winner_type"]),
        alpha_minus_beta=audit["alpha_minus_beta"],
    )
    return {
        "n": case.n,
        "u": case.u,
        "parent_P": case.parent_p,
        "parent_J": case.parent_j,
        "delta": defect,
        "Delta": "" if delta_param is None else delta_param,
        "layer0_survivor_flag": layer0_survivor_flag(n=case.n, u=case.u),
        "layer1_family_class": layer1_class,
        "layer1_margin_M": margin_m,
        "layer1_wide_window_flag": int(layer1_class == "positive_defect_wide_window"),
        "phase_p": phase_p,
        "comparison_t": comparison_t,
        "h": h,
        "entrance_b": entrance,
        "state": state,
        "stage": stage,
        "interval_valid": audit["interval_valid"],
        "alpha": audit["alpha"],
        "beta": audit["beta"],
        "alpha_minus_beta": audit["alpha_minus_beta"],
        "lower_winner_type": audit["lower_winner_type"],
        "upper_winner_type": audit["upper_winner_type"],
        "PhiZ": audit["phi_z"],
        "phi_z_sign": audit["phi_z_sign"],
        "selector_gap": audit["selector_gap"],
        "residue_state": audit["residue_state"],
        "cocycle_state": audit["cocycle_state"],
    }


def refine_adversarial_h_values(
    *,
    detail_rows: list[dict[str, object]],
    n: int,
    sample_h_count: int,
    adversarial_top_k: int,
    adversarial_radius: int,
) -> tuple[int, ...]:
    if adversarial_top_k <= 0 or adversarial_radius <= 0:
        return ()
    seeds = sorted(detail_rows, key=adversarial_score)[: min(adversarial_top_k, len(detail_rows))]
    chosen: set[int] = set()
    budget = max(sample_h_count, adversarial_top_k * (2 * adversarial_radius + 1))
    for row in seeds:
        center = int(row["h"])
        for h in range(max(0, center - adversarial_radius), min(n - 1, center + adversarial_radius) + 1):
            chosen.add(h)
            if len(chosen) >= budget:
                return tuple(sorted(chosen))
    return tuple(sorted(chosen))


def should_run_adversarial_refine(
    *,
    detail_rows: list[dict[str, object]],
    defect: int,
    skip_baseline_refine: bool,
    refine_margin_threshold: int,
) -> bool:
    if not detail_rows:
        return False
    if skip_baseline_refine and defect == 1:
        return False
    if refine_margin_threshold <= 0:
        return True
    if any(str(row["state"]).startswith("survive_") for row in detail_rows):
        return True
    if any(row["state"] in {"alpha_gt_beta_other", "other_failure"} for row in detail_rows):
        return True
    center_cap_margins = [
        int(row["alpha_minus_beta"])
        for row in detail_rows
        if row["state"] == "alpha_gt_beta_center_cap" and row["alpha_minus_beta"] != ""
    ]
    if not center_cap_margins:
        return True
    return min(center_cap_margins) < refine_margin_threshold


def finalize_case_scan(
    *,
    case: CaseSpec,
    defect: int,
    delta_param: int | None,
    margin_m: int,
    layer1_class: str,
    h_mode: str,
    detail_rows: list[dict[str, object]],
) -> tuple[list[dict[str, object]], dict[str, object]]:
    detail_rows.sort(key=lambda row: (int(row["h"]), str(row["stage"])))
    h_states = [(int(row["h"]), str(row["state"])) for row in detail_rows]
    blocks = build_blocks(h_states)
    has_survive_center_cap = any(block.state == "survive_center_cap" for block in blocks)
    has_survive_other = any(block.state == "survive_other" for block in blocks)
    has_alpha_gt_beta_center_cap = any(block.state == "alpha_gt_beta_center_cap" for block in blocks)
    has_other_failure = any(block.state in {"alpha_gt_beta_other", "other_failure"} for block in blocks)

    center_cap_margins = [
        int(row["alpha_minus_beta"])
        for row in detail_rows
        if row["state"] == "alpha_gt_beta_center_cap" and row["alpha_minus_beta"] != ""
    ]
    other_failure_margins = [
        int(row["alpha_minus_beta"])
        for row in detail_rows
        if row["state"] == "alpha_gt_beta_other" and row["alpha_minus_beta"] != ""
    ]
    survive_rows = [row for row in detail_rows if str(row["state"]).startswith("survive_")]
    nearest_row = min(detail_rows, key=adversarial_score) if detail_rows else None
    center_cap_summary = summarize_integer_values(center_cap_margins)
    other_failure_summary = summarize_integer_values(other_failure_margins)

    summary_row = {
        "n": case.n,
        "u": case.u,
        "parent_P": case.parent_p,
        "parent_J": case.parent_j,
        "delta": defect,
        "Delta": "" if delta_param is None else delta_param,
        "layer0_survivor_flag": layer0_survivor_flag(n=case.n, u=case.u),
        "layer1_family_class": layer1_class,
        "layer1_margin_M": margin_m,
        "layer1_wide_window_flag": int(layer1_class == "positive_defect_wide_window"),
        "h_mode": h_mode,
        "sampled_h_count": len(detail_rows),
        "h_universe_size": case.n,
        "sample_coverage_ratio": f"{len(detail_rows)}/{case.n}",
        "sampled_h_values": jsonish([h for h, _ in h_states]),
        "state_block_count": len(blocks),
        "state_blocks": jsonish(
            [
                {
                    "state": block.state,
                    "start_h": block.start_h,
                    "end_h": block.end_h,
                    "length": block.length,
                }
                for block in blocks
            ]
        ),
        "survive_center_cap_ranges": jsonish(block_ranges(blocks, "survive_center_cap")),
        "alpha_gt_beta_center_cap_ranges": jsonish(block_ranges(blocks, "alpha_gt_beta_center_cap")),
        "survive_other_ranges": jsonish(block_ranges(blocks, "survive_other")),
        "other_failure_ranges": jsonish(
            tuple(
                (block.start_h, block.end_h)
                for block in blocks
                if block.state in {"alpha_gt_beta_other", "other_failure"}
            )
        ),
        "longest_survive_center_cap_block": longest_block_length(blocks, "survive_center_cap"),
        "longest_alpha_gt_beta_center_cap_block": longest_block_length(blocks, "alpha_gt_beta_center_cap"),
        "has_survive_center_cap": int(has_survive_center_cap),
        "has_survive_other": int(has_survive_other),
        "has_alpha_gt_beta_center_cap": int(has_alpha_gt_beta_center_cap),
        "survive_count": len(survive_rows),
        "closure_count": len(detail_rows) - len(survive_rows),
        "alpha_gt_beta_center_cap_count": center_cap_summary["count"],
        "alpha_gt_beta_center_cap_min": center_cap_summary["min"],
        "alpha_gt_beta_center_cap_median": center_cap_summary["median"],
        "alpha_gt_beta_center_cap_max": center_cap_summary["max"],
        "alpha_gt_beta_other_count": other_failure_summary["count"],
        "alpha_gt_beta_other_min": other_failure_summary["min"],
        "alpha_gt_beta_other_median": other_failure_summary["median"],
        "alpha_gt_beta_other_max": other_failure_summary["max"],
        "nearest_counterexample_h": "" if nearest_row is None else nearest_row["h"],
        "nearest_counterexample_state": "" if nearest_row is None else nearest_row["state"],
        "nearest_counterexample_alpha_minus_beta": "" if nearest_row is None else nearest_row["alpha_minus_beta"],
        "nearest_counterexample_selector_gap": "" if nearest_row is None else nearest_row["selector_gap"],
        "center_cap_uniform_flag": int(
            all(
                row["lower_winner_type"] == "center" and row["upper_winner_type"] == "cap"
                for row in detail_rows
            )
        ),
        "phi_z_nonnegative_on_survive_flag": int(
            all(
                row["phi_z_sign"] == "nonnegative"
                for row in detail_rows
                if row["state"] in {"survive_center_cap", "survive_other"}
            )
        ),
        "hypothesis_status": row_hypothesis_status(
            defect=defect,
            has_survive_center_cap=has_survive_center_cap,
            has_survive_other=has_survive_other,
            has_alpha_gt_beta_center_cap=has_alpha_gt_beta_center_cap,
            has_other_failure=has_other_failure,
        ),
        "lemma_f_reachability_status": lemma_f_reachability_status(
            defect=defect,
            has_survive_center_cap=has_survive_center_cap,
            has_survive_other=has_survive_other,
        ),
        "lemma_f_reachability_flag": int(
            defect != 1 and (has_survive_center_cap or has_survive_other)
        ),
    }
    return detail_rows, summary_row


def build_case_scan(
    *,
    case: CaseSpec,
    h_values: tuple[int, ...],
    h_mode: str,
    sample_h_count: int,
    adversarial_top_k: int,
    adversarial_radius: int,
    skip_baseline_refine: bool,
    refine_margin_threshold: int,
    progress_every: int,
) -> tuple[list[dict[str, object]], dict[str, object]]:
    started = time.monotonic()
    if progress_every > 0:
        print(
            f"[entry-block-row-start] n={case.n} u={case.u} "
            f"parent={case.parent_p}/{case.parent_j} mode={h_mode}",
            file=sys.stderr,
            flush=True,
        )
    row_static = build_fast_row_static(case.n, case.u)
    phase_p = case.parent_p + 2
    comparison_t = 2
    defect = case.parent_j * case.n - case.parent_p * case.u
    delta_param = defect_delta_parameter(defect=defect, parent_p=case.parent_p)
    margin_m = 8 * case.u - 5 * case.n
    layer1_class = layer1_family_class(defect=defect, margin_m=margin_m)
    if progress_every > 0:
        print(
            f"[entry-block-row-ready] n={case.n} u={case.u} "
            f"prep_s={time.monotonic() - started:.2f} h_seed_count={len(h_values)}",
            file=sys.stderr,
            flush=True,
        )

    detail_rows: list[dict[str, object]] = []
    seen_h: set[int] = set()

    def evaluate_many(target_h_values: tuple[int, ...], *, stage: str) -> None:
        for h in target_h_values:
            if h in seen_h:
                continue
            seen_h.add(h)
            row = evaluate_h(
                case=case,
                row_static=row_static,
                defect=defect,
                delta_param=delta_param,
                margin_m=margin_m,
                layer1_class=layer1_class,
                phase_p=phase_p,
                comparison_t=comparison_t,
                h=h,
                stage=stage,
            )
            detail_rows.append(row)
            eval_index = len(detail_rows)
            if progress_every > 0 and (
                eval_index == 1
                or eval_index % progress_every == 0
                or h == target_h_values[-1]
            ):
                print(
                    f"[entry-block] n={case.n} u={case.u} h={h} stage={stage} "
                    f"state={row['state']} interval_valid={row['interval_valid']} "
                    f"alpha_minus_beta={row['alpha_minus_beta']} progress={eval_index}",
                    file=sys.stderr,
                    flush=True,
                )

    evaluate_many(h_values, stage="primary")
    if h_mode == "adversarial" and should_run_adversarial_refine(
        detail_rows=detail_rows,
        defect=defect,
        skip_baseline_refine=skip_baseline_refine,
        refine_margin_threshold=refine_margin_threshold,
    ):
        refine_h_values = refine_adversarial_h_values(
            detail_rows=detail_rows,
            n=case.n,
            sample_h_count=sample_h_count,
            adversarial_top_k=adversarial_top_k,
            adversarial_radius=adversarial_radius,
        )
        evaluate_many(refine_h_values, stage="refine")

    return finalize_case_scan(
        case=case,
        defect=defect,
        delta_param=delta_param,
        margin_m=margin_m,
        layer1_class=layer1_class,
        h_mode=h_mode,
        detail_rows=detail_rows,
    )


def build_family_rows(summary_rows: list[dict[str, object]]) -> list[dict[str, object]]:
    grouped: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in summary_rows:
        grouped[(int(row["parent_P"]), int(row["parent_J"]))].append(row)

    family_rows: list[dict[str, object]] = []
    for (parent_p, parent_j), rows in sorted(grouped.items()):
        rows.sort(key=lambda row: (int(row["delta"]), int(row["n"])))
        baseline_rows = [row for row in rows if int(row["delta"]) == 1]
        defect_rows = [row for row in rows if int(row["delta"]) != 1]
        defect_min_margins = [
            (int(row["n"]), int(row["alpha_gt_beta_center_cap_min"]))
            for row in defect_rows
            if row["alpha_gt_beta_center_cap_min"] != ""
        ]
        defect_median_margins = [
            (int(row["n"]), int(row["alpha_gt_beta_center_cap_median"]))
            for row in defect_rows
            if row["alpha_gt_beta_center_cap_median"] != ""
        ]
        family_rows.append(
            {
                "parent_P": parent_p,
                "parent_J": parent_j,
                "baseline_row_count": len(baseline_rows),
                "defect_row_count": len(defect_rows),
                "baseline_supported_count": sum(
                    row["hypothesis_status"] == "baseline_block_supported" for row in baseline_rows
                ),
                "defect_penalty_supported_count": sum(
                    row["hypothesis_status"] == "defect_penalty_supported" for row in defect_rows
                ),
                "defect_counterexample_count": sum(
                    row["hypothesis_status"] == "defect_counterexample_survival" for row in defect_rows
                ),
                "lemma_f_potentially_reachable_count": sum(
                    row["lemma_f_reachability_flag"] == 1 for row in defect_rows
                ),
                "layer0_survivor_count": sum(int(row["layer0_survivor_flag"]) for row in rows),
                "wide_window_count": sum(int(row["layer1_wide_window_flag"]) for row in rows),
                "defect_min_alpha_margin_by_row": jsonish(defect_min_margins),
                "defect_median_alpha_margin_by_row": jsonish(defect_median_margins),
                "defect_min_alpha_margin_nondecreasing_flag": int(
                    all(
                        left[1] <= right[1]
                        for left, right in zip(defect_min_margins, defect_min_margins[1:])
                    )
                ),
                "defect_median_alpha_margin_nondecreasing_flag": int(
                    all(
                        left[1] <= right[1]
                        for left, right in zip(defect_median_margins, defect_median_margins[1:])
                    )
                ),
                "baseline_rows": jsonish([(int(row["n"]), int(row["u"])) for row in baseline_rows]),
                "defect_rows": jsonish([(int(row["n"]), int(row["u"])) for row in defect_rows]),
            }
        )
    return family_rows


def build_rows(
    *,
    cases_spec: str,
    h_mode: str,
    h_values: tuple[int, ...] | None,
    max_h: int,
    sample_h_count: int,
    sample_seed: int,
    adversarial_top_k: int,
    adversarial_radius: int,
    skip_baseline_refine: bool,
    refine_margin_threshold: int,
    include_rows: set[tuple[int, int]] | None,
    progress_every: int,
) -> tuple[list[dict[str, object]], list[dict[str, object]], list[dict[str, object]]]:
    detail_rows: list[dict[str, object]] = []
    summary_rows: list[dict[str, object]] = []
    for case in parse_cases_spec(cases_spec):
        if include_rows is not None and (case.n, case.u) not in include_rows:
            continue
        chosen_h = choose_case_h_values(
            case=case,
            h_mode=h_mode,
            h_values=h_values,
            max_h=max_h,
            sample_h_count=sample_h_count,
            sample_seed=sample_seed,
        )
        case_detail, summary_row = build_case_scan(
            case=case,
            h_values=chosen_h,
            h_mode=h_mode,
            sample_h_count=sample_h_count,
            adversarial_top_k=adversarial_top_k,
            adversarial_radius=adversarial_radius,
            skip_baseline_refine=skip_baseline_refine,
            refine_margin_threshold=refine_margin_threshold,
            progress_every=progress_every,
        )
        detail_rows.extend(case_detail)
        summary_rows.append(summary_row)
        if progress_every > 0:
            print(
                f"[entry-block-summary] n={case.n} u={case.u} delta={summary_row['delta']} "
                f"status={summary_row['hypothesis_status']} "
                f"survive_len={summary_row['longest_survive_center_cap_block']} "
                f"alpha_gt_beta_len={summary_row['longest_alpha_gt_beta_center_cap_block']} "
                f"min_margin={summary_row['alpha_gt_beta_center_cap_min']}",
                file=sys.stderr,
                flush=True,
            )
    family_rows = build_family_rows(summary_rows)
    return detail_rows, summary_rows, family_rows


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES, help="comma-separated n:u:P:J cases")
    parser.add_argument("--rows", default="", help="optional comma-separated n:u row filter")
    parser.add_argument(
        "--h-mode",
        choices=("dense", "sample", "adversarial"),
        default="dense",
        help="scan strategy for h when --h-values is omitted",
    )
    parser.add_argument("--h-values", default="", help="explicit comma-separated h values")
    parser.add_argument("--max-h", type=int, default=24, help="dense h scan upper bound when --h-values is omitted")
    parser.add_argument("--sample-h-count", type=int, default=128, help="sample budget for sample/adversarial modes")
    parser.add_argument("--sample-seed", type=int, default=20260704, help="base RNG seed for sample/adversarial modes")
    parser.add_argument(
        "--adversarial-top-k",
        type=int,
        default=8,
        help="number of near-counterexample seed h values to refine in adversarial mode",
    )
    parser.add_argument(
        "--adversarial-radius",
        type=int,
        default=8,
        help="local radius around each adversarial seed h in adversarial mode",
    )
    parser.add_argument(
        "--skip-baseline-refine",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="skip adversarial refinement on determinant-one baseline rows",
    )
    parser.add_argument(
        "--refine-margin-threshold",
        type=int,
        default=0,
        help=(
            "only refine automatically when the sampled minimum center/cap "
            "closure margin is below this threshold; 0 means always refine"
        ),
    )
    parser.add_argument("--output-prefix", default=DEFAULT_OUTPUT_PREFIX, help="output prefix without suffix")
    parser.add_argument(
        "--progress-every",
        type=int,
        default=0,
        help="emit streaming progress every N h-evaluations per case; 0 disables progress",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    h_values = parse_h_values(args.h_values)
    include_rows = parse_row_filter(args.rows)
    detail_rows, summary_rows, family_rows = build_rows(
        cases_spec=args.cases,
        h_mode=args.h_mode,
        h_values=h_values,
        max_h=args.max_h,
        sample_h_count=args.sample_h_count,
        sample_seed=args.sample_seed,
        adversarial_top_k=args.adversarial_top_k,
        adversarial_radius=args.adversarial_radius,
        skip_baseline_refine=args.skip_baseline_refine,
        refine_margin_threshold=args.refine_margin_threshold,
        include_rows=include_rows,
        progress_every=args.progress_every,
    )

    prefix = Path(args.output_prefix)
    append_csv_rows(prefix.with_name(prefix.name + "_detail.csv"), detail_rows)
    append_csv_rows(prefix.with_name(prefix.name + "_summary.csv"), summary_rows)
    append_csv_rows(prefix.with_name(prefix.name + "_families.csv"), family_rows)

    print(
        f"[entry-block] detail_rows={len(detail_rows)} summary_rows={len(summary_rows)} "
        f"families={len(family_rows)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
