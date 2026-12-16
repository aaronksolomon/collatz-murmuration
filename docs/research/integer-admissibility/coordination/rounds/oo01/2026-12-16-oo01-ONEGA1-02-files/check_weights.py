"""ONEGA1/02 run W, checker. Imports nothing from lp_weights.py.

Usage: python3 check_weights.py WEIGHTS_JSON

For each degree d: if weights are given, recompute every sampled transition of
every entry with exact rationals and require a decrease of at least 1. If a
witness is given, a list of (entry, step, multiplicity), recompute those
transitions from the six-state table and require that the multiplicities are
positive integers and that the feature differences sum to zero.
"""
import json
import sys
from fractions import Fraction

T6 = {"00": (0, 1, 0), "01": (1, 1, 2), "10": (0, 0, 0), "11": (2, 0, 0), "20": (1, 1, 1), "21": (3, 1, 2),
      "30": (4, 0, 0), "31": (0, 0, 0), "40": (3, 1, 0), "41": (5, 0, 0), "50": (2, 1, 1), "51": (0, 1, 2)}


def step(S, A):
    S2, e, B = T6[f"{S}{A & 1}"]
    A1 = A >> 1
    return S2, (A1 ^ (A1 << 1) ^ (A1 << 2) if e else A1) ^ B


def two(S, A):
    S1, A1 = step(S, A)
    assert S1 in (1, 3, 5)
    return step(S1, A1)


def is_entry(A, d):
    q, r = 0, A
    while r.bit_length() >= 3:                       # divide by x^2+x+1
        r ^= 0b111 << (r.bit_length() - 3)
    return r == 0 and A & 1 == 1 and A.bit_length() - 1 == d


def phi(S, A, d):
    """Sparse feature vector as a dict."""
    k = {0: 0, 2: 1, 4: 2}[S] * (d + 1)
    f = {k: 1}
    for i in range(d):
        if A >> i & 1:
            f[k + 1 + i] = 1
    return f


ok = True
data = json.load(open(sys.argv[1]))
for key in sorted(data, key=int):
    ent, d = data[key], int(key)
    if ent["feasible"] is True:
        w = [Fraction(a, b) for a, b in ent["weights"]]
        n = worst = 0
        worst = None
        for A0 in range(1 << d, 1 << (d + 1)):
            if not is_entry(A0, d):
                continue
            S, A = 0, A0
            while not (S == 0 and A & 1 == 0):
                S2, A2 = two(S, A)
                dec = sum(w[i] for i in phi(S, A, d)) - sum(w[i] for i in phi(S2, A2, d))
                worst = dec if worst is None else min(worst, dec)
                n += 1
                S, A = S2, A2
        good = worst is not None and worst >= 1
        ok &= good and n == ent["transitions"]
        print(f"d={d}: weights checked on {n} transitions, least decrease {worst}: {'ok' if good else 'FAILED'}")
    elif ent["feasible"] is False:
        total, mult_ok, tot = {}, True, 0
        for A0, j, mm in ent["witness"]:
            mult_ok &= isinstance(mm, int) and mm > 0 and is_entry(A0, d)
            S, A = 0, A0
            for _ in range(j):
                mult_ok &= not (S == 0 and A & 1 == 0)
                S, A = two(S, A)
            mult_ok &= not (S == 0 and A & 1 == 0)      # the transition exists: not yet released
            S2, A2 = two(S, A)
            for i in phi(S, A, d):
                total[i] = total.get(i, 0) + mm
            for i in phi(S2, A2, d):
                total[i] = total.get(i, 0) - mm
            tot += mm
        good = mult_ok and all(v == 0 for v in total.values()) and tot > 0
        ok &= good
        print(f"d={d}: witness of {len(ent['witness'])} transitions, total multiplicity {tot}:"
              f" feature differences sum to zero: {'ok' if good else 'FAILED'}")
    else:
        print(f"d={d}: no certificate either way")
print("ALL OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
