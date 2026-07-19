#!/usr/bin/env python3
"""Classify the finite PLC-E1 switch-filled prime-power records.

For each existing switch witness, compute the two residue-field gcds, their
irreducible factor-degree profiles, the diagonal and singularity flags, twist
orders of off-diagonal factors, and the exact valuation excess beyond the
distinguished Knight depth.  Rows stream to CSV and checkpoints remain usable
if the run is interrupted.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from pathlib import Path

import sympy as sp

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.wall_unification import knight_unit  # noqa: E402

X = sp.symbols("x")

FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "cap_index",
    "a1",
    "b1",
    "a2",
    "b2",
    "prime",
    "exponent",
    "tame",
    "wild_reason",
    "direct_depth",
    "resultant_two_depth",
    "resultant_three_depth",
    "exact_resultant_two_valuation",
    "exact_resultant_three_valuation",
    "exact_off_two_valuation",
    "exact_off_three_valuation",
    "diagonal_flag",
    "diagonal_q_multiplicity",
    "q_singular",
    "q_singularity_degree",
    "g2_degree",
    "g3_degree",
    "shared_gcd_degree",
    "g2_factor_degrees",
    "g3_factor_degrees",
    "g2_off_factor_degrees",
    "g3_off_factor_degrees",
    "g2_off_twist_orders",
    "g3_off_twist_orders",
)


def valuation(value: int, prime: int) -> int:
    """Return the exact finite valuation of a nonzero integer."""
    if value == 0:
        raise ValueError("valuation of zero is not finite")
    depth = 0
    while value % prime == 0:
        value //= prime
        depth += 1
    return depth


def polynomial_from_terms(terms: list[list[int]], prime: int) -> sp.Poly:
    """Build the cap polynomial over ``F_prime`` from sparse terms."""
    expression = sum(coefficient * X**exponent for exponent, coefficient in terms)
    return sp.Poly(expression, X, modulus=prime)


def factor_degrees(poly: sp.Poly) -> tuple[int, ...]:
    """Return irreducible degrees with multiplicity in stable order."""
    if poly.degree() <= 0:
        return ()
    _, factors = sp.factor_list(poly)
    degrees: list[int] = []
    for factor, multiplicity in factors:
        degrees.extend([factor.degree()] * multiplicity)
    return tuple(sorted(degrees))


def _poly_pow_mod(base: sp.Poly, exponent: int, modulus: sp.Poly) -> sp.Poly:
    result = sp.Poly(1, X, modulus=modulus.get_modulus())
    power = base.rem(modulus)
    while exponent:
        if exponent & 1:
            result = (result * power).rem(modulus)
        power = (power * power).rem(modulus)
        exponent >>= 1
    return result


def multiplicative_order_mod_factor(
    factor: sp.Poly,
    *,
    gamma: int,
    torsor_order: int,
) -> int:
    """Return the order of ``X/gamma`` in the irreducible factor field."""
    prime = int(factor.get_modulus())
    scaled_x = sp.Poly(pow(gamma, -1, prime) * X, X, modulus=prime)
    for divisor in sp.divisors(torsor_order):
        if _poly_pow_mod(scaled_x, int(divisor), factor) == sp.Poly(1, X, modulus=prime):
            return int(divisor)
    raise ArithmeticError("twist order does not divide the declared torsor order")


def _off_profile(
    gcd_poly: sp.Poly,
    *,
    gamma: int,
    diagonal_flag: bool,
    torsor_order: int,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    prime = int(gcd_poly.get_modulus())
    off_poly = gcd_poly
    if diagonal_flag:
        quotient, remainder = sp.div(
            off_poly,
            sp.Poly(X - gamma, X, modulus=prime),
        )
        if not remainder.is_zero:
            raise ArithmeticError("declared diagonal factor does not divide gcd")
        off_poly = quotient
    if off_poly.degree() <= 0:
        return (), ()
    _, factors = sp.factor_list(off_poly)
    degrees: list[int] = []
    orders: list[int] = []
    for factor, multiplicity in factors:
        order = multiplicative_order_mod_factor(
            factor,
            gamma=gamma,
            torsor_order=torsor_order,
        )
        degrees.extend([factor.degree()] * multiplicity)
        orders.extend([order] * multiplicity)
    return tuple(sorted(degrees)), tuple(sorted(orders))


def _encoded(values: tuple[int, ...]) -> str:
    return ";".join(str(value) for value in values)


def classify_switch(witness: dict[str, object]) -> dict[str, object]:
    """Return the exact finite-field and valuation profile of one switch."""
    n = int(witness["n"])
    u = int(witness["u"])
    denominator = int(witness["denominator"])
    prime = int(witness["prime"])
    exponent = int(witness["exponent"])
    direct = int(witness["direct_depth"])
    if direct >= exponent:
        raise ValueError("switch witness must have non-full direct depth")
    q_poly = polynomial_from_terms(witness["terms"], prime)  # type: ignore[arg-type]
    f2 = sp.Poly(X**u - 2, X, modulus=prime)
    f3 = sp.Poly(X**n - 3, X, modulus=prime)
    g2 = sp.gcd(q_poly, f2).monic()
    g3 = sp.gcd(q_poly, f3).monic()
    gamma = knight_unit(n, u, denominator) % prime
    diagonal = int(q_poly.eval(gamma) % prime == 0)
    q_derivative_gcd = sp.gcd(q_poly, q_poly.diff()).monic()
    linear = sp.Poly(X - gamma, X, modulus=prime)
    diagonal_multiplicity = 0
    quotient = q_poly
    while quotient.degree() > 0:
        next_quotient, remainder = sp.div(quotient, linear)
        if not remainder.is_zero:
            break
        diagonal_multiplicity += 1
        quotient = next_quotient
    g2_off_degrees, g2_twists = _off_profile(
        g2,
        gamma=gamma,
        diagonal_flag=bool(diagonal),
        torsor_order=u,
    )
    g3_off_degrees, g3_twists = _off_profile(
        g3,
        gamma=gamma,
        diagonal_flag=bool(diagonal),
        torsor_order=n,
    )
    exact_two = valuation(int(witness["resultant_two"]), prime)
    exact_three = valuation(int(witness["resultant_three"]), prime)
    wild_reasons = []
    if u % prime == 0:
        wild_reasons.append("p_divides_u")
    if n % prime == 0:
        wild_reasons.append("p_divides_n")
    base_fields = (
        "n",
        "u",
        "z",
        "denominator",
        "cap_index",
        "a1",
        "b1",
        "a2",
        "b2",
        "prime",
        "exponent",
        "direct_depth",
        "resultant_two_depth",
        "resultant_three_depth",
    )
    record = {field: witness[field] for field in base_fields}
    record.update(
        {
            "tame": int(not wild_reasons),
            "wild_reason": ";".join(wild_reasons),
            "exact_resultant_two_valuation": exact_two,
            "exact_resultant_three_valuation": exact_three,
            "exact_off_two_valuation": exact_two - direct,
            "exact_off_three_valuation": exact_three - direct,
            "diagonal_flag": diagonal,
            "diagonal_q_multiplicity": diagonal_multiplicity,
            "q_singular": int(q_derivative_gcd.degree() > 0),
            "q_singularity_degree": max(0, q_derivative_gcd.degree()),
            "g2_degree": g2.degree(),
            "g3_degree": g3.degree(),
            "shared_gcd_degree": sp.gcd(g2, g3).degree(),
            "g2_factor_degrees": _encoded(factor_degrees(g2)),
            "g3_factor_degrees": _encoded(factor_degrees(g3)),
            "g2_off_factor_degrees": _encoded(g2_off_degrees),
            "g3_off_factor_degrees": _encoded(g3_off_degrees),
            "g2_off_twist_orders": _encoded(g2_twists),
            "g3_off_twist_orders": _encoded(g3_twists),
        }
    )
    return record


def _arguments(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _checkpoint(
    *,
    status: str,
    completed: int,
    counts: Counter[str],
    started: float,
    args: argparse.Namespace,
) -> None:
    payload = {
        "status": status,
        "completed": completed,
        "counts": dict(counts),
        "elapsed_seconds": time.monotonic() - started,
        "arguments": _arguments(args),
    }
    _write_json(args.progress, payload)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(
        "# Paired-Norm Switch-Profile Summary\n\n"
        f"Status: {status} exact finite classifier.\n\n"
        f"- completed switch records: `{completed}`\n"
        f"- classifier counts: `{json.dumps(dict(counts), sort_keys=True)}`\n"
        f"- source witnesses: `{args.switch_input}`\n"
        f"- profile rows: `{args.output}`\n"
        f"- progress: `{args.progress}`\n"
        f"- detached session: `{args.session_name}`\n"
        f"- launch script: `{args.launch_script}`\n"
        f"- stdout log: `{args.stdout_log}`\n"
        f"- stderr log: `{args.stderr_log}`\n"
        f"- arguments: `{json.dumps(_arguments(args), sort_keys=True)}`\n\n"
        "All polynomial gcds and factorizations are over the displayed "
        "prime field. Exact off-diagonal valuations subtract the direct "
        "Knight depth only because every source switch has direct depth "
        "strictly below its prime-power exponent. The result is confined to "
        "the source switch population.\n"
    )


def run(args: argparse.Namespace) -> None:
    """Stream exact profiles for the existing switch witnesses."""
    started = time.monotonic()
    completed = 0
    counts: Counter[str] = Counter()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with args.switch_input.open() as source, args.output.open("w", newline="") as output_handle:
            writer = csv.DictWriter(output_handle, fieldnames=FIELDS)
            writer.writeheader()
            output_handle.flush()
            _checkpoint(
                status="running",
                completed=completed,
                counts=counts,
                started=started,
                args=args,
            )
            for line in source:
                if not line.strip():
                    continue
                record = classify_switch(json.loads(line))
                writer.writerow(record)
                output_handle.flush()
                completed += 1
                counts["tame" if record["tame"] else "wild"] += 1
                counts["diagonal" if record["diagonal_flag"] else "off_diagonal"] += 1
                counts["q_singular" if record["q_singular"] else "q_squarefree"] += 1
                counts[f"shared_gcd_degree_{record['shared_gcd_degree']}"] += 1
                if completed % args.checkpoint_every == 0:
                    _checkpoint(
                        status="running",
                        completed=completed,
                        counts=counts,
                        started=started,
                        args=args,
                    )
                    print(
                        f"[progress] switches={completed} elapsed={time.monotonic() - started:.2f}s",
                        flush=True,
                    )
        _checkpoint(
            status="complete",
            completed=completed,
            counts=counts,
            started=started,
            args=args,
        )
        print(f"[complete] switches={completed}", flush=True)
    except BaseException:
        _checkpoint(
            status="failed",
            completed=completed,
            counts=counts,
            started=started,
            args=args,
        )
        raise


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--switch-input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=5)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--launch-script", type=Path, required=True)
    parser.add_argument("--stdout-log", type=Path, required=True)
    parser.add_argument("--stderr-log", type=Path, required=True)
    args = parser.parse_args()
    if args.checkpoint_every <= 0:
        parser.error("checkpoint-every must be positive")
    return args


if __name__ == "__main__":
    run(parse_args())
