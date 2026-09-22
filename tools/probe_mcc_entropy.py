"""Stream a fixed exact cheap-head entropy calibration; no orbit search."""

from __future__ import annotations

import argparse
import csv
import json
import signal
import sys
import time
from fractions import Fraction
from pathlib import Path


def log_bounds(value: Fraction, terms: int = 64) -> tuple[Fraction, Fraction]:
    """Outward rational bounds using binary reduction and the atanh series."""
    if value <= 0 or terms < 1:
        raise ValueError("Positive argument and term count required")

    def unit_bounds(v: Fraction) -> tuple[Fraction, Fraction]:
        y = (v - 1) / (v + 1)
        partial = 2 * sum(
            (y ** (2 * k + 1) / (2 * k + 1) for k in range(terms)),
            Fraction(0),
        )
        remainder = 2 * y ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
        return partial, partial + remainder

    power = value.numerator.bit_length() - value.denominator.bit_length()
    scale = Fraction(2) ** power
    reduced = value / scale
    if reduced < 1:
        power -= 1
        reduced *= 2
    lo, hi = unit_bounds(reduced)
    ln2_lo, ln2_hi = unit_bounds(Fraction(2))
    if power >= 0:
        return lo + power * ln2_lo, hi + power * ln2_hi
    return lo + power * ln2_hi, hi + power * ln2_lo


def entropy_bounds(p: Fraction) -> tuple[Fraction, Fraction]:
    """Natural-log version of DX-R18's monotone capped EditEnt."""
    if p < 0:
        raise ValueError("Nonnegative edit density required")
    if p >= Fraction(1, 3):
        return log_bounds(Fraction(3))
    if p == 0:
        return Fraction(0), Fraction(0)
    q = 1 - 2 * p
    p_lo, p_hi = log_bounds(p)
    q_lo, q_hi = log_bounds(q)
    return -2 * p * p_hi - q * q_hi, -2 * p * p_lo - q * q_lo


def ceiling(value: Fraction) -> int:
    return -(-value.numerator // value.denominator)


def encoded(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def checkpoint(path: Path, record: dict) -> None:
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps(record, indent=2) + "\n")
    temporary.replace(path)


def run(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    if any(path.name != "probe.log" for path in output.iterdir()):
        raise FileExistsError("Refusing to overwrite previous calibration artifacts")
    started = time.monotonic()
    n, u = 217976794617, 137528045312
    z = n - u
    departures = sorted(a + 19 * k for k in range(4) for a in (2, 5, 8, 10, 13, 16, 18) if a + 19 * k <= 67)
    config = {"n": n, "u": u, "z": z, "terms": 64, "seconds": 60, "separation_length": 76, "departures": departures}
    checkpoint(output / "config.json", config)
    checkpoint(output / "checkpoint.json", {"config": config, "completed": 0, "records": [], "unstarted": departures})
    print("[start] exact row logarithms", flush=True)
    l2, h2 = log_bounds(Fraction(2))
    l3, h3 = log_bounds(Fraction(3))
    tlo, thi = n * l2 - u * h3, n * h2 - u * l3
    if not 0 < tlo <= thi < 1:
        raise ValueError("Row logarithmic interval precondition failed")
    glo, ghi = tlo, thi / (1 - thi)
    gap = {
        "t_lower": encoded(tlo),
        "t_upper": encoded(thi),
        "gap_lower": encoded(glo),
        "gap_upper": encoded(ghi),
        "gate_2^-40": ghi <= Fraction(1, 2**40),
    }
    checkpoint(output / "gap.json", gap)
    print(f"[gap] simple_gate={gap['gate_2^-40']}", flush=True)
    records = []
    fields = ("s", "r", "support_cap", "rise_cap", "N", "status", "empty_class")
    with (output / "classes.jsonl").open("x") as stream, (output / "classes.csv").open("x", newline="") as csv_stream:
        writer = csv.DictWriter(csv_stream, fieldnames=fields)
        writer.writeheader()
        csv_stream.flush()
        for s in departures:
            if time.monotonic() - started > 60:
                raise TimeoutError("Fixed sixty-second ceiling reached")
            candidates = [r for r in range(1, 44) if r * n // u - 1 == s and r * z // u - (r - 1) * z // u == 1]
            if len(candidates) != 1:
                raise ValueError("Departure does not have unique legal first support")
            r = candidates[0]
            c = min(u - r, ceiling(12 * ghi * 2**s))
            rise = min(c, z - r * z // u, ceiling(9 * ghi * 2**s))
            count = u - c
            if count <= 0:
                raise ValueError("No positive zero-height count")
            e_lo, e_hi = entropy_bounds(Fraction(rise, count))
            n_lo, n_hi = log_bounds(Fraction(count))
            f_lo, f_hi = log_bounds(Fraction(153))
            margin_lo = n_lo - f_hi - 76 * e_hi
            margin_hi = n_hi - f_lo - 76 * e_lo
            status = "excluded" if margin_lo > 0 else "non_firing" if margin_hi <= 0 else "undecided"
            record = {
                "s": s,
                "r": r,
                "support_cap": c,
                "rise_cap": rise,
                "N": count,
                "status": status,
                "empty_class": s == 2,
                "support_rounding_exact": ceiling(12 * glo * 2**s) == ceiling(12 * ghi * 2**s),
                "rise_rounding_exact": ceiling(9 * glo * 2**s) == ceiling(9 * ghi * 2**s),
                "entropy_lower": encoded(e_lo),
                "entropy_upper": encoded(e_hi),
                "margin_lower": encoded(margin_lo),
                "margin_upper": encoded(margin_hi),
            }
            stream.write(json.dumps(record) + "\n")
            stream.flush()
            writer.writerow({key: record[key] for key in fields})
            csv_stream.flush()
            records.append({key: record[key] for key in fields})
            checkpoint(
                output / "checkpoint.json",
                {
                    "config": config,
                    "completed": len(records),
                    "records": records,
                    "unstarted": departures[len(records) :],
                },
            )
            print(f"[class] s={s} r={r} support_cap={c} rise_cap={rise} status={status}", flush=True)
    summary = {
        "status": "complete",
        "classes": len(records),
        "excluded": sum(r["status"] == "excluded" for r in records),
        "records": records,
        "elapsed_seconds": time.monotonic() - started,
    }
    checkpoint(output / "summary.json", summary)
    print(f"[complete] classes={len(records)} excluded={summary['excluded']}", flush=True)


if __name__ == "__main__":
    # Fixed local rational certificates can exceed the generic digit limit.
    sys.set_int_max_str_digits(20000)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    def stop_for_deadline(signum: int, frame: object) -> None:
        raise TimeoutError("Fixed sixty-second wall-clock ceiling reached")

    def stop_for_signal(signum: int, frame: object) -> None:
        raise KeyboardInterrupt(f"Interrupted by signal {signum}")

    signal.signal(signal.SIGALRM, stop_for_deadline)
    signal.signal(signal.SIGTERM, stop_for_signal)
    signal.signal(signal.SIGHUP, stop_for_signal)
    signal.setitimer(signal.ITIMER_REAL, 60)
    try:
        run(args.output)
    except BaseException as error:
        if args.output.is_dir() and not isinstance(error, FileExistsError):
            checkpoint(
                args.output / "partial.json",
                {
                    "status": "partial",
                    "exception": type(error).__name__,
                    "reason": str(error),
                    "checkpoint": "checkpoint.json",
                },
            )
        print(f"[partial] {type(error).__name__}: {error}", flush=True)
        raise
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
