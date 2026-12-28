"""CLOVER1, VR01 wave 2, item 11(a). A sample of 60 bases of degrees 6-8 over F_2, multiplier x,
classified independently and compared with COMET1/01 section 2 (COMET1's programs not opened).

Per base: least counts for k <= 15 (read from subst9 output, a counter written for wave 1);
Proposition P's test (own factorisation); a certificate at rate 6/5 (wave 1's construction,
constant 25/36, else 23/36); otherwise a search for a family n = (prefix)(word)^j whose counts
are annihilated by (E^p - 1)^d on at least 2^D - 1 consecutive terms (then for all j, by the
order-(2^D - 1) recurrence), with prefix < 16, words of length <= 3, p <= 8, d <= 4.
Usage: python3 -I item11.py SUBST_OUTPUT   (prints the sample when called with --sample;
       --probe HEX NUM DEN MAXNODES certifies one base at rate NUM/DEN [TAUDEN: truncation 1/TAUDEN];
       SUBST_OUTPUT family DEG tries the family search first, on the sampled bases of degree DEG)
"""

import math
import random
import re
import sys
from fractions import Fraction as Fr

from scipy.optimize import linprog


def deg(a: int) -> int:
    return a.bit_length() - 1


def pmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdivmod(a: int, h: int) -> tuple[int, int]:
    q = 0
    while a and deg(a) >= deg(h):
        s = deg(a) - deg(h)
        q |= 1 << s
        a ^= h << s
    return q, a


def ppow(a: int, e: int) -> int:
    r = 1
    for _ in range(e):
        r = pmul(r, a)
    return r


def name(a: int) -> str:
    t = []
    for e in range(deg(a), -1, -1):
        if a >> e & 1:
            t.append("1" if e == 0 else "x" if e == 1 else f"x^{e}")
    return "+".join(t)


IRR: list[int] = []
for _p in range(2, 1 << 10):
    if all(pdivmod(_p, q)[1] for q in IRR if 2 * deg(q) <= deg(_p)):
        IRR.append(_p)


def factor(h: int) -> dict[int, int]:
    f: dict[int, int] = {}
    for p in IRR:
        if deg(p) > deg(h):
            break
        while True:
            q, r = pdivmod(h, p)
            if r:
                break
            f[p] = f.get(p, 0) + 1
            h = q
    if h != 1:
        raise ValueError("factorisation incomplete")
    return f


