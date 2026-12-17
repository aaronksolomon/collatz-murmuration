"""ONEGA1/03 run R: machine checks for the review of TAHOE1/04 (sections 1, 2, 4, 5, 6).

Usage: python3 review_t04.py SYSTEMS_JSON

Everything is checked against the eight-state transducer of the base x^3+x+1 as built by
closure in ONEGA1/02, or against direct iteration of H. No code of TAHOE1 is used.
"""
import json
import sys

from poly import deg, divmod2, mod, mul, power, spread

M, T, X = 0b111, 0b11, 0b10
FAIL = []


def check(c, what):
    if not c:
        FAIL.append(what)
        if len(FAIL) <= 30:
            print("FAIL:", what)


sysd = json.load(open(sys.argv[1]))["m11"]
CELLS = {}
for key, (s2, e, B, u) in sysd["cells"].items():
    s, a = map(int, key.split(","))
    CELLS[(s, a)] = (s2, e, B)


def F(A):
    return A ^ (A >> 1) ^ (A >> 2)


def block(s, A):
    s2, e, B = CELLS[(s, A & 1)]
    return s2, (mul(M, A >> 1) if e else A >> 1) ^ B


def at1(p):
    return bin(p).count("1") & 1


def qof(d):
    q = 1
    while q <= d:
        q *= 2
    return q


def step_sym(s, p0, p1):
    if p1 & 1:
        raise ValueError("digit not decided")
    s2, e, B = CELLS[(s, p0 & 1)]
    q0, q1 = p0 >> 1, p1 >> 1
    if e:
        q0, q1 = mul(M, q0), mul(M, q1)
    return s2, q0 ^ B, q1


# ---- R1. Lemma 1: the table on the section {0,2,5,6}, U = A, and U = mA + x at 6 -----------
TABLE = {0: {(0, 0): "raise", (1, 0): 0, (0, 1): "raise", (1, 1): 2},
         5: {(0, 0): 5, (1, 0): 0, (0, 1): 2, (1, 1): 2},
         6: {(0, 0): "lower", (1, 0): 0, (0, 1): "lower", (1, 1): 2},
         2: {(0, 0): 2, (1, 0): 2, (0, 1): 5, (1, 1): 6}}
for s in (0, 2, 5, 6):
    for w in range(4):
        p0, p1 = w, 4                                    # A = w + x^2 G, G unknown
        u0, u1 = (p0, p1) if s != 6 else (mul(M, p0) ^ X, mul(M, p1))   # U as c + P*G
        a, b = u0 & 1, u0 >> 1 & 1
        cell = TABLE[s][(a, b)]
        if cell == "raise":
            st, q0, q1 = step_sym(s, p0, p1)
            check((st, q0, q1) == (0, mul(M, u0) >> 1, mul(M, u1) >> 1), f"raise at state {s}")
        elif cell == "lower":
            st, q0, q1 = step_sym(s, p0, p1)
            check((st, q0, q1) == (0, u0 >> 1, u1 >> 1), f"lower at state {s}: one block to (0, U/x)")
        else:
            st, q0, q1 = step_sym(s, p0, p1)
            st, q0, q1 = step_sym(st, q0, q1)
            v0, v1 = (q0, q1) if st != 6 else (mul(M, q0) ^ X, mul(M, q1))
            check(st == cell and (v0, v1) == (F(u0), mul(M, u1) >> 2),
                  f"cell at state {s}, digits {a}{b}: two blocks to {cell} with U -> F(U)")
            z, z2 = int(s == 2), int(st == 2)
            check(z2 == z ^ b, f"flag z' = z + b at state {s}, digits {a}{b}")
for U in range(1 << 12):
    b = U >> 1 & 1
    check(at1(F(U)) == at1(U) ^ b, "F(U)(1) = U(1) + b")
print("[R1] Lemma 1: sixteen cells, for every parameter; raise and lower maps; z' = z + b; F(U)(1) = U(1) + b")

