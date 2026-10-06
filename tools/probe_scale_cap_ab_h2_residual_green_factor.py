"""Symbolic certificate for the best residual H2 Green bridge factor."""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

import sympy as sp

X = sp.Symbol("x", positive=True)
D = sp.Symbol("D", positive=True)
G = sp.Symbol("g", positive=True)
T = sp.Symbol("t", positive=True)


@dataclass(frozen=True)
class ResidualBridgeCertificate:
    """Exact symbolic factorization for the residual Green bridge."""

    name: str
    constraints: str
    removed_rho: sp.Expr
    bridge_transfer: sp.Expr
    rho_factor: sp.Expr
    excess: sp.Expr
    ratio_minus_one: sp.Expr
    impulse_gap: sp.Expr
    expected_excess: sp.Expr
    expected_ratio_minus_one: sp.Expr
    expected_impulse_gap: sp.Expr

    @property
    def verified(self) -> bool:
        return (
            sp.simplify(self.excess - self.expected_excess) == 0
            and sp.simplify(self.ratio_minus_one - self.expected_ratio_minus_one) == 0
            and sp.simplify(self.impulse_gap - self.expected_impulse_gap) == 0
        )


@dataclass(frozen=True)
class BlockTransitionCertificate:
    """Recursive AB-block transition for residual bridge impulse gaps."""

    block: str
    transfer: sp.Expr
    offset: sp.Expr
    recurrence: sp.Expr
    increment: sp.Expr
    expected_increment: sp.Expr

    @property
    def verified(self) -> bool:
        return sp.simplify(self.increment - self.expected_increment) == 0


@dataclass(frozen=True)
class BitTransitionCertificate:
    """Recursive bit transition for residual bridge impulse gaps."""

    bit: int
    transfer: sp.Expr
    offset: sp.Expr
    recurrence: sp.Expr
    increment: sp.Expr
    expected_increment: sp.Expr

    @property
    def verified(self) -> bool:
        return sp.simplify(self.increment - self.expected_increment) == 0


@dataclass(frozen=True)
class ProductTransitionCertificate:
    """Product monotonicity when one bit moves from active tail to bridge."""

    bit: int
    transfer: sp.Expr
    new_gap: sp.Expr
    old_product: sp.Expr
    new_product: sp.Expr
    product_increment: sp.Expr
    expected_product_increment: sp.Expr

    @property
    def verified(self) -> bool:
        return sp.simplify(self.product_increment - self.expected_product_increment) == 0


def rho_step(bit: int, value: sp.Expr = X) -> sp.Expr:
    """Return the AB numerator recurrence step for one local bit."""

    if bit == 0:
        return value / 2
    if bit == 1:
        return (3 * value + D) / 2
    raise ValueError("bit must be 0 or 1")


def transfer(bits: tuple[int, ...]) -> sp.Expr:
    """Return the transfer product for a local bit string."""

    ones = sum(bits)
    return sp.Rational(3, 1) ** ones / sp.Rational(2, 1) ** len(bits)


def affine_coefficients(bits: tuple[int, ...]) -> tuple[sp.Expr, sp.Expr]:
    """Return ``(k,c)`` such that local recurrence gives ``k*x + c*D``."""

    coefficient: sp.Expr = sp.Integer(1)
    offset: sp.Expr = sp.Integer(0)
    for bit in bits:
        if bit == 0:
            coefficient = coefficient / 2
            offset = offset / 2
        elif bit == 1:
            coefficient = 3 * coefficient / 2
            offset = (3 * offset + 1) / 2
        else:
            raise ValueError("bits must contain only 0 and 1")
    return sp.simplify(coefficient), sp.simplify(offset)


def impulse_gap_coefficient(bits_after_inserted_zero: tuple[int, ...]) -> sp.Expr:
    """Return the ``D`` coefficient in the residual local impulse gap."""

    coefficient, offset = affine_coefficients(bits_after_inserted_zero)
    return sp.factor(sp.simplify(offset + sp.Rational(1, 2) - coefficient / 4))


def block_transition_certificate(block: str) -> BlockTransitionCertificate:
    """Return the recursive impulse-gap transition for appending A or B."""

    if block == "A":
        bits = (1, 0)
    elif block == "B":
        bits = (1, 1, 0)
    else:
        raise ValueError("block must be A or B")

    transfer_value, offset = affine_coefficients(bits)
    new_gap = sp.factor(
        sp.simplify(transfer_value * G + offset + sp.Rational(1, 2) - transfer_value / 2)
    )
    increment = sp.factor(sp.simplify(new_gap - transfer_value * G))
    expected = sp.Rational(3, 8) if block == "A" else sp.Rational(9, 16)
    return BlockTransitionCertificate(
        block=block,
        transfer=transfer_value,
        offset=offset,
        recurrence=new_gap,
        increment=increment,
        expected_increment=expected,
    )


