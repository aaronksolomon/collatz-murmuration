"""Direct certificate for a failure of the proposed greatest-window rule."""

import csv
import sys


def changes(x: int, j: int) -> int:
    digits = [(x // 2**k) % 2 for k in range(j)]
    return sum(abs(digits[k] - digits[k - 1]) for k in range(1, j))


def check(j: int) -> None:
    modulus = 2**j
    rows = (16 * j + 24) // 25
    output = csv.writer(sys.stdout, lineterminator="\n")
    traces = {}
    for sign in (1, -1):
        for shift, a, b in ((-3, 1, 189), (0, 1, 7), (1, 3, 7)):
            # Solve b*N = sign*a + q*2^j by enumerating the small quotient.
            quot = next(q for q in range(b + 1) if (sign * a + q * modulus) % b == 0)
            seed = (sign * a + quot * modulus) // b
            if not (0 < seed < modulus and seed % 2 == 1):
                raise ValueError((j, sign, shift, seed))
            trace = [changes(seed * 3**t, j) for t in range(rows)]
            traces[sign, shift] = trace
            output.writerow([j, sign, shift, seed, sum(trace), *trace])
            sys.stdout.flush()
        if traces[sign, -3][3:] != traces[sign, 0][:-3]:
            raise ArithmeticError((j, sign, -3))
        if traces[sign, 1][:-1] != traces[sign, 0][1:]:
            raise ArithmeticError((j, sign, 1))


if __name__ == "__main__":
    print("j,sign,shift,seed,T," + ",".join(f"u{t}" for t in range(41)), flush=True)
    check(63)
    check(64)