# ---- R2. Corollary 2 against the transducer -------------------------------------------------
n2 = {"raise": 0, "lower": 0, "capture": 0}
for U0 in range(3, 1 << 14, 2):
    # transducer
    s, A, n, seen = 0, U0, 0, set()
    while True:
        if (s, A & 1) == (0, 0):
            real = ("raise", n, A)
            break
        if (s, A & 1) == (6, 0):
            real = ("lower", n, mul(M, A) ^ X)
            break
        if (s, A) in seen:
            real = ("capture",)
            break
        seen.add((s, A))
        s, A = block(s, A)
        n += 1
    # criterion
    p = qof(deg(U0))
    Us = [U0]
    for _ in range(p):
        Us.append(F(Us[-1]))
    check(Us[p] == U0, "F^p = 1")
    pred = ("capture",)
    for i in range(1, p + 1):
        if Us[i - 1] & 1 == 1 and (at1(Us[i]) ^ at1(U0)) == 0 and Us[i] & 1 == 0:
            pred = ("raise" if Us[i - 1] >> 1 & 1 == 0 else "lower", 2 * i, Us[i])
            break
    check(pred == real, f"Corollary 2 at root {U0}: {pred} against {real}")
    n2[real[0]] += 1
print(f"[R2] Corollary 2 against the transducer, every odd root of degree 1..13: {n2}; exit time and coordinate agree")

# ---- R3. Proposition 3: the class 0x4f65 -----------------------------------------------------
def H(h):
    return (mul(M, h) >> 1, 1) if h & 1 == 0 else ((h ^ T) >> 1, 0)


f = 0x4F65
h = mul(mul(T, T), f) ^ 1
bits = []
K = 6397
t64 = spread(T, 64)
h718 = h1614 = None
for n in range(5600):
    if n == 718:
        h718 = h
    if n == 1614:
        h1614 = h
    h, b = H(h)
    bits.append(b)
check(h718 == 1 ^ mul(K, t64), "H^718(h_0) = 1 + K t^64")
check(h1614 == mul(mul(K, power(M, 54)), spread(13, 64)), "H^1614(h_0) = K m^54 13^64")
check(not any(bits[5285:5518]) and bits[5284] == 1 and bits[5518] == 1 and 5518 - 5285 == 233,
      "233 consecutive losing steps, from 5285 to 5517")
check(5285 == 718 + 71 * 64 + 23 and 5518 == 718 + 75 * 64, "the arithmetic of the positions")


def normal_form(E, lead, q):
    d0, B = deg(lead), 0
    i = (deg(E) - d0) // q if E else -1
    while i >= 0:
        if E >> (d0 + q * i) & 1:
            E ^= lead << (q * i)
            B |= 1 << i
        i -= 1
    return E, B


def closure(Mm, q, Kk, root, limit=200):
    states, index, cells, todo = [root], {root: 0}, {}, [0]
    while todo:
        s = todo.pop(0)
        j, beta = states[s]
        lead = mul(Kk, power(Mm, j))
        for a in (0, 1):
            c, u = beta ^ (lead if a else 0), 0
            for _ in range(q):
                c, bb = H(c)
                u += bb
            e, j2 = divmod(j + u, q)
            beta2, B = normal_form(c, mul(Kk, power(Mm, j2)), q)
            if (j2, beta2) not in index:
                if len(states) >= limit:
                    raise RuntimeError("closure too large")
                index[(j2, beta2)] = len(states)
                states.append((j2, beta2))
                todo.append(index[(j2, beta2)])
            cells[(s, a)] = (index[(j2, beta2)], e, B, u)
    return states, cells


PRINTED = [((0, 1), (0, 0, 0, 0), (1, 0, 0, 33)), ((33, 19191), (2, 1, 1, 32), (3, 0, 0, 30)),
           ((1, 4), (4, 0, 0, 32), (1, 0, 0, 32)), ((63, 26318233294876755998426), (5, 1, 1, 63), (6, 1, 2, 28)),
           ((33, 4), (2, 1, 0, 32), (7, 1, 3, 31)), ((62, 0), (5, 1, 0, 64), (6, 1, 3, 29)),
           ((27, 4), (8, 0, 0, 32), (0, 1, 2, 37)), ((0, 5), (5, 0, 0, 62), (6, 0, 0, 27)),
           ((59, 4), (6, 1, 0, 32), (9, 1, 3, 59)), ((54, 0), (9, 1, 0, 64), (0, 1, 3, 10))]
