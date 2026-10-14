#!/usr/bin/env python3
"""ASPEN04/16: exact bounded replay of three CPR1/14 real odd paths.

Mathematical target: DRL.2/4/7 on the *actual* same-root integer
exponents, with all true intermediate reset blocks. Local paths do not
prove genuine ARR original selection, full S129 licensing or cyclic closure.
Read owned run.md prerecord before execution. No random input.
"""
from __future__ import annotations
import json
import sys
from fractions import Fraction
from pathlib import Path

U = 137528045312
Z = 80448749305
TESTS = {
    "P0112": (58, 62, 116, 3, 54),
    "P0108": (88, 90, 98, 1, 8),
    "P0149": (66, 68, 79, 1, 11),
}


def fstr(f: Fraction) -> str:
    return f"{f.numerator}/{f.denominator}"


def build_path(seed: dict) -> tuple[list[int], list[int], list[Fraction], list[int]]:
    exponents = seed["exponents"]
    x = int(seed["root"])
    states = [x]
    cum = 0
    Bs = [0]
    As = [Fraction(1)]
    heights = [0]
    for j, e in enumerate(exponents):
        assert e >= 1, (seed["seed_id"], j, "nonpositive exponent")
        a = 3 * states[-1] + 1
        assert a % (1 << e) == 0 and (a // (1 << e)) % 2 == 1, (
            seed["seed_id"], j, "not the exact odd exponent", e)
        states.append(a >> e)
        cum += e
        Bs.append(cum)
        As.append(Fraction(3 ** (j + 1), 1 << cum))
        heights.append(((j + 1) * Z) // U - (cum - j - 1))
    return states, Bs, As, heights


def is_reset(exp: list[int], j: int) -> bool:
    return j > 0 and j < len(exp) and exp[j] == 1 and exp[j - 1] >= 2


def run() -> None:
    assert len(sys.argv) == 2, "Usage: python3 replenishment_audit.py witnesses.json"
    records = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    found = {x["seed_id"]: x for x in records}
    assert set(TESTS).issubset(found)
    print("SOURCE=CPR1/14 witnesses.json; fixed U=137528045312 Z=80448749305")
    print("STATUS=finite real positive odd integer-prefix test ONLY; not full-cycle/ARR-root licensing")
    tested = 0
    blocks = 0
    for seed_id, (s, v, b, ell, desired_gap) in TESTS.items():
        seed = found[seed_id]
        exp = seed["exponents"]
        states, Bs, As, hs = build_path(seed)
        assert b < len(exp) and is_reset(exp, s) and is_reset(exp, v) and is_reset(exp, b)
        assert min(hs[:b + 1]) >= 0, (seed_id, "negative canonical height before end")
        matches = [g for g in seed["same_length_positive_gaps"]
                   if g["ell"] == ell and g["source_phase"] == s
                   and g["reset_phase"] == v and g["next_source_phase"] == b]
        assert len(matches) == 1, (seed_id, "missing declared original witness")
        g = matches[0]
        assert b - v == desired_gap and exp[v:b] == g["word"]
        assert sum(e - 1 for e in exp[v:b]) == g["surplus"]
        resets = [j for j in range(v, b + 1) if is_reset(exp, j)]
        assert resets[0] == v and resets[-1] == b and len(resets) >= 2

        def Y(j: int) -> Fraction:
            return Fraction(states[j] + 1) / As[j]

        direct = Y(b) - Y(v)
        price = sum((Fraction(1, 1) - Fraction(1, 1 << (exp[j] - 1))) / As[j + 1]
                    for j in range(v, b))
        ordinary = sum(Fraction(1, 3) / As[j] for j in range(v, b))
        endpoint = Fraction(1) / As[b] - Fraction(1) / As[v]
        assert direct == price == ordinary + endpoint
        assert direct > 0
        print(json.dumps({
            "seed": seed_id, "root": seed["root"], "first_failure": seed["first_failure"],
            "source": s, "first_next_reset": v, "next_same_length_source": b,
            "selected_length_local": ell, "gap_edges": b - v,
            "gap_excess": g["surplus"], "true_reset_boundaries": resets,
            "X_start": str(states[v]), "X_end": str(states[b]),
            "Y_increment": fstr(direct), "edge_defect_sum": fstr(price),
            "ordinary_price_increment": fstr(ordinary),
            "endpoint_one_over_A_difference": fstr(endpoint),
        }, sort_keys=True))
        summed = Fraction(0)
        for i, (a, c) in enumerate(zip(resets[:-1], resets[1:])):
            word = exp[a:c]
            r = next((k for k, e in enumerate(word) if e >= 2), len(word))
            assert 1 <= r < len(word)
            assert all(e == 1 for e in word[:r])
            assert all(e >= 2 for e in word[r:])
            following = len(word) - r
            q = sum(e - 2 for e in word[r:])
            ratio = As[c] / As[a]
            defect = Fraction(states[c] + 1) - ratio * (states[a] + 1)
            assert Fraction(1, 2) <= defect < 2, (seed_id, a, c, "FR02 block defect violated")
            normalized = defect / As[c]
            assert normalized == Y(c) - Y(a) > 0
            summed += normalized
            blocks += 1
            print(json.dumps({
                "seed": seed_id, "block_index": i, "from_reset": a, "to_reset": c,
                "r": r, "ell": following, "Q": q,
                "word": word, "source_height": hs[a],
                "local_cone_eligible": 2 * following + 5 * q <= 3 * r + 29,
                "local_height_eligible": hs[a] <= 9,
                "normalized_replenishment": fstr(normalized),
                "affine_Z_defect": fstr(defect),
                "source_integer": str(states[a]),
                "reset_integer": str(states[c]),
            }, sort_keys=True))
        assert summed == direct
        print(json.dumps({
            "seed": seed_id, "ledger_equal": True,
            "strict_proper_connector": bool(direct > 0),
            "all_true_block_count": len(resets) - 1,
            "intermediate_reset_starts": len(resets) - 2,
            "sum_block_replenishment": fstr(summed),
        }, sort_keys=True))
        tested += 1
    print(json.dumps({"status": "PASS", "cases": tested, "true_reset_blocks": blocks,
                      "all_path_exact_valuations": True,
                      "result_scope": "finite local odd paths; no original ARR/CYCLE transfer"},
                     sort_keys=True))


if __name__ == "__main__":
    run()
