"""Run S: the eighth-power systems at the base Y = x^3+x+1."""
from collections import Counter

from coset import System
from f2 import M, deg, divmod2, mul, show


def L(A):
    return A ^ (A >> 1) ^ (A >> 2)


def fate(S, A, cap=100000):
    """Follow (root, A) with A odd or an entry; return ('loop', n) at the first even root after the start, or ('captured', n)."""
    s, seen, n = 0, set(), 0
    while True:
        if (s, A) in seen:
            return "captured", n
        seen.add((s, A))
        if n > 0 and s == 0 and A & 1 == 0:
            return "loop", n
        s, A = S.step(s, A)
        n += 1
        if n > cap:
            return "undecided", n


for sysid in ((11, 0, 8), (11, 4, 8)):
    S = System(*sysid)
    phi = S.potential(1)
    slack = {k: (2 * v[1] - 1) - (phi[v[0]] - phi[k[0]]) for k, v in S.cells.items()}
    print("==", sysid, "states", len(S.states), "phi", phi, "edges with slack:", {k: v for k, v in slack.items() if v})
    # (2) two-block maps
    consts = Counter()
    bad = 0
    for s in range(len(S.states)):
        for A in range(1, 1 << 11):
            if s == 0 and A & 1 == 0:
                continue
            s1, A1 = S.step(s, A)
            if s1 == 0 and A1 & 1 == 0:
                continue
            s2, A2 = S.step(s1, A1)
            c = A2 ^ L(A)
            g = (2 * S.cells[(s, A & 1)][1] - 1) + (2 * S.cells[(s1, A1 & 1)][1] - 1)
            if g != 0:
                consts[(s, "gain", g)] += 1
            elif deg(c) > 1:
                bad += 1
            else:
                consts[(s, A & 3, s2, show(c))] += 1
    print("  two-block maps not of the form L(A)+const (deg const <= 1), among neutral pairs:", bad)
    by_state = {}
    for k, v in consts.items():
        by_state.setdefault(k[0], []).append(k[1:])
    for s in sorted(by_state):
        print("   state", s, sorted(by_state[s], key=str))
    # (3), (4)
    for d in range(2, 15):
        ent = [mul(M, C) for C in range(1 << (d - 2), 1 << (d - 1))]
        res = Counter()
        longest = 0
        for A in ent:
            if A & 1 == 0:
                continue
            r, n = fate(S, A)
            res[r] += 1
            if r == "loop":
                longest = max(longest, n)
        odd = Counter()
        for A in range((1 << d) | 1, 2 << d, 2):
            odd[fate(S, A)[0]] += 1
        print(f"  d={d}: odd entries {dict(res)} longest release {longest} blocks | all odd parameters {dict(odd)}")
