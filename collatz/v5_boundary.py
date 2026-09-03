"""Exact manuscript-v5 word, bridge, profile, and boundary coordinates."""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class V5RootCheck:
    """One odd-rooted rotation checked against Theorem 2.3."""

    root_position: int
    gamma: tuple[int, ...]
    P: tuple[int, ...]
    max_P_minus_A: int
    is_canonical: bool


@dataclass(frozen=True)
class V5BoundaryState:
    """The exact v5 coordinate chain for one cyclic parity word."""

    input_word: tuple[int, ...]
    w: tuple[int, ...]
    canonical_root: int
    root_checks: tuple[V5RootCheck, ...]
    n: int
    u: int
    z: int
    D: int
    gamma: tuple[int, ...]
    P: tuple[int, ...]
    A: tuple[int, ...]
    a: tuple[int, ...]
    L: tuple[int, ...]
    j: tuple[int, ...]
    r: tuple[int, ...]
    t_of_r: tuple[int, ...]
    H: tuple[int, ...]
    M: int
    d: tuple[int, ...]
    V_L: tuple[int, ...]
    Q_L: tuple[int, ...]
    K: int
    e: tuple[int, ...]
    q: tuple[int, ...]
    boundary_support_degrees: tuple[int, ...]
    boundary_support_phases: tuple[int, ...]
    boundary_spacings: tuple[int, ...]
    W_n_u: tuple[int, ...]
    Y_L_rational: tuple[Fraction, ...]
    C_L_rational: tuple[Fraction, ...]
    N_L: int
    xi: int
    V_at_xi: int
    Q_at_xi: int
    integrally_realizable: bool


@dataclass(frozen=True)
class _BridgeCoordinates:
    w: tuple[int, ...]
    canonical_root: int
    root_checks: tuple[V5RootCheck, ...]
    gamma: tuple[int, ...]
    P: tuple[int, ...]
    L: tuple[int, ...]


@dataclass(frozen=True)
class _ProfileCoordinates:
    j: tuple[int, ...]
    r: tuple[int, ...]
    t_of_r: tuple[int, ...]
    H: tuple[int, ...]
    M: int
    d: tuple[int, ...]
    V_L: tuple[int, ...]
    Q_L: tuple[int, ...]
    K: int
    e: tuple[int, ...]
    q: tuple[int, ...]
    boundary_support_degrees: tuple[int, ...]
    boundary_support_phases: tuple[int, ...]
    boundary_spacings: tuple[int, ...]


@dataclass(frozen=True)
class _ArithmeticCoordinates:
    W_n_u: tuple[int, ...]
    Y_L_rational: tuple[Fraction, ...]
    C_L_rational: tuple[Fraction, ...]
    N_L: int
    xi: int
    V_at_xi: int
    Q_at_xi: int
    integrally_realizable: bool


def _validated_word(word: Sequence[int] | str) -> tuple[int, ...]:
    if isinstance(word, str):
        if not word:
            raise ValueError("word must be nonempty")
        if any(bit not in "01" for bit in word):
            raise ValueError("word must contain only 0 and 1")
        values = tuple(int(bit) for bit in word)
    else:
        values = tuple(word)
        if not values or any(bit not in (0, 1) for bit in values):
            raise ValueError("word must be a nonempty binary sequence")
    return values


def _rotate(values: tuple[int, ...], start: int) -> tuple[int, ...]:
    return values[start:] + values[:start]


def _zero_gaps(rooted_word: tuple[int, ...]) -> tuple[int, ...]:
    if rooted_word[0] != 1:
        raise ValueError("an odd-rooted word must begin with 1")
    one_positions = tuple(index for index, bit in enumerate(rooted_word) if bit == 1)
    n = len(rooted_word)
    return tuple(
        ((one_positions[(index + 1) % len(one_positions)] - position) % n) - 1
        for index, position in enumerate(one_positions)
    )


def _prefix_sums(values: Sequence[int]) -> tuple[int, ...]:
    totals = [0]
    for value in values:
        totals.append(totals[-1] + value)
    return tuple(totals)


def _canonical_root_checks(
    word: tuple[int, ...],
    *,
    A: tuple[int, ...],
) -> tuple[V5RootCheck, ...]:
    checks = []
    for root_position, bit in enumerate(word):
        if bit == 0:
            continue
        gamma = _zero_gaps(_rotate(word, root_position))
        P = _prefix_sums(gamma)
        excesses = tuple(P[t] - A[t] for t in range(len(P)))
        checks.append(
            V5RootCheck(
                root_position=root_position,
                gamma=gamma,
                P=P,
                max_P_minus_A=max(excesses),
                is_canonical=all(excess <= 0 for excess in excesses),
            )
        )
    return tuple(checks)


