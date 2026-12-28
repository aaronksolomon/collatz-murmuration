"""CLOVER1, VR01 wave 2, item 11(b). All monic bases of degree 2 over F_3 and F_5, multiplier x
(COMET1/01 section 8; COMET1's programs not opened).

Polynomials over F_q are coefficient lists, low first. Base-h digits of x^n; s_h = number of nonzero
digits. Least counts over q^k <= n < q^(k+1) by the substitution
  x^(qp+b) = sum_i (x^b c_i^q) h^(qi),  deg(x^b c^q) <= (q-1) + q(D-1) = qD - 1,
so each letter c becomes q letters, the digits of x^b c^q (derived here, the D' of COPPER1/03 for
general q). Controls: direct repeated division for every n < q^5. P's test: x^D in F_q[h_red].
Certificate at rate 6/5 per base-q digit as in wave 1 (exact rationals).
Usage: python3 -I fq2.py
"""

from fractions import Fraction as Fr
from itertools import product

from scipy.optimize import linprog


def trim(a: list[int]) -> list[int]:
    while a and a[-1] == 0:
        a = a[:-1]
    return a


def mul(a: list[int], b: list[int], q: int) -> list[int]:
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % q
    return trim(r)


def divmod_(a: list[int], h: list[int], q: int) -> tuple[list[int], list[int]]:
    a = a[:]
    dh = len(h) - 1
    inv = pow(h[-1], q - 2, q)
    qt = [0] * max(len(a) - dh, 1)
    while len(a) - 1 >= dh and a:
        s = len(a) - 1 - dh
        c = a[-1] * inv % q
        qt[s] = c
        for j, y in enumerate(h):
            a[s + j] = (a[s + j] - c * y) % q
        a = trim(a)
    return trim(qt), a


def digits(g: list[int], h: list[int], q: int) -> list[list[int]]:
    out = []
    while g:
        g, r = divmod_(g, h, q)
        out.append(r)
    return out


def enc(c: list[int], q: int, D: int) -> int:
    return sum(v * q**i for i, v in enumerate(c))