states, cells = closure(M, 64, K, (0, 1))
check(len(states) == 10, f"ten states (found {len(states)})")
mine = {states[s]: {a: (states[cells[(s, a)][0]],) + cells[(s, a)][1:] for a in (0, 1)} for s in range(len(states))}
keys = [r[0] for r in PRINTED]
theirs = {k: {0: (keys[c0[0]],) + c0[1:], 1: (keys[c1[0]],) + c1[1:]} for k, c0, c1 in PRINTED}
# printed offsets may differ from my normal form by a multiple of the leading term: compare after reduction
def nf(j, beta):
    return (j, normal_form(beta, mul(K, power(M, j)), 64)[0])
theirs_nf = {nf(*k): {a: (nf(*v[0]),) + v[1:] for a, v in row.items()} for k, row in theirs.items()}
same_states = set(mine) == set(theirs_nf)
check(same_states, "the ten states are those printed")
diffB = []
if same_states:
    for k in mine:
        for a in (0, 1):
            (t1, e1, B1, u1), (t2, e2, B2, u2) = mine[k][a], theirs_nf[k][a]
            check((t1, e1, u1) == (t2, e2, u2), f"cell {k}, digit {a}: {mine[k][a]} against {theirs_nf[k][a]}")
            if B1 != B2:
                diffB.append((k, a, B1, B2))
check(not diffB, f"offsets B agree: {diffB}")
# potential: a cycle of each sign
gains = {ed: 2 * cells[ed][1] - 1 for ed in cells}
loops = {s: (cells[(s, a)][1], cells[(s, a)][3]) for s in range(len(states)) for a in (0, 1) if cells[(s, a)][0] == s}
print(f"[R3] Proposition 3: entrance at step 718, second hit at 1614, 233 losing steps; closure from (0,1) with q=64 has"
      f" {len(states)} states, equal to the printed table: {same_states and not diffB}; self-loops (state: e, u) "
      f"{ {states[s][0:1] + (s,): v for s, v in loops.items()} }")
check(any(e == 0 for e, u in loops.values()) and any(e == 1 for e, u in loops.values()),
      "a losing self-loop and a gaining self-loop exist, so no potential of either sign")

# ---- R4. Theorem 4: fibres of the first return ----------------------------------------------
DMAX = 12
fib = {}
undefined = 0
for U in range(1, 1 << (DMAX + 1), 2):
    s, A, n, seen = 0, U, 0, set()
    res = None
    while True:
        if (s, A) in seen:
            break
        seen.add((s, A))
        s, A = block(s, A)
        n += 1
        if s == 0:
            res = (A, n)
            break
    if res is None:
        undefined += 1
    else:
        fib.setdefault(res[0], set()).add((U, res[1]))


def lists(B):
    out = set()
    if mod(B, M) != 1:
        return None
    for l in (0, 1):
        X0 = B << l
        p = qof(deg(X0))
        seq = [X0]
        for _ in range(p - 1):
            seq.append(F(seq[-1]))
        check(F(seq[-1]) == X0, "F^p = 1 in the list")
        Ui = lambda i: seq[i % p]
        stopped = False
        for i in range(-1, -p - 1, -1):
            U = Ui(i)
            z, a = at1(U) ^ at1(B), U & 1
            if z == 0 and a == 1:
                out.add((U, -2 * i + l))
            Um = Ui(i - 1)
            if z == 0 and Um & 1 == 1 and (Um >> 1 & 1 == 0 or a == 0):
                stopped = True
                break
        check(stopped, f"the cut occurs no later than -p for target {B}, list {l}")
    return out


