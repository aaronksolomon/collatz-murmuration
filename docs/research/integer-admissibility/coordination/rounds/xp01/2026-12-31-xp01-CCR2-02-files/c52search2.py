"""CCR2/02: an independent search behind C52, version 2 (adds a pivot split for large right sides).

C52: for every B >= 1 and every r prime to 3, at least B/4 of {2^i r / 3^B}, 0 <= i < 4B,
lie in [1/4, 3/4]. A failing window has a half of 2B interfaces with at most
k = floor((B-1)/8) changes of binary digit (GALENA1/08, 21:23). Each such half, reflected
to begin with digit 0, is found by a meet-in-the-middle join on its change positions.
"""
import sys

import numpy as np

SHIFT = 64
MOD = 1 << SHIFT


def hits(r: int, q: int, n: int) -> int:
    """Number of i < n with 2^i r / q (mod 1) strictly inside (1/4, 3/4)."""
    h = 0
    for _ in range(n):
        if q < 4 * r < 3 * q:
            h += 1
        r = 2 * r % q
    return h


def direct_hits(q: int, n: int, lo: int, hi: int) -> tuple[np.ndarray, np.ndarray]:
    """All units r in [lo, hi) with their hit counts over n doublings (numpy, q < 2^62)."""
    r = np.arange(lo, hi, dtype=np.int64)
    r = r[r % 3 != 0]
    v = r.copy()
    h = np.zeros(r.size, dtype=np.int64)
    for _ in range(n):
        h += (4 * v > q) & (4 * v < 3 * q)
        v = (2 * v) % q
    return r, h


