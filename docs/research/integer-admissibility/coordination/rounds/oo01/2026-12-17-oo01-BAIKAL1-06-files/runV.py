"""Run V: independent check of TAHOE1/04 sections 1, 2, 4, 5, 6 against my own closure."""
import re
import time
from collections import deque

from coset import System, frob, normal_form
from f2 import M, deg, divmod2, mul, power, step_h, to_h

T0 = time.time()
S = System(11, 0, 4)
TAB = S.cells
X, T = 2, 3


def blk(s: int, A: int) -> tuple[int, int]:
    t, e, B, u = TAB[(s, A & 1)]
    A1 = A >> 1
    if e:
        A1 = A1 ^ (A1 << 1) ^ (A1 << 2)
    return t, A1 ^ B


def F(U: int) -> int:
    return U ^ (U >> 1) ^ (U >> 2)


def par(U: int) -> int:
    return bin(U).count("1") & 1


def coord(s: int, A: int) -> int:
    return mul(M, A) ^ X if s == 6 else A


def pow2above(d: int) -> int:
    p = 1
    while p <= d:
        p *= 2
    return p


CELL = {0: {(0, 0): "R", (1, 0): 0, (0, 1): "R", (1, 1): 2},
        5: {(0, 0): 5, (1, 0): 0, (0, 1): 2, (1, 1): 2},
        6: {(0, 0): "L", (1, 0): 0, (0, 1): "L", (1, 1): 2},
        2: {(0, 0): 2, (1, 0): 2, (0, 1): 5, (1, 1): 6}}

# ---- 1. Lemma 1
bad = n = 0
for s in (0, 2, 5, 6):
    for A in range(1 << 13):
        U = coord(s, A)
        c = CELL[s][(U & 1, (U >> 1) & 1)]
        n += 1
        if c == "R":
            ok = blk(s, A) == (0, mul(M, U) >> 1)
        elif c == "L":
            ok = blk(s, A) == (0, U >> 1)
        else:
            s2, A2 = blk(*blk(s, A))
            ok = s2 == c and coord(s2, A2) == F(U)
        bad += not ok
print(f"1. Lemma 1: {n} cells checked, {bad} failures")


# ---- 2. Corollary 2
def direct(A: int):
    """Direct run from the root. Returns ('released'|'captured', first exit (blocks, kind) or None)."""
    if A & 1 == 0:
        return "released", None
    s, seen, n, first = 0, set(), 0, None
    while True:
        if (s, A) in seen:
            return "captured", first
        seen.add((s, A))
        if s == 6 and A & 1 == 0 and first is None:
            first = (n, "L")
        s, A = blk(s, A)
        n += 1
        if s == 0 and A & 1 == 0:
            if first is None:
                first = (n, "R")
            return "released", first


def first_exit(U0: int):
    p, z0 = pow2above(deg(U0)), par(U0)
    U = U0
    for i in range(1, p + 1):
        Un = F(U)
        if U & 1 and par(Un) == z0 and Un & 1 == 0:
            return i, ("L" if (U >> 1) & 1 else "R"), Un
        U = Un
    return None


def by_corollary(A: int):
    first, U = None, A
    while True:
        if U & 1 == 0:
            return "released", first
        ex = first_exit(U)
        if ex is None:
            return "captured", first
        i, kind, Un = ex
        if first is None:
            first = (2 * i, kind)
        if kind == "R":
            return "released", first
        U = Un >> 1


bad_v = bad_e = n = 0
caps = {}
for d in range(0, 15):
    cap = 0
    for A in range(1 << d, 1 << (d + 1)):
        if A & 1 == 0:
            continue
        n += 1
        v1, e1 = direct(A)
        v2, e2 = by_corollary(A)
        bad_v += v1 != v2
        bad_e += e1 != e2
        cap += v1 == "captured"
    caps[d] = cap
print(f"2. Corollary 2: {n} odd roots of degree <= 14; verdict disagreements {bad_v}; first-exit disagreements {bad_e}")
print("   captured odd roots by degree 0..14:", [caps[d] for d in range(15)])


