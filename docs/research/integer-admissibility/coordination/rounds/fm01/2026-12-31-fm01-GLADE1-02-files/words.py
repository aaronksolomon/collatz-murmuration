"""Reconstruct both input residues from a word without iterating either map."""

import csv
from pathlib import Path
import resource
import signal

DEPTH = 225
MOD = 1 << DEPTH


def main():
    signal.alarm(120)
    left = [pow(3, -j, MOD) for j in range(DEPTH + 1)]
    right = [pow(5, -j, MOD) for j in range(DEPTH + 1)]
    words = [(0, 0, 0)]
    with open("odd.csv", newline="") as stream:
        reference = list(csv.DictReader(stream))
    with Path("working_data/words.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["depth", "candidate_words", "common_words", "odd_seeds", "slack"])
        for r in range(1, DEPTH + 1):
            mask = (1 << r) - 1
            candidates = 2 * len(words)
            more = []
            for u, x, y in words:
                # Both odd denominators are 1 mod 2. Appending a one
                # toggles the new bit on both sides, leaving equality unchanged.
                if (x ^ y) & mask:
                    continue
                more.append((u, x, y))
                x1 = (x - (left[u + 1] << (r - 1))) % MOD
                y1 = (y + (right[u + 1] << (r - 1))) % MOD
                more.append((u + 1, x1, y1))
            words = more
            odd = [x & mask for _, x, _ in words if x & 1]
            row = [r, candidates, len(words), len(odd), 2 * r * r - len(words)]
            writer.writerow(row)
            stream.flush()
            print(*row, flush=True)
            expected = reference[r - 1]
            checks = (len(words), len(odd), min(odd), max(odd))
            if checks != tuple(int(expected[k]) for k in
                               ("agree", "odd_agree", "first_odd", "last_odd")):
                raise ArithmeticError(("word check failed", r))
            if len(words) > 120000:
                raise ArithmeticError("word limit")
    print("completed, peak resident bytes on Darwin",
          resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)


if __name__ == "__main__":
    main()
