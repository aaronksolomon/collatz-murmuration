"""Cheap streamed D.5 Delta-boundary slack probe for ABC Layer 1."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import max_one_count_positive_denom
from tools.probe_ab_sturmian_layer import (
    build_row_bundles,
    harmful_middle_shape,
    is_ab_model_supported,
    manual_row_summary,
)
from tools.probe_abc_layer1_falsification import (
    active_cell_intervals_for_candidates,
    choose_targeted_entrances,
    choose_targeted_minimizers,
)

ALPHA = math.log2(3)
DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer1_d5/abc_layer1_d5_delta_slack_20260701"
DEFAULT_N_LIST = "4096,8192,12288,16384,19457"
DEFAULT_DELTA_LIST = "0,1,2,4"


def jsonish(value: object) -> str:
    """Return a compact JSON string."""
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def parse_int_list(spec: str) -> tuple[int, ...]:
    """Parse a comma-separated nonnegative integer list."""
    values: list[int] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        value = int(item)
        if value < 0:
            raise ValueError("expected nonnegative integers")
        values.append(value)
    if not values:
        raise ValueError("expected at least one value")
    return tuple(values)


def build_row_summaries(
    *,
    n_list: tuple[int, ...],
    delta_list: tuple[int, ...],
) -> list[dict[str, object]]:
    """Return manual summaries for the requested `(n, Delta)` panel."""
    rows: list[dict[str, object]] = []
    for n in n_list:
        u_max = max_one_count_positive_denom(n)
        for delta in delta_list:
            u = u_max - delta
            if u <= 0:
                continue
            rows.append(
                manual_row_summary(
                    n=n,
                    u=u,
                    row_type="manual-d5-delta",
                    catalog_notes=f"d5 delta slack row n={n}, u={u}, delta={delta}",
                )
            )
    return rows


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    """Append rows to a CSV, writing the header on first creation."""
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        if not exists or path.stat().st_size == 0:
            writer.writeheader()
        writer.writerows(rows)


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write one CSV output."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)


def build_summary_rows(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    """Build one compact summary row per Delta."""
    by_delta: dict[int, list[dict[str, object]]] = {}
    for row in rows:
        by_delta.setdefault(int(row["delta"]), []).append(row)

    summary_rows: list[dict[str, object]] = []
    for delta in sorted(by_delta):
        items = by_delta[delta]
        summary_rows.append(
            {
                "delta": delta,
                "row_count": len(items),
                "active_row_count": sum(int(item["active_sample_flag"]) for item in items),
                "harmful_row_count": sum(int(item["harmful_sample_flag"]) for item in items),
                "negative_slack_row_count": sum(int(item["layer0_negative_slack_flag"]) for item in items),
                "min_epsilon": min(float(item["epsilon_direct"]) for item in items),
                "max_epsilon": max(float(item["epsilon_direct"]) for item in items),
                "min_layer0_slack": min(float(item["layer0_slack"]) for item in items),
                "max_layer0_slack": max(float(item["layer0_slack"]) for item in items),
            }
        )
    return summary_rows


def cheap_selector_metrics(
    *,
    interval_first: int,
    interval_last: int,
    q_residue: int,
    q_modulus: int,
) -> tuple[int, int, int]:
    """Return only the selector quantities needed for D.5 without huge string conversion."""
    width = interval_last - interval_first + 1
    tau = (interval_last - q_residue) % q_modulus
    gap = tau - width
    harmful_nonempty = int(interval_first <= q_residue <= interval_last)
    return gap, width, harmful_nonempty


def run_probe(
    *,
    n_list: tuple[int, ...],
    delta_list: tuple[int, ...],
    sample_count: int,
    minimizer_sample_count: int,
    centered_gate: Fraction,
    floor_gate: Fraction,
    progress_every: int,
    output_prefix: Path,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    """Run the cheap D.5 panel and checkpoint rows as they complete."""
    summaries = build_row_summaries(n_list=n_list, delta_list=delta_list)
    bundles = build_row_bundles(catalog_items=summaries)
    bundle_by_key = {
        (int(bundle.summary["n"]), int(bundle.summary["u"])): bundle
        for bundle in bundles
    }
    ordered_keys = [(int(summary["n"]), int(summary["u"])) for summary in summaries]

    detailed_rows: list[dict[str, object]] = []
    started = time.monotonic()
    detail_path = output_prefix.parent / f"{output_prefix.name}_rows.csv"
    summary_path = output_prefix.parent / f"{output_prefix.name}_summary.csv"
    if detail_path.exists():
        detail_path.unlink()
    if summary_path.exists():
        summary_path.unlink()

    for index, key in enumerate(ordered_keys, start=1):
        n, u = key
        delta = max_one_count_positive_denom(n) - u
        bundle = bundle_by_key[key]
        rec = bundle.rec
        sampled_entrances = choose_targeted_entrances(
            n=n,
            p_star=rec.p_star,
            m=rec.m,
            sample_count=sample_count,
        )
        sampled_minimizers = choose_targeted_minimizers(
            n=n,
            p_star=rec.p_star,
            sample_count=minimizer_sample_count,
        )

        epsilon_gate = centered_gate / n
        active_found = 0
        harmful_found = 0
        min_gap: int | None = None
        max_width = 0
        stop_reason = "sample-complete-no-active-found"
        sampled_active_entrances = 0

        for entrance in sampled_entrances:
            candidate_intervals = active_cell_intervals_for_candidates(
                bundle.word,
                entrance=entrance,
                ab_values=bundle.ab_values,
                ab_floor=bundle.ab_floor,
                floor_gate=floor_gate,
                epsilon=epsilon_gate,
                candidates=sampled_minimizers,
            )
            if not candidate_intervals:
                continue

            active_found = 1
            sampled_active_entrances += 1
            stop_reason = "sample-complete-active-found"
            entrance_harmful = 0
            for interval in candidate_intervals:
                audit = harmful_middle_shape(
                    interval_first=int(interval["first"]),
                    interval_last=int(interval["last"]),
                    ell=int(interval["ell"]),
                    odd=int(interval["odd"]),
                    offset=int(interval["offset"]),
                )
                gap, width, harmful_nonempty = cheap_selector_metrics(
                    interval_first=int(interval["first"]),
                    interval_last=int(interval["last"]),
                    q_residue=audit["q_residue"],
                    q_modulus=audit["q_modulus"],
                )
                if min_gap is None or gap < min_gap:
                    min_gap = gap
                max_width = max(max_width, width)
                if harmful_nonempty == 1:
                    entrance_harmful = 1
            if entrance_harmful:
                harmful_found = 1
                stop_reason = "sample-complete-harmful-found"
                break
            if delta == 0:
                stop_reason = "early-exit-delta0-active-found"
                break
            if delta > 0:
                stop_reason = "early-exit-positive-delta-active-found"
                break

        u_max = max_one_count_positive_denom(n)
        phi_n = (n / ALPHA) - u_max
        epsilon_direct = n - ALPHA * u
        epsilon_predicted = ALPHA * (delta + phi_n)
        z = n - u
        layer0_slack = (z / (2**71)) - epsilon_direct
        unit_slack = z - epsilon_direct
        row = {
            "n": n,
            "u": u,
            "u_max": u_max,
            "delta": delta,
            "phi_n": f"{phi_n:.15f}",
            "epsilon_direct": f"{epsilon_direct:.15f}",
            "epsilon_predicted": f"{epsilon_predicted:.15f}",
            "epsilon_formula_error": f"{abs(epsilon_direct - epsilon_predicted):.3e}",
            "z": z,
            "layer0_slack": f"{layer0_slack:.15f}",
            "unit_slack": f"{unit_slack:.15f}",
            "layer0_negative_slack_flag": int(layer0_slack < 0),
            "ab_model_supported": int(is_ab_model_supported(n, u)),
            "sample_mode": "targeted",
            "sampled_entrances": jsonish(list(sampled_entrances)),
            "sampled_minimizers": jsonish(list(sampled_minimizers)),
            "sampled_active_entrances": sampled_active_entrances,
            "active_sample_flag": active_found,
            "harmful_sample_flag": harmful_found,
            "min_selector_gap": "" if min_gap is None else str(min_gap),
            "max_W_p": max_width,
            "sample_stop_reason": stop_reason,
        }
        detailed_rows.append(row)
        append_csv_rows(detail_path, [row])
        current_summary = build_summary_rows(detailed_rows)
        write_csv(summary_path, current_summary)

        elapsed = max(time.monotonic() - started, 1e-9)
        print(
            f"[abc-d5-row] n={n} delta={delta} eps={epsilon_direct:.6f} "
            f"slack71={layer0_slack:.6f} active={active_found} harmful={harmful_found} "
            f"stop={stop_reason} rate={index / elapsed:.2f}_rows_per_s",
            file=sys.stderr,
            flush=True,
        )
        if progress_every > 0 and index % progress_every == 0:
            print(
                f"[abc-d5] rows={index}/{len(ordered_keys)} last_n={n} last_delta={delta}",
                file=sys.stderr,
                flush=True,
            )

    return detailed_rows, build_summary_rows(detailed_rows)


def parse_args() -> argparse.Namespace:
    """Parse CLI args."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-list", default=DEFAULT_N_LIST)
    parser.add_argument("--delta-list", default=DEFAULT_DELTA_LIST)
    parser.add_argument("--targeted-sample-count", type=int, default=3)
    parser.add_argument("--targeted-minimizer-count", type=int, default=2)
    parser.add_argument("--centered-gate", default="10")
    parser.add_argument("--floor-gate", default="3/20")
    parser.add_argument("--progress-every", type=int, default=1)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows, summary_rows = run_probe(
        n_list=parse_int_list(args.n_list),
        delta_list=parse_int_list(args.delta_list),
        sample_count=args.targeted_sample_count,
        minimizer_sample_count=args.targeted_minimizer_count,
        centered_gate=Fraction(args.centered_gate),
        floor_gate=Fraction(args.floor_gate),
        progress_every=args.progress_every,
        output_prefix=args.output_prefix,
    )
    print(f"rows_written={args.output_prefix.parent / f'{args.output_prefix.name}_rows.csv'}")
    print(f"summary_written={args.output_prefix.parent / f'{args.output_prefix.name}_summary.csv'}")
    print(f"row_count={len(rows)}")
    print(f"summary_count={len(summary_rows)}")


if __name__ == "__main__":
    main()
