"""ONEGA1 run V1: third reading of BAIKAL1/01 Lemma 1, Proposition 2, Lemma 3,
Theorem 4, with the restrictions of TAHOE1/02 sections 5.1-5.5.

Usage: python3 v1_nonreturn.py PATH_TO_BAIKAL1_01_WORK_MD

Identities claimed for every parameter are checked with a symbolic remainder:
a value is carried as c + P*G with c, P explicit polynomials and G an unknown
polynomial, and a step of H is taken only when x | P, so that the branch is
decided by c alone. Exhaustive low-degree checks by direct iteration, which
do not use the table at all, are run in addition and are labelled as such.
"""
import sys

from gf2 import (H, KAPPA, M, T, Tm, at_one, deg, exact_div, mod, mul,
                 parse_tex_poly, power, spread)

FAIL = []


def check(cond: bool, what: str) -> None:
    if not cond:
        FAIL.append(what)
        print("FAIL:", what)


ALPHA = [mul(KAPPA, power(M, j)) for j in range(4)]
J = [1, 0, 2, 0, 2, 3]
BETA = [0, 0b110, 0b1011, 0b100, 0b100, 0b101000]
PHI = [0, 1, 0, 1, 0, -1]
CS = [5, 7, 7, 7, 7, 5]
EPS = [1, 1, 0, 0, 0, 1]
# (S, a) -> (S', e, B, u, branches), typed from BAIKAL1/01 section 2.
TABLE = {
    (0, 0): (0, 1, 0, 4, "1111"), (0, 1): (1, 1, 2, 3, "0111"),
    (1, 0): (0, 0, 0, 1, "1000"), (1, 1): (2, 0, 0, 2, "0110"),
    (2, 0): (1, 1, 1, 2, "0110"), (2, 1): (3, 1, 2, 2, "1010"),
    (3, 0): (4, 0, 0, 2, "1100"), (3, 1): (0, 0, 0, 1, "0001"),
    (4, 0): (3, 1, 0, 2, "1100"), (4, 1): (5, 0, 0, 1, "0010"),
    (5, 0): (2, 1, 1, 3, "1110"), (5, 1): (0, 1, 2, 2, "0101"),
}


def pair(S: int, A: int) -> int:
    return mul(ALPHA[J[S]], spread(A, 4)) ^ BETA[S]


def Hsym(c: int, P: int) -> tuple[int, int, int]:
    """One step of H on c + P*G for unknown G; legal only if x | P."""
    if P & 1:
        raise ValueError("branch not decided by the constant part")
    if c & 1 == 0:
        return mul(M, c) >> 1, mul(M, P) >> 1, 1
    return (c ^ T) >> 1, P >> 1, 0


def block(S: int, A: int) -> tuple[int, int]:
    a = A & 1
    S2, e, B, _, _ = TABLE[(S, a)]
    A1 = A >> 1
    return S2, (mul(M, A1) if e else A1) ^ B


# ---- 0. constants ---------------------------------------------------------
check(ALPHA == [0b1101, 0b100011, 0b11101001, 0b1010011111],
      "alpha_0..alpha_3 as displayed")
check(M ^ mul(T, T) ^ 0b10 == 0, "m + t^2 + x = 0")
check(ALPHA[1] == (1 << 5) ^ T, "alpha_1 = x^5 + t")

# ---- 1. the coordinate h = t^2 f + 1 conjugates T_m to H -------------------
n1 = 0
for f in range(1 << 15):
    h = mul(mul(T, T), f) ^ 1
    check(H(h)[0] == mul(mul(T, T), Tm(f)) ^ 1, f"conjugacy at f={f}")
    n1 += 1
print(f"[1] h=t^2 f+1 conjugates T_m to H: {n1} polynomials f of degree <= 14")

# ---- 2. Lemma 1, symbolically for each n <= 8 and every c of degree < 10 ---
n2 = 0
for n in range(1, 9):
    for c in range(1 << 10):
        cc, P, u = c, 1 << n, 0
        direct, du = c, 0
        for _ in range(n):
            cc, P, b = Hsym(cc, P)
            u += b
            direct, db = H(direct)
            du += db
        check(cc == direct and u == du and P == power(M, u),
              f"Lemma 1 at c={c}, n={n}")
        n2 += 1
print(f"[2] Lemma 1: H^n(c + x^n G) = H^n(c) + m^u G with G symbolic: {n2} pairs (c, n)")

