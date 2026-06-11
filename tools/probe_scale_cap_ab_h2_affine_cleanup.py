"""Symbolic affine certificates for AB H2 cleanup identities."""

from __future__ import annotations

import argparse
import contextlib
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

import sympy as sp

Y = sp.Symbol("y", positive=True)
R = sp.Symbol("r", integer=True, positive=True)
S = sp.Symbol("s", integer=True, positive=True)
K = sp.Symbol("k", integer=True, nonnegative=True)


@dataclass(frozen=True)
class AffineIdentityCertificate:
    """One exact symbolic identity used by the H2 cleanup proof."""

    name: str
    constraints: str
    lhs: sp.Expr
    expected: sp.Expr
    residual: sp.Expr
    sign_note: str

    @property
    def verified(self) -> bool:
        """Return whether Sympy reduced the identity residual to zero."""
        return self.residual == 0


def run_block(r: sp.Expr | int, s: sp.Expr | int, value: sp.Expr = Y) -> sp.Expr:
    """Return the shifted boundary map ``F_{r,s}`` applied to ``value``."""
    return sp.Pow(3, r) * sp.Pow(2, -r - s) * value + 1 - sp.Pow(2, -s)


def a_power(k: sp.Expr | int, value: sp.Expr = Y) -> sp.Expr:
    """Return ``A^k(value)`` for ``A(y)=3y/4+1/2``."""
    return 2 + sp.Pow(sp.Rational(3, 4), k) * (value - 2)


def split_cleanup_certificate() -> AffineIdentityCertificate:
    """Return the mixed-block zero-defect cleanup identity."""
    lhs = sp.simplify(run_block(1, S - 1, run_block(R - 1, 1)) - run_block(R, S))
    expected = sp.Pow(2, -S - 1)
    return AffineIdentityCertificate(
        name="mixed-block split",
        constraints="r >= 2, s >= 2",
        lhs=lhs,
        expected=expected,
        residual=sp.simplify(lhs - expected),
        sign_note="positive because 2^(-s-1) > 0",
    )


def transported_cleanup_certificate() -> AffineIdentityCertificate:
    """Return the transported zero-defect cleanup identity."""
    new_arc = run_block(1, S - 1, a_power(K + 1, run_block(R - 1, 1)))
    old_arc = run_block(1, S, a_power(K, run_block(R, 1)))
    lhs = sp.simplify(new_arc - old_arc)
    expected = sp.Pow(2, -S) * (
        16 - 9 * sp.Pow(sp.Rational(3, 4), K)
    ) / 8
    return AffineIdentityCertificate(
        name="transported zero defect",
        constraints="r >= 2, s >= 2, k >= 0",
        lhs=lhs,
        expected=expected,
        residual=sp.simplify(lhs - expected),
        sign_note="positive because 16 - 9(3/4)^k >= 7",
    )


def h2_tail_transfer_certificate() -> AffineIdentityCertificate:
    """Return the exact-H2 singleton-tail transfer identity."""
    lhs = sp.simplify(run_block(1, 1, run_block(R - 1, S - 1)) - run_block(R, S))
    expected = sp.Pow(2, -S - 2) * (sp.Pow(2, S) - 2)
    return AffineIdentityCertificate(
        name="H2 singleton-tail transfer",
        constraints="r >= 3, s >= 2",
        lhs=lhs,
        expected=expected,
        residual=sp.simplify(lhs - expected),
        sign_note="positive because 2^s - 2 > 0 for s >= 2",
    )


def h2_b_first_split_certificate() -> AffineIdentityCertificate:
    """Return the B-first tail mixed-split identity."""
    lhs = sp.simplify(
        run_block(2, 1, run_block(R - 1, S))
        - run_block(1, 1, run_block(R, S))
    )
    expected = sp.Rational(3, 8) * (1 - sp.Pow(2, -S))
    return AffineIdentityCertificate(
        name="H2 B-first mixed split",
        constraints="r >= 3, s >= 2",
        lhs=lhs,
        expected=expected,
        residual=sp.simplify(lhs - expected),
        sign_note="positive because 1 - 2^(-s) > 0",
    )


