"""Independent saved-witness verifier by /root/onyx4_witness_audit.

No producer code is imported. This program replays only the one saved witness,
reconstructs its affine numerator directly from odd positions, and checks the
exact SR04 population and quality inequalities using arbitrary-precision integers.
"""
from __future__ import annotations

from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path


def decimal_ratio(numerator: int, denominator: int) -> Decimal:
    return Decimal(numerator) / Decimal(denominator)


def verify() -> dict[str, object]:
    directory = Path(__file__).resolve().parent
    witness_path = directory / "witness.json"
    raw = witness_path.read_bytes()
    saved = json.loads(raw)
    entrance = 23 * (2**94) - 1
    steps, required_odds = 485, 306

    # Source parity is decided afresh from each actual integer state.
    states = [entrance]
    parities: list[int] = []
    for _ in range(steps):
        quotient, parity = divmod(states[-1], 2)
        parities.append(parity)
        states.append(3 * quotient + 2 if parity else quotient)

    word = "".join(map(str, parities))
    endpoint = states[-1]
    odd_positions = [j for j, parity in enumerate(parities) if parity == 1]
    actual_odds = len(odd_positions)
    rho = sum(
        3 ** (actual_odds - 1 - rank) * 2**position
        for rank, position in enumerate(odd_positions)
    )
    two_power, three_power = 2**steps, 3**required_odds
    determinant = two_power - three_power
    error = abs(endpoint - entrance)
    residue = (-pow(three_power, -1, two_power) * rho) % two_power
    first_below = next(j for j in range(1, steps + 1) if states[j] < entrance)
    quality_left, quality_right = error**10, entrance**9
    scale_left, scale_right = determinant**10 * entrance, 2**4850

    checks = {
        "source_parameterization": int(saved["start"]) == entrance,
        "exact_length": len(states) == 486 and len(word) == 485,
        "odd_source_count": actual_odds == required_odds,
        "all_486_states_above_two": all(state > 2 for state in states),
        "full_saved_state_agreement": states == list(map(int, saved["states"])),
        "full_saved_word_agreement": word == saved["word"],
        "saved_endpoint_agreement": endpoint == int(saved["end"]),
        "recorded_signature_agreement": saved["n"] == steps and saved["u"] == actual_odds,
        "nonzero_endpoint_miss": error > 0,
        "exact_quality_inequality": quality_left < quality_right,
        "exact_scale_inequality": scale_left < scale_right,
        "descending_endpoint": endpoint < entrance,
        "first_descent_agreement": first_below == saved["first_below"] == 479,
        "extrema_agreement": min(states) == int(saved["minimum"]) and max(states) == int(saved["maximum"]),
        "affine_identity": two_power * endpoint == three_power * entrance + rho,
        "native_cylinder_residue": residue == entrance and 0 < entrance < two_power,
        "prefix_closed_form": all(states[j] == 23 * 3**j * 2**(94-j) - 1 for j in range(95)),
        "maximal_initial_odd_run": parities[:94] == [1] * 94 and parities[94] == 0,
        "tail_length_and_count": len(parities[94:]) == 391 and sum(parities[94:]) == 212,
        "positive_affine_root": rho > 0 and determinant > 0,
        "root_below_entrance": rho < determinant * entrance,
        "row_error_upper_bound": error * two_power < determinant * entrance,
    }

    with localcontext() as context:
        context.prec = 100
        log_two = Decimal(2).ln()
        height = Decimal(entrance).ln() / log_two
        precision = (Decimal(entrance).ln() - Decimal(error).ln()) / log_two
        baseline = -(Decimal(determinant).ln() - Decimal(two_power).ln()) / log_two
        display = {
            "log2_entrance": str(height),
            "P_end": str(precision),
            "Q_end": str(precision / height),
            "P0": str(baseline),
            "P_end_minus_P0": str(precision - baseline),
            "log2_X0": str(10 * baseline),
            "error_over_entrance": str(decimal_ratio(error, entrance)),
            "x_power9_over_error_power10": str(decimal_ratio(quality_right, quality_left)),
            "scale_left_over_right": str(decimal_ratio(scale_left, scale_right)),
            "fixed_root": str(decimal_ratio(rho, determinant)),
            "fixed_root_over_entrance": str(decimal_ratio(rho, determinant * entrance)),
            "minimum_over_entrance": str(decimal_ratio(min(states), entrance)),
            "maximum_over_entrance": str(decimal_ratio(max(states), entrance)),
            "log2_peak": str(Decimal(max(states)).ln() / log_two),
            "log2_minimum": str(Decimal(min(states)).ln() / log_two),
        }

    result: dict[str, object] = {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "reviewer": "/root/onyx4_witness_audit",
        "review_date": "2026-11-18 America/Los_Angeles",
        "scope": "One saved actual native 485-step witness; no search or census",
        "witness_sha256": hashlib.sha256(raw).hexdigest(),
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "checks": checks,
        "exact": {
            "start": str(entrance),
            "end": str(endpoint),
            "error": str(error),
            "steps": steps,
            "odd_sources": actual_odds,
            "endpoint_parity": endpoint % 2,
            "first_descent": first_below,
            "minimum": str(min(states)),
            "minimum_at": states.index(min(states)),
            "maximum": str(max(states)),
            "maximum_at": states.index(max(states)),
            "state_after_94": str(states[94]),
            "rho": str(rho),
            "determinant": str(determinant),
            "native_residue": str(residue),
            "quality_left": str(quality_left),
            "quality_right": str(quality_right),
            "quality_positive_margin": str(quality_right - quality_left),
        },
        "display_only_decimal_100_digits": display,
        "dependencies": "Integer arithmetic and the stated shortcut-map definition only; no recovery certificate, basin, random model or external theorem",
        "consequence": "This witness refutes the SR04 assertion that the full 485/306 population contains no Q_end>1/10 member; it is not an exact cycle and is not first-descent-at-485",
    }
    (directory / "independent-verification.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    if not all(checks.values()):
        raise ValueError("Independent witness verification failed")
    return result


if __name__ == "__main__":
    receipt = verify()
    print(json.dumps(receipt, indent=2))
