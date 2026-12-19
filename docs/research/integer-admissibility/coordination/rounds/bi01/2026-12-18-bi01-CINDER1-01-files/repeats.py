"""repeats.py -- BI01 CINDER1/01, run R6.  Independent recomputation of GALENA1's statistic R(K).

R(K) = greatest length of a block of digits occurring at two distinct places among the ordinary
base-b words of a^1, ..., a^K (overlaps and different words allowed, no padding), as defined in
GALENA1/01 section 3, for (a, b) = (3, 2) and (2, 3).  Every window is encoded as an integer,
the codes are sorted, and equal neighbours are looked for; exact.  Also prints the longest run of
one repeated digit inside a single word, for comparison.

Usage: python3 repeats.py KMAX outfile
"""
import sys

import numpy as np

KMAX = int(sys.argv[1])
OUT = open(sys.argv[2], "w")
_P3: dict[int, int] = {}


def tern_low_first(n: int, nd: int) -> list[int]:
    if nd <= 32:
        out = []
        for _ in range(nd):
            n, r = divmod(n, 3)
            out.append(r)
        return out
    h = nd // 2
    if h not in _P3:
        _P3[h] = 3**h
    q, r = divmod(n, _P3[h])
    return tern_low_first(r, h) + tern_low_first(q, nd - h)


def words(a: int, b: int) -> list[np.ndarray]:
    out, n = [], 1
    for _ in range(KMAX):
        n *= a
        if b == 2:
            raw = n.to_bytes((n.bit_length() + 7) // 8, "little")
            out.append(np.unpackbits(np.frombuffer(raw, dtype=np.uint8), bitorder="little")[: n.bit_length()])
        else:
            nd, p = 1, 3
            while p <= n:
                p *= 3
                nd += 1
            out.append(np.array(tern_low_first(n, nd), dtype=np.uint8))
    return out


def longest_run(seq: np.ndarray) -> int:
    edges = np.flatnonzero(np.diff(seq.astype(np.int8))) + 1
    cuts = np.concatenate(([0], edges, [len(seq)]))
    return int(np.diff(cuts).max())


def scan(a: int, b: int, wmax: int) -> None:
    ws = words(a, b)
    pad = np.zeros(wmax, dtype=np.uint8)
    cat = np.concatenate([np.concatenate((w, pad)) for w in ws])
    m = len(cat) - wmax
    codes = np.zeros(m, dtype=np.uint64)
    mult = np.uint64(1)
    for j in range(wmax):
        codes += cat[j : j + m].astype(np.uint64) * mult
        mult = np.uint64(int(mult) * b) if j + 1 < wmax else mult
    rem = np.concatenate([np.concatenate((np.arange(len(w), 0, -1), np.zeros(wmax, dtype=np.int64))) for w in ws])[:m].astype(np.int32)
    expo = np.concatenate([np.full(len(w) + wmax, i + 1, dtype=np.int32) for i, w in enumerate(ws)])[:m]
    runs = np.maximum.accumulate(np.array([longest_run(w) for w in ws]))
    k = 16
    while k <= KMAX:
        inside = expo <= k

        def has_repeat(length: int) -> bool:
            sel = inside & (rem >= length)
            vals = codes[sel] % np.uint64(b**length) if length < wmax else codes[sel]
            vals.sort()
            return bool(np.any(vals[1:] == vals[:-1]))

        lo, hi = 0, wmax          # has_repeat(lo) true, find the greatest true
        if has_repeat(wmax):
            OUT.write(f"R a={a} b={b} K={k} R>={wmax} (window cap reached)\n")
        else:
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if has_repeat(mid):
                    lo = mid
                else:
                    hi = mid
            OUT.write(f"R a={a} b={b} K={k} R={lo} digits={int((inside & (rem >= 1)).sum())} longest_single_digit_run={int(runs[k - 1])} ceiling={int(np.ceil(5 * np.log(k) / np.log(b))) + 2}\n")
        OUT.flush()
        k *= 2


scan(3, 2, 64)
scan(2, 3, 40)
OUT.close()
