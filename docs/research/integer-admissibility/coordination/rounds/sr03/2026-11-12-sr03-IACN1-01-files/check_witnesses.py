"""Stdlib-only fixed-witness replay; does not regenerate the sampled panels."""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path


def fit(values: list[float]) -> tuple[float, float]:
    count = len(values)
    center = (count + 1) / 2
    mean = math.fsum(values) / count
    slope = math.fsum((j - center) * (y - mean) for j, y in enumerate(values, 1)) / math.fsum(
        (j - center) ** 2 for j in range(1, count + 1)
    )
    residual = math.fsum((y - mean - slope * (j - center)) ** 2 for j, y in enumerate(values, 1))
    total = math.fsum((y - mean) ** 2 for y in values)
    return slope, 1 - residual / total if total else 1.0


def check(row: dict) -> None:  # noqa: C901 — keep the certificate's checking stages explicit.
    word = row["word"]
    coefficient, offset, modulus = 1, 0, 1
    prefixes = []
    # Direct affine composition and modular inversion, independent of the
    # collection tool's endpoint-parity incremental residue algorithm.
    for bit in word:
        if bit == "1":
            coefficient *= 3
            offset = 3 * offset + modulus
        modulus *= 2
        residue = (-offset * pow(coefficient, -1, modulus)) % modulus
        prefixes.append((residue or modulus, modulus))
    root = Fraction(offset, modulus - coefficient)
    if root != Fraction(int(row["root_num"]), int(row["root_den"])):
        raise ValueError((row["id"], "root"))
    starts = []
    for first, spacing in prefixes:
        lift = max(0, (root - first) // spacing)
        starts.append(min((first + lift * spacing, first + (lift + 1) * spacing), key=lambda x: (abs(x - root), x)))
    start = prefixes[-1][0]
    x = start
    minimum = x
    for bit in word:
        if x % 2 != int(bit):
            raise ValueError((row["id"], "parity"))
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        minimum = min(minimum, x)
    cutoff = starts.index(starts[-1]) + 1
    errors = [abs(x - root) for x in starts]
    for j, error in enumerate(errors, 1):
        if error > min(errors[-1], 2**j + max(0, -root)) or (j > 1 and error < errors[j - 2]):
            raise ValueError((row["id"], "ceiling/nesting"))
    values = [math.log2(e.numerator) - math.log2(e.denominator) for e in errors[:cutoff]]
    slope, r_squared = fit(values)
    for key, expected in dict(
        start=start, end=x, error=abs(x - start), minimum=minimum, cutoff=cutoff, nearest_start=starts[-1]
    ).items():
        if int(row[key]) != expected:
            raise ValueError((row["id"], key))
    error = abs(x - start)
    precision = (
        math.log1p((start - error) / error) / math.log(2)
        if start <= 2 * error and error <= 2 * start
        else math.log2(start) - math.log2(error)
    )
    for key, expected in dict(active_slope=slope, active_r2=r_squared, q=precision / math.log2(start)).items():
        if not math.isclose(float(row[key]), expected, rel_tol=1e-10, abs_tol=1e-140 if key == "q" else 1e-10):
            raise ValueError((row["id"], key))
    print(f"PASS id={row['id']} n={len(word)} u={word.count('1')} K={cutoff} R2={r_squared:.9f}", flush=True)


def main() -> None:
    rows = json.loads(Path(__file__).with_name("witnesses.json").read_text())
    for row in rows:
        check(row)
    print(f"Passed {len(rows)} fixed witnesses. Sample-wide statistics were not replayed.")


if __name__ == "__main__":
    main()
