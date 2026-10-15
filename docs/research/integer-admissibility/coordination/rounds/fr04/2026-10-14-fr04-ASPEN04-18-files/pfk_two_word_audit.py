#!/usr/bin/env python3
"""ASPEN04/18 independent audit of two fixed OAK04-PFK full word cylinders.

Preregistered run.md must be published before execution. Input words are
literal and fixed; no source search or user-level Collatz conjecture claim.
"""
from __future__ import annotations
import json
from hashlib import sha256

U = 137528045312
Z = 80448749305
S = 65470613333
FLOOR = 1 << 71
MOD = 1 << 85
SOURCE_CEILING = MOD + (1 << 45)

CASES = (
    {
        "case": "ell3",
        "word": [1] * 9 + [2, 2, 6] + [1] * 38 + [23, 2, 2],
        "source": 6957576226317295540153343,
        "prefix_state": 6972119745595093929115567,
        "floor_offset": 62,
        "floor_state": 1022459812108786656013,
        "height_offset": 62,
        "height": -4,
        "one_offset": 308,
        "total_exponents": 571,
    },
    {
        "case": "ell5",
        "word": [1] * 7 + [2, 2, 2, 2, 4] + [1] * 36 + [2, 2, 2, 2, 21],
        "source": 11917255968484093920092927,
        "prefix_state": 11942166775966234215928799,
        "floor_offset": 88,
        "floor_state": 2024358110447899773395,
        "height_offset": 73,
        "height": -2,
        "one_offset": 211,
        "total_exponents": 418,
    },
)

def affine_numerator(word):
    c = 0
    b = 0
    for e in word:
        c = 3 * c + (1 << b)
        b += e
    return c, b

def odd_map(x):
    t = 3 * x + 1
    e = (t & -t).bit_length() - 1
    return t >> e, e

def height(offset, excess):
    return 9 + ((S + offset)*Z)//U - (S*Z)//U - excess

def main():
    report = {"type": "ASPEN04 PFK independent exact odd trajectory check",
              "fixed_word_count": len(CASES), "fixed_phase_for_height_only": S,
              "cases": [], "status": "PASS"}
    for case in CASES:
        w = case["word"]
        y = case["source"]
        assert len(w) == 53
        c, E = affine_numerator(w)
        assert E == 84
        residue = ((1 << E) - c) * pow(3 ** len(w), -1, 1 << (E+1)) % (1 << (E+1))
        assert residue == y
        assert 0 < y < MOD and y > (1 << 45) and y % 2 == 1
        assert y + MOD > SOURCE_CEILING
        assert w[0] == 1 and w[12] == 1  # after first complete reset word
        x = y
        B = 0
        exponents = []
        checkpoints = {}
        first_floor = None
        first_negative = None
        first_one = None
        max_bits = y.bit_length()
        for j in range(512):
            if x == 1:
                first_one = j
                break
            nxt, e = odd_map(x)
            if j < 53:
                assert e == w[j], (case["case"], "literal prefix", j, e, w[j])
            if j == 53:
                assert e == 1, (case["case"], "terminal next-reset exponent")
            exponents.append(e)
            B += e
            x = nxt
            assert x % 2 == 1 and x > 0
            max_bits = max(max_bits, x.bit_length())
            off = j + 1
            h = height(off, B-off)
            if h < 0 and first_negative is None:
                first_negative = {"offset": off, "height": h, "state": str(x)}
            if x < FLOOR and first_floor is None:
                first_floor = {"offset": off, "state": str(x)}
            if off in (12, 53, 59, 62, 73, 88):
                checkpoints[str(off)] = {"state": str(x), "height": h, "exponent_sum": B}
        assert first_one == case["one_offset"], (case["case"],"hit1",first_one)
        assert B == case["total_exponents"], (case["case"],"sum",B)
        assert checkpoints["53"]["state"] == str(case["prefix_state"])
        assert first_floor is not None and first_floor["offset"] == case["floor_offset"]
        assert first_floor["state"] == str(case["floor_state"])
        assert first_negative is not None and first_negative["offset"] == case["height_offset"]
        assert first_negative["height"] == case["height"]
        Cfull, Efull = affine_numerator(exponents)
        assert Efull == B
        assert 3 ** first_one * y + Cfull == 1 << Efull
        report["cases"].append({
            "case": case["case"], "word_53": w, "source": str(y),
            "source_bits": y.bit_length(), "word_53_exponent_sum": E,
            "literal_first_word_residue": str(residue),
            "word_modulus": str(MOD),
            "next_odd_residue_source": str(y + MOD),
            "global_source_ceiling": str(SOURCE_CEILING),
            "first_53_exponent_check": True, "terminal_reset_exponent": 1,
            "first_one_offset": first_one, "full_exponent_sum": Efull,
            "first_below_floor": first_floor, "first_negative_height": first_negative,
            "checkpoints": checkpoints, "max_state_bits": max_bits,
            "affine_terminal_to_one_check": True,
            "full_word_sha256": sha256(",".join(map(str,exponents)).encode()).hexdigest()
        })
    print(json.dumps(report, sort_keys=True, indent=2))

if __name__ == "__main__":
    main()
