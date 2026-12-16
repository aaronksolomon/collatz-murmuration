"""ONEGA1/02 run C: independent check of the tables and certificates.

Usage: python3 check_cert.py systems.json certs.json

Imports nothing from the builder or the finder. A polynomial over F_2 is a
frozenset of exponents here. A symbolic value is a pair (p0, p1) standing for
p0 + p1 * G with G an unknown polynomial.
"""
import itertools
import json
import sys

FAIL = []


def check(cond, what):
    if not cond:
        FAIL.append(what)
        print("   FAIL:", what)


def P(mask):
    return frozenset(i for i in range(mask.bit_length()) if mask >> i & 1)


def pdeg(p):
    return max(p) if p else -1


def padd(p, q):
    return p ^ q


def pmul(p, q):
    r = set()
    for i in p:
        for j in q:
            r ^= {i + j}
    return frozenset(r)


def ppow(p, n):
    r = frozenset({0})
    for _ in range(n):
        r = pmul(r, p)
    return r


def pshift(p, k):
    """p / x^k, which must be exact."""
    if any(i < k for i in p):
        raise ValueError("not divisible by a power of x")
    return frozenset(i - k for i in p)


def pmod(p, q):
    p, dq = set(p), pdeg(q)
    while p and max(p) >= dq:
        s = max(p) - dq
        p ^= {i + s for i in q}
    return frozenset(p)


def pfrob(p, q):
    return frozenset(q * i for i in p)


ONE, XX, TT = frozenset({0}), frozenset({1}), frozenset({0, 1})


def Hstep(h, M):
    if 0 not in h:
        return pshift(pmul(M, h), 1), 1
    return pshift(padd(h, TT), 1), 0


def block_sym(M, cells, s, p0, p1):
    """One block on p0 + p1*G; the digit must be decided by p0."""
    if 0 in p1:
        raise ValueError("digit not decided")
    a = 1 if 0 in p0 else 0
    s2, e, B = cells[(s, a)]
    q0 = pshift(padd(p0, ONE) if a else p0, 1)
    q1 = pshift(p1, 1)
    if e:
        q0, q1 = pmul(M, q0), pmul(M, q1)
    return s2, padd(q0, B), q1, (s, a), e


def check_table(name, sysd):
    M, q, K = P(sysd["M"]), sysd["q"], P(sysd["K"])
    states = [(j, P(b)) for j, b in sysd["states"]]
    cells = {}
    for key, (s2, e, B, u) in sysd["cells"].items():
        s, a = map(int, key.split(","))
        cells[(s, a)] = (s2, e, P(B))
        j, beta = states[s]
        j2, beta2 = states[s2]
        c = padd(beta, pmul(K, ppow(M, j))) if a else beta
        uu = 0
        for _ in range(q):
            c, b = Hstep(c, M)
            uu += b
        check(uu == u and j + u == j2 + q * e, f"{name} cell {key}: u and j + u = j' + q e")
        check(c == padd(beta2, pmul(pmul(K, ppow(M, j2)), pfrob(P(B), q))), f"{name} cell {key}: endpoint")
    return M, cells


def check_potential(name, M, cells, cert):
    dM = pdeg(M)
    gain = {ed: cells[ed][1] * dM - 1 for ed in cells}
    N = [tuple(e) for e in cert["neutral_edges"]]
    if "potential" in cert:
        phi, kind = cert["potential"]["phi"], cert["potential"]["kind"]
        for ed, (s2, e, B) in cells.items():
            red = gain[ed] - (phi[s2] - phi[ed[0]])
            check(red >= 0 if kind == "lower" else red <= 0, f"{name}: potential on edge {ed}")
            if ed in N:
                check(red == 0, f"{name}: neutral edge {ed} is tight")
        # every neutral edge lies on a cycle of neutral edges
        for (s, a) in N:
            seen, todo = set(), [cells[(s, a)][0]]
            while todo:
                v = todo.pop()
                if v in seen:
                    continue
                seen.add(v)
                todo += [cells[ed][0] for ed in N if ed[0] == v]
            check(s in seen, f"{name}: neutral edge {(s, a)} is on a neutral cycle")
        # every other edge is on no cycle of gain zero: it has positive reduced gain, or
        # leaves its strongly connected component of tight edges (checked as: no tight path back)
        tight = [ed for ed in cells if gain[ed] - (phi[cells[ed][0]] - phi[ed[0]]) == 0]
        for ed in cells:
            if ed in N or ed not in tight:
                continue
            seen, todo = set(), [cells[ed][0]]
            while todo:
                v = todo.pop()
                if v in seen:
                    continue
                seen.add(v)
                todo += [cells[e2][0] for e2 in tight if e2[0] == v]
            check(ed[0] not in seen, f"{name}: tight edge {ed} outside N is on no tight cycle")
    if "negative_cycle" in cert:
        cyc = [tuple(e) for e in cert["negative_cycle"]]
        for (ed, nxt) in zip(cyc, cyc[1:] + cyc[:1]):
            check(cells[ed][0] == nxt[0], f"{name}: negative cycle is a closed walk at {ed}")
        check(sum(gain[ed] for ed in cyc) < 0, f"{name}: negative cycle has negative gain")
    return gain, N


