"""ONEGA1/03 run Q: third reading of BAIKAL1/06 Propositions 20, 21 and Theorem 22, and the
outcome of the ONEGA1/02 finder on the system (11, 0, 8), the family Y A^8.

Usage: python3 review_b06.py
"""
import sys

sys.path.insert(0, "../2026-12-16-oo01-ONEGA1-02-files")
from build_tables import build  # noqa: E402
from find_cert import find_rm, neutral_part, potential  # noqa: E402
from poly import deg, mod, mul  # noqa: E402

M = 0b111
FAIL = []


def check(c, what):
    if not c:
        FAIL.append(what)
        if len(FAIL) < 20:
            print("FAIL:", what)


def F(A):
    return A ^ (A >> 1) ^ (A >> 2)


def qof(d):
    q = 1
    while q <= d:
        q *= 2
    return q


sysd = build("m11q8", M, 8, 0b1011, 0)
states = [tuple(s) for s in sysd["states"]]
cells = {}
for key, (s2, e, B, u) in sysd["cells"].items():
    s, a = map(int, key.split(","))
    cells[(s, a)] = (s2, e, B)

# ---- Proposition 20: the table ----------------------------------------------
PRINTED = {(0, 0): {0: ((0, 0), 1, 0), 1: ((4, 11), 0, 0)}, (4, 11): {0: ((0, 0), 1, 1), 1: ((2, 11), 1, 2)},
           (2, 11): {0: ((6, 11), 0, 0), 1: ((7, 1003), 0, 0)}, (6, 11): {0: ((2, 11), 1, 0), 1: ((2, 10), 1, 3)},
           (7, 1003): {0: ((2, 11), 1, 1), 1: ((2, 10), 1, 2)}, (2, 10): {0: ((6, 10), 0, 0), 1: ((4, 11), 0, 0)},
           (6, 10): {0: ((2, 10), 1, 0), 1: ((2, 11), 1, 3)}}
mine = {states[s]: {a: (states[cells[(s, a)][0]],) + cells[(s, a)][1:] for a in (0, 1)} for s in range(len(states))}
check(mine == PRINTED, f"the seven-state table: built {mine}")
order = [(0, 0), (4, 11), (2, 11), (6, 11), (7, 1003), (2, 10), (6, 10)]
idx = {k: i for i, k in enumerate(order)}
C = {(idx[k], a): (idx[v[0]], v[1], v[2]) for k, row in mine.items() for a, v in row.items()}
PHI = [0, -1, 0, -1, -1, 0, -1]
for (s, a), (s2, e, B) in C.items():
    slack = (2 * e - 1) - (PHI[s2] - PHI[s])
    check(slack == (1 if (s, a) == (0, 0) else 0), f"potential on edge ({s},{a})")
print("[Q1] Proposition 20: the closure of Y A^8 has seven states and equals the printed table; the potential"
      " (0,-1,0,-1,-1,0,-1) is tight on every edge but the root loop")


def step_sym(s, p0, p1):
    if p1 & 1:
        raise ValueError
    s2, e, B = C[(s, p0 & 1)]
    q0, q1 = p0 >> 1, p1 >> 1
    if e:
        q0, q1 = mul(M, q0), mul(M, q1)
    return s2, q0 ^ B, q1


reader, exceptions = {}, []
for s in range(7):
    for w in range(4):
        if s == 0 and w & 1 == 0:
            continue
        st, q0, q1 = step_sym(s, w, 4)
        if st == 0 and q0 & 1 == 0:               # the second block would be the root loop
            st, r0, r1 = step_sym(st, q0, q1)
            exceptions.append((s, w & 1, w >> 1, r0, r1))
            continue
        st, q0, q1 = step_sym(st, q0, q1)
        check((q0, q1) == (F(w), M), f"two blocks from state {s}, digits {w & 1}{w >> 1}: A -> L(A), for every parameter")
        reader[(s, w & 1, w >> 1)] = st
check(exceptions == [(1, 0, 1, mul(M, 0b11), mul(M, M))], f"the only case whose second block is the root loop: {exceptions}")
print("[Q2] Proposition 20: two blocks send A to L(A), for every parameter (symbolic), from every state and digit pair"
      " whose two blocks avoid the root loop. One case does not avoid it: state 1 on the digits 0,1 goes to the root"
      " with an even parameter, and after the loop the parameter is m(1+x) + m^2 D, not L(A).")

# ---- Proposition 21: the reader ---------------------------------------------
READ = {0: {(1, 0): 0, (1, 1): 2}, 2: {(1, 0): 2, (1, 1): 5, (0, 0): 2, (0, 1): 5}, 5: {(1, 0): 0, (1, 1): 2, (0, 0): 5, (0, 1): 2}}
for s, row in READ.items():
    for (a, b), t in row.items():
        check(reader[(s, a, b)] == t, f"reader at state {s} on ({a},{b})")
print("[Q3] Proposition 21: the reader table on the states 0, 2, 5 is as printed")


# ---- Theorem 22 --------------------------------------------------------------
def sim(A):
    s, seen = 0, set()
    while True:
        if (s, A & 1) == (0, 0):
            return False
        if (s, A) in seen:
            return True
        seen.add((s, A))
        s2, e, B = C[(s, A & 1)]
        A = (mul(M, A >> 1) if e else A >> 1) ^ B
        s = s2


def clock(A):
    z, q = 0, qof(deg(A))
    for _ in range(3 * q + 1):
        if z == 0 and A & 1 == 0:
            return False
        z = READ[z][(A & 1, A >> 1 & 1)]
        A = F(A)
    return True


n = 0
for A in range(3, 1 << 14, 2):
    check(sim(A) == clock(A), f"Theorem 22 at {A}")
    n += 1
counts = []
for d in range(8, 19):
    counts.append(sum(clock(mul(M, Cc)) for Cc in range((1 << (d - 2)) | 1, 1 << (d - 1), 2)))
print(f"[Q4] Theorem 22: clock and reader against the seven-state table, {n} odd parameters of degree 1..13;"
      f" captured odd entries for d = 8..18: {counts}")
check(counts == [9, 20, 29, 46, 123, 240, 436, 906, 545, 1727, 2324], "the counts of BAIKAL1/06 section 3")

# ---- the ONEGA1/02 finder on this system --------------------------------------
gain = {ed: 2 * C[ed][1] - 1 for ed in C}
lower, neg = potential(7, C, gain, +1)
upper, pos = potential(7, C, gain, -1)
N, comp = neutral_part(7, C, gain, lower, +1)
cert, rep = find_rm(M, 7, C, N, 0)
print("[Q5] finder: lower potential", lower, "; upper potential:", upper, "; neutral edges:", len(N))
for line in rep:
    print("     RM:", line)
print("     certificate:", cert)
print("FAILURES:", len(FAIL))
sys.exit(1 if FAIL else 0)
