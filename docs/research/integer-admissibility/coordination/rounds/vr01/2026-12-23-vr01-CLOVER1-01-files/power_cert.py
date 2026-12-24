"""CLOVER1, VR01, run 8. An independent certificate for the power class of COPPER1/03 Theorem 2:
for each of the 40 bases, a finite set V of nonnegative rational vectors, containing e_x, such that
for b = 0, 1 and every y in V, (M_b y)/rho dominates coordinatewise a convex combination of V, rho = 6/5.
Then P = conv(V) + R_{>=0}^dim is mapped into itself by M_b / rho, so v_n / rho^L lies in P and
s_h(x^n) = 1 . v_n >= rho^L * min_{y in V} 1 . y for every n >= 1, L = floor(log2 n).

Construction (CLOVER1's own, from the statement; the author's runs 6, 7 not opened): breadth first from e_x;
an image dominating a node is in P; otherwise a floating LP maximises the common slack t;
only nodes vanishing where the image vanishes enter, with the slack required on its support;
if t > 1e-7 the weights are rounded to rationals and the inclusion is checked exactly, else the image, with coordinates below 1/20 of its total set to zero
(sound: P is closed upward; done only when the total stays at least the claimed constant), is tried
again and otherwise becomes a node. Every inclusion is rechecked exactly at the end against the final V.
Matrices: v_(2p+b)[d] = sum_c v_p[c] * #{d among the two base-h digits of x^b c^2} (work file section 2).
Usage: python3 -I power_cert.py [MAXNODES]
"""

import sys
from fractions import Fraction as Fr

from scipy.optimize import linprog

RHO_INV = Fr(5, 6)
CLOCKS = {0b100, 0b101, 0b1000, 0b1001, 0b1111, 0b10000, 0b10001, 0b100000, 0b100001, 0b110011}
SLOW = {0b110, 0b111, 0b10010, 0b10011, 0b10100, 0b10101, 0b10110, 0b10111, 0b11110, 0b11000}


def pmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdivmod(a: int, h: int) -> tuple[int, int]:
    dh = h.bit_length() - 1
    q = 0
    while a and a.bit_length() - 1 >= dh:
        s = a.bit_length() - 1 - dh
        q |= 1 << s
        a ^= h << s
    return q, a


def name(a: int) -> str:
    t = []
    for e in range(a.bit_length() - 1, -1, -1):
        if a >> e & 1:
            t.append("1" if e == 0 else "x" if e == 1 else f"x^{e}")
    return "+".join(t)


Vec = tuple[Fr, ...]


TAU = Fr(1, 20)


def dominated(z: "Vec", nodes: list) -> "dict | None":
    """rational convex weights w with sum_i w_i nodes_i <= z coordinatewise (exact), or None.
    Only nodes vanishing wherever z vanishes enter; the LP slack is required on the support of z."""
    nd = len(z)
    supp = [j for j in range(nd) if z[j] > 0]
    allowed = [i for i, n in enumerate(nodes) if all(n[j] == 0 for j in range(nd) if z[j] == 0)]
    k = len(allowed)
    if not k:
        return None
    A = [[float(nodes[i][j]) for i in allowed] + [1.0] for j in supp]
    res = linprog([0.0] * k + [-1.0], A_ub=A, b_ub=[float(z[j]) for j in supp], A_eq=[[1.0] * k + [0.0]], b_eq=[1.0],
                  bounds=[(0, None)] * k + [(None, None)], method="highs")
    if res.status != 0 or -res.fun <= 1e-7:
        return None
    w = {allowed[t]: Fr(round(a * 10**9), 10**9) for t, a in enumerate(res.x[:k]) if round(a * 10**9) > 0}
    tot = sum(w.values())
    w = {i: a / tot for i, a in w.items()}
    if all(sum((w[i] * nodes[i][j] for i in w), Fr(0)) <= z[j] for j in range(nd)):
        return w
    return None


