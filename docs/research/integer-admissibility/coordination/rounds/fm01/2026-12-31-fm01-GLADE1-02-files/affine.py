"""Independent affine lifting over binary quotients, with one bit lost per step."""

import csv
from pathlib import Path
import resource
import signal

DEPTH = 160
CAP = 65536
MOD = 1 << (DEPTH + 2)


def even_root():
    # Derivative is odd, so exactly one of the lifts is a root.
    root = 0
    for k in range(1, DEPTH + 3):
        if (root * root - root + 2) & (1 << k):
            root += 1 << k
    if (root * root - root + 2) % (2 * MOD) or root % 4 != 2:
        raise ArithmeticError("bad root")
    return root


def lifts(states, step, mask, mult, add, unit):
    for seed, p, a, q, b in states:
        # Terminal states on seed + 2^n t are p*t+a and q*t+b.
        if (a ^ b) & 1:
            continue
        for bit in (0, 1):
            left = a + p * bit
            right = b + q * bit
            if left & 1:
                new_p, new_a = 3 * p, (3 * left + 1) // 2
                new_q, new_b = mult * q, (mult * right + add) // 2
            else:
                new_p, new_a = p, left // 2
                new_q, new_b = q, right // 2
            yield (seed + bit * step, new_p & mask, new_a & mask,
                   (new_q * unit) & mask, (new_b * unit) & mask)


def main():
    signal.alarm(120)
    root = even_root()
    unit = pow(root // 2, -1, MOD)
    protocols = [("5plus", 5, 1, 1), ("7plus", 7, 1, 1),
                 ("5minus", 5, -1, 1), ("tau", 1 + root, 1, unit),
                 ("neg_tau", 1 + root, 1, -unit)]
    with open("counts.csv", newline="") as first:
        baseline = list(csv.reader(first))
    if len(baseline) != 401:
        raise ValueError("baseline length")
    with Path("working_data/affine.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(baseline[0])
        for idx, (key, mult, add, scale) in enumerate(protocols):
            states = [(0, 1, 0, 1, 0)]
            for r in range(1, DEPTH + 1):
                tests = 2 * len(states)
                states = list(lifts(states, 1 << (r - 1), (MOD >> r) - 1,
                                    mult, add, scale))
                odd = [s[0] for s in states if s[0] & 1]
                cap = len(states) >= CAP
                row = [key, r, tests, len(states), len(odd),
                       min(odd, default="-"), max(odd, default="-"), int(cap)]
                writer.writerow(row)
                stream.flush()
                print(*row, flush=True)
                if r <= 80 and list(map(str, row)) != baseline[80 * idx + r]:
                    raise ArithmeticError(("baseline mismatch", key, r))
                if cap:
                    break
    print("completed, peak resident bytes on Darwin",
          resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)


if __name__ == "__main__":
    main()
