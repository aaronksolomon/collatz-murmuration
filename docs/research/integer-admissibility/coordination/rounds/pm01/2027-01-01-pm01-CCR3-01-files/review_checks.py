"""Checks for the outside review CCR3/01 of the structure program (2027-01-01).

One program, written without opening the scripts of any seat or of the steward.
Needs Python 3.10 or later and numpy. Run from this directory.

    python3 review_checks.py digits 400000   # C72, C73: digit changes of the powers of 3
    python3 review_checks.py c75             # C74, C75 at 63 and 64 digits
    python3 review_checks.py notes           # C43 ratios; the notes S(h); local and size factors; divisors of G
    python3 review_checks.py tree            # leaf counts of the inverse trees; the square-root candidate
    python3 review_checks.py width           # what is left of the notes when wider arcs are removed
    python3 review_checks.py residue         # the loudest note left by two families of arcs, and where it sits
    python3 review_checks.py all             # everything, with 400000 powers (about 40 seconds)
"""

import itertools
import math
import sys
from collections import Counter
from fractions import Fraction

import numpy as np


def check_digits(rows: int) -> None:
    """Padded binary digit changes of 3^t, t < rows, against the fair-coin model."""
    theta: float = math.log2(3)
    x: int = 1
    total: int = 0
    z: list[float] = []
    for t in range(rows):
        length: int = x.bit_length()
        changes: int = (x ^ (x << 1)).bit_count()
        total += changes
        if t >= 200:
            z.append((changes - ((length - 1) / 2 + 2)) / math.sqrt((length - 1) / 4))
        x *= 3
    n: int = len(z)
    mean: float = sum(z) / n
    var: float = sum((a - mean) ** 2 for a in z) / n
    print(f"rows {rows}: 4S/J^2 = {4 * total / rows**2:.6f}; log2(3) = {theta:.6f}")
    print(f"rows from 200, standardized: mean {mean:.4f}, variance {var:.4f}")
    for k in range(1, 6):
        c: float = sum((z[i] - mean) * (z[i + k] - mean) for i in range(n - k)) / (n - k) / var
        print(f"  lag {k}: correlation {c:+.4f}; (-1/3)^k = {(-1 / 3) ** k:+.4f}")
    block: int = 100
    sums: list[float] = [sum(z[i : i + block]) / math.sqrt(block) for i in range(0, n - block + 1, block)]
    bmean: float = sum(sums) / len(sums)
    bvar: float = sum((b - bmean) ** 2 for b in sums) / len(sums)
    print(f"sums over {block} rows: variance {bvar:.3f} from {len(sums)} blocks; predicted 0.5")


def window_total(seed: int, j: int) -> int:
    """Changes among the lowest j binary digits of 3^t * seed over ceil(0.64 j) rows."""
    rows: int = math.ceil(0.64 * j)
    mask: int = (1 << j) - 1
    pair_mask: int = (1 << (j - 1)) - 1
    x: int = seed & mask
    total: int = 0
    for _ in range(rows):
        total += ((x ^ (x >> 1)) & pair_mask).bit_count()
        x = (3 * x) & mask
    return total


def check_c75() -> None:
    for j in (63, 64):
        modulus: int = 1 << j
        inv7: int = pow(7, -1, modulus)
        inv189: int = pow(189, -1, modulus)
        seeds: dict[str, int] = {
            "1": 1,
            "-1": modulus - 1,
            "1/7": inv7,
            "-1/7": modulus - inv7,
            "3/7": 3 * inv7 % modulus,
            "-3/7": modulus - 3 * inv7 % modulus,
            "1/189": inv189,
            "-1/189": modulus - inv189,
        }
        print(f"j = {j}, rows {math.ceil(0.64 * j)}")
        for name, seed in seeds.items():
            print(f"  seed {name:>6}: {window_total(seed, j)} changes")


def row_values(v: int) -> tuple[int, int, list[int]]:
    """The critical row with v odd steps: m, G = 2^m + 3^v, and c_U for every word U."""
    m: int = round(v * math.log2(3))
    big_g: int = 2**m + 3**v
    values: list[int] = []
    for positions in itertools.combinations(range(m), v):
        c: int = 0
        for j, a in enumerate(positions, start=1):
            c += 3 ** (v - j) * (1 << a)
        values.append(c)
    return m, big_g, values


