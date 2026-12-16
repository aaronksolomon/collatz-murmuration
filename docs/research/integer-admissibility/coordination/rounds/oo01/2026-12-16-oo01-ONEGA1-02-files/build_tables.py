"""ONEGA1/02 run T: build the digit-reading transducer of a root coset by closure.

Usage: python3 build_tables.py OUT_JSON

A system is given by a multiplier M (M(0) = 1), a block length q (a power of
two) and a root coset h = K * M^j0 * A^q. The map is
    H(h) = M h / x   if x | h,      H(h) = (h + x + 1) / x   otherwise,
which is T_M in the coordinate h = (M + x) f + 1.

A state is a pair (j, beta) and stands for the coset K M^j A^q + beta, with beta
in normal form: its coefficient at each position deg(K M^j) + q i is zero.
Reading the digit a = A(0), with A = a + x A1:
    H^q( K M^j A^q + beta ) = K M^j' (M^e A1 + B)^q + beta',
where u is the number of multiplying steps on the constant c = beta + a K M^j,
j + u = j' + q e with 0 <= j' < q, and H^q(c) = K M^j' B^q + beta'.
The identity holds for every A1 because x^q divides the coefficient of A1^q
(so the q branches are decided by c) and the q-th power is additive.
"""
import json
import sys

from poly import deg, mul, power

T = 0b11


def H(h: int, M: int) -> tuple[int, int]:
    if h & 1 == 0:
        return mul(M, h) >> 1, 1
    return (h ^ T) >> 1, 0


def normal_form(E: int, lead: int, q: int) -> tuple[int, int]:
    """Write E = lead * B^q + beta with beta zero at the positions deg(lead) + q i."""
    d0 = deg(lead)
    B = 0
    i = (deg(E) - d0) // q if E else -1
    while i >= 0:
        if E >> (d0 + q * i) & 1:
            E ^= lead << (q * i)
            B |= 1 << i
        i -= 1
    return E, B


def build(name: str, M: int, q: int, K: int, j0: int, limit: int = 64) -> dict:
    states = [(j0, 0)]
    index = {(j0, 0): 0}
    cells = {}
    todo = [0]
    while todo:
        s = todo.pop(0)
        j, beta = states[s]
        lead = mul(K, power(M, j))
        for a in (0, 1):
            c = beta ^ (lead if a else 0)
            u = 0
            for _ in range(q):
                c, b = H(c, M)
                u += b
            e, j2 = divmod(j + u, q)
            beta2, B = normal_form(c, mul(K, power(M, j2)), q)
            if (j2, beta2) not in index:
                if len(states) >= limit:
                    raise RuntimeError(f"{name}: closure exceeds {limit} states")
                index[(j2, beta2)] = len(states)
                states.append((j2, beta2))
                todo.append(index[(j2, beta2)])
            cells[f"{s},{a}"] = [index[(j2, beta2)], e, B, u]
    return {"name": name, "M": M, "q": q, "K": K, "states": [list(st) for st in states], "cells": cells}


SPECS = [  # name, M, q, K, j0
    ("xp1", 0b11, 1, 1, 0),            # T_{x+1} itself
    ("x2p1", 0b101, 2, 0b11, 0),       # M = x^2+1, root U(A) = t A^2
    ("m35", 0b111, 4, 0b1101, 1),      # BAIKAL1/01: root kappa m A^4
    ("m7", 0b111, 4, 1, 1),            # TAHOE1/03 section 3
    ("m107", 0b111, 4, 1, 3),
    ("m403", 0b111, 16, 31, 2),
    ("m11", 0b111, 4, 0b1011, 0),      # TAHOE1/03 section 4
]

# Printed tables, typed from the sources, as {(j, beta): {a: ((j', beta'), e, B, u)}}.
B01 = {  # BAIKAL1/01 section 2 (u from its table)
    (1, 0): {0: ((1, 0), 1, 0, 4), 1: ((0, 6), 1, 2, 3)},
    (0, 6): {0: ((1, 0), 0, 0, 1), 1: ((2, 11), 0, 0, 2)},
    (2, 11): {0: ((0, 6), 1, 1, 2), 1: ((0, 4), 1, 2, 2)},
    (0, 4): {0: ((2, 4), 0, 0, 2), 1: ((1, 0), 0, 0, 1)},
    (2, 4): {0: ((0, 4), 1, 0, 2), 1: ((3, 40), 0, 0, 1)},
    (3, 40): {0: ((2, 11), 1, 1, 3), 1: ((1, 0), 1, 2, 2)},
}