def h2_tail_intermediate_margin() -> sp.Expr:
    """Return the new intermediate boundary minus the old exit."""
    return sp.factor(sp.simplify(run_block(R - 1, S - 1) - run_block(R, S)))


def h2_tail_intermediate_margin_at_y_one() -> sp.Expr:
    """Return the tail-transfer intermediate margin at the positive floor ``y=1``."""
    return sp.factor(sp.simplify(h2_tail_intermediate_margin().subs(Y, 1)))


def transported_gain_lower_bound_residual() -> sp.Expr:
    """Return transported gain minus its simple positive lower bound."""
    gain = transported_cleanup_certificate().expected
    lower_bound = sp.Rational(7, 8) * sp.Pow(2, -S)
    return sp.factor(sp.simplify(gain - lower_bound))


def cleanup_certificates() -> tuple[AffineIdentityCertificate, ...]:
    """Return all affine cleanup identity certificates."""
    return (
        split_cleanup_certificate(),
        h2_tail_transfer_certificate(),
        h2_b_first_split_certificate(),
        transported_cleanup_certificate(),
    )


def _verified_text(certificate: AffineIdentityCertificate) -> str:
    return "yes" if certificate.verified else "no"


def print_report(output: TextIO) -> None:
    """Print a markdown report of the symbolic affine certificates."""
    print("# AB H2 Affine Cleanup Certificates", file=output)
    print(file=output)
    print(
        "This report verifies the local affine identities used to pin "
        "Lemma 1 of `ab-minimax-proof.md` to exact Hamming-`2` cleanup.",
        file=output,
    )
    print(file=output)
    print("The shifted boundary map is", file=output)
    print(file=output)
    print("```math", file=output)
    print("F_{r,s}(y)=\\frac{3^r}{2^{r+s}}y+1-2^{-s}.", file=output)
    print("```", file=output)
    print(file=output)
    print("| identity | constraints | gain | residual | verified | sign |", file=output)
    print("|---|---|---|---|---|---|", file=output)
    for certificate in cleanup_certificates():
        print(
            f"| {certificate.name} | {certificate.constraints} | "
            f"`{sp.latex(certificate.expected)}` | "
            f"`{sp.latex(certificate.residual)}` | "
            f"{_verified_text(certificate)} | {certificate.sign_note} |",
            file=output,
        )
    print(file=output)
    print("For the transported case, the gain minus the lower bound", file=output)
    print(file=output)
    print("```math", file=output)
    print("\\frac{7}{8}2^{-s}", file=output)
    print("```", file=output)
    print(file=output)
    print("simplifies to", file=output)
    print(file=output)
    print("```math", file=output)
    print(sp.latex(transported_gain_lower_bound_residual()), file=output)
    print("```", file=output)
    print(file=output)
    print(
        "which is nonnegative for `k >= 0` because `4^k >= 3^k`.",
        file=output,
    )
    print(file=output)
    print("For the exact-H2 predecessor-tail transfer, the new intermediate", file=output)
    print("boundary minus the old exit is", file=output)
    print(file=output)
    print("```math", file=output)
    print(sp.latex(h2_tail_intermediate_margin()), file=output)
    print("```", file=output)
    print(file=output)
    print("At `y=1` this is", file=output)
    print(file=output)
    print("```math", file=output)
    print(sp.latex(h2_tail_intermediate_margin_at_y_one()), file=output)
    print("```", file=output)
    print(file=output)
    print(
        "which is positive for `r >= 3`; hence the new intermediate boundary "
        "stays above the old local exit on positive cycles.",
        file=output,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    handle_context = (
        args.output.open("w", encoding="utf-8")
        if args.output
        else contextlib.nullcontext()
    )
    with handle_context as handle:
        print_report(handle or sys.stdout)
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
