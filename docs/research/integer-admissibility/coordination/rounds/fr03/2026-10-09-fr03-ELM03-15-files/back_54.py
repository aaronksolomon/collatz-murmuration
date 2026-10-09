#!/usr/bin/env python3
"""Bounded exact same-root incoming-54 extension of published BIRCH03/17 packets.

No orbit search: three pinned source tuples, 53 inverse edges plus each
published incoming edge, and 56 verified forward edges. Python stdlib only.
"""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

U = 137528045312
Z = 80448749305
N = U + Z
S = 1000
BIG_MIN = 12
BIG_MAX = 29
SOURCE_HEIGHT = 9
FLOOR = 2 ** 71
WITNESSES = [
    ("A", 16098196493149089077939, 16061598777924485457641471,
     282922955215528245469111, 3, {0: 3, 11: 1, 15: 1}),
    ("B", 28792157307465274138629, 28726701082335394589048831,
     506017070665345645588567, 5, {0: 2, 3: 1, 19: 1, 24: 1}),
    ("C", 8604359057155670349563, 8584797867018748235350015,
     151220088114962065134535, 2, {0: 2, 6: 1, 22: 2}),
]


def mech(t):
    return (t * Z) // U


def mech_bit(t):
    return mech(t + 1) - mech(t)


def m(t):
    return t + mech(t)


def exact_v2(a):
    assert a > 0
    return (a & -a).bit_length() - 1


def clock(t, height, X, root):
    b = m(t) - height
    if b >= 0:
        return Fraction(X * (1 << b), pow(3, t)) - root
    return Fraction(X, pow(3, t) * (1 << (-b))) - root


def run_one(item):
    label, root, source, expected_reset, incoming, excess = item
    states = {S: (source, SOURCE_HEIGHT)}
    exponents = {}
    assert root & 1 and FLOOR + 3 <= root < 2**75
    assert sum(excess.values()) == 5
    assert 2 < clock(S, SOURCE_HEIGHT, source, root) < 4

    # Preserve the single actually certified incoming edge from BIRCH03/17.
    t = S
    X, h = states[t]
    e = incoming
    assert (2**e * X - 1) % 3 == 0
    prev = (2**e * X - 1) // 3
    ht = h + (e - 1) - mech_bit(t - 1)
    assert exact_v2(3 * prev + 1) == e
    states[t - 1] = (prev, ht)
    exponents[t - 1] = e
    t -= 1

    # 53 more backward edges: 26 (large, 1) pairs, then one large.
    # 2 is a primitive root modulo 27: large edge is the least e>=12
    # with 2^e X == 7 mod 27. Its predecessor is exactly 2 mod 9,
    # hence the following backward exponent-one edge is integral and
    # leaves an ancestor 1 mod 3. No random choices or source search.
    big_edges = []
    for j in range(53):
        X, h = states[t]
        if j % 2 == 0:
            opts = [e for e in range(BIG_MIN, BIG_MAX + 1)
                    if (pow(2, e, 27) * (X % 27)) % 27 == 7]
            assert len(opts) == 1
            e = opts[0]
            big_edges.append(e)
        else:
            assert X % 9 == 2
            e = 1
        assert (2**e * X - 1) % 3 == 0
        prev = (2**e * X - 1) // 3
        ht = h + (e - 1) - mech_bit(t - 1)
        assert prev & 1 and prev % 3 and prev > FLOOR and ht >= 0
        assert exact_v2(3 * prev + 1) == e
        states[t - 1] = (prev, ht)
        exponents[t - 1] = e
        t -= 1
    assert t == S - 54
    assert len(big_edges) == 27

    # Independently re-evaluate the published complete (22,33,5) block
    # and its actual outgoing reset edge on this UNCHANGED source.
    es = [1] * 22 + [2 + excess.get(i, 0) for i in range(33)] + [1]
    assert len(es) == 56 and sum(es[22:55]) == 71
    for offset, e in enumerate(es):
        at = S + offset
        X, h = states[at]
        assert exact_v2(3 * X + 1) == e
        XX = (3 * X + 1) // (1 << e)
        hh = h + mech_bit(at) - (e - 1)
        assert XX & 1 and XX % 3 and XX > FLOOR and hh >= 0
        states[at + 1] = (XX, hh)
        exponents[at] = e
    assert states[S + 55][0] == expected_reset
    assert states[S + 55][1] == 4
    assert S + 56 in states

    assert len(states) == 111 and len(exponents) == 110
    assert sorted(states) == list(range(S - 54, S + 57))
    assert sorted(exponents) == list(range(S - 54, S + 56))
    for t in range(S - 54, S + 57):
        X, h = states[t]
        assert X & 1 and X % 3 and X > FLOOR and h >= 0
        assert 0 < clock(t, h, X, root) < 42
        if t < S + 56:
            e = exponents[t]
            Xnext = states[t + 1][0]
            assert exact_v2(3 * X + 1) == e
            assert 3 * X + 1 == (1 << e) * Xnext
            assert states[t + 1][1] == h + mech_bit(t) - (e - 1)

    # The incoming portion contains 26 genuine exponent-one edges,
    # so its gap alphabet is not the constant-all-positive shortcut.
    incoming_word = [exponents[t] for t in range(S - 54, S)]
    assert len(incoming_word) == 54
    assert incoming_word.count(1) == 26
    assert sum(e >= 2 for e in incoming_word) == 28
    assert incoming_word[-1] == incoming
    report = {
        "witness": label, "scalar_root": str(root),
        "fixed_source_phase": S, "source": str(source),
        "first_reset": str(expected_reset), "incoming_published_e": incoming,
        "source_L": SOURCE_HEIGHT, "source_P_between_2_and_4": True,
        "backward_edges": 54, "backward_new_edges": 53,
        "backward_e1": incoming_word.count(1),
        "backward_positive": 54 - incoming_word.count(1),
        "large_inverse_exponents": big_edges,
        "first_phase": S - 54, "last_phase": S + 56,
        "total_exact_edges": 110, "all_clocks_between_0_and_42": True,
        "max_canonical_height": max(y[1] for y in states.values()),
        "leftmost_X": str(states[S - 54][0]),
        "leftmost_L": states[S - 54][1],
        "last_X": str(states[S + 56][0]),
        "last_L": states[S + 56][1],
        "state_sequence": [
            [i, str(states[i][0]), states[i][1], exponents.get(i)]
            for i in range(S - 54, S + 57)
        ],
    }
    return report


def main():
    assert pow(2, 9, 27) == 26
    assert pow(2, 6, 27) != 1 and pow(2, 2, 27) != 1
    results = [run_one(w) for w in WITNESSES]
    canonical = json.dumps(results, sort_keys=True, separators=(",", ":"))
    print("RESULTS_BEGIN")
    print(json.dumps({
        "algorithm": "fixed source, preserve one incoming, then 26 large/e1 pairs + large",
        "cases": len(results), "states_per_case": 111,
        "edges_per_case": 110,
        "canonical_results_sha256": hashlib.sha256(canonical.encode()).hexdigest(),
        "summaries": [{k: v for k, v in z.items() if k != "state_sequence"}
                      for z in results],
    }, sort_keys=True, indent=2))
    print("RESULTS_END")
    out = Path("/mnt/data/fr03_elm03_15_full.json")
    out.write_text(json.dumps(results, sort_keys=True, indent=2) + "\n")
    print("full_result_path:", out)
    print("full_result_bytes:", out.stat().st_size)


if __name__ == "__main__":
    main()
