"""ONEGA1 run V2: third reading of BAIKAL1/03 (section 1 table, Lemma 9,
Theorems 10-12, Lemma 14, Theorems 15-17).

Usage: python3 v2_reversible.py

Backward statements are checked symbolically: a parameter is carried as
p0 + p1*Z with Z an unknown polynomial, and a division by m or a residue
modulo m is taken only when m | p1.
"""
import sys

from gf2 import M, T, at_one, deg, divmod2, exact_div, mod, mul, power

FAIL = []


def check(cond: bool, what: str) -> None:
    if not cond:
        FAIL.append(what)
        print("FAIL:", what)


X = 0b10
TABLE = {  # (S, a) -> (S', e, B); typed from BAIKAL1/01 section 2
    (0, 0): (0, 1, 0), (0, 1): (1, 1, 2), (1, 0): (0, 0, 0), (1, 1): (2, 0, 0),
    (2, 0): (1, 1, 1), (2, 1): (3, 1, 2), (3, 0): (4, 0, 0), (3, 1): (0, 0, 0),
    (4, 0): (3, 1, 0), (4, 1): (5, 0, 0), (5, 0): (2, 1, 1), (5, 1): (0, 1, 2),
}
EPS = [1, 1, 0, 0, 0, 1]
LOOP = (0, 0)


def block(S: int, A: int) -> tuple[int, int]:
    S2, e, B = TABLE[(S, A & 1)]
    A1 = A >> 1
    return S2, (mul(M, A1) if e else A1) ^ B


# ---- 1. the table of sources of section 1 ----------------------------------
# typed from BAIKAL1/03 section 1: edge -> (condition residue or None, kind)
# kinds: "xA/m" = x A'/m; "xA" ; "xA+1"; "x(A+x)/m+1"; "x(A+1)/m"
PRINTED = {
    (0, 0): (0, "xA/m"), (1, 0): (None, "xA"), (3, 1): (None, "xA+1"),
    (5, 1): (X, "x(A+x)/m+1"), (0, 1): (X, "x(A+x)/m+1"), (2, 0): (1, "x(A+1)/m"),
    (1, 1): (None, "xA+1"), (5, 0): (1, "x(A+1)/m"), (2, 1): (X, "x(A+x)/m+1"),
    (4, 0): (0, "xA/m"), (3, 0): (None, "xA"), (4, 1): (None, "xA+1"),
}
for (S, a), (S2, e, B) in TABLE.items():
    if e == 1:
        kind = {0: "xA/m", 1: "x(A+1)/m", X: "x(A+x)/m+1"}[B]
        check((B == X) == (a == 1) or B == 0 and a == 0, f"digit of source on edge ({S},{a})")
        derived = (mod(B, M), kind)
    else:
        check(B == 0, "B = 0 on edges with e = 0")
        derived = (None, "xA+1" if a else "xA")
    check(derived == PRINTED[(S, a)], f"source table row for edge ({S},{a})")
    # the inversion, for every target: A' = B + m Z  <->  source a + x Z (e = 1)
    #                                   A' = Z        <->  source a + x Z (e = 0)
print("[1] the twelve inversions of section 1 agree with the transition table")


class Form:
    """p0 + p1 * Z, Z an unknown polynomial."""

    def __init__(self, p0: int, p1: int):
        self.p0, self.p1 = p0, p1

    def key(self) -> tuple[int, int]:
        return self.p0, self.p1

    def residue(self) -> int:
        if mod(self.p1, M):
            raise ValueError("residue modulo m not determined")
        return mod(self.p0, M)


def sources(S2: int, P: Form) -> list[tuple[int, Form, tuple[int, int]]]:
    """All sources of the pair (S2, P) along the twelve edges."""
    out = []
    for (S, a), (T2, e, B) in TABLE.items():
        if T2 != S2:
            continue
        if e == 0:
            out.append((S, Form(mul(X, P.p0) ^ a, mul(X, P.p1)), (S, a)))
        elif P.residue() == mod(B, M):
            out.append((S, Form(mul(X, exact_div(P.p0 ^ B, M)) ^ a,
                                mul(X, exact_div(P.p1, M))), (S, a)))
    return out


RES = {0: "0", 1: "1", X: "x", T: "x+1"}

