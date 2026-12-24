"""XP-C2: the conjectured slow class over F_2 as a closure (COMET1/01 Section 4)."""
from census import monics, is_additive_plus_const, is_clock, ppow, pstr

q = 2


def compose(A, B):
    r = ()
    for c in reversed(A):
        r = tuple(_add(_mul(r, B), (c,)))
    return r


def _mul(a, b):
    from census import pmul
    return pmul(a, b, q)


def _add(a, b):
    from census import padd
    return padd(a, b, q)


def closure(maxD):
    S = set()
    for D in range(2, maxD + 1):
        for h in monics(q, D):
            if is_additive_plus_const(h, q) and not is_clock((0, 1), h, q):
                S.add(h)
    r = 1
    while 2 ** r <= maxD:
        D = 2 ** r
        S.add(_mul((0, 1), ppow((1, 1), D - 1, q)))
        S.add(_mul(ppow((0, 1), D - 1, q), (1, 1)))
        r += 1
    additive = [h for D in range(2, maxD + 1) for h in monics(q, D) if is_additive_plus_const(h, q) and h[0] == 0]
    changed = True
    while changed:
        changed = False
        for u in list(S):
            du = len(u) - 1
            new = [ppow(u, e, q) for e in range(2, maxD // du + 1)]
            new += [compose(u, tuple([0] * d + [1])) for d in range(2, maxD // du + 1)]
            new += [compose(u, B) for B in additive if du * (len(B) - 1) <= maxD]
            for v in new:
                if v not in S:
                    S.add(v)
                    changed = True
    return S


if __name__ == "__main__":
    S = closure(10)
    for D in range(2, 11):
        print(D, len([h for h in S if len(h) - 1 == D]), sorted(pstr(h) for h in S if len(h) - 1 == D))
