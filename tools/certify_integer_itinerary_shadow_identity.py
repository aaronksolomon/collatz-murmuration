"""Symbolically certify the integer-itinerary shadow identities.

This certifies the algebraic core of the Step 3.2 shadow-phase bridge:

1. zero address tail reduces the triangular quotient recurrence to the
   ordinary accelerated branch recurrence;
2. real coordinate and integer quotient differences evolve multiplicatively;
3. over a suffix word, the multiplier is ``3**S / 2**L``.

The script is intentionally small.  It is not an asymptotic proof; it is a
symbolic certificate for the identities used by that proof path.
"""

from __future__ import annotations

import argparse
from itertools import product

import sympy as sp


def branch(bit: int, value: sp.Expr) -> sp.Expr:
    """Return the accelerated branch ``C_bit(value)``."""
    return sp.Rational(3, 2) * value + sp.Rational(1, 2) if bit else value / 2


def quotient_step(bit: int, q_value: sp.Expr, s_value: sp.Expr, ell_value: sp.Expr) -> sp.Expr:
    """Return the triangular quotient update."""
    factor = 1 + 2 * bit
    return (factor * q_value + factor * 3**s_value * ell_value + bit) / 2


def certify_zero_address_reduction() -> tuple[sp.Expr, sp.Expr]:
    """Return simplified residuals for the zero-address quotient reduction."""
    q, s = sp.symbols("q s")
    residuals = []
    for bit in (0, 1):
        residuals.append(sp.simplify(quotient_step(bit, q, s, 0) - branch(bit, q)))
    return tuple(residuals)


def certify_branch_difference() -> tuple[sp.Expr, sp.Expr]:
    """Return simplified residuals for one-step difference multiplication."""
    x, q = sp.symbols("x q")
    residuals = []
    for bit in (0, 1):
        multiplier = sp.Rational(1 + 2 * bit, 2)
        residuals.append(sp.simplify((branch(bit, x) - branch(bit, q)) - multiplier * (x - q)))
    return tuple(residuals)


def compose_word(word: tuple[int, ...], value: sp.Expr) -> sp.Expr:
    """Compose accelerated branches over a word."""
    current = value
    for bit in word:
        current = branch(bit, current)
    return sp.simplify(current)


def affine_offset_for_word(word: tuple[int, ...]) -> sp.Expr:
    """Return suffix affine offset ``H`` for a word."""
    zero = sp.Integer(0)
    return compose_word(word, zero)


def certify_compositions(max_length: int) -> list[tuple[tuple[int, ...], sp.Expr]]:
    """Return residuals for all words up to ``max_length``."""
    x, q = sp.symbols("x q")
    residuals = []
    for length in range(max_length + 1):
        for word in product((0, 1), repeat=length):
            left = compose_word(word, x) - compose_word(word, q)
            multiplier = sp.Rational(3 ** sum(word), 2**len(word))
            residual = sp.simplify(left - multiplier * (x - q))
            residuals.append((word, residual))
    return residuals


def certify_affine_forms(max_length: int) -> list[tuple[tuple[int, ...], sp.Expr, sp.Expr]]:
    """Return residuals for the suffix affine form."""
    x, q = sp.symbols("x q")
    residuals = []
    for length in range(max_length + 1):
        for word in product((0, 1), repeat=length):
            multiplier = sp.Rational(3 ** sum(word), 2**len(word))
            offset = affine_offset_for_word(word)
            x_residual = sp.simplify(compose_word(word, x) - (multiplier * x + offset))
            q_residual = sp.simplify(compose_word(word, q) - (multiplier * q + offset))
            residuals.append((word, x_residual, q_residual))
    return residuals


def word_text(word: tuple[int, ...]) -> str:
    """Return compact word text."""
    return "".join(str(bit) for bit in word) or "empty"


def main() -> None:
    """Run the symbolic certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-length", type=int, default=8)
    args = parser.parse_args()
    if args.max_length < 0:
        raise SystemExit("--max-length must be nonnegative")

    zero_residuals = certify_zero_address_reduction()
    branch_residuals = certify_branch_difference()
    composition_residuals = certify_compositions(args.max_length)
    affine_residuals = certify_affine_forms(args.max_length)

    failures = [
        ("zero-address reduction", str(index), residual)
        for index, residual in enumerate(zero_residuals)
        if residual != 0
    ]
    failures.extend(
        ("branch difference", str(index), residual)
        for index, residual in enumerate(branch_residuals)
        if residual != 0
    )
    failures.extend(
        ("composition", word_text(word), residual)
        for word, residual in composition_residuals
        if residual != 0
    )
    failures.extend(
        (f"affine X/{word_text(word)}", "X", residual)
        for word, residual, _q_residual in affine_residuals
        if residual != 0
    )
    failures.extend(
        (f"affine q/{word_text(word)}", "q", residual)
        for word, _x_residual, residual in affine_residuals
        if residual != 0
    )

    print("# Integer-Itinerary Shadow Identity Certificate")
    print()
    print(f"Composition words checked through length: `{args.max_length}`")
    print()
    print("| identity | residuals |")
    print("|---|---:|")
    print(f"| zero-address quotient reduction | `{zero_residuals}` |")
    print(f"| one-step branch difference | `{branch_residuals}` |")
    print(f"| composition residual failures | `{len(failures)}` |")
    print()
    print("Certified identities:")
    print()
    print("```text")
    print("ell_j = 0  ->  q_{j+1} = C_{w_j}(q_j)")
    print("C_b(X) - C_b(q) = ((1 + 2b) / 2) (X - q)")
    print("X_{B+t} - q_{B+t} = (3^{S_t} / 2^t) (X_B - q_B)")
    print("X_{B+t} = (3^{S_t} / 2^t) X_B + H_t")
    print("q_{B+t} = (3^{S_t} / 2^t) q_B + H_t")
    print("```")

    if failures:
        print()
        print("Failures:")
        for name, case, residual in failures[:20]:
            print(f"- {name} `{case}`: `{residual}`")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
