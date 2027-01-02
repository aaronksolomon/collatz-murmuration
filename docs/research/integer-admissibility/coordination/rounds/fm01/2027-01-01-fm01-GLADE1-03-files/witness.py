"""Verify integer windows with exact branch positions and ordinary forward iteration."""
import csv
import resource
import signal
from pathlib import Path

LAST = 4096
FLEX = 17


def count(seed, n):
    x = seed
    band = 1 << n
    hits = 0
    for _ in range(n):
        hits += band <= x < 2 * band
        x = (x // 2 if x % 2 == 0 else (5*x + 1) // 2)
    return hits


def add_word(candidates, increment, modulus):
    # Toggle only one block offset at a time in a binary Gray ordering.
    residue = candidates
    yield 0, residue
    previous = 0
    for index in range(1, 1 << len(increment)):
        mask = index ^ (index >> 1)
        changed = mask ^ previous
        add = increment[changed.bit_length() - 1]
        residue += add if mask & changed else -add
        residue %= modulus
        yield mask, residue
        previous = mask


def reconstruct(k, mask):
    # Use an independently recomputed numerator for the whole word.
    A = 0
    power = 1
    for j in range(k):
        pos = power.bit_length() - 1 + ((mask >> j) & 1)
        A = 5*A + (1 << pos)
        power *= 5
    step = 1 << (power.bit_length() - 1)
    return (-A * pow(power, -1, step)) % step


def main():
    signal.alarm(240)
    with Path("working_data/witness.csv").open("x", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(("test", "n", "k", "attempts", "mask_or_index", "hits", "target"))
        def record(*args):
            out.writerow(args)
            stream.flush()
            print(*args, flush=True)

        for n in range(10, 138):
            goal = 0
            while 5**goal < 1 << n:
                goal += 1
            hits = count((1 << n) + 27, n)
            record("offset27", n, "-", 1, 27, hits, goal)

        for m in range(4547):
            offset = 27 + (m << 117)
            hits = count((1 << 137) + offset, 137)
            if hits >= 60:
                record("repair", 137, "-", m+1, m, hits, 60)
        record("repair_end", 137, "-", 4547, "-", "-", 60)

        # Each block j, numbered from zero, has one odd input at t_j or t_j+1.
        # Accumulate the first choice for every block, allowing the first
        # FLEX blocks to switch. The inverse word sum uses the common modulus.
        modulus = 1 << LAST
        inv5 = pow(5, -1, modulus)
        inverse = power = 1
        base = 0
        variations = []
        slack_numer, slack_denom = 1, 1
        for k in range(1, LAST + 1):
            old_time = power.bit_length() - 1
            power *= 5
            t = power.bit_length() - 1
            if t >= LAST:
                break
            inverse = (inverse * inv5) % modulus
            term = (-inverse << old_time) % modulus
            base = (base + term) % modulus
            if k <= FLEX:
                variations.append(term)
            if ((2 << t) - power) * slack_denom < slack_numer * power:
                slack_numer, slack_denom = (2 << t) - power, power
            if k < 3:
                continue
            n = max(8, t + 1)
            X = 1 << n
            step = 1 << t
            inc = [v % step for v in variations]
            # If offset + 2k/5 < X * slack, all k+1 target times are hits.
            limit = (5*X*slack_numer - 2*k*slack_denom - 1) // (5*slack_denom)
            for tests, (mask, offset) in enumerate(add_word(base % step, inc, step), 1):
                if offset > limit:
                    continue
                if reconstruct(k, mask) != offset:
                    raise ArithmeticError(("inverse mismatch", k))
                hits = count(X + offset, n)
                record("block", n, k, tests, mask, hits, k + 1)
                if hits != k + 1:
                    raise ArithmeticError(("count mismatch", k))
                break
            else:
                record("no_mask", n, k, tests, "-", "-", k + 1)
    print("completed, peak bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          flush=True)


if __name__ == "__main__":
    main()