def multiply_mod_xu_minus_2(
    left: Sequence[int],
    right: Sequence[int],
) -> tuple[int, ...]:
    """Multiply reduced coefficient vectors in ``Z[X]/(X^u - 2)``."""
    if len(left) != len(right) or not left:
        raise ValueError("coefficient vectors must have the same positive length")
    u = len(left)
    product = [0] * u
    for left_degree, left_value in enumerate(left):
        for right_degree, right_value in enumerate(right):
            degree = left_degree + right_degree
            if degree >= u:
                degree -= u
                factor = 2
            else:
                factor = 1
            product[degree] += factor * left_value * right_value
    return tuple(product)


def v5_geometric_factor(*, u: int, z: int) -> tuple[int, ...]:
    """Return the reduced coefficients of v5's geometric factor ``W_{n,u}``."""
    if u < 2 or not 0 < z < u:
        raise ValueError("require u >= 2 and 0 < z < u")
    coefficients = [0] * u
    for power in range(u):
        quotient, degree = divmod(z * power, u)
        coefficients[degree] += 3 ** (u - 1 - power) * 2 ** (power + quotient)
    return tuple(coefficients)


def _rational_quotient(
    coefficients: Sequence[int],
    *,
    W_n_u: Sequence[int],
    D: int,
) -> tuple[Fraction, ...]:
    numerator = multiply_mod_xu_minus_2(coefficients, W_n_u)
    return tuple(Fraction(value, D) for value in numerator)


def _evaluate_mod(coefficients: Sequence[int], value: int, modulus: int) -> int:
    result = 0
    for coefficient in reversed(coefficients):
        result = (result * value + coefficient) % modulus
    return result


def _cyclic_spacings(support: Sequence[int], size: int) -> tuple[int, ...]:
    occupied = tuple(sorted(support))
    if not occupied:
        return ()
    return tuple((occupied[(index + 1) % len(occupied)] - phase) % size or size for index, phase in enumerate(occupied))


def _v5_scope(word: tuple[int, ...]) -> tuple[int, int, int, int]:
    n = len(word)
    u = sum(word)
    z = n - u
    if not 0 < z < u:
        raise ValueError("v5 requires 0 < z = n - u < u")
    if math.gcd(u, z) != 1:
        raise ValueError("v5 residue order requires gcd(u, z) = 1")
    D = 2**n - 3**u
    if D <= 0:
        raise ValueError("v5 requires D = 2^n - 3^u > 0")
    return n, u, z, D


def _bridge_coordinates(
    word: tuple[int, ...],
    *,
    A: tuple[int, ...],
    a: tuple[int, ...],
) -> _BridgeCoordinates:
    root_checks = _canonical_root_checks(word, A=A)
    canonical_checks = tuple(check for check in root_checks if check.is_canonical)
    if len(canonical_checks) != 1:
        raise ArithmeticError("Theorem 2.3 root check did not produce exactly one canonical root")
    canonical = canonical_checks[0]
    w = _rotate(word, canonical.root_position)
    gamma = canonical.gamma
    P = canonical.P
    L = tuple(A[t] - P[t] for t in range(len(A)))
    if L[0] != 0 or L[-1] != 0 or any(value < 0 for value in L):
        raise ArithmeticError("canonical bridge endpoints or nonnegativity failed")
    if any(L[t + 1] > L[t] + a[t] for t in range(len(a))):
        raise ArithmeticError("canonical bridge legality failed")
    if gamma != tuple(a[t] + L[t] - L[t + 1] for t in range(len(a))):
        raise ArithmeticError("bridge-to-gap reconstruction failed")
    return _BridgeCoordinates(
        w=w,
        canonical_root=canonical.root_position,
        root_checks=root_checks,
        gamma=gamma,
        P=P,
        L=L,
    )


