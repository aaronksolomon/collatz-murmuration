"""CLOVER1, VR01, run 3. Independent check of the certificate of COPPER1/03 Theorem 1.

Written from the statement in COPPER1/03 section 2 only; the author's programs and
run4.out were not opened. Elements of Q(lambda), lambda^3 = lambda + 2, are triples
(a, b, c) of Fractions meaning a + b*lambda + c*lambda^2. Signs are decided with a
120-digit value of lambda; an element is zero only if its triple is zero.
Usage: python3 -I thm1_cert.py ROWS_FILE
"""

import sys
from fractions import Fraction as Fr
from itertools import product

import mpmath
from scipy.optimize import linprog

mpmath.mp.dps = 120
LAM = mpmath.findroot(lambda t: t**3 - t - 2, mpmath.mpf("1.52"))
H = 0b1011  # x^3 + x + 1
DIGITS = list(range(1, 8))  # 1, x, x+1, x^2, x^2+1, x^2+x, x^2+x+1
NAMES = ["1", "x", "x+1", "x^2", "x^2+1", "x^2+x", "x^2+x+1"]

Q = tuple[Fr, Fr, Fr]
ZERO: Q = (Fr(0), Fr(0), Fr(0))
ONE: Q = (Fr(1), Fr(0), Fr(0))


def add(p: Q, q: Q) -> Q:
    return (p[0] + q[0], p[1] + q[1], p[2] + q[2])


def sub(p: Q, q: Q) -> Q:
    return (p[0] - q[0], p[1] - q[1], p[2] - q[2])


def mul(p: Q, q: Q) -> Q:
    c = [Fr(0)] * 5
    for i in range(3):
        for j in range(3):
            c[i + j] += p[i] * q[j]
    # lambda^4 = lambda^2 + 2 lambda, lambda^3 = lambda + 2
    c[2] += c[4]
    c[1] += 2 * c[4]
    c[1] += c[3]
    c[0] += 2 * c[3]
    return (c[0], c[1], c[2])


def scal(r: Fr, p: Q) -> Q:
    return (r * p[0], r * p[1], r * p[2])


INV_LAM: Q = (Fr(-1, 2), Fr(0), Fr(1, 2))  # 1/lambda = (lambda^2 - 1)/2
LAMQ: Q = (Fr(0), Fr(1), Fr(0))


def val(p: Q) -> mpmath.mpf:
    return mpmath.mpf(p[0].numerator) / p[0].denominator + LAM * (mpmath.mpf(p[1].numerator) / p[1].denominator) + LAM**2 * (mpmath.mpf(p[2].numerator) / p[2].denominator)


def sign(p: Q) -> int:
    if p == ZERO:
        return 0
    v = val(p)
    if abs(v) < mpmath.mpf(10) ** -100:
        raise ValueError(f"undecided sign {p}")
    return 1 if v > 0 else -1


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


def sigma(b: int, c: int) -> tuple[int, int]:
    q, r = pdivmod(pmul(pmul(c, c), 2 if b else 1), H)
    return r, q


# M[b][d][c] = number of times digit d occurs in sigma_b(c)
M = {b: {d: {c: sum(1 for t in sigma(b, c) if t == d) for c in DIGITS} for d in DIGITS} for b in (0, 1)}


def row_times_N(y: list[Q], b: int) -> list[Q]:
    """(y N_b)_c = sum_d y_d M_b[d][c] / lambda."""
    out = []
    for c in DIGITS:
        acc = ZERO
        for d in DIGITS:
            m = M[b][d][c]
            if m:
                acc = add(acc, scal(Fr(m), y[d - 1]))
        out.append(mul(acc, INV_LAM))
    return out


