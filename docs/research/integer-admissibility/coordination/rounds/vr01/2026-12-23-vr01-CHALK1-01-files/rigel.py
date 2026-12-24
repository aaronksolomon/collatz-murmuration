"""Item 10, CY01 digest s.3: RIGEL1/03 Proposition 3 (8) and Proposition 1, from the statements. CHALK1, VR01."""
from collections import Counter
from level import block, chain


def q(x: int) -> int:
    d = []
    while x: d.append(x % 3); x //= 3
    d.reverse()
    pre, s = d[0], 0
    for t in d[1:]:
        s += t == 2 and pre % 2 == 0
        pre = 3 * pre + t
    return s % 2


def t_map(x: int, c: int = 1) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + c) // 2


print("Q(20),Q(6),Q(10),Q(3) =", q(20), q(6), q(10), q(3))
for c in (1, -1, 5):
    bad, tot = [], 0
    for x0 in range(1, 200000 if c == 1 else 2000):
        x1 = t_map(x0, c); x2 = t_map(x1, c)
        tot += 1
        if x1 > 0 and x2 > 0 and x1 % 2 != q(4 * x2) ^ q(x0): bad.append(x0)
    print(f"3x{c:+d}: identity (8) at i=1, starts tested {tot}, failures {len(bad)}, first {bad[:5]}")
print("3x-1, 3x+5 at x=3: Q(3x-1), Q(3x+5), Q(3) =", q(8), q(14), q(3))
starts, pred, res = 0, 0, Counter()
for l in range(4, 17):
    n = 1 << (l - 1)
    for x in range(n, 2 * n):
        w, y = chain(x, n, 3, 1)
        if w < 1: continue
        starts += 1
        z = t_map(y); b = 1 << (z.bit_length() - 1)
        assert b != n
        for e in (1, 2):
            p, r = divmod((z << e) - 1, 3)
            pred += r == 0 and b <= p < 2 * b and block(p, b, 3, 1) == z
        res["lower" if 2 * z < 3 * b else "upper", z % 3] += 1
print("Proposition 1: starts with a success", starts, "entries with a native predecessor", pred, "residues", dict(res))