def is_clock(h: int) -> bool:
    f = factor(h)
    e = 0
    for m in f.values():
        e = math.gcd(e, m)
    hr = 1
    for p, m in f.items():
        hr = pmul(hr, ppow(p, m // e))
    g, ds = 1 << deg(hr), []
    while g:
        g, r = pdivmod(g, hr)
        ds.append(r)
    return all(d in (0, 1) for d in ds)


# ---- COMET1/01 section 2's lists (quoted)
COMET_SLOW = {
    6: {0b1001000, 0b1001001, 0b1111000, 0b1101011},  # x^6+x^3, +1, (x^2+x)^3, (x^2+x+1)^3
    8: None,  # filled below
}
_add8 = []
for _a in range(2):
    for _b in range(2):
        for _c in range(2):
            L = (1 << 8) | (_a << 4) | (_b << 2) | (_c << 1)
            for _k in (0, 1):
                _add8.append(L | _k)
_add8 = [h for h in _add8 if not is_clock(h)]
COMET_SLOW[8] = set(_add8) | {ppow(0b11000, 2), ppow(0b11110, 2), pmul(ppow(0b10, 7), 0b11), pmul(0b10, ppow(0b11, 7)),
                              pmul(pmul(ppow(0b10, 3), ppow(0b11, 3)), 0b111), pmul(pmul(0b10, 0b11), ppow(0b111, 3))}
COMET_SLOW[7] = set()


def sample() -> list[int]:
    rng = random.Random(20261227)
    out = []
    for D, nslow_force, extra in ((6, None, [0b1101000]), (7, None, []), (8, None, [0b111111111])):
        allb = [(1 << D) | lo for lo in range(1 << D)]
        clocks = [h for h in allb if is_clock(h)]
        slow = sorted(COMET_SLOW[D])
        if D == 8:
            nonadd = [h for h in slow if h not in _add8]
            slow = nonadd + [0b100010010, 0b100000111]  # x^8+x^4+x, x^8+x^2+x+1 (Proposition E bases)
        chosen = clocks + slow + extra
        rest = [h for h in allb if h not in chosen and h not in COMET_SLOW[D]]
        chosen += rng.sample(rest, 20 - len(chosen))
        out += chosen
    return out


# ---- substitution matrices and families
def letters(h: int) -> dict[tuple[int, int], tuple[int, int]]:
    D = deg(h)
    out = {}
    for b in (0, 1):
        for c in range(1, 1 << D):
            q, r = pdivmod(pmul(pmul(c, c), 2 if b else 1), h)
            out[b, c] = (r, q)
    return out


def apply(v: dict[int, int], b: int, let) -> dict[int, int]:
    w: dict[int, int] = {}
    for c, n in v.items():
        for d in let[b, c]:
            if d:
                w[d] = w.get(d, 0) + n
    return w


def vec_of(n: int, let) -> dict[int, int]:
    v = {2: 1}
    bits = bin(n)[3:]  # below the leading 1, high to low
    for ch in bits:
        v = apply(v, int(ch), let)
    return v


def family_search(h: int):
    D = deg(h)
    let = letters(h)
    need = (1 << D) - 1
    J = need + 8 * 4 + 12
    words = ["0", "1", "01", "10", "001", "010", "100", "011", "101", "110"]
    for w in words:
        for pre in range(1, 16):
            v = vec_of(pre, let)
            seq = []
            for _ in range(J):
                seq.append(sum(v.values()))
                for ch in w:
                    v = apply(v, int(ch), let)
            for d in (2, 3, 4):
                for p in range(1, 9):
                    for j0 in range(0, 9):
                        s = seq[j0:]
                        for _ in range(d):
                            s = [s[i + p] - s[i] for i in range(len(s) - p)]
                        if len(s) >= need and all(x == 0 for x in s):
                            return (pre, w, p, d - 1, j0, len(s))
    return None


def certify(h: int, claim: Fr, maxnodes: int = 3000, rho_inv: Fr = Fr(5, 6), tau: Fr = Fr(1, 20)):
    D = deg(h)
    nd = (1 << D) - 1
    let = letters(h)
    RHO_INV = rho_inv
    TAU = tau

    def image(y, b):
        z = [Fr(0)] * nd
        for c in range(1, nd + 1):
            if y[c - 1]:
                for d in let[b, c]:
                    if d:
                        z[d - 1] += y[c - 1]
        return tuple(x * RHO_INV for x in z)

    def dominated(z, nodes):
        supp = [j for j in range(nd) if z[j] > 0]
        allowed = [i for i, n in enumerate(nodes) if all(n[j] == 0 for j in range(nd) if z[j] == 0)]
        if not allowed:
            return None
        A = [[float(nodes[i][j]) for i in allowed] + [1.0] for j in supp]
        res = linprog([0.0] * len(allowed) + [-1.0], A_ub=A, b_ub=[float(z[j]) for j in supp],
                      A_eq=[[1.0] * len(allowed) + [0.0]], b_eq=[1.0],
                      bounds=[(0, None)] * len(allowed) + [(None, None)], method="highs")
        if res.status != 0 or -res.fun <= 1e-7:
            return None
        w = {allowed[t]: Fr(round(a * 10**9), 10**9) for t, a in enumerate(res.x[:len(allowed)]) if round(a * 10**9) > 0}
        tot = sum(w.values())
        w = {i: a / tot for i, a in w.items()}
        if all(sum((w[i] * nodes[i][j] for i in w), Fr(0)) <= z[j] for j in range(nd)):
            return w
        return None

    def truncate(z):
        tot = sum(z)
        zt = tuple(v if v >= TAU * tot else Fr(0) for v in z)
        return zt if sum(zt) >= claim else z

    ex = tuple(Fr(1) if c == 2 else Fr(0) for c in range(1, nd + 1))
    nodes = [ex]
    index = {ex: 0}
    incl = []
    head = 0
    while head < len(nodes):
        if len(nodes) > maxnodes:
            return False, len(nodes), None
        y = nodes[head]
        for b in (0, 1):
            z = image(y, b)
            if z in index:
                incl.append((head, b, "node", index[z]))
                continue
            w = dominated(z, nodes)
            if w is not None:
                incl.append((head, b, "comb", w))
                continue
            zt = truncate(z)
            if zt in index:
                incl.append((head, b, "node", index[zt]))
                continue
            w = dominated(zt, nodes) if zt != z else None
            if w is not None:
                incl.append((head, b, "comb", w))
                continue
            index[zt] = len(nodes)
            nodes.append(zt)
            incl.append((head, b, "node", index[zt]))
        head += 1
    ok = len(incl) == 2 * len(nodes)
    for i, b, kind, data in incl:
        z = image(nodes[i], b)
        if kind == "node":
            ok &= all(nodes[data][j] <= z[j] for j in range(nd))
        else:
            ok &= sum(data.values()) == 1 and all(a >= 0 for a in data.values())
            ok &= all(sum((data[t] * nodes[t][j] for t in data), Fr(0)) <= z[j] for j in range(nd))
    return ok, len(nodes), min(sum(n) for n in nodes)


def read_subst(path: str) -> dict[int, dict[int, int]]:
    out: dict[int, dict[int, int]] = {}
    cur = 0
    for line in open(path):
        m = re.match(r"h=0x([0-9a-f]+)", line)
        if m:
            cur = int(m.group(1), 16)
            out[cur] = {}
            continue
        m = re.match(r"\s+k=(\d+) min=(\d+)", line)
        if m:
            out[cur][int(m.group(1))] = int(m.group(2))
    return out


ORDER = "certificate"


def main() -> None:
    global ORDER
    S = sample()
    if len(sys.argv) > 2:
        ORDER = sys.argv[2]
        S = [h for h in S if deg(h) == int(sys.argv[3])] if len(sys.argv) > 3 else S
    if sys.argv[1] == "--sample":
        print(" ".join(hex(h) for h in S))
        return
    if sys.argv[1] == "--probe":
        # certificate for one base at rate 1/rho_inv: --probe HEX NUM DEN MAXNODES
        h = int(sys.argv[2], 16)
        rinv = Fr(int(sys.argv[4]), int(sys.argv[3]))
        tau = Fr(1, int(sys.argv[6])) if len(sys.argv) > 6 else Fr(1, 20)
        for claim in (Fr(1, 2), Fr(1, 4), Fr(1, 8)):
            ok, n, c = certify(h, claim, int(sys.argv[5]), rinv, tau)
            print(f"{name(h)} rate {1 / rinv}, tau {tau}: truncation floor {claim}: closed and exact {ok}; nodes {n}; constant {c}", flush=True)
            if ok:
                break
        return
    least = read_subst(sys.argv[1])
    agree = 0
    for h in S:
        D = deg(h)
        comet = "clock" if is_clock(h) else ("slow" if h in COMET_SLOW[D] else "power")
        mins = [least[h][k] for k in range(16)]
        if is_clock(h):
            mine = "clock" if max(mins) <= 3 else "clock by P, but least count reaches %d" % max(mins)
            detail = f"least counts <= {max(mins)}"
        else:
            # a proved polynomial family excludes a power bound, so it is tried first when ORDER=family
            fam = family_search(h) if ORDER == "family" else None
            if fam:
                pre, w, p, dd, j0, ln = fam
                mine, detail = "slow", f"family prefix {pre} word {w}: degree {dd} in log n, period {p}, from j={j0}, {ln} zero terms"
            else:
                ok, n, c = certify(h, Fr(25, 36))
                if not ok:
                    ok, n, c = certify(h, Fr(23, 36))
                if ok:
                    mine, detail = "power", f"certificate {n} nodes, constant {c}"
                else:
                    fam = family_search(h) if ORDER != "family" else None
                    if fam:
                        pre, w, p, dd, j0, ln = fam
                        mine, detail = "slow", f"family prefix {pre} word {w}: degree {dd} in log n, period {p}, from j={j0}, {ln} zero terms"
                    else:
                        mine, detail = "undecided", "no certificate, no family"
        agree += mine == comet
        print(f"{name(h):34s} D={D} mine={mine:9s} COMET={comet:6s} | {detail} | least k=9..15 {mins[9:16]}", flush=True)
    print(f"agree on {agree} of {len(S)}")


if __name__ == "__main__":
    main()
