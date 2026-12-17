"""ONEGA1/03 run L: residual languages of the captured set, read from either end.

Usage: python3 residuals.py > residuals.txt

For a set S of binary words of one length n, the minimal deterministic automaton that accepts
exactly S has one state for each distinct nonempty residual {u : wu in S}, w a prefix, plus a
sink. Its size is reported for
  S11(d): the digit words of the captured entries of degree d at the base x^3+x+1 (reduced model),
  S35(d): the digit words of the trapped odd parameters of degree d at the base kappa*m, which
          BAIKAL1/03 Theorem 16 describes by linear forms (control: a set known to be "linear"),
  random: a random set of the same size drawn from the same ambient set (control: no structure).
Words are read low digit first and high digit first.
"""
import random


def mulm(a):
    return a ^ (a << 1) ^ (a << 2)


def F(a):
    return a ^ (a >> 1) ^ (a >> 2)


def qof(d):
    q = 1
    while q <= d:
        q *= 2
    return q


def captured11(A):
    z, s, lim = 0, 0, 4 * qof(A.bit_length() - 1) + 4
    while True:
        a0, a1, a2 = A & 1, A >> 1 & 1, A >> 2 & 1
        if z == 0:
            if not a0:
                return False
            z = 2 if a1 else 0
        elif z == 5:
            z = (2 if a1 else 0) if a0 else (2 if a1 else 5)
        elif z == 2:
            if not a0:
                z = 5 if a1 else 2
            elif not a1:
                z = 2
            elif not a2:
                A = mulm(A >> 3) ^ 1
                z, s, lim = 0, 0, 4 * qof(A.bit_length() - 1) + 4
                continue
            else:
                z = 9
        else:
            z = 2 if a1 else 0
        A = F(A)
        s += 1
        if s > lim:
            return True


def trapped35(Q):
    """Odd parameter at S_0 of the base kappa*m: flag z' = z + b, killed at z = 0 on an even parameter."""
    z, A = 0, Q
    for _ in range(2 * qof(Q.bit_length() - 1) + 2):
        if z == 0 and A & 1 == 0:
            return False
        z ^= A >> 1 & 1
        A = F(A)
    return True


def dfa_size(words, n, msb):
    """Number of distinct nonempty residuals over all prefix lengths, and the largest layer."""
    if msb:
        words = [int(format(w, f"0{n}b")[::-1], 2) for w in words]
    total, layer_max, live_total = 0, 0, 0
    for k in range(n + 1):
        groups = {}
        mask = (1 << k) - 1
        for w in words:
            groups.setdefault(w & mask, []).append(w >> k)
        res = {frozenset(v) for v in groups.values()}
        total += len(res)
        live_total += len(groups)
        layer_max = max(layer_max, len(res))
    return total, layer_max, live_total


random.seed(20261217)
print("set d size | low digit first: automaton states, largest layer, live prefixes | high digit first: the same |"
      " random control, mean of 5: states low-first, states high-first")
rows = []
for d in list(range(8, 16)) + [18, 20, 22]:
    lo = 1 << (d - 2)
    S = [mulm(C) for C in range(lo | 1, 2 * lo, 2) if captured11(mulm(C))]
    ctrl = [0, 0]
    for _ in range(5):
        R = [mulm(C) for C in random.sample(range(lo | 1, 2 * lo, 2), len(S))]
        ctrl[0] += dfa_size(R, d + 1, False)[0] / 5
        ctrl[1] += dfa_size(R, d + 1, True)[0] / 5
    a, b = dfa_size(S, d + 1, False), dfa_size(S, d + 1, True)
    print("S11", d, len(S), "|", *a, "|", *b, "|", round(ctrl[0], 1), round(ctrl[1], 1))
for d in range(10, 16):
    S = [Q for Q in range((1 << d) | 1, 1 << (d + 1), 2) if trapped35(Q)]
    if not S:
        print("S35", d, 0)
        continue
    ctrl = [0, 0]
    for _ in range(5):
        R = random.sample(range((1 << d) | 1, 1 << (d + 1), 2), len(S))
        ctrl[0] += dfa_size(R, d + 1, False)[0] / 5
        ctrl[1] += dfa_size(R, d + 1, True)[0] / 5
    a, b = dfa_size(S, d + 1, False), dfa_size(S, d + 1, True)
    print("S35", d, len(S), "|", *a, "|", *b, "|", round(ctrl[0], 1), round(ctrl[1], 1))
