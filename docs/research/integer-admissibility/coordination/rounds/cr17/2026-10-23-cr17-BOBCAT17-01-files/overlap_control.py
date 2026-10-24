"""Bounded exact calibration of native local overlap controls."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import json
import platform
import sys
import time

ROOT = Path(__file__).resolve().parent


def emit(handle, payload: dict) -> None:
    handle.write(json.dumps(payload, sort_keys=True) + "\n")
    handle.flush()


def step(value: int) -> int:
    return (3 * value + 1) // 2 if value & 1 else value // 2


def check_cycle(k: int, values: list[int]) -> dict:
    q = 1 << k
    b = k + 1
    n = len(values)
    word = [x & 1 for x in values]
    u = sum(word)
    endpoints = [step(x) for x in values]
    receivers = values[1:] + values[:1]
    defects = [y - x for y, x in zip(endpoints, receivers)]
    factors = [Fraction(y, x) for y, x in zip(endpoints, receivers)]
    for i, start in enumerate(values):
        current = start
        for t in range(b):
            if current % 2 != word[(i + t) % n]:
                raise ValueError(("native_window_failed", k, values, i, t))
            current = step(current)
    for defect, factor in zip(defects, factors):
        if defect not in (0, q):
            raise ValueError(("defect_lattice_failed", k, values, defect))
        if defect > 0 and factor <= 3:
            raise ValueError(("strict_gap_failed", k, values, factor))
    ratio = Fraction(1)
    scalar = Fraction(1)
    for factor in factors:
        ratio *= factor
    for value in values:
        if value & 1:
            scalar *= Fraction(3 * value + 1, 3 * value)
    if ratio != scalar * Fraction(3**u, 2**n):
        raise ValueError(("scalar_identity_failed", k, values))
    determinant = 2**n - 3**u
    rho = sum(
        bit * 2**i * 3**sum(word[i + 1 :])
        for i, bit in enumerate(word)
    )
    record = {
        "k": k, "Q": q, "b": b, "n": n, "u": u,
        "D": str(determinant),
        "D_sign": (determinant > 0) - (determinant < 0),
        "proper_window": b < n,
        "nonjoining": any(defects),
        "failed_joins": sum(d != 0 for d in defects),
        "centers": values, "endpoints": endpoints, "defects": defects,
        "word": "".join(map(str, word)),
        "scalar_ratio": [str(ratio.numerator), str(ratio.denominator)],
        "rho": str(rho),
        "native_windows_verified": True,
    }
    if determinant > 0 and u > 0:
        odd_positions = [i for i, bit in enumerate(word) if bit]
        t0 = max(range(u), key=lambda t: u * odd_positions[t] - n * t)
        cut = odd_positions[t0]
        rotated = word[cut:] + word[:cut]
        positions = [i for i, bit in enumerate(rotated) if bit]
        if not all(u * pos <= n * t for t, pos in enumerate(positions)):
            raise ValueError(("canonical_cut_failed", k, values, cut))
        rho_mech = sum(3**(u - 1 - t) * 2**((n * t) // u) for t in range(u))
        record["canonical_cut"] = cut
        record["canonical_root"] = values[cut]
        record["canonical_cap"] = [str(rho_mech), str(determinant)]
        record["canonical_root_within_cap"] = values[cut] * determinant <= rho_mech
    return record


def main() -> None:
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
        resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    except (ImportError, ValueError, OSError):
        pass
    start = time.monotonic()
    totals = {
        "graphs": 0, "vertices": 0, "cycles": 0, "nonjoining": 0,
        "proper_positive_D_nonjoining": 0,
        "positive_D_nonjoining": 0,
        "native_window_checks": 0,
    }
    rows = []
    with (ROOT / "overlap_events.jsonl").open("w") as events, (
        ROOT / "overlap_cycles.jsonl"
    ).open("w") as cycle_out:
        emit(events, {
            "event": "start", "python": sys.version,
            "platform": platform.platform(), "k_min": 1, "k_max": 12,
            "max_vertices": 8190,
        })
        for k in range(1, 13):
            q = 1 << k
            successor = [0] + [1 + (step(x) - 1) % q for x in range(1, q + 1)]
            done = bytearray(q + 1)
            found = []
            for seed in range(1, q + 1):
                if done[seed]:
                    continue
                path = []
                positions = {}
                x = seed
                while not done[x] and x not in positions:
                    positions[x] = len(path)
                    path.append(x)
                    x = successor[x]
                if x in positions:
                    cycle = path[positions[x]:]
                    offset = cycle.index(min(cycle))
                    cycle = cycle[offset:] + cycle[:offset]
                    record = check_cycle(k, cycle)
                    emit(cycle_out, record)
                    found.append(record)
                for x in path:
                    done[x] = 1
            row = {
                "k": k, "Q": q, "cycles": len(found),
                "nonjoining": sum(r["nonjoining"] for r in found),
                "positive_D_nonjoining": sum(
                    r["nonjoining"] and r["D_sign"] > 0 for r in found
                ),
                "proper_positive_D_nonjoining": sum(
                    r["nonjoining"] and r["D_sign"] > 0 and r["proper_window"]
                    for r in found
                ),
            }
            rows.append(row)
            totals["graphs"] += 1
            totals["vertices"] += q
            for key in ("cycles", "nonjoining", "positive_D_nonjoining", "proper_positive_D_nonjoining"):
                totals[key] += row[key]
            totals["native_window_checks"] += sum(r["n"] * (k + 1) for r in found)
            emit(events, {"event": "graph_complete", **row, "totals": totals.copy()})
            print(json.dumps(row, sort_keys=True), flush=True)
        summary = {
            "complete": True, "totals": totals, "graphs": rows,
            "elapsed_seconds": time.monotonic() - start,
        }
        (ROOT / "overlap_summary.json").write_text(
            json.dumps(summary, indent=2, sort_keys=True) + "\n"
        )
        emit(events, {"event": "complete", **summary})
        print(json.dumps({"event": "complete", "totals": totals}), flush=True)


if __name__ == "__main__":
    main()

