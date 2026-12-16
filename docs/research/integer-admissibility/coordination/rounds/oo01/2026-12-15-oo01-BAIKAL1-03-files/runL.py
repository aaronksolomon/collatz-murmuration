"""Run L: reproduce TAHOE1/03 Proposition 17 (capture of a marked entry at base Y = x^3+x+1)."""
import sys

sys.path.insert(0, "../2026-12-14-oo01-BAIKAL1-01-files")
from f2 import M, deg, divmod2, fourth, mul, power, step_h  # noqa: E402

K, q = 11, 4
ST = [(0, 0), (2, 11), (1, 14), (3, 14), (2, 10), (1, 12), (3, 61), (0, 38)]
CELLS = [[(0, 1, 0, 4), (1, 0, 0, 2)], [(0, 1, 1, 2), (2, 1, 2, 3)], [(3, 0, 0, 2), (4, 0, 0, 1)], [(2, 1, 0, 2), (5, 1, 3, 2)],
         [(2, 1, 1, 3), (6, 0, 0, 1)], [(7, 1, 1, 3), (1, 0, 0, 1)], [(0, 1, 1, 1), (1, 1, 2, 3)], [(2, 0, 0, 1), (5, 0, 0, 1)]]
bad = 0
for s, (j, beta) in enumerate(ST):
    for a in (0, 1):
        c = beta ^ (mul(K, power(M, j)) if a else 0)
        u = 0
        for _ in range(q):
            c, p = step_h(c)
            u += p
        s2, e, B, u2 = CELLS[s][a]
        j2, beta2 = ST[s2]
        if not (u == u2 and c == (beta2 ^ mul(mul(K, power(M, j2)), fourth(B))) and j + u == j2 + q * e):
            bad += 1
            print("cell fails", s, a)
print("(1) cells checked: 16 failures:", bad)


def root(A: int) -> int:
    return mul(K, fourth(A))


def it(h: int, n: int) -> int:
    for _ in range(n):
        h, _ = step_h(h)
    return h


h38, h121, h91 = root(38), root(121), root(91)
print("(2) H^4(38) = 121:", it(h38, 4) == h121, "| H^8(121) = 91:", it(h121, 8) == h91)
h, n, seen121 = h91, 0, False
while True:
    h, _ = step_h(h)
    n += 1
    seen121 |= h == h121
    if h == h91:
        break
print("    least return of 91 under H:", n, "steps | 121 on the cycle:", seen121)
T2 = 0b101
print("    native (h = 1 mod t^2):", [divmod2(x, T2)[1] == 1 for x in (h38, h121, h91)])
print("(3) degrees of 38, 121, 91:", deg(38), deg(121), deg(91), "| 121 mod m:", divmod2(121, M)[1], "| 91 mod m:", divmod2(91, M)[1])
arr = sorted({(s, a, CELLS[s][a][2]) for s in range(8) for a in (0, 1) if CELLS[s][a][0] == 0 and not (s == 0 and a == 0)})
print("    non-loop arrivals at the root (state, digit, B):", arr, "| each has e=1:", all(CELLS[s][a][1] == 1 for s, a, _ in arr))