n4 = big = 0
for B in range(1, 1 << DMAX):              # targets of degree <= DMAX - 1
    L = lists(B)
    real = fib.get(B, set())
    if L is None:
        check(not real, f"target {B} is not 1 mod m and has no predecessor")
    else:
        check(L == real, f"Theorem 4 at target {B}: lists {sorted(L)} against {sorted(real)}")
        check(len({u for u, _ in L}) == len(L), "no start listed twice")
        big = max(big, len(L))
        n4 += 1
check(fib.get(91) == {(91, 16), (121, 2)}, "mask 91 has exactly (91,16), (121,2)")
check(len(fib.get(1243, ())) == 8, "mask 1243 has eight predecessors")
print(f"[R4] Theorem 4: {n4} targets B = 1 mod m of degree <= {DMAX - 1}, all odd roots of degree <= {DMAX}:"
      f" the two lists equal the fibre; largest fibre {big}; other targets have none; {undefined} roots never return")

# ---- R5. Lemma 5, Propositions 6, 7 ---------------------------------------------------------
def J(V):
    return spread(V, 2) ^ (spread(V >> 1, 2) << 1)


def fate(U):
    """(outcome, used the losing edge, blocks) from the root pair (0, U)."""
    s, A, n, seen, drop = 0, U, 0, set(), False
    while True:
        if (s, A & 1) == (0, 0):
            return "loop", drop, n
        if (s, A) in seen:
            return "captured", drop, n
        seen.add((s, A))
        drop |= (s, A & 1) == (6, 0)
        s, A = block(s, A)
        n += 1


for V in range(1 << 13):
    check(F(F(J(V))) == J(F(V)), "F^2 J = J F")
n5 = n5e = 0
for V in range(3, 1 << 11, 2):
    U = J(V)
    check(U & 1 == 1 and at1(U) == 1, "J(V) odd and native")
    out, drop, _ = fate(U)
    check(out == "captured" and not drop, f"J({V}) captured without a drop")
    check((mod(U, M) == 0) == (mod(V >> 1, M) == 1), "J(V) is an entry iff sigma V = 1 mod m")
    n5 += 1
    n5e += mod(U, M) == 0
print(f"[R5a] Lemma 5: F^2 J = J F; {n5} odd V of degree 1..10: J(V) native, captured without a drop; {n5e} of them entries")


def first_return(U):
    s, A, n = block(0, U)[0], block(0, U)[1], 1
    while s != 0:
        s, A = block(s, A)
        n += 1
        if n > 100000:
            return None
    return A, n


for r in range(1, 7):
    pairs = [(0, 1), (1, 1)] * r + [(1, 0)]
    V = 0
    for j, (a, b) in enumerate(pairs):
        for c in range(4):
            W = V ^ (c << (2 * j))
            Fj = W
            for _ in range(j):
                Fj = F(Fj)
            if (Fj & 1, Fj >> 1 & 1) == (a, b):
                V = W
                break
        else:
            check(False, "prescribing the pairs")
    check(deg(V) < 2 * (2 * r + 1), "degree of V")
    ents, Fj = [], V
    for j in range(2 * r + 1):
        if pairs[j] == (1, 1):
            ents.append(J(Fj))
        Fj = F(Fj)
    rets = [first_return(E_) for E_ in ents]
    check(len(set(ents)) == r and all(E_ & 1 and at1(E_) == 1 and mod(E_, M) == 0 for E_ in ents),
          f"Proposition 6, r={r}: r distinct native odd entries")
    check(len({x[0] for x in rets}) == 1 and len({x[1] for x in rets}) == r, f"Proposition 6, r={r}: one target, distinct lengths")
    check(all(deg(E_) <= 8 * r + 2 for E_ in ents) and len({deg(E_) for E_ in ents}) == 1, f"Proposition 6, r={r}: common degree <= 8r+2")
    check(all(fate(E_)[0] == "captured" for E_ in ents) and fate(rets[0][0])[0] == "captured", f"Proposition 6, r={r}: trapped")
