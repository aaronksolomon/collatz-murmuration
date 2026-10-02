#!/usr/bin/env python3
"""FE-1: exact, bounded finite-entry and directed-core checks; not a cycle search."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import signal
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

MAX_VISITS = 40_000
MAX_SECONDS = 35
MAX_N = 80
MAX_START = 1023
MAX_STATE_BITS = 128
MAX_H = 256


def ceiling(q: Fraction) -> int:
    return -(-q.numerator // q.denominator)


def fraction_text(q: Fraction) -> str:
    return f"{q.numerator}/{q.denominator}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    counts: Counter[str] = Counter()
    witnesses: dict[str, dict] = {}
    rows: dict[tuple[int, int], dict] = {}
    last: dict = {}
    result: dict = {
        "run": "LYNX10-FE-1", "status": "running",
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version, "platform": platform.platform(),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "limits": {"visits": MAX_VISITS, "seconds": MAX_SECONDS,
                   "n": MAX_N, "entrance": MAX_START,
                   "state_bits": MAX_STATE_BITS, "h": MAX_H},
        "scope": "Actual finite trajectories and abstract affine edges; no positive-zero parent or recurrent component is supplied.",
    }

    def snapshot(path: Path) -> None:
        result["counts"] = dict(sorted(counts.items()))
        result["witnesses"] = witnesses
        result["last_candidate"] = last
        result["elapsed_seconds"] = time.monotonic() - started
        result["cached_rows"] = len(rows)
        text = json.dumps(result, indent=2, sort_keys=True) + "\n"
        if len(text.encode()) > 4 * 1024 * 1024:
            raise RuntimeError("Output size ceiling reached")
        path.write_text(text, encoding="utf-8")

    def visit(kind: str) -> None:
        counts["visits"] += 1
        counts[kind] += 1
        if counts["visits"] > MAX_VISITS:
            raise RuntimeError("Visited-candidate ceiling reached")
        if time.monotonic() - started > MAX_SECONDS:
            raise TimeoutError("Wall ceiling reached")

    def row_data(n: int, u: int) -> dict:
        key = (n, u)
        if key in rows:
            return rows[key]
        z = n - u
        D = 2**n - 3**u
        jp = [t + t*z//u for t in range(u)]
        rho = sum(2**jp[t] * 3**(u-1-t) for t in range(u))
        prefix = [0]
        for t in range(u):
            prefix.append(3*prefix[-1] + 2**jp[t])
        h = 1
        while 2**(n+(h-1)*u) < (3*2**(h-1)+1)**u:
            h += 1
            if h > MAX_H:
                raise RuntimeError("h ceiling reached")
        k = (h*u+n-1)//n
        b = max(0, -(-(u-2*k)//(2*k+2)))
        out = {"D": D, "rho": rho, "M": Fraction(rho, D),
               "jp": jp, "prefix": prefix, "h": h, "k": k,
               "b": b, "gcd": math.gcd(u, z)}
        rows[key] = out
        return out

    def alarm_handler(_signum: int, _frame: object) -> None:
        raise TimeoutError("Hard wall alarm reached")

    signal.signal(signal.SIGALRM, alarm_handler)
    signal.alarm(MAX_SECONDS)
    try:
        for index, start in enumerate(range(3, MAX_START+1, 4), 1):
            states = [start]
            positions: list[int] = []
            bits: list[int] = []
            for n in range(1, MAX_N+1):
                visit("physical_steps")
                y = states[-1]
                odd = y & 1
                bits.append(odd)
                if odd:
                    positions.append(n-1)
                states.append((3*y+1)//2 if odd else y//2)
                if states[-1].bit_length() > MAX_STATE_BITS:
                    raise RuntimeError("Actual-state bit ceiling reached")
                if n < 4:
                    continue
                u = len(positions)
                z = n-u
                if not 0 < z < u or 2**n - 3**u <= 1:
                    continue
                K = [t+t*z//u-positions[t] for t in range(u)] + [0]
                if min(K) < 0:
                    continue
                assert K[0] == 0
                assert all(K[t+1] <= K[t]+(t+1)*z//u-t*z//u
                           for t in range(u))
                row = row_data(n, u)
                D, rho0, M = row["D"], row["rho"], row["M"]
                rhok = sum(2**positions[t]*3**(u-1-t) for t in range(u))
                assert (rho0-rhok) % 4 == 0
                S = (rho0-rhok)//4
                sigma = sum(v > 0 for v in K)
                longest = run = 0
                for height in K:
                    run = run+1 if height == 0 else 0
                    longest = max(longest, run)
                end = states[-1]
                sign = "up" if end > start else "down" if end < start else "flat"
                gcd_class = "coprime" if row["gcd"] == 1 else "full_sheet"
                last = {"start": start, "end": end, "n": n, "u": u,
                        "gcd": row["gcd"], "K": K}
                record = {**last, "word": "".join(map(str, bits)),
                          "M": fraction_text(M), "S": S,
                          "h": row["h"], "k": row["k"], "b": row["b"],
                          "sigma": sigma, "longest_zero_vertices": longest,
                          "sign": sign}
                counts["legal_prefixes"] += 1
                mass_ok = not row["b"] or 48*S > 3**u*row["b"]
                flat_ok = longest-1 <= 2*row["k"]
                if start > M:
                    counts["ceiling_omitted"] += 1
                    if 2**n*start**u >= (3*start+2)**u:
                        witnesses.setdefault("omitted_ceiling_envelope", record)
                    if end > 2 and (not mass_ok or not flat_ok):
                        witnesses.setdefault("omitted_ceiling_violation", record)
                    continue
                counts["finite_entry"] += 1
                counts[f"finite_entry_{sign}_{gcd_class}"] += 1
                for t, physical in enumerate(positions+[n]):
                    yt = states[physical]
                    assert yt*2**physical*D <= 3**t*rho0+D*row["prefix"][t]
                    assert 2**n*yt**u < (3*yt+2**(K[t]+1))**u
                    counts["prefix_envelope_assertions"] += 2
                if end <= 2:
                    counts["terminal_omitted"] += 1
                    if not mass_ok or not flat_ok:
                        witnesses.setdefault("omitted_terminal_violation", record)
                    continue
                counts["licensed_FE"] += 1
                assert flat_ok
                assert sigma >= row["b"]
                assert mass_ok
                if row["b"]:
                    counts["nonzero_mass_gate"] += 1
                    counts[f"mass_{sign}_{gcd_class}"] += 1
                    witnesses.setdefault(f"mass_{sign}_{gcd_class}", record)
                    cap = M-Fraction(3**u*row["b"], 12*D)
                    lam = Fraction(3**u, 2**n)
                    assert end < lam*start+(1-lam)*cap
                    if start < cap:
                        assert end < cap
                        counts["absolute_core_invariant"] += 1
                    else:
                        assert end < start
                        counts["absolute_high_descent"] += 1
                        witnesses.setdefault("actual_high_descent", record)
            if index % 32 == 0:
                snapshot(args.output.with_suffix(".checkpoint.json"))

        for P in (Fraction(13, 4), Fraction(5), Fraction(31, 4), Fraction(33, 4)):
            amounts = {Fraction(1, 4), Fraction(3, 4), Fraction(1),
                       Fraction(5, 4), Fraction(2), P-Fraction(1, 4)}
            for a in sorted(amounts):
                if not 0 < a < P:
                    continue
                B = P-a
                J, H = ceiling(P)-1, ceiling(B)-1
                assert 0 <= H <= J
                assert J-H >= a.numerator//a.denominator
                for lam in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(7, 8)):
                    counts["abstract_parameter_sets"] += 1
                    if B.denominator == 1:
                        counts["abstract_integral_B_sets"] += 1
                    if H == 0:
                        counts["abstract_empty_core_sets"] += 1
                    c, steps = J, 0
                    while c > H:
                        nxt = ceiling(lam*c+(1-lam)*B)-1
                        assert H <= nxt < c
                        c = nxt
                        steps += 1
                        assert steps <= J-H
                    assert ceiling(lam*H+(1-lam)*B)-1 == H
                    for m in range(1, J+1):
                        for mp in range(1, J+1):
                            visit("abstract_ordered_pairs")
                            last = {"P": fraction_text(P), "a": fraction_text(a),
                                    "lambda": fraction_text(lam), "m": m, "mp": mp}
                            if mp < lam*m+(1-lam)*B:
                                counts["abstract_admitted_edges"] += 1
                                assert mp <= H if m <= H else mp < m
        result["status"] = "completed"
    except BaseException as exc:
        result["status"] = "failed_or_capped"
        result["error"] = f"{type(exc).__name__}: {exc}"
        signal.alarm(0)
        snapshot(args.output)
        raise
    finally:
        signal.alarm(0)
    snapshot(args.output)
    print(json.dumps({"status": result["status"], "counts": result["counts"],
                      "witness_keys": list(witnesses), "elapsed_seconds": result["elapsed_seconds"],
                      "source_sha256": result["source_sha256"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
