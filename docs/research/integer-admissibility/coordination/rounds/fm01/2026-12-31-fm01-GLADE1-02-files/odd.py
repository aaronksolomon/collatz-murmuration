"""Odd-seed tree only, with exact integer slopes and no binary truncation."""

import csv
from pathlib import Path
import resource
import signal

DEPTH = 768
LIMIT = 32768


def main():
    signal.alarm(120)
    with open("affine.csv", newline="") as check:
        expected = {int(row["depth"]): row for row in csv.DictReader(check)
                    if row["control"] == "5minus"}
    if len(expected) != 160:
        raise ArithmeticError("incomplete comparison")
    # seed = 1 + 2t. After its first odd branch the states are 2+3t, 2+5t.
    states = [(1, 1, 2, 2)]
    powers3 = [3 ** n for n in range(DEPTH + 1)]
    powers5 = [5 ** n for n in range(DEPTH + 1)]
    total = 1
    tested = 1
    with Path("working_data/odd.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["r", "odd_candidates", "odd_agree", "agree", "bound",
                         "slack", "first_odd", "last_odd"])
        for r in range(1, DEPTH + 1):
            total += len(states)
            slack = 2 * r * r - total
            row = [r, tested, len(states), total, 2 * r * r, slack,
                   min(s[0] for s in states), max(s[0] for s in states)]
            writer.writerow(row)
            stream.flush()
            print(*row, flush=True)
            if r <= 160:
                saved = expected[r]
                if [row[i] for i in (2, 3, 6, 7)] != [
                        int(saved[k]) for k in ("odd_agree", "agree", "first_odd", "last_odd")]:
                    raise ArithmeticError(("disagreement", r))
            if slack < 0 or len(states) >= LIMIT or r == DEPTH:
                break
            new = []
            tested = 2 * len(states)
            for seed, u, a, b in states:
                if (a - b) % 2:
                    continue
                for bit in (0, 1):
                    left, right = a + bit * powers3[u], b + bit * powers5[u]
                    odd = left % 2
                    if odd:
                        left, right = 3 * left + 1, 5 * right - 1
                    new.append((seed + (bit << r), u + odd, left // 2, right // 2))
            states = new
    print("completed, peak resident bytes on Darwin",
          resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)


if __name__ == "__main__":
    main()