def from_rows(rows):
    """rows: list of ((j, beta), cell0, cell1) with cells (s, e, B, u), states numbered in order."""
    keys = [r[0] for r in rows]
    return {k: {a: (keys[c[0]], c[1], c[2], c[3]) for a, c in ((0, c0), (1, c1))} for k, c0, c1 in rows}


T03 = {
    "m7": from_rows([((1, 0), (0, 1, 0, 4), (1, 0, 0, 2)), ((3, 7), (0, 1, 1, 2), (2, 1, 2, 3)),
                     ((2, 7), (3, 1, 1, 2), (3, 1, 3, 2)), ((0, 6), (0, 0, 0, 1), (2, 0, 0, 2))]),
    "m107": from_rows([((3, 0), (0, 1, 0, 4), (1, 1, 3, 2)), ((1, 2), (2, 0, 0, 2), (0, 0, 0, 2)),
                       ((3, 2), (1, 1, 0, 2), (3, 1, 2, 1)), ((0, 2), (4, 0, 0, 2), (0, 0, 0, 3)),
                       ((2, 2), (3, 1, 0, 2), (3, 1, 2, 2))]),
    "m403": from_rows([((2, 0), (0, 1, 0, 16), (1, 0, 0, 11)), ((13, 22617), (0, 1, 1, 5), (2, 1, 2, 8)),
                       ((5, 137), (3, 0, 0, 8), (4, 0, 0, 9)), ((13, 137), (2, 1, 0, 8), (0, 1, 3, 5)),
                       ((14, 100758), (2, 1, 1, 7), (0, 1, 2, 4))]),
    "m11": from_rows([((0, 0), (0, 1, 0, 4), (1, 0, 0, 2)), ((2, 11), (0, 1, 1, 2), (2, 1, 2, 3)),
                      ((1, 14), (3, 0, 0, 2), (4, 0, 0, 1)), ((3, 14), (2, 1, 0, 2), (5, 1, 3, 2)),
                      ((2, 10), (2, 1, 1, 3), (6, 0, 0, 1)), ((1, 12), (7, 1, 1, 3), (1, 0, 0, 1)),
                      ((3, 61), (0, 1, 1, 1), (1, 1, 2, 3)), ((0, 38), (2, 0, 0, 1), (5, 0, 0, 1))]),
}
T03["m35"] = B01


def compare(sysd: dict, printed: dict) -> list[str]:
    """Compare a built table with a printed one as sets of cosets. A printed state
    (j, beta) is the coset K M^j A^q + beta; beta is reduced to my normal form first."""
    M, q, K = sysd["M"], sysd["q"], sysd["K"]
    nf = lambda j, beta: (j, normal_form(beta, mul(K, power(M, j)), q)[0])
    mine = {}
    for key, (s2, e, B, u) in sysd["cells"].items():
        s, a = map(int, key.split(","))
        mine.setdefault(tuple(sysd["states"][s]), {})[a] = (tuple(sysd["states"][s2]), e, B, u)
    theirs = {}
    notes = []
    for (j, beta), row in printed.items():
        k = nf(j, beta)
        if k != (j, beta):
            notes.append(f"printed offset {beta} at j={j} is {k[1]} in normal form")
        theirs[k] = {a: (nf(*c[0]), c[1], c[2], c[3]) for a, c in row.items()}
    if set(mine) != set(theirs):
        return notes + [f"DIFFERENT STATE SETS: built {sorted(mine)} printed {sorted(theirs)}"]
    for k in mine:
        for a in (0, 1):
            (t1, e1, B1, u1), (t2, e2, B2, u2) = mine[k][a], theirs[k][a]
            if (t1, e1, u1) != (t2, e2, u2):
                notes.append(f"DIFFERENT CELL at {k}, digit {a}: built {mine[k][a]} printed {theirs[k][a]}")
            elif B1 != B2:
                notes.append(f"cell {k}, digit {a}: same coset, B = {B1} here and {B2} printed (offsets differ by a q-th power multiple)")
    return notes


if __name__ == "__main__":
    out = {}
    for spec in SPECS:
        sysd = build(*spec)
        out[sysd["name"]] = sysd
        print(f"== {sysd['name']}: M={sysd['M']}, q={sysd['q']}, K={sysd['K']}, {len(sysd['states'])} states")
        for s, (j, beta) in enumerate(sysd["states"]):
            print(f"   state {s}: (j, beta) = ({j}, {beta})   digit 0 -> {tuple(sysd['cells'][f'{s},0'])}"
                  f"   digit 1 -> {tuple(sysd['cells'][f'{s},1'])}")
        if sysd["name"] in T03:
            notes = compare(sysd, T03[sysd["name"]])
            print("   against the printed table:", "identical" if not notes else "; ".join(notes))
    json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True)