print("[R5b] Proposition 6 for r = 1..6: r distinct native odd entries of one degree with one trapped first-return target")
n7 = 0
for d in range(6, 26, 2):
    for W in range(1 << (d // 2 - 1), 1 << (d // 2), 2):
        if mod(W, M) != 1:
            continue
        U = 1 ^ mul(mul(X, T), spread(W, 2))
        U2 = U ^ mul(mul(0b100, M), T)
        for Q in (U, U2):
            check(Q & 1 == 1 and at1(Q) == 1 and mod(Q, M) == 0 and deg(Q) == d, f"Proposition 7: native odd entry of degree {d}")
            s1, A1 = block(0, Q)
            s2, A2 = block(s1, A1)
            check((s1, s2) == (1, 0) and A2 == 1 ^ (mul(M, Q ^ 1) >> 2), "Proposition 7: same two-block branch")
        check(fate(U)[0] == "captured", f"Proposition 7: U captured (W={W})")
        check(first_return(U2)[0] & 1 == 0 and first_return(U2)[1] == 2, f"Proposition 7: U' loops after its first return (W={W})")
        n7 += 1
check(J(1 ^ mul(X, 0b110)) == 121 and (1 ^ mul(mul(X, T), spread(0b110, 2))) == 121, "W = x + x^2 gives 121")
print(f"[R5c] Proposition 7: {n7} pairs, even degrees 6..24: both native odd entries on one branch; U captured, U' released")

# ---- R6. Theorem 8: the linear system, literally --------------------------------------------
def solve_consistent(rows, nvar):
    """rows: list of (mask, rhs). Gaussian elimination over F_2; True if consistent."""
    piv = {}
    for mask, rhs in rows:
        while mask:
            h = mask.bit_length() - 1
            if h in piv:
                pm, pr = piv[h]
                mask ^= pm
                rhs ^= pr
            else:
                piv[h] = (mask, rhs)
                break
        else:
            if rhs:
                return False
    return True


n8 = {True: 0, False: 0}
SEC = (0, 2, 5, 6)
for d in range(0, 9):
    p = qof(d)
    nv = (d + 1) * p * 4
    yi = lambda k, i, s: ((k * p + (i % p)) * 4 + SEC.index(s))
    wi = lambda k, i, s, e: nv + 2 * yi(k, i, s) + e
    for A in range(1, 1 << (d + 1)):
        seq = [A]
        for _ in range(p - 1):
            seq.append(F(seq[-1]))
        rows = []
        for k in range(d + 1):
            for i in range(p):
                a, b = seq[i] >> k & 1, seq[i] >> (k + 1) & 1
                for s in SEC:
                    def Dexp(e_, f_):
                        cell = TABLE[s][(e_, f_)]
                        if cell == "raise":
                            return 0
                        if cell == "lower":
                            return (1 << yi(k + 1, i, 0)) if k < d else 0
                        return 1 << yi(k, i + 1, cell)
                    for e_ in (0, 1):
                        # w_{v,e} = (1+b) D(v,e,0) + b D(v,e,1)
                        rows.append(((1 << wi(k, i, s, e_)) ^ (Dexp(e_, 1) if b else Dexp(e_, 0)), 0))
                    # y_v = (1+a) w_{v,0} + a w_{v,1}
                    rows.append(((1 << yi(k, i, s)) ^ (1 << wi(k, i, s, a)), 0))
        rows.append((1 << yi(0, 0, 0), 1))
        check(len(rows) == 12 * (d + 1) * p + 1, "number of equations")
        cons = solve_consistent(rows, 3 * nv)
        real = fate(A)[0] == "captured"
        check(cons == real, f"Theorem 8 at d={d}, root {A}: system consistent {cons}, captured {real}")
        n8[real] += 1
print(f"[R6] Theorem 8, literally: 12(d+1)p+1 equations in 12(d+1)p unknowns, d = 0..8, every nonzero root of degree <= d:"
      f" consistent exactly when captured before the next loop; captured {n8[True]}, released {n8[False]} (roots counted once per d)")
print("FAILURES:", len(FAIL))
sys.exit(1 if FAIL else 0)
