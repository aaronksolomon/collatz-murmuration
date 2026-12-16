"""ONEGA1 run V3: reading of TAHOE1/03 sections 1, 2, 6 (Propositions 10, 12, 13,
19; the legality argument of 6.1; the factor multiplicities of 6.3).

Usage: python3 v3_tahoe.py
"""
import itertools
import sys

from gf2 import M, T, at_one, deg, divmod2, exact_div, mod, mul, power

FAIL = []


def check(cond: bool, what: str) -> None:
    if not cond:
        FAIL.append(what)
        print("FAIL:", what)


X = 0b10
TABLE = {
    (0, 0): (0, 1, 0), (0, 1): (1, 1, 2), (1, 0): (0, 0, 0), (1, 1): (2, 0, 0),
    (2, 0): (1, 1, 1), (2, 1): (3, 1, 2), (3, 0): (4, 0, 0), (3, 1): (0, 0, 0),
    (4, 0): (3, 1, 0), (4, 1): (5, 0, 0), (5, 0): (2, 1, 1), (5, 1): (0, 1, 2),
}


def block(S: int, A: int) -> tuple[int, int]:
    S2, e, B = TABLE[(S, A & 1)]
    A1 = A >> 1
    return S2, (mul(M, A1) if e else A1) ^ B


def F(A: int) -> int:
    a, b, D = A & 1, A >> 1 & 1, A >> 2
    return mul(M, D) ^ a ^ (T if b else 0)


# ---- 1. Proposition 10 -------------------------------------------------------
Y = 0b1011
ITIN_STATES = [0, 1, 2, 1, 2, 3, 4, 5, 0]
ITIN_DIGITS = [1, 1, 0, 1, 1, 0, 1, 1]
S, A = 0, Y
for i in range(8):
    check(S == ITIN_STATES[i] and A & 1 == ITIN_DIGITS[i], "the neutral cycle based at Y")
    S, A = block(S, A)
check((S, A) == (0, Y), "the cycle at Y closes after eight blocks")


def follows(A: int, k: int) -> bool:
    """A at the root follows the eight-block itinerary k times, then is even."""
    S = 0
    for _ in range(k):
        for i in range(8):
            if S != ITIN_STATES[i] or A & 1 != ITIN_DIGITS[i]:
                return False
            S, A = block(S, A)
    return S == 0 and A & 1 == 0


for k in range(1, 7):
    n = 8 * k
    C = {0: 1, 2: T, 1: mul(T, T)}[(2 - n) % 3]
    check(mod(mul(mul(C, T), power(X, n)) ^ Y, M) == 0, "choice of C")
    A = Y ^ mul(1 << n, mul(T, C))
    check(A & 1 == 1 and mod(A, M) == 0 and at_one(A) == 1 and n + 1 <= deg(A) <= n + 3,
          f"Proposition 10, k={k}: odd native multiple of m of degree n+1..n+3")
    check(follows(A, k), f"Proposition 10, k={k}: k returns along the itinerary, then even")
    P = exact_div(mul(X, A), M)
    check(block(0, P) == (0, A) and at_one(P) == 1 and P & 1 == 0, "the start is a loop image of a native parameter")
    if k <= 2:
        best = None
        for Q in range(1, 1 << (n + 4), 2):
            if at_one(Q) == 1 and mod(Q, M) == 0 and follows(Q, k):
                best = deg(Q) if best is None else min(best, deg(Q))
        check(best == deg(A), f"Proposition 10, k={k}: minimal degree {best} = deg A = {deg(A)}")
print("[1] Proposition 10 for k = 1..6; minimality of the degree by exhaustion for k = 1, 2")

# ---- 2. Proposition 12: the five paired rows, for every parameter -----------
def block_sym(S: int, p0: int, p1: int) -> tuple[int, int, int]:
    if p1 & 1:
        raise ValueError("digit not determined")
    S2, e, B = TABLE[(S, p0 & 1)]
    q0, q1 = p0 >> 1, p1 >> 1
    if e:
        q0, q1 = mul(M, q0), mul(M, q1)
    return S2, q0 ^ B, q1


