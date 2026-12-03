"""Three fixed exact arithmetic-derivative controls for ZIRCON3 wave 2.

There are two complete native observations and one scalar Pasten control.
No search, enumeration of lattice vectors, factorization, or model call occurs.
The explicit primitive kernels and norm bounds have algebraic certificates.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import signal
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any


EVALUATOR_SHA256 = "944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae"
MAX_SECONDS = 15
MAX_OUTPUT_BYTES = 128 * 1024
REPO = Path(__file__).resolve().parents[7]
OWN = Path(__file__).resolve().parent
EVALUATOR = (
    REPO
    / "docs/research/integer-admissibility/coordination/rounds/lr02"
    / "2026-11-26-lr02-CPR1-01-files/evaluate.py"
)
REQUEST_19 = {
    "seed": "19",
    "offset": 0,
    "length": 5,
    "expected_row": [5, 3],
    "provenance": {
        "generator": "one fixed hand-derived complete native path",
        "phase": "original observed entrance nineteen",
        "reason": "Distinguish ordinary path compatibility, shifted reset compatibility, and eligible boundary arithmetic derivatives.",
        "prior_coverage": "Elementary exact replay; local falsifier only, outside the asymptotic long-middle and radical-deficit conjunction.",
        "contrast": "Boundary-only short weights, absent boundary-supported shifted-path weights, and internal ordinary weights with zero boundary Wronskian.",
        "fixture_id": "native-19-to-17-boundary-10-minus-9",
    },
}
REQUEST_29 = {
    "seed": "29",
    "offset": 0,
    "length": 10,
    "expected_row": [10, 5],
    "provenance": {
        "generator": "one fixed hand-derived complete native path",
        "phase": "original observed entrance twenty-nine",
        "reason": "Check an actual middle with odd sources whose shifted-reset equations and primitive boundary additivity have no nonzero common solution.",
        "prior_coverage": "Elementary exact replay; finite critical-dominance control, outside the asymptotic long-middle/radical-deficit conjunction.",
        "contrast": "Nondegenerate boundary weights of norm one exist, while imposing all actual shifted reset equations kills every boundary-eligible vector even with internal primes.",
        "fixture_id": "native-29-to-8-boundary-10-minus-3",
    },
}

# Supplied exact factorizations for the fixed inputs, not computed factors.
FACTORS: dict[int, dict[int, int]] = {
    1: {},
    2: {2: 1},
    3: {3: 1},
    5: {5: 1},
    6: {2: 1, 3: 1},
    7: {7: 1},
    9: {3: 2},
    10: {2: 1, 5: 1},
    11: {11: 1},
    12: {2: 2, 3: 1},
    14: {2: 1, 7: 1},
    17: {17: 1},
    18: {2: 1, 3: 2},
    19: {19: 1},
    20: {2: 2, 5: 1},
    21: {3: 1, 7: 1},
    22: {2: 1, 11: 1},
    23: {23: 1},
    24: {2: 3, 3: 1},
    27: {3: 3},
    28: {2: 2, 7: 1},
    29: {29: 1},
    30: {2: 1, 3: 1, 5: 1},
    33: {3: 1, 11: 1},
    34: {2: 1, 17: 1},
    44: {2: 2, 11: 1},
    45: {3: 2, 5: 1},
    46: {2: 1, 23: 1},
    57: {3: 1, 19: 1},
    58: {2: 1, 29: 1},
    87: {3: 1, 29: 1},
    88: {2: 3, 11: 1},
    108: {2: 2, 3: 3},
    109: {109: 1},
}
SUPPLIED_PRIMES = {2, 3, 5, 7, 11, 17, 19, 23, 29, 109}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def ratio(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def read_ratio(value: dict[str, str]) -> Fraction:
    return Fraction(int(value["numerator"]), int(value["denominator"]))


def derivative_row(number: int, primes: list[int]) -> list[int]:
    factors = FACTORS[number]
    return [number // p * factors[p] if p in factors else 0 for p in primes]


def subtract(left: list[int], right: list[int]) -> list[int]:
    require(len(left) == len(right), "Mismatched row lengths.")
    return [a - b for a, b in zip(left, right)]


def dot(row: list[int], vector: list[int]) -> int:
    require(len(row) == len(vector), "Mismatched vector length.")
    return sum(a * b for a, b in zip(row, vector))


def supnorm(vector: list[int]) -> int:
    return max(map(abs, vector), default=0)


def determinant3(rows: list[list[int]]) -> int:
    a, b, c = rows
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def determinant(rows: list[list[int]]) -> int:
    """Exact elimination on the single fixed matrix, not vector enumeration."""
    size = len(rows)
    require(all(len(row) == size for row in rows), "Nonsquare fixed matrix.")
    matrix = [[Fraction(value) for value in row] for row in rows]
    result = Fraction(1)
    for column in range(size):
        pivot = next((i for i in range(column, size) if matrix[i][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            result = -result
        value = matrix[column][column]
        result *= value
        for i in range(column + 1, size):
            multiplier = matrix[i][column] / value
            for j in range(column, size):
                matrix[i][j] -= multiplier * matrix[column][j]
    require(result.denominator == 1, "Nonintegral integer-matrix determinant.")
    return result.numerator


def validate_supplied_factors() -> None:
    for number, factors in FACTORS.items():
        require(set(factors) <= SUPPLIED_PRIMES, "Unexpected supplied factor.")
        require(all(type(e) is int and e > 0 for e in factors.values()), "Bad exponent.")
        require(math.prod(p**e for p, e in factors.items()) == number, "Wrong fixed factorization.")


def load_evaluator() -> Any:
    digest = hashlib.sha256(EVALUATOR.read_bytes()).hexdigest()
    require(digest == EVALUATOR_SHA256, "Frozen evaluator hash mismatch; abort before evaluation.")
    spec = importlib.util.spec_from_file_location("lr02_frozen_derivative_fixture", EVALUATOR)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load the fixed evaluator.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(module.VERSION == "lr02-v1", "Unexpected evaluator schema.")
    return module


def native19_certificate(record: dict[str, Any]) -> dict[str, Any]:
    require(record["schema"] == "lr02-v1", "Wrong witness schema.")
    require(record["evaluator_sha256"] == EVALUATOR_SHA256, "Wrong witness evaluator.")
    actual = record["observed_or_lifted"] or record["least"]
    states = list(map(int, actual["states"]))
    require(states == [19, 29, 44, 22, 11, 17], "Wrong complete native path.")
    require(actual["word"] == "11001", "Wrong chronological word.")
    require(int(actual["start"]) == 19 and int(actual["lift"]) == 0, "Observation replaced.")
    require(actual["least_positive_address"] == "19", "Wrong least address.")
    require(actual["survives_above_two"] and len(set(states)) == 6, "Wrong native guards.")
    require(read_ratio(actual["theta"]) == Fraction(27, 32), "Wrong row slope.")
    require(actual["rho"] == "31" and actual["determinant"] == "5", "Wrong affine data.")
    require(read_ratio(actual["root_share"]) == Fraction(31, 95), "Wrong raw root share.")
    require(read_ratio(actual["root_relative_error"]) == Fraction(64, 95), "Wrong relative gap.")
    correction = read_ratio(actual["correction_product"])
    require(correction == Fraction(544, 513), "Wrong first correction product.")
    require(Fraction(34, 33) ** 3 > correction, "First fixture is not critically dominated.")
    require(states[2:5] == [44, 22, 11], "The middle was replaced.")
    shifted = [x + 1 for x in states]
    require(shifted == [20, 30, 45, 23, 12, 18], "Wrong shifted states.")

    # These are the actual boundary definitions, including the first odd minimum.
    J, k, r, h, L, A, B, e, G = 2, 2, 1, 1, 1, 5, 3, 1, 1
    require(states[0] + 1 == 2**J * A and states[4] + 1 == 2**k * B, "Wrong boundary cofactors.")
    require(states[-1] + 1 == 3**r * 2**h * B, "Wrong final odd run.")
    require(states[0] - states[-1] == 2**h * e, "Wrong actual miss.")
    require(L == J - h and h == k - r, "Wrong extracted exponents.")
    require(math.gcd(2**L * A, 3**r * B) == G, "Wrong full cofactor gcd.")
    P, Q, E = 2**L * A // G, 3**r * B // G, e // G
    require((P, Q, E) == (10, 9, 1) and P - Q == E, "Wrong primitive triple.")
    require(math.gcd(P, Q) == math.gcd(P, E) == math.gcd(Q, E) == 1, "Not primitive.")
    boundary_primes = [2, 3, 5]
    boundary_row = subtract(subtract(derivative_row(P, boundary_primes), derivative_row(Q, boundary_primes)), derivative_row(E, boundary_primes))
    require(boundary_row == [5, -6, 2], "Wrong boundary additivity row.")
    wronskian_row = [Q * b - E * a for a, b in zip(derivative_row(Q, boundary_primes), derivative_row(E, boundary_primes))]
    require(wronskian_row == [0, -6, 0], "Wrong Wronskian row for 9+1=10.")
    short_boundary = [2, 1, -2]
    require(dot(boundary_row, short_boundary) == 0, "Short vector is not additive.")
    require(dot(wronskian_row, short_boundary) == -6, "Short vector is degenerate.")
    require(supnorm(short_boundary) == 2, "Wrong short norm.")
    # Positive defects use d(s+1)-d(s), with absent internal weights set to zero.
    cheap_full = short_boundary + [0]
    cheap_defects = [
        dot(subtract(derivative_row(46, [2, 3, 5, 23]), derivative_row(45, [2, 3, 5, 23])), cheap_full),
        dot(subtract(derivative_row(24, [2, 3, 5, 23]), derivative_row(23, [2, 3, 5, 23])), cheap_full),
    ]
    require(cheap_defects == [34, 80], "Wrong cheap-boundary reset defects.")
    normalized_defect_sum = Fraction(cheap_defects[0], 46) + Fraction(cheap_defects[1], 24)
    require(normalized_defect_sum == Fraction(281, 69), "Wrong normalized defect sum.")
    # Completeness certificate for the boundary kernel: a=2s, c=3b-5s.
    boundary_basis = [[2, 0, -5], [0, 1, 3]]
    require(all(dot(boundary_row, v) == 0 for v in boundary_basis), "Wrong boundary basis.")

    shifted_primes = [2, 3, 5, 23]
    shifted_rows = [
        subtract(derivative_row(45, shifted_primes), derivative_row(46, shifted_primes)),
        subtract(derivative_row(23, shifted_primes), derivative_row(24, shifted_primes)),
        boundary_row + [0],
    ]
    require(shifted_rows == [[-23, 30, 9, -2], [-36, -8, 0, 1], [5, -6, 2, 0]], "Wrong shifted reset matrix.")
    shifted_kernel = [82, 235, 500, 4832]
    require(all(dot(row, shifted_kernel) == 0 for row in shifted_rows), "Wrong shifted kernel.")
    require(math.gcd(*shifted_kernel) == 1, "Shifted kernel is not primitive.")
    minor = determinant3([row[:3] for row in shifted_rows])
    require(minor == 4832, "Shifted rank certificate failed.")
    restricted = shifted_kernel[:3]
    require(dot(boundary_row, restricted) == 0 and dot(wronskian_row, restricted) == -1410, "Restriction lost boundary eligibility.")
    require(supnorm(shifted_kernel) == 4832 and supnorm(restricted) == 500, "Wrong shifted norm.")
    require(any(dot(row[:3], restricted) != 0 for row in shifted_rows[:2]), "Restriction unexpectedly preserves reset compatibility.")

    ordinary_primes = [2, 3, 5, 11, 17, 19, 29]
    ordinary_rows = [
        subtract(derivative_row(57, ordinary_primes), derivative_row(58, ordinary_primes)),
        subtract(derivative_row(87, ordinary_primes), derivative_row(88, ordinary_primes)),
        subtract(derivative_row(33, ordinary_primes), derivative_row(34, ordinary_primes)),
    ]
    require(ordinary_rows == [[-29, 19, 0, 0, 0, 3, -2], [-132, 29, 0, -8, 0, 0, 3], [-17, 11, 0, 3, -2, 0, 0]], "Wrong ordinary step matrix.")
    ordinary_internal = [0, 0, 0, 18, 27, 32, 48]
    require(all(dot(row, ordinary_internal) == 0 for row in ordinary_rows), "Internal vector fails ordinary compatibility.")
    require(supnorm(ordinary_internal) == 48, "Wrong internal-vector norm.")
    require(ordinary_internal[:3] == [0, 0, 0], "Internal vector is not boundary-zero.")
    state_derivatives = [dot(derivative_row(value, ordinary_primes), ordinary_internal) for value in states]
    require(state_derivatives == [32, 48, 72, 36, 18, 27], "Wrong ordinary derivatives.")
    shifted_start_derivative = dot(derivative_row(20, ordinary_primes), ordinary_internal)
    shifted_end_derivative = dot(derivative_row(18, ordinary_primes), ordinary_internal)
    require(shifted_start_derivative == shifted_end_derivative == 0, "Unexpected shifted endpoint derivatives.")

    return {
        "scope": "Fixed complete native falsifier; middle has no odd sources and is not the asymptotic critical-middle/radical-deficit conjunction.",
        "native_word": actual["word"],
        "actual_states": states,
        "least_address": 19,
        "actual_lift": 0,
        "survives_above_two": True,
        "all_observed_states_distinct": True,
        "theta": ratio(Fraction(27, 32)),
        "root_share": ratio(Fraction(31, 95)),
        "relative_gap": ratio(Fraction(64, 95)),
        "correction_product": ratio(correction),
        "minimum_odd_source": 11,
        "critical_dominance_certificate": {"minimum_factor_cubed": ratio(Fraction(34, 33) ** 3), "strictly_greater_than_full_correction": True},
        "shifted_states": shifted,
        "middle": {"word": "00", "actual_states": [44, 22, 11], "shifted_states": [45, 23, 12]},
        "boundary": {"J": J, "k": k, "r": r, "h": h, "L": L, "A": A, "B": B, "e": e, "G": G, "P": P, "Q": Q, "E": E, "M": 10},
        "boundary_lattice": {
            "prime_order": boundary_primes,
            "additivity_row": boundary_row,
            "wronskian_row_for_Q_E": wronskian_row,
            "integer_kernel_basis": boundary_basis,
            "short_nondegenerate_vector": short_boundary,
            "wronskian": -6,
            "minimum_nondegenerate_supnorm": 2,
            "minimality_certificate": "5a-6b+2c=0 forces a even. At norm<=1, a=0, then c=3b forces b=c=0. The displayed norm-two vector is nondegenerate.",
            "positive_shifted_reset_defects": cheap_defects,
            "defect_normalizing_denominators": [46, 24],
            "normalized_defect_sum": ratio(normalized_defect_sum),
        },
        "shifted_path_and_boundary": {
            "prime_order": shifted_primes,
            "matrix": shifted_rows,
            "nonzero_3x3_minor": minor,
            "primitive_integer_kernel_generator": shifted_kernel,
            "full_minimum_nondegenerate_supnorm": 4832,
            "restricted_boundary_generator": restricted,
            "restricted_boundary_minimum_supnorm": 500,
            "wronskian": -1410,
            "boundary_supported_compatible_kernel": "zero",
            "certificate": "Rank three follows from the minor; the primitive kernel generator spans all integer solutions. Its last coordinate is 4832, so setting the internal prime weight to zero kills the entire kernel. Restriction after extension preserves the boundary row and W but not the reset equations.",
        },
        "ordinary_internal_control": {
            "prime_order": ordinary_primes,
            "odd_step_additivity_matrix": ordinary_rows,
            "nonzero_internal_vector": ordinary_internal,
            "norm": 48,
            "boundary_restriction": [0, 0, 0],
            "boundary_wronskian": 0,
            "state_derivatives": state_derivatives,
            "shifted_start_derivative": shifted_start_derivative,
            "shifted_end_derivative": shifted_end_derivative,
            "translation_additivity_fails": True,
        },
    }


def native29_certificate(record: dict[str, Any]) -> dict[str, Any]:
    require(record["schema"] == "lr02-v1" and record["evaluator_sha256"] == EVALUATOR_SHA256, "Wrong second witness provenance.")
    actual = record["observed_or_lifted"] or record["least"]
    states = list(map(int, actual["states"]))
    expected = [29, 44, 22, 11, 17, 26, 13, 20, 10, 5, 8]
    require(states == expected and actual["word"] == "1001101001", "Wrong second native path.")
    require(actual["least_positive_address"] == actual["start"] == "29" and actual["lift"] == "0", "Second actual observation was replaced.")
    require(actual["survives_above_two"] and len(set(states)) == 11, "Second fixture fails native guards.")
    require(read_ratio(actual["theta"]) == Fraction(243, 1024), "Wrong second row slope.")
    require(actual["rho"] == "1145" and actual["determinant"] == "781", "Wrong second affine data.")
    require(read_ratio(actual["root_share"]) == Fraction(1145, 22649), "Wrong second root share.")
    correction = read_ratio(actual["correction_product"])
    require(correction == Fraction(8192, 7047), "Wrong second correction product.")
    require(Fraction(16, 15) ** 3 > correction, "Second fixture is not critically dominated.")
    shifted = [value + 1 for value in states]
    require(shifted == [30, 45, 23, 12, 18, 27, 14, 21, 11, 6, 9], "Wrong second shifted states.")
    require(actual["word"][1:9] == "00110100", "Wrong second actual middle.")
    require([states[i] for i in actual["odd_source_positions"]] == [29, 11, 17, 13, 5], "Wrong odd sources or minimum.")
    J, k, r, h, L, A, B, e = 1, 1, 1, 0, 1, 15, 3, 21
    require(states[0] + 1 == 2**J * A and states[9] + 1 == 2**k * B, "Wrong second boundary cofactors.")
    require(states[-1] + 1 == 3**r * 2**h * B and states[0] - states[-1] == 2**h * e, "Wrong second boundary join.")
    G = math.gcd(2**L * A, 3**r * B)
    P, Q, E = 2**L * A // G, 3**r * B // G, e // G
    require((G, P, Q, E) == (3, 10, 3, 7) and P - Q == E, "Wrong second primitive triple.")
    primes = [2, 3, 5, 7, 11, 23]
    resets = [(45, 46), (23, 24), (27, 28), (21, 22), (11, 12)]
    path_rows = [subtract(derivative_row(left, primes), derivative_row(right, primes)) for left, right in resets]
    expected_rows = [
        [-23, 30, 9, 0, 0, -2],
        [-36, -8, 0, 0, 0, 1],
        [-28, 27, 0, -4, 0, 0],
        [-11, 7, 0, 3, -2, 0],
        [-12, -4, 0, 0, 1, 0],
    ]
    require(path_rows == expected_rows, "Wrong second shifted reset rows.")
    boundary_row = subtract(subtract(derivative_row(P, primes), derivative_row(Q, primes)), derivative_row(E, primes))
    require(boundary_row == [5, -1, 2, -1, 0, 0], "Wrong second boundary row.")
    primitive_kernel = [33, 96, 199, 417, 780, 1956]
    require(all(dot(row, primitive_kernel) == 0 for row in path_rows), "Wrong second path kernel.")
    require(math.gcd(*primitive_kernel) == 1, "Second path kernel is not primitive.")
    path_minor = determinant([row[:5] for row in path_rows])
    require(path_minor == -41076, "Wrong second rank-five minor.")
    boundary_residue = dot(boundary_row, primitive_kernel)
    require(boundary_residue == 50, "Wrong second boundary residue.")
    full_determinant = determinant(path_rows + [boundary_row])
    require(full_determinant == -1050, "The combined shifted/boundary system is not full rank.")
    boundary_short = [0, 1, 0, -1, 0, 0]
    wronskian_row = [Q * b - E * a for a, b in zip(derivative_row(Q, primes), derivative_row(E, primes))]
    require(wronskian_row == [0, -7, 0, 3, 0, 0], "Wrong second Wronskian row.")
    require(dot(boundary_row, boundary_short) == 0 and dot(wronskian_row, boundary_short) == -10, "Wrong second short boundary vector.")
    require(supnorm(boundary_short) == 1, "Wrong second short norm.")
    return {
        "scope": "Fixed complete native critical-dominance control with three middle odd sources; no asymptotic radical-deficit or retained-family claim.",
        "native_word": actual["word"],
        "actual_states": states,
        "least_address": 29,
        "actual_lift": 0,
        "survives_above_two": True,
        "all_observed_states_distinct": True,
        "theta": actual["theta"],
        "root_share": actual["root_share"],
        "relative_gap": actual["root_relative_error"],
        "correction_product": ratio(correction),
        "minimum_odd_source": 5,
        "critical_dominance_certificate": {"minimum_factor_cubed": ratio(Fraction(16, 15) ** 3), "strictly_greater_than_full_correction": True},
        "shifted_states": shifted,
        "middle": {"word": "00110100", "actual_states": states[1:10], "odd_sources": [11, 17, 13]},
        "boundary": {"J": J, "k": k, "r": r, "h": h, "L": L, "A": A, "B": B, "e": e, "G": G, "P": P, "Q": Q, "E": E, "M": 10},
        "prime_order": primes,
        "shifted_reset_matrix": path_rows,
        "primitive_integer_path_kernel": primitive_kernel,
        "nonzero_5x5_minor": path_minor,
        "boundary_additivity_row": boundary_row,
        "boundary_row_on_path_kernel": boundary_residue,
        "combined_matrix_determinant": full_determinant,
        "combined_kernel": "zero",
        "boundary_only_short_vector": boundary_short,
        "boundary_only_minimum_nondegenerate_norm": 1,
        "boundary_only_wronskian": -10,
        "certificate": "The path matrix has rank five and the displayed primitive integer kernel. Boundary additivity is50t on this line, so the intersection is zero. The full determinant independently certifies this. Primes outside the displayed union affect neither reset equations nor boundary W, and cannot restore nondegeneracy.",
    }


def pasten_certificate() -> dict[str, Any]:
    primes = [2, 3, 109]
    row = subtract(derivative_row(108, primes), derivative_row(109, primes))
    wronskian = derivative_row(108, primes)
    require(row == [108, 108, -1] and wronskian == [108, 108, 0], "Wrong scalar control rows.")
    degenerate = [1, -1, 0]
    nondegenerate = [1, 0, 108]
    require(dot(row, degenerate) == dot(row, nondegenerate) == 0, "Scalar additivity failed.")
    require(dot(wronskian, degenerate) == 0, "Short scalar vector is not degenerate.")
    require(dot(wronskian, nondegenerate) == 108, "Long scalar vector is degenerate.")
    require(supnorm(degenerate) == 1 and supnorm(nondegenerate) == 108, "Wrong scalar norms.")
    return {
        "equation": "1+108=109",
        "prime_order": primes,
        "additivity_row": row,
        "wronskian_row": wronskian,
        "short_nonzero_degenerate_vector": degenerate,
        "short_nonzero_norm": 1,
        "minimum_nondegenerate_vector": nondegenerate,
        "minimum_nondegenerate_supnorm": 108,
        "minimality_certificate": "Additivity gives psi109=108(psi2+psi3)=W. A nonzero W is a nonzero integer multiple of108, so every eligible vector has norm>=108; the displayed vector attains it.",
        "scope": "Scalar source control, not a native Collatz witness or new discovery.",
    }


def main() -> int:
    paths = {
        "witness": OWN / "witnesses-01.jsonl",
        "certificates": OWN / "lattice-certificates.json",
        "verification": OWN / "verification.json",
    }
    if any(path.exists() for path in paths.values()):
        raise FileExistsError("Refusing to overwrite fixed-run evidence.")
    started = time.monotonic()
    budget = 0
    completed = 0
    native_requests = 0
    native_steps = 0
    native_cuts = 0
    status = "completed"
    failure = None

    def emit(path: Path, value: Any) -> None:
        nonlocal budget
        text = json.dumps(value, sort_keys=True) + "\n"
        size = len(text.encode("utf-8"))
        if budget + size > MAX_OUTPUT_BYTES:
            raise RuntimeError("Fixed output ceiling exceeded.")
        with path.open("x") as output:
            output.write(text)
            output.flush()
        budget += size

    def timeout(_signum: int, _frame: Any) -> None:
        raise TimeoutError("Registered 15-second ceiling reached.")

    old_handler = signal.signal(signal.SIGALRM, timeout)
    signal.setitimer(signal.ITIMER_REAL, MAX_SECONDS)
    try:
        validate_supplied_factors()
        evaluator = load_evaluator()
        native = {}
        with paths["witness"].open("x") as witness_output:
            for label, request, checker in (
                ("native19_length5", REQUEST_19, native19_certificate),
                ("native29_length10", REQUEST_29, native29_certificate),
            ):
                record = evaluator.evaluate_request(request)
                native_requests += 1
                native_steps += request["length"]
                native_cuts += request["length"] + 1
                text = json.dumps(record, sort_keys=True) + "\n"
                size = len(text.encode("utf-8"))
                if budget + size > MAX_OUTPUT_BYTES:
                    raise RuntimeError("Fixed output ceiling exceeded.")
                witness_output.write(text)
                witness_output.flush()
                budget += size
                native[label] = checker(record)
                completed += 1
                print(json.dumps({"fixed_case": label, "status": "verified", "actual_cuts": request["length"] + 1}), flush=True)
        scalar = pasten_certificate()
        completed += 1
        print(json.dumps({"fixed_case": "pasten_1_plus108", "status": "verified"}), flush=True)
        emit(paths["certificates"], {"native": native, "pasten_source_control": scalar})
    except Exception as error:
        status = "failed_or_capped"
        failure = f"{type(error).__name__}: {error}"[:1500]
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_handler)
    report = {
        "status": status,
        "completed_fixed_cases": completed,
        "registered_fixed_cases": 3,
        "native_evaluator_requests": native_requests,
        "native_observed_steps": native_steps,
        "native_observed_cuts": native_cuts,
        "search_or_vector_enumeration": False,
        "factorization": "Supplied fixed factorizations checked only by multiplication.",
        "limits": {"seconds": MAX_SECONDS, "artifact_bytes": MAX_OUTPUT_BYTES, "fixed_cases": 3, "native_requests": 2, "native_steps": 15, "native_cuts": 17},
        "elapsed_seconds": time.monotonic() - started,
        "artifact_bytes_before_report": budget,
        "evaluator_sha256": EVALUATOR_SHA256,
        "probe_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python_version": sys.version.split()[0],
        "failure": failure,
        "outputs": {name: path.name for name, path in paths.items()},
    }
    emit(paths["verification"], report)
    return 0 if status == "completed" and completed == 3 else 1


if __name__ == "__main__":
    raise SystemExit(main())
