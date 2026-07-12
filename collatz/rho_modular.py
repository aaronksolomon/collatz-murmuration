"""Exact and modular cyclic numerator engines for position-stream words."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field


@dataclass(frozen=True)
class RhoDivisibilityRecord:
    """Exact divisibility data for one position-stream word."""

    rho_mod_denominator: object
    gcd_value: object
    q0: object
    absorbed_bits: str
    q0_bits: str
    denominator_bits: int
    full_rho: object | None = None


@dataclass
class RhoModContext:
    """Reusable modular rho context for one fixed row and denominator."""

    odd_steps: int
    modulus: object
    multiplier: int = 3
    _pow2_cache: dict[int, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.odd_steps < 0:
            raise ValueError("odd_steps must be non-negative")
        if self.modulus <= 0:
            raise ValueError("modulus must be positive")
        if self.multiplier <= 1 or self.multiplier % 2 == 0:
            raise ValueError("multiplier must be an odd integer greater than 1")

        from gmpy2 import invert, mpz, powmod

        self.modulus = mpz(self.modulus)
        self.multiplier_mpz = mpz(self.multiplier)
        self.inverse_multiplier = invert(self.multiplier_mpz, self.modulus)
        self.initial_m_power = (
            powmod(self.multiplier_mpz, self.odd_steps - 1, self.modulus)
            if self.odd_steps
            else mpz(0)
        )
        self._two = mpz(2)
        self._pow2_cache[0] = mpz(1)

    def pow2(self, exponent: int):
        """Return cached ``2**exponent mod modulus``."""
        if exponent < 0:
            raise ValueError("exponent must be non-negative")
        cached = self._pow2_cache.get(exponent)
        if cached is not None:
            return cached

        from gmpy2 import powmod

        value = powmod(self._two, exponent, self.modulus)
        if len(self._pow2_cache) < 4096:
            self._pow2_cache[exponent] = value
        return value

    def numerator_mod(self, positions: Sequence[int]):
        """Return cyclic numerator modulo the context modulus."""
        if len(positions) != self.odd_steps:
            raise ValueError("position count must equal odd_steps")

        from gmpy2 import mpz

        if self.odd_steps == 0:
            return mpz(0)

        m_power = self.initial_m_power
        two_power = self.pow2(positions[0])
        previous_position = positions[0]
        total = mpz(0)

        for position in positions:
            if position != previous_position:
                two_power = (two_power * self.pow2(position - previous_position)) % self.modulus
                previous_position = position
            total = (total + m_power * two_power) % self.modulus
            m_power = (m_power * self.inverse_multiplier) % self.modulus
        return total


def cyclic_numerator_from_positions(
    positions: Sequence[int],
    *,
    odd_steps: int,
    multiplier: int = 3,
):
    """Return full cyclic numerator for a position-stream word."""
    if len(positions) != odd_steps:
        raise ValueError("position count must equal odd_steps")

    from gmpy2 import mpz

    total = mpz(0)
    m_power = mpz(multiplier) ** (odd_steps - 1) if odd_steps else mpz(0)
    for position in positions:
        total += m_power << position
        if m_power:
            m_power //= multiplier
    return total


def cyclic_numerator_mod_from_positions(
    positions: Sequence[int],
    *,
    odd_steps: int,
    modulus: object,
    multiplier: int = 3,
):
    """Return cyclic numerator modulo ``modulus`` for one-bit positions."""
    if len(positions) != odd_steps:
        raise ValueError("position count must equal odd_steps")
    if modulus <= 0:
        raise ValueError("modulus must be positive")

    return RhoModContext(
        odd_steps=odd_steps,
        modulus=modulus,
        multiplier=multiplier,
    ).numerator_mod(positions)


def rho_divisibility_record(
    positions: Sequence[int],
    *,
    length: int,
    odd_steps: int,
    denominator: object,
    multiplier: int = 3,
    context: RhoModContext | None = None,
    include_full_rho: bool = False,
    precision_bits: int = 256,
) -> RhoDivisibilityRecord:
    """Return exact gcd data from ``rho mod D`` for a position-stream word."""
    if denominator == 0:
        raise ValueError("denominator must be nonzero")

    from gmpy2 import gcd, mpz

    from collatz.high_epoch_math import mpfr_log2_int

    abs_denominator = abs(mpz(denominator))
    context = context or RhoModContext(
        odd_steps=odd_steps,
        modulus=abs_denominator,
        multiplier=multiplier,
    )
    rho_mod = context.numerator_mod(positions)
    gcd_value = gcd(abs_denominator, rho_mod)
    q0 = abs_denominator // gcd_value
    full_rho = (
        cyclic_numerator_from_positions(
            positions,
            odd_steps=odd_steps,
            multiplier=multiplier,
        )
        if include_full_rho
        else None
    )
    return RhoDivisibilityRecord(
        rho_mod_denominator=rho_mod,
        gcd_value=gcd_value,
        q0=q0,
        absorbed_bits=mpfr_log2_int(gcd_value, precision_bits=precision_bits),
        q0_bits=mpfr_log2_int(q0, precision_bits=precision_bits),
        denominator_bits=abs_denominator.bit_length(),
        full_rho=full_rho,
    )