# ---- 2. Lemma 9(1): which pairs have a source -------------------------------
for S2, expect in [(1, {X: 1, 1: 1, 0: 0, T: 0}), (3, {X: 1, 0: 1, 1: 0, T: 0}),
                   (4, {0: 1, 1: 1, X: 1, T: 1}), (5, {0: 1, 1: 1, X: 1, T: 1})]:
    for r in (0, 1, X, T):
        n = len(sources(S2, Form(r, M)))
        check(n == expect[r], f"Lemma 9(1): sources of (S_{S2}, A = {RES[r]} mod m): {n}")
for r in (0, 1, X, T):
    src = sources(2, Form(r, M))
    check(len(src) == (2 if r == 1 else 1), "Lemma 9(1): sources of (S_2, A)")
    s1 = [f for (S, f, ed) in src if S == 1][0]
    check(s1.key() == (mul(X, r) ^ 1, mul(X, M)), "first source of (S_2,A) is (S_1, xA+1)")
    if r == 1:
        check(s1.residue() == T and not sources(1, s1), "for A = 1 mod m the source (S_1, xA+1) is a dead end")
        s5 = [f for (S, f, ed) in src if S == 5][0]
        check(s5.key() == (0, X), "second source of (S_2,A) is (S_5, x(A+1)/m)")
print("[2] Lemma 9(1): sources by target state and residue, for every parameter")

# ---- 3. Lemma 9(2): the twins, two steps back, for every Y -------------------
def two_back(S: int, Y: Form) -> list[tuple[int, tuple[int, int]]]:
    """Pairs reached by following sources backward from (S, Y) for two steps,
    stopping a chain when it reaches S_0. Dead ends are dropped."""
    out = []
    for (S1, P1, _) in sources(S, Y):
        if S1 == 0:
            out.append((0, P1.key()))
            continue
        for (S0_, P0, _) in sources(S1, P1):
            out.append((S0_, P0.key()))
    return sorted(out)


expected_twins = {
    0: ([(2, (0, mul(X, X)))], [(4, (0, mul(X, X)))]),              # Y' = x^2 Y/m
    1: ([(4, (1, mul(X, X)))], [(2, (1, mul(X, X)))]),              # Y' = x^2 (Y+1)/m + 1
    X: ([(0, (T, mul(X, X)))], []),                                 # (S_0, (x^2 Y + 1)/m)
    T: ([], []),
}
for r in (0, 1, X, T):
    Y = Form(r, M)
    got = (two_back(2, Y), two_back(4, Y))
    check(got == expected_twins[r], f"Lemma 9(2), Y = {RES[r]} mod m: {got}")
# identities for the named parameters, with Y = r + m Z
check(exact_div(mul(mul(X, X), X) ^ 1, M) == T, "(x^2 * x + 1)/m = x + 1")
print("[3] Lemma 9(2): the four rows of the twins table, for every parameter")

# ---- 4. Theorem 10: backward from (S_0, Q) to the first S_0 -----------------
def back_from_root(r: int):
    Q = Form(r, M)
    live = []
    for (S1, P1, ed) in sources(0, Q):
        if ed == LOOP:
            continue                      # the loop comes from an even parameter
        for (S2_, P2, ed2) in sources(S1, P1):
            live.append((S1, S2_, P2.key()))
    return sorted(live)


b0 = back_from_root(0)
check(b0 == [], f"Theorem 10, Q = 0: no source chain: {b0}")
b1 = back_from_root(1)
check(b1 == [(1, 0, (1, mul(X, X)))], f"Theorem 10, Q = 1: one chain to (S_0, x^2 (Q+1)/m + 1): {b1}")
bt = back_from_root(T)
# Q = x+1 + m Z: twins at Y = (x^2 Q + x)/m = x + x^2 Z ... computed: x (x Q + 1)/m
Yt = (exact_div(mul(X, mul(X, T) ^ 1), M), mul(X, X))
check(bt == [(1, 2, Yt), (3, 4, Yt)], f"Theorem 10, Q = x+1: twins with a common parameter: {bt}")
bx = back_from_root(X)
Vx = (exact_div(mul(mul(X, X), X) ^ 1, M), mul(X, X))
check(bx == [(3, 2, Vx), (5, 4, Vx)], f"Theorem 10, Q = x: twins with a common parameter: {bx}")
print("[4] Theorem 10: the four residue cases at the root, for every parameter;"
      " the twins carry the common parameters", Yt, Vx)

