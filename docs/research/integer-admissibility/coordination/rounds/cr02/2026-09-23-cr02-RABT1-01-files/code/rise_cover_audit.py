"""Exact bounded checks for CR02-R0 rise-coverage candidate statements."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import math
import platform
import time
from pathlib import Path


def rise(L: tuple[int, ...]) -> int:
    return sum(max(L[(t + 1) % len(L)] - v, 0) for t, v in enumerate(L))


def variation(A: tuple[int, ...], heights: tuple[int, ...]) -> int:
    return sum(max(heights[(j + 1) % len(A)] - h, 0)
               for j, h in enumerate(heights))


def legal_profiles(n: int, u: int) -> list[tuple[int, ...]]:
    m = [t * n // u for t in range(u)]
    out = []
    for rest in itertools.combinations(range(2, n - 1), u - 2):
        pos = (0, 1) + rest
        if all(j <= bound for j, bound in zip(pos, m)):
            out.append(tuple(bound - j for j, bound in zip(pos, m)))
    return out


def anchor_sets(u: int) -> list[tuple[int, ...]]:
    fixed = {0, 1, u - 1}
    free = sorted(set(range(u)) - fixed)
    return [tuple(sorted(fixed | set(extra))) for k in range(3)
            for extra in itertools.combinations(free, k)]


def histogram(L: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(L.count(h) for h in range(max(L) + 1))


def audit(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    counts = dict(rows=0, profiles=0, anchored_profiles=0,
                  one_height_minima=0, envelope_containment=0,
                  saturated_arcs=0, all_rise_records=0,
                  nonreconstructed_records=0, successor_cases=0,
                  interval_equivalences=0)
    result = {"status": "running", "python": platform.python_version(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "shared_revision": "CR02-R0", "counts": counts, "rows": []}
    stream = (output / "progress.jsonl").open("w", encoding="utf-8")

    def check(ok: bool, payload: object) -> None:
        if not ok:
            raise ValueError(repr(payload))

    def tick(event: str) -> None:
        result["elapsed_seconds"] = round(time.monotonic() - start, 6)
        stream.write(json.dumps({"event": event, "counts": counts,
                                 "elapsed_seconds": result["elapsed_seconds"]}) + "\n")
        stream.flush()
        (output / "rise-cover-audit.json").write_text(
            json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(event, dict(counts), flush=True)
        if time.monotonic() - start > 45:
            raise TimeoutError("Preregistered internal wall ceiling")

    try:
        for n in range(5, 15):
            for u in range(n // 2 + 1, n):
                if math.gcd(n, u) != 1 or 2**n - 3**u <= 1:
                    continue
                Ls = legal_profiles(n, u)
                aa = [(t + 1) * n // u - t * n // u - 1 for t in range(u)]
                cap = lambda p, q: sum(aa[t % u] for t in range(p, q))
                counts["rows"] += 1
                counts["profiles"] += len(Ls)
                # Independent enumeration records actual minima, not the formula.
                minima: dict[tuple[object, ...], int] = {}
                patterns: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
                covers: dict[tuple[object, ...], int] = {}
                for L in Ls:
                    R = rise(L)
                    U = tuple(t for t in range(u) if L[(t + 1) % u] > L[t])
                    O = U if U else (0,)
                    A = tuple(sorted({0, 1, u - 1} | set(O) |
                                     {(t + 1) % u for t in O}))
                    hs = tuple(L[t] for t in A)
                    check(len(U) == R and variation(A, hs) == R, (n, u, L, A))
                    check(len(A) <= min(u, 2 * R + 3) if R else len(A) <= 3,
                          ("coverage budget", n, u, L, A))
                    for t in O:
                        check(aa[t] + L[t] - L[(t + 1) % u] == 0,
                              ("observed factor", n, u, L, t))
                    key = (histogram(L), R, O, A, hs)
                    covers[key] = covers.get(key, 0) + 1
                    counts["all_rise_records"] += 1
                    for A in anchor_sets(u):
                        hs = tuple(L[t] for t in A)
                        VA = variation(A, hs)
                        slack = R - VA
                        check(slack >= 0, ("negative slack", n, u, L, A))
                        counts["anchored_profiles"] += 1
                        patterns.add((A, hs))
                        for j, p in enumerate(A):
                            q = A[(j + 1) % len(A)]
                            if q <= p:
                                q += u
                            hp, hq = L[p], L[q % u]
                            seq = [L[t % u] for t in range(p, q + 1)]
                            if slack == 0:
                                sign = (hq > hp) - (hq < hp)
                                check(all((b - a) * sign >= 0 for a, b in zip(seq, seq[1:]))
                                      if sign else len(set(seq)) == 1,
                                      ("saturation", n, u, L, A, p, q))
                                counts["saturated_arcs"] += 1
                            for i in range(p + 1, q):
                                h = L[i % u]
                                lo = max(0, hq - cap(i, q), min(hp, hq) - slack)
                                hi = min(hp + cap(p, i), max(hp, hq) + slack)
                                check(lo <= h <= hi, ("envelope", n, u, L, A, i, lo, hi))
                                counts["envelope_containment"] += 1
                                key = (A, hs, i % u, h)
                                minima[key] = min(minima.get(key, R), R)
                for A, hs in patterns:
                    VA = variation(A, hs)
                    for j, p in enumerate(A):
                        q = A[(j + 1) % len(A)]
                        if q <= p:
                            q += u
                        hp, hq = hs[j], hs[(j + 1) % len(A)]
                        for i in range(p + 1, q):
                            for h in range(n - u):
                                feasible = h - hp <= cap(p, i) and hq - h <= cap(i, q)
                                expected = VA + max(min(hp, hq) - h, 0, h - max(hp, hq)) if feasible else None
                                actual = minima.get((A, hs, i % u, h))
                                check(actual == expected, ("minimum", n, u, A, hs, i, h, actual, expected))
                                counts["one_height_minima"] += 1
                counts["nonreconstructed_records"] += sum(v > 1 for v in covers.values())
                result["rows"].append({"n": n, "u": u, "profiles": len(Ls)})
                tick(f"row {n}/{u} complete")
        n, u = 21, 13
        aa = [(t + 1) * n // u - t * n // u - 1 for t in range(u)]
        fixtures = [(0,0,1,1,2,1,0,0,0,1,1,0,0),
                    (0,0,1,1,2,0,0,0,0,1,1,1,0),
                    (0,0,1,1,2,0,0,1,0,1,1,0,0)]
        A = (0,1,2,3,4,8,9,12)
        for L in fixtures:
            check(all(L[(t+1)%u] <= L[t]+aa[t] for t in range(u)), ("fixture legal", L))
            check(histogram(L) == (7,5,1), ("fixture histogram", L))
            check(tuple(L[t] for t in A) == tuple(fixtures[0][t] for t in A), ("fixture anchors", L))
            check(all(aa[t]+L[t]-L[t+1] == 0 for t in (1,3,8)), ("fixture words", L))
        check([rise(L) for L in fixtures] == [3,3,4], "fixture rises")
        result["fixtures"] = {"n": n, "u": u, "profiles": fixtures, "rises": [3,3,4],
                              "histogram": [7,5,1], "anchors": A,
                              "full_R0_integer_witness": False}
        for x in range(1, 1024, 2):
            N = 3*x+1
            e = (N & -N).bit_length()-1
            odd_next = N >> e
            check(odd_next % 2 == 1, ("odd next", x))
            for h in range(7):
                for a in (0,1):
                    hp = h+1+a-e
                    if hp >= 0:
                        check((odd_next << e) == N and 1+a+h-hp == e, ("successor", x,h,a))
                    counts["successor_cases"] += 1
                    for lo in range(7):
                        for hi in range(lo,7):
                            check((lo <= hp <= hi) == (max(1,h+1+a-hi) <= e <= h+1+a-lo),
                                  ("valuation interval", x,h,a,lo,hi))
                            counts["interval_equivalences"] += 1
        result["status"] = "complete"
        result["discrepancies"] = 0
        result["scope"] = "Analytic lemma self-checks; no zero search or full-R0 strictness certificate."
        tick("complete")
    except Exception as exc:
        result["status"] = "failed"
        result["failure"] = f"{type(exc).__name__}: {exc}"
        (output / "rise-cover-audit.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
        raise
    finally:
        stream.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    audit(parser.parse_args().output)