def factorize(n: int) -> dict[int, int]:
    factors: dict[int, int] = {}
    d: int = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def check_notes() -> None:
    print("C43 ratios and the mean square of the notes")
    for v in range(9, 14):
        m, big_g, values = row_values(v)
        k: int = len(values)
        counts: Counter[int] = Counter(c % big_g for c in values)
        pairs: int = sum(n * (n - 1) for n in counts.values())
        line: str = f"  v={v} m={m} K={k} G={big_g}: ordered pairs {pairs}, ratio {pairs / (k * k / big_g):.3f}"
        if big_g < 3_000_000:
            f = np.zeros(big_g)
            for r, n in counts.items():
                f[r] = n
            s = np.abs(np.fft.fft(f))
            h: int = int(np.argmax(s[1:])) + 1
            line += (
                f"; mean |S|^2/K = {(s[1:] ** 2).mean() / k:.3f}; loudest {s[h] / k:.3f} K"
                f" at h/G near {Fraction(h, big_g).limit_denominator(300)}"
            )
        print(line)

    print("Local factor times size factor, against the note itself (in units of K)")
    smooth: tuple[int, ...] = (2, 4, 8, 16, 32, 64, 3, 9, 27, 81, 243, 6, 12, 18, 36, 54)
    coprime: tuple[int, ...] = (5, 7, 11, 13, 25, 49)
    for v in (12, 13):
        m, big_g, values = row_values(v)
        ci = np.array(values, dtype=np.int64)
        cf = ci.astype(np.float64)
        k = len(values)
        rows: list[tuple[float, int, int, float, float]] = []
        for q in smooth + coprime:
            for p in range(1, q):
                if math.gcd(p, q) != 1:
                    continue
                h = round(big_g * p / q)
                beta: float = h / big_g - p / q
                local: float = abs(np.exp(2j * np.pi * ((p * ci) % q) / q).mean())
                size: float = abs(np.exp(2j * np.pi * beta * cf).mean())
                note: float = abs(np.exp(2j * np.pi * ((h * ci) % big_g) / big_g).mean())
                rows.append((note, q, p, local, size))
        rows.sort(reverse=True)
        print(f"  v={v}: note, q, p, local, size, product")
        for note, q, p, local, size in rows[:8]:
            print(f"    {note:.3f}  {q:3d} {p:3d}  {local:.3f}  {size:.3f}  {local * size:.3f}")
        for q2 in (16, 32, 64):
            note, q, p, local, size = max(r for r in rows if r[1] == q2)
            print(f"    loudest at q={q}: {note:.3f} at p={p}; local {local:.3f}, size {size:.3f}, product {local * size:.3f}")
        other = [r for r in rows if r[1] in coprime]
        print(
            f"    denominators prime to 6: loudest {max(r[0] for r in other) * math.sqrt(k):.1f} sqrt(K);"
            f" G mod 5 = {big_g % 5}"
        )

    print("Small prime factors of G")
    for v in range(9, 15):
        m, big_g, values = row_values(v)
        ci = np.array(values, dtype=np.int64)
        k = len(values)
        parts: list[str] = []
        for p in factorize(big_g):
            if p < 2000:
                best: float = max(abs(np.exp(2j * np.pi * ((t * ci) % p) / p).mean()) for t in range(1, min(p, 60)))
                parts.append(f"p={p}: {best * math.sqrt(k):.1f} sqrt(K)")
        print(f"  v={v} G={big_g}: " + ("; ".join(parts) if parts else "no prime factor below 2000"))


