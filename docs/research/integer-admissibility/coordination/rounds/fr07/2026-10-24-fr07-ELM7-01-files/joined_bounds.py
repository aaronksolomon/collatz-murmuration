#!/usr/bin/env python3
"""Exact substitution of already certified PINE rows; no enumeration."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import time

started = time.monotonic()
base = Path(__file__).resolve().parent
source = base / "pine12_13_saved_rows.jsonl"
rows = [json.loads(line) for line in source.read_text().splitlines()]
expected = {(ell, h, pair) for ell in (12, 13) for h in range(10)
            for pair in ("AA", "AB", "BA")}
keys = [(r["ell"], r["h"], r["pair"]) for r in rows]
assert len(rows) == 60 and len(set(keys)) == 60 and set(keys) == expected
for r in rows:
    assert isinstance(r["greedy_upper"], int) and r["greedy_upper"] >= 0
counts = {key: r["greedy_upper"] for key, r in zip(keys, rows)}
alpha = F(3**53, 2**84)
beta = F(3**41, 2**65)
kappa = 1 + beta * sum(alpha**j for j in range(7))
Ftrim, Wstar = F(145839979, 17), F(145839979, 9520)
assert kappa < F(1991,250)
out = {
    "status": "complete",
    "operation": "saved reviewed greedy_upper counts and exact rational substitution",
    "source_blob": "e956247f52da9173b2274ee3d3bdd03eb3f10fd0",
    "source_line_range": [181,240],
    "source_subset_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "reviewed_pine_work_blob": "8c127184786852a5bad727102635c1bc41a1b95d",
    "cell_multiplicity_source_blob": "7a71a7c90c2973d10769afacb71fe3ffbb05c642",
    "saved_rows_read": len(rows),
    "new_word_or_cf_enumerations": 0,
    "alpha_exact": str(alpha),
    "kappa_exact": str(kappa),
    "lengths": []
}
for ell in (12,13):
    table = []
    for h in range(10):
        aa, ab = counts[ell,h,"AA"], counts[ell,h,"AB"]
        table.append({"h":h, "AA_upper":aa, "AB_upper":ab,
                      "weighted_AA_AB_exact":str(F(aa+ab,2**h))})
    K = max(F(r["AA_upper"]+r["AB_upper"], 2**r["h"]) for r in table)
    L = sum(F(53*r["AA_upper"]+38*r["AB_upper"],2**r["h"]) for r in table)
    heavy = (Wstar-K)/(1+alpha)
    conservative = (F(15319)-K)/(1+alpha)
    global_bound = (Ftrim-L)/(1+alpha)
    heavy_floor = heavy.numerator // heavy.denominator
    global_floor = global_bound.numerator // global_bound.denominator
    count_min = (F(15319)-K)//2 + 1
    assert heavy > heavy_floor and global_bound > global_floor
    assert conservative > heavy_floor
    out["lengths"].append({
        "ell":ell, "heights":table,
        "maximum_weighted_pair_count_exact":str(K),
        "maximizing_heights":[r["h"] for r in table
            if F(r["AA_upper"]+r["AB_upper"],2**r["h"])==K],
        "heavy_original_exit_weight_lower_exact":str(heavy),
        "heavy_conservative_lower_exact":str(conservative),
        "heavy_strict_integer_weight_lower":heavy_floor,
        "heavy_minimum_exit_count":int(count_min),
        "whole_trim_two_edge_weight_charge_exact":str(L),
        "whole_trim_exit_weight_lower_exact":str(global_bound),
        "whole_trim_strict_integer_weight_lower":global_floor
    })
assert time.monotonic()-started < 10
out["elapsed_seconds"] = time.monotonic()-started
(base/"joined_bounds.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))

