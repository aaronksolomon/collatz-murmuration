"""Compare the original and transposed two-digit openings on the whole start box."""
import csv
from math import isqrt
from pathlib import Path
import resource
import signal
from check import add, floor_real, prescription, scale, step, strip


def starts(n):
    X = 1 << n
    for a in range(X//2, 11*X//20 + 2):
        b0 = isqrt(a*a//2)
        for b in (b0, b0+1):
            z = (a, b)
            if strip(z) and X <= floor_real(z) and floor_real(add((11*X, 0), scale(-10, z))) >= 0:
                yield z


def compare(n, lengths, out):
    X = 1 << n
    j, digits = prescription(max(lengths), 5)
    assert digits[:2] == [1, 0] and j == sum(digits)
    stats = {(m, e): [set(), 0, 0, 0, 0, 0] for m in lengths for e in (1, 0)}
    total = 0
    for x in starts(n):
        total += 1
        e = x[0] & 1
        path, hits, retained = [], 0, 0
        for i, bit in enumerate(digits):
            if i < 2 and not e:
                bit = 1-bit
            if x[0] % 2 != bit:
                break
            path.append(x)
            if bit and X <= floor_real(x) < 2*X:
                hits += 1
                retained += x[0] % 5 != 1
            m = i+1
            if m in lengths:
                expected = sum(digits[:m]) - (1-e)
                assert hits == expected and expected > 0 and len(set(path)) == m
                entry = stats[m, e]
                entry[1] += 1
                entry[2] += hits
                entry[3] += hits-retained
                entry[4] += (2*retained >= expected)
                entry[5] += sum(z in entry[0] for z in path)
                entry[0].update(path)
            x = step(x)
    for (m, e), (points, count, hits, charges, kept, repeats) in stats.items():
        assert len(points) == m*count - repeats
        if e == 0:
            assert repeats == 0
            assert 2*charges >= (count-kept)*(sum(digits[:m])-1)
        out.writerow((n, m, "10" if e else "01", total, count, hits, charges, kept, repeats))
        print(n, m, e, total, count, hits, charges, kept, repeats, flush=True)


def main():
    assert __debug__
    signal.alarm(180)
    with Path("working_data/separate.csv").open("x", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("n", "length", "opening", "box", "starts", "odd_hits",
                      "deleted_hits", "half_retained", "duplicate_visits"))
        for n in (12, 16, 20, 22):
            compare(n, [n.bit_length()-1, 6, 9, 12, 16], out)
            f.flush()
    print("completed, peak bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


if __name__ == "__main__":
    main()