# ---- 5. exhaustive: first return R on odd parameters, degrees 2..16 ---------
def first_return(A: int) -> tuple[int, int]:
    S, Q = block(0, A)
    k = 1
    while S != 0:
        S, Q = block(S, Q)
        k += 1
    return Q, k


R = {}
for d in range(2, 17):
    seen = {}
    img_res = {0: 0, 1: 0, X: 0, T: 0}
    for A in range((1 << d) | 1, 1 << (d + 1), 2):
        Q, k = first_return(A)
        R[A] = (Q, k)
        check(deg(Q) == d, "degree preserved")
        check(Q not in seen, f"injectivity at degree {d}: {A} and {seen.get(Q)}")
        seen[Q] = A
        img_res[mod(Q, M)] += 1
        if mod(Q, M) == 1:
            check(A == mul(mul(X, X), exact_div(Q ^ 1, M)) ^ 1, "preimage formula for Q = 1 mod m")
    check(img_res[0] == 0, f"no image is a multiple of m at degree {d}")
    n1 = sum(1 for Q in range(1 << d, 1 << (d + 1)) if mod(Q, M) == 1)
    check(img_res[1] == n1, f"every Q = 1 mod m of degree {d} is an image")
print(f"[5] R is injective on odd parameters of degrees 2..16 ({len(R)} parameters); "
      "no image is a multiple of m; every Q = 1 mod m is an image, by the stated formula")

# ---- 6. Lemma 14, for every parameter ---------------------------------------
def block_sym(S: int, p0: int, p1: int) -> tuple[int, int, int]:
    if p1 & 1:
        raise ValueError("digit not determined")
    S2, e, B = TABLE[(S, p0 & 1)]
    q0, q1 = p0 >> 1, p1 >> 1
    if e:
        q0, q1 = mul(M, q0), mul(M, q1)
    return S2, q0 ^ B, q1


n14 = 0
for S in (0, 2, 4):
    for a in (0, 1):
        if S == 0 and a == 0:
            continue                       # the loop: not a neutral pair of blocks
        for b in (0, 1):
            p0, p1 = a | (b << 1), 0b100   # A = a + b x + x^2 D
            S1, q0, q1 = block_sym(S, p0, p1)
            check(S1 in (1, 3, 5), "after one block the state is S_1, S_3 or S_5")
            S2, r0, r1 = block_sym(S1, q0, q1)
            # L(A) = A + floor(A/x) + floor(A/x^2) = (a + b) + b x + m D
            check((r0, r1) == ((a ^ b) | (b << 1), M), f"Lemma 14 parameter at S_{S}, a={a}, b={b}")
            check(S2 in (0, 2, 4), "after two blocks the state is S_0, S_2 or S_4")
            # L(A)(1) + A(1) = b ; S'' = S_0 iff b = eps_S + 1
            check((S2 == 0) == (b == (EPS[S] ^ 1)), f"Lemma 14 state rule at S_{S}, a={a}, b={b}")
            n14 += 1
print(f"[6] Lemma 14: {n14} two-block paths, each for every parameter: the parameter"
      " becomes L(A) and the state rule holds")


def L(A: int) -> int:
    return A ^ (A >> 1) ^ (A >> 2)


# ---- 7. Theorem 15 -----------------------------------------------------------
def qof(d: int) -> int:
    q = 1
    while q <= d:
        q *= 2
    return q