def check_countdown(name, M, cells, cd):
    cyc = [tuple(e) for e in cd["cycle"]]
    r = len(cyc)
    for (ed, nxt) in zip(cyc, cyc[1:] + cyc[:1]):
        check(cells[ed][0] == nxt[0], f"{name}: countdown cycle closed at {ed}")
    # one lap on c + x^r G: the result must be c + M^l G when c is the periodic polynomial
    if cd["c"] is not None:
        c = P(cd["c"])
        s, p0, p1, l = cyc[0][0], c, frozenset({r}), 0
        for ed in cyc:
            s, p0, p1, used, e = block_sym(M, cells, s, p0, p1)
            check(used == ed, f"{name}: the periodic point follows the cycle at {ed}")
            l += e
        check(p0 == c and p1 == ppow(M, l), f"{name}: one lap sends c + x^r G to c + M^l G")
        # so the x-valuation of A - c falls by one per block on the cycle: per block,
        # c + x G -> c' + M^e G, checked edge by edge
        s, cc = cyc[0][0], c
        for ed in cyc:
            s2, q0, q1, used, e = block_sym(M, cells, s, cc, XX)
            check(q1 == (M if e else ONE), f"{name}: countdown by one on {ed}")
            s, cc = s2, q0
    D = padd(frozenset({r}), ppow(M, sum(cells[ed][1] for ed in cyc)))
    check(D == P(cd["D"]), f"{name}: determinant of the countdown cycle")


def check_rm(name, M, cells, N, rm):
    k, E, root = rm["k"], rm["E"], rm["root"]
    sect = rm["section"]
    cls = {int(s): c for s, c in rm["classes"].items()}
    words = {w: P(c) for w, c in rm["words"].items()}
    tau = {}
    for key, t in rm["tau"].items():
        c, w = key.split(",")
        tau[(int(c), w)] = t
    check(root in sect and cls[root] == 0 and [s for s in sect if cls[s] == 0] == [root],
          f"{name}: the root is alone in class 0")
    ME = ppow(M, E)
    for s in sect:
        for bits in itertools.product("01", repeat=k):
            w = "".join(bits)
            p0 = frozenset(i for i, b in enumerate(w) if b == "1")
            st, p1, neutral = s, frozenset({k}), True
            for _ in range(k):
                st, p0, p1, used, e = block_sym(M, cells, st, p0, p1)
                neutral = neutral and used in N
            if neutral:
                check(st in sect, f"{name}: section closed at state {s}, word {w}")
                check(w in words and p0 == words[w] and p1 == ME,
                      f"{name} C1: state {s}, word {w}: A -> c_w + M^E D")
                check(tau[(cls[s], w)] == cls[st], f"{name} C2: class move at state {s}, word {w}")
            else:
                check(tau[(cls[s], w)] is None, f"{name} C2: kill at state {s}, word {w}")
    check(k == E * pdeg(M), f"{name} C3: k = E deg M")
    res = [pmod(c, ME) for c in words.values()]
    check(len(set(res)) == len(res) and all(pdeg(c) < k for c in words.values()),
          f"{name} C3: residues c_w mod M^E distinct, deg c_w < k")
    ncls = len(set(cls.values()))
    for w in words:
        tg = [tau[(c, w)] for c in range(ncls) if tau[(c, w)] is not None]
        check(len(tg) == len(set(tg)), f"{name} C4: classes move injectively on word {w}")
    for (c, w), t in tau.items():
        if t == 0:
            check(pmod(words[w], M) != frozenset(), f"{name} C5: arrival at the root from class {c} on {w} has nonzero residue")


# ---- exhaustive confirmation, with integers ---------------------------------
def imul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def run_entries(sysd, N, dmax):
    M = sysd["M"]
    cells = {}
    for key, (s2, e, B, u) in sysd["cells"].items():
        s, a = map(int, key.split(","))
        cells[(s, a)] = (s2, e, B)
    Nset = set(N)
    rows = []
    for d in range(pdeg(P(M)), dmax + 1):
        released = captured = undecided = worst = 0
        first = None
        lo = 1 << (d - pdeg(P(M)))
        for C in range(lo, 2 * lo):
            A0 = imul(M, C)
            s, A, n, seen = 0, A0, 0, set()
            while True:
                ed = (s, A & 1)
                if ed not in Nset:
                    released += 1
                    worst = max(worst, n)
                    break
                if (s, A) in seen:
                    captured += 1
                    first = A0 if first is None else first
                    break
                if n > 20000:
                    undecided += 1
                    break
                seen.add((s, A))
                s2, e, B = cells[ed]
                A = (imul(M, A >> 1) if e else A >> 1) ^ B
                s = s2
                n += 1
        rows.append((d, released, captured, undecided, worst, first))
    return rows


def main():
    systems = json.load(open(sys.argv[1]))
    certs = json.load(open(sys.argv[2]))
    for name in ["xp1", "x2p1", "m35", "m7", "m107", "m403", "m11"]:
        sysd, cert = systems[name], certs[name]
        before = len(FAIL)
        M, cells = check_table(name, sysd)
        gain, N = check_potential(name, M, cells, cert)
        for cd in cert.get("countdowns", []):
            check_countdown(name, M, cells, cd)
        if "rm" in cert:
            check_rm(name, M, cells, N, cert["rm"])
        parts = ["table"] + (["potential"] if "potential" in cert else []) \
            + (["negative cycle"] if "negative_cycle" in cert else []) \
            + (["countdown"] if cert.get("countdowns") else []) + (["RM certificate"] if "rm" in cert else [])
        print(f"== {name}: checked {', '.join(parts)}: {'ok' if len(FAIL) == before else 'FAILED'}")
        if name != "xp1":
            dmax = 14
            print("   entries (root, M*C) by degree: (degree, released, captured, undecided, longest release in blocks, least captured entry)")
            for row in run_entries(sysd, N, dmax):
                print("  ", row)
    print("FAILURES:", len(FAIL))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