# ---- 3. Theorem 8
def consistent(A: int, d: int) -> bool:
    p = pow2above(d)
    FA = [A]
    for _ in range(p - 1):
        FA.append(F(FA[-1]))
    st = (0, 2, 5, 6)

    def var(k, i, s, which):  # which 0: y, 1: w0, 2: w1 ; bit 0 is the constant
        return 1 << (1 + 3 * ((k * p + i) * 4 + st.index(s)) + which)

    def D(k, i, s, e, f):
        c = CELL[s][(e, f)]
        if c == "R":
            return 0
        if c == "L":
            return var(k + 1, i, 0, 0) if k < d else 0
        return var(k, (i + 1) % p, c, 0)

    rows = [var(0, 0, 0, 0) ^ 1]
    for k in range(d + 1):
        for i in range(p):
            a, b = (FA[i] >> k) & 1, (FA[i] >> (k + 1)) & 1
            for s in st:
                for e in (0, 1):
                    rows.append(var(k, i, s, 1 + e) ^ (D(k, i, s, e, 1) if b else D(k, i, s, e, 0)))
                rows.append(var(k, i, s, 0) ^ var(k, i, s, 1 + a))
    assert len(rows) == 12 * (d + 1) * p + 1
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h == 0:
                return False
            if h in piv:
                r ^= piv[h]
            else:
                piv[h] = r
                break
    return True


for d in (5, 8):
    bad = n = 0
    for A in range(1, 1 << (d + 1)):
        n += 1
        bad += consistent(A, d) != (direct(A)[0] == "captured")
    print(f"3. Theorem 8, d = {d}: {12 * (d + 1) * pow2above(d)} unknowns; {n} roots; disagreements {bad}   [{time.time() - T0:.0f} s]")


# ---- 4. Lemma 5
def J(V: int) -> int:
    return frob(V, 2) ^ (frob(V >> 1, 2) << 1)


bad = n = ent = 0
for V in range(1, 1 << 11, 2):
    U = J(V)
    n += 1
    v, e = direct(U)
    is_entry = divmod2(U, M)[1] == 0
    pred = divmod2(V >> 1, M)[1] == 1
    ent += is_entry
    bad += not (U & 1 and par(U) == 1 and v == "captured" and e is None and is_entry == pred)
print(f"4. Lemma 5: {n} odd V of degree <= 10 ({ent} entries); failures {bad}")


# ---- 5. Proposition 7
def first_return(A: int):
    s, seen, n = 0, set(), 0
    while True:
        if (s, A) in seen:
            return None
        seen.add((s, A))
        s, A = blk(s, A)
        n += 1
        if s == 0:
            return n, A


bad = n = 0
for d in range(6, 23, 2):
    e = d // 2 - 1
    for W in range(1 << e, 1 << (e + 1), 2):
        if divmod2(W, M)[1] != 1:
            continue
        n += 1
        U = 1 ^ mul(mul(X, T), frob(W, 2))
        U2 = U ^ mul(4, mul(M, T))
        ok = all(deg(u) == d and u & 1 and par(u) == 1 and divmod2(u, M)[1] == 0 for u in (U, U2))
        ok = ok and direct(U)[0] == "captured"
        fr = first_return(U2)
        ok = ok and fr is not None and fr[1] & 1 == 0
        bad += not ok
print(f"5. Proposition 7: {n} pairs, even degrees 6..22; failures {bad}   [{time.time() - T0:.0f} s]")

# ---- 6. Proposition 6
for r in range(1, 5):
    word = [(0, 1), (1, 1)] * r + [(1, 0)]
    V = None
    for cand in range(1 << (2 * (2 * r + 1))):
        U, good = cand, True
        for pr in word:
            if (U & 1, (U >> 1) & 1) != pr:
                good = False
                break
            U = F(U)
        if good:
            V = cand
            break
    starts, U = [], V
    for j in range(2 * r):
        if j % 2 == 1:
            starts.append(J(U))
        U = F(U)
    rets = [first_return(a) for a in starts]
    ok = all(a & 1 and par(a) == 1 and divmod2(a, M)[1] == 0 and deg(a) <= 8 * r + 2 for a in starts)
    ok = ok and all(x is not None for x in rets) and len({x[1] for x in rets}) == 1 and len({x[0] for x in rets}) == r
    ok = ok and len(set(starts)) == r and direct(rets[0][1])[0] == "captured"
    print(f"6. Proposition 6, r = {r}: V = {V}; starts {starts}; (blocks, target) {rets}; ok {ok}")

