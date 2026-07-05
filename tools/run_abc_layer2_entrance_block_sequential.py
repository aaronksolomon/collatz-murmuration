"""Sequential compact runner for ABC Layer 2 entrance-block falsification."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from decimal import Decimal, getcontext
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer1_d3_cylinder import convergent_map, infer_parent, load_catalog_rows
from tools.probe_abc_layer2_entrance_block_falsification import (
    adversarial_score,
    build_case_scan,
    build_family_rows,
    choose_case_h_values,
)
from tools.probe_abc_layer2_p1_endpoint_spectrum import CaseSpec

DEFAULT_OUTPUT_PREFIX = (
    "working_data/abc_layer2/abc_layer2_entrance_block_sequential_layer0_handoff_20260704"
)
getcontext().prec = 90
LOG2_3 = Decimal(3).ln() / Decimal(2).ln()
TWO_71 = Decimal(2) ** 71


@dataclass(frozen=True)
class CatalogShiftCase:
    n: int
    u: int
    parent_p: int
    parent_j: int
    row_type: str
    k: int
    j: int
    baseline_u: int
    u_shift: int
    defect: int
    margin_m: int
    source_mode: str
    layer0_epsilon: str
    layer0_gate: str
    layer0_survivor: bool


def row_epsilon(n: int, u: int) -> Decimal:
    """Return epsilon(n,u)=n-u*log2(3) at table-scale precision."""
    return Decimal(n) - Decimal(u) * LOG2_3


def row_layer0_gate(n: int, u: int) -> Decimal:
    """Return the Layer 0 survivor-band upper gate z/2^71."""
    return Decimal(n - u) / TWO_71


def in_layer0_survivor_band(n: int, u: int) -> bool:
    """Return whether a positive-D row survives the Layer 0 cold-row exclusion."""
    epsilon = row_epsilon(n, u)
    return epsilon > 0 and epsilon <= row_layer0_gate(n, u)


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def append_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists() and path.stat().st_size > 0
    with path.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        if not exists:
            writer.writeheader()
        writer.writerows(rows)


def rewrite_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def build_catalog_shift_cases(
    *,
    min_n: int,
    max_n: int,
    u_shift: int,
    require_wide_window: bool,
    require_layer0_survivor: bool = False,
    parent_filter: tuple[int, int] | None,
) -> list[CatalogShiftCase]:
    catalog_rows = load_catalog_rows()
    convergents = convergent_map(catalog_rows)
    cases: list[CatalogShiftCase] = []
    for row in catalog_rows:
        if row.n < min_n or row.n > max_n or not row.positive_d:
            continue
        parent = infer_parent(row, convergents=convergents)
        if parent is None:
            continue
        parent_p, parent_j = parent
        if parent_filter is not None and (parent_p, parent_j) != parent_filter:
            continue
        if row.u <= u_shift:
            continue
        u = row.u - u_shift
        defect = parent_j * row.n - parent_p * u
        margin_m = 8 * u - 5 * row.n
        if defect <= 1:
            continue
        if require_wide_window and defect >= margin_m:
            continue
        epsilon = row_epsilon(row.n, u)
        gate = row_layer0_gate(row.n, u)
        layer0_survivor = epsilon > 0 and epsilon <= gate
        if require_layer0_survivor and not layer0_survivor:
            continue
        cases.append(
            CatalogShiftCase(
                n=row.n,
                u=u,
                parent_p=parent_p,
                parent_j=parent_j,
                row_type=row.row_type,
                k=row.k,
                j=row.j,
                baseline_u=row.u,
                u_shift=u_shift,
                defect=defect,
                margin_m=margin_m,
                source_mode="shifted_strict",
                layer0_epsilon=str(epsilon),
                layer0_gate=str(gate),
                layer0_survivor=layer0_survivor,
            )
        )
    cases.sort(key=lambda item: (item.n, item.u, item.parent_p, item.parent_j))
    return cases


def build_catalog_baseline_cases(
    *,
    min_n: int,
    max_n: int,
    require_layer0_survivor: bool,
    parent_filter: tuple[int, int] | None,
) -> list[CatalogShiftCase]:
    """Return determinant-one catalog rows that pass the requested theory gates."""
    catalog_rows = load_catalog_rows()
    convergents = convergent_map(catalog_rows)
    cases: list[CatalogShiftCase] = []
    for row in catalog_rows:
        if row.n < min_n or row.n > max_n or not row.positive_d:
            continue
        parent = infer_parent(row, convergents=convergents)
        if parent is None:
            continue
        parent_p, parent_j = parent
        if parent_filter is not None and (parent_p, parent_j) != parent_filter:
            continue
        defect = parent_j * row.n - parent_p * row.u
        margin_m = 8 * row.u - 5 * row.n
        if defect != 1 or not (0 <= defect < margin_m):
            continue
        epsilon = row_epsilon(row.n, row.u)
        gate = row_layer0_gate(row.n, row.u)
        layer0_survivor = epsilon > 0 and epsilon <= gate
        if require_layer0_survivor and not layer0_survivor:
            continue
        cases.append(
            CatalogShiftCase(
                n=row.n,
                u=row.u,
                parent_p=parent_p,
                parent_j=parent_j,
                row_type=row.row_type,
                k=row.k,
                j=row.j,
                baseline_u=row.u,
                u_shift=0,
                defect=defect,
                margin_m=margin_m,
                source_mode="catalog_baseline",
                layer0_epsilon=str(epsilon),
                layer0_gate=str(gate),
                layer0_survivor=layer0_survivor,
            )
        )
    cases.sort(key=lambda item: (item.n, item.u, item.parent_p, item.parent_j))
    return cases


def build_shift_case(
    *,
    row_n: int,
    row_u: int,
    row_type: str,
    row_k: int,
    row_j: int,
    parent_p: int,
    parent_j: int,
    u_shift: int,
    require_wide_window: bool,
) -> CatalogShiftCase | None:
    u = row_u - u_shift
    defect = parent_j * row_n - parent_p * u
    margin_m = 8 * u - 5 * row_n
    if defect <= 1:
        return None
    if require_wide_window and defect >= margin_m:
        return None
    epsilon = row_epsilon(row_n, u)
    gate = row_layer0_gate(row_n, u)
    layer0_survivor = epsilon > 0 and epsilon <= gate
    return CatalogShiftCase(
        n=row_n,
        u=u,
        parent_p=parent_p,
        parent_j=parent_j,
        row_type=row_type,
        k=row_k,
        j=row_j,
        baseline_u=row_u,
        u_shift=u_shift,
        defect=defect,
        margin_m=margin_m,
        source_mode="shifted_strict",
        layer0_epsilon=str(epsilon),
        layer0_gate=str(gate),
        layer0_survivor=layer0_survivor,
    )


def build_catalog_all_shift_cases(  # noqa: C901
    *,
    min_n: int,
    max_n: int,
    max_u_shift: int,
    require_wide_window: bool,
    require_layer0_survivor: bool,
    parent_filter: tuple[int, int] | None,
) -> list[CatalogShiftCase]:
    """Return every positive-defect shift of determinant-one catalog rows."""
    catalog_rows = load_catalog_rows()
    convergents = convergent_map(catalog_rows)
    cases: list[CatalogShiftCase] = []
    for row in catalog_rows:
        if row.n < min_n or row.n > max_n or not row.positive_d:
            continue
        parent = infer_parent(row, convergents=convergents)
        if parent is None:
            continue
        parent_p, parent_j = parent
        if parent_filter is not None and (parent_p, parent_j) != parent_filter:
            continue
        baseline_defect = parent_j * row.n - parent_p * row.u
        if baseline_defect != 1:
            continue
        baseline_margin = 8 * row.u - 5 * row.n
        if require_wide_window:
            last_shift = (baseline_margin - 2) // (parent_p + 8)
        else:
            last_shift = max(0, row.u - 1)
        if max_u_shift > 0:
            last_shift = min(last_shift, max_u_shift)
        for u_shift in range(1, last_shift + 1):
            case = build_shift_case(
                row_n=row.n,
                row_u=row.u,
                row_type=row.row_type,
                row_k=row.k,
                row_j=row.j,
                parent_p=parent_p,
                parent_j=parent_j,
                u_shift=u_shift,
                require_wide_window=require_wide_window,
            )
            if case is None:
                continue
            if require_layer0_survivor and not case.layer0_survivor:
                continue
            cases.append(case)
    cases.sort(key=lambda item: (item.n, item.u, item.parent_p, item.parent_j))
    return cases


def build_theory_handoff_cases(
    *,
    min_n: int,
    max_n: int,
    max_u_shift: int,
    parent_filter: tuple[int, int] | None,
) -> list[CatalogShiftCase]:
    """Return the Layer 0 survivor / Layer 1.5 main-cylinder handoff frontier."""
    baseline = build_catalog_baseline_cases(
        min_n=min_n,
        max_n=max_n,
        require_layer0_survivor=True,
        parent_filter=parent_filter,
    )
    shifted = build_catalog_all_shift_cases(
        min_n=min_n,
        max_n=max_n,
        max_u_shift=max_u_shift,
        require_wide_window=True,
        require_layer0_survivor=True,
        parent_filter=parent_filter,
    )
    deduped = {
        (case.n, case.u, case.parent_p, case.parent_j): case
        for case in [*baseline, *shifted]
    }
    return sorted(deduped.values(), key=lambda item: (item.n, item.u, item.parent_p, item.parent_j))


def build_mechanics_handoff_cases(
    *,
    min_n: int,
    max_n: int,
    max_u_shift: int,
    parent_filter: tuple[int, int] | None,
) -> list[CatalogShiftCase]:
    """Return the Layer 1.5 main-cylinder frontier, ignoring the Barina gate."""
    baseline = build_catalog_baseline_cases(
        min_n=min_n,
        max_n=max_n,
        require_layer0_survivor=False,
        parent_filter=parent_filter,
    )
    shifted = build_catalog_all_shift_cases(
        min_n=min_n,
        max_n=max_n,
        max_u_shift=max_u_shift,
        require_wide_window=True,
        require_layer0_survivor=False,
        parent_filter=parent_filter,
    )
    deduped = {
        (case.n, case.u, case.parent_p, case.parent_j): case
        for case in [*baseline, *shifted]
    }
    return sorted(deduped.values(), key=lambda item: (item.n, item.u, item.parent_p, item.parent_j))


def parse_parent_filter(spec: str) -> tuple[int, int] | None:
    item = spec.strip()
    if not item:
        return None
    p_text, j_text = item.split(":")
    return int(p_text), int(j_text)


def interesting_detail_rows(
    *,
    detail_rows: list[dict[str, object]],
    near_margin_threshold: int,
    top_near_miss_k: int,
    max_failure_examples_per_state: int,
) -> list[dict[str, object]]:
    interesting: dict[tuple[int, str], dict[str, object]] = {}
    failure_buckets: dict[str, list[dict[str, object]]] = {
        "alpha_gt_beta_other": [],
        "other_failure": [],
    }
    for row in detail_rows:
        state = str(row["state"])
        alpha_minus_beta = row["alpha_minus_beta"]
        key = (int(row["h"]), str(row["stage"]))
        if state.startswith("survive_"):
            interesting[key] = row
            continue
        if state in {"alpha_gt_beta_other", "other_failure"}:
            failure_buckets[state].append(row)
            continue
        if (
            alpha_minus_beta != ""
            and int(alpha_minus_beta) <= near_margin_threshold
        ):
            interesting[key] = row
    for state_rows in failure_buckets.values():
        for row in sorted(state_rows, key=adversarial_score)[:max_failure_examples_per_state]:
            interesting[(int(row["h"]), str(row["stage"]))] = row
    near_sorted = sorted(detail_rows, key=adversarial_score)[:top_near_miss_k]
    for row in near_sorted:
        interesting[(int(row["h"]), str(row["stage"]))] = row
    return sorted(interesting.values(), key=lambda row: (int(row["h"]), str(row["stage"])))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=1)
    parser.add_argument("--max-n", type=int, default=10**23)
    parser.add_argument(
        "--queue-mode",
        choices=(
            "theory_handoff",
            "mechanics_handoff",
            "catalog_baseline",
            "catalog_baseline_all",
            "shifted_strict",
            "shifted_strict_all",
            "shifted_strict_layer0",
        ),
        default="theory_handoff",
        help=(
            "row source: theory_handoff is Layer 0 survivor band plus Layer 1.5 "
            "main-cylinder handoff; mechanics_handoff ignores the Barina gate"
        ),
    )
    parser.add_argument("--u-shift", type=int, default=1)
    parser.add_argument(
        "--max-u-shift",
        type=int,
        default=0,
        help="cap all-shift enumeration; 0 means use the Layer 1.5 cylinder bound",
    )
    parser.add_argument("--parent-filter", default="", help="optional P:J parent filter")
    parser.add_argument(
        "--require-wide-window",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="restrict to rows still inside the Layer 1 wide-window family",
    )
    parser.add_argument(
        "--max-rows",
        type=int,
        default=0,
        help="optional cap on the number of sequential rows; 0 means no cap",
    )
    parser.add_argument(
        "--h-mode",
        choices=("dense", "sample", "adversarial"),
        default="adversarial",
    )
    parser.add_argument("--sample-h-count", type=int, default=192)
    parser.add_argument("--sample-seed", type=int, default=20260704)
    parser.add_argument("--adversarial-top-k", type=int, default=16)
    parser.add_argument("--adversarial-radius", type=int, default=6)
    parser.add_argument(
        "--skip-baseline-refine",
        action=argparse.BooleanOptionalAction,
        default=True,
    )
    parser.add_argument("--refine-margin-threshold", type=int, default=16)
    parser.add_argument("--progress-every", type=int, default=32)
    parser.add_argument(
        "--near-margin-threshold",
        type=int,
        default=32,
        help="retain detail rows whose alpha-beta closure margin is at most this threshold",
    )
    parser.add_argument("--top-near-miss-k", type=int, default=12)
    parser.add_argument("--max-failure-examples-per-state", type=int, default=8)
    parser.add_argument(
        "--list-queue",
        action="store_true",
        help="print selected rows and exit without running Layer 2 scans",
    )
    parser.add_argument("--output-prefix", default=DEFAULT_OUTPUT_PREFIX)
    return parser


def build_queue_from_args(args: argparse.Namespace) -> list[CatalogShiftCase]:
    parent_filter = parse_parent_filter(args.parent_filter)
    if args.queue_mode == "theory_handoff":
        return build_theory_handoff_cases(
            min_n=args.min_n,
            max_n=args.max_n,
            max_u_shift=args.max_u_shift,
            parent_filter=parent_filter,
        )
    if args.queue_mode == "mechanics_handoff":
        return build_mechanics_handoff_cases(
            min_n=args.min_n,
            max_n=args.max_n,
            max_u_shift=args.max_u_shift,
            parent_filter=parent_filter,
        )
    if args.queue_mode == "catalog_baseline":
        return build_catalog_baseline_cases(
            min_n=args.min_n,
            max_n=args.max_n,
            require_layer0_survivor=True,
            parent_filter=parent_filter,
        )
    if args.queue_mode == "catalog_baseline_all":
        return build_catalog_baseline_cases(
            min_n=args.min_n,
            max_n=args.max_n,
            require_layer0_survivor=False,
            parent_filter=parent_filter,
        )
    if args.queue_mode == "shifted_strict":
        return build_catalog_shift_cases(
            min_n=args.min_n,
            max_n=args.max_n,
            u_shift=args.u_shift,
            require_wide_window=args.require_wide_window,
            require_layer0_survivor=False,
            parent_filter=parent_filter,
        )
    if args.queue_mode == "shifted_strict_all":
        return build_catalog_all_shift_cases(
            min_n=args.min_n,
            max_n=args.max_n,
            max_u_shift=args.max_u_shift,
            require_wide_window=args.require_wide_window,
            require_layer0_survivor=False,
            parent_filter=parent_filter,
        )
    if args.queue_mode == "shifted_strict_layer0":
        return build_catalog_all_shift_cases(
            min_n=args.min_n,
            max_n=args.max_n,
            max_u_shift=args.max_u_shift,
            require_wide_window=args.require_wide_window,
            require_layer0_survivor=True,
            parent_filter=parent_filter,
        )
    raise ValueError(f"unsupported queue mode: {args.queue_mode}")


def print_queue(queue: list[CatalogShiftCase]) -> None:
    fieldnames = [
        "source_mode",
        "n",
        "u",
        "parent_p",
        "parent_j",
        "defect",
        "margin_M",
        "baseline_u",
        "u_shift",
        "layer0_survivor",
        "layer0_epsilon",
        "layer0_gate",
        "catalog_row_type",
        "catalog_k",
        "catalog_j",
    ]
    writer = csv.DictWriter(sys.stdout, fieldnames=fieldnames)
    writer.writeheader()
    for item in queue:
        writer.writerow(
            {
                "source_mode": item.source_mode,
                "n": item.n,
                "u": item.u,
                "parent_p": item.parent_p,
                "parent_j": item.parent_j,
                "defect": item.defect,
                "margin_M": item.margin_m,
                "baseline_u": item.baseline_u,
                "u_shift": item.u_shift,
                "layer0_survivor": int(item.layer0_survivor),
                "layer0_epsilon": item.layer0_epsilon,
                "layer0_gate": item.layer0_gate,
                "catalog_row_type": item.row_type,
                "catalog_k": item.k,
                "catalog_j": item.j,
            }
        )


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    queue = build_queue_from_args(args)
    if args.max_rows > 0:
        queue = queue[: args.max_rows]
    if not queue:
        raise SystemExit("no sequential cases matched the requested filters")
    if args.list_queue:
        print_queue(queue)
        return 0

    prefix = Path(args.output_prefix)
    detail_path = prefix.with_name(prefix.name + "_interesting_detail.csv")
    summary_path = prefix.with_name(prefix.name + "_summary.csv")
    family_path = prefix.with_name(prefix.name + "_families.csv")

    summary_rows_accum: list[dict[str, object]] = []
    started = time.monotonic()
    for index, item in enumerate(queue, start=1):
        case = CaseSpec(
            n=item.n,
            u=item.u,
            parent_p=item.parent_p,
            parent_j=item.parent_j,
        )
        if args.progress_every > 0:
            print(
                f"[entry-block-seq-start] row={index}/{len(queue)} n={item.n} u={item.u} "
                f"baseline_u={item.baseline_u} shift={item.u_shift} "
                f"source={item.source_mode} layer0={int(item.layer0_survivor)} "
                f"parent={item.parent_p}/{item.parent_j} delta={item.defect}",
                file=sys.stderr,
                flush=True,
            )
        h_values = choose_case_h_values(
            case=case,
            h_mode=args.h_mode,
            h_values=None,
            max_h=case.n - 1 if args.h_mode == "dense" else 24,
            sample_h_count=args.sample_h_count,
            sample_seed=args.sample_seed,
        )
        detail_rows, summary_row = build_case_scan(
            case=case,
            h_values=h_values,
            h_mode=args.h_mode,
            sample_h_count=args.sample_h_count,
            adversarial_top_k=args.adversarial_top_k,
            adversarial_radius=args.adversarial_radius,
            skip_baseline_refine=args.skip_baseline_refine,
            refine_margin_threshold=args.refine_margin_threshold,
            progress_every=args.progress_every,
        )
        summary_row = dict(summary_row)
        summary_row["catalog_row_type"] = item.row_type
        summary_row["catalog_k"] = item.k
        summary_row["catalog_j"] = item.j
        summary_row["baseline_u"] = item.baseline_u
        summary_row["u_shift"] = item.u_shift
        summary_row["margin_M"] = item.margin_m
        summary_row["queue_source_mode"] = item.source_mode
        summary_row["layer0_survivor"] = int(item.layer0_survivor)
        summary_row["layer0_epsilon"] = item.layer0_epsilon
        summary_row["layer0_gate"] = item.layer0_gate
        summary_row["queue_index"] = index

        kept_detail_rows = interesting_detail_rows(
            detail_rows=detail_rows,
            near_margin_threshold=args.near_margin_threshold,
            top_near_miss_k=args.top_near_miss_k,
            max_failure_examples_per_state=args.max_failure_examples_per_state,
        )
        append_rows(detail_path, kept_detail_rows)
        append_rows(summary_path, [summary_row])
        summary_rows_accum.append(summary_row)
        rewrite_rows(family_path, build_family_rows(summary_rows_accum))

        elapsed = max(time.monotonic() - started, 1e-9)
        print(
            f"[entry-block-seq] row={index}/{len(queue)} n={item.n} u={item.u} "
            f"baseline_u={item.baseline_u} shift={item.u_shift} source={item.source_mode} "
            f"layer0={int(item.layer0_survivor)} delta={item.defect} "
            f"status={summary_row['hypothesis_status']} "
            f"min_margin={summary_row['alpha_gt_beta_center_cap_min']} "
            f"interesting_h={len(kept_detail_rows)} rate={index / elapsed:.2f}_rows_per_s",
            file=sys.stderr,
            flush=True,
        )

    print(f"interesting_detail_written={detail_path}")
    print(f"summary_written={summary_path}")
    print(f"families_written={family_path}")
    print(f"rows_scanned={len(queue)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
