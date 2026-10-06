"""Adversarial bounded-excursion probe for L1B singleton windows.

This is a diagnostic for the missing invariant in the bounded-excursion route.
For actual low-entry records, it finds D-start windows `(b_s, w_s) = (0, 1)`
and compares the actual local weighted excursion with adversarial words under
simple candidate constraints:

* fixed total ones in the `v`-window;
* fixed total ones plus the actual max run of ones;
* fixed total ones, max run, and actual prefix-surplus cap.

The output is a markdown summary.  A negative adversarial optimum means the
chosen constraints are still too weak: some word satisfying those constraints
keeps all weighted prefix sums below zero.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
import sys
from dataclasses import dataclass
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class WindowRecord:
    """Actual/adversarial summary for one D-start window."""

    start: int
    local_start: int
    actual_ones: int
    actual_max_run: int
    actual_prefix_surplus_max: int
    actual_first_recovery: int | None
    actual_first_u: int | None
    actual_max_prefix: float
    dp_fixed_ones: float
    dp_run_cap: float
    dp_prefix_cap: float


def max_run_ones(bits: tuple[int, ...]) -> int:
    """Return longest consecutive one-run."""
    best = 0
    cur = 0
    for bit in bits:
        if bit:
            cur += 1
            best = max(best, cur)
        else:
            cur = 0
    return best


def prefix_surplus_max(w_bits: tuple[int, ...], b_bits: tuple[int, ...]) -> int:
    """Return max prefix surplus sum(w-b)."""
    total = 0
    best = -(10**9)
    for w_bit, b_bit in zip(w_bits, b_bits, strict=True):
        total += w_bit - b_bit
        best = max(best, total)
    return best


def weighted_prefixes(
    *,
    b_bits: tuple[int, ...],
    w_bits: tuple[int, ...],
    kappas: tuple[float, ...],
) -> tuple[float, ...]:
    """Return local weighted prefix sums for Y_{s+j}-Y_s, up to a positive factor."""
    used_ones = 0
    total = 0.0
    out: list[float] = []
    for i, (b_bit, w_bit, kappa) in enumerate(zip(b_bits, w_bits, kappas, strict=True)):
        used_ones += w_bit
        total += (b_bit - w_bit) * kappa * (2.0 ** (i + 1)) / (3.0**used_ones)
        out.append(total)
    return tuple(out)


def first_index(predicate_values: tuple[bool, ...]) -> int | None:
    """Return one-based first true index, or None."""
    for idx, value in enumerate(predicate_values, start=1):
        if value:
            return idx
    return None


def pareto_insert(items: list[tuple[float, float]], candidate: tuple[float, float]) -> None:
    """Insert `(current, max_so_far)` if not dominated."""
    cur, mx = candidate
    for old_cur, old_mx in items:
        if old_cur <= cur and old_mx <= mx:
            return
    items[:] = [(old_cur, old_mx) for old_cur, old_mx in items if not (cur <= old_cur and mx <= old_mx)]
    items.append(candidate)


def adversarial_minimax(  # noqa: C901
    *,
    b_bits: tuple[int, ...],
    kappas: tuple[float, ...],
    total_ones: int,
    max_run: int | None = None,
    prefix_surplus_cap: int | None = None,
    pareto_cap: int = 256,
) -> float:
    """Minimize max weighted prefix sum over words with `(b_0,w_0)=(0,1)`.

    Returns the smallest possible `max_j S(j)`.  Negative means an adversarial
    word satisfying the constraints avoids recovery for the whole window.
    """
    if not b_bits or b_bits[0] != 0 or total_ones <= 0:
        return math.nan

    # State: (ones_used, current_run, prefix_surplus).  Value: Pareto list of
    # (current_weighted_sum, max_weighted_prefix).
    first_inc = -kappas[0] * 2.0 / 3.0
    first_surplus = 1 - b_bits[0]
    if prefix_surplus_cap is not None and first_surplus > prefix_surplus_cap:
        return math.nan
    states: dict[tuple[int, int, int], list[tuple[float, float]]] = {(1, 1, first_surplus): [(first_inc, first_inc)]}

    for i in range(1, len(b_bits)):
        next_states: dict[tuple[int, int, int], list[tuple[float, float]]] = {}
        for (used, run, surplus), values in states.items():
            for w_bit in (0, 1):
                new_used = used + w_bit
                if new_used > total_ones:
                    continue
                remaining = len(b_bits) - i - 1
                if new_used + remaining < total_ones:
                    continue
                new_run = run + 1 if w_bit else 0
                if max_run is not None and new_run > max_run:
                    continue
                new_surplus = surplus + w_bit - b_bits[i]
                if prefix_surplus_cap is not None and new_surplus > prefix_surplus_cap:
                    continue
                inc = (b_bits[i] - w_bit) * kappas[i] * (2.0 ** (i + 1)) / (3.0**new_used)
                key = (new_used, new_run, new_surplus)
                bucket = next_states.setdefault(key, [])
                for cur, mx in values:
                    new_cur = cur + inc
                    pareto_insert(bucket, (new_cur, max(mx, new_cur)))
                if len(bucket) > pareto_cap:
                    bucket.sort(key=lambda item: (item[1], item[0]))
                    del bucket[pareto_cap:]
        states = next_states
        if not states:
            return math.nan

    finals = [mx for (used, _run, _surplus), values in states.items() if used == total_ones for _cur, mx in values]
    return min(finals) if finals else math.nan


def load_rows(path: Path, row: tuple[int, int] | None, max_records: int) -> list[dict[str, str]]:
    """Load CSV rows, optionally filtering by row."""
    out: list[dict[str, str]] = []
    with path.open(newline="") as handle:
        for item in csv.DictReader(handle):
            if row is not None and (int(item["length"]), int(item["odd_steps"])) != row:
                continue
            out.append(item)
            if max_records and len(out) >= max_records:
                break
    return out


def summarize(values: list[float]) -> str:
    """Compact min/median/max string."""
    clean = [value for value in values if not math.isnan(value)]
    if not clean:
        return "-"
    clean.sort()
    return f"{clean[0]:.6g}/{median(clean):.6g}/{clean[-1]:.6g}"


def analyze_records(
    csv_rows: list[dict[str, str]],
    *,
    row: tuple[int, int],
    window_limit: int,
) -> list[WindowRecord]:
    """Analyze D-start windows for loaded records."""
    n, u = row
    v = n - u
    ab_word = tuple(uniform_ab_parity_vector(n, u))
    ab_profile = cyclic_cocycle_profile(ab_word)
    fixed_points = tuple(float(value) for value in ab_profile.fixed_points)
    records: list[WindowRecord] = []

    for item in csv_rows:
        start = int(item["start"])
        suffix_start = int(item.get("suffix_start", item.get("cap_bits", 0)))
        suffix_stop = int(item.get("suffix_stop", n))
        word = tuple(int(ch) for ch in item["word"].strip())
        for s in range(suffix_start, min(suffix_stop - v + 1, n - v + 1)):
            if len(records) >= window_limit:
                return records
            if ab_word[s] != 0 or word[s] != 1:
                continue
            b_bits = tuple(ab_word[s : s + v])
            w_bits = tuple(word[s : s + v])
            kappas = tuple(fixed_points[s + i] + 0.5 for i in range(v))
            prefixes = weighted_prefixes(b_bits=b_bits, w_bits=w_bits, kappas=kappas)
            actual_ones = sum(w_bits)
            actual_run = max_run_ones(w_bits)
            surplus_cap = prefix_surplus_max(w_bits, b_bits)
            actual_recovery = first_index(tuple(value >= 0 for value in prefixes))
            actual_u = first_index(tuple(b == 1 and w == 0 for b, w in zip(b_bits, w_bits, strict=True)))
            records.append(
                WindowRecord(
                    start=start,
                    local_start=s,
                    actual_ones=actual_ones,
                    actual_max_run=actual_run,
                    actual_prefix_surplus_max=surplus_cap,
                    actual_first_recovery=actual_recovery,
                    actual_first_u=actual_u,
                    actual_max_prefix=max(prefixes),
                    dp_fixed_ones=adversarial_minimax(
                        b_bits=b_bits,
                        kappas=kappas,
                        total_ones=actual_ones,
                    ),
                    dp_run_cap=adversarial_minimax(
                        b_bits=b_bits,
                        kappas=kappas,
                        total_ones=actual_ones,
                        max_run=actual_run,
                    ),
                    dp_prefix_cap=adversarial_minimax(
                        b_bits=b_bits,
                        kappas=kappas,
                        total_ones=actual_ones,
                        max_run=actual_run,
                        prefix_surplus_cap=surplus_cap,
                    ),
                )
            )
    return records


def main() -> None:
    """Run the adversarial bounded-excursion probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--max-records", type=int, default=50)
    parser.add_argument("--window-limit", type=int, default=200)
    parser.add_argument("--output-md", type=Path)
    args = parser.parse_args()

    csv_rows = load_rows(args.csv_path, args.row, args.max_records)
    records = analyze_records(csv_rows, row=args.row, window_limit=args.window_limit)

    lines: list[str] = []
    lines.append("# L1B Adversarial Bounded-Excursion DP")
    lines.append("")
    lines.append(f"Input: `{args.csv_path}`")
    lines.append(f"Row: `{args.row}`; CSV records read: `{len(csv_rows)}`; D-start windows: `{len(records)}`")
    lines.append("")
    if records:
        no_actual_recovery = sum(1 for rec in records if rec.actual_first_recovery is None)
        no_actual_u = sum(1 for rec in records if rec.actual_first_u is None)
        fixed_fail = sum(1 for rec in records if rec.dp_fixed_ones < 0)
        run_fail = sum(1 for rec in records if rec.dp_run_cap < 0)
        prefix_fail = sum(1 for rec in records if rec.dp_prefix_cap < 0)
        lines.append("## Summary")
        lines.append("")
        lines.append(f"- Actual windows with no recovery by `v`: `{no_actual_recovery}`")
        lines.append(f"- Actual windows with no U-mismatch by `v`: `{no_actual_u}`")
        lines.append(f"- DP failures with fixed ones only: `{fixed_fail}`")
        lines.append(f"- DP failures with fixed ones + max run: `{run_fail}`")
        lines.append(f"- DP failures with fixed ones + max run + prefix surplus cap: `{prefix_fail}`")
        lines.append(f"- Actual max prefix min/median/max: `{summarize([rec.actual_max_prefix for rec in records])}`")
        lines.append(f"- DP fixed-ones optimum min/median/max: `{summarize([rec.dp_fixed_ones for rec in records])}`")
        lines.append(f"- DP run-cap optimum min/median/max: `{summarize([rec.dp_run_cap for rec in records])}`")
        lines.append(f"- DP prefix-cap optimum min/median/max: `{summarize([rec.dp_prefix_cap for rec in records])}`")
        lines.append("")
        lines.append("## Worst Windows")
        lines.append("")
        lines.append(
            "| start | s | ones | max run | surplus cap | actual rec | first U | "
            "actual max | fixed ones | run cap | prefix cap |"
        )
        lines.append("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for rec in sorted(records, key=lambda item: item.dp_prefix_cap)[:20]:
            lines.append(
                f"| `{rec.start}` | `{rec.local_start}` | `{rec.actual_ones}` | "
                f"`{rec.actual_max_run}` | `{rec.actual_prefix_surplus_max}` | "
                f"`{rec.actual_first_recovery if rec.actual_first_recovery is not None else '-'}` | "
                f"`{rec.actual_first_u if rec.actual_first_u is not None else '-'}` | "
                f"`{rec.actual_max_prefix:.6g}` | `{rec.dp_fixed_ones:.6g}` | "
                f"`{rec.dp_run_cap:.6g}` | `{rec.dp_prefix_cap:.6g}` |"
            )
    output = "\n".join(lines) + "\n"
    if args.output_md:
        args.output_md.write_text(output)
        print(f"wrote {args.output_md}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