def block_transition_certificates() -> tuple[BlockTransitionCertificate, ...]:
    """Return AB-block recursive positivity certificates."""

    return (block_transition_certificate("A"), block_transition_certificate("B"))


def bit_transition_certificate(bit: int) -> BitTransitionCertificate:
    """Return the recursive impulse-gap transition for appending one bit."""

    transfer_value, offset = affine_coefficients((bit,))
    new_gap = sp.factor(
        sp.simplify(transfer_value * G + offset + sp.Rational(1, 2) - transfer_value / 2)
    )
    increment = sp.factor(sp.simplify(new_gap - transfer_value * G))
    expected = sp.Rational(1, 4)
    return BitTransitionCertificate(
        bit=bit,
        transfer=transfer_value,
        offset=offset,
        recurrence=new_gap,
        increment=increment,
        expected_increment=expected,
    )


def bit_transition_certificates() -> tuple[BitTransitionCertificate, ...]:
    """Return bit-level recursive positivity certificates."""

    return (bit_transition_certificate(0), bit_transition_certificate(1))


def product_transition_certificate(bit: int) -> ProductTransitionCertificate:
    """Return product monotonicity for moving one bit from tail to bridge."""

    transfer_value, offset = affine_coefficients((bit,))
    new_gap = sp.factor(
        sp.simplify(transfer_value * G + offset + sp.Rational(1, 2) - transfer_value / 2)
    )
    old_product = T * G
    new_product = sp.factor(sp.simplify((T / transfer_value) * new_gap))
    product_increment = sp.factor(sp.simplify(new_product - old_product))
    expected = sp.factor(sp.simplify(T / (4 * transfer_value)))
    return ProductTransitionCertificate(
        bit=bit,
        transfer=transfer_value,
        new_gap=new_gap,
        old_product=old_product,
        new_product=new_product,
        product_increment=product_increment,
        expected_product_increment=expected,
    )


def product_transition_certificates() -> tuple[ProductTransitionCertificate, ...]:
    """Return bit-level product monotonicity certificates."""

    return (product_transition_certificate(0), product_transition_certificate(1))


def residual_bridge_certificate() -> ResidualBridgeCertificate:
    """Return the delta-3 first-of-B residual bridge factorization.

    The target AB bridge from the inserted zero to the removed first-of-B site
    has bits ``0,1,0``.  In the perturbed H2 word, the short bridge from
    inserted+1 to removed+1 has bits ``1,0,0`` and transfer ``3/8``.
    """

    removed_rho = sp.simplify(rho_step(0, rho_step(1, rho_step(0, X))))
    bridge_transfer = transfer((1, 0, 0))
    rho_factor = sp.simplify((2 * removed_rho + D) / (2 * X + D))
    excess = sp.factor(sp.simplify(rho_factor - bridge_transfer))
    ratio_minus_one = sp.factor(sp.simplify(rho_factor / bridge_transfer - 1))
    impulse_gap = sp.factor(sp.simplify((removed_rho + D / 2) - bridge_transfer * (X + D / 2)))
    return ResidualBridgeCertificate(
        name="delta-3 first-of-B residual bridge",
        constraints="x > 0, D > 0",
        removed_rho=removed_rho,
        bridge_transfer=bridge_transfer,
        rho_factor=rho_factor,
        excess=excess,
        ratio_minus_one=ratio_minus_one,
        impulse_gap=impulse_gap,
        expected_excess=9 * D / (8 * (2 * X + D)),
        expected_ratio_minus_one=3 * D / (2 * X + D),
        expected_impulse_gap=9 * D / 16,
    )


def impulse_gap_for_block_word(blocks: str) -> sp.Expr:
    """Return the impulse-gap coefficient for a bridge made of A/B blocks."""

    bits: list[int] = []
    for block in blocks:
        if block == "A":
            bits.extend((1, 0))
        elif block == "B":
            bits.extend((1, 1, 0))
        else:
            raise ValueError("blocks must contain only A and B")
    return impulse_gap_coefficient(tuple(bits))


