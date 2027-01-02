"""Test both signs in windows overlapping the unit and seventh phases."""

import csv
import sys


def confirm(j: int, rows: int, den: int, shift: int, want: int, high: bool) -> None:
    modulus = 1 << j
    x = (pow(3, shift, modulus) * pow(den, -1, modulus)) % modulus
    totals = []
    for sign in (1, -1):
        seed = sign * x
        count = 0
        for _ in range(rows):
            digits = format(seed % modulus, f"0{j}b")
            count += digits.count("10") + digits.count("01")
            seed *= 3
        totals.append(count)
    if (max(totals) if high else min(totals)) != want:
        raise ArithmeticError((j, den, shift, want, totals))


def shifts(j: int, rows: int, den: int) -> list[int]:
    modulus = 1 << j
    x = (pow(3, 1 - rows, modulus) * pow(den, -1, modulus)) % modulus
    # Column 1 is dropped and will be restored by optimizing the sign.
    sums = [0]
    for _ in range(3 * rows - 2):
        cost = ((x ^ (x << 1)) & (modulus - 4)).bit_count()
        sums.append(sums[-1] + cost)
        x = (x * 3) & (modulus - 1)
    return [a - b for a, b in zip(sums[rows:], sums)]


def run() -> None:
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("j,J,unit_low,other_low,lo_den,lo_s,high_01,high_m301,other_high,"
                  "hi_den,hi_s").split(","))
    tally = [0, 0, 0]
    comparisons = 0
    for j in range(65, 2049):
        rows = (16 * j + 24) // 25
        left, right = rows // 2, (rows + 1) // 2
        mid = rows - 1
        a, b = shifts(j, rows, 1), shifts(j, rows, 7)
        unit = a[mid] + left
        named = max(b[mid], b[mid + 1]) + right
        extended = max(named, b[mid - 3] + right)
        # The low competitor omits the unit at shift 0. The high
        # competitor omits all three specified denominator-7 phases.
        low = min((value + left, d, i - mid) for d, line in ((1, a), (7, b))
                  for i, value in enumerate(line) if d != 1 or i != mid)
        high = max((value + right, d, i - mid) for d, line in ((1, a), (7, b))
                   for i, value in enumerate(line) if d != 7 or i - mid not in (-3, 0, 1))
        if j in (65, 2048):
            confirm(j, rows, 1, 0, unit, False)
            confirm(j, rows, low[1], low[2], low[0], False)
            confirm(j, rows, high[1], high[2], high[0], True)
        if low[0] < unit:
            confirm(j, rows, 1, 0, unit, False)
            confirm(j, rows, low[1], low[2], low[0], False)
            tally[0] += 1
        if max(extended, high[0]) > named:
            tally[1] += 1
        if high[0] > extended:
            if tally[2] == 0:
                for s in (-3, 0, 1):
                    confirm(j, rows, 7, s, b[mid + s] + right, True)
                confirm(j, rows, high[1], high[2], high[0], True)
                print("first improvement", j, high, extended, file=sys.stderr, flush=True)
            tally[2] += 1
        comparisons += 4 * (2 * rows - 1)
        out.writerow([j, rows, unit, *low, named, extended, *high])
        sys.stdout.flush()
        if j % 128 == 0:
            print("through", j, comparisons, tally, file=sys.stderr, flush=True)
    print("completed", comparisons, tally, file=sys.stderr, flush=True)


if __name__ == "__main__":
    run()