def _profile_coordinates(
    bridge: _BridgeCoordinates,
    *,
    A: tuple[int, ...],
    u: int,
    z: int,
) -> _ProfileCoordinates:
    j = tuple(t + A[t] - bridge.L[t] for t in range(u))
    r = tuple((z * t) % u for t in range(u))
    t_of_r_list = [0] * u
    for t, residue in enumerate(r):
        t_of_r_list[residue] = t
    t_of_r = tuple(t_of_r_list)
    H = tuple(bridge.L[t_of_r[residue]] for residue in range(u))
    M = max(H)
    d = tuple(2 ** (M - height) for height in H)
    V_L = tuple(reversed(d))
    Q_values = [-value for value in V_L]
    Q_values[0] += 2 * V_L[-1]
    for degree in range(1, u):
        Q_values[degree] += V_L[degree - 1]
    Q_L = tuple(Q_values)
    K = 1 + sum(H[residue] != H[residue - 1] for residue in range(1, u))
    boundary_support_degrees = tuple(degree for degree, value in enumerate(Q_L) if value)
    if len(boundary_support_degrees) != K:
        raise ArithmeticError("boundary support does not equal K(L)")
    if sum(Q_L) != 2**M:
        raise ArithmeticError("Q_L(1) does not equal 2^M")
    e = tuple(u - 1 - residue for residue in r)
    q = tuple(Q_L[degree] for degree in e)
    boundary_support_phases = tuple(t for t, value in enumerate(q) if value)
    return _ProfileCoordinates(
        j=j,
        r=r,
        t_of_r=t_of_r,
        H=H,
        M=M,
        d=d,
        V_L=V_L,
        Q_L=Q_L,
        K=K,
        e=e,
        q=q,
        boundary_support_degrees=boundary_support_degrees,
        boundary_support_phases=boundary_support_phases,
        boundary_spacings=_cyclic_spacings(boundary_support_phases, u),
    )


def _arithmetic_coordinates(
    profile: _ProfileCoordinates,
    *,
    n: int,
    u: int,
    z: int,
    D: int,
) -> _ArithmeticCoordinates:
    W_n_u = v5_geometric_factor(u=u, z=z)
    psi = [0] * u
    psi[0] = -3
    psi[z] = 2
    if multiply_mod_xu_minus_2(psi, W_n_u) != (D,) + (0,) * (u - 1):
        raise ArithmeticError("v5 geometric-factor identity failed")
    Y_L_rational = _rational_quotient(profile.V_L, W_n_u=W_n_u, D=D)
    C_L_rational = _rational_quotient(profile.Q_L, W_n_u=W_n_u, D=D)
    N_L = sum(2 ** profile.j[t] * 3 ** (u - 1 - t) for t in range(u))
    bezout_s = pow(u, -1, n)
    bezout_k = (bezout_s * u - 1) // n
    xi = (pow(2, bezout_s, D) * pow(3, -bezout_k, D)) % D
    if pow(xi, u, D) != 2 % D or pow(xi, n, D) != 3 % D:
        raise ArithmeticError("distinguished modular unit identity failed")
    V_at_xi = _evaluate_mod(profile.V_L, xi, D)
    Q_at_xi = _evaluate_mod(profile.Q_L, xi, D)
    integrally_realizable = N_L % D == 0
    quotients_integral = all(value.denominator == 1 for value in (*Y_L_rational, *C_L_rational))
    if integrally_realizable != quotients_integral:
        raise ArithmeticError("v5 divisibility and quotient-integrality criteria disagree")
    return _ArithmeticCoordinates(
        W_n_u=W_n_u,
        Y_L_rational=Y_L_rational,
        C_L_rational=C_L_rational,
        N_L=N_L,
        xi=xi,
        V_at_xi=V_at_xi,
        Q_at_xi=Q_at_xi,
        integrally_realizable=integrally_realizable,
    )


