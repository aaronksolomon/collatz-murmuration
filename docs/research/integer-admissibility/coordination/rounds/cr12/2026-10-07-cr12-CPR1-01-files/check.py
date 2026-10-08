"""Reproduce supplied CR12 promotion certificates; no search."""

from fractions import Fraction
from math import gcd


def require(condition: bool, label: str) -> None:
    if not condition:
        raise ValueError(label)
    print(f"PASS: {label}", flush=True)


def logarithm_bounds(base: int) -> tuple[Fraction, Fraction]:
    y = Fraction(base - 1, base + 1)
    lower = 2 * sum(
        (y ** (2 * j + 1) / (2 * j + 1) for j in range(40)),
        Fraction(0),
    )
    upper = lower + 2 * y**81 / (81 * (1 - y * y))
    return lower, upper


def main() -> None:
    lower2, upper2 = logarithm_bounds(2)
    lower3, upper3 = logarithm_bounds(3)
    alpha_lower, alpha_upper = lower3 / upper2, upper3 / lower2
    basin = 2**71
    n, u = 238856515799, 150701682652
    require(gcd(n, u) == 1, "I37 reduced denominator equals u")
    comparison = 3 * basin * lower2 * (Fraction(n, u) - alpha_upper)
    difference = comparison - Fraction(73, 75)
    require(
        difference.numerator == 412951365979909547013949306433940692608426541119046498110122914857875175125673,
        "I37 exact positive numerator",
    )
    require(
        difference.denominator == 20088574398476551818736311250987974300607892079229653449366693982339351895147200,
        "I37 exact denominator",
    )
    require(Fraction(3, 2) < Fraction(n, u) < 2, "I37 AB strip")
    require(Fraction(u, 3 * basin) < Fraction(1, 4), "I37 basin product condition")
    p, q = 10439860591, 6586818670
    gamma_lower = p - q * alpha_upper
    gamma_upper = p - q * alpha_lower
    require(gamma_upper < Fraction(1, 1025), "rare shell gamma < 1/1025")
    require(
        gamma_lower > Fraction(q, 3 * basin) / lower2,
        "rare shell eta_* > 0 via log(1+x) < x",
    )
    require(p * 753110839881 - q * 1193652440098 == 11, "HERON determinant")
    require(q < 2**33, "Q < 2^33")
    require(
        Fraction(133, 10) * Fraction(46057, 100000) < 9 * Fraction(56, 81),
        "CC-R11 exponential constant < 2^9",
    )
    require(482 + Fraction(133, 10) * 10 < 1024, "domination at L=1024")
    require(Fraction(133, 10) / (1024 * Fraction(1, 2)) < 1, "domination derivative")
    print("Completed: fixed certificates only.", flush=True)


if __name__ == "__main__":
    main()
