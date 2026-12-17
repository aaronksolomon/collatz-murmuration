"""ONEGA1/03 run A: the structure of the base x^3+x+1 without the root loop.

Usage: python3 structure.py SYSTEMS_JSON

The table is the eight-state one built by closure in ONEGA1/02 (run T) and
checked cell by cell there (run C). Edge (s, a) -> (s', e, B): A' = m^e (A+a)/x + B.
"""
import json
import sys

from poly import deg, mod, mul

M, X = 0b111, 0b10
FAIL = []


def check(c, what):
    if not c:
        FAIL.append(what)
        print("FAIL:", what)


sysd = json.load(open(sys.argv[1]))["m11"]
CELLS = {}
for key, (s2, e, B, u) in sysd["cells"].items():
    s, a = map(int, key.split(","))
    CELLS[(s, a)] = (s2, e, B)
LOOP = (0, 0)

# ---- 1. a potential on the graph without the root loop ----------------------
gain = {ed: 2 * CELLS[ed][1] - 1 for ed in CELLS}
phi = {0: 0}
edges = [ed for ed in CELLS if ed != LOOP]
# longest-path potential: phi(s') >= phi(s) + g on every edge (upper potential), least solution from the root
for _ in range(20):
    changed = False
    for (s, a) in edges:
        s2 = CELLS[(s, a)][0]
        if s in phi and (s2 not in phi or phi[s2] < phi[s] + gain[(s, a)]):
            phi[s2] = phi[s] + gain[(s, a)]
            changed = True
    if not changed:
        break
check(not changed, "the longest-path iteration converges: no cycle of positive gain without the loop")
PHI = [phi[s] for s in range(8)]
red = {ed: gain[ed] - (PHI[CELLS[ed][0]] - PHI[ed[0]]) for ed in CELLS}
check(all(red[ed] <= 0 for ed in edges), "upper potential on every edge but the loop")
nontight = sorted(ed for ed in edges if red[ed] != 0)
print("[1] potential phi =", PHI, "; reduced gain of the root loop:", red[LOOP],
      "; edges other than the loop that are not tight:", [(ed, red[ed]) for ed in nontight])
TIGHT = sorted(ed for ed in edges if red[ed] == 0)
# strongly connected in tight edges
reach = {s: {s} for s in range(8)}
for _ in range(8):
    for (s, a) in TIGHT:
        reach[s] |= reach[CELLS[(s, a)][0]]
    for s in range(8):
        for t in list(reach[s]):
            reach[s] |= reach[t]
check(all(reach[s] == set(range(8)) for s in range(8)), "the tight edges are strongly connected")
print("    tight edges:", len(TIGHT), "; strongly connected: yes; so each lies on a cycle of gain zero")
# in-degree: tight edges with e = 0 into each state (these merge for every parameter)
for s2 in range(8):
    src0 = [ed for ed in TIGHT if CELLS[ed][0] == s2 and CELLS[ed][1] == 0]
    src1 = [(ed, CELLS[ed][2]) for ed in TIGHT if CELLS[ed][0] == s2 and CELLS[ed][1] == 1]
    print(f"    into state {s2}: tight sources with e=0 {src0}; with e=1 (edge, B) {src1}")


# ---- 2. the section {0, 2, 5}: first returns, for every parameter ------------
def F(A):
    return A ^ (A >> 1) ^ (A >> 2)


def step_sym(s, p0, p1):
    """One block on p0 + p1*D, D unknown; the digit must be decided by p0."""
    if p1 & 1:
        raise ValueError("digit not decided")
    a = p0 & 1
    s2, e, B = CELLS[(s, a)]
    q0, q1 = p0 >> 1, p1 >> 1
    if e:
        q0, q1 = mul(M, q0), mul(M, q1)
    return s2, q0 ^ B, q1, (s, a)


SECT = (0, 2, 5)
rows = []
for s in SECT:
    for w in range(16):                       # A = w + x^4 D, w of degree < 4
        st, p0, p1, used, n = s, w, 1 << 4, [], 0
        outcome = None
        while outcome is None:
            if p1 & 1:
                outcome = "undecided"
                break
            ed = (st, p0 & 1)
            if ed == LOOP:
                outcome = "loop"
                break
            st, p0, p1, e_ = step_sym(st, p0, p1)
            used.append(e_)
            n += 1
            if e_ == (6, 0):
                outcome = "drop"
                break
            if st in SECT:
                outcome = "return"
        rows.append((s, w, outcome, n, st, p0, p1))
        if outcome == "return":
            # expected: F^(n/2)(A) with A = w + x^4 D:  F^j(w) + x^(4-2j) m^j D
            j = n // 2
            fw = w
            fp = 1 << 4
            for _ in range(j):
                fw, fp = F(fw), mul(M, fp) >> 2
            check(n % 2 == 0 and (p0, p1) == (fw, fp), f"return from ({s}, w={w:04b}): parameter is F^{j}(A)")
        if outcome == "drop":
            # expected: (0, m*floor(A/x^3) + 1), three blocks, from state 2 on low digits 1,1,0
            check(s == 2 and w & 7 == 0b011 and n == 3 and st == 0, f"drop from ({s}, w={w:04b})")
            check((p0, p1) == (mul(M, w >> 3) ^ 1, mul(M, (1 << 4) >> 3)), "drop map A -> m*floor(A/x^3) + 1")
        if outcome == "loop":
            check(s == 0 and w & 1 == 0 and n == 0, "the loop is taken at the root on an even parameter only")
        check(outcome != "undecided", f"({s}, w={w:04b}) decided by four digits")
