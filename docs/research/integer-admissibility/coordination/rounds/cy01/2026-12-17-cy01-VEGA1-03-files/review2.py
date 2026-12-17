"""Independent exact checks of RIGEL1/01 section 10 and RIGEL1/02 (CY01), for VEGA1/03 section 6."""

import itertools
import random
import time

random.seed(20261220)
T0 = time.time()


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def trits(x):
    out = []
    while x:
        x, r = divmod(x, 3)
        out.append(r)
    return out


def cut(x, k):
    return (3 * (x & ((1 << k) - 1)) + 1) >> k


def types_by_scan(x):
    """(20): for each trit one at position j: 'c' if 2*(x mod 3^j) < 3^j else 'd'."""
    tr = trits(x)
    out = {}
    p = 1
    for j, d in enumerate(tr):
        if d == 1:
            b = x % p
            assert 2 * b != p
            out[j] = "c" if 2 * b < p else "d"
        p *= 3
    return out


def F(v):
    return sum(1 for t in types_by_scan(v).values() if t == "c") & 1 if v else 0


def carry_parity(x):
    ty = types_by_scan(x)
    M = len(trits(x))
    return sum(1 for j, t in ty.items() if t == "c" and j < M - 1) & 1


def w1_w2_w4():
    checked = 0
    for _ in range(2000):
        x0 = random.getrandbits(63) | (1 << 63)
        L0 = x0.bit_length()
        N = L0 + 300
        xs = [x0]
        for _ in range(N + 1):
            xs.append(T(xs[-1]))
        r = [0]
        for x in xs[:-1]:
            r.append(r[-1] + (x & 1))
        odd_rows = [i for i in range(N) if xs[i] & 1]
        for t in range(L0, N):
            x, prev = xs[t], xs[t - 1]
            if x <= 2 or prev <= 2 or xs[t + 1] <= 2:
                break
            tx, tp = trits(x), trits(prev)
            M = len(tx)
            e = prev & 1
            ty = types_by_scan(x)
            # (18) by the predecessor digit, and by the source row
            for j, typ in ty.items():
                if j == M - 1:
                    continue
                jj = j - e
                assert jj >= 0
                d = tp[jj] if jj < len(tp) else 0
                assert d in (0, 2)
                assert typ == ("c" if d == 2 else "d"), (x, j)
            # source rows: trit j of x_t is the cut value of row i at k = t - i, with j = r_t - 1 - r_i
            C = D = 0
            Z = 0
            for i in odd_rows:
                if i >= t:
                    break
                j = r[t] - 1 - r[i]
                k = t - i
                if j <= M - 1:
                    assert cut(xs[i], k) == tx[j]
                if j < M - 1 and tx[j] == 1:
                    b = (xs[i] >> (k - 1)) & 1
                    assert ty[j] == ("d" if b else "c")
                    C += b == 0
                    D += b == 1
                # signed transfer z_{k+1} of row i
                if j <= M - 1:
                    kk = k + 1
                    z = cut(xs[i], kk) - ((xs[i] >> (kk - 1)) & 1) - ((xs[i] >> (kk - 2)) & 1)
                    assert z in (-1, 0, 1)
                    Z += z
            ell = 1 if tx[-1] == 1 else 0
            # (21)
            assert ((x & 1) ^ ell) == ((C & 1) ^ (D & 1))
            assert carry_parity(x) == C & 1
            # (22): C_{t+1} from w_t, ell_t, B_t, B_{t+1}
            nx = xs[t + 1]
            tn = trits(nx)
            w = tx.count(1)
            Bt, Bn = len(tx) - tx.count(2), len(tn) - tn.count(2)
            tyn = types_by_scan(nx)
            Cn = sum(1 for j, typ in tyn.items() if typ == "c" and j < len(tn) - 1)
            assert Cn == w // 2 + 2 * ell - 1 + (Bn - Bt), (x, Cn)
            # (29)
            ellp = 1 if tp[-1] == 1 else 0
            assert C == (w + 1) // 2 + Z - (1 - ellp), (x, C, w, Z, ellp)
            checked += 1
    print(f"W1 (18), (20), (21); W2 (22); W4 (29): PASS on {checked} columns")


