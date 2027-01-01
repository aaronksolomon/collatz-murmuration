"""Two binary digit statistics of the powers of a, for a = 3, 5, 7, against one prediction.

Prediction (CLDC1/30): along t, the standardized statistic attached to a character chi
has correlation (chi(a)/a)^k between a^t and a^(t+k). The digit sum belongs to the trivial
character; the number of digit changes belongs to the character modulo 4.

Usage, from this directory:  python3 characters.py 150000 > characters.out
"""
import math
import sys


def rows_of(a: int, rows: int) -> tuple[list[float], list[float]]:
    x = 1
    sums: list[float] = []
    changes: list[float] = []
    for _ in range(rows):
        length = x.bit_length()
        sums.append((x.bit_count() - ((length - 2) / 2 + 2)) / math.sqrt(max(length - 2, 1) / 4))
        changes.append(((x ^ (x >> 1)).bit_count() + 1 - ((length - 1) / 2 + 2)) / math.sqrt(max(length - 1, 1) / 4))
        x *= a
    return sums[300:], changes[300:]


def report(a: int, name: str, z: list[float], chi: int) -> None:
    m = sum(z) / len(z)
    v = sum((q - m) ** 2 for q in z) / len(z)
    lags = [sum((z[i] - m) * (z[i + k] - m) for i in range(len(z) - k)) / (len(z) - k) / v for k in (1, 2, 3)]
    block = 500
    sums = [sum(z[i:i + block]) / math.sqrt(block) for i in range(0, len(z) - block + 1, block)]
    mb = sum(sums) / len(sums)
    vb = sum((q - mb) ** 2 for q in sums) / len(sums)
    r = chi / a
    print(f"a = {a}, {name}: row variance {v:.3f}")
    print(f"  correlation at lags 1, 2, 3: {lags[0]:+.4f} {lags[1]:+.4f} {lags[2]:+.4f}")
    print(f"  predicted:                   {r:+.4f} {r * r:+.4f} {r ** 3:+.4f}")
    print(f"  variance of sums over {block} rows, standardized: {vb:.3f}; predicted {(1 + r) / (1 - r):.3f}")


def main(rows: int) -> None:
    for a in (3, 5, 7):
        sums, changes = rows_of(a, rows)
        report(a, "digit sum (trivial character)", sums, 1)
        report(a, "digit changes (character modulo 4)", changes, 1 if a % 4 == 1 else -1)


if __name__ == "__main__":
    main(int(sys.argv[1]))
