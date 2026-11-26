"""LR02 exact witness interface. No candidate generator or search runs on import."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[7]
sys.path.insert(0, str(REPO))

from collatz.cycles import affine_for_parity_vector  # noqa: E402
from collatz.word_alignment import Placement, replay  # noqa: E402

VERSION = "lr02-v1"


def ratio(value: Fraction) -> dict[str, str]:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def native_window(seed: int, offset: int, length: int) -> tuple[str, int]:
    """Preserve a genuine seed window, including repeats and visits to one/two."""
    if type(seed) is not int or seed < 1:
        raise ValueError("Seed must be a positive integer.")
    if type(offset) is not int or offset < 0 or type(length) is not int or length < 1:
        raise ValueError("Offset and length must be nonnegative and positive integers.")
    value = seed
    for _ in range(offset):
        value = (3 * value + 1) // 2 if value % 2 else value // 2
    start = value
    bits = []
    for _ in range(length):
        bits.append(str(value % 2))
        value = (3 * value + 1) // 2 if value % 2 else value // 2
    return "".join(bits), start


def evaluate_word(word: str, lift: int = 0) -> dict:
    """Evaluate the least positive address plus an explicit nonnegative lift."""
    if not isinstance(word, str) or not word or set(word) - {"0", "1"} or "1" not in word:
        raise ValueError("Require a nonempty binary word with a positive odd count.")
    if type(lift) is not int or lift < 0:
        raise ValueError("Lift from the least positive address must be a nonnegative integer.")
    affine = affine_for_parity_vector(tuple(map(int, word)))
    modulus = affine.denominator
    determinant = affine.fixed_point_denominator
    if determinant <= 0:
        raise ValueError("This evaluator requires positive determinant.")
    residue = -affine.offset * pow(affine.coefficient, -1, modulus) % modulus
    address = residue or modulus
    start = address + lift * modulus
    end, remainder = divmod(affine.coefficient * start + affine.offset, modulus)
    if remainder:
        raise ArithmeticError("Nonintegral endpoint.")
    placed = Placement(word, affine.offset, determinant, residue, start, end, lift)
    states, _ = replay(placed)
    sources = states[:-1]
    odd_positions = [i for i, bit in enumerate(word) if bit == "1"]
    correction = Fraction(1)
    for i in odd_positions:
        correction *= Fraction(3 * states[i] + 1, 3 * states[i])
    theta = Fraction(affine.coefficient, modulus)
    root = Fraction(affine.offset, determinant)
    share = root / start
    error = abs(1 - share)
    if correction != Fraction(end, start) / theta:
        raise ArithmeticError("Full correction does not telescope to the replayed endpoint.")
    if start - end != (1 - theta) * (start - root):
        raise ArithmeticError("Root/endpoint identity failed.")
    if correction != 1 + (1 / theta - 1) * share:
        raise ArithmeticError("Correction/root-share identity failed.")
    word_id = hashlib.sha256(word.encode("ascii")).hexdigest()
    return {
        "word_id": word_id,
        "word": word,
        "n": len(word),
        "u": len(odd_positions),
        "rho": str(affine.offset),
        "determinant": str(determinant),
        "least_positive_address": str(address),
        "lift": str(lift),
        "start": str(start),
        "end": str(end),
        "signed_miss": str(start - end),
        "theta": ratio(theta),
        "root": ratio(root),
        "root_share": ratio(share),
        "root_relative_error": ratio(error),
        "correction_product": ratio(correction),
        "states": list(map(str, states)),
        "odd_source_positions": odd_positions,
        "source_distinct": len(set(sources)) == len(sources),
        "odd_source_distinct": len({states[i] for i in odd_positions}) == len(odd_positions),
        "survives_above_two": min(states) > 2,
        "minimum_source": str(min(sources)),
        "minimum_source_at": sources.index(min(sources)),
        "minimum_observed": str(min(states)),
        "minimum_observed_at": states.index(min(states)),
        "exact_closure": start == end,
        "full_native_join": True,
    }


def request_word(request: dict) -> tuple[str, int | None]:
    """Resolve an explicit complete word or an exactly specified seed window."""
    if ("word" in request) == ("seed" in request):
        raise ValueError("Supply exactly one of word or seed.")
    if "seed" not in request:
        return request["word"], None
    seed = request["seed"]
    if isinstance(seed, str) and seed.isascii() and seed.isdecimal():
        seed = int(seed)
    return native_window(seed, request.get("offset", 0), request["length"])


def evaluate_request(request: dict) -> dict:
    """Return least-address replay and any separately supplied seed/lift witness."""
    provenance = request.get("provenance")
    required = ("generator", "reason", "prior_coverage", "contrast", "phase")
    if not isinstance(provenance, dict) or any(key not in provenance for key in required):
        raise ValueError(f"Provenance must contain {required}.")
    if "lift" in request and (type(request["lift"]) is not int or request["lift"] < 0):
        raise ValueError("Explicit lift must be a nonnegative integer.")
    word, observed_start = request_word(request)
    least = evaluate_word(word)
    if "expected_row" in request and request["expected_row"] != [least["n"], least["u"]]:
        raise ValueError("Observed row differs from expected row.")
    observation = None
    if observed_start is not None:
        delta = observed_start - int(least["least_positive_address"])
        lift, remainder = divmod(delta, 1 << len(word))
        if lift < 0 or remainder:
            raise ArithmeticError("Seed window is outside its claimed native cylinder.")
        if "lift" in request and request["lift"] != lift:
            raise ValueError("Explicit lift disagrees with the observed seed window.")
        if lift:
            observation = evaluate_word(word, lift)
    elif request.get("lift", 0):
        observation = evaluate_word(word, request["lift"])
    return {
        "schema": VERSION,
        "evaluator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "request": request,
        "least": least,
        "observed_or_lifted": observation,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("requests", type=Path, help="Owned JSONL request file.")
    parser.add_argument("--output", required=True, type=Path, help="New owned JSONL output.")
    args = parser.parse_args()
    with args.requests.open() as source, args.output.open("x") as output:
        for line in source:
            if line.strip():
                record = evaluate_request(json.loads(line))
                output.write(json.dumps(record, sort_keys=True) + "\n")
                output.flush()


if __name__ == "__main__":
    main()