# printed: initial -> intermediate pair (state, form in C = b + x D), finals for b = 0, 1
PRINTED = {
    (0, 1): (1, ("mC", X), (0, 2)), (2, 0): (1, ("mC", 1), (2, 0)),
    (2, 1): (3, ("mC", X), (4, 0)), (4, 0): (3, ("mC", 0), (4, 0)),
    (4, 1): (5, ("C", 0), (2, 0)),
}
for (S, a), (Smid, (kind, add), finals) in PRINTED.items():
    for b in (0, 1):
        S1, q0, q1 = block_sym(S, a | (b << 1), 0b100)
        # C = b + x D ; intermediate = m C + add or C
        exp0 = (mul(M, b) if kind == "mC" else b) ^ add
        exp1 = mul(M, X) if kind == "mC" else X
        check((S1, q0, q1) == (Smid, exp0, exp1), f"Proposition 12 intermediate at S_{S}, a={a}, b={b}")
        S2, r0, r1 = block_sym(S1, q0, q1)
        check(S2 == finals[b], f"Proposition 12 final state at S_{S}, a={a}, b={b}")
        check((r0, r1) == (a ^ (T if b else 0), M), f"Proposition 12 final parameter F(A) at S_{S}, a={a}, b={b}")
        # recorded flag: z = 0 for S_0, 1 for S_2 or S_4; z' = z + b
        check((S2 != 0) == ((S != 0) ^ bool(b)), "flag rule z' = z + b")
for A in range(1 << 14):
    check(F(A) == A ^ (A >> 1) ^ (A >> 2), "F equals L of BAIKAL1/03")
    check(at_one(F(A)) == at_one(A) ^ (A >> 1 & 1), "F(A)(1) = A(1) + b")
    check(mul(mul(X, X), F(A)) == mul(M, A) ^ (T if A & 1 else 0) ^ (X if A >> 1 & 1 else 0),
          "x^2 F(A) = m A + t a + x b")
print("[2] Proposition 12: five rows, both second digits, for every parameter; F = L; x^2 F(A) = mA + ta + xb")

# ---- 3. Proposition 13 --------------------------------------------------------
check(F(1) ^ 1 == 0, "N kills constants")
for j in range(1, 300):
    check(deg(F(1 << j) ^ (1 << j)) == j - 1, f"N lowers the degree of x^{j} by exactly one")
# the direct entry test: m | Q => F^{-1} Q = x^2 Q/m, whose two low digits are 0
for Z in range(1, 1 << 12):
    Q = mul(M, Z)
    check(F(mul(mul(X, X), Z)) == Q, "F(x^2 Q/m) = Q for m | Q")
# F is a bijection of F_2[x]: explicit inverse from Q mod m
INV = {0: (0, 0), 1: (1, 0), T: (0, 1), X: (1, 1)}
for Q in range(1 << 14):
    a, b = INV[mod(Q, M)]
    P = mul(mul(X, X), exact_div(Q ^ a ^ (T if b else 0), M)) ^ a ^ (b << 1)
    check(F(P) == Q and deg(P) == deg(Q), "explicit inverse of F from Q mod m")
print("[3] Proposition 13: N lowers each positive degree by one (x^j, j < 300); explicit inverse of F from Q mod m")

