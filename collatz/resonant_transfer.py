"""Exact arithmetic for the RT sheet system and RT-R7 pin translations."""

from __future__ import annotations

from dataclasses import dataclass
from math import gcd
from typing import TypeAlias

SheetElement: TypeAlias = tuple[int, ...]


def _extended_gcd(left: int, right: int) -> tuple[int, int, int]:
    """Return ``(g, x, y)`` with ``x*left + y*right = g``."""
    old_r, r = left, right
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_r, old_s, old_t


@dataclass(frozen=True)
class SheetParameters:
    """Parameters of the twisted sheet ring for one positive-D row."""

    n: int
    u: int
    d: int
    n0: int
    u0: int
    z0: int
    c: int
    k: int

    @property
    def rank(self) -> int:
        """Return the free abelian rank of the sheet ring."""
        return self.u

    @property
    def capital_u(self) -> int:
        """Return the reduced dyadic multiplier."""
        return 1 << self.n0

    @property
    def capital_v(self) -> int:
        """Return the reduced ternary multiplier."""
        return 3**self.u0

    @property
    def denominator(self) -> int:
        """Return ``2**n - 3**u``."""
        return (1 << self.n) - 3**self.u


def sheet_parameters(n: int, u: int) -> SheetParameters:
    """Return canonical RT-R2 parameters for ``(n, u)``."""
    if not 1 <= u < n:
        raise ValueError("a row requires 1 <= u < n")
    denominator = (1 << n) - 3**u
    if denominator <= 0:
        raise ValueError("the sheet construction requires positive D")
    d = gcd(n, u)
    n0 = n // d
    u0 = u // d
    z0 = (n - u) // d
    common, c, k = _extended_gcd(u0, z0)
    if common != 1:
        raise ValueError("reduced row must be coprime")
    return SheetParameters(n=n, u=u, d=d, n0=n0, u0=u0, z0=z0, c=c, k=k)


def zero(params: SheetParameters) -> SheetElement:
    """Return the zero element."""
    return (0,) * params.rank


def monomial(params: SheetParameters, sheet: int, exponent: int, coefficient: int = 1) -> SheetElement:
    """Return ``coefficient * S**sheet * Y**exponent`` in normal form."""
    quotient, remainder = divmod(exponent, params.u0)
    normalized_sheet = (sheet + params.k * quotient) % params.d
    values = [0] * params.rank
    values[normalized_sheet * params.u0 + remainder] = coefficient * (1 << quotient)
    return tuple(values)


def add(left: SheetElement, right: SheetElement) -> SheetElement:
    """Add two elements of one sheet ring."""
    if len(left) != len(right):
        raise ValueError("sheet elements must have one common rank")
    return tuple(a + b for a, b in zip(left, right, strict=True))


def scale(value: SheetElement, coefficient: int) -> SheetElement:
    """Scale a sheet element by an integer."""
    return tuple(coefficient * item for item in value)


def multiply(params: SheetParameters, left: SheetElement, right: SheetElement) -> SheetElement:
    """Multiply two elements in ``K_d`` exactly."""
    if len(left) != params.rank or len(right) != params.rank:
        raise ValueError("sheet element rank does not match parameters")
    result = [0] * params.rank
    for left_index, left_value in enumerate(left):
        if not left_value:
            continue
        left_sheet, left_exponent = divmod(left_index, params.u0)
        for right_index, right_value in enumerate(right):
            if not right_value:
                continue
            right_sheet, right_exponent = divmod(right_index, params.u0)
            quotient, remainder = divmod(left_exponent + right_exponent, params.u0)
            sheet = (left_sheet + right_sheet + params.k * quotient) % params.d
            result[sheet * params.u0 + remainder] += left_value * right_value * (1 << quotient)
    return tuple(result)


def power(params: SheetParameters, value: SheetElement, exponent: int) -> SheetElement:
    """Raise a sheet element to a nonnegative integer power."""
    if exponent < 0:
        raise ValueError("sheet-element powers must be nonnegative")
    result = monomial(params, 0, 0)
    factor = value
    remaining = exponent
    while remaining:
        if remaining & 1:
            result = multiply(params, result, factor)
        factor = multiply(params, factor, factor)
        remaining >>= 1
    return result


