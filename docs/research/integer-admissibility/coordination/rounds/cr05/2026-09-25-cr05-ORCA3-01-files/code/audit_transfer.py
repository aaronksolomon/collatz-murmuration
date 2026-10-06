#!/usr/bin/env python3
"""Exact bounded checks for ORCA3/01; not an R1 or cycle search."""
from __future__ import annotations

import hashlib
import json
import platform
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path


def checkpoint(name: str, result: dict) -> dict:
    print(f"COMPLETED {name}: {json.dumps(result, sort_keys=True)}", file=sys.stderr)
    return result


def audit_cylinders() -> dict:
    groups: dict[tuple[int, ...], int] = {}
    counts: dict[int, int] = defaultdict(int)
    starts = 0
    tests = 0
    for root in range(1, 16384, 2):
        if root % 3 == 0:
            continue
        starts += 1
        x, total, code = root, 0, []
        for q in range(1, 7):
            numerator = 3 * x + 1
            e = (numerator & -numerator).bit_length() - 1
            x = numerator >> e
            assert x > 0 and x % 2 == 1 and x % 3 != 0
            total += e
            code.append(e)
            key = tuple(code)
            residue = root % (1 << (total + 1))
            if key in groups:
                assert groups[key] == residue, (root, code, residue, groups[key])
            else:
                groups[key] = residue
                counts[q] += 1
            tests += 1
    return {"max_start": 16383, "max_odd_steps": 6, "unit_starts": starts,
            "prefix_checks": tests, "distinct_words_by_q": dict(counts)}


def audit_packing() -> dict:
    cases = 0
    for s in range(1, 8):
        Q = 1 << s
        for residue in range(1, Q, 2):
            for F2 in range(32):
                for W2 in range(1, 129):
                    xmin = max(1, (F2 + 1) // 2)
                    xmax = (F2 + W2 - 1) // 2
                    first = residue + ((xmin - residue + Q - 1) // Q) * Q
                    actual = sum(x % 3 != 0 for x in range(first, xmax + 1, Q))
                    lattice_cap = (W2 + 2 * Q - 1) // (2 * Q)
                    cap = (2 * lattice_cap + 2) // 3
                    assert actual <= cap, (Q, residue, F2, W2, actual, cap)
                    cases += 1
    inverse_checks = 0
    tight_sizes = 0
    for s in range(1, 8):
        Q = 1 << s
        spans: dict[int, list[int]] = defaultdict(list)
        for phase_root in (1, 3, 5):
            pts = []
            j = 0
            while len(pts) < 32:
                x = phase_root + j * Q
                if x % 3:
                    pts.append(x)
                j += 1
            for k in range(1, 33):
                span = pts[k - 1] - pts[0]
                lower = Q * (3 * (k - 1) // 2)
                assert span >= lower
                spans[k].append(span)
                inverse_checks += 1
        for k in range(1, 33):
            assert min(spans[k]) == Q * (3 * (k - 1) // 2)
            tight_sizes += 1
    return {"half_integer_interval_cases": cases, "inverse_span_cases": inverse_checks,
            "attained_minimum_span_cases": tight_sizes, "largest_Q": 128}


def audit_erosion() -> dict:
    systems = tests = 0
    for u in range(3, 12):
        for subset in range(1, 1 << (u - 1)):
            anchors = [0] + [i for i in range(1, u) if subset & (1 << (i - 1))]
            corridors = []
            for k, p in enumerate(anchors):
                end = anchors[(k + 1) % len(anchors)]
                length = (end - p) % u
                mask = sum(1 << ((p + d) % u) for d in range(length))
                corridors.append((p, mask))
            systems += 1
            for q in range(1, u):
                for t in anchors:
                    window = sum(1 << ((t + d) % u) for d in range(q))
                    for p, corridor in corridors:
                        intersection = bool(window & corridor)
                        footprint = ((p - t) % u) < q
                        assert intersection == footprint, (u, anchors, q, t, p)
                        tests += 1
    u, q, anchors = 8, 1, [0, 7]
    bad_edges = set(range(7))
    original_loss = sum(bool({t} & bad_edges) for t in anchors)
    arbitrary_loss = sum(bool({t} & bad_edges) for t in range(u))
    assert original_loss == 1 and arbitrary_loss == 7
    return {"max_u": 11, "anchor_systems": systems, "window_corridor_checks": tests,
            "nonanchor_control": {"u": u, "q": q, "anchors": anchors,
                                  "original_loss": original_loss,
                                  "arbitrary_temporal_loss": arbitrary_loss}}


def audit_transport() -> dict:
    word = "101011010110101011010110101011010110101011"
    assert len(word) == 42
    exponent = sum(1 + int(a) for a in word[:40])
    assert exponent == 63
    F = (1 << 30) + 3
    numerator, denominator = pow(3, 40) * F, 1 << exponent
    assert pow(3, 40) > denominator
    first_integer = numerator // denominator + 1
    tail_floor = first_integer + ((3 - first_integer) % 4)
    while tail_floor % 3 == 0:
        tail_floor += 4
    assert tail_floor % 4 == 3 and tail_floor % 3 != 0
    assert denominator * tail_floor > numerator
    assert all(r % 3 == 0 or denominator * r <= numerator
               for r in range(max(3, first_integer - 8), tail_floor) if r % 4 == 3)
    return {"motif_length": 42, "rise_displacement": 40, "physical_exponent": exponent,
            "initial_floor": F, "tail_floor": tail_floor,
            "strict_lower_bound_numerator": numerator,
            "strict_lower_bound_denominator": denominator,
            "tail_floor_mod_12": tail_floor % 12}


def main() -> None:
    result = {"status": "passed", "scope": "bounded local arithmetic and original-anchor erosion only",
              "python": platform.python_version(),
              "started_at_utc": datetime.now(timezone.utc).isoformat(),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    result["odd_endpoint_cylinders"] = checkpoint("odd_endpoint_cylinders", audit_cylinders())
    result["unit_cylinder_packing"] = checkpoint("unit_cylinder_packing", audit_packing())
    result["original_anchor_erosion"] = checkpoint("original_anchor_erosion", audit_erosion())
    result["same_state_tail_transport"] = checkpoint("same_state_tail_transport", audit_transport())
    result["completed_at_utc"] = datetime.now(timezone.utc).isoformat()
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    print()


if __name__ == "__main__":
    main()
