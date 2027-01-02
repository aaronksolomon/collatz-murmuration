"""CCR2/04 run R7: an independent recomputation of GORGE2/01 run B (fair 3x+1 pair chain).

Prints the same table as run B (step lines, then the port table and the twelve q rows), followed by
the intersection and the exact corners of E_{+1}N_- with s from run A.
"""
from fractions import Fraction

import numpy as np

H, Z, L, U0 = 13, 131072, 1600, 10
D = 1 << 31
W = 2 * Z + 1
N = W * (H + 1)
P3 = [3 ** j for j in range(H + 2)]


def fold_index(h: np.ndarray, z: np.ndarray) -> np.ndarray:
    flip = (h < 0) | ((h == 0) & (z < 0))
    h2 = np.where(flip, -h, h)
    z2 = np.where(flip, -z, z)
    out = (h2 > H) | (np.abs(z2) > Z)
    return np.where(out, N, h2 * W + np.clip(z2, -Z, Z) + Z)


def idx(g: int, z: int) -> int:
    if g < 0 or (g == 0 and z < 0):
        g, z = -g, -z
    return N if (g > H or abs(z) > Z) else g * W + z + Z


def edges() -> tuple[np.ndarray, np.ndarray]:
    g = np.repeat(np.arange(H + 1, dtype=np.int64), W)
    z = np.tile(np.arange(-Z, Z + 1, dtype=np.int64), H + 1)
    p3 = np.array(P3, dtype=np.int64)
    res = []
    for e in (0, 1):
        f = (z + e) & 1
        h = g + f - e
        c = e + np.maximum(h, 0) - g
        y = p3[c] * z + p3[np.maximum(-h, 0)] * f - p3[np.maximum(h, 0)] * e
        if np.any(y % 2):
            raise ValueError("odd numerator")
        res.append(fold_index(h, y // 2))
    return res[0], res[1]


def main() -> None:
    e0, e1 = edges()
    i00, i01 = idx(0, 0), idx(0, 1)
    masses = [np.zeros(N + 1, dtype=np.int64) for _ in range(3)]  # fusion, sign, exit

    def fix(ms: list[np.ndarray]) -> None:
        for k, arr in enumerate(ms):
            arr[N] = D if k == 2 else 0
            arr[i00] = D if k == 0 else 0
            arr[i01] = D if k == 1 else 0

    fix(masses)
    first = (0, 0, 0)
    print("step,n,fusion,sign,exit")
    for n in range(1, L + 1):
        new = []
        for arr in masses:
            b = np.empty_like(arr)
            b[:N] = (arr[e0] + arr[e1]) // 2
            b[N] = arr[N]
            new.append(b)
        first = tuple(int(new[k][i01]) for k in range(3))
        fix(new)
        masses = new
        if n % 32 == 0 or n == L:
            print(f"step,{n},{first[0]},{first[1]},{first[2]}")
    if sum(first) > D:
        raise ValueError("start masses exceed D")
    fu, si, ex = masses
    gg = np.repeat(np.arange(H + 1, dtype=np.int64), W)
    zz = np.tile(np.arange(-Z, Z + 1, dtype=np.int64), H + 1)
    p3 = np.array(P3, dtype=np.int64)
    print("height,radius,gap,count,skip,low,g_min,z_min,high,g_max,z_max")
    qrows = []
    for h in range(U0, H + 1):
        radius = Z // 4
        while radius <= Z:
            base = (gg <= h) & (np.abs(zz) <= radius) & ((gg > 0) | (zz >= 0))
            base &= ~((gg > 0) & (zz % 3 == 0))
            base &= ~((gg < h) & (2 * np.abs(zz) + p3[np.minimum(gg, H + 1)] <= radius))

            def stats(mask: np.ndarray) -> tuple[int, int, int, int, int, int, int, int]:
                sel = np.nonzero(mask)[0]
                exits = ex[sel]
                skipped = int(np.sum(exits == D))
                keep = sel[exits != D]
                if keep.size == 0:
                    return 0, skipped, D, 0, 0, D, 0, 0
                den = D - ex[keep]
                a = fu[keep] * D // den
                b = si[keep] * D // den
                ia, ib = int(np.argmin(a)), int(np.argmin(b))
                return (keep.size, skipped, int(a[ia]), int(gg[keep[ia]]), int(zz[keep[ia]]),
                        int(b[ib]), int(gg[keep[ib]]), int(zz[keep[ib]]))

            for g in range(h + 1):
                if h in (U0, H):
                    cnt, sk, lo, gl, zl, fail, gu, zu = stats(base & (gg == g))
                    print(f"{h},{radius},{g},{cnt},{sk},{lo},{gl},{zl},{D - fail},{gu},{zu}")
            cnt, sk, lo, gl, zl, fail, gu, zu = stats(base)
            print(f"{h},{radius},-1,{cnt},{sk},{lo},{gl},{zl},{D - fail},{gu},{zu}")
            qlo = first[0] + lo * first[2] // D
            qhi = D - first[1] - fail * first[2] // D
            print(f"q,{h},{radius},{qlo},{qhi}")
            qrows.append((qlo, qhi))
            radius *= 2
    lo_all = max(r[0] for r in qrows)
    hi_all = min(r[1] for r in qrows)
    print(f"intersection,{lo_all},{hi_all}")
    s_mid, s_err = 282462127631870479, 1076904365672616
    s_lo = Fraction(s_mid - s_err, 1 << 60)
    s_hi = Fraction(s_mid + s_err, 1 << 60)
    q_lo, q_hi = Fraction(lo_all, D), Fraction(hi_all, D)

    def e_of(q: Fraction, s: Fraction) -> Fraction:
        return (1 / q - 1 / (1 - s)) / 2

    e_lo, e_hi = e_of(q_hi, s_hi), e_of(q_lo, s_lo)
    print(f"corners,{float(e_lo):.10f},{float(e_hi):.10f}")
    print(f"corners_exact_floor_ceil_1e-6,{(e_lo * 10**6).__floor__()},{(e_hi * 10**6).__ceil__()}")


if __name__ == "__main__":
    main()