def combos(n: int, t: int) -> np.ndarray:
    """All t-subsets of range(n) as rows of increasing positions."""
    if t == 0:
        return np.zeros((1, 0), dtype=np.int64)
    cur = np.arange(n, dtype=np.int64)[:, None]
    for _ in range(t - 1):
        last = cur[:, -1]
        cnt = n - 1 - last
        keep = cnt > 0
        cur, last, cnt = cur[keep], last[keep], cnt[keep]
        rep = np.repeat(cur, cnt, axis=0)
        base = np.repeat(last + 1, cnt)
        offs = np.arange(int(cnt.sum()), dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        cur = np.hstack([rep, (base + offs)[:, None]])
    return cur


def side_values(pos: np.ndarray, u: np.ndarray, first_sign: int, offset: int) -> np.ndarray:
    """Fixed-point sum of signed terms, modulo 2^64, for each row of positions."""
    with np.errstate(over="ignore"):
        val = np.full(pos.shape[0], np.uint64(offset % MOD), dtype=np.uint64)
        sign = first_sign
        for b in range(pos.shape[1]):
            if sign > 0:
                val = val + u[pos[:, b]]
            else:
                val = val - u[pos[:, b]]
            sign = -sign
    return val


def search(B: int, budget: int) -> dict[int, int]:
    """Reflected half starts r0 < Q/2 with j <= budget changes in 2B interfaces; value j."""
    Q = 3 ** B
    s = 2 * B
    D = 1 << (s + 1)
    u = np.array([(((Q << (s - i)) % D) << SHIFT) // D for i in range(s)], dtype=np.uint64)
    w = (Q << SHIFT) // D
    found: dict[int, int] = {}
    cache: dict[tuple[int, int], np.ndarray] = {}
    for j in range(1, budget + 1):
        j1 = j // 2
        j2 = j - j1
        if j2 > 4:
            cache.clear()
            pivot_join(B, j, j1, j2, u, w, found)
            continue
        left = cache.setdefault((j1, 0), combos(s, j1))
        right = cache.setdefault((j2, 1), combos(s, j2))
        lv = side_values(left, u, 1, 0)
        right_sign = -1 if j1 % 2 else 1
        rv = side_values(right, u, right_sign, -w if j % 2 else 0)
        order = np.argsort(rv, kind="stable")
        ys = rv[order]
        with np.errstate(over="ignore"):
            a = np.uint64(0) - lv - np.uint64(w + 10)
            b = a + np.uint64(w + 20)
        wrap = b < a
        lo = np.searchsorted(ys, a, side="left")
        hi = np.searchsorted(ys, b, side="right")
        cnt = np.where(wrap, (ys.size - lo) + hi, hi - lo)
        for li in np.nonzero(cnt)[0]:
            if wrap[li]:
                idx = list(range(int(lo[li]), ys.size)) + list(range(0, int(hi[li])))
            else:
                idx = range(int(lo[li]), int(hi[li]))
            lp = [int(x) for x in left[li]]
            for yi in idx:
                rp = [int(x) for x in right[order[yi]]]
                if lp and rp and lp[-1] >= rp[0]:
                    continue
                positions = lp + rp
                L = sum((1 if a_ % 2 == 0 else -1) << (s - p) for a_, p in enumerate(positions))
                L -= j % 2
                c = (-Q * L) % D
                if not (0 < c < Q) or c % 3 == 0:
                    continue
                num = Q * L + c
                if num % D:
                    raise ValueError("identity fails")
                r0 = num // D
                if not (0 < 2 * r0 < Q) or r0 % 3 == 0:
                    raise ValueError("start out of range")
                if hits(r0, Q, s) != j:
                    raise ValueError("change count differs")
                if r0 in found:
                    raise ValueError("start found twice")
                found[r0] = j
    return found


def exact_accept(B: int, j: int, positions: list[int], found: dict[int, int]) -> None:
    """Exact test of one ordered change sequence; record the reflected start if admissible."""
    Q = 3 ** B
    s = 2 * B
    D = 1 << (s + 1)
    L = sum((1 if a_ % 2 == 0 else -1) << (s - p) for a_, p in enumerate(positions))
    L -= j % 2
    c = (-Q * L) % D
    if not (0 < c < Q) or c % 3 == 0:
        return
    num = Q * L + c
    if num % D:
        raise ValueError("identity fails")
    r0 = num // D
    if not (0 < 2 * r0 < Q) or r0 % 3 == 0:
        raise ValueError("start out of range")
    if hits(r0, Q, s) != j:
        raise ValueError("change count differs")
    if r0 in found:
        raise ValueError("start found twice")
    found[r0] = j


def pivot_join(B: int, j: int, j1: int, j2: int, u: np.ndarray, w: int, found: dict[int, int]) -> None:
    """Join by the first right position p: left rows end below p, right rows start at p."""
    s = 2 * B
    left = combos(s, j1).astype(np.uint8)
    lv = side_values(left, u, 1, 0)
    last = left[:, -1].astype(np.int64) if j1 else np.full(1, -1, dtype=np.int64)
    by_last = np.argsort(last, kind="stable")
    left, lv, last = left[by_last], lv[by_last], last[by_last]
    right_sign = -1 if j1 % 2 else 1
    allowance = 12
    for p in range(j1, s - j2 + 1):
        nq = int(np.searchsorted(last, p, side="left"))
        if nq == 0:
            continue
        rest = (combos(s - p - 1, j2 - 1) + (p + 1)).astype(np.uint8)
        right = np.hstack([np.full((rest.shape[0], 1), p, dtype=np.uint8), rest])
        del rest
        rv = side_values(right, u, right_sign, -w if j % 2 else 0)
        order = np.argsort(rv, kind="stable")
        ys = rv[order]
        x = lv[:nq]
        with np.errstate(over="ignore"):
            a = np.uint64(0) - x - np.uint64(w + allowance)
            b = a + np.uint64(w + 2 * allowance)
        wrap = b < a
        lo = np.searchsorted(ys, a, side="left")
        hi = np.searchsorted(ys, b, side="right")
        cnt = np.where(wrap, (ys.size - lo) + hi, hi - lo)
        for li in np.nonzero(cnt)[0]:
            if wrap[li]:
                idx = list(range(int(lo[li]), ys.size)) + list(range(0, int(hi[li])))
            else:
                idx = range(int(lo[li]), int(hi[li]))
            lp = [int(t) for t in left[li]]
            for yi in idx:
                rp = [int(t) for t in right[order[yi]]]
                exact_accept(B, j, lp + rp, found)


def validate() -> None:
    minima = {3: 5, 4: 5, 5: 7, 6: 6, 7: 8, 8: 8, 9: 10, 10: 7, 11: 8, 12: 9, 13: 11, 14: 12}
    for B in range(3, 15):
        Q = 3 ** B
        _, h = direct_hits(Q, 4 * B, 1, (Q + 1) // 2)
        if int(h.min()) != minima[B]:
            raise ValueError(f"direct minimum differs at {B}")
        print(f"direct-min B={B} min={int(h.min())} ledger={minima[B]}", flush=True)
    checks = [(B, min(4, 2 * B)) for B in range(3, 13)] + [(B, 9) for B in range(9, 13)]
    for B, budget in checks:
        Q = 3 ** B
        r, h = direct_hits(Q, 2 * B, 1, (Q + 1) // 2)
        ref = set(int(x) for x in r[h <= budget])
        got = search(B, budget)
        if set(got) != ref:
            raise ValueError(f"set differs at B={B} budget={budget}")
        print(f"set-equal B={B} budget={budget} size={len(ref)}", flush=True)


def target(B: int) -> None:
    Q = 3 ** B
    s = 2 * B
    k = (B - 1) // 8
    found = search(B, k)
    back = pow(2, -s, Q)
    best, witness, bad = None, 0, 0
    for r0 in found:
        for start in (r0, r0 * back % Q):
            h = hits(start, Q, 4 * B)
            if 4 * h < B:
                bad += 1
                print(f"VIOLATION B={B} start={start} hits={h}", flush=True)
            if best is None or h < best or (h == best and start < witness):
                best, witness = h, start
    print(f"target {B} {len(found)} {'-' if best is None else best} {bad} {witness}", flush=True)


def main() -> None:
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    if len(sys.argv) > 3 and sys.argv[3] == "validate":
        validate()
    for B in range(lo, hi + 1):
        target(B)


if __name__ == "__main__":
    main()
