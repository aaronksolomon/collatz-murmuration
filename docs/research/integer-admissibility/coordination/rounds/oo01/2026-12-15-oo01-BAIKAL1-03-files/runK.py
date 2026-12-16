"""Run K: reproduce the finite certificates of TAHOE1/03 section 3 (tables typed from its text)."""
import sys

sys.path.insert(0, "../2026-12-14-oo01-BAIKAL1-01-files")
from f2 import M, deg, mul, power, show, step_h, to_h  # noqa: E402


def frob(a: int, q: int) -> int:
    r = 0
    i = 0
    while a >> i:
        if (a >> i) & 1:
            r |= 1 << (q * i)
        i += 1
    return r


# base: (q, K, [(j, beta)], cells[state][digit] = (s, e, B, u))
TABLES = {
    7: (4, 1, [(1, 0), (3, 7), (2, 7), (0, 6)],
        [[(0, 1, 0, 4), (1, 0, 0, 2)], [(0, 1, 1, 2), (2, 1, 2, 3)], [(3, 1, 1, 2), (3, 1, 3, 2)], [(0, 0, 0, 1), (2, 0, 0, 2)]]),
    107: (4, 1, [(3, 0), (1, 2), (3, 2), (0, 2), (2, 2)],
          [[(0, 1, 0, 4), (1, 1, 3, 2)], [(2, 0, 0, 2), (0, 0, 0, 2)], [(1, 1, 0, 2), (3, 1, 2, 1)], [(4, 0, 0, 2), (0, 0, 0, 3)], [(3, 1, 0, 2), (3, 1, 2, 2)]]),
    403: (16, 31, [(2, 0), (13, 22617), (5, 137), (13, 137), (14, 100758)],
          [[(0, 1, 0, 16), (1, 0, 0, 11)], [(0, 1, 1, 5), (2, 1, 2, 8)], [(3, 0, 0, 8), (4, 0, 0, 9)], [(2, 1, 0, 8), (0, 1, 3, 5)], [(2, 1, 1, 7), (0, 1, 2, 4)]]),
}
bad = n = 0
for base, (q, K, st, cells) in TABLES.items():
    assert mul(K, power(M, st[0][0])) == base
    for s, (j, beta) in enumerate(st):
        for a in (0, 1):
            c = beta ^ (mul(K, power(M, j)) if a else 0)
            u = 0
            for _ in range(q):
                c, p = step_h(c)
                u += p
            s2, e, B, u2 = cells[s][a]
            j2, beta2 = st[s2]
            n += 1
            if not (u == u2 and c == (beta2 ^ mul(mul(K, power(M, j2)), frob(B, q))) and j + u == j2 + q * e):
                bad += 1
                print("cell fails", base, s, a)
print("(1) cells checked:", n, "failures:", bad)


def L(A: int) -> int:
    return A ^ (A >> 1) ^ (A >> 2)


def par(A: int) -> int:
    return bin(A).count("1") & 1


bad = n = 0
for base, (q, K, st, cells) in TABLES.items():
    def G(s, A, cells=cells):
        s2, e, B, u = cells[s][A & 1]
        return s2, mul(power(M, e), A >> 1) ^ B
    # even-time states: those reachable from the root in an even number of blocks
    even = {0}
    grew = True
    while grew:
        grew = False
        for s in list(even):
            for a in (0, 1):
                if s == 0 and a == 0:
                    continue
                s1 = cells[s][a][0]
                for a1 in (0, 1):
                    s2 = cells[s1][a1][0]
                    if s2 not in even:
                        even.add(s2)
                        grew = True
    for s in sorted(even):
        for A in range(1, 1 << 11):
            if s == 0 and A & 1 == 0:
                s1, A1 = G(s, A)
                n += 1
                if not (s1 == 0 and mul(A1, 2) == mul(M, A)):
                    bad += 1
                continue
            s2, A2 = G(*G(s, A))
            n += 1
            z, z2 = int(s != 0), int(s2 != 0)
            if A2 != L(A) or z2 != z ^ ((A >> 1) & 1) or s2 not in even:
                bad += 1
    print("    base", base, "even-time states", sorted(even))
print("(2) paired checks:", n, "failures:", bad)

ENT = [(0x47, 3, 560, 35, False, 0b10), (0x5785, 7, 143360, 35, False, 0b1000), (0x4155, 2, 263424, 35, True, 0b10),
       (0x155, 2, 5376, 7, True, 0b10), (0x1041, 10, 1328384, 107, True, 0b10), (0x129, 92, 26411008, 403, False, 0b10)]
QB = {35: 4, 7: 4, 107: 4, 403: 16}
bad = 0
for f, i, val, base, sq, A in ENT:
    h = to_h(f)
    for _ in range(i):
        h, _ = step_h(h)
    w = mul(base, frob(A, QB[base]))
    if sq:
        w = frob(w, 2)
    if not (h == val == w):
        bad += 1
        print("entrance fails", hex(f))
print("(3) entrances checked:", len(ENT), "failures:", bad)
