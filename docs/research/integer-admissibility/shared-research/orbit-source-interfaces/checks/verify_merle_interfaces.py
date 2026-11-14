"""Fixed exact fixtures and the sixteen-case HH proof certificate.

No parameter search, empirical sampling, upstream execution or Lean build.
Run directly from the repository root using Python 3.12.
"""

import json
from fractions import Fraction
from math import gcd

type Blocks = tuple[tuple[int, int], ...]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def fold(blocks: Blocks) -> int:
    value = 0
    odd_suffix = 0
    for m, s in reversed(blocks):
        value = 3**odd_suffix * 2**m * (2**s - 1) + 2 ** (m + s) * value
        odd_suffix += m
    return value


def affine(blocks: Blocks) -> tuple[int, int]:
    numerator, modulus, multiplier = 0, 1, 1
    for m, s in blocks:
        for bit in "1" * m + "0" * s:
            if bit == "1":
                numerator = 3 * numerator + modulus
                multiplier *= 3
            modulus *= 2
    return modulus - multiplier, numerator


def check_pair(plus: Blocks, minus: Blocks, seam: int, expected: int) -> None:
    d_plus, rho_plus = affine(plus)
    d_minus, rho_minus = affine(minus)
    require(d_plus == d_minus, "transfer changed row")
    require(fold(plus) == d_plus + rho_plus, "plus shifted bridge")
    require(fold(minus) == d_minus + rho_minus, "minus shifted bridge")
    require(rho_plus - rho_minus == expected, "transfer difference")
    require(gcd(d_minus, 6) == 1, "fixture needs positive counts")
    require(
        gcd(abs(d_minus), rho_plus, rho_minus) == gcd(abs(d_minus), rho_minus, seam),
        "common-divisor equality",
    )


def check_transfers() -> int:
    # Empty/nonempty surroundings, zero seams, negative/positive determinants.
    fixtures: tuple[tuple[Blocks, Blocks, int, int, int, int], ...] = (
        ((), (), 2, 3, 3, 1),
        ((), (), 1, 1, 1, 0),
        (((2, 0),), ((1, 2),), 0, 2, 2, 0),
        (((1, 2),), (), 1, 0, 0, 2),
        ((), ((1, 0),), 3, 0, 2, 0),
    )
    for pre, suf, m1, s1, m2, c in fixtures:
        pre_length = sum(m + s for m, s in pre)
        suffix_odd = sum(m for m, _ in suf)
        seam_s = 3**m2 - 2**m2
        check_pair(
            pre + ((m1, s1 + 1), (m2, c)) + suf,
            pre + ((m1, s1), (m2, c + 1)) + suf,
            seam_s,
            2 ** (pre_length + m1 + s1) * 3**suffix_odd * seam_s,
        )
        seam_m = 2**s1 - 1
        check_pair(
            pre + ((m1 + 1, s1), (m2, c)) + suf,
            pre + ((m1, s1), (m2 + 1, c)) + suf,
            seam_m,
            -(2 ** (pre_length + m1) * 3 ** (suffix_odd + m2) * seam_m),
        )
    require(fold(()) == 0, "empty fold")
    require(fold(((0, 0),)) == 0, "empty represented block")
    return 2 * len(fixtures)


def check_hh_certificate() -> dict[str, object]:
    least_b = (2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21, 23, 24, 26)
    for a, b in enumerate(least_b, 1):
        require(2 ** (b - 1) < 3**a < 2**b, "least exponent certificate")
        require(256 * 3**a <= 243 * 2**b, "small denominator ratio")
    require(256**22 > 3 * 243**22, "gcd multiplier cutoff")
    require(3**337 < 2**1001, "large length contradiction")
    q = Fraction(5209, 5000)
    require(q**17 > 2, "seventeenth-root bound")
    require(Fraction(56, 81) > Fraction(69, 100), "log2 series bound")
    require(3**12 > 2**19, "log3 comparison")
    require(Fraction(2139, 400) > 5 * q, "log6 endpoint")
    require(3 * Fraction(69, 100) > q, "log2 endpoint")

    rows = ((1001, 631), (10456, 6597), (16, 10))
    for n, u in rows:
        require(3**u < 2**n < 3 ** (u + 1), "maximal odd count")
        numerator = sum(3 ** (u - 1 - j) * 2 ** (n * j // u) for j in range(u))
        if n > 1000:
            require(u // gcd(n, u) >= 17, "reduced odd denominator")
            require(2 * numerator <= u * 3**u, "half-bound")
    return {"small_cases": 16, "fixed_rows": rows}


def check_suffixes() -> int:
    rows = ((8, 5), (16, 10), (6, 4), (12, 3), (1, 1))
    checks = 0
    for n, u in rows:
        d, b = gcd(n, u), Fraction(3, 2)
        residues = [(j * n) % u for j in range(u)]
        tau = [r + j // (u // d) for j, r in enumerate(residues)]
        require(sorted(tau) == list(range(u)), "residue injection")
        for cut in range(u + 1):
            left = sum(b ** (-residues[j]) for j in range(cut, u))
            right = sum(b ** (d - u + j) for j in range(cut, u))
            require(left <= right, "suffix majorization")
            checks += 1
    return checks


def check_native_prefixes() -> int:
    for k in (1, 5, 17):
        p = [0] + [(3**j).bit_length() for j in range(1, k + 1)]
        exponents = [p[j + 1] - p[j] for j in range(k)]
        slopes = [Fraction(3**j, 2 ** p[j]) for j in range(k)]
        smallest = min(slopes)
        homogeneous = sum(smallest / slope for slope in slopes)
        require(Fraction(k, 2) < homogeneous <= k, "homogeneous occupancy")
        numerator = sum(3 ** (k - 1 - j) * 2 ** p[j] for j in range(k))
        modulus = 2 ** (p[k] + 1)
        residue = (pow(3**k, -1, modulus) * (2 ** p[k] - numerator)) % modulus
        entrance = residue + modulus * 10**12
        states = [entrance]
        correction = Fraction(0)
        for j, e in enumerate(exponents):
            value = 3 * states[-1] + 1
            actual = (value & -value).bit_length() - 1
            require(actual == e, "native odd transition")
            states.append(value >> e)
            correction += Fraction(2 ** p[j], 3 ** (j + 1))
            expected = Fraction(3 ** (j + 1), 2 ** p[j + 1]) * (entrance + correction)
            require(expected == states[-1], "affine prefix bridge")
        prefix = states[:-1]
        require(len(set(prefix)) == k, "distinct odd prefix")
        occupancy = sum(Fraction(min(prefix), state) for state in prefix)
        require(abs(occupancy - homogeneous) < Fraction(1, 10**8), "fixed lift limit")
    return 3


def main() -> None:
    result = {
        "transfer_pairs": check_transfers(),
        "hh_certificate": check_hh_certificate(),
        "suffix_checks": check_suffixes(),
        "native_prefixes": check_native_prefixes(),
        "status": "passed",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