# ---- 7. Theorem 4
fib = {}
undefined = 0
for A in range(1, 1 << 13, 2):
    fr = first_return(A)
    if fr is None:
        undefined += 1
    else:
        fib.setdefault(fr[1], set()).add((A, fr[0]))


def lists(B: int):
    out, nostop = set(), 0
    if divmod2(B, M)[1] != 1:
        return out, 0
    for ell in (0, 1):
        W0 = B << ell
        p = pow2above(deg(W0))
        orb = [W0]
        for _ in range(p - 1):
            orb.append(F(orb[-1]))
        zb = par(B)
        stopped = False
        for i in range(-1, -p - 1, -1):
            Ui, Um = orb[i % p], orb[(i - 1) % p]
            z = par(Ui) ^ zb
            if z == 0 and Ui & 1:
                out.add((Ui, -2 * i + ell))
            if z == 0 and Um & 1 and ((Um >> 1) & 1 == 0 or Ui & 1 == 0):
                stopped = True
                break
        nostop += not stopped
    return out, nostop


bad = n = nostop = 0
big = (0, 0)
examples = []
for B in range(0, 1 << 12):
    n += 1
    got, ns = lists(B)
    nostop += ns
    want = fib.get(B, set())
    if got != want:
        bad += 1
        if len(examples) < 5:
            examples.append((B, sorted(got), sorted(want)))
    if len(want) > big[0]:
        big = (len(want), B)
print(f"7. Theorem 4: {n} targets of degree <= 11; odd roots of degree <= 12 with no return: {undefined}; fibre disagreements {bad}; lists that reached -p without the stop: {nostop}")
print(f"   largest fibre {big[0]} at target {big[1]}; fibre of 91: {sorted(fib.get(91, set()))}")
for ex in examples:
    print("   disagreement:", ex)

# ---- 8. Proposition 3
K, Q = 6397, 64
h = to_h(0x4F65)
h718 = h1614 = None
for stp in range(1, 1615):
    h, _ = step_h(h)
    if stp == 718:
        h718 = h
h1614 = h
print("8. entrance at step 718:", h718 == 1 ^ mul(K, frob(T, Q)), "; second hit at 1614:", h1614 == mul(mul(K, power(M, 54)), frob(13, Q)))
alpha = [mul(K, power(M, j)) for j in range(Q)]
states, index, cells = [(0, 1)], {(0, 1): 0}, {}
todo = deque([(0, 1)])
while todo and len(states) <= 40:
    j, beta = todo.popleft()
    for a in (0, 1):
        c = beta ^ (alpha[j] if a else 0)
        u = 0
        for _ in range(Q):
            c, pm = step_h(c)
            u += pm
        e, j2 = divmod(j + u, Q)
        rr, Bc = normal_form(c, alpha[j2], Q)
        t = (j2, rr)
        if t not in index:
            index[t] = len(states)
            states.append(t)
            todo.append(t)
        cells[((j, beta), a)] = (t, e, Bc, u)
src = open("../2026-12-17-oo01-TAHOE1-04-work.md", encoding="utf-8").read()
rows = re.findall(r"^\| (\d+) \| \((\d+),(\d+)\) \| \((\d+),(\d+),(\d+),(\d+)\) \| \((\d+),(\d+),(\d+),(\d+)\) \|$", src, re.M)
theirs_states = {int(r[0]): (int(r[1]), int(r[2])) for r in rows}
theirs = {}
for r in rows:
    v = list(map(int, r))
    theirs[(theirs_states[v[0]], 0)] = (theirs_states[v[3]], v[4], v[5], v[6])
    theirs[(theirs_states[v[0]], 1)] = (theirs_states[v[7]], v[8], v[9], v[10])
print(f"   my closure: {len(states)} states; printed table: {len(rows)} rows; cells equal: {cells == theirs}")
for sign in (1, -1):
    dist = {s: 0 for s in states}
    pot = False
    for it in range(len(states) + 1):
        ch = False
        for (s, a), (t, e, Bc, u) in cells.items():
            g = sign * (2 * e - 1)
            if dist[s] + g < dist[t]:
                dist[t] = dist[s] + g
                ch = True
        if not ch:
            pot = True
            break
    print(f"   potential of sign {sign}: {pot}")
print(f"total {time.time() - T0:.0f} s")