def build_v5_boundary_state(word: Sequence[int] | str) -> V5BoundaryState:
    """Follow a cyclic binary word through the exact manuscript-v5 coordinates."""
    input_word = _validated_word(word)
    n, u, z, D = _v5_scope(input_word)
    A = tuple((t * z) // u for t in range(u + 1))
    a = tuple(A[t + 1] - A[t] for t in range(u))
    bridge = _bridge_coordinates(input_word, A=A, a=a)
    profile = _profile_coordinates(bridge, A=A, u=u, z=z)
    arithmetic = _arithmetic_coordinates(profile, n=n, u=u, z=z, D=D)

    return V5BoundaryState(
        input_word=input_word,
        w=bridge.w,
        canonical_root=bridge.canonical_root,
        root_checks=bridge.root_checks,
        n=n,
        u=u,
        z=z,
        D=D,
        gamma=bridge.gamma,
        P=bridge.P,
        A=A,
        a=a,
        L=bridge.L,
        j=profile.j,
        r=profile.r,
        t_of_r=profile.t_of_r,
        H=profile.H,
        M=profile.M,
        d=profile.d,
        V_L=profile.V_L,
        Q_L=profile.Q_L,
        K=profile.K,
        e=profile.e,
        q=profile.q,
        boundary_support_degrees=profile.boundary_support_degrees,
        boundary_support_phases=profile.boundary_support_phases,
        boundary_spacings=profile.boundary_spacings,
        W_n_u=arithmetic.W_n_u,
        Y_L_rational=arithmetic.Y_L_rational,
        C_L_rational=arithmetic.C_L_rational,
        N_L=arithmetic.N_L,
        xi=arithmetic.xi,
        V_at_xi=arithmetic.V_at_xi,
        Q_at_xi=arithmetic.Q_at_xi,
        integrally_realizable=arithmetic.integrally_realizable,
    )


def v5_phase_rows(state: V5BoundaryState) -> tuple[dict[str, int], ...]:
    """Return exact per-phase rows for notebook tables and linked plots."""
    return tuple(
        {
            "t": t,
            "j_t": state.j[t],
            "gamma_t": state.gamma[t],
            "A_t": state.A[t],
            "a_t": state.a[t],
            "L_t": state.L[t],
            "r_t": state.r[t],
            "e_t": state.e[t],
            "H_r_t": state.H[state.r[t]],
            "d_r_t": state.d[state.r[t]],
            "q_t": state.q[t],
        }
        for t in range(state.u)
    )


def v5_restriction_rows(state: V5BoundaryState) -> tuple[dict[str, object], ...]:
    """Return a compact hypothesis-aware table of v5 identities and restrictions."""
    support_identity = len(state.boundary_support_degrees) == state.K
    endpoint_identity = sum(state.Q_L) == 2**state.M
    boundary_l1 = sum(abs(value) for value in state.Q_L)
    nonzero = any(state.L)
    height_bound = state.M <= state.K - 2 if nonzero else None
    mass_ceiling = (state.K + 1) * 2**state.M - state.K
    mass_bound = boundary_l1 <= mass_ceiling if nonzero else None
    rows: list[dict[str, object]] = [
        {
            "statement": "# supp Q_L = K(L)",
            "scope": "every canonical bridge",
            "value": f"{len(state.boundary_support_degrees)} = {state.K}",
            "status": "pass" if support_identity else "fail",
        },
        {
            "statement": "Q_L(1) = 2^M",
            "scope": "every canonical bridge",
            "value": f"{sum(state.Q_L)} = {2**state.M}",
            "status": "pass" if endpoint_identity else "fail",
        },
        {
            "statement": "M <= K(L) - 2",
            "scope": "nonzero canonical bridge",
            "value": f"{state.M} <= {state.K - 2}" if nonzero else "L = 0",
            "status": "pass" if height_bound else "not applicable" if height_bound is None else "fail",
        },
        {
            "statement": "||Q_L||_1 <= (K+1)2^M - K",
            "scope": "nonzero canonical bridge",
            "value": f"{boundary_l1} <= {mass_ceiling}" if nonzero else "L = 0",
            "status": "pass" if mass_bound else "not applicable" if mass_bound is None else "fail",
        },
        {
            "statement": "D divides N(L)",
            "scope": "integral realizability",
            "value": f"{state.N_L} mod {state.D} = {state.N_L % state.D}",
            "status": "pass" if state.integrally_realizable else "fail",
        },
    ]
    if state.integrally_realizable:
        left = 3 ** (math.ceil(state.u / state.K) - 1)
        middle = Fraction(2 ** (state.n + 1) * boundary_l1, 3 * state.D)
        rows.append(
            {
                "statement": "finite plateau inequality (left side)",
                "scope": "integrally realizable canonical bridge",
                "value": f"{left} < {middle}",
                "status": "pass" if left < middle else "fail",
            }
        )
    else:
        rows.append(
            {
                "statement": "finite plateau inequality",
                "scope": "integrally realizable canonical bridge",
                "value": "hypothesis inactive because D does not divide N(L)",
                "status": "not applicable",
            }
        )
    return tuple(rows)


def polynomial_text(coefficients: Sequence[int | Fraction], variable: str = "X") -> str:
    """Format an ascending coefficient vector as a compact polynomial."""
    terms: list[tuple[str, str]] = []
    for degree in range(len(coefficients) - 1, -1, -1):
        coefficient = coefficients[degree]
        if coefficient == 0:
            continue
        sign = "-" if coefficient < 0 else "+"
        magnitude = abs(coefficient)
        if degree == 0:
            body = str(magnitude)
        else:
            coefficient_text = "" if magnitude == 1 else str(magnitude)
            power_text = variable if degree == 1 else f"{variable}^{degree}"
            body = f"{coefficient_text}{power_text}"
        terms.append((sign, body))
    if not terms:
        return "0"
    first_sign, first_body = terms[0]
    text = f"-{first_body}" if first_sign == "-" else first_body
    for sign, body in terms[1:]:
        text += f" {sign} {body}"
    return text