def dec(k: int, q: int, D: int) -> list[int]:
    return trim([(k // q**i) % q for i in range(D)])


def ppow(a: list[int], e: int, q: int) -> list[int]:
    r = [1]
    for _ in range(e):
        r = mul(r, a, q)
    return r


def is_clock(h: list[int], q: int) -> bool:
    """P's test for degree 2: h = c (x-a)^2 gives h_red = x-a, D=1; else h_red = h."""
    D = len(h) - 1
    roots = [a for a in range(q) if sum(c * pow(a, i, q) for i, c in enumerate(h)) % q == 0]
    hr = h
    if D == 2 and len(roots) == 1:
        # one root: double root (q odd, monic degree 2 with a single root in F_q is a square)
        hr = [(-roots[0]) % q, 1]
    xd = [0] * (len(hr) - 1) + [1]
    return all(len(d) <= 1 for d in digits(xd, hr, q))


def letters(h: list[int], q: int) -> dict[tuple[int, int], list[int]]:
    D = len(h) - 1
    out = {}
    for b in range(q):
        for k in range(1, q**D):
            c = dec(k, q, D)
            ds = digits(mul([0] * b + [1], ppow(c, q, q), q), h, q)
            ds = ds + [[]] * (q - len(ds))
            out[b, k] = [enc(d, q, D) for d in ds]
    return out


def least_counts(h: list[int], q: int, K: int) -> list[int]:
    D = len(h) - 1
    let = letters(h, q)
    best = [10**18] * (K + 1)

    def rec(v: dict[int, int], k: int) -> None:
        s = sum(v.values())
        if s < best[k]:
            best[k] = s
        if k == K:
            return
        for b in range(q):
            w: dict[int, int] = {}
            for c, n in v.items():
                for d in let[b, c]:
                    if d:
                        w[d] = w.get(d, 0) + n
            rec(w, k + 1)

    for a in range(1, q):
        v: dict[int, int] = {}
        for d in digits([0] * a + [1], h, q):
            e = enc(d, q, D)
            if e:
                v[e] = v.get(e, 0) + 1
        rec(v, 0)
    return best


def direct_counts(h: list[int], q: int, K: int) -> list[int]:
    best = [10**18] * (K + 1)
    for n in range(1, q ** (K + 1)):
        k = 0
        while q ** (k + 1) <= n:
            k += 1
        s = sum(1 for d in digits([0] * n + [1], h, q) if d)
        best[k] = min(best[k], s)
    return best


def certify(h: list[int], q: int, maxnodes: int = 3000):
    D = len(h) - 1
    nd = q**D - 1
    let = letters(h, q)
    rinv = Fr(5, 6)
    claim = Fr(1, 2)

    def image(y, b):
        z = [Fr(0)] * nd
        for c in range(1, nd + 1):
            if y[c - 1]:
                for d in let[b, c]:
                    if d:
                        z[d - 1] += y[c - 1]
        return tuple(x * rinv for x in z)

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

    # start vectors: x^a, 1 <= a < q, normalised at level 0
    starts = []
    for a in range(1, q):
        v = [Fr(0)] * nd
        for d in digits([0] * a + [1], h, q):
            e = enc(d, q, D)
            if e:
                v[e - 1] += 1
        starts.append(tuple(v))
    nodes = list(dict.fromkeys(starts))
    index = {n: i for i, n in enumerate(nodes)}
    incl = []
    head = 0
    while head < len(nodes):
        if len(nodes) > maxnodes:
            return False, len(nodes), None
        y = nodes[head]
        for b in range(q):
            z = image(y, b)
            if z in index:
                incl.append((head, b, "node", index[z]))
                continue
            w = dominated(z, nodes)
            if w is not None:
                incl.append((head, b, "comb", w))
                continue
            tot = sum(z)
            zt = tuple(v if v >= Fr(1, 20) * tot else Fr(0) for v in z)
            if sum(zt) < claim:
                zt = z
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
    ok = len(incl) == q * len(nodes)
    for i, b, kind, data in incl:
        z = image(nodes[i], b)
        if kind == "node":
            ok &= all(nodes[data][j] <= z[j] for j in range(nd))
        else:
            ok &= sum(data.values()) == 1
            ok &= all(sum((data[t] * nodes[t][j] for t in data), Fr(0)) <= z[j] for j in range(nd))
    return ok, len(nodes), min(sum(n) for n in nodes)


def pname(h: list[int]) -> str:
    t = []
    for e in range(len(h) - 1, -1, -1):
        c = h[e]
        if c:
            mon = "1" if e == 0 else "x" if e == 1 else f"x^{e}"
            t.append(mon if c == 1 else (f"{c}" if e == 0 else f"{c}{mon}"))
    return "+".join(t)


def main() -> None:
    for q, K in ((3, 10), (5, 7)):
        tally = {"clock": 0, "power": 0, "other": 0}
        for c0, c1 in product(range(q), repeat=2):
            h = [c0, c1, 1]
            lc = least_counts(h, q, K)
            dc = direct_counts(h, q, 3)
            agree = dc == lc[:4]
            clk = is_clock(h, q)
            if clk:
                cls = "clock"
                extra = f"max least count {max(lc)}"
            else:
                ok, n, cmin = certify(h, q)
                cls = "power" if ok else "other"
                extra = f"certificate at 6/5 per digit: {ok}, nodes {n}, constant {cmin}; least/(q-1)^k: {[round(lc[k] / (q - 1)**k, 3) for k in range(K - 3, K + 1)]}"
            tally[cls] += 1
            print(f"F_{q} {pname(h):10s} {cls:6s} least k=0..{K}: {lc}; direct (k<=3) agrees: {agree}; {extra}", flush=True)
        print(f"F_{q} degree 2: {tally}")


if __name__ == "__main__":
    main()
