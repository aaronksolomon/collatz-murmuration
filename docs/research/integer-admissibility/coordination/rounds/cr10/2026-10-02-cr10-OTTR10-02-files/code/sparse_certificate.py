#!/usr/bin/env python3
"""Exact fixed-domain validation of OTTR10 E1-SC/R0.

No search, random inputs, dependencies, network or central dispatch. Numerical
SC verdicts remain conditional on the actual branch; they are not A witnesses.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import resource
from typing import Any

MAX_CASES = 32
MAX_STEPS = 10_000
MAX_SYMBOLS = 512
MAX_N = 10_000
MAX_OPEN_N = 128
MAX_BITS = 100_000
MAX_OUTPUT_BYTES = 262_144


class LimitReached(RuntimeError):
    """A finite resource ceiling, never mathematical rejection."""


@dataclass
class Meter:
    cases: int = 0
    steps: int = 0
    symbols: int = 0

    def step(self, count: int = 1) -> None:
        self.steps += count
        if self.steps > MAX_STEPS:
            raise LimitReached("metered step cap")

    def symbol(self) -> None:
        self.symbols += 1
        self.step()
        if self.symbols > MAX_SYMBOLS:
            raise LimitReached("physical symbol cap")


M = Meter()


def integer(x: Any, name: str) -> int:
    M.step()
    if type(x) is not int:
        raise ValueError(f"{name} must be an ordinary integer, not bool or rational")
    return x


def row(n: int, u: int) -> tuple[int, int, int]:
    n, u = integer(n, "n"), integer(u, "u")
    if n > MAX_N or u > MAX_N:
        raise LimitReached("row length cap")
    if not (0 < u < n < 2 * u) or gcd(n, u) != 1:
        raise ValueError("require positive coprime loss-ladder row")
    # Bound all subsequent ninth-power parameters before evaluating them.
    if 9 * n + (6 * u + 5).bit_length() > MAX_BITS:
        raise LimitReached("integer bit-size cap")
    M.step(3)
    a, b = 3**u, 1 << n
    d = b - a
    if d <= 1:
        raise ValueError("require determinant D > 1")
    return a, b, d


def ceil_log_ratio(num: int, den: int) -> int:
    """Smallest nonnegative h such that den*2**h >= num; exact integers."""
    if num <= 0 or den <= 0:
        raise ValueError("positive ratio required")
    M.step(2)
    h = max(0, num.bit_length() - den.bit_length())
    if den << h < num:
        h += 1
    if not (den << h >= num and (h == 0 or den << (h - 1) < num)):
        raise AssertionError("dyadic ceiling certificate failed")
    return h


def strict_cap(num: int, den: int) -> int:
    """Largest integer strictly below num/den."""
    M.step()
    if num <= 0 or den <= 0:
        raise ValueError("positive strict upper bound required")
    return (num - 1) // den


def parameters(n: int, u: int, model: str = "SC_actual_branch", *,
               supplied_h: int | None = None, supplied_k: int | None = None,
               supplied_sigma: int | None = None) -> dict[str, Any]:
    if model != "SC_actual_branch":
        return {"verdict": "unlicensed_rule", "model": model,
                "reason": "G2/G3 do not supply an ordinary integer itinerary"}
    try:
        a, b, d = row(n, u)
    except LimitReached as exc:
        return {"verdict": "unknown_resource_limit", "reason": str(exc)}
    except ValueError as exc:
        return {"verdict": "invalid_input", "reason": str(exc)}
    z = n - u
    M.step(3)
    priors = {"actual_strip": u < 2*z and 3*z < 2*u,
              "criticality_floor": 243*d > 19*a,
              "packing": 5*b**9 < (5 + 6*u)*a**9}
    common: dict[str, Any] = {
        "n": n, "u": u, "z": z, "D": str(d), "A": str(a),
        "parameter_priors": priors, "realization": "not supplied",
        "omitted_witness_data": ["integer zero parent", "same-parent exact filters",
                                  "actual population and exposure", "full D-s floor",
                                  "beta and root/return labels"],
    }
    if not all(priors.values()):
        return common | {"verdict": "prior_rejected_parameters"}
    num, den = 2*u*b, 3*d
    h0 = ceil_log_ratio(num, den)
    k0 = (h0*u + n - 1) // n
    sigma0 = strict_cap(432*d + 16*a, 9*a)
    try:
        h = h0 if supplied_h is None else integer(supplied_h, "h")
        k = k0 if supplied_k is None else integer(supplied_k, "k")
        sigma = sigma0 if supplied_sigma is None else integer(supplied_sigma, "Sigma")
    except ValueError as exc:
        return common | {"verdict": "invalid_certificate", "reason": str(exc)}
    if not (1 <= h <= MAX_N and 1 <= k <= MAX_N):
        return common | {"verdict": "invalid_certificate", "reason": "h/k outside certificate domain"}
    M.step(3)
    if den << h < num:
        return common | {"verdict": "invalid_certificate", "reason": "understated envelope"}
    if k*n < h*u:
        return common | {"verdict": "invalid_certificate", "reason": "insufficient physical horizon"}
    if sigma != sigma0:
        return common | {"verdict": "invalid_certificate", "reason": "strict support rounding mismatch"}
    rhs = (2*k + 2)*sigma + 2*k
    return common | {"verdict": "conditional_sparse_rejection" if u > rhs else "bound_nonfiring",
                     "h": h, "k": k, "Sigma": sigma, "rhs": rhs, "u_minus_rhs": u-rhs,
                     "envelope_num": str(num), "envelope_den": str(den),
                     "proof_dependency": "LYNX10 SC/R0 + reviewed SC-L; OTTR S0/S1 delta review pending"}


def rho_from_positions(n: int, u: int, positions: list[int]) -> int:
    if len(positions) != u:
        raise ValueError("wrong number of one positions")
    M.step(u)
    return sum((1 << j) * 3**(u-1-t) for t, j in enumerate(positions))


def fixed_cylinder(n: int, u: int) -> int:
    """One deterministic lifted integer start for the mechanical word; no search."""
    _, b, d = row(n, u)
    positions = [t + t*(n-u)//u for t in range(u)]
    rho = rho_from_positions(n, u, positions)
    y0 = rho * pow(d, -1, b) % b
    endpoint = (3**u * y0 + rho) // b
    # A positive lift changes endpoint by an odd number each time; choose odd end.
    lift = 2 if endpoint % 2 else 1
    return y0 + lift*b


def replay_open(n: int, u: int, y: Any) -> dict[str, Any]:
    try:
        a, b, d = row(n, u)
        y = integer(y, "source")
        if y <= 0:
            raise ValueError("positive source required")
    except LimitReached as exc:
        return {"verdict": "unknown_resource_limit", "reason": str(exc)}
    except ValueError as exc:
        return {"verdict": "invalid_integer_witness", "reason": str(exc)}
    if n > MAX_OPEN_N:
        return {"verdict": "unknown_resource_limit", "reason": "open replay length cap"}
    if y.bit_length() > MAX_BITS // 2:
        return {"verdict": "unknown_resource_limit", "reason": "source bit cap"}
    states, bits = [y], []
    value = y
    for _ in range(n):
        M.symbol()
        bit = value & 1
        bits.append(bit)
        value = (3*value + 1)//2 if bit else value//2
        states.append(value)
    common: dict[str, Any] = {"n": n, "u": u, "source": str(y),
                              "start_bits": y.bit_length(), "terminal": str(value),
                              "word": "".join(map(str, bits)), "odd_count": sum(bits)}
    if sum(bits) != u:
        return common | {"verdict": "invalid_word_weight"}
    # No claim of legal O-witness status is made before all the later guards pass.
    if value <= 2 or not value & 1:
        return common | {"verdict": "outside_terminal_scope"}
    positions = [i for i, bit in enumerate(bits) if bit]
    rho = rho_from_positions(n, u, positions)
    heights = [t + t*(n-u)//u - positions[t] for t in range(u)] + [0]
    increments = [(t+1)*(n-u)//u - t*(n-u)//u for t in range(u)]
    M.step(u+1)
    if heights[0] != 0 or any(x < 0 for x in heights) or any(
            heights[t+1] > heights[t] + increments[t] for t in range(u)):
        return common | {"verdict": "outside_legal_carrier", "heights": heights}
    if b*value != a*y + rho:
        raise AssertionError("actual affine endpoint replay failed")
    v = max(d*y-rho, 0)
    num, den = 2*u*b + 6*v, 3*d
    h = max(1, ceil_log_ratio(num, den))
    k = (h*u + n-1)//n
    sigma = sum(x > 0 for x in heights[:-1])
    zero_states = [states[positions[t]] for t in range(u) if heights[t] == 0] + [value]
    M.step(len(zero_states))
    rhs = (2*k + 2)*sigma + 2*k
    okay = max(zero_states)*den < num and u <= rhs
    return common | {"verdict": "verified_open_nonfiring" if okay else "soundness_failure",
                     "heights": heights, "rho": str(rho), "V": str(v), "h": h, "k": k,
                     "sigma": sigma, "rhs": rhs, "zero_states": list(map(str, zero_states)),
                     "states": list(map(str, states)), "envelope_num": str(num), "envelope_den": str(den)}


def write_checkpoint(path: Path, records: list[dict[str, Any]], status: str) -> None:
    payload = {"schema": "OTTR10-E1-SC-R0-validation-v1", "status": status,
               "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "scope": "fixed parameter certificates and finite open prefixes, no A witness or cycle",
               "records": records, "cases": M.cases, "metered_steps": M.steps,
               "physical_symbols": M.symbols, "search_nodes": 0,
               "failures": sum(not r["passed"] for r in records)}
    encoded = (json.dumps(payload, sort_keys=True, indent=2) + "\n").encode()
    if len(encoded) > MAX_OUTPUT_BYTES:
        raise LimitReached("output size cap")
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_bytes(encoded)
    tmp.replace(path)


def validation(output: Path) -> None:
    records: list[dict[str, Any]] = []

    def case(name: str, result: dict[str, Any], expected: set[str]) -> None:
        M.cases += 1
        if M.cases > MAX_CASES:
            raise LimitReached("top-level case cap")
        records.append({"name": name, "passed": result["verdict"] in expected,
                        "expected": sorted(expected), "result": result})
        write_checkpoint(output, records, "in_progress")

    possible = {"conditional_sparse_rejection", "bound_nonfiring", "prior_rejected_parameters", "invalid_input"}
    fixed_rows = [(5, 3), (8, 5), (13, 8), (27, 17)]
    fixed_rows += [(int(3**u).bit_length(), u) for u in (4095, 4096, 4097, 4101)]
    for n, u in fixed_rows:
        case(f"parameters_{n}_{u}", parameters(n, u), possible)
    for model in ("G2", "G3"):
        case(f"unlicensed_{model}", parameters(13, 8, model), {"unlicensed_rule"})
    base = parameters(13, 8)
    for label, args in (("h", {"supplied_h": base["h"]-1}),
                        ("k", {"supplied_k": base["k"]-1}),
                        ("sigma", {"supplied_sigma": base["Sigma"]+1})):
        case("mutated_"+label, parameters(13, 8, **args), {"invalid_certificate"})
    for num, den, expected in ((9, 3, 2), (10, 3, 3), (1, 3, 0)):
        cap = strict_cap(num, den)
        case(f"strict_rounding_{num}_{den}",
             {"verdict": "rounding_pass" if cap == expected and cap*den < num <= (cap+1)*den else "rounding_fail",
              "num": num, "den": den, "cap": cap}, {"rounding_pass"})
    for n, u in ((5, 3), (13, 8)):
        case(f"lifted_mechanical_{n}_{u}", replay_open(n, u, fixed_cylinder(n, u)), {"verified_open_nonfiring"})
    case("terminal_one_27_prefix", replay_open(70, 41, 27), {"outside_terminal_scope"})
    case("even_terminal", replay_open(5, 3, 11), {"outside_terminal_scope"})
    case("rational_state_guard", replay_open(5, 3, Fraction(23, 5)), {"invalid_integer_witness"})
    case("bool_state_guard", replay_open(5, 3, True), {"invalid_integer_witness"})
    case("wrong_word_weight", replay_open(5, 3, 3), {"invalid_word_weight"})
    case("noncoprime_row", parameters(10, 6), {"invalid_input"})
    case("length_cap", parameters(MAX_N+1, 6309), {"unknown_resource_limit"})
    verdicts = {r["result"]["verdict"] for r in records}
    if not {"conditional_sparse_rejection", "bound_nonfiring", "prior_rejected_parameters"} <= verdicts:
        raise AssertionError("fixed controls did not exercise all intended numerical routes")
    write_checkpoint(output, records, "complete")
    print(json.dumps({"cases": M.cases, "steps": M.steps, "symbols": M.symbols,
                      "failures": sum(not r["passed"] for r in records), "search_nodes": 0}, sort_keys=True))
    if any(not r["passed"] for r in records):
        raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (20, 25))
    resource.setrlimit(resource.RLIMIT_AS, (256*1024*1024, 256*1024*1024))
    validation(args.output)


if __name__ == "__main__":
    main()
