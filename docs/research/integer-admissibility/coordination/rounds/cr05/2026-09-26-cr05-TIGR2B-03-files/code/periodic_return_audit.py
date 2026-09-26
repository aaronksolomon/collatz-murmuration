#!/usr/bin/env python3
"""Independent LA1--LA4 audit, written from the proof, not the author's code.

This is an outer return test on exactly (65,41), NOT a full admission solver.
All arithmetic is exact. Root cases, nodes, and accepted edges are retained.
"""
from __future__ import annotations

import argparse
from collections import deque
from datetime import datetime
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from zoneinfo import ZoneInfo

N, U = 65, 41
M = tuple(t * N // U for t in range(U + 1))
A = tuple(M[t + 1] - M[t] - 1 for t in range(U))
FLOOR25 = {19: 3, 31: 2, 55: 1, 67: 4, 91: 0, 103: 1}
LIMITS = {"root_pairs": 200, "nodes": 10000, "predicates": 1000000}
COUNTS = {"root_pairs": 0, "nodes": 0, "predicates": 0,
          "reset_nodes": 0, "reverse_cases": 0, "raw_endpoints": 0}


def tick(key: str, amount: int = 1) -> None:
    COUNTS[key] += amount
    if key in LIMITS and COUNTS[key] > LIMITS[key]:
        raise RuntimeError(f"registered cap exceeded: {key}")


def now() -> str:
    return datetime.now(ZoneInfo("America/Los_Angeles")).isoformat()


def pair(v: F | int) -> list[int]:
    v = F(v)
    return [v.numerator, v.denominator]


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def oddunit(x: F | int) -> bool:
    x = F(x)
    return x.denominator == 1 and x > 0 and x.numerator % 2 == 1 and x.numerator % 3 != 0


def ceil(x: F) -> int:
    return -((-x.numerator) // x.denominator)


def mechanical_root() -> F:
    # Forward affine recurrence v_U = alpha*x + beta, then impose v_U=x.
    alpha, beta = F(1), F(0)
    for a in A:
        alpha = 3 * alpha / (1 << (1 + a))
        beta = (3 * beta + 1) / (1 << (1 + a))
    assert alpha < 1
    return beta / (1 - alpha)


MM = mechanical_root()
STATE_MAX = ceil(2 * MM) - 1


def first_by_enumeration(x: int, g: int) -> list[tuple[int, int]]:
    """Try every possible first rise using a fixed zero-height prefix."""
    out = []
    for p in range(1, U - (2 if g == 1 else 1)):
        if A[p] != 1:
            continue
        r = F(x)
        okay = oddunit(r)
        for t in range(p):
            r = (3 * r + 1) / (1 << (1 + A[t]))
            okay = okay and oddunit(r)
        if okay and r.numerator % 4 == 3:
            out.append((p, r.numerator))
    return out


def first_by_mismatch(x: int, g: int) -> list[tuple[int, int]]:
    r = x
    last = U - (3 if g == 1 else 2)
    for t in range(last + 1):
        assert oddunit(r)
        e = v2(3 * r + 1)
        if e != 1 + A[t]:
            return [(t, r)] if A[t] == 1 and e == 1 else []
        r = (3 * r + 1) // (1 << e)
    return []


def backward_scan(z: int) -> list[tuple[int, int]]:
    for t in range(U - 2, -1, -1):
        flat = F((1 << (1 + A[t])) * z - 1, 3)
        if oddunit(flat):
            z = int(flat)
            continue
        rising = F(2 * z - 1, 3)
        return [(t, int(rising))] if A[t] == 1 and oddunit(rising) else []
    return []


def backward_enumeration(z: int) -> list[tuple[int, int]]:
    out = []
    for p in range(1, U - 1):
        if A[p] != 1:
            continue
        s = F(z)
        okay = True
        for t in range(U - 2, p, -1):
            s = F((1 << (1 + A[t])) * s - 1, 3)
            okay = okay and oddunit(s)
        s = (2 * s - 1) / 3
        if okay and oddunit(s):
            out.append((p, int(s)))
    return out


@lru_cache(None)
def local_affine(p: int, q: int, k: int) -> tuple[F, F]:
    """Sequential Green recurrence on the literal SOURCE height profile."""
    alpha, beta = F(1), F(0)
    for t in range(p, q):
        height = int(p + 1 <= t <= p + k)
        source = F(1, 1 << height)
        c = 1 << (1 + A[t])
        alpha, beta = 3 * alpha / c, (3 * beta + source) / c
    return alpha, beta


def endpoint(p: int, q: int, k: int, r: int, terminal_h: int = 0) -> F:
    alpha, beta = local_affine(p, q, k)
    return (1 << terminal_h) * (alpha * r + beta)


def successor_height(p: int, r: int) -> int:
    assert A[p] == 1 and r % 4 == 3
    rise_end_state = (3 * r + 1) // 2
    return 2 + A[p + 1] - v2(3 * rise_end_state + 1)


def pre_pass(q: int, s: int, left_h: int, right_h: int) -> bool:
    tick("predicates")
    e = 1 + A[q - 1] + left_h - right_h
    return e >= 1 and ((1 << e) * s) % 9 in (4, 7)


def local_edges(p: int, r: int, q: int) -> list[tuple[int, list[int]]]:
    d = q - p
    flag = successor_height(p, r)
    ks = [k for k in range(1, d) if int(k >= 2) == flag]
    if not ks:
        return []
    values = {k: endpoint(p, q, k, r) for k in ks}
    lo, hi = min(values.values()), max(values.values())
    start = max(1, ceil(lo))
    start += (3 - start) % 4
    hi_i = min(STATE_MAX, hi.numerator // hi.denominator)
    out = []
    for s in range(start, hi_i + 1, 4):
        tick("raw_endpoints")
        if s % 3 == 0:
            continue
        supported = [k for k in ks if pre_pass(q, s, int(k == d - 1), 0)]
        if supported and min(values[k] for k in supported) <= s <= max(values[k] for k in supported):
            out.append((s, supported))
    return out


def terminal_edges(p: int, r: int, x: int, g: int) -> list[int]:
    q, d = U - 1, U - 1 - p
    s = ((1 << (g + 1)) * x - 1) // 3
    if not oddunit(s):
        return []
    flag = successor_height(p, r)
    if g == 2:
        # Source positions p+1,...,q-1 are high; endpoint q is also high.
        k = d - 1
        expected_flag = 0 if d == 1 else 1
        if flag != expected_flag:
            return []
        if not pre_pass(q, s, int(d >= 2), 1):
            return []
        return [k] if endpoint(p, q, k, r, terminal_h=1) == s else []
    if d < 2:
        return []
    floor = FLOOR25[x % 108]
    ks = [k for k in range(1, d)
          if int(k >= 2) == flag
          and (floor == 0 or (floor == 1 and k >= d - 2))
          and pre_pass(q, s, int(k == d - 1), 0)]
    if not ks:
        return []
    values = [endpoint(p, q, k, r) for k in ks]
    return ks if min(values) <= s <= max(values) else []


def reset_next(p: int, r: int, g: int) -> tuple[int, int] | None:
    """Restart the first-rise selector at the actual forced valley p+2."""
    assert successor_height(p, r) == 0
    value = F(9 * r + 5, 1 << (3 + A[p + 1]))
    assert oddunit(value)
    value = int(value)
    last = U - (3 if g == 1 else 2)
    for t in range(p + 2, last + 1):
        e = v2(3 * value + 1)
        if e != 1 + A[t]:
            if A[t] == 1 and e == 1 and value <= STATE_MAX:
                return (t, value)
            return None
        value = (3 * value + 1) // (1 << e)
    return None


def audit_case(x: int, g: int) -> dict:
    tick("root_pairs")
    result: dict = {"x": x, "g": g}
    z = ((1 << (g + 1)) * x - 1) // 3
    result["terminal"] = z
    if not oddunit(z):
        result["rejected_by"] = "terminal_unit"
        return result
    if g == 1 and FLOOR25[x % 108] > 1:
        result["rejected_by"] = "G25_height_ceiling"
        return result
    if g == 2:
        tick("reverse_cases")
        explicit = backward_enumeration(z)
        assert explicit == backward_scan(z)
        result["reverse_collar"] = explicit
    first = first_by_enumeration(x, g)
    assert first == first_by_mismatch(x, g)
    assert len(first) <= 1
    result["first"] = first
    if not first:
        result["rejected_by"] = "first_collar"
        return result
    reached, queue = set(first), deque(first)
    edges, returns = [], []
    last = U - (3 if g == 1 else 2)
    while queue:
        p, r = queue.popleft()
        tick("nodes")
        assert oddunit(r) and r % 4 == 3 and r <= STATE_MAX
        term = terminal_edges(p, r, x, g)
        if term:
            returns.append({"from": [p, r], "plateaus": term, "terminal": z})
        outgoing = []
        for q in range(p + 2, last + 1):
            if A[q] != 1:
                continue
            for s, support in local_edges(p, r, q):
                outgoing.append((q, s))
                edges.append({"from": [p, r], "to": [q, s], "plateaus": support})
                if (q, s) not in reached:
                    reached.add((q, s))
                    queue.append((q, s))
        if successor_height(p, r) == 0:
            tick("reset_nodes")
            expected = reset_next(p, r, g)
            assert set(outgoing) == ({expected} if expected else set()), (p, r, outgoing, expected)
    result.update(nodes=[list(v) for v in sorted(reached)],
                  edges=sorted(edges, key=lambda e: (e["from"], e["to"])), returns=returns)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = now()
    cases = []
    for g in (1, 2):
        for x in range(ceil(MM / 2), MM.numerator // MM.denominator + 1):
            if x % 4 == 3 and ((1 << (g + 1)) * x) % 3 == 1:
                cases.append(audit_case(x, g))
    payload = {"domain": {"n": N, "u": U, "g": [1, 2]},
               "started": start, "finished": now(), "mechanical_word": list(A),
               "mechanical_root": pair(MM), "root_interval": [ceil(MM / 2), MM.numerator // MM.denominator],
               "mechanical_H0_rejected_noninteger": MM.denominator != 1,
               "state_max": STATE_MAX, "counters": COUNTS,
               "entered_pairs": sum(bool(c.get("first")) for c in cases),
               "edge_count": sum(len(c.get("edges", [])) for c in cases),
               "return_count": sum(len(c.get("returns", [])) for c in cases),
               "cases": cases, "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k: v for k, v in payload.items() if k not in ("cases", "mechanical_word")}, indent=2))


if __name__ == "__main__":
    main()