# ---- 3. Proposition 2: the twelve rows, for every parameter ----------------
for (S, a), (S2, e, B, u, br) in sorted(TABLE.items()):
    j = J[S]
    c = BETA[S] ^ (ALPHA[j] if a else 0)
    P = mul(1 << 4, ALPHA[j])            # [S, a + x A1] = c + x^4 alpha_j * A1^4
    uu, bb = 0, ""
    for _ in range(4):
        c, P, b = Hsym(c, P)
        uu += b
        bb += str(b)
    # target: alpha_j'(m^e A1 + B)^4 + beta' = (alpha_j' B^4 + beta') + alpha_j' m^{4e} * A1^4
    tc = mul(ALPHA[J[S2]], spread(B, 4)) ^ BETA[S2]
    tP = mul(ALPHA[J[S2]], power(M, 4 * e))
    check(c == tc and P == tP, f"Prop 2 row ({S},{a}): symbolic identity")
    check(uu == u and bb == br, f"Prop 2 row ({S},{a}): u and branch word")
    check(j + u == J[S2] + 4 * e, f"Prop 2 row ({S},{a}): j + u = j' + 4e")
print("[3] Proposition 2: twelve rows hold for every parameter (symbolic remainder A1^4)")

# ---- 3b. the printed four-step orbits, read from the published file --------
src = open(sys.argv[1], encoding="utf-8").read().split("\n")
rows = [l for l in src if l.startswith("| $S_") and r"\to" in l]
check(len(rows) == 12, "twelve printed orbit rows found")
n3 = 0
for l in rows:
    cells = [c.strip() for c in l.strip().strip("|").split("|")]
    S = int(cells[0].strip("$")[2])
    a = int(cells[1])
    orbit = [parse_tex_poly(p) for p in cells[2].strip("$").split(r"\to")]
    check(len(orbit) == 5, f"printed row ({S},{a}) has five polynomials")
    check(orbit[0] == BETA[S] ^ (ALPHA[J[S]] if a else 0), f"printed start ({S},{a})")
    br = ""
    for i in range(4):
        img, b = H(orbit[i])
        br += str(b)
        check(img == orbit[i + 1], f"printed orbit ({S},{a}) step {i}")
        n3 += 1
    check(br == cells[3] and int(cells[4]) == TABLE[(S, a)][3], f"printed branches ({S},{a})")
    check(int(cells[6]) == TABLE[(S, a)][1] and int(cells[8].strip("$")[2]) == TABLE[(S, a)][0],
          f"printed e and S' ({S},{a})")
    check(parse_tex_poly(cells[7].strip("$")) == TABLE[(S, a)][2], f"printed B ({S},{a})")
print(f"[3b] every polynomial printed in the table of section 2: {n3} steps of H, 12 rows")

# ---- 3c. table-free check: direct H^4 on the cosets, all A of degree <= 13 -
n3c = 0
for S in range(6):
    for A in range(1 << 14):
        h = pair(S, A)
        for _ in range(4):
            h, _ = H(h)
        S2, A2 = block(S, A)
        check(h == pair(S2, A2), f"direct H^4 at ({S},{A})")
        n3c += 1
print(f"[3c] direct four steps of H against the table: {n3c} pairs, deg A <= 13")

# ---- 4. Lemma 3 -----------------------------------------------------------
for (S, a), (S2, e, B, u, br) in sorted(TABLE.items()):
    gain = (2 * e - 1) - (PHI[S2] - PHI[S])
    check(gain == (1 if (S, a) == (0, 0) else 0), f"Lemma 3 gain on edge ({S},{a})")
    check(B == 0 or e == 1, f"B != 0 only with e = 1 on ({S},{a})")
    check(deg(B) <= 1, "deg B <= 1")
for S in range(6):
    check(3 + 2 * J[S] + 4 * PHI[S] == CS[S], f"c_S for state {S}")
    check(deg(BETA[S]) <= 5, "deg beta <= 5")
n4 = 0
for S in range(6):
    for A in range(2, 1 << 14):          # deg A >= 1
        S2, A2 = block(S, A)
        d = (deg(A2) - PHI[S2]) - (deg(A) - PHI[S])
        check(d == (1 if S == 0 and A & 1 == 0 else 0), f"potential at ({S},{A})")
        check(deg(pair(S, A)) == 4 * (deg(A) - PHI[S]) + CS[S], f"degree formula at ({S},{A})")
        if deg(A) - PHI[S] >= 2:          # TAHOE1/02 5.2: U_2 is forward invariant
            check(A2 != 0 and deg(A2) - PHI[S2] >= 2, f"U_2 invariance at ({S},{A})")
        n4 += 1