def tree_levels(root: int, depth: int) -> list[int]:
    """Leaf counts of the inverse tree of the shortcut map above root, multiples of 3 removed."""
    current: list[int] = [root]
    counts: list[int] = [1]
    for _ in range(depth):
        nxt: list[int] = []
        for b in current:
            nxt.append(2 * b)
            t: int = 2 * b - 1
            if t % 3 == 0 and (t // 3) % 3 != 0:
                nxt.append(t // 3)
        current = nxt
        counts.append(len(current))
    return counts


def check_tree() -> None:
    print("Mean and extremes over all residues")
    for k in range(1, 9):
        modulus: int = 3 ** (k + 1)
        counts: list[int] = [tree_levels(a, k)[k] for a in range(1, modulus) if a % 3 != 0]
        mean: float = sum(counts) / len(counts)
        print(
            f"  depth {k}: mean {mean:.4f}; (4/3)^k = {(4 / 3) ** k:.4f};"
            f" least {min(counts) / mean:.2f}, greatest {max(counts) / mean:.2f} of the mean"
        )
    print("Single trees to depth 50: z_k = (3 N_k - 4 N_{k-1}) / sqrt(2 N_{k-1}), k = 13..50")
    for root in (1, 5, 7, -1, 11, 25, 13, 17, 35, 101):
        n: list[int] = tree_levels(root, 50)
        z: dict[int, float] = {k: (3 * n[k] - 4 * n[k - 1]) / math.sqrt(2 * n[k - 1]) for k in range(13, 51)}

        def rms(lo: int, hi: int) -> float:
            return math.sqrt(sum(z[k] ** 2 for k in range(lo, hi + 1)) / (hi - lo + 1))

        ks: list[int] = list(range(13, 51))
        mean_z: float = sum(z[k] for k in ks) / len(ks)
        lag1: float = sum((z[k] - mean_z) * (z[k + 1] - mean_z) for k in ks[:-1]) / sum((z[k] - mean_z) ** 2 for k in ks)
        print(
            f"  root {root:4d}: rms {rms(13, 25):.2f}, {rms(26, 38):.2f}, {rms(39, 50):.2f} in three depth ranges;"
            f" greatest |z| {max(abs(z[k]) for k in ks):.2f}; lag-1 correlation {lag1:+.2f}"
        )


def check_width() -> None:
    """Remove every h within w of G*p/q, q = 2^i 3^j <= 32768, and report the loudest note left."""
    smooth: list[int] = sorted(2**i * 3**j for i in range(16) for j in range(10) if 2**i * 3**j <= 32768)
    for v in (12, 14):
        m, big_g, values = row_values(v)
        k: int = len(values)
        f = np.zeros(big_g)
        for r, n in Counter(c % big_g for c in values).items():
            f[r] = n
        s = np.abs(np.fft.fft(f)) / math.sqrt(k)
        centres: list[np.ndarray] = []
        for q in smooth:
            ps = np.array([p for p in range(q) if math.gcd(p, q) == 1], dtype=np.float64)
            centres.append(big_g * ps / q)
        centre = np.unique(np.concatenate(centres))
        h = np.arange(big_g, dtype=np.float64)
        idx = np.clip(np.searchsorted(centre, h), 1, len(centre) - 1)
        dist = np.minimum(np.abs(h - centre[idx - 1]), np.abs(centre[idx] - h))
        dist = np.minimum(dist, np.minimum(h, big_g - h))
        print(f"v={v} m={m} G={big_g} K={k}: {len(centre)} fractions")
        for w in (2, 4, 8, 16, 32, 64):
            keep = dist > w
            top = int(np.argmax(np.where(keep, s, 0.0)))
            frac = Fraction(top, big_g).limit_denominator(243)
            delta = top - big_g * frac.numerator / frac.denominator
            print(
                f"  width {w:2d}: kept {keep.mean():.3f}; loudest left {s[top]:6.2f} sqrt(K) at h = G*{frac} {delta:+.1f};"
                f" mean |S|^2/K left {((s[keep] ** 2).mean() if keep.any() else float('nan')):.3f}"
            )


def check_residue() -> None:
    """Loudest note outside arcs of half-width 2 around G*p/q, for two families of q = 2^i 3^j <= 32768.

    Family A: i <= 8 and j <= 7. Family B: every i and j. The note is then placed at the
    fraction of least 3-smooth denominator within half a unit of h.
    """
    family_a: list[int] = sorted(2**i * 3**j for i in range(9) for j in range(8) if 2**i * 3**j <= 32768)
    family_b: list[int] = sorted(2**i * 3**j for i in range(16) for j in range(10) if 2**i * 3**j <= 32768)
    for v in (12, 14):
        m, big_g, values = row_values(v)
        k: int = len(values)
        f = np.zeros(big_g)
        for r, n in Counter(c % big_g for c in values).items():
            f[r] = n
        s = np.abs(np.fft.fft(f)) / math.sqrt(k)
        h = np.arange(big_g, dtype=np.float64)
        every: list[int] = sorted(2**i * 3**j for i in range(24) for j in range(15) if 2**i * 3**j <= big_g // 20)
        print(f"v={v} m={m} G={big_g} K={k}")
        for label, family in (("A", family_a), ("B", family_b)):
            keep = np.ones(big_g, dtype=bool)
            keep[0] = False
            for q in family:
                keep &= np.abs(h - np.round(h * q / big_g) * big_g / q) > 2
            top: int = int(np.argmax(np.where(keep, s, 0.0)))
            top = min(top, big_g - top)
            place: str = "no 3-smooth denominator below G/20"
            for q in every:
                num: int = round(top * q / big_g)
                if abs(top - num * big_g / q) <= 0.5:
                    place = f"{Fraction(num, q)} (offset {top - num * big_g / q:+.2f}; q/G = {q / big_g:.5f})"
                    break
            print(f"  family {label}: kept {keep.mean():.3f}; loudest left {s[top]:6.2f} sqrt(K) at h={top}: {place}")


def main() -> None:
    what: str = sys.argv[1] if len(sys.argv) > 1 else "all"
    rows: int = int(sys.argv[2]) if len(sys.argv) > 2 else 400_000
    if what in ("digits", "all"):
        check_digits(rows)
    if what in ("c75", "all"):
        check_c75()
    if what in ("notes", "all"):
        check_notes()
    if what in ("tree", "all"):
        check_tree()
    if what == "width":
        check_width()
    if what == "residue":
        check_residue()


if __name__ == "__main__":
    main()
