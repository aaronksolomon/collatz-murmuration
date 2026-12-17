"""Run T: capture in the system (11, 0, 8) decided by the linear clock L and a three-state reader."""
from collections import Counter

from coset import System
from f2 import M, divmod2

# reader on the section {0, 2, 5}; input = (a, b) = two lowest coefficients; None = root loop
def reader(z, a, b):
    if z == 0:
        return None if a == 0 else (2 if b else 0)
    if z == 2:
        return 5 if b else 2
    return 2 if b else (0 if a else 5)   # z == 5


def L(A):
    return A ^ (A >> 1) ^ (A >> 2)


def q_of(d):
    q = 1
    while q <= d:
        q *= 2
    return q


def captured(A):
    """Odd A at the root. True if never back at the root with an even parameter."""
    z, lim = 0, 3 * q_of(A.bit_length() - 1) + 3
    for _ in range(lim):
        z = reader(z, A & 1, (A >> 1) & 1)
        if z is None:
            return False
        A = L(A)
    return True


S = System(11, 0, 8)


def captured_direct(A):
    s, seen = 0, set()
    while True:
        if (s, A) in seen:
            return True
        seen.add((s, A))
        s, A = S.step(s, A)
        if s == 0 and A & 1 == 0:
            return False


bad = n = 0
for d in range(2, 13):
    for A in range((1 << d) | 1, 2 << d, 2):
        n += 1
        bad += captured(A) != captured_direct(A)
print("(1) verdicts compared:", n, "disagreements:", bad)
print("(2) d | odd captured | odd entries | odd entries captured")
for d in range(2, 19):
    c = ce = e = 0
    for A in range((1 << d) | 1, 2 << d, 2):
        cap = captured(A)
        c += cap
        if divmod2(A, M)[1] == 0:
            e += 1
            ce += cap
    print("   ", d, c, e, ce)
print("(3) long fate of odd entries, by starting degree: outcome counts; loops survived by the captured ones")
for d in range(6, 11):
    out, loops = Counter(), Counter()
    for C in range(1 << (d - 2), 1 << (d - 1)):
        A = (C << 2) ^ (C << 1) ^ C
        if A & 1 == 0:
            continue
        k = 0
        while True:
            if A.bit_length() - 1 >= 60:
                out["degree 60"] += 1
                break
            if A & 1 == 0:
                A = (A >> 1) ^ A ^ (A << 1)   # root loop: m*A/x
                k += 1
                continue
            # odd at the root: run reader to the next even root or capture
            z, lim, cap = 0, 3 * q_of(A.bit_length() - 1) + 3, True
            for _ in range(lim):
                z = reader(z, A & 1, (A >> 1) & 1)
                if z is None:
                    cap = False
                    break
                A = L(A)
            if cap:
                out["captured"] += 1
                loops[k] += 1
                break
    print("   ", d, dict(out), "loops before capture: max", max(loops) if loops else None, "mean %.2f" % (sum(k * v for k, v in loops.items()) / max(1, sum(loops.values()))))
