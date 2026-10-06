#!/usr/bin/env python3
"""Independent CR05 IBEX3 audit of one height-one periodic-return comparison.

No author implementation or coefficient table is imported. G25 is deliberately
omitted. A reachable path is an OUTER candidate, never asserted to be an R1 witness.
Run bounds and hypotheses are in the companion run.md.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from functools import lru_cache
import json
from pathlib import Path
import platform
import time

N, U = 65, 41
M = tuple(t * N // U for t in range(U + 1))
A = tuple(M[t + 1] - M[t] - 1 for t in range(U))
MECH = F(sum(2 ** M[t] * 3 ** (U - 1 - t) for t in range(U)),
         2 ** N - 3 ** U)
START = time.monotonic()
COUNTERS = {"endpoint_candidates": 0, "tested_plateaus": 0,
            "terminal_tests": 0, "prefix_positions": 0, "assertions": 0}


def check(condition: bool, message: str = "assertion failed") -> None:
    COUNTERS["assertions"] += 1
    if not condition:
        raise AssertionError(message)


def limits() -> None:
    if time.monotonic() - START > 44:
        raise RuntimeError("registered wall-time limit reached")
    if COUNTERS["endpoint_candidates"] > 1_000_000:
        raise RuntimeError("registered endpoint limit reached")


def integer_unit(x: F | int) -> bool:
    z = F(x)
    return z.denominator == 1 and z > 0 and z.numerator % 2 == 1 and z.numerator % 3 != 0


def valuation(x: int) -> int:
    if x <= 0:
        raise ValueError("valuation argument must be positive")
    return (x & -x).bit_length() - 1


def ceil(x: F) -> int:
    return -((-x.numerator) // x.denominator)


def frac(x: F) -> list[int]:
    return [x.numerator, x.denominator]


def successor_height(p: int, r: int) -> int:
    # At a rise, X_{p+1}=(3r+1)/2. This is the ORIGINAL anchor's SUC.
    check((3 * r + 1) % 2 == 0)
    rise_end = (3 * r + 1) // 2
    return 2 + A[p + 1] - valuation(3 * rise_end + 1)


def first_nodes(root: int) -> list[tuple[int, int]]:
    """Enumerate proposed first rises through exact constant-zero corridors."""
    out = []
    for p in range(1, U - 1):
        if A[p] != 1:
            continue
        state = F(root)
        for t in range(p):
            COUNTERS["prefix_positions"] += 1
            state = (3 * state + 1) / 2 ** (1 + A[t])
            if not integer_unit(state):
                break
        else:
            r = int(state)
            if r % 4 == 3 and integer_unit(F(3 * r + 1, 2)):
                out.append((p, r))
    check(len(out) <= 1, "first-rise uniqueness failed")
    return out


@lru_cache(maxsize=None)
def profile(p: int, q: int, k: int, high_end: bool) -> tuple[F, F, int, int]:
    """Return affine true endpoint state, successor height and PRE exponent.

    Source cells are 0 at the left rise start, high at offsets 1..k, then low.
    The high-terminal case has k=d-1, but its ENDPOINT is additionally high.
    """
    d = q - p
    check(d >= 1)
    check((high_end and k == d - 1) or (not high_end and 1 <= k < d))
    heights = [0] + [int(1 <= j <= k) for j in range(1, d)] + [int(high_end)]
    alpha, beta = F(1), F(0)
    for j in range(d):
        denominator = 2 ** (1 + A[p + j])
        alpha = 3 * alpha / denominator
        beta = (3 * beta + F(1, 2 ** heights[j])) / denominator
    alpha *= 2 ** heights[-1]
    beta *= 2 ** heights[-1]
    required = heights[2] if d >= 2 else 0  # adjacent high terminal -> phase zero
    exponent = 1 + A[q - 1] + heights[-2] - heights[-1]
    check(exponent >= 1)
    COUNTERS["tested_plateaus"] += 1
    # Homogeneous multiplier independently telescopes the recurrence.
    check(alpha == F(2 ** heights[-1] * 3 ** d, 2 ** (M[q] - M[p])))
    return alpha, beta, required, exponent


def local_values(p: int, r: int, q: int, high_end: bool = False) -> list[tuple[int, F, int]]:
    d = q - p
    if d < (1 if high_end else 2):
        return []
    required = successor_height(p, r)
    ks = [d - 1] if high_end else range(1, d)
    ans = []
    for k in ks:
        alpha, beta, height, exponent = profile(p, q, k, high_end)
        if height == required:
            ans.append((k, alpha * r + beta, exponent))
    return ans


def at_endpoint(values: list[tuple[int, F, int]], s: int) -> list[tuple[int, F, int]]:
    return [item for item in values if (2 ** item[2] * s) % 9 in (4, 7)]


def contained(values: list[tuple[int, F, int]], s: int) -> bool:
    return bool(values) and min(v[1] for v in values) <= s <= max(v[1] for v in values)


def root_graph(root: int, g: int) -> dict:
    terminal = F(2 ** (g + 1) * root - 1, 3)
    record = {"root": root, "g": g, "terminal": frac(terminal),
              "first": [], "nodes": [], "edges": [], "returns": []}
    if not integer_unit(terminal):
        record["disposition"] = "terminal-unit rejection"
        return record
    first = first_nodes(root)
    record["first"] = [list(v) for v in first]
    if not first:
        record["disposition"] = "constant-prefix rejection"
        return record
    nodes = set(first)
    s_terminal = int(terminal)
    for p in range(U - 1):
        for _, r in sorted(t for t in nodes if t[0] == p):
            limits()
            COUNTERS["terminal_tests"] += 1
            values = local_values(p, r, U - 1, high_end=(g == 2))
            filtered = at_endpoint(values, s_terminal)
            if contained(filtered, s_terminal):
                record["returns"].append({"from": [p, r],
                    "plateaus": [z[0] for z in filtered],
                    "interval": [frac(min(z[1] for z in filtered)),
                                 frac(max(z[1] for z in filtered))]})
            for q in range(p + 2, U - 1):
                if A[q] != 1:
                    continue
                values = local_values(p, r, q)
                if not values:
                    continue
                lower = max(1, ceil(min(z[1] for z in values)))
                upper = min(int(max(z[1] for z in values)), ceil(2 * MECH) - 1)
                for s in range(lower, upper + 1):
                    COUNTERS["endpoint_candidates"] += 1
                    if s % 4 != 3 or not integer_unit(s):
                        continue
                    filtered = at_endpoint(values, s)
                    if contained(filtered, s):
                        nodes.add((q, s))
                        record["edges"].append([p, r, q, s,
                                                [z[0] for z in filtered]])
            check(len(nodes) <= 10000, "registered node limit reached")
    record["nodes"] = [list(v) for v in sorted(nodes)]
    record["disposition"] = "outer return" if record["returns"] else "empty periodic return"
    return record


def rapid_audit() -> dict:
    cells = [p for p in range(U - 2) if A[p] == A[p + 2] == 1]
    check(all(A[p + 1] == 0 for p in cells), "unexpected 111 cell")
    tests = accepted = 0
    for p in cells:
        for r in range(3, 4096, 4):
            if not integer_unit(r):
                continue
            tests += 1
            values = local_values(p, r, p + 2)
            predicted = F(9 * r + 5, 8)
            literal = (integer_unit(predicted) and predicted.denominator == 1
                       and int(predicted) % 4 == 3)
            exact = contained(at_endpoint(values, int(predicted)), int(predicted)) if literal else False
            # One rapid link between actual rise nodes is equivalent to r=-5 mod 32.
            check(exact == (r % 32 == 27), "rapid residue characterization")
            if exact:
                accepted += 1
                check(predicted + 5 == F(9, 8) * (r + 5))
    return {"mechanical_cells": cells, "tested_entrances": tests, "accepted_links": accepted}


def histogram_audit(roots: list[dict]) -> list[dict]:
    """Recover every returned path, then apply single-variable histogram rigidity."""
    receipts = []
    for row in roots:
        reverse: dict[tuple[int, int], list] = {}
        for edge in row["edges"]:
            reverse.setdefault(tuple(edge[2:4]), []).append(edge)
        first = {tuple(v) for v in row["first"]}

        def paths_to(node: tuple[int, int]) -> list[list]:
            if node in first:
                return [[]]
            out = []
            for edge in reverse.get(node, []):
                for prefix in paths_to(tuple(edge[:2])):
                    out.append(prefix + [edge])
                    check(len(out) <= 1000, "registered path limit")
            return out

        for terminal in row["returns"]:
            for path in paths_to(tuple(terminal["from"])):
                p, r = terminal["from"]
                s = row["terminal"][0]
                check(row["terminal"][1] == 1)
                segments = [(e[0], e[1], e[2], e[3], False, e[4]) for e in path]
                segments.append((p, r, U - 1, s, row["g"] == 2, terminal["plateaus"]))
                variable = [j for j, seg in enumerate(segments) if len(seg[5]) > 1]
                receipt = {"root": row["root"], "g": row["g"],
                           "rise_nodes": [row["first"][0]] + [e[2:4] for e in path],
                           "segments": [list(seg) for seg in segments],
                           "variable_segments": variable}
                if len(variable) != 1:
                    receipt["disposition"] = "not decided by one-corridor test"
                else:
                    j = variable[0]
                    p, r, q, s, high, allowed = segments[j]
                    vals = at_endpoint(local_values(p, r, q, high), s)
                    check([item[0] for item in vals] == allowed)
                    equality = [k for k, endpoint, _ in vals if endpoint == s]
                    above = [(k, endpoint - s) for k, endpoint, _ in vals if endpoint > s]
                    below = [(k, endpoint - s) for k, endpoint, _ in vals if endpoint < s]
                    check(all(vals[t][1] > vals[t + 1][1] for t in range(len(vals) - 1)))
                    receipt["target"] = s
                    receipt["exact_K"] = equality
                    receipt["c1_minus_K"] = row["g"] - 1 + sum(seg[5][0] for i, seg in enumerate(segments) if i != j)
                    receipt["above"] = [[k, frac(delta)] for k, delta in above[-1:]]
                    receipt["below"] = [[k, frac(delta)] for k, delta in below[:1]]
                    receipt["all_plateau_residuals"] = [[k, frac(endpoint - s)] for k, endpoint, _ in vals]
                    receipt["disposition"] = "histogram rejection" if not equality else "exact-source candidate"
                receipts.append(receipt)
    return receipts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    lo, hi = ceil(MECH / 2), int(MECH)
    check((lo, hi) == (434, 867))
    pairs = [(x, g) for x in range(lo, hi + 1) for g in (1, 2)
             if x % 4 == 3 and (2 ** (g + 1) * x) % 3 == 1]
    check(len(pairs) <= 1000)
    roots = [root_graph(x, g) for x, g in pairs]
    rapid = rapid_audit()
    histogram = histogram_audit(roots)
    totals = {"root_terminal_pairs": len(roots),
              "terminal_unit_pairs": sum(z["disposition"] != "terminal-unit rejection" for z in roots),
              "first_node_pairs": sum(bool(z["first"]) for z in roots),
              "reachable_nodes": sum(len(z["nodes"]) for z in roots),
              "edges": sum(len(z["edges"]) for z in roots),
              "terminal_returns": sum(len(z["returns"]) for z in roots)}
    result = {"status": "COMPLETE", "comparison": "IBEX-H1-RETURN/R1 (G25 omitted)",
              "scope": "one-row height-one OUTER periodic-return test; not R1 admission",
              "python": platform.python_version(), "n": N, "u": U, "m": M, "a": A,
              "m_mech": frac(MECH), "root_interval": [lo, hi], "totals": totals,
              "rapid_audit": rapid, "histogram_audit": histogram, "counters": COUNTERS,
              "seconds": time.monotonic() - START, "root_graphs": roots}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps({"totals": totals, "counters": COUNTERS,
                      "seconds": result["seconds"], "rapid_audit": rapid,
                      "histogram_audit": [{k: v for k, v in z.items() if k != "all_plateau_residuals"} for z in histogram]}, indent=2))


if __name__ == "__main__":
    main()
