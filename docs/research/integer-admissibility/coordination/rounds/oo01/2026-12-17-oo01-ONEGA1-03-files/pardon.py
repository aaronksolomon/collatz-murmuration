"""ONEGA1/03 run P: the base x^3+x+1 against the base kappa*m on the same parameter.

Usage: python3 pardon.py SYSTEMS_JSON

Both bases move an odd root parameter U by F and carry the flag z_i = U_i(1) + U_0(1).
Base kappa*m (BAIKAL1/03 Lemma 14, TAHOE1/03 Prop. 12): the root loop is taken at the first
i >= 1 with z_i = 0 and a_i = 0. Base x^3+x+1 (TAHOE1/04 Cor. 2): an exit occurs at the first
i >= 1 with z_i = 0, a_i = 0 and a_(i-1) = 1. Checked here against both transducers.
"""
import json
import sys

from poly import deg, mod, mul

M = 0b111
FAIL = []


def check(c, what):
    if not c:
        FAIL.append(what)
        if len(FAIL) < 20:
            print("FAIL:", what)


systems = json.load(open(sys.argv[1]))


def cells_of(name):
    out = {}
    for key, (s2, e, B, u) in systems[name]["cells"].items():
        s, a = map(int, key.split(","))
        out[(s, a)] = (s2, e, B)
    return out


C11, C35 = cells_of("m11"), cells_of("m35")


def F(A):
    return A ^ (A >> 1) ^ (A >> 2)


def at1(p):
    return bin(p).count("1") & 1


def qof(d):
    q = 1
    while q <= d:
        q *= 2
    return q


def fate(cells, U, losing=None):
    """'loop', 'drop' or 'captured' for the root pair (0, U): what happens first."""
    s, A, seen = 0, U, set()
    while True:
        if (s, A & 1) == (0, 0):
            return "loop"
        if losing and (s, A & 1) == losing:
            return "drop"
        if (s, A) in seen:
            return "captured"
        seen.add((s, A))
        s2, e, B = cells[(s, A & 1)]
        A = (mul(M, A >> 1) if e else A >> 1) ^ B
        s = s2


print("d | odd roots | trapped at kappa*m | no exit at x^3+x+1 | of these: pardoned at least once |"
      " odd multiples of m: trapped at kappa*m, no exit at x^3+x+1")
for d in range(2, 16):
    n = t35 = c11 = pard = e35 = e11 = 0
    for U in range((1 << d) | 1, 1 << (d + 1), 2):
        p = qof(d)
        seq = [U]
        for _ in range(p):
            seq.append(F(seq[-1]))
        kills = [i for i in range(1, p + 1) if (at1(seq[i]) ^ at1(U)) == 0 and seq[i] & 1 == 0]
        unpardoned = [i for i in kills if seq[i - 1] & 1 == 1]
        f35, f11 = fate(C35, U), fate(C11, U, (6, 0))
        check((f35 == "captured") == (not kills), f"kappa*m at {U}")
        check((f11 == "captured") == (not unpardoned), f"x^3+x+1 at {U}")
        n += 1
        t35 += not kills
        c11 += not unpardoned
        pard += (not unpardoned) and bool(kills)
        if mod(U, M) == 0:
            e35 += not kills
            e11 += not unpardoned
    print(d, "|", n, "|", t35, "|", c11, "|", pard, "|", e35, e11)
print("FAILURES:", len(FAIL))
sys.exit(1 if FAIL else 0)