def w3():
    for v in range(1, 10**5, 2):
        L = v.bit_length()
        b = lambda j: (v >> j) & 1 if j >= 0 else 0  # noqa: E731
        tv = T(v)
        assert tv == 2 * v - v // 2
        # (25)
        q = 0
        mask = 0
        for j in range(L + 3):
            mask |= (b(j) ^ q) << j
            q = 1 if b(j - 1) < b(j + 1) + q else 0
        lin = sum((b(j - 1) ^ b(j) ^ b(j + 1)) << j for j in range(L + 3))
        assert tv == lin ^ mask, v
        # (26), (27), (28)
        z = [0]
        s = []
        for j in range(L + 4):
            tot = b(j) - b(j - 1) + b(j - 2) + (1 if j == 0 else 0) + z[j]
            s.append(tot & 1)
            z.append((tot - (tot & 1)) // 2)
            assert z[-1] in (-1, 0, 1)
        assert z[1] == 1
        assert sum(sj << j for j, sj in enumerate(s)) == 3 * v + 1
        assert mask == sum((z[j + 1] & 1) << j for j in range(L + 3))
        d = [1] + [cut(v, k) for k in range(1, L + 4)]
        for k in range(2, L + 3):
            assert z[k] == d[k] - b(k - 1) - b(k - 2)
            trip = (d[k - 2], d[k - 1], d[k])
            assert z[k] == (1 if trip == (2, 1, 2) else -1 if trip == (0, 1, 0) else 0), (v, k)
        kap = tv.bit_length() - L
        assert z[L + 1] == kap - 1
    print("W3 (25), (26), (27), (28), z_{L+1} = kappa - 1: PASS for odd v < 10^5")


def w5():
    for r in range(1, 13):
        for z in range(1, 200, 2):
            x = (1 << r) * z - 1
            xs = [x]
            for _ in range(r + 1):
                xs.append(T(xs[-1]))
            assert all(y & 1 for y in xs[:r]) and xs[r] == 3**r * z - 1 and xs[r] % 2 == 0
            xt = xs[r + 1]
            assert xt == 3**r * (z - 1) // 2 + (3**r - 1) // 2
            tr = trits(xt)
            ty = types_by_scan(xt)
            assert tr[:r] == [1] * r and all(ty[j] == "c" for j in range(r))
            assert trits(xs[r])[:r] == [2] * r
    print("W5 forced group of carry-origin ones: PASS for r <= 12, odd z < 200")


def Vvec(Zv, m):
    return [F((1 << j) * Zv) for j in range(1, m + 1)]


def four(m, k):
    Q = 3 ** (m + 2)
    zm = Q // (1 << (k + 1))
    zp = zm + 1
    H = next(h for h in range(1, 9) if ((1 << k) * h) % 9 == 1)
    return [H * Q + zm, zm, H * Q + zp, zp]


def w6():
    for m in range(1, 15):
        for k in range(1, m + 1):
            vs = [Vvec(b, m) for b in four(m, k)]
            tot = [vs[0][j] ^ vs[1][j] ^ vs[2][j] ^ vs[3][j] for j in range(m)]
            assert tot[: k - 1] == [0] * (k - 1) and tot[k - 1] == 1, (m, k, tot)
    print("W6 four-block sums are triangular: PASS for m <= 14")


def build(m, branch, cpar):
    # v < 3*2^m, prime to 3, with the prescribed m parities
    cands = []
    for res in range(1 << m):
        y, good = res + (3 << m), True
        for s in range(m):
            if (y & 1) != branch[s]:
                good = False
                break
            y = T(y)
        if good:
            cands.append(res)
    assert len(cands) == 1
    v = next(res + c * (1 << m) for c in range(3) if (res := cands[0]) + c * (1 << m) > 0 and (cands[0] + c * (1 << m)) % 3 != 0)
    b = 4 * m + 8
    header = 3 ** ((4 * m + 1) * b)

    def window(Zs):
        X = v + (1 << m) * (header + sum(Zv * 3 ** ((a + 1) * b) for a, Zv in enumerate(Zs)))
        xs = [X]
        for _ in range(m):
            xs.append(T(xs[-1]))
        return X, xs

    Zs = [0] * (4 * m)
    X, xs = window(Zs)
    base = [carry_parity(xs[s]) for s in range(m)]
    # residual in the index j = m - s
    resid = {m - s: base[s] ^ cpar[s] for s in range(m)}
    for k in range(1, m + 1):
        if resid[k]:
            blocks = four(m, k)
            for i, blk in enumerate(blocks):
                Zs[4 * (k - 1) + i] = blk
            vs = [Vvec(blk, m) for blk in blocks]
            for j in range(1, m + 1):
                resid[j] ^= vs[0][j - 1] ^ vs[1][j - 1] ^ vs[2][j - 1] ^ vs[3][j - 1]
    assert all(val == 0 for val in resid.values())
    X, xs = window(Zs)
    # backward exhaustion
    w, l = X, 0
    while w >= (1 << l):
        a = next(a for a in range(1, 5) if ((1 << (a + 1)) * w) % 3 == 1 and ((1 << (a + 1)) * w) % 9 != 1)
        w = ((1 << (a + 1)) * w - 1) // 3
        l += a + 1
    return v, X, w, l


def check(m, branch, cpar):
    v, X, x0, l = build(m, branch, cpar)
    n = l + m
    path = [x0]
    for _ in range(n):
        path.append(T(path[-1]))
    assert path[l] == X
    assert min(path) > 2
    u = sum(y & 1 for y in path[:n])
    assert 3**u < 1 << n
    L0 = x0.bit_length()
    assert L0 in (l - 1, l)
    for s in range(m):
        st = path[l + s]
        assert (st & 1) == branch[s]
        assert carry_parity(st) == cpar[s], (m, s)
        assert trits(st)[-1] == trits(1 << (m - s))[-1]
    return n, L0


def w7():
    cnt = 0
    maxn = 0
    for m in (1, 2, 3):
        for branch in itertools.product((0, 1), repeat=m):
            for cpar in itertools.product((0, 1), repeat=m):
                n, _ = check(m, branch, cpar)
                maxn = max(maxn, n)
                cnt += 1
    for m in (4, 5, 6, 7):
        for _ in range(40):
            branch = [random.getrandbits(1) for _ in range(m)]
            cpar = [random.getrandbits(1) for _ in range(m)]
            n, _ = check(m, branch, cpar)
            maxn = max(maxn, n)
            cnt += 1
    print(f"W7 Proposition 2 end to end: PASS for {cnt} prescriptions; longest observation n = {maxn}")


if __name__ == "__main__":
    w3()
    w5()
    w6()
    w1_w2_w4()
    w7()
    print(f"wall time {time.time() - T0:.1f} s")
