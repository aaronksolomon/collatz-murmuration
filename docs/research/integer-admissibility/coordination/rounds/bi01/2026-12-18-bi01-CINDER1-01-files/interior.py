"""interior.py -- BI01 CINDER1/01, run R7.

Interior digits of single powers against pseudorandom digits of the same length.

Objects (each with the lowest 64 and the highest 64 digits removed):
  A  3^k in base 2,  B  2^k in base 3,  C  5^k in base 2 (another independent pair),
  X  m^k in base x over F_2, m = x^2+x+1 (the carry-free control; it has the clock).
For every object a vector of statistics is computed and each statistic is placed in the
ensemble of the same statistic over NENS pseudorandom digit strings of the same length
and base (numpy default_rng, fixed seed).  The output is the percentile of the object in
that ensemble.  If the interior is indistinguishable from random at this resolution, the
percentiles of many powers are uniform on (0, 1); that is tested per statistic by
Kolmogorov-Smirnov.

Usage: python3 interior.py NPOW K0 KSTEP NENS KBIG outfile
"""
import sys
import zlib

import numpy as np
from scipy import stats

NPOW, K0, KSTEP, NENS, KBIG = (int(v) for v in sys.argv[1:6])
OUT = open(sys.argv[6], "w")
CUT = 64
_P3: dict[int, int] = {}


def bits_low_first(n: int) -> np.ndarray:
    raw = n.to_bytes((n.bit_length() + 7) // 8, "little")
    return np.unpackbits(np.frombuffer(raw, dtype=np.uint8), bitorder="little")[: n.bit_length()]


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


def tern_digits(n: int) -> np.ndarray:
    nd = 1
    p = 3
    while p <= n:
        p *= 3
        nd += 1
    return np.array(tern_low_first(n, nd), dtype=np.uint8)


def poly_power(k: int) -> np.ndarray:
    """Coefficients of (1 + x + x^2)^k over F_2, lowest first."""
    r = np.array([1], dtype=np.uint8)
    for bit in bin(k)[2:]:
        sq = np.zeros(2 * len(r) - 1, dtype=np.uint8)
        sq[::2] = r
        r = sq
        if bit == "1":
            t = np.zeros(len(r) + 2, dtype=np.uint8)
            t[: len(r)] ^= r
            t[1 : len(r) + 1] ^= r
            t[2:] ^= r
            r = t
    return r


def longest_run(seq: np.ndarray, d: int) -> int:
    hit = np.concatenate(([0], (seq == d).astype(np.int8), [0]))
    edges = np.flatnonzero(np.diff(hit))
    return int((edges[1::2] - edges[::2]).max()) if len(edges) else 0


def stat_vector(seq: np.ndarray, base: int, blocks: tuple[int, ...]) -> dict[str, float]:
    n = len(seq)
    out: dict[str, float] = {}
    counts = np.bincount(seq, minlength=base)
    out["freq"] = float(((counts - n / base) ** 2 / (n / base)).sum())
    for m in blocks:
        nb = n // m
        code = np.zeros(nb, dtype=np.int64)
        for j in range(m):
            code = code * base + seq[j : nb * m : m]
        c = np.bincount(code, minlength=base**m)
        out[f"blk{m}"] = float(((c - nb / base**m) ** 2 / (nb / base**m)).sum())
    ind = (seq != 0).astype(np.float64)
    p = (base - 1) / base
    cen = ind - p
    for w in (16, 256, 4096):
        nw = n // w
        sums = cen[: nw * w].reshape(nw, w).sum(axis=1)
        out[f"vr{w}"] = float(sums.var(ddof=1) / (w * p * (1 - p)))
    out["sup"] = float(np.abs(np.cumsum(cen)).max() / np.sqrt(n * p * (1 - p)))
    for d in range(base):
        out[f"run{d}"] = float(longest_run(seq, d))
    f = np.fft.rfft(cen)
    power = (f.real**2 + f.imag**2)[1:]
    out["fft"] = float(power.max() / power.mean())
    ac = np.fft.irfft(f.real**2 + f.imag**2)[1:65] / (n * p * (1 - p))
    out["ac"] = float(np.abs(ac).max() * np.sqrt(n))
    packed = np.packbits(seq) if base == 2 else seq.tobytes()
    out["zlib"] = float(len(zlib.compress(packed.tobytes() if base == 2 else packed, 6)))
    return out


def percentile(value: float, ens: np.ndarray) -> float:
    return float((np.sum(ens < value) + 0.5 * np.sum(ens == value) + 0.5) / (len(ens) + 1))


def run_family(name: str, seqs: list[tuple[int, np.ndarray]], base: int, blocks: tuple[int, ...], seed: int) -> None:
    rng = np.random.default_rng(seed)
    table: dict[str, list[float]] = {}
    for k, seq in seqs:
        seq = seq[CUT:-CUT]
        n = len(seq)
        obs = stat_vector(seq, base, blocks)
        ens = [stat_vector(rng.integers(0, base, n, dtype=np.uint8), base, blocks) for _ in range(NENS)]
        line = [f"OBJ {name} k={k} n={n}"]
        for key, val in obs.items():
            e = np.array([x[key] for x in ens])
            pc = percentile(val, e)
            table.setdefault(key, []).append(pc)
            line.append(f"{key}={val:.4g}[{np.median(e):.4g};{pc:.3f}]")
        OUT.write(" ".join(line) + "\n")
        OUT.flush()
    if len(seqs) >= 8:
        allp = []
        for key, pcs in table.items():
            ks = stats.kstest(pcs, "uniform")
            allp += pcs
            OUT.write(
                f"SUM {name} {key} n={len(pcs)} mean_pct={np.mean(pcs):.3f} min={min(pcs):.3f} max={max(pcs):.3f} KS_p={ks.pvalue:.3f}\n"
            )
        ks = stats.kstest(allp, "uniform")
        ext = sum(1 for v in allp if v < 0.025 or v > 0.975)
        OUT.write(f"ALL {name} n={len(allp)} outside_central_95pct={ext} expected={0.05 * len(allp):.1f} KS_p={ks.pvalue:.3f}\n")
    OUT.flush()


ks_list = [K0 + KSTEP * i for i in range(NPOW)]
BIN_BLOCKS, TER_BLOCKS = (2, 4, 8), (2, 3, 5)
run_family("A:3^k_base2", [(k, bits_low_first(3**k)) for k in ks_list], 2, BIN_BLOCKS, 11)
run_family("B:2^k_base3", [(k, tern_digits(2**k)) for k in ks_list], 3, TER_BLOCKS, 12)
run_family("C:5^k_base2", [(k, bits_low_first(5**k)) for k in ks_list], 2, BIN_BLOCKS, 13)
run_family("X:m^k_base_x", [(k, poly_power(k)) for k in ks_list[:8]], 2, BIN_BLOCKS, 14)
run_family("A:3^k_base2:big", [(KBIG, bits_low_first(3**KBIG))], 2, (2, 4, 8, 12), 15)
run_family("B:2^k_base3:big", [(KBIG, tern_digits(2**KBIG))], 3, (2, 3, 5, 7), 16)
OUT.close()
