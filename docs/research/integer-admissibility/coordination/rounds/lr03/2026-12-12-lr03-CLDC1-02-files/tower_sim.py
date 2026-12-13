"""Delayed-carry tower: the map z -> z/pi (z even), ((1+pi) z + 1)/pi (z odd) on N[pi], pi^(2^k) = 2.

k = 0 is the shortcut Collatz map. Elements are vectors (n_0..n_{K-1}), K = 2^k, meaning
sum n_i pi^i with n_i >= 0; parity is n_0 mod 2. Checks (a) that the first K parity steps agree
with the carry-free map f -> f/x, ((x+1) f + 1)/x on the digit polynomial, and (b) the mean
change per step of log2 of the positive real embedding along long orbits.
"""

import math
import random


def step(v: list[int]) -> tuple[list[int], int]:
    k_len = len(v)
    if v[0] % 2 == 0:
        return v[1:] + [v[0] // 2], 0
    w = [v[0] + 2 * v[-1] + 1] + [v[i] + v[i - 1] for i in range(1, k_len)]
    return w[1:] + [w[0] // 2], 1


def from_digits(digits: list[int], k_len: int) -> list[int]:
    v = [0] * k_len
    for i, a in enumerate(digits):
        v[i % k_len] += a << (i // k_len)
    return v


def carry_free_word(digits: list[int], steps: int) -> list[int]:
    f = sum(a << i for i, a in enumerate(digits))
    word = []
    for _ in range(steps):
        word.append(f & 1)
        f = ((f ^ (f << 1) ^ 1) >> 1) if f & 1 else f >> 1
    return word


def log2_real(v: list[int]) -> float:
    k_len = len(v)
    top = max(x.bit_length() for x in v)
    shift = max(0, top - 900)
    return shift + math.log2(sum((x >> shift) * 2 ** (i / k_len) for i, x in enumerate(v)) or 1e-300)


def main() -> None:
    rng = random.Random(7)
    for k in range(0, 5):
        k_len = 2**k
        agree = 0
        trials = 2000
        for _ in range(trials):
            digits = [rng.randint(0, 1) for _ in range(40)]
            v = from_digits(digits, k_len)
            word = []
            for _ in range(k_len):
                v, bit = step(v)
                word.append(bit)
            agree += word == carry_free_word(digits, k_len)
        drifts = []
        odd_fraction = []
        for _ in range(20):
            v = from_digits([1] + [rng.randint(0, 1) for _ in range(60)], k_len)
            start = log2_real(v)
            odd = 0
            steps = 3000
            for _ in range(steps):
                v, bit = step(v)
                odd += bit
            drifts.append((log2_real(v) - start) / steps)
            odd_fraction.append(odd / steps)
        pi = 2 ** (1 / k_len)
        fair = 0.5 * math.log2((1 + pi) / pi**2)
        print(
            f"k={k} K={k_len}: first-K parity words equal carry-free words in {agree}/{trials};"
            f" mean log2 drift per step over 20 orbits of 3000 steps = {sum(drifts) / len(drifts):+.4f}"
            f" (min {min(drifts):+.4f}, max {max(drifts):+.4f}); odd fraction {sum(odd_fraction) / len(odd_fraction):.3f};"
            f" fair-parity prediction {fair:+.4f}"
        )


if __name__ == "__main__":
    main()