def temporal_basis_indices(params: SheetParameters) -> tuple[int, ...]:
    """Return the monomial index of each RT-R2 temporal basis vector."""
    indices: list[int] = []
    for phase in range(params.u):
        lam = (phase * params.z0) // params.u0
        residue = phase * params.z0 - params.u0 * lam
        sheet = (-params.c * phase - params.k * lam) % params.d
        exponent = params.u0 - 1 - residue
        indices.append(sheet * params.u0 + exponent)
    return tuple(indices)


def psi(params: SheetParameters, vector: tuple[int, ...]) -> SheetElement:
    """Apply the unimodular temporal-to-sheet transform."""
    if len(vector) != params.u:
        raise ValueError("temporal vector length must equal u")
    result = [0] * params.rank
    for value, index in zip(vector, temporal_basis_indices(params), strict=True):
        result[index] += value
    return tuple(result)


def psi_inverse(params: SheetParameters, value: SheetElement) -> tuple[int, ...]:
    """Return temporal coordinates of a sheet element."""
    if len(value) != params.rank:
        raise ValueError("sheet element rank does not match parameters")
    return tuple(value[index] for index in temporal_basis_indices(params))


def mechanical_increments(params: SheetParameters) -> tuple[int, ...]:
    """Return the period-``u`` reduced mechanical increment word."""
    return tuple(((phase + 1) * params.z0) // params.u0 - (phase * params.z0) // params.u0 for phase in range(params.u))


def green_apply(params: SheetParameters, vector: tuple[int, ...]) -> tuple[int, ...]:
    """Apply the RT-R2 mechanical Green operator in temporal coordinates."""
    if len(vector) != params.u:
        raise ValueError("temporal vector length must equal u")
    increments = mechanical_increments(params)
    return tuple(
        (1 << (increments[index] + 1)) * vector[(index + 1) % params.u] - 3 * vector[index] for index in range(params.u)
    )


def h_element(params: SheetParameters) -> SheetElement:
    """Return ``h = 2*S**c*Y**z0 - 3``."""
    return add(monomial(params, params.c, params.z0, 2), monomial(params, 0, 0, -3))


def green_factors(params: SheetParameters) -> tuple[SheetElement, SheetElement, SheetElement]:
    """Return ``(W_in, W_out, W)`` from RT-R3."""
    a_value = monomial(params, params.c, params.z0, 2)
    within = zero(params)
    for index in range(params.u0):
        within = add(within, scale(power(params, a_value, index), 3 ** (params.u0 - 1 - index)))
    outer = zero(params)
    us = monomial(params, 1, 0, params.capital_u)
    for index in range(params.d):
        outer = add(
            outer,
            scale(power(params, us, index), params.capital_v ** (params.d - 1 - index)),
        )
    return within, outer, multiply(params, within, outer)


def boundary(params: SheetParameters, value: SheetElement) -> tuple[SheetElement, SheetElement]:
    """Return the two RT-R4 boundary components."""
    y_minus_one = add(monomial(params, 0, 1), monomial(params, 0, 0, -1))
    s_minus_one = add(monomial(params, 1, 0), monomial(params, 0, 0, -1))
    return multiply(params, y_minus_one, value), multiply(params, s_minus_one, value)


def _j_sheet(params: SheetParameters) -> SheetElement:
    """Return ``(S**k - 1)/(S - 1)`` as a Laurent polynomial."""
    result = zero(params)
    if params.k > 0:
        for exponent in range(params.k):
            result = add(result, monomial(params, exponent, 0))
    elif params.k < 0:
        for exponent in range(params.k, 0):
            result = add(result, monomial(params, exponent, 0, -1))
    return result


def reconstruct_boundary(params: SheetParameters, q_y: SheetElement, q_s: SheetElement) -> SheetElement:
    """Reconstruct a representative from its two RT-R4 boundaries."""
    j_y = zero(params)
    for exponent in range(params.u0):
        j_y = add(j_y, monomial(params, 0, exponent))
    return add(multiply(params, j_y, q_y), scale(multiply(params, _j_sheet(params), q_s), -2))


def scalar_character(params: SheetParameters) -> tuple[int, int, int]:
    """Return ``(sigma, gamma, D)`` for the RT-R2 scalar evaluation."""
    modulus = params.denominator
    sigma = params.capital_v * pow(params.capital_u, -1, modulus) % modulus
    gamma = pow(2, params.c - params.k, modulus) * pow(3, params.k, modulus) % modulus
    return sigma, gamma, modulus


def evaluate(params: SheetParameters, value: SheetElement) -> int:
    """Evaluate a sheet element at the RT-R2 scalar character."""
    if len(value) != params.rank:
        raise ValueError("sheet element rank does not match parameters")
    sigma, gamma, modulus = scalar_character(params)
    result = 0
    for index, coefficient in enumerate(value):
        sheet, exponent = divmod(index, params.u0)
        result = (result + coefficient * pow(sigma, sheet, modulus) * pow(gamma, exponent, modulus)) % modulus
    return result


def positive_crt_normalization(
    representatives: tuple[int, ...], moduli: tuple[int, ...]
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return the RT-R7.7 least-positive representatives and zero indicators."""
    if len(representatives) != len(moduli):
        raise ValueError("CRT representatives and moduli must have one common length")
    positive: list[int] = []
    indicators: list[int] = []
    for representative, modulus in zip(representatives, moduli, strict=True):
        if modulus <= 0:
            raise ValueError("CRT moduli must be positive")
        if not 0 <= representative < modulus:
            raise ValueError("CRT representatives must be least nonnegative")
        indicator = int(representative == 0)
        positive.append(representative + indicator * modulus)
        indicators.append(indicator)
    return tuple(positive), tuple(indicators)


def pin_defects(
    coefficients_a: tuple[int, ...],
    coefficients_b: tuple[int, ...],
    sources: tuple[int, ...],
    representatives: tuple[int, ...],
) -> tuple[int, ...]:
    """Return the integral RT-R7 defect source for a CRT representative vector."""
    size = len(coefficients_a)
    if not size or any(len(values) != size for values in (coefficients_b, sources, representatives)):
        raise ValueError("pin-circuit vectors must have one common nonzero length")
    defects: list[int] = []
    for index in range(size):
        numerator = (
            sources[index]
            - coefficients_a[index] * representatives[index]
            + coefficients_b[index] * representatives[(index + 1) % size]
        )
        divisor = coefficients_a[index] * coefficients_b[index]
        quotient, remainder = divmod(numerator, divisor)
        if remainder:
            raise ValueError("representatives do not satisfy the adjacent CRT pins")
        defects.append(quotient)
    return tuple(defects)


def compose_transfer_window(
    coefficients_a: tuple[int, ...],
    coefficients_b: tuple[int, ...],
    sources: tuple[int, ...],
    *,
    start: int,
    radius: int,
) -> tuple[int, int, int]:
    """Return the two endpoint coefficients and source in RT-R7.9a."""
    size = len(coefficients_a)
    if not size or len(coefficients_b) != size or len(sources) != size:
        raise ValueError("transfer-circuit vectors must have one common nonzero length")
    if radius < 1:
        raise ValueError("window radius must be positive")

    left = 1
    right = 1
    for offset in range(radius):
        left *= coefficients_a[(start + offset) % size]
        right *= coefficients_b[(start + offset) % size]

    composed_source = 0
    for offset in range(radius):
        term = sources[(start + offset) % size]
        for prior in range(offset):
            term *= coefficients_b[(start + prior) % size]
        for following in range(offset + 1, radius):
            term *= coefficients_a[(start + following) % size]
        composed_source += term
    return left, right, composed_source


def two_sided_pin_modulus(
    coefficients_a: tuple[int, ...],
    coefficients_b: tuple[int, ...],
    *,
    index: int,
    backward_radius: int,
    forward_radius: int,
) -> int:
    """Return the two-sided RT-R7.9b CRT modulus at one coordinate."""
    size = len(coefficients_a)
    if not size or len(coefficients_b) != size:
        raise ValueError("transfer coefficients must have one common nonzero length")
    if backward_radius < 0 or forward_radius < 0:
        raise ValueError("window radii must be nonnegative")
    modulus = 1
    for offset in range(1, backward_radius + 1):
        modulus *= coefficients_a[(index - offset) % size]
    for offset in range(forward_radius):
        modulus *= coefficients_b[(index + offset) % size]
    return modulus
