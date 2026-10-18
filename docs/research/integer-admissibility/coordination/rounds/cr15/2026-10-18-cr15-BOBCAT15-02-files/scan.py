#!/usr/bin/env python3
"""BOBCAT15/02 bounded exact five-phase mixed-cylinder calibration.

Preregistered domain/run bounds: run.md. Standard Python 3 only.
Do not broaden row, caps, word, or sample size without a new prerecord.
"""
from collections import Counter
from itertools import product
from math import prod
import json

E = (1, 1, 2, 2, 2)
CAP_NUM = (638, 638, 1276, 638, 638)
U = len(E)
D = 13
MECH_RHO = 319


def candidates(i):
    out = []
    for x in range(1, (CAP_NUM[i] - 1) // D + 1):
        if x % 2 != 1:
            continue
        p = 2 ** E[i]
        if (3 * x + 1 - p) % (2 * p):
            continue
        if ((2 ** E[(i - 1) % U]) * x - 1) % 3:
            continue
        out.append(x)
    return tuple(out)


lists = tuple(candidates(i) for i in range(U))
total = prod(len(a) for a in lists)
if total > 10_000:
    raise RuntimeError(f"Hard-stop: unexpected population {total}")

counts = Counter()
joint = []
moments = []
for x in product(*lists):
    y = tuple((3 * xi + 1) // (2 ** e) for xi, e in zip(x, E))
    assert all((3 * xi + 1) % (2 ** e) == 0 and
               yy % 2 == 1 for xi, yy, e in zip(x, y, E))
    joins = tuple(y[i] == x[(i + 1) % U] for i in range(U))
    moment = sum(y) == sum(x)
    balanced_product = prod(y) == prod(x)
    counts["tested"] += 1
    if moment:
        counts["moment"] += 1
        counts[f"moment_{sum(joins)}_joins"] += 1
        if len(set(x)) == U:
            counts["moment_distinct"] += 1
        if D * x[0] < MECH_RHO:
            counts["moment_root"] += 1
        moments.append((x, y, joins))
    if balanced_product:
        counts["product"] += 1
    if moment and balanced_product:
        counts["joint"] += 1
        counts[f"joint_{sum(joins)}_joins"] += 1
        if len(set(x)) == U:
            counts["joint_distinct"] += 1
        if D * x[0] < MECH_RHO:
            counts["joint_root"] += 1
        joint.append((x, y, joins))

result = {
    "word": E,
    "caps_numerator": CAP_NUM,
    "cap_denominator": D,
    "candidates_by_phase": lists,
    "population": total,
    "moment_count": counts["moment"],
    "moment_joins": {str(i): counts[f"moment_{i}_joins"]
                     for i in range(U + 1)},
    "moment_distinct": counts["moment_distinct"],
    "moment_root": counts["moment_root"],
    "product_count": counts["product"],
    "joint_count": counts["joint"],
    "joint_joins": {str(i): counts[f"joint_{i}_joins"]
                    for i in range(U + 1)},
    "joint_distinct": counts["joint_distinct"],
    "joint_root": counts["joint_root"],
    "first_five_moment_only": moments[:5],
    "joint_vectors": joint[:20],
}
print(json.dumps(result, indent=2))