def truncate(z: "Vec", claim: Fr) -> "Vec":
    """z with coordinates below TAU * total set to zero, if the total stays at least claim; else z.
    Sound because P is closed upward: z >= truncate(z)."""
    tot = sum(z)
    zt = tuple(v if v >= TAU * tot else Fr(0) for v in z)
    return zt if sum(zt) >= claim else z


def certify(h: int, maxnodes: int) -> tuple[bool, int, Fr, int]:
    D = h.bit_length() - 1
    claim = Fr(25, 36) if D == 5 else Fr(5, 6)
    nd = (1 << D) - 1  # digits 1 .. 2^D - 1, index c-1
    letters = {}
    for b in (0, 1):
        for c in range(1, nd + 1):
            q, r = pdivmod(pmul(pmul(c, c), 2 if b else 1), h)
            letters[b, c] = (r, q)

    def image(y: Vec, b: int) -> Vec:
        z = [Fr(0)] * nd
        for c in range(1, nd + 1):
            if y[c - 1]:
                for d in letters[b, c]:
                    if d:
                        z[d - 1] += y[c - 1]
        return tuple(v * RHO_INV for v in z)

    ex = tuple(Fr(1) if c == 2 else Fr(0) for c in range(1, nd + 1))
    nodes: list[Vec] = [ex]
    index = {ex: 0}
    incl: list[tuple[int, int, object]] = []  # (node, b, ("node", j) or ("comb", {j: weight}))
    head = 0
    while head < len(nodes):
        if len(nodes) > maxnodes:
            return False, len(nodes), Fr(0), 0
        y = nodes[head]
        for b in (0, 1):
            z = image(y, b)
            if z in index:
                incl.append((head, b, ("node", index[z])))
                continue
            w = dominated(z, nodes)
            if w is not None:
                incl.append((head, b, ("comb", w)))
                continue
            zt = truncate(z, claim)
            if zt in index:
                incl.append((head, b, ("node", index[zt])))
                continue
            w = dominated(zt, nodes) if zt != z else None
            if w is not None:
                incl.append((head, b, ("comb", w)))
                continue
            index[zt] = len(nodes)
            nodes.append(zt)
            incl.append((head, b, ("node", index[zt])))
        head += 1
    # exact recheck of every inclusion against the final node list
    ok = len(incl) == 2 * len(nodes)
    for i, b, (kind, data) in incl:
        z = image(nodes[i], b)
        if kind == "node":
            ok &= all(nodes[data][j] <= z[j] for j in range(nd))
        else:
            ok &= abs(sum(data.values()) - 1) == 0 and all(a >= 0 for a in data.values())
            ok &= all(sum((data[t] * nodes[t][j] for t in data), Fr(0)) <= z[j] for j in range(nd))
    ok &= all(v >= 0 for n in nodes for v in n)
    cmin = min(sum(n) for n in nodes)
    ncomb = sum(1 for *_, (kind, _) in incl if kind == "comb")
    return ok, len(nodes), cmin, ncomb


def main() -> None:
    maxnodes = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    bases = [(1 << D) | lo for D in range(2, 6) for lo in range(1 << D)]
    power = [h for h in bases if h not in CLOCKS and h not in SLOW]
    print(f"power class: {len(power)} bases; rho = 6/5; node limit {maxnodes}")
    allok = True
    for h in power:
        ok, n, cmin, ncomb = certify(h, maxnodes)
        D = h.bit_length() - 1
        claim = Fr(25, 36) if D == 5 else Fr(5, 6)
        print(f"  {name(h):18s} closed and exact: {ok}; nodes {n}; convex inclusions {ncomb}; constant min 1.y = {cmin} "
              f"(claimed {claim}; >= claim: {cmin >= claim})", flush=True)
        allok &= ok and cmin >= claim
    print("ALL 40 CERTIFIED WITH THE CLAIMED CONSTANT:", allok)
    print("controls (no certificate can exist; expected not to close within 400 nodes):")
    for h in (0b11000, 0b111, 0b1001):
        ok, n, cmin, ncomb = certify(h, 400)
        print(f"  {name(h):18s} closed: {ok}; nodes at stop {n}")


if __name__ == "__main__":
    main()
