"""ONEGA1 run V5: small printed tables of BAIKAL1/03 section 5, BAIKAL1/01 section 5,
TAHOE1/02 section 5.4."""
import sys
from fractions import Fraction

from gf2 import M, at_one, mul, parse_tex_poly as P

TABLE = {  # (S, a) -> (S', e, B, u)
    (0, 0): (0, 1, 0, 4), (0, 1): (1, 1, 2, 3), (1, 0): (0, 0, 0, 1), (1, 1): (2, 0, 0, 2),
    (2, 0): (1, 1, 1, 2), (2, 1): (3, 1, 2, 2), (3, 0): (4, 0, 0, 2), (3, 1): (0, 0, 0, 1),
    (4, 0): (3, 1, 0, 2), (4, 1): (5, 0, 0, 1), (5, 0): (2, 1, 1, 3), (5, 1): (0, 1, 2, 2),
}
EPS = [1, 1, 0, 0, 0, 1]
ok = True


def check(c, what):
    global ok
    if not c:
        ok = False
        print("FAIL:", what)


def block(S, A):
    S2, e, B, _ = TABLE[(S, A & 1)]
    return S2, (mul(M, A >> 1) if e else A >> 1) ^ B


def ret(A):
    S, Q, k = *block(0, A), 1
    while S:
        S, Q = block(S, Q)
        k += 1
    return Q, k


# (1) BAIKAL1/03 section 5
for A, Q, k in [("x^3+1", "x^3+x^2+x+1", 2), ("x^3+x^2+x+1", "x^3+x^2", 4),
                ("x^3+x^2+1", "x^3", 2), ("x^3+x+1", "x^3+x+1", 8)]:
    check(ret(P(A)) == (P(Q), k), f"R({A})")
print("(1) BAIKAL1/03 section 5: the four first returns at degree 3 are as printed")

# (2) stationary law
half = Fraction(1, 2)
pi = [Fraction(n, 40) for n in (16, 11, 6, 4, 2, 1)]
nxt = [Fraction(0)] * 6
for (S, a), (S2, e, B, u) in TABLE.items():
    nxt[S2] += pi[S] * half
check(nxt == pi and sum(pi) == 1, "stationary law")
gain = pi[0] * half
odd = sum(pi[S] * half * u for (S, a), (S2, e, B, u) in TABLE.items())
check(gain == Fraction(1, 5) and odd == Fraction(12, 5), "gain 1/5, odd steps 12/5")
print("(2) BAIKAL1/01 section 5: stationary law (16,11,6,4,2,1)/40, gain", gain, "per block, odd steps", odd, "per block")

# (3) TAHOE1/02 section 5.4
cyc = [(0, "x^3+x+1"), (1, "x^4+x^3+1"), (2, "x^3+x^2"), (1, "x^4+x+1"), (2, "x^3+1"),
       (3, "x^4+x^3+x^2+x"), (4, "x^3+x^2+x+1"), (5, "x^2+x+1"), (0, "x^3+x+1")]
for (S, A), (S2, A2) in zip(cyc, cyc[1:]):
    check(block(S, P(A)) == (S2, P(A2)), f"cycle step from (S_{S},{A})")
    check(at_one(P(A)) == EPS[S], "native")
native = {name: at_one(P(A)) == EPS[S] for name, S, A in [
    ("row 8, first", 2, "1"), ("row 8, second", 0, "x+1"), ("row 16", 0, "x^3+x+1"),
    ("row 32", 0, "x^6+x^3+1"), ("row 64", 0, "x^{10}+x^5+x^3+1")]}
print("(3) TAHOE1/02 section 5.4: the eight-block return is as printed and native; control cycles native:", native)
check(native == {"row 8, first": False, "row 8, second": False, "row 16": True, "row 32": True, "row 64": False},
      "which controls are native")
print("ALL OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
