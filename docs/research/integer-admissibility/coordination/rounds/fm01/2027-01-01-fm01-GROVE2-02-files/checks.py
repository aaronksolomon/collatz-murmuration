"""Exact checks of the finite extrema, carry bounds and two rational seeds."""

import csv
import sys
from fractions import Fraction as Q
from pathlib import Path


def note(*args: object) -> None:
    print(*args, file=sys.stderr, flush=True)


def test(ok: bool, *case: object) -> None:
    if not ok:
        raise ArithmeticError(case)


def weight(x: int, width: int) -> int:
    word = format(x % (1 << width), f"0{width}b")
    return sum(a != b for a, b in zip(word, word[1:]))


def total(seed: int, width: int, rows: int) -> int:
    return sum(weight(seed * 3**t, width) for t in range(rows))


def small() -> None:
    count = 0
    for width in range(4, 13):
        n = width - 1
        for seed in range(1, 1 << width, 2):
            if seed % 1024 == 1:
                note("small", width, seed)
            x = seed
            t = seven = 0
            start = weight(x, width)
            for rows in range(1, 21):
                t += weight(x, width)
                seven += weight(7 * x, width)
                x *= 3
                delta = 2 * n * rows - 3 * t
                test(delta + start >= weight(x, width), "two rows", width, rows, seed)
                test(seven <= 6 * delta + 4 * rows + 8 * n - 1,
                     "sevenfold", width, rows, seed)
                count += 1
    note("endpoint checks", count)


def audit() -> None:
    widths = []
    seen = 0
    for name in ("columns.csv", "larger.csv", "wide.csv"):
        with Path(name).open(encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                j, rows = int(row["j"]), int(row["J"])
                size = 1 << j
                widths.append(j)
                lo, hi = int(row["min"]), int(row["max"])
                test(rows == (16 * j + 24) // 25, "rows", j)
                test(2 * (int(row["scored_reps"]) + int(row["pruned_reps"]))
                     == int(row["odd_seeds"]) == size // 2, "coverage", j)
                low = list(map(int, row["argmin"].split()))
                high = list(map(int, row["argmax"].split()))
                test(low and high and low == sorted(set(low)) and high == sorted(set(high)),
                     "ties", j)
                for group, target in ((low, lo), (high, hi)):
                    for seed in group:
                        test(0 < seed < size and seed % 2 == 1, "seed", j, seed)
                        t = total(seed, j, rows)
                        offset = (rows % 2) * (-1 if seed % 4 == 1 else 1)
                        test(t == target and total(-seed, j, rows) == t + offset,
                             "score", j, seed)
                        seen += 1
                inverse = pow(7, -1, size)
                special = [a % size for a in (1, -1, inverse, -inverse,
                                               3 * inverse, -3 * inverse)]
                values = [total(seed, j, rows) for seed in special]
                for seed, value in zip(special, values):
                    test(lo <= value <= hi and (value == lo) == (seed in low)
                         and (value == hi) == (seed in high), "special", j, seed)
                test([int(row[k]) for k in ("unit", "sevenths", "one_or_three_sevenths")]
                     == [min(values[:2]) == lo, max(values[2:4]) == hi, max(values[2:]) == hi],
                     "class", j)
                extra = [x for x in high if x not in special[2:]]
                note("width", j, "scores", values, "additional maxima", extra)
    test(widths == list(range(8, max(widths) + 1)), "widths", widths)
    note("verified through", max(widths), "ties", seen)


# Enclose a real log by rational numbers before converting to a fixed grid.
def ln_unit(x: Q) -> tuple[Q, Q]:
    test(1 <= x <= 2, "normalization", x)
    z = (x - 1) / (x + 1)
    value = sum((2 * z**i / i for i in range(1, 64, 2)), Q(0))
    return value, value + 2 * z**65 / (65 * (1 - z**2))


SCALE = 10**20


def log_bounds(x: Q) -> tuple[int, int]:
    e = 0
    while x < 1:
        x *= 2
        e -= 1
    while x >= 2:
        x /= 2
        e += 1
    a, b = ln_unit(x)
    c, d = ln_unit(Q(2))
    return (e * SCALE + (a * SCALE) // d, e * SCALE - ((-b * SCALE) // c))


def period(b: int) -> int:
    p, x = 1, 2 % b
    while x != 1:
        x = (2 * x) % b
        p += 1
    return p


def periodic_mask(c: int, b: int, p: int) -> int:
    # Bit zero encodes the interface between bits zero and one.
    r = (-c * pow(4, -1, b)) % b
    pattern = 0
    for i in range(p):
        if b < 4 * r < 3 * b:
            pattern |= 1 << i
        r = (r + (r % 2) * b) // 2
    return pattern


def rational(j: int, a: int, b: int) -> list[int | str]:
    n, rows, size = j - 1, (16 * j + 24) // 25, 1 << j
    all_bits = (1 << n) - 1
    p = period(b)
    repeat = ((1 << (p * ((n + p - 1) // p))) - 1) // ((1 << p) - 1)
    x = (a * pow(b, -1, size)) % size
    c = a
    h_lo, h_hi = log_bounds(Q(abs(a), b))
    step_lo, step_hi = log_bounds(Q(3))
    score = lower_bias_twice = lo = hi = checked = mismatches = 0
    first = "-"
    for t in range(rows):
        if t % 1024 == 0:
            note("period check", j, a, b, t, score)
        left = max(0, min(n * SCALE, h_lo))
        right = max(0, min(n * SCALE, h_hi))
        bottom = left // SCALE
        test(bottom == right // SCALE, "cutoff", j, a, b, t)
        z = (x ^ (x >> 1)) & all_bits
        score += z.bit_count()
        lower_bias_twice += 2 * (z & ((1 << bottom) - 1)).bit_count() - bottom
        pat = periodic_mask(c, b, p)
        hits = pat.bit_count()
        # The predicted total uses denominator 2*p*SCALE.
        v = 2 * hits * n * SCALE
        dif = p - 2 * hits
        lo += v + min(dif * left, dif * right)
        hi += v + max(dif * left, dif * right)
        difference = z ^ ((pat * repeat) & all_bits)
        skip = min(n, abs(c).bit_length())
        test(difference >> skip == 0, "period", j, a, b, t)
        checked += n - skip
        # Both bit positions strictly above the clipped real height.
        above = difference & ~((1 << (bottom + 1)) - 1)
        mismatches += above.bit_count()
        if above and first == "-":
            k = (above & -above).bit_length()
            first = f"{t}/{k}"
        x = (3 * x) % size
        c *= 3
        h_lo += step_lo
        h_hi += step_hi
    den = 2 * p * SCALE
    test(0 <= hi - lo and (hi - lo) * 10**9 < den, "precision", j, a, b)
    categories = []
    for threshold in (Q(11, 10), Q(3)):
        low = (score - threshold * rows) * den
        high = (score + threshold * rows) * den
        test(hi < low or lo > high or low <= lo <= hi <= high,
             "undecided comparison", j, a, b)
        categories.append(int(low <= lo <= hi <= high))
    return [a, b, j, rows, score, lo, hi, den, lower_bias_twice, checked,
            mismatches, first, *categories]


if __name__ == "__main__":
    small()
    audit()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow("a,b,j,J,T,P_lo_num,P_hi_num,P_den,twice_lower_excess,certified,"
                 "upper_mismatches,first_t/k,within_1.1,within_3".split(","))
    for num, denom in ((5, 7), (-11, 31)):
        for bits in (64, 128, 256, 512, 1024, 2048, 4096):
            out.writerow(rational(bits, num, denom))
            sys.stdout.flush()
    note("completed 14 rational cases")