# ---- 4. Proposition 19 --------------------------------------------------------
for E in range(1, 8):
    s = E & -E
    D = (1 << (2 * E)) ^ power(M, E)
    check(deg(D) == 2 * E - s, f"deg D = 2E - s at E={E}")
    fibre = {}
    rhos = set()
    for digits in itertools.product(range(4), repeat=E):
        rho = 0
        for i, ab in enumerate(digits):
            a, b = ab & 1, ab >> 1
            c = (T if a else 0) ^ (X if b else 0)
            rho ^= mul(1 << (2 * i), mul(power(M, E - 1 - i), c))
        rhos.add(rho)
        r = mod(rho, D)
        fibre[r] = fibre.get(r, 0) + 1
        if r == 0:
            A = exact_div(rho, D)
            check(A == 0 or deg(A) < s, "zero fibre: quotient of degree below s")
            P = A
            for i, ab in enumerate(digits):
                check((P & 1, P >> 1 & 1) == (ab & 1, ab >> 1), "the quotient follows the paired digits")
                P = F(P)
            check(P == A, "F^E A = A on the zero fibre")
    check(len(rhos) == 4 ** E and max(rhos) < 1 << (2 * E), f"digits -> numerator is a bijection at E={E}")
    check(fibre.get(0, 0) == 2 ** s and set(fibre.values()) == {2 ** s} and len(fibre) == 2 ** deg(D),
          f"Proposition 19 at E={E}: every residue occurs 2^s times")
print("[4] Proposition 19 for E = 1..7: 2^s sequences pass, every residue occurs 2^s times")

# ---- 5. section 6.1: formal composition forces branch legality ---------------
def neutral_paths(r: int):
    """All graph paths of r blocks from S_0 back to S_0 that avoid the loop."""
    out = []

    def rec(S, path):
        if len(path) == r:
            if S == 0:
                out.append(tuple(path))
            return
        for a in (0, 1):
            if (S, a) == (0, 0):
                continue
            rec(TABLE[(S, a)][0], path + [(S, a)])

    rec(0, [])
    return out


n5 = n5_legal = 0
for r in range(2, 9):
    for path in neutral_paths(r):
        es = [TABLE[ed][1] for ed in path]
        l = sum(es)
        rho = 0
        for i, (S, a) in enumerate(path):
            _, e, B = TABLE[(S, a)]
            c = (power(M, e) if a else 0) ^ mul(X, B)
            rho ^= mul(1 << i, mul(power(M, sum(es[i + 1:])), c))
        for A in range(1, 1 << 9):
            num = mul(power(M, l), A) ^ rho
            Qf, rem = divmod2(num, 1 << r)
            S, P, legal = 0, A, True
            for (S_, a) in path:
                if S != S_ or P & 1 != a:
                    legal = False
                    break
                S, P = block(S, P)
            check((rem == 0) == legal, f"legality iff polynomial endpoint, r={r}")
            if legal:
                check(Qf == P, "endpoint formula x^r Q = m^l A + rho_P")
                n5_legal += 1
            n5 += 1
print(f"[5] section 6.1: {n5} (path, parameter) cases with r <= 8 and deg A <= 8; the formal endpoint is"
      f" a polynomial exactly on the {n5_legal} legal ones")

# ---- 6. section 6.3: multiplicities ------------------------------------------
def deriv(p: int) -> int:
    r, i = 0, 1
    p >>= 1
    while p:
        if p & 1 and i & 1:
            r |= 1 << (i - 1)
        p >>= 1
        i += 1
    return r


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, mod(a, b)
    return a


for j in range(1, 40, 2):
    inner = (1 << (2 * j)) ^ power(M, j)
    check(deriv(inner) == power(M, j - 1), "derivative of x^(2j)+m^j is m^(j-1)")
    check(gcd(inner, deriv(inner)) == 1 and gcd(inner, M) == 1, f"inner polynomial squarefree and prime to m, j={j}")
    for s in (1, 2, 4, 8):
        E = s * j
        if E <= 60:
            Dp = (1 << (2 * E)) ^ power(M, E)
            R_ = inner
            for _ in range(s.bit_length() - 1):
                R_ = mul(R_, R_)
            check(Dp == R_, "D = (x^(2j) + m^j)^s")
print("[6] section 6.3: D = (x^2j + m^j)^s with a squarefree inner factor prime to m, odd j < 40")

print("FAILURES:", len(FAIL))
sys.exit(1 if FAIL else 0)
