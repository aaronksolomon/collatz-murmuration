"""Combinatorial rate model for row and local-minimum supply."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import exp, log


@dataclass(frozen=True)
class RowRateModel:
    """Asymptotic row and cyclic-run rates for one fixed row."""

    row: tuple[int, int]
    target_ab_fraction: float

    @property
    def length(self) -> int:
        """Return row length."""
        return self.row[0]

    @property
    def odd_steps(self) -> int:
        """Return odd-step count."""
        return self.row[1]

    @property
    def odd_density(self) -> float:
        """Return odd-step density."""
        return self.odd_steps / self.length

    @property
    def even_density(self) -> float:
        """Return even-step density."""
        return 1.0 - self.odd_density

    @property
    def typical_m_density(self) -> float:
        """Return typical local-minimum density in a random fixed-row word."""
        return self.odd_density * self.even_density

    @property
    def ab_m_density(self) -> float:
        """Return AB local-minimum density."""
        return self.even_density

    @property
    def target_m_density(self) -> float:
        """Return target fraction of AB local minima as density per row length."""
        return self.target_ab_fraction * self.ab_m_density

    @property
    def row_cost(self) -> float:
        """Return Bernoulli exact-row large-deviation cost."""
        return binary_kl_half(self.odd_density)

    @property
    def target_m_cost(self) -> float:
        """Return fixed-row cyclic-run large-deviation cost at target m."""
        return cyclic_run_density_cost(self.odd_density, self.target_m_density)

    @property
    def ab_m_cost(self) -> float:
        """Return fixed-row cyclic-run cost at AB local-minimum count."""
        return cyclic_run_density_cost(self.odd_density, self.ab_m_density)

    @property
    def combined_target_cost(self) -> float:
        """Return row plus target-m cost."""
        return self.row_cost + self.target_m_cost

    @property
    def combined_ab_cost(self) -> float:
        """Return row plus AB-m cost."""
        return self.row_cost + self.ab_m_cost


def binary_entropy(p: float) -> float:
    """Return binary entropy in natural-log units."""
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * log(p) - (1.0 - p) * log(1.0 - p)


def binary_kl_half(p: float) -> float:
    """Return D(Bernoulli(p) || Bernoulli(1/2))."""
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return p * log(2.0 * p) + (1.0 - p) * log(2.0 * (1.0 - p))


def cyclic_run_density_cost(odd_density: float, m_density: float) -> float:
    """Return asymptotic fixed-row cost for cyclic one-run density.

    For ``p = u/n`` and ``alpha = m/n``, the fixed-row run probability has
    exponent

    ``p H(alpha/p) + (1-p) H(alpha/(1-p)) - H(p)``.

    This function returns the positive large-deviation cost.
    """
    p = odd_density
    q = 1.0 - p
    alpha = m_density
    if p <= 0.0 or q <= 0.0:
        return float("inf")
    if alpha < 0.0 or alpha > min(p, q):
        return float("inf")
    exponent = p * binary_entropy(alpha / p)
    exponent += q * binary_entropy(alpha / q)
    exponent -= binary_entropy(p)
    return max(0.0, -exponent)


def parse_row(text: str) -> tuple[int, int]:
    """Parse a row as N,U."""
    try:
        left, right = text.split(",", 1)
        row = (int(left), int(right))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("row must look like N,U") from exc
    if row[0] <= 0 or row[1] < 0 or row[1] > row[0]:
        raise argparse.ArgumentTypeError("row must satisfy 0 <= U <= N")
    return row


def print_report(models: tuple[RowRateModel, ...]) -> None:
    """Print markdown report for row and m-tail costs."""
    print("# Trajectory Combinatorial Model")
    print()
    print(
        "| row | p | row cost | typical m/n | target m/n | target m cost | "
        "AB m/n | AB m cost | row+target | row+AB |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for model in models:
        print(
            f"| ({model.length},{model.odd_steps}) | {model.odd_density:.5f} | "
            f"{model.row_cost:.5f} | {model.typical_m_density:.5f} | "
            f"{model.target_m_density:.5f} | {model.target_m_cost:.5f} | "
            f"{model.ab_m_density:.5f} | {model.ab_m_cost:.5f} | "
            f"{model.combined_target_cost:.5f} | {model.combined_ab_cost:.5f} |"
        )
    print()
    print("## Per-Row Probability Scale")
    print()
    print("| row | exp(-n row) | exp(-n row+target) | exp(-n row+AB) |")
    print("|---:|---:|---:|---:|")
    for model in models:
        print(
            f"| ({model.length},{model.odd_steps}) | "
            f"{exp(-model.length * model.row_cost):.3g} | "
            f"{exp(-model.length * model.combined_target_cost):.3g} | "
            f"{exp(-model.length * model.combined_ab_cost):.3g} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--row",
        action="append",
        type=parse_row,
        default=None,
    )
    parser.add_argument(
        "--target-ab-fraction",
        type=float,
        default=0.70,
        help="Target local-minimum count as a fraction of AB local minima.",
    )
    args = parser.parse_args()
    if not 0.0 <= args.target_ab_fraction <= 1.0:
        raise SystemExit("--target-ab-fraction must be between 0 and 1")
    rows = args.row or [(149, 94), (233, 147), (317, 200), (401, 252), (485, 305)]
    print_report(
        tuple(
            RowRateModel(row=row, target_ab_fraction=args.target_ab_fraction)
            for row in rows
        )
    )


if __name__ == "__main__":
    main()