for d in range(1, 600):
    q = qof(d)
    A = 1 << d
    B_ = A
    for _ in range(q // 2):
        B_ = L(B_)
    half = B_
    for _ in range(q // 2):
        B_ = L(B_)
    check(B_ == A and half != A, f"L has order exactly q(d) on x^{d}")
    check(deg(L(A)) == d, "L keeps the degree")
for k in range(0, 12):
    for A in range(1 << 12):
        lk = A
        for _ in range(k):
            lk = L(lk)
        check(lk == mul(power(M, k), A) >> (2 * k), "L^k(A) = floor(m^k A / x^(2k))")
n15 = 0
for A, (Q, blocks) in R.items():
    P, k = L(A), 1
    while at_one(P) != at_one(A):
        P, k = L(P), k + 1
    check(P == Q and blocks == 2 * k and k <= qof(deg(A)), f"Theorem 15(1) at {A}")
    n15 += 1
print(f"[7] Theorem 15: L has order exactly q(d) on x^d for 1 <= d < 600; L^k = floor(m^k A/x^2k);"
      f" R(Q) = L^k Q at the first return of the value at 1, 2k blocks: {n15} parameters")

# ---- 8. Theorems 11, 16, 17 and the counts, degrees 2..16, by the table -----
def pairing(P: int, Q: int) -> int:
    return bin(P & Q).count("1") & 1


counts, e_checked, worst = {}, 0, 0
for d in range(2, 17):
    q = qof(d)
    fk = [(exact_div(power(M, k) ^ 1, T), power(M, k)) for k in range(1, q)]
    n = 0
    for A in range((1 << d) | 1, 1 << (d + 1), 2):
        # trapped, by the table only: follow first returns until even or closed
        tort = hare = A
        trapped = None
        steps = 0
        while trapped is None:
            hare = R[hare][0]
            steps += 1
            if hare & 1 == 0:
                trapped = False
                break
            hare = R[hare][0]
            steps += 1
            if hare & 1 == 0:
                trapped = False
                break
            tort = R[tort][0]
            if tort == hare:
                trapped = True
        crit = all(pairing(A, f) == 1 or pairing(A, g) == 1 for (f, g) in fk)
        check(trapped == crit, f"Theorem 16 at {A}")
        if trapped:
            n += 1
            P, per, blocks = R[A][0], 1, R[A][1]
            while P != A and per < (1 << d):
                blocks += R[P][1]
                P, per = R[P][0], per + 1
            check(P == A, f"Theorem 11: trapped {A} is periodic")
            check(blocks == 2 * q, f"Theorem 15(3): cycle through {A} has 2q(d) blocks")
        if mod(A, M) == 0:
            check(not trapped, f"Theorem 11 (Conjecture E) at {A}")
            e_checked += 1
            P, blocks = A, 0
            while P & 1:
                blocks += R[P][1]
                P = R[P][0]
            worst = max(worst, blocks)
            check(blocks <= 2 * (q - 1), "release within 2(q-1) blocks")
    counts[d] = n
print("[8] trapped odd parameters by degree 2..16:", [counts[d] for d in range(2, 17)])
print(f"    Theorem 16 agrees with the table at every odd parameter; every trapped one is periodic with"
      f" 2q(d) blocks; {e_checked} odd multiples of m, none trapped, longest release {worst} blocks")
check([counts[d] for d in range(2, 17)] == [0, 1, 0, 0, 6, 9, 0, 0, 6, 16, 28, 56, 100, 178, 0],
      "counts agree with BAIKAL1/03 section 6")

# ---- 9. the two sums in the proof of Theorem 17 ------------------------------
for rr in range(2, 11):
    q = 1 << rr
    s = q // 2
    d = s
    mask = (1 << (d + 1)) - 1
    mk = [power(M, k) for k in range(q)]
    tot = 0
    for k in range(s):
        g = exact_div(mul(X, mk[k]) ^ 1, T)
        check(g == mk[k] ^ exact_div(mk[k] ^ 1, T), "g_k = m^k + (m^k+1)/t")
        tot ^= g
        check((mk[k + s] ^ mk[k]) & mask == 1 << d, "lag s on m^k, degree s")
        check((exact_div(mk[k + s] ^ 1, T) ^ exact_div(mk[k] ^ 1, T)) & mask == 1 << d, "lag s on (m^k+1)/t, degree s")
    check(tot & mask == 1 << d, f"sum of g_k = x^d mod x^(d+1), q = {q}")
    if q >= 8:
        d = s + 1
        mask = (1 << (d + 1)) - 1
        ev = od = 0
        for k in range(s):
            kk = k & 1
            check((mk[k + s] ^ mk[k]) & mask == (1 << (d - 1)) ^ (kk << d), "lag s on m^k, degree s+1")
            check((exact_div(mk[k + s] ^ 1, T) ^ exact_div(mk[k] ^ 1, T)) & mask
                  == (1 << (d - 1)) ^ ((kk ^ 1) << d), "lag s on (m^k+1)/t, degree s+1")
            if kk == 0:
                ev ^= mk[k]
            else:
                od ^= exact_div(mk[k] ^ 1, T)
        check(ev & mask == (1 << (d - 3)) ^ (1 << (d - 1)), f"even sum, q = {q}")
        check(od & mask == (1 << (d - 3)) ^ (1 << d), f"odd sum, q = {q}")
print("[9] Theorem 17: the lag identities and the two sums hold for q = 4, ..., 1024")

print("FAILURES:", len(FAIL))
sys.exit(1 if FAIL else 0)
