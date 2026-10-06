"""Generate the canonical table of near-convergent rows for log₂3.

Computes CF convergents and semiconvergents of log₂3 up to n ~ 10^12,
with metadata relevant to the Integer Admissibility Program.

Output: data/convergents_log2_3.csv

The table is referenced by the survivor funnel, the dangerous-row
enumerator, and the proof outline.  All epsilon values are computed
with 200-decimal-digit precision to avoid floating-point cancellation
at small epsilon.

Columns
-------
row_type        : 'convergent' | 'semiconvergent'
k               : convergent index (both sequence)
j               : 0 for convergents; semiconvergent offset within a_k block
n               : parity length
u               : odd-step count
v               : n - u
epsilon         : n - u * log₂3  (positive iff D = 2^n - 3^u > 0)
log2_abs_eps    : log₂|epsilon|
D_positive      : True iff D > 0 (valid positive-cycle row)
hercher_covered : True iff n < first post-Hercher hot row (217976794617)
ab_envelope_est : 'cold_hercher' | 'cold_ab' | 'hot_candidate' | 'negative_D'
notes           : brief description
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

try:
    import mpmath
except ImportError:
    print("mpmath not available; install with: uv add mpmath", file=sys.stderr)
    sys.exit(1)

mpmath.mp.dps = 200  # 200 decimal digits — far beyond float64 cancellation

LOG2_3 = mpmath.log(3, 2)

# The first post-Hercher hot row (from IAP directions doc).
FIRST_HOT_ROW_N = 217_976_794_617
# The first envelope-dangerous row (lies below Hercher bound).
FIRST_DANGEROUS_N = 114_208_327_604

DEFAULT_N_LIMIT = 10**13  # include up to first hot row and one convergent beyond
DEFAULT_OUTPUT = Path("data/convergents_log2_3.csv")
DEFAULT_EPOCH_OUTPUT = Path("data/convergents_log2_3_epochs.csv")


def _cf_expansion(
    x: "mpmath.mpf",
    *,
    n_limit: int,
    n_terms: int = 60,
) -> list[tuple[int, int, int]]:
    """Return [(a_k, p_k, q_k)] for the CF expansion of x."""
    a0 = int(x)
    p_prev, p_curr = 1, a0
    q_prev, q_curr = 0, 1
    rows = [(a0, p_curr, q_curr)]
    rem = x - a0
    for _ in range(n_terms - 1):
        if abs(rem) < mpmath.mpf(10) ** (-190):
            break
        rem = mpmath.mpf(1) / rem
        a = int(rem)
        rem = rem - a
        p_prev, p_curr = p_curr, a * p_curr + p_prev
        q_prev, q_curr = q_curr, a * q_curr + q_prev
        rows.append((a, p_curr, q_curr))
        if p_curr > n_limit * 100:
            break
    return rows


def _epsilon(n: int, u: int) -> "mpmath.mpf":
    return mpmath.mpf(n) - mpmath.mpf(u) * LOG2_3


def _ab_envelope_est(n: int, eps: "mpmath.mpf") -> str:
    if eps <= 0:
        return "negative_D"
    if n < FIRST_HOT_ROW_N:
        return "cold_hercher"
    if float(eps) > 0 and n >= FIRST_HOT_ROW_N:
        return "hot_candidate"
    return "cold_ab"


def _notes(row_type: str, k: int, j: int, n: int, eps: "mpmath.mpf") -> str:
    n_int = int(n)
    if n_int == FIRST_HOT_ROW_N:
        return "first post-Hercher hot row (IAP proof target)"
    if n_int == FIRST_DANGEROUS_N:
        return "first envelope-dangerous row (below Hercher bound)"
    if row_type == "convergent":
        return f"CF convergent k={k}"
    return f"semiconvergent k={k} j={j}"


def generate_table(*, n_limit: int) -> list[dict]:
    conv = _cf_expansion(LOG2_3, n_limit=n_limit, n_terms=50)
    records: list[dict] = []

    for k in range(len(conv)):
        a_k, n_k, u_k = conv[k]

        # Pure convergent
        if 0 < n_k <= n_limit and u_k > 0:
            eps = _epsilon(n_k, u_k)
            log2e = float(mpmath.log(abs(eps), 2)) if eps != 0 else float("inf")
            records.append(
                dict(
                    row_type="convergent",
                    k=k,
                    j=0,
                    n=n_k,
                    u=u_k,
                    v=n_k - u_k,
                    epsilon=float(eps),
                    log2_abs_eps=log2e,
                    D_positive=bool(eps > 0),
                    hercher_covered=bool(n_k < FIRST_HOT_ROW_N),
                    ab_envelope_est=_ab_envelope_est(n_k, eps),
                    notes=_notes("convergent", k, 0, n_k, eps),
                )
            )

        # Semiconvergents between k and k+1
        if k + 1 < len(conv) and k >= 1:
            a_next, n_next, u_next = conv[k + 1]
            n_prev = conv[k - 1][1]
            u_prev = conv[k - 1][2]
            for j in range(1, a_next):
                n_s = j * n_k + n_prev
                u_s = j * u_k + u_prev
                if n_s > n_limit or u_s <= 0:
                    break
                eps_s = _epsilon(n_s, u_s)
                log2e = float(mpmath.log(abs(eps_s), 2)) if eps_s != 0 else float("inf")
                records.append(
                    dict(
                        row_type="semiconvergent",
                        k=k,
                        j=j,
                        n=n_s,
                        u=u_s,
                        v=n_s - u_s,
                        epsilon=float(eps_s),
                        log2_abs_eps=log2e,
                        D_positive=bool(eps_s > 0),
                        hercher_covered=bool(n_s < FIRST_HOT_ROW_N),
                        ab_envelope_est=_ab_envelope_est(n_s, eps_s),
                        notes=_notes("semiconvergent", k, j, n_s, eps_s),
                    )
                )

    # Sort by n
    records.sort(key=lambda r: r["n"])
    return records


def write_csv(records: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not records:
        return
    fields = list(records[0].keys())
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def select_epoch_rows(
    records: list[dict],
    *,
    epoch_base: int,
    positive_only: bool,
) -> list[dict]:
    if epoch_base < 2:
        raise ValueError("epoch_base must be at least 2")
    filtered = [row for row in records if not positive_only or row["D_positive"]]
    if not filtered:
        return []
    selected: list[dict] = []
    threshold = 1
    index = 0
    while index < len(filtered):
        first_at_or_above = next(
            (
                row
                for row in filtered[index:]
                if int(row["n"]) >= threshold
            ),
            None,
        )
        if first_at_or_above is None:
            break
        selected.append(
            {
                "epoch_threshold_n": threshold,
                "row_type": first_at_or_above["row_type"],
                "k": first_at_or_above["k"],
                "j": first_at_or_above["j"],
                "n": first_at_or_above["n"],
                "u": first_at_or_above["u"],
                "v": first_at_or_above["v"],
                "epsilon": first_at_or_above["epsilon"],
                "log2_abs_eps": first_at_or_above["log2_abs_eps"],
                "D_positive": first_at_or_above["D_positive"],
                "hercher_covered": first_at_or_above["hercher_covered"],
                "ab_envelope_est": first_at_or_above["ab_envelope_est"],
                "notes": first_at_or_above["notes"],
            }
        )
        while threshold <= int(first_at_or_above["n"]):
            threshold *= epoch_base
        index = filtered.index(first_at_or_above) + 1

    if selected[-1]["n"] != filtered[-1]["n"]:
        last = filtered[-1]
        selected.append(
            {
                "epoch_threshold_n": int(selected[-1]["epoch_threshold_n"]) * epoch_base,
                "row_type": last["row_type"],
                "k": last["k"],
                "j": last["j"],
                "n": last["n"],
                "u": last["u"],
                "v": last["v"],
                "epsilon": last["epsilon"],
                "log2_abs_eps": last["log2_abs_eps"],
                "D_positive": last["D_positive"],
                "hercher_covered": last["hercher_covered"],
                "ab_envelope_est": last["ab_envelope_est"],
                "notes": last["notes"],
            }
        )
    return selected


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-limit", type=int, default=DEFAULT_N_LIMIT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--epoch-output",
        type=Path,
        default=None,
        help="optional sparse epoch checkpoint CSV output path",
    )
    parser.add_argument(
        "--epoch-base",
        type=int,
        default=10,
        help="sparse epoch thresholds use powers of this base",
    )
    parser.add_argument(
        "--epoch-positive-only",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="restrict sparse epoch checkpoints to D>0 rows",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    out = args.output
    print(
        f"Computing CF convergents and semiconvergents of log₂3 up to n <= {args.n_limit}...",
        file=sys.stderr,
    )
    records = generate_table(n_limit=args.n_limit)
    write_csv(records, out)
    print(f"Written {len(records)} rows to {out}", file=sys.stderr)

    if args.epoch_output is not None:
        epoch_rows = select_epoch_rows(
            records,
            epoch_base=args.epoch_base,
            positive_only=args.epoch_positive_only,
        )
        write_csv(epoch_rows, args.epoch_output)
        print(
            f"Written {len(epoch_rows)} epoch rows to {args.epoch_output}",
            file=sys.stderr,
        )

    # Print D>0 rows as a readable summary
    valid = [r for r in records if r["D_positive"]]
    print(f"\nValid rows (D>0): {len(valid)}")
    print(
        f"{'type':>14}  {'k':>3} {'j':>3}  {'n':>15}  {'u':>15}  {'epsilon':>14}  "
        f"{'log2|eps|':>10}  {'status'}"
    )
    for r in valid:
        print(
            f"{r['row_type']:>14}  {r['k']:>3} {r['j']:>3}  {r['n']:>15}  "
            f"{r['u']:>15}  {r['epsilon']:>14.4e}  {r['log2_abs_eps']:>10.2f}  "
            f"{r['ab_envelope_est']}"
        )


if __name__ == "__main__":
    main()