def parse_rows(path: str) -> dict[str, list[Q]]:
    rows = {}
    for line in open(path, encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 2 or not cells[1].startswith("("):
            continue
        word = "" if "emptyset" in cells[0] else cells[0].strip("$")
        ents = []
        for e in cells[1].split("·"):
            e = e.strip().replace("−", "-")
            tri, den = e.split(")/")
            a, b, c = (int(t) for t in tri.strip("(").split(","))
            d = int(den)
            ents.append((Fr(a, d), Fr(b, d), Fr(c, d)))
        rows[word] = ents
    return rows


def main() -> None:
    print("sigma_b, b=0,1, as (r, q):")
    for c in DIGITS:
        print(f"  {NAMES[c-1]:8s} s0={tuple(NAMES[t-1] if t else '0' for t in sigma(0, c))} s1={tuple(NAMES[t-1] if t else '0' for t in sigma(1, c))}")
    MU: Q = (Fr(-1), Fr(0), Fr(1))
    u = [ZERO, ONE, ONE, LAMQ, LAMQ, MU, MU]
    uM0 = [mul(z, LAMQ) for z in row_times_N(u, 0)]
    print("u M_0 == lambda u:", uM0 == [mul(LAMQ, z) for z in u])
    rows = parse_rows(sys.argv[1])
    print("printed words:", [w or "empty" for w in rows])
    for order in ("first letter applied first", "last letter applied first"):
        ok = True
        for w, y in rows.items():
            z = u
            seq = w if order.startswith("first") else w[::-1]
            for ch in seq:
                z = row_times_N(z, int(ch))
            ok &= z == y
        print(f"rows == u N_w, convention '{order}':", ok)
    Y = list(rows.items())
    names = [w or "empty" for w, _ in Y]
    vecs = [y for _, y in Y]
    fl = [[float(val(e)) for e in y] for y in vecs]
    minx = min(range(len(vecs)), key=lambda i: val(vecs[i][1]))
    print("least x-coordinate over Y at", names[minx], "equals lambda^-2:", vecs[minx][1] == mul(INV_LAM, INV_LAM),
          "unique:", sum(1 for y in vecs if y[1] == vecs[minx][1]) == 1)
    lam2inv = mul(INV_LAM, INV_LAM)
    lam3inv = mul(lam2inv, INV_LAM)
    printed_tight = {
        ("11", 1): [("1", lam2inv), ("", sub(ONE, lam2inv))],
        ("100", 0): [("1", lam3inv), ("", sub(ONE, lam3inv))],
        ("1001", 0): [("1", lam3inv), ("10", sub(ONE, lam3inv))],
    }
    n_member = n_strict = n_tight = 0
    for (w, y), b in product(Y, (0, 1)):
        z = row_times_N(y, b)
        tag = f"{w or 'empty'}·{b}"
        hit = [names[i] for i, v in enumerate(vecs) if v == z]
        if hit:
            n_member += 1
            print(f"  {tag:8s} image is row {hit[0]}")
            continue
        zf = [float(val(e)) for e in z]
        k = len(vecs)
        # variables alpha_1..alpha_k, t ; maximise t subject to sum alpha y + t <= z, sum alpha = 1
        c = [0.0] * k + [-1.0]
        A = [[fl[i][j] for i in range(k)] + [1.0] for j in range(7)]
        res = linprog(c, A_ub=A, b_ub=zf, A_eq=[[1.0] * k + [0.0]], b_eq=[1.0],
                      bounds=[(0, None)] * k + [(None, None)], method="highs")
        t = -res.fun
        if t > 1e-7:
            # rational weights: round, renormalise exactly, verify with exact positive margin
            al = [Fr(round(a * 10**6), 10**6) for a in res.x[:k]]
            s = sum(al)
            al = [a / s for a in al]
            comb = [sum((scal(al[i], vecs[i][j]) for i in range(k)), ZERO) for j in range(7)]
            margins = [sub(z[j], comb[j]) for j in range(7)]
            ok = all(sign(m) > 0 for m in margins) and all(a >= 0 for a in al)
            n_strict += ok
            used = {names[i]: str(al[i]) for i in range(k) if al[i]}
            print(f"  {tag:8s} LP margin {t:.3e}; rational weights {used}; exact strict check: {ok}")
            if not ok:
                print("    FAILED exact check", [float(val(m)) for m in margins])
        else:
            key = (w, b)
            pw = printed_tight.get(key)
            print(f"  {tag:8s} LP margin {t:.3e} (tight); printed weights available: {pw is not None}")
            if pw is None:
                continue
            idx = {nm: i for i, nm in enumerate(names)}
            comb = [ZERO] * 7
            for nm, a in pw:
                comb = [add(comb[j], mul(a, vecs[idx[nm or 'empty']][j])) for j in range(7)]
            wsum = sum((a for _, a in pw), ZERO) if False else add(pw[0][1], pw[1][1])
            margins = [sub(z[j], comb[j]) for j in range(7)]
            sg = [sign(m) for m in margins]
            ok = all(s >= 0 for s in sg) and wsum == ONE and all(sign(a) > 0 for _, a in pw)
            n_tight += ok
            print(f"    exact check of printed weights: {ok}; coordinates with equality: {[NAMES[j] for j in range(7) if sg[j] == 0]}")
    print(f"images in Y: {n_member}; strict rational: {n_strict}; tight with printed weights: {n_tight}; total verified {n_member + n_strict + n_tight} of 20")


if __name__ == "__main__":
    main()
