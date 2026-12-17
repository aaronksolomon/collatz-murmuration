"""Run W: check of ONEGA1/03 Propositions C and D and of its restriction on BAIKAL1/06 Proposition 20."""
import random
import time

from coset import System
from f2 import M, deg, mul

T0 = time.time()


def F(U):
    return U ^ (U >> 1) ^ (U >> 2)


def par(U):
    return bin(U).count("1") & 1


def pow2above(d):
    p = 1
    while p <= d:
        p *= 2
    return p


def mk(S):
    def blk(s, A):
        t, e, B, u = S.cells[(s, A & 1)]
        A1 = A >> 1
        for _ in range(e):
            A1 = A1 ^ (A1 << 1) ^ (A1 << 2)
        return t, A1 ^ B
    return blk


E8 = System(11, 0, 8)
b8 = mk(E8)
# ---- 1. restriction on Proposition 20
diff = {}
n = 0
for s in range(len(E8.states)):
    for A in range(1 << 11):
        s1, A1 = b8(s, A)
        loop1 = s == 0 and A & 1 == 0
        loop2 = s1 == 0 and A1 & 1 == 0
        s2, A2 = b8(s1, A1)
        n += 1
        same = A2 == F(A)
        if same != (not (loop1 or loop2)):
            diff.setdefault(("MISMATCH", s, A & 3), 0)
            diff[("MISMATCH", s, A & 3)] += 1
        if not same:
            diff.setdefault((s, A & 1, (A >> 1) & 1, loop1, loop2), 0)
            diff[(s, A & 1, (A >> 1) & 1, loop1, loop2)] += 1
print(f"1. {n} cases; two blocks differ from L(A) in these classes (state, a, b, first block is loop, second block is loop): count")
for k in sorted(diff, key=str):
    print("   ", k, diff[k])
print("   example (1, x):", b8(1, 2), b8(*b8(1, 2)), "L(x) =", F(2))


# ---- 2, 3, 4. Proposition D
def direct(blk, U0):
    s, A, seen, n = 0, U0, set(), 0
    while True:
        if (s, A) in seen:
            return None
        seen.add((s, A))
        s, A = blk(s, A)
        n += 1
        if s == 0 and A & 1 == 0:
            return n


def kill(U0, rule):
    p, z0, U = pow2above(deg(U0)), par(U0), U0
    for i in range(1, p + 1):
        Un = F(U)
        if par(Un) == z0 and Un & 1 == 0:
            a, b = U & 1, (U >> 1) & 1
            if rule == 1 or (rule == 2 and a == 1) or (rule == 3 and (a, b) == (1, 0)):
                return i
        U = Un
    return None


KM = System(13, 1, 4)
bk = mk(KM)
print("   base kappa*m: states", len(KM.states), "root loop cell", KM.cells[(0, 0)])
rows = {1: [], 2: [], 3: []}
bad1 = bad3 = n = 0
for d in range(2, 15):
    c = {1: 0, 2: 0, 3: 0}
    for U0 in range((1 << d) + 1, 1 << (d + 1), 2):
        n += 1
        k1, k2, k3 = kill(U0, 1), kill(U0, 2), kill(U0, 3)
        d1, d3 = direct(bk, U0), direct(b8, U0)
        bad1 += d1 != (None if k1 is None else 2 * k1)
        bad3 += d3 != (None if k3 is None else 2 * k3)
        c[1] += k1 is None
        c[2] += k2 is None
        c[3] += k3 is None
        assert not (k1 is None and k2 is not None) and not (k2 is None and k3 is not None)
    for r in (1, 2, 3):
        rows[r].append(c[r])
print(f"2. item 1 (base kappa*m): {n} odd roots of degree 2..14; disagreements {bad1}")
print(f"3. item 3 (Y A^8): disagreements {bad3}")
print("4. degrees 6..14: trapped at kappa*m", rows[1][4:], "; no exit at Y A^4", rows[2][4:], "; captured at Y A^8", rows[3][4:])
print("   equal to the printed rows:", rows[1][4:] == [6, 9, 0, 0, 6, 16, 28, 56, 100], rows[2][4:] == [8, 17, 22, 10, 40, 77, 182, 284, 651], rows[3][4:] == [14, 30, 39, 78, 131, 277, 603, 1126, 2266])


# ---- 5. Proposition C
def N(A):
    return (A >> 1) ^ (A >> 2)


def Npow(A, k):
    for _ in range(k):
        A = N(A)
    return A


def checkC(A, d):
    p = pow2above(d)
    ok = True
    s, e = 0, 1
    while e < p:
        s ^= Npow(A, e)
        e *= 2
    ok &= s == A >> 1                                     # statement 1
    orb = [A]
    for _ in range(p - 1):
        orb.append(F(orb[-1]))
    ok &= F(orb[-1]) == A
    c = [u & 1 for u in orb]

    def omega(seq):
        out, sft = [0] * p, 1
        while sft < p:
            out = [out[k] ^ seq[k] ^ seq[(k + sft) % p] for k in range(p)]
            sft *= 2
        return out
    w = c
    for i in range(0, 4):
        ok &= all(((orb[k] >> i) & 1) == w[k] for k in range(p))   # statement 2
        w = omega(w)
    dl = c
    for _ in range(d):
        dl = [dl[k] ^ dl[(k + 1) % p] for k in range(p)]
    ok &= any(dl) == (deg(A) == d)
    dl = [dl[k] ^ dl[(k + 1) % p] for k in range(p)]
    ok &= not any(dl)                                     # statement 3
    nu = lambda B, j: Npow(B, j) & 1
    for j in range(0, min(d, 12) + 1):
        ok &= nu(F(A), j) == nu(A, j) ^ nu(A, j + 1)
        t, e = 0, 1
        while j + e <= d:
            t ^= nu(A, j + e)
            e *= 2
        ok &= nu(A >> 1, j) == t                          # statement 4
    ok &= F(A << 1) == (F(A) << 1) ^ (A & 1) ^ ((A >> 1) & 1)
    return ok, tuple(c)


random.seed(20261217)
bad = 0
for _ in range(2000):
    d = random.randint(2, 120)
    A = random.getrandbits(d) | (1 << d)
    bad += not checkC(A, d)[0]
print(f"5. Proposition C: 2000 random parameters of degree 2..120, failures {bad}")
bad, seqs, tri = 0, set(), True
d = 9
for A in range(1 << (d + 1)):
    ok, c = checkC(A, d) if A else (True, (0,) * 16)
    bad += not ok
    seqs.add(c)
for j in range(d + 1):
    v = [Npow(1 << i, j) & 1 for i in range(d + 1)]
    tri &= v[j] == 1 and not any(v[:j])
print(f"   all {1 << (d + 1)} parameters of degree <= 9 in V_9: failures {bad}; distinct sequences {len(seqs)}; nu unitriangular {tri}")
print(f"total {time.time() - T0:.0f} s")
