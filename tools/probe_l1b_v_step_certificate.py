"""Probe the v-step block certificate conjecture for L1B HSE records.

Conjecture: for any positive-denominator AB-eligible row (n, u) with v = n - u,
the minimum block length needed to certify all HSE low-entry records is at most v.

This probe sweeps block-length limits from a given start up to v_max = max(v) + slack
and records the per-row failure count at each limit.  It calls the existing
block-certificate tool internally.

Key expected finding: for row (n,u), failures drop to 0 when max_block_length = v+1.

Outputs
-------
--summary-csv     one row per (block_limit, row_n, row_u) with failure counts
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import ab_counts, uniform_ab_parity_vector
from collatz.ab_green import cyclic_cocycle_profile
from tools.probe_l1b_hse_block_certificates import _find_partition
from tools.probe_high_suffix_escape import integer_shadow_values, parse_word, prefix_multipliers
from tools.survey_integer_near_cycles import parse_row


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _psi_and_gaps(
    word: tuple[int, ...],
    start: int,
    size: int,
    *,
    ab_floor: Fraction,
    lower_slack: Fraction,
    upper_slack: Fraction,
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]] | None:
    """Build (psi, gap, odd) arrays for block-certificate search."""
    # psi[j] = n*(A_j - q_j) / m_A  scaled to integers (numerators)
    # We need the word segment starting at `start` of length `size`.
    n = len(word)
    # AB profile via cyclic_cocycle_profile on the full word
    ab_profile = cyclic_cocycle_profile(word)  # returns heights h_A(t) as fractions
    # ab_profile[t] = h_A(t) = X_A(t) - m_A (unnormalized, in units of rho_A_min/D)
    # Actually let's use the shadow / psi values directly

    # For simplicity reuse the _score_row logic from the block-cert tool:
    # build psi as n * (A_t - q_t) / m_A where q_t follows the actual suffix orbit
    # For the v-step conjecture we check ALL possible entry values, not a specific record.
    # Instead, use the AB profile as reference: psi[t] = n * h_A(t) / m_A (=hat_kappa)
    # This gives us the "worst case" (q_t = m_A, deficit = 0) which is the entry condition.

    # The block certificate tool uses psi[t] = n*(A_t - q_t)/m_A for the actual shadow.
    # For the conjecture check, we want to know: is the block forcing always >= 0 for
    # any hard-band entry? We approximate by checking the psi values for the AB orbit
    # itself (q_t = A_t), giving psi = 0 everywhere. That's trivially certified.
    # Instead, we need psi for a hard-band entry (q_t near m_A from below).

    # The correct approach: set q_t = A_t - eta (hard-band boundary), then
    # psi[t] = n*(A_t - q_t)/m_A = n*eta/m_A = K = 0.11.
    # All psi = K = constant, so the block forcing between any two phases is:
    # F(s,e) = 2^len * psi[e] - 3^odd * psi[s] = K*(2^len - 3^odd)
    # This is >= 0 iff 2^len >= 3^odd, i.e., the segment has len/odd >= log_2(3) ≈ 1.585.
    # For near-critical rows with odd/len ≈ u/n ≈ 1/log_2(3) ≈ 0.63, the ratio
    # len/odd ≈ log_2(3) -- right at the boundary! So K*forcing can be very small.
    # This approximation may not work well.

    # Conclusion: we can't easily build a generic psi without actual record values.
    # Fall back to using actual shadow values from records.
    return None


# ---------------------------------------------------------------------------
# Per-row sweep using the existing tool's _find_partition
# ---------------------------------------------------------------------------


def sweep_row_from_csv(
    input_path: Path,
    *,
    row_n: int,
    row_u: int,
    block_limits: list[int],
    deficit_cap: int = 24,
    floor_gate_num: int = 3,
    floor_gate_den: int = 20,
    upper_gate_num: int = 1,
    upper_gate_den: int = 4,
    progress_every: int = 200,
) -> dict[int, int]:
    """Return {block_limit: failure_count} for the specified row."""
    from tools.probe_l1b_hse_block_certificates import read_records
    floor_gate = Fraction(floor_gate_num, floor_gate_den)
    upper_gate = Fraction(upper_gate_num, upper_gate_den)
    failures: dict[int, int] = {}
    for bl in block_limits:
        records, _ = read_records(
            (input_path,),
            deficit_cap=deficit_cap,
            floor_gate=floor_gate,
            upper_gate=upper_gate,
            max_block_length=bl,
        )
        row_records = [r for r in records if r.length == row_n and r.odd_steps == row_u]
        n_fail = sum(1 for r in row_records if not r.certificate_found)
        failures[bl] = n_fail
        print(
            f"  row ({row_n},{row_u})  block_limit={bl}  failures={n_fail}/{len(row_records)}",
            file=sys.stderr, flush=True,
        )
        if n_fail == 0:
            break  # all certified, stop sweeping
    return failures


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------


def main() -> None:
    """Run the v-step certificate sweep."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_csv", type=Path, help="Low-entry HSE record CSV")
    parser.add_argument(
        "--row", action="append", type=parse_row,
        help="Row as n,u to sweep. Repeatable. Default: auto-detect from CSV.",
    )
    parser.add_argument(
        "--block-start", type=int, default=None,
        help="Smallest block limit to try per row (default: v-2).",
    )
    parser.add_argument(
        "--block-slack", type=int, default=5,
        help="How many limits above v to try after all are certified (default: 5).",
    )
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--progress-every", type=int, default=200)
    parser.add_argument("--summary-csv", type=Path)
    args = parser.parse_args()

    # Detect rows from CSV header if not specified
    if not args.row:
        rows_detected: set[tuple[int, int]] = set()
        with args.input_csv.open() as fh:
            for row in csv.DictReader(fh):
                rows_detected.add((int(row["length"]), int(row["odd_steps"])))
        rows = sorted(rows_detected)
    else:
        rows = args.row

    all_results: list[dict] = []

    for row_n, row_u in rows:
        v = row_n - row_u
        start = args.block_start if args.block_start is not None else max(1, v - 2)
        limits = list(range(start, v + args.block_slack + 1))

        print(f"\nRow ({row_n},{row_u})  v={v}  sweeping limits {limits[:5]}...",
              file=sys.stderr, flush=True)

        from tools.probe_l1b_hse_block_certificates import read_records
        floor_gate = Fraction(3, 20)
        upper_gate = Fraction(1, 4)

        prev_fail = None
        for bl in limits:
            records, _ = read_records(
                (args.input_csv,),
                deficit_cap=args.deficit_cap,
                floor_gate=floor_gate,
                upper_gate=upper_gate,
                max_block_length=bl,
            )
            row_records = [r for r in records if r.length == row_n and r.odd_steps == row_u]
            n_fail = sum(1 for r in row_records if not r.certificate_found)
            n_cert = len(row_records) - n_fail

            result = {
                "row_n": row_n, "row_u": row_u, "v": v,
                "block_limit": bl, "total": len(row_records),
                "certified": n_cert, "failures": n_fail,
                "all_pass": int(n_fail == 0),
                "first_all_pass": int(n_fail == 0 and (prev_fail is None or prev_fail > 0)),
                "v_equals_limit": int(bl == v),
            }
            all_results.append(result)

            print(
                f"  limit={bl}  certified={n_cert}/{len(row_records)}  failures={n_fail}",
                file=sys.stderr, flush=True,
            )
            prev_fail = n_fail

            if n_fail == 0 and bl >= v:
                break  # certified at or before v; stop

    if args.summary_csv is not None:
        fields = ["row_n", "row_u", "v", "block_limit", "total",
                  "certified", "failures", "all_pass", "first_all_pass", "v_equals_limit"]
        with args.summary_csv.open("w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(fields)
            for r in all_results:
                w.writerow([r[f] for f in fields])
        print(f"wrote {len(all_results)} rows -> {args.summary_csv}", file=sys.stderr)

    # Console summary
    print("\n=== V-STEP CERTIFICATE CONJECTURE ===", file=sys.stderr)
    for row_n, row_u in rows:
        v = row_n - row_u
        row_res = [r for r in all_results if r["row_n"] == row_n and r["row_u"] == row_u]
        first_pass = next((r["block_limit"] for r in row_res if r["all_pass"]), None)
        print(
            f"  row ({row_n},{row_u})  v={v}  "
            f"first_all_pass={first_pass}  "
            f"{'v-EXACT' if first_pass == v else ('BELOW-v' if first_pass and first_pass < v else 'ABOVE-v' if first_pass else 'NOT CERTIFIED')}",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
