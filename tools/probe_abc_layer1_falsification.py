"""Fast sampled falsification probe for the ABC Layer 1 boundary picture.

This wrapper samples large positive-D boundary-offset rows, runs the existing
`ab-row-cn-scan` machinery, and emits only rows that violate an expected
sampled pattern.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import max_one_count_positive_denom
from tools.probe_ab_sturmian_layer import (
    active_cell_intervals,
    apply_integer_affine_bound_with_source,
    build_row_cn_scan_rows,
    build_row_bundles,
    build_transport_table_to_entrance,
    harmful_middle_shape,
    is_ab_model_supported,
    jsonish,
    log2_fraction,
    manual_row_summary,
    parse_fraction_list,
    selector_metrics,
    write_csv,
)

DEFAULT_REPORT_PREFIX = "working_data/abc_layer1_falsification/abc_layer1_falsification"


def parse_nonnegative_int_list(spec: str) -> tuple[int, ...]:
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


def build_boundary_delta_summaries(
    *,
    min_n: int,
    max_n: int,
    n_step: int,
    delta_list: tuple[int, ...],
) -> list[dict[str, object]]:
    """Build manual summaries for `u = u_max(n) - Delta`."""
    if min_n <= 0 or max_n <= 0:
        raise ValueError("n bounds must be positive")
    if min_n > max_n:
        raise ValueError("min_n must be <= max_n")
    if n_step <= 0:
        raise ValueError("n_step must be positive")

    rows: list[dict[str, object]] = []
    for n in range(min_n, max_n + 1, n_step):
        u_max = max_one_count_positive_denom(n)
        for delta in delta_list:
            if delta < 0:
                raise ValueError("delta values must be nonnegative")
            u = u_max - delta
            if u <= 0:
                continue
            rows.append(
                manual_row_summary(
                    n=n,
                    u=u,
                    row_type="manual-positive-d-grid",
                    catalog_notes=f"boundary delta probe n={n}, u={u}, delta={delta}",
                )
            )
    return rows


def choose_targeted_entrances(
    *,
    n: int,
    p_star: int,
    m: int,
    sample_count: int,
) -> tuple[int, ...]:
    """Return a small deterministic entrance set biased toward likely-active regions."""
    if sample_count <= 0:
        raise ValueError("sample_count must be positive")

    favored = [
        0,
        p_star % n,
        (p_star - 1) % n,
        (p_star + 1) % n,
        m % n,
        (m - 1) % n,
        n // 2,
        n // 4,
        (3 * n) // 4,
        (n - p_star) % n,
    ]
    picks: list[int] = []
    seen: set[int] = set()
    for entrance in favored:
        if entrance in seen:
            continue
        seen.add(entrance)
        picks.append(entrance)
        if len(picks) >= sample_count:
            return tuple(picks)

    if len(picks) < sample_count:
        step = max(1, n // max(sample_count, 1))
        for entrance in range(0, n, step):
            if entrance in seen:
                continue
            seen.add(entrance)
            picks.append(entrance)
            if len(picks) >= sample_count:
                break
    return tuple(picks)


def choose_targeted_minimizers(
    *,
    n: int,
    p_star: int,
    sample_count: int,
) -> tuple[int, ...]:
    """Return a small deterministic minimizer set near the persistent active family."""
    if sample_count <= 0:
        raise ValueError("sample_count must be positive")

    half_turn = (p_star + (n // 2)) % n
    favored = [
        p_star % n,
        (p_star - 1) % n,
        (p_star + 1) % n,
        half_turn,
        (half_turn - 1) % n,
        (half_turn + 1) % n,
    ]
    picks: list[int] = []
    seen: set[int] = set()
    for phase in favored:
        if phase in seen:
            continue
        seen.add(phase)
        picks.append(phase)
        if len(picks) >= sample_count:
            break
    return tuple(picks)


def active_cell_intervals_for_candidates(
    word: tuple[int, ...],
    *,
    entrance: int,
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    floor_gate: Fraction,
    epsilon: Fraction,
    candidates: tuple[int, ...],
) -> tuple[dict[str, object], ...]:
    """Return exact active-cell intervals restricted to chosen minimizer candidates."""
    transports = build_transport_table_to_entrance(word, entrance=entrance)
    floor_const = floor_gate * ab_floor
    floor_const_num = floor_const.numerator
    floor_const_den = floor_const.denominator
    ab_floor_num = ab_floor.numerator
    ab_floor_den = ab_floor.denominator
    center_thresholds = tuple(
        (
            threshold.numerator,
            threshold.denominator,
        )
        for threshold in ((ab_value - ab_floor) - epsilon * ab_floor for ab_value in ab_values)
    )

    intervals: list[dict[str, object]] = []
    for minimizer in candidates:
        p_entry = transports[minimizer]
        lower: int | None = None
        upper: int | None = None
        lower_source: str | None = None
        upper_source: str | None = None
        valid = True
        lower, upper, lower_source, upper_source, valid = apply_integer_affine_bound_with_source(
            lower=lower,
            upper=upper,
            lower_source=lower_source,
            upper_source=upper_source,
            slope_num=p_entry.pow2_ell * floor_const_den,
            intercept_num=-(p_entry.offset * floor_const_den + p_entry.pow3_odd * floor_const_num),
            source=f"floor:p{minimizer}",
        )
        if not valid:
            continue
        lower, upper, lower_source, upper_source, valid = apply_integer_affine_bound_with_source(
            lower=lower,
            upper=upper,
            lower_source=lower_source,
            upper_source=upper_source,
            slope_num=-(p_entry.pow2_ell * ab_floor_den),
            intercept_num=p_entry.pow3_odd * ab_floor_num + p_entry.offset * ab_floor_den,
            source=f"cap:p{minimizer}",
        )
        if not valid:
            continue
        for index, t_entry in enumerate(transports):
            slope_num = t_entry.pow2_ell * p_entry.pow3_odd - p_entry.pow2_ell * t_entry.pow3_odd
            intercept_num = -t_entry.offset * p_entry.pow3_odd + p_entry.offset * t_entry.pow3_odd
            lower, upper, lower_source, upper_source, valid = apply_integer_affine_bound_with_source(
                lower=lower,
                upper=upper,
                lower_source=lower_source,
                upper_source=upper_source,
                slope_num=slope_num,
                intercept_num=intercept_num,
                source=f"order:p{minimizer}:t{index}",
            )
            if not valid:
                break
            threshold_num, threshold_den = center_thresholds[index]
            lower, upper, lower_source, upper_source, valid = apply_integer_affine_bound_with_source(
                lower=lower,
                upper=upper,
                lower_source=lower_source,
                upper_source=upper_source,
                slope_num=slope_num * threshold_den,
                intercept_num=intercept_num * threshold_den
                - (t_entry.pow3_odd * p_entry.pow3_odd) * threshold_num,
                source=f"center:p{minimizer}:t{index}",
            )
            if not valid:
                break
        if not valid or lower is None or upper is None or lower > upper:
            continue
        intervals.append(
            {
                "index": minimizer,
                "first": lower,
                "last": upper,
                "lower_source": lower_source,
                "upper_source": upper_source,
                "ell": p_entry.ell,
                "odd": p_entry.odd,
                "offset": p_entry.offset,
                "pow3_odd": p_entry.pow3_odd,
            }
        )
    return tuple(intervals)


def build_targeted_sample_rows(
    *,
    catalog_items: list[dict[str, object]],
    centered_gate: Fraction,
    floor_gate: Fraction,
    sample_count: int,
    minimizer_sample_count: int,
    expect_active_deltas: set[int],
    expect_quiet_deltas: set[int],
    forbid_harmful_middle: bool,
    progress_every: int = 0,
) -> list[dict[str, object]]:
    """Build cheap targeted sample rows with early exit."""
    if sample_count <= 0:
        raise ValueError("sample_count must be positive")

    supported_items = [
        item
        for item in catalog_items
        if is_ab_model_supported(int(item["n"]), int(item["u"]))
    ]
    bundles = build_row_bundles(catalog_items=supported_items)
    bundle_by_row = {
        (int(bundle.summary["n"]), int(bundle.summary["u"])): bundle
        for bundle in bundles
    }

    rows: list[dict[str, object]] = []
    for index, summary in enumerate(catalog_items, start=1):
        n = int(summary["n"])
        u = int(summary["u"])
        v = n - u
        u_max = max_one_count_positive_denom(n)
        delta = u_max - u
        epsilon = float(summary["epsilon"])
        ratio_gap = (n / u) - __import__("math").log2(3)
        ab_supported = is_ab_model_supported(n, u)
        row: dict[str, object] = {
            "n": n,
            "u": u,
            "v": v,
            "row_type": summary["row_type"],
            "catalog_notes": summary["catalog_notes"],
            "positive_D": int(u <= u_max),
            "ab_model_supported": int(ab_supported),
            "max_positive_u": u_max,
            "u_gap_to_positive_boundary": delta,
            "epsilon": f"{epsilon:.15f}",
            "ratio_gap": f"{ratio_gap:.15f}",
            "centered_gate": str(centered_gate),
            "floor_gate": str(floor_gate),
            "u_max": u_max,
            "delta": delta,
        }

        if not ab_supported:
            row.update(
                {
                    "gap_alphabet": "",
                    "ab_floor_log2": "",
                    "cold_barina_flag": "",
                    "sample_mode": "targeted",
                    "targeted_sample_count": 0,
                    "sampled_entrance_count": 0,
                    "sampled_entrances": "[]",
                    "active_entrance_count": 0,
                    "active_cell_count": 0,
                    "harmful_middle_nonempty_count": 0,
                    "entrance_harmful_middle_count": 0,
                    "min_selector_gap": "",
                    "min_selector_gap_log2": "",
                    "max_W_p": 0,
                    "sample_stop_reason": "unsupported-outside-ab-strip",
                    "sampled_cn_status": "unsupported-outside-ab-strip",
                }
            )
            rows.append(row)
            continue

        bundle = bundle_by_row[(n, u)]
        rec = bundle.rec
        entrances = choose_targeted_entrances(
            n=n,
            p_star=rec.p_star,
            m=rec.m,
            sample_count=sample_count,
        )
        minimizers = choose_targeted_minimizers(
            n=n,
            p_star=rec.p_star,
            sample_count=minimizer_sample_count,
        )
        sampled: list[int] = []
        active_entrances = 0
        active_cells = 0
        harmful_middle_count = 0
        harmful_entrance_count = 0
        min_gap: int | None = None
        max_width = 0
        stop_reason = "sample-complete"
        active_found = False

        epsilon_gate = centered_gate / n
        for entrance in entrances:
            sampled.append(entrance)
            intervals = active_cell_intervals_for_candidates(
                bundle.word,
                entrance=entrance,
                ab_values=bundle.ab_values,
                ab_floor=bundle.ab_floor,
                floor_gate=floor_gate,
                epsilon=epsilon_gate,
                candidates=minimizers,
            )
            if not intervals:
                continue

            active_found = True
            active_entrances += 1
            active_cells += len(intervals)
            entrance_harmful = False
            for interval in intervals:
                audit = harmful_middle_shape(
                    interval_first=int(interval["first"]),
                    interval_last=int(interval["last"]),
                    ell=int(interval["ell"]),
                    odd=int(interval["odd"]),
                    offset=int(interval["offset"]),
                )
                selector = selector_metrics(
                    interval_first=int(interval["first"]),
                    interval_last=int(interval["last"]),
                    q_residue=audit["q_residue"],
                    q_modulus=audit["q_modulus"],
                )
                gap = int(selector["selector_gap"])
                if min_gap is None or gap < min_gap:
                    min_gap = gap
                width = int(selector["W_p"])
                if width > max_width:
                    max_width = width
                if int(selector["harmful_middle_nonempty"]) == 1:
                    harmful_middle_count += 1
                    entrance_harmful = True
            if entrance_harmful:
                harmful_entrance_count += 1

            if delta in expect_quiet_deltas:
                stop_reason = "early-exit-active-found-on-expected-quiet-row"
                break
            if forbid_harmful_middle and harmful_middle_count > 0:
                stop_reason = "early-exit-harmful-middle-found"
                break
            if delta in expect_active_deltas:
                stop_reason = "early-exit-active-found-on-expected-active-row"
                break

        row.update(
            {
                "gap_alphabet": jsonish(sorted(set(bundle.support_gaps))),
                "ab_floor_log2": f"{log2_fraction(bundle.ab_floor):.9f}",
                "cold_barina_flag": int(bundle.ab_floor < 2**71),
                "sample_mode": "targeted",
                "targeted_sample_count": sample_count,
                "sampled_entrance_count": len(sampled),
                "sampled_entrances": jsonish(sampled),
                "sampled_minimizers": jsonish(list(minimizers)),
                "active_entrance_count": active_entrances,
                "active_cell_count": active_cells,
                "harmful_middle_nonempty_count": harmful_middle_count,
                "entrance_harmful_middle_count": harmful_entrance_count,
                "min_selector_gap": "" if min_gap is None else str(min_gap),
                "min_selector_gap_log2": (
                    "" if min_gap in (None, 0) else __import__("math").log2(abs(min_gap))
                ),
                "max_W_p": max_width,
                "sample_stop_reason": stop_reason if active_found else "sample-complete-no-active-found",
                "sampled_cn_status": (
                    "sampled-harmful-middle"
                    if harmful_middle_count > 0
                    else ("sampled-no-harmful-middle" if active_cells > 0 else "no-active-cells-sampled")
                ),
            }
        )
        rows.append(row)
        if progress_every and index % progress_every == 0:
            print(
                f"[abc-l1-fast] rows={index}/{len(catalog_items)} last=({n},{u}) "
                f"delta={delta} sampled={len(sampled)} active_cells={active_cells} "
                f"status={row['sampled_cn_status']}",
                flush=True,
            )
    return rows


def attach_delta_metadata(
    *,
    rows: list[dict[str, object]],
) -> list[dict[str, object]]:
    """Attach `u_max` and `Delta` to row-cn scan rows."""
    annotated: list[dict[str, object]] = []
    for row in rows:
        n = int(row["n"])
        u = int(row["u"])
        u_max = max_one_count_positive_denom(n)
        delta = u_max - u
        updated = dict(row)
        updated["u_max"] = u_max
        updated["delta"] = delta
        annotated.append(updated)
    return annotated


def flag_falsification_rows(
    *,
    rows: list[dict[str, object]],
    expect_active_deltas: set[int],
    expect_quiet_deltas: set[int],
    forbid_harmful_middle: bool,
) -> list[dict[str, object]]:
    """Return only rows that violate the current sampled expectation."""
    flagged: list[dict[str, object]] = []
    for row in rows:
        delta = int(row["delta"])
        active_count = int(row["active_cell_count"])
        harmful_count = int(row["harmful_middle_nonempty_count"])
        reasons: list[str] = []

        if delta in expect_active_deltas and active_count == 0:
            reasons.append("expected-active-but-none-sampled")
        if delta in expect_quiet_deltas and active_count > 0:
            reasons.append("expected-quiet-but-active-sampled")
        if forbid_harmful_middle and harmful_count > 0:
            reasons.append("harmful-middle-sampled")

        if not reasons:
            continue

        updated = dict(row)
        updated["flag_reason_count"] = len(reasons)
        updated["flag_reasons"] = jsonish(reasons)
        flagged.append(updated)
    return flagged


def build_delta_summary_rows(
    *,
    rows: list[dict[str, object]],
    flagged: list[dict[str, object]],
) -> list[dict[str, object]]:
    """Build one compact summary row per delta."""
    flagged_keys = {
        (int(row["n"]), int(row["u"]), int(row["delta"]))
        for row in flagged
    }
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
                "active_row_count": sum(int(item["active_cell_count"]) > 0 for item in items),
                "harmful_row_count": sum(
                    int(item["harmful_middle_nonempty_count"]) > 0 for item in items
                ),
                "min_active_cell_count": min(int(item["active_cell_count"]) for item in items),
                "max_active_cell_count": max(int(item["active_cell_count"]) for item in items),
                "flagged_row_count": sum(
                    (int(item["n"]), int(item["u"]), int(item["delta"])) in flagged_keys
                    for item in items
                ),
            }
        )
    return summary_rows


def parse_args() -> argparse.Namespace:
    """Parse CLI args."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, required=True)
    parser.add_argument("--max-n", type=int, required=True)
    parser.add_argument("--n-step", type=int, required=True)
    parser.add_argument("--delta-list", default="0,1,2,4,8,16,32")
    parser.add_argument("--expect-active-deltas", default="0")
    parser.add_argument("--expect-quiet-deltas", default="4,8,16,32")
    parser.add_argument("--sample-mode", choices=["stride", "targeted"], default="stride")
    parser.add_argument("--targeted-sample-count", type=int, default=4)
    parser.add_argument("--targeted-minimizer-count", type=int, default=2)
    parser.add_argument("--entrance-stride", type=int, default=128)
    parser.add_argument("--centered-gate-list", default="10")
    parser.add_argument("--floor-gate", default="3/20")
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--allow-harmful-middle", action="store_true")
    parser.add_argument("--report-prefix", default=DEFAULT_REPORT_PREFIX)
    return parser.parse_args()