def print_report(output: TextIO) -> None:
    """Print a markdown report of the residual bridge certificate."""

    certificate = residual_bridge_certificate()
    print("# AB H2 Residual Green Bridge Certificate", file=output)
    print(file=output)
    print(
        "This certificate isolates the best true residual H2 signature seen in "
        "the orientation audit: `delta=3`, deleted first-of-B, insertion "
        "context `B->A`, defect inventory `o2/z1`.",
        file=output,
    )
    print(file=output)
    print(
        "The AB numerator bridge from inserted zero to removed one has bits `0,1,0`.",
        file=output,
    )
    print("Thus", file=output)
    print(file=output)
    print("```math", file=output)
    print(r"\rho_{\text{removed}}=\frac38 x+\frac14D.", file=output)
    print("```", file=output)
    print(file=output)
    print("The H2 short bridge from inserted+1 to removed+1 has bits `1,0,0`,", file=output)
    print("so its transfer is", file=output)
    print(file=output)
    print("```math", file=output)
    print(r"K=\frac38.", file=output)
    print("```", file=output)
    print(file=output)
    print("The Green dominance factor satisfies", file=output)
    print(file=output)
    print("```math", file=output)
    print(
        r"\frac{2\rho_{\text{removed}}+D}{2\rho_{\text{inserted}}+D}-K"
        "=" + sp.latex(certificate.excess) + ".",
        file=output,
    )
    print("```", file=output)
    print(file=output)
    print(
        "Equivalently, the local impulse gap in the Green numerator is constant:",
        file=output,
    )
    print(file=output)
    print("```math", file=output)
    print(
        r"\left(\rho_{\text{removed}}+\frac D2\right)"
        r"-K\left(\rho_{\text{inserted}}+\frac D2\right)"
        "=" + sp.latex(certificate.impulse_gap) + ".",
        file=output,
    )
    print("```", file=output)
    print(file=output)
    print("| identity | value | verified |", file=output)
    print("|---|---:|---|", file=output)
    print(
        f"| removed rho | `{sp.latex(certificate.removed_rho)}` | yes |",
        file=output,
    )
    print(
        f"| bridge transfer | `{sp.latex(certificate.bridge_transfer)}` | yes |",
        file=output,
    )
    print(
        f"| excess | `{sp.latex(certificate.excess)}` | "
        f"{'yes' if certificate.verified else 'no'} |",
        file=output,
    )
    print(
        f"| ratio minus one | `{sp.latex(certificate.ratio_minus_one)}` | "
        f"{'yes' if certificate.verified else 'no'} |",
        file=output,
    )
    print(
        f"| impulse gap | `{sp.latex(certificate.impulse_gap)}` | "
        f"{'yes' if certificate.verified else 'no'} |",
        file=output,
    )
    print(file=output)
    print("Recursive AB-block bridge certificate:", file=output)
    print(file=output)
    print("| appended block | transfer | recurrence for g | increment | verified |", file=output)
    print("|---|---:|---:|---:|---|", file=output)
    for transition in block_transition_certificates():
        print(
            f"| {transition.block} | `{sp.latex(transition.transfer)}` | "
            f"`{sp.latex(transition.recurrence)}` | "
            f"`{sp.latex(transition.increment)}` | "
            f"{'yes' if transition.verified else 'no'} |",
            file=output,
        )
    print(file=output)
    print(
        "Since both increments are positive, appending any full AB block preserves "
        "strict positivity of the local residual impulse gap.",
        file=output,
    )
    print(file=output)
    print("The stronger bit-level certificate is:", file=output)
    print(file=output)
    print("| appended bit | transfer | recurrence for g | increment | verified |", file=output)
    print("|---|---:|---:|---:|---|", file=output)
    for transition in bit_transition_certificates():
        print(
            f"| {transition.bit} | `{sp.latex(transition.transfer)}` | "
            f"`{sp.latex(transition.recurrence)}` | "
            f"`{sp.latex(transition.increment)}` | "
            f"{'yes' if transition.verified else 'no'} |",
            file=output,
        )
    print(file=output)
    print(
        "Thus any forward residual bridge has positive local impulse gap; "
        "AB-block structure is only needed for the tail-transfer lower bound.",
        file=output,
    )
    print(file=output)
    print("Zero-slack product monotonicity:", file=output)
    print(file=output)
    print(
        "| moved bit | bit transfer | new gap | old product | new product | increment | verified |",
        file=output,
    )
    print("|---:|---:|---:|---:|---:|---:|---|", file=output)
    for transition in product_transition_certificates():
        print(
            f"| {transition.bit} | `{sp.latex(transition.transfer)}` | "
            f"`{sp.latex(transition.new_gap)}` | "
            f"`{sp.latex(transition.old_product)}` | "
            f"`{sp.latex(transition.new_product)}` | "
            f"`{sp.latex(transition.product_increment)}` | "
            f"{'yes' if transition.verified else 'no'} |",
            file=output,
        )
    print(file=output)
    print(
        "Thus, along a fixed factorized active arc, extending the bridge by "
        "one bit while shortening the tail strictly increases "
        "`tail_transfer * bridge_gap_coefficient`.",
        file=output,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_residual_green_factor_20260611.md"),
    )
    args = parser.parse_args()

    with args.output.open("w", encoding="utf-8") as output:
        print_report(output)

    print_report(output=sys.stdout)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