print(f"[4] Lemma 3 and invariance of U_2: edge table, and {n4} pairs with 1 <= deg A <= 13")
# the potential is forced: neutral edges determine phi up to a constant
phi = {0: 0}
changed = True
while changed:
    changed = False
    for (S, a), (S2, e, B, u, br) in TABLE.items():
        if (S, a) == (0, 0):
            continue
        g = 2 * e - 1
        if S in phi and S2 not in phi:
            phi[S2] = phi[S] + g
            changed = True
        if S2 in phi and S not in phi:
            phi[S] = phi[S2] - g
            changed = True
check([phi[s] for s in range(6)] == PHI, "phi is forced by the eleven neutral edges")
for (S, a), (S2, e, B, u, br) in TABLE.items():
    if (S, a) != (0, 0):
        check(phi[S2] - phi[S] == 2 * e - 1, "neutral edges consistent with forced phi")
print("[4b] phi is determined up to a constant by the eleven neutral edges, and they are consistent")

# ---- 5. uniqueness of the representation (TAHOE1/02 5.2) -------------------
seen = {}
coinc = []
for S in range(6):
    for A in range(1 << 12):
        h = pair(S, A)
        if h in seen:
            coinc.append((seen[h], (S, A)))
        else:
            seen[h] = (S, A)
check(sorted(coinc) == [((1, 1), (2, 0)), ((3, 0), (4, 0))],
      f"coincidences among pairs with deg A <= 11: {coinc}")
print(f"[5] the map (S, A) -> [S, A] on all A of degree <= 11: coincidences {coinc}")

# ---- 6. native-domain filter (TAHOE1/02 5.4) -------------------------------
t2 = mul(T, T)
n6 = 0
for S in range(6):
    for A in range(1 << 12):
        check((mod(pair(S, A), t2) == 1) == (at_one(A) == EPS[S]), f"native filter at ({S},{A})")
        n6 += 1
for (S, a), (S2, e, B, u, br) in TABLE.items():
    # A'(1) = A(1) + a + B(1) since m(1) = 1; the filter is preserved on each row
    check((EPS[S] ^ a ^ at_one(B)) == EPS[S2], f"filter preserved on edge ({S},{a})")
print(f"[6] [S,A] = 1 mod t^2 iff A(1) = eps_S: {n6} pairs; preserved on all twelve edges")

# ---- 7. Theorem 4 ----------------------------------------------------------
b = 0b1110101
a_ = 0b1000111
hb = mul(t2, b) ^ 1
check(hb == mul(KAPPA, 1 << 5), "h_b = kappa x^5")
h1, br = H(hb)
check(br == 1 and h1 == pair(0, 0b10), "H(h_b) = [S_0, x]")
check(Tm(a_) == mul(0b10, b) and Tm(mul(0b10, b)) == b, "a -> xb -> b")
check(block(0, 0b10) == (0, M), "[S_0, x] -> [S_0, m] by the loop")
# the transducer against direct iteration, 3000 blocks; then 200000 blocks
S, A, h = 0, 0b10, h1
for k in range(3000):
    for _ in range(4):
        h, _ = H(h)
    S, A = block(S, A)
    check(h == pair(S, A), f"orbit of b against the transducer at block {k}")
S, A = 0, 0b10
mindeg, loops, NB = None, 0, 200000
for k in range(1, NB + 1):
    loops += (S == 0 and A & 1 == 0)
    S, A = block(S, A)
    psi = deg(A) - PHI[S]
    check(psi >= 2 and deg(A) >= 1, f"Psi >= 2 at block {k}")
    d = 4 * psi + CS[S]
    mindeg = d if mindeg is None else min(mindeg, d)
    if k < 4000:
        check(psi == 1 + loops, "Psi = 1 + number of loops")
print(f"[7] Theorem 4: h_b = kappa x^5, H(h_b) = [S_0,x]; least sampled degree over "
      f"{NB} blocks after the start is {mindeg}; loops taken {loops}; final deg A = {deg(A)}")

# ---- 8. first-return lemma (TAHOE1/02 5.5), exhaustive ---------------------
n8 = 0
maxblocks = 0
for A in range(1, 1 << 15):
    S, Q = block(0, A)
    k = 1
    while S != 0:
        S, Q = block(S, Q)
        k += 1
        if k > 10000:
            check(False, f"no return from (S_0,{A})")
            break
    maxblocks = max(maxblocks, k)
    if A & 1:
        check(deg(Q) == deg(A), f"odd first return preserves degree at {A}")
    else:
        check(k == 1 and Q == mul(M, A >> 1), f"even parameter takes the loop at {A}")
    n8 += 1
print(f"[8] every (S_0, A), 0 <= deg A <= 14, returns to S_0: {n8} parameters, "
      f"longest first return {maxblocks} blocks")

print("FAILURES:", len(FAIL))
sys.exit(1 if FAIL else 0)