def main() -> None:
    """Run the sampled falsification scan and write outputs."""
    args = parse_args()
    delta_list = parse_nonnegative_int_list(args.delta_list)
    expect_active_deltas = set(parse_nonnegative_int_list(args.expect_active_deltas))
    expect_quiet_deltas = set(parse_nonnegative_int_list(args.expect_quiet_deltas))
    centered_gate_list = parse_fraction_list(args.centered_gate_list)
    floor_gate = Fraction(args.floor_gate)

    summaries = build_boundary_delta_summaries(
        min_n=args.min_n,
        max_n=args.max_n,
        n_step=args.n_step,
        delta_list=delta_list,
    )
    if args.sample_mode == "stride":
        rows = build_row_cn_scan_rows(
            catalog_items=summaries,
            entrance_stride=args.entrance_stride,
            centered_gate_list=centered_gate_list,
            floor_gate=floor_gate,
            progress_every=args.progress_every,
        )
    else:
        if len(centered_gate_list) != 1:
            raise ValueError("targeted sample mode currently supports exactly one centered gate")
        rows = build_targeted_sample_rows(
            catalog_items=summaries,
            centered_gate=centered_gate_list[0],
            floor_gate=floor_gate,
            sample_count=args.targeted_sample_count,
            minimizer_sample_count=args.targeted_minimizer_count,
            expect_active_deltas=expect_active_deltas,
            expect_quiet_deltas=expect_quiet_deltas,
            forbid_harmful_middle=not args.allow_harmful_middle,
            progress_every=args.progress_every,
        )
    annotated = attach_delta_metadata(rows=rows)
    flagged = flag_falsification_rows(
        rows=annotated,
        expect_active_deltas=expect_active_deltas,
        expect_quiet_deltas=expect_quiet_deltas,
        forbid_harmful_middle=not args.allow_harmful_middle,
    )
    summary_rows = build_delta_summary_rows(rows=annotated, flagged=flagged)

    prefix = Path(args.report_prefix)
    base = (
        f"{prefix.name}_n{args.min_n}_{args.max_n}_step{args.n_step}"
        f"_{args.sample_mode}"
        f"_e{args.entrance_stride if args.sample_mode == 'stride' else args.targeted_sample_count}"
    )
    write_csv(prefix.parent / f"{base}_scan.csv", annotated)
    write_csv(prefix.parent / f"{base}_summary.csv", summary_rows)
    write_csv(prefix.parent / f"{base}_flagged.csv", flagged)


if __name__ == "__main__":
    main()
