"""Focused P3 arrival-atlas probe for ABC Layer 1.5.

This probe tests the arrival-region picture from the updated
`abc-layer1-work.md` without broad row scans. For each observed determinant-one
parent ray and selected boundary offset `Delta`, it:

- computes the predicted same-cylinder and CF-small thresholds,
- generates rows near those thresholds,
- records the local word at the support phase `q_{J+1}+1`,
- records the arithmetic branch label from the determinant window,
- and, for rows below a configurable size cap, runs a cheap sampled
  active/carry check near that support phase.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ab_sturmian_layer import (
    DEFAULT_CENTERED_GATE,
    DEFAULT_FLOOR_GATE,
    build_row_bundles,
    harmful_middle_shape,
    manual_row_summary,
)
from tools.probe_abc_layer1_d3_cylinder import TARGET_CYLINDER
from tools.probe_abc_layer1_falsification import active_cell_intervals_for_candidates

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer15_p3/abc_layer15_p3_arrival_atlas_20260702"
DEFAULT_RAY_SPECS = "84:53:65:41,1054:665:485:306"
DEFAULT_DELTA_LIST = "1,2,4"


@dataclass(frozen=True)
class RaySpec:
    parent_p: int
    parent_j: int
    seed_a: int
    seed_b: int


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def parse_int_list(spec: str) -> tuple[int, ...]:
    values: list[int] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        values.append(int(item))
    if not values:
        raise ValueError("expected at least one integer")
    return tuple(values)


def parse_ray_specs(spec: str) -> tuple[RaySpec, ...]:
    rays: list[RaySpec] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        p_text, j_text, a_text, b_text = item.split(":")
        rays.append(
            RaySpec(
                parent_p=int(p_text),
                parent_j=int(j_text),
                seed_a=int(a_text),
                seed_b=int(b_text),
            )
        )
    if not rays:
        raise ValueError("expected at least one ray")
    return tuple(rays)


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        if not exists or path.stat().st_size == 0:
            writer.writeheader()
        writer.writerows(rows)


def ceil_div(numerator: int, denominator: int) -> int:
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -((-numerator) // denominator)


def floor_div(numerator: int, denominator: int) -> int:
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return numerator // denominator


def predicted_k_cyl_min(*, ray: RaySpec, delta: int) -> int:
    numerator = (ray.parent_p + 8) * delta + 1 - (8 * ray.seed_b - 5 * ray.seed_a)
    denominator = 8 * ray.parent_j - 5 * ray.parent_p
    if denominator <= 0:
        raise ValueError("arrival theorem requires 8J - 5P > 0")
    # strict inequality: k > numerator / denominator
    return floor_div(numerator, denominator) + 1


def predicted_k_cfsmall_min(*, ray: RaySpec, delta: int) -> int:
    numerator = ray.parent_p * delta * ray.parent_j + ray.parent_j + delta - ray.seed_b
    denominator = ray.parent_j
    # strict inequality: k > P*Delta + (J + Delta - B)/J
    return floor_div(numerator, denominator) + 1


def row_for(ray: RaySpec, *, delta: int, k: int) -> tuple[int, int, int]:
    n = ray.seed_a + k * ray.parent_p
    ray_u = ray.seed_b + k * ray.parent_j
    u = ray_u - delta
    if n <= 0 or u <= 0:
        raise ValueError("generated row must be positive")
    return n, u, ray_u


def determinant_defect(ray: RaySpec, *, n: int, u: int) -> int:
    return ray.parent_j * n - ray.parent_p * u


def support_phase_for_parent(ray: RaySpec, *, n: int, u: int) -> tuple[int, int]:
    support_index = ray.parent_j + 1
    support_point = (support_index * n) // u
    return support_index, support_point + 1


def gap_at_index(n: int, u: int, j: int) -> int:
    return ((j + 1) * n) // u - (j * n) // u


def local_word_for_support_index(
    n: int,
    u: int,
    *,
    support_index: int,
    radius: int = 3,
) -> str:
    start = max(0, support_index - radius)
    stop = min(u, support_index + radius + 1)
    return "-".join(str(gap_at_index(n, u, j)) for j in range(start, stop))


def branch_label(*, defect: int, margin: int, parent_j: int, u: int) -> str:
    if not (0 <= defect < margin):
        return "outside-cylinder"
    if defect * parent_j < u:
        return "cf-small"
    return "wide-window"


def choose_probe_k_values(
    *,
    ray: RaySpec,
    delta: int,
    include_deep_offset: int,
) -> tuple[int, ...]:
    k_cyl = predicted_k_cyl_min(ray=ray, delta=delta)
    k_cf = predicted_k_cfsmall_min(ray=ray, delta=delta)
    picks = {
        max(0, k_cyl - 1),
        k_cyl,
        k_cyl + 1,
        k_cyl + include_deep_offset,
        max(0, k_cf - 1),
        k_cf,
    }
    return tuple(sorted(picks))


def cheap_active_carry_sample(
    *,
    n: int,
    u: int,
    phase: int,
) -> tuple[str, str]:
    summary = manual_row_summary(
        n=n,
        u=u,
        row_type="manual-p3-arrival",
        catalog_notes=f"p3 arrival atlas row n={n}, u={u}",
    )
    bundle = build_row_bundles(catalog_items=[summary])[0]
    candidates = tuple(
        sorted(
            {
                phase % n,
                (phase - 1) % n,
                (phase + 1) % n,
            }
        )
    )
    entrances = tuple(
        sorted(
            {
                phase % n,
                (phase - 1) % n,
                (phase + 1) % n,
            }
        )
    )
    epsilon_gate = DEFAULT_CENTERED_GATE / n
    active_found = 0
    harmful_found = 0
    corridor_labels: set[str] = set()

    for entrance in entrances:
        intervals = active_cell_intervals_for_candidates(
            bundle.word,
            entrance=entrance,
            ab_values=bundle.ab_values,
            ab_floor=bundle.ab_floor,
            floor_gate=DEFAULT_FLOOR_GATE,
            epsilon=epsilon_gate,
            candidates=candidates,
        )
        if not intervals:
            continue
        active_found = 1
        for interval in intervals:
            audit = harmful_middle_shape(
                interval_first=int(interval["first"]),
                interval_last=int(interval["last"]),
                ell=int(interval["ell"]),
                odd=int(interval["odd"]),
                offset=int(interval["offset"]),
            )
            if int(audit["q_count"]) <= 1:
                corridor_labels.add("singleton-residue")
            elif int(interval["odd"]) == 0:
                corridor_labels.add("dyadic-trivial")
            else:
                corridor_labels.add("sparse-residue-corridor")
            residue = int(audit["q_residue"])
            modulus = int(audit["q_modulus"])
            if modulus > 0 and int(interval["first"]) <= residue <= int(interval["last"]):
                harmful_found = 1
    if active_found == 0:
        return "quiet-sample", "-"
    if harmful_found == 1:
        return "harmful-sample", jsonish(sorted(corridor_labels))
    return "active-sample", jsonish(sorted(corridor_labels))


def summary_rows_from(details: list[dict[str, object]]) -> list[dict[str, object]]:
    grouped: dict[tuple[int, int, int, int], list[dict[str, object]]] = {}
    for row in details:
        key = (
            int(row["parent_P"]),
            int(row["parent_J"]),
            int(row["seed_A"]),
            int(row["delta"]),
        )
        grouped.setdefault(key, []).append(row)

    summary_rows: list[dict[str, object]] = []
    for key in sorted(grouped):
        rows = sorted(grouped[key], key=lambda row: int(row["k"]))
        summary_rows.append(
            {
                "parent_P": key[0],
                "parent_J": key[1],
                "seed_A": key[2],
                "seed_B": int(rows[0]["seed_B"]),
                "delta": key[3],
                "pred_k_cyl_min": int(rows[0]["pred_k_cyl_min"]),
                "pred_k_cfsmall_min": int(rows[0]["pred_k_cfsmall_min"]),
                "tested_k_values": jsonish([int(row["k"]) for row in rows]),
                "word_match_count": sum(int(row["target_cylinder_flag"]) for row in rows),
                "sampled_active_count": sum(row["active_sample_label"] == "active-sample" for row in rows),
                "sampled_harmful_count": sum(row["active_sample_label"] == "harmful-sample" for row in rows),
                "observed_branch_labels": jsonish(sorted({str(row["branch_label"]) for row in rows})),
                "observed_words": jsonish(sorted({str(row["local_word"]) for row in rows})),
            }
        )
    return summary_rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ray-specs", default=DEFAULT_RAY_SPECS)
    parser.add_argument("--deltas", default=DEFAULT_DELTA_LIST)
    parser.add_argument("--include-deep-offset", type=int, default=8)
    parser.add_argument("--max-active-sample-n", type=int, default=120_000)
    parser.add_argument("--progress-every", type=int, default=3)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rays = parse_ray_specs(args.ray_specs)
    deltas = parse_int_list(args.deltas)
    detail_path = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    summary_path = args.output_prefix.parent / f"{args.output_prefix.name}_summary.csv"
    if detail_path.exists():
        detail_path.unlink()
    if summary_path.exists():
        summary_path.unlink()

    started = time.monotonic()
    detail_rows: list[dict[str, object]] = []
    case_index = 0

    for ray in rays:
        for delta in deltas:
            pred_k_cyl = predicted_k_cyl_min(ray=ray, delta=delta)
            pred_k_cf = predicted_k_cfsmall_min(ray=ray, delta=delta)
            for k in choose_probe_k_values(
                ray=ray,
                delta=delta,
                include_deep_offset=args.include_deep_offset,
            ):
                case_index += 1
                n, u, ray_u = row_for(ray, delta=delta, k=k)
                defect = determinant_defect(ray, n=n, u=u)
                margin = 8 * u - 5 * n
                support_index, phase = support_phase_for_parent(ray, n=n, u=u)
                local_word = local_word_for_support_index(n, u, support_index=support_index)
                label = branch_label(defect=defect, margin=margin, parent_j=ray.parent_j, u=u)
                active_sample_label = "skipped-large-n"
                active_sample_family = "-"
                if n <= args.max_active_sample_n:
                    active_sample_label, active_sample_family = cheap_active_carry_sample(
                        n=n,
                        u=u,
                        phase=phase,
                    )
                row = {
                    "parent_P": ray.parent_p,
                    "parent_J": ray.parent_j,
                    "seed_A": ray.seed_a,
                    "seed_B": ray.seed_b,
                    "delta": delta,
                    "k": k,
                    "ray_u": ray_u,
                    "n": n,
                    "u": u,
                    "pred_k_cyl_min": pred_k_cyl,
                    "pred_k_cfsmall_min": pred_k_cf,
                    "determinant_defect": defect,
                    "margin_M": margin,
                    "support_index_J_plus_1": support_index,
                    "support_phase_qj_plus_1": phase,
                    "local_word": local_word,
                    "target_cylinder_flag": int(local_word == TARGET_CYLINDER),
                    "branch_label": label,
                    "cf_small_flag": int(defect * ray.parent_j < u),
                    "inside_cylinder_window_flag": int(0 <= defect < margin),
                    "active_sample_label": active_sample_label,
                    "active_sample_family": active_sample_family,
                }
                detail_rows.append(row)
                append_csv_rows(detail_path, [row])
                elapsed = max(time.monotonic() - started, 1e-9)
                print(
                    f"[abc-p3-arrival] P/J={ray.parent_p}/{ray.parent_j} delta={delta} "
                    f"k={k} n={n} branch={label} word={local_word} "
                    f"sample={active_sample_label} rate={case_index / elapsed:.2f}_cases_per_s",
                    file=sys.stderr,
                    flush=True,
                )

    summary_rows = summary_rows_from(detail_rows)
    append_csv_rows(summary_path, summary_rows)
    print(f"rows_written={detail_path}")
    print(f"summary_written={summary_path}")
    print(f"detail_rows={len(detail_rows)}")
    print(f"summary_rows={len(summary_rows)}")


if __name__ == "__main__":
    main()