print("[2] first returns to the section {0,2,5}; A = a0 + a1 x + a2 x^2 + a3 x^3 + x^4 D; digits shown as a0a1a2a3")
summary = {}
for (s, w, outcome, n, st, p0, p1) in rows:
    bits = format(w, "04b")[::-1]
    # shortest determining prefix: group
    key = (s, outcome, n, st if outcome != "loop" else None)
    summary.setdefault(key, []).append(bits)
for key in sorted(summary, key=lambda k: (k[0], k[2], str(k[3]))):
    s, outcome, n, st = key
    print(f"    from {s}: digits {sorted(summary[key])} -> {outcome}" + (f" to state {st} after {n} blocks" if outcome != "loop" else ""))

# ---- 3. the reduced model against the transducer ----------------------------
# flag states 0, 2, 5 and 9 (= "2 after 111": one paired step done, one to go)
def reduced_fate(A, limit=1 << 20):
    """Fate of the entry (0, A) under the reduced model: ('released' | 'captured', paired steps, drops, level)."""
    z, steps, drops = 0, 0, 0
    seen = {}
    while True:
        a0, a1, a2 = A & 1, A >> 1 & 1, A >> 2 & 1
        if (z, A) in seen:
            return "captured", steps, drops, deg(A)
        seen[(z, A)] = steps
        if z == 0:
            if a0 == 0:
                return "released", steps, drops, deg(A)
            z = 2 if a1 else 0
        elif z == 5:
            z = (5, 0, 2, 2)[a0 + 2 * a1]           # digits a0a1: 00->5, 10->0, 01->2, 11->2
        elif z == 2:
            if a0 == 0:
                z = 5 if a1 else 2
            elif a1 == 0:
                z = 2
            elif a2 == 0:                           # drop
                A = mul(M, A >> 3) ^ 1
                z, drops = 0, drops + 1
                steps += 1
                continue
            else:
                z = 9
        else:                                       # z == 9: digits are (1, a1)
            check(a0 == 1, "at the intermediate state the parameter is odd")
            z = 2 if a1 else 0
        A = F(A)
        steps += 1


def block(s, A):
    s2, e, B = CELLS[(s, A & 1)]
    return s2, (mul(M, A >> 1) if e else A >> 1) ^ B


def full_fate(A):
    s, seen, n = 0, set(), 0
    while True:
        if (s, A & 1) == LOOP:
            return "released", n
        if (s, A) in seen:
            return "captured", n
        seen.add((s, A))
        s, A = block(s, A)
        n += 1


counts = {}
for d in range(2, 17):
    cap = 0
    for C in range(1 << (d - 2), 1 << (d - 1)):
        A = mul(M, C)
        f1 = reduced_fate(A)
        f2 = full_fate(A)
        check(f1[0] == f2[0], f"reduced model and transducer agree at entry {A}")
        cap += f1[0] == "captured"
    counts[d] = cap
print("[3] the reduced model (flag in {0,2,5,2*}, parameter moved by F, one drop rule) gives the same fate as the"
      " transducer for every entry of degree 2..16; captured:", [counts[d] for d in range(2, 17)])

# ---- 4. the parity sequence determines the other columns ---------------------
import random
random.seed(1)
n4 = 0
for d in list(range(2, 40)) + [63, 64, 65, 100, 127, 128, 200]:
    q, r = 1, 0
    while q <= d:
        q, r = q * 2, r + 1
    for _ in range(20):
        A = random.getrandbits(d) | (1 << d)
        orb = [A]
        for _ in range(q - 1):
            orb.append(F(orb[-1]))
        check(F(orb[-1]) == A, "F^q = 1 on degree d")
        c = [[o >> i & 1 for o in orb] for i in range(4)]
        for i in range(3):
            for k in range(q):
                v = 0
                for j in range(r):
                    v ^= c[i][k] ^ c[i][(k + (1 << j)) % q]
                check(v == c[i + 1][k], f"column {i+1} = omega * column {i} at degree {d}")
        # order of vanishing: Delta^(d+1) c0 = 0 and Delta^d c0 != 0
        seq = c[0][:]
        for _ in range(d):
            seq = [seq[k] ^ seq[(k + 1) % q] for k in range(q)]
        check(any(seq), "Delta^d c0 != 0")
        seq = [seq[k] ^ seq[(k + 1) % q] for k in range(q)]
        check(not any(seq), "Delta^(d+1) c0 = 0")
        n4 += 1
print(f"[4] {n4} random parameters, degrees 2..200: digit i+1 at time k is the sum over j < r of"
      " (digit i at time k + digit i at time k + 2^j); Delta^(d+1) of the parity sequence vanishes and Delta^d does not")
print("FAILURES:", len(FAIL))
sys.exit(1 if FAIL else 0)
