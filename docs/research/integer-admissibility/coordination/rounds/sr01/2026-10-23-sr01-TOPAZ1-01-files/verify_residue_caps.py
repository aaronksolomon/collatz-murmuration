"""Independent arithmetic check of six preregistered T9 residue extrema.

Construct only the six analytically specified words by backward placement.
Compose their formal branch polynomials, never a trajectory, to recover their
fixed-root numerators. Check the 192 original scalar candidate bounds once.
No producer import, word search, extra exponent optimization, or file writes.
"""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import sys
import time
from typing import Any


HERE = Path(__file__).resolve().parent
N, U = 65, 41
D = (1 << N) - 3**U
CAPS = [N * t // U for t in range(U)]
RESIDUES = (1, 2, 4, 5, 7, 8)
LEAST_EXPONENTS = (2, 3, 2, 3, 4, 5)
EXPECTED_LOSSES = ((0, 0), (1, 62), (15, 59), (23, 59), (411, 56), (2341, 54))
EXPECTED_FLOORS = (867, 856, 846, 835, 796, 766)
FROZEN_SHA = {
    "residue_caps.py": "3febd72daf816f16ded9a9f3494097d44c392ec3bc15a569f297b7517375143d",
    "residue-caps.json": "baf47cdaebdcd5b78cc0484d129cd0406ddd12bc77edc295dc93d1f7412d9727",
    "joint-summary.json": "22ec7784637c50e179202a6b0f567b8cc8116116f10ac124ce81892350053f21",
}
MAX_SECONDS = 10


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def least_native_exponent(residue: int) -> int:
    """Check the integer predecessor congruence, not a supplied residue table."""
    for exponent in range(2, 8):
        candidate = (1 << exponent) * residue - 1
        if candidate % 3 == 0 and (candidate // 3) % 3 != 0:
            return exponent
    raise ValueError("missing least native exponent")


def maximizing_positions(residue: int, exponent: int) -> list[int]:
    """Backward placement with the two-term congruence, on one fixed class."""
    require(2 <= exponent <= 25, "fixed exponent feasibility")
    last = N - exponent
    before_last = min(CAPS[-2], last - 1)
    target = (D * residue) % 9

    def terminal_residue(position: int) -> int:
        return (pow(2, last, 9) + 3 * pow(2, position, 9)) % 9

    # The two possible penultimate parities exhaust the native residue choice.
    if terminal_residue(before_last) != target:
        before_last -= 1
    require(before_last >= U - 2, "fixed residue fiber feasibility")
    require(terminal_residue(before_last) == target, "terminal root congruence")
    require(before_last == min(CAPS[-2], last - 1)
            or terminal_residue(before_last + 1) != target,
            "greatest permissible penultimate position")
    positions = [0] * U
    positions[-1] = last
    positions[-2] = before_last
    for t in range(U - 3, -1, -1):
        positions[t] = min(CAPS[t], positions[t + 1] - 1)
    require(positions[0] == 0, "canonical root position")
    require(all(0 <= p <= CAPS[t] for t, p in enumerate(positions)), "canonical position caps")
    require(all(a < b for a, b in zip(positions, positions[1:])), "strict position order")
    return positions


def compose_word(positions: list[int]) -> tuple[int, int, int, int]:
    """Compose F(x)=(A*x+B)/Q under the prescribed formal T0/T1 branches.

    These are polynomial coefficients, not sampled orbit states. For T1,
    (A,B,Q) becomes (3*A,3*B+Q,2*Q); for T0 only Q doubles.
    """
    ones = set(positions)
    require(len(ones) == U, "fixed word odd count")
    coefficient, constant, denominator = 1, 0, 1
    updates = 0
    for position in range(N):
        if position in ones:
            coefficient *= 3
            constant = 3 * constant + denominator
        denominator *= 2
        updates += 1
    require(coefficient == 3**U and denominator == 1 << N, "composed degree-one coefficients")
    require(denominator - coefficient == D and D > 0, "positive fixed-root denominator")
    require(constant > 0, "positive fixed-root numerator")
    return constant, coefficient, denominator, updates


def normalized_loss(loss: int) -> tuple[int, int]:
    require(loss >= 0, "maximum exceeds mechanical numerator")
    if loss == 0:
        return 0, 0
    exponent = (loss & -loss).bit_length() - 1
    return loss >> exponent, exponent


def main() -> None:
    started = time.monotonic()
    for name, expected in FROZEN_SHA.items():
        require(digest(HERE / name) == expected, f"frozen source hash: {name}")
    saved = json.loads((HERE / "residue-caps.json").read_text(encoding="utf-8"))
    previous = json.loads((HERE / "joint-summary.json").read_text(encoding="utf-8"))
    require(len(saved["maxima"]) == 6, "exactly six saved extrema")

    rows: list[dict[str, Any]] = []
    maxima: dict[int, int] = {}
    branch_updates = 0
    mechanical = None
    for index, residue in enumerate(RESIDUES):
        require(time.monotonic() - started <= MAX_SECONDS, "validation wall ceiling")
        exponent = least_native_exponent(residue)
        require(exponent == LEAST_EXPONENTS[index], "least native exponent")
        positions = maximizing_positions(residue, exponent)
        numerator, multiplier, divisor, count = compose_word(positions)
        branch_updates += count
        if index == 0:
            require(positions == CAPS, "mechanical word is the first of the six fixed words")
            mechanical = numerator
        require(mechanical is not None, "mechanical reference available")
        loss_coefficient, loss_power = normalized_loss(mechanical - numerator)
        require((loss_coefficient, loss_power) == EXPECTED_LOSSES[index], "exact symbolic loss")
        root_residue = numerator * pow(divisor - multiplier, -1, 9) % 9
        require(root_residue == residue, "composed fixed-root residue")
        scaled_root = pow(2, exponent, 9) * root_residue % 9
        gap_even = (positions[-1] - positions[-2]) % 2 == 0
        require(scaled_root == (4 if gap_even else 7), "incoming/penultimate parity coupling")
        ceiling = numerator // D
        require(ceiling == EXPECTED_FLOORS[index], "exact integer floor")
        row = {
            "root_residue_mod9": residue, "least_incoming_exponent": exponent,
            "last_odd_position": positions[-1], "penultimate_odd_position": positions[-2],
            "positions": positions, "upper_numerator": numerator,
            "denominator": D, "integer_floor": ceiling,
            "loss_coefficient": loss_coefficient, "loss_power_of_two": loss_power,
            "verified_root_residue_mod9": root_residue,
        }
        require(saved["maxima"][index] == row, f"entire saved extremum for residue {residue}")
        rows.append(row)
        maxima[residue] = numerator

    original = [12 * k + offset for k in range(96) for offset in (7, 11)]
    carrier130 = [12 * k + offset for k in range(7, 72) for offset in (7, 11)]
    require(previous["carrier130"] == carrier130, "previous 130-start carrier")
    carrier127 = previous["root_subcarrier"]
    require(carrier127 == [m for m in carrier130 if m not in (827, 835, 863)],
            "previous independently accepted 127-start carrier")
    result_carrier = []
    scalar_comparisons = 0
    for minimum in original:
        within_residue_upper_bound = D * minimum <= maxima[minimum % 9]
        scalar_comparisons += 1
        if 87 <= minimum <= 867 and within_residue_upper_bound:
            result_carrier.append(minimum)
    require(len(original) == len(set(original)) == scalar_comparisons == 192, "original scalar coverage")
    require(set(result_carrier) <= set(carrier127), "refined carrier inclusion")
    removed130 = sorted(set(carrier130) - set(result_carrier))
    removed127 = sorted(set(carrier127) - set(result_carrier))
    require(len(result_carrier) == 123, "123-start carrier")
    require(removed130 == [791, 799, 827, 835, 851, 859, 863], "seven removals from 130")
    require(removed127 == [791, 799, 851, 859], "four removals from 127")
    expected_saved = {
        "row": [N, U], "mechanical_numerator": mechanical, "maxima": rows,
        "carrier": result_carrier, "carrier_size": len(result_carrier),
        "removed_from_carrier130": removed130, "removed_from_carrier127": removed127,
        "sha256": {name: FROZEN_SHA[name] for name in ("residue_caps.py", "joint-summary.json")},
        "status": "fixed arithmetic complete; independent validation pending",
        "trajectory_generation": False, "word_search": False,
    }
    require(saved == expected_saved, "complete saved six-extrema evidence")
    require(branch_updates == 6 * 65, "only six fixed branch compositions")
    require(time.monotonic() - started <= MAX_SECONDS, "validation wall ceiling")
    hashes = dict(FROZEN_SHA)
    hashes[Path(__file__).name] = digest(Path(__file__).resolve())
    print(json.dumps({
        "status": "ACCEPT", "fixed_words_checked": len(rows),
        "formal_branch_coefficient_updates": branch_updates,
        "original_scalar_candidates_checked": scalar_comparisons,
        "integer_floors_by_residue": {str(row["root_residue_mod9"]): row["integer_floor"] for row in rows},
        "carrier_size": len(result_carrier), "removed_from_carrier130": removed130,
        "removed_from_carrier127": removed127, "new_trajectories": 0, "word_search": False,
        "independent_method": "six direct formal branch polynomial compositions; backward position placement and root congruence",
        "sha256": hashes,
    }, sort_keys=True, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "REJECT", "error": str(exc)}, sort_keys=True, separators=(",", ":")), flush=True)
        sys.exit(1)
