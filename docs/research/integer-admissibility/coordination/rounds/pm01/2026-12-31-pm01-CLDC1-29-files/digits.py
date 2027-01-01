"""Digit changes in the binary expansions of the powers of 3, against a fair-coin model.

D(x), for odd x: the number of places where adjacent binary digits differ, with one
zero digit added below and above. L(x): the number of binary digits.
Model for a row: mean (L - 1)/2 + 2, variance (L - 1)/4.

Usage, from this directory:  python3 digits.py 400000 > digits.out
"""
import math
import random
import sys


def changes(x: int) -> int:
    return (x ^ (x >> 1)).bit_count() + 1


def main(rows: int) -> None:
    x = 1
    dev: list[float] = []
    var: list[float] = []
    for _ in range(rows):
        length = x.bit_length()
        dev.append(changes(x) - ((length - 1) / 2 + 2))
        var.append((length - 1) / 4)
        x *= 3
    marks = {1000, 10000, 100000, 200000, 300000, rows}
    cum = cumv = mean = worst = 0.0
    worst_at = 0
    print("rows J | S_J - model | (S_J - model)/sqrt(model variance) | 4 S_J / J^2")
    for t in range(rows):
        cum += dev[t]
        cumv += var[t]
        mean += var[t] * 2 + 2
        if t > 100 and abs(cum) / math.sqrt(cumv) > worst:
            worst, worst_at = abs(cum) / math.sqrt(cumv), t + 1
        if t + 1 in marks:
            print(f"{t + 1} | {cum:.1f} | {cum / math.sqrt(cumv):.3f} | {4 * (mean + cum) / (t + 1) ** 2:.5f}")
    print(f"largest |S_J - model|/sqrt(model variance) for 100 < J <= {rows}: {worst:.3f} at J = {worst_at}")
    z = [dev[t] / math.sqrt(var[t]) for t in range(200, rows)]
    m = sum(z) / len(z)
    v = sum((a - m) ** 2 for a in z) / len(z)
    print(f"standardized rows 200..{rows - 1}: mean {m:.4f}, variance {v:.4f}")
    for k in range(1, 7):
        c = sum((z[i] - m) * (z[i + k] - m) for i in range(len(z) - k)) / (len(z) - k) / v
        print(f"correlation at lag {k}: {c:.4f}   (-1/3)^{k} = {(-1 / 3) ** k:.4f}")
    for b in (100, 1000):
        blocks = [sum(dev[i:i + b]) / math.sqrt(sum(var[i:i + b])) for i in range(200, rows - b + 1, b)]
        mb = sum(blocks) / len(blocks)
        vb = sum((a - mb) ** 2 for a in blocks) / len(blocks)
        print(f"sums over {b} consecutive rows, standardized: {len(blocks)} blocks, variance {vb:.3f}")
    random.seed(1)
    bits, samples = 4000, 20000
    table = []
    for _ in range(samples):
        n = random.getrandbits(bits) | 1 | (1 << (bits - 1))
        row = []
        for _ in range(5):
            length = n.bit_length()
            row.append((changes(n) - ((length - 1) / 2 + 2)) / math.sqrt((length - 1) / 4))
            n *= 3
        table.append(row)

    def corr(a: list[float], b: list[float]) -> float:
        ma, mb = sum(a) / len(a), sum(b) / len(b)
        num = sum((p - ma) * (q - mb) for p, q in zip(a, b))
        return num / math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b))

    first = [r[0] for r in table]
    print(f"control, {samples} random odd N of {bits} bits (seed 1): correlation of D(N) with D(3^k N)")
    for k in range(1, 5):
        print(f"  k = {k}: {corr(first, [r[k] for r in table]):.4f}")


if __name__ == "__main__":
    main(int(sys.argv[1]))
