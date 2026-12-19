"""VEGA1/04 Run 1: exact checks of GCR1/01 section 2 on small levels."""

import time
from fractions import Fraction

from levels import Level, ceil_log3, native_block

T0 = time.time()


def rounded_level(ell):
    lo, hi = 1 << (ell - 1), 1 << ell
    N = hi - lo
    img, kap = [0] * N, bytearray(N)
    for n in range(lo, hi):
        v = 3 * n + 1
        k = 1 if v >= (1 << (ell + 1)) else 0
        img[n - lo] = (v >> (1 + k)) - lo
        kap[n - lo] = k
    x = 0
    for _ in range(N):
        x = img[x]
    q = p = 0
    y = x
    while True:
        q += 1
        p += kap[y]
        y = img[y]
        if y == x:
            break
    return img, kap, q, p


def g1():
    for ell in range(4, 15):
        img, kap, q, p = rounded_level(ell)
        N = len(img)
        mmax = min(q - 1, 39)
        # words of the level, built by doubling over m
        cur = list(range(N))
        words = [0] * N  # word as integer, bit j = branch at step j
        rot = [0] * q
        for m in range(1, mmax + 1):
            j = m - 1
            for i in range(N):
                words[i] |= kap[cur[i]] << j
                cur[i] = img[cur[i]]
            for i in range(q):
                rot[i] |= (((i + (j + 1) * p) // q) - ((i + j * p) // q)) << j
            assert set(words) == set(rot), (ell, m)
            assert len(set(rot)) == m + 1
        if ell == 12:
            assert (q, p) == (412, 241) and mmax >= 28
            # words of the rotation by beta = log2(3/2): floor(t + j beta) for phases between consecutive cuts
            # cut for j: t = 1 - frac(j beta); order the cuts exactly by comparing powers
            # frac(j beta) = j beta - a_j with a_j = floor(j beta): 2^(a_j) <= (3/2)^j < 2^(a_j + 1)
            def a(j):
                return (3**j).bit_length() - 1 - j
            def less(j1, j2):  # frac(j1 beta) < frac(j2 beta)  <=>  (3/2)^j1 / 2^a1 < (3/2)^j2 / 2^a2
                return 3**j1 * (1 << (j2 + a(j2))) < 3**j2 * (1 << (j1 + a(j1)))
            import functools
            for m in (12, 28):
                js = sorted(range(1, m + 1), key=functools.cmp_to_key(lambda u, v: -1 if less(u, v) else 1))
                # phases: t in [0, 1); floor(t + j beta) - a_j = 1 iff t >= 1 - frac(j beta), i.e. iff j is among
                # the k largest fractional parts when t lies in the k-th interval from the top
                sturm = set()
                for k in range(m + 1):
                    wrapped = set(js[m - k:]) if k else set()
                    cnt = [a(j) + (1 if j in wrapped else 0) for j in range(0, m + 1)]
                    cnt[0] = 0
                    word = 0
                    for j in range(m):
                        word |= (cnt[j + 1] - cnt[j]) << j
                    sturm.add(word)
                rotw = set()
                for i in range(q):
                    word = 0
                    for j in range(m):
                        word |= (((i + (j + 1) * p) // q) - ((i + j * p) // q)) << j
                    rotw.add(word)
                assert sturm == rotw, m
    print("G1 PASS: branch words of the rounded level are the words of the rotation by p/q for every m < min(q, 40), ell = 4..14; at ell = 12 they are the words of the rotation by log2(3/2) at m = 12 and m = 28")


def brute_chain_counts(ell, mmax):
    N = 1 << (ell - 1)
    counts = [0] * (mmax + 2)
    starts = {m: [] for m in range(1, mmax + 1)}
    longest = 0
    memo = {}
    for x in range(N, 2 * N):
        # number of successive native blocks from x (cap mmax + 1)
        k = 0
        y = x
        seen = [x]
        while k <= mmax:
            z = native_block(y, N)
            if z is None:
                break
            k += 1
            y = z
            seen.append(y)
        for m in range(1, min(k, mmax) + 1):
            counts[m] += 1
            if ell <= 12:
                starts[m].append(x)
        if k <= mmax:
            longest = max(longest, k)
        else:
            longest = None if longest is None else longest
            assert len(set(seen)) < len(seen), "chain beyond the horizon without a repeat"
    return counts, starts, longest


def g2_g3_g4():
    cells = 0
    for ell in range(2, 19):
        N = 1 << (ell - 1)
        h = ceil_log3(N)
        mmax = 2 * h + 2
        counts, starts, longest = brute_chain_counts(ell, mmax)
        L = Level(ell)
        for m in range(1, mmax + 1):
            L.step()
            assert len(L.pieces) <= m + 1, (ell, m)
            ns = L.native_starts()
            assert len(ns) == counts[m] == L.count(), (ell, m, len(ns), counts[m])
            if ell <= 12:
                assert sorted(x for x, _ in ns) == starts[m], (ell, m)
            # endpoint form, one residue per image piece; image lengths
            tot_len = Fraction(0)
            endpoints = 0
            for a0, a1, s, b, w in L.pieces:
                y0 = (L.pw * a0 + b) / (1 << s)
                y1 = (L.pw * a1 + b) / (1 << s)
                tot_len += y1 - y0
                r = (b * pow(1 << s, -1, L.pw)) % L.pw
                lo = -(-y0.numerator // y0.denominator)
                hi = -(-y1.numerator // y1.denominator)
                y = lo + ((r - lo) % L.pw)
                while y < hi:
                    x, rem = divmod((1 << s) * y - b, L.pw)
                    assert rem == 0 and a0 <= x < a1
                    endpoints += 1
                    y += L.pw
            assert endpoints == counts[m]
            assert N - Fraction(m, 2) <= tot_len <= N
            assert Fraction(2 * N - m, 2 * 3**m) - (m + 1) <= counts[m] <= Fraction(N, 3**m) + (m + 1), (ell, m)
            cells += 1
        assert longest is not None and longest <= 2 * h, (ell, longest, h)
    print(f"G2, G3 PASS: pieces, native starts, endpoints and bounds in {cells} cells, ell = 2..18, m <= 2h + 2")
    rows = []
    for ell in range(2, 23):
        N = 1 << (ell - 1)
        h = ceil_log3(N)
        L = Level(ell)
        w = 0
        while True:
            L.step()
            if L.count() == 0:
                break
            w = L.m
            assert w <= 2 * h + 2
        if ell <= 20:
            _, _, longest = brute_chain_counts(ell, 2 * h + 2)
            assert longest == w, (ell, longest, w)
        assert w <= 2 * h
        rows.append((ell, w, h))
    assert dict((e, w) for e, w, _ in rows)[21] == 14 and dict((e, w) for e, w, _ in rows)[22] == 12
    print("G4 PASS: longest native chain (ell, blocks, h = ceil(log3 N)):", rows)


def g5():
    L = Level(5)
    for _ in range(3):
        L.step()
    pc = [p for p in L.pieces if p[4] == (1, 0, 1)]
    assert len(pc) == 1
    a0, a1, s, b, w = pc[0]
    assert (a0, a1, s, b) == (Fraction(21), Fraction(83, 3), 5, 29)
    ns = [x for x, i in L.native_starts() if L.pieces[i][4] == (1, 0, 1)]
    assert ns == [25]
    assert [native_block(25, 16), native_block(19, 16), native_block(29, 16)] == [19, 29, 22]
    print("G5 PASS: ell = 5, word 101: domain [21, 83/3), 32 y = 27 x + 29, the one start 25 -> 19 -> 29 -> 22")


if __name__ == "__main__":
    g5()
    g1()
    g2_g3_g4()
    print(f"wall time {time.time() - T0:.1f} s")
