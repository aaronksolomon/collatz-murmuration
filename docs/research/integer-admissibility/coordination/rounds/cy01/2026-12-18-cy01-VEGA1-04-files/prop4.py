"""VEGA1/04 Run 5: RIGEL1/02 Proposition 4 (section 7.1), implemented from the text."""

import itertools
import random
import time

random.seed(20261223)
T0 = time.time()


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def trits(x):
    out = []
    while x:
        x, r = divmod(x, 3)
        out.append(r)
    return out


def carry_parity(x):
    tr = trits(x)
    M = len(tr)
    C = 0
    p = 1
    for j, d in enumerate(tr):
        if d == 1 and j < M - 1 and 2 * (x % p) < p:
            C += 1
        p *= 3
    return C & 1


H = {1: 5, 2: 7, 3: 8, 4: 4, 5: 2}
for r_, h_ in H.items():
    assert ((1 << r_) * h_) % 9 == 1 and 1 <= h_ <= 8


def find_v(m, branch):
    for res in range(1 << m):
        y, ok = res + (3 << m), True
        for s in range(m):
            if (y & 1) != branch[s]:
                ok = False
                break
            y = T(y)
        if ok:
            for cmul in range(3):
                v = res + cmul * (1 << m)
                if v > 0 and v % 3:
                    return v
    raise AssertionError


def construct(m, branch, cpar):
    Q = 3 ** (m + 2)
    b = 4 * m + 8
    K = m + 4
    P = -((-2 * 3 ** (K - 1)) // (1 << m))  # ceil
    v = find_v(m, branch)
    bits = {r: [0] * (m + 8) for r in range(1, 6)}  # bits[r][i] is bit i+1 of z_r / Q

    def zval(r):
        B = 0
        for i in range(m + 1):
            B = (B << 1) | bits[r][i]
        return -((-Q * B) // (1 << (m + 1)))  # least integer with z/Q >= B / 2^(m+1)

    def build():
        tot = P * 3 ** (11 * b)
        for r in range(1, 6):
            z = zval(r)
            tot += (H[r] * Q + z) * 3 ** ((2 * r - 1) * b) + z * 3 ** (2 * r * b)
        return v + (1 << m) * tot

    def state(X, s):
        for _ in range(s):
            X = T(X)
        return X

    for j in range(1, m + 1):
        r = ((j - 1) % 5) + 1
        s = m - j
        par = []
        for e in (0, 1):
            bits[r][j] = e  # bit j+1
            par.append(carry_parity(state(build(), s)))
        assert par[0] != par[1], ("toggle not free", m, j)
        e = 0 if par[0] == cpar[s] else 1
        bits[r][j] = e
        if j + 5 <= m:
            q = 0
            for i in range(j):
                q = (q << 1) | bits[r][i]
            delta = (1 << (j + 5)) * H[r]
            need = (1 - delta) % 9 if delta % 3 == 1 else 1
            assert delta % 3 in (1, 2)
            for w in range(16):
                if (32 * q + 16 * e + w) % 9 == need:
                    break
            else:
                raise AssertionError("no residue")
            for i in range(4):
                bits[r][j + 1 + i] = (w >> (3 - i)) & 1
    X = build()
    # the binary fraction really has the programmed bits
    for r in range(1, 6):
        z = zval(r)
        for j in range(1, m + 2):
            assert ((1 << j) * z) // Q == int("".join(map(str, bits[r][:j])), 2), (r, j)
    return v, X, P, b, K


def check(m, branch, cpar):
    v, X, P, b, K = construct(m, branch, cpar)
    h = 11 * b + K
    xs = [X]
    for _ in range(m):
        xs.append(T(xs[-1]))
    for s in range(m):
        assert (xs[s] & 1) == branch[s], ("branch", m, s)
        assert carry_parity(xs[s]) == cpar[s], ("carry parity", m, s)
        assert trits(xs[s])[-1] == trits((1 << (m - s)) * P)[-1], ("leading trit", m, s)
    assert 2 * 3**h <= 3 * X and 6 * X < 5 * 3**h, "X / 3^h outside [2/3, 5/6)"
    w, l = X, 0
    for _ in range(h):
        a = next(a for a in range(1, 5) if ((1 << (a + 1)) * w) % 3 == 1 and ((1 << (a + 1)) * w) % 9 != 1)
        w = ((1 << (a + 1)) * w - 1) // 3
        l += a + 1
    x0 = w
    assert (1 << l) < 2 * x0 and x0 < (1 << l), "x0 / 2^l outside (1/2, 1)"
    assert x0.bit_length() == l
    assert 2 * h <= l <= 5 * h
    y = x0
    u = 0
    mn = x0
    for _ in range(l):
        u += y & 1
        y = T(y)
        mn = min(mn, y)
    assert y == X
    for s in range(m):
        u += xs[s] & 1
        mn = min(mn, xs[s + 1])
    n = l + m
    assert mn > 2 and 3**u < (1 << n)
    return n, l


def main():
    cnt = 0
    for m in (1, 2, 3):
        for branch in itertools.product((0, 1), repeat=m):
            for cpar in itertools.product((0, 1), repeat=m):
                check(m, list(branch), list(cpar))
                cnt += 1
    print(f"m = 1, 2, 3: all {cnt} prescriptions PASS")
    rows = []
    for m in range(4, 13):
        for _ in range(20):
            branch = [random.getrandbits(1) for _ in range(m)]
            cpar = [random.getrandbits(1) for _ in range(m)]
            n, l = check(m, branch, cpar)
            cnt += 1
        rows.append((m, n))
    print(f"m = 4..12: 20 random prescriptions each PASS; (m, n of the last one): {rows}")
    for m in (16, 24, 32):
        P = -((-2 * 3 ** (m + 3)) // (1 << m))
        lead = [trits((1 << (m - s)) * P)[-1] for s in range(m)]
        branch = [0 if t == 1 else 1 for t in lead]  # opposite to the indicator "leading trit is one"
        for val in (0, 1):
            n, l = check(m, branch, [val] * m)
            cnt += 1
            print(f"m = {m}, branches opposite to the leading indicator, carry parity all {val}: PASS; n = {n}, n / m = {n / m:.1f}")
    print(f"total prescriptions: {cnt}; wall time {time.time() - T0:.1f} s")


if __name__ == "__main__":
    main()
