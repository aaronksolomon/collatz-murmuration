#!/usr/bin/env python3
"""Exact, preregistered checks of two existing SRNP-R8 control pairs.

No root search or long native connector run. See run.md for the fixed domain.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform
import resource
import signal
import time
from typing import Any


ROOTS = (614395, 614399, 614911)
HEAD_LENGTH = 10
TAIL_ODDS = 7
TAIL_LENGTH = 35
COUNTS = ((6809, 4296), (3647, 2301))


def require(predicate: bool, message: str) -> None:
    if not predicate:
        raise ValueError(message)


def valuation(number: int, prime: int) -> int:
    require(number > 0, "valuation requires a positive integer")
    result = 0
    while number % prime == 0:
        result += 1
        number //= prime
    return result


def numerator(word: str) -> int:
    value = 0
    binary_power = 1
    for bit in word:
        if bit == "1":
            value = 3 * value + binary_power
        binary_power *= 2
    return value


def native_path(entrance: int, length: int) -> tuple[str, list[int]]:
    states = [entrance]
    bits = []
    for _ in range(length):
        value = states[-1]
        bit = value % 2
        bits.append(str(bit))
        states.append((3 * value + 1) // 2 if bit else value // 2)
    return "".join(bits), states


def expanding_head(word: str) -> None:
    ternary_power = 1
    for position, bit in enumerate(word, 1):
        if bit == "1":
            ternary_power *= 3
        require((1 << position) < ternary_power,
                f"head contracts at boundary {position}")


def build_tail(endpoint: int) -> dict[str, Any]:
    current = endpoint
    blocks: list[str] = []
    reverse_exponents: list[int] = []
    for _ in range(TAIL_ODDS):
        candidates = (2, 4) if current % 3 == 1 else (3, 5)
        exponent = next(e for e in candidates if ((1 << e) * current - 1) % 9)
        predecessor = ((1 << exponent) * current - 1) // 3
        require(predecessor % 2 == 1 and predecessor % 3 != 0,
                "reverse source is not an odd three-unit")
        require(predecessor > current, "reverse odd ancestor is not larger")
        blocks.insert(0, "1" + "0" * (exponent - 1))
        reverse_exponents.append(exponent)
        current = predecessor
    padding = TAIL_LENGTH - sum(reverse_exponents)
    require(padding >= 0, "tail exceeds prescribed length")
    word = "0" * padding + "".join(blocks)
    entrance = current << padding
    actual_word, states = native_path(entrance, TAIL_LENGTH)
    require(actual_word == word and states[-1] == endpoint,
            "tail is not the claimed native itinerary")
    require(all(x > endpoint for x in states[:-1]), "tail dips to its endpoint")
    require(all(x > 0 and x % 3 for x in states), "tail fails positive units")
    for start in range(TAIL_LENGTH):
        suffix = word[start:]
        require(4 * 3 ** suffix.count("1") <= 3 * (1 << len(suffix)),
                "tail suffix coefficient exceeds 3/4")
    rho = numerator(word)
    require((1 << TAIL_LENGTH) * endpoint == 3 ** TAIL_ODDS * entrance + rho,
            "tail affine identity fails")
    return {
        "word": word,
        "entrance": entrance,
        "states": states,
        "reverse_exponents_nearest_first": reverse_exponents,
        "leading_zero_padding": padding,
        "rho": rho,
        "endpoint_class_mod_3k": rho * pow(1 << TAIL_LENGTH, -1, 3 ** TAIL_ODDS)
        % (3 ** TAIL_ODDS),
        "excluded_unit_class_mod_3k1": rho
        * pow(1 << TAIL_LENGTH, -1, 3 ** (TAIL_ODDS + 1))
        % (3 ** (TAIL_ODDS + 1)),
        "exact_ternary_valuation": valuation((1 << TAIL_LENGTH) * endpoint - rho, 3),
    }


def positions_to_word(positions: list[int], length: int) -> str:
    require(len(set(positions)) == len(positions), "odd positions collide")
    require(positions == sorted(positions), "odd positions not ordered")
    word = bytearray(b"0" * length)
    for position in positions:
        require(0 <= position < length, "odd position outside word")
        word[position] = ord("1")
    return word.decode("ascii")


def verify_first_hit(word: str, expected_weight: int) -> None:
    require(word.count("1") == expected_weight, "wrong first-hit weight")
    ternary_power = 1
    for position, bit in enumerate(word, 1):
        if bit == "1":
            ternary_power *= 3
        if position < len(word):
            require((1 << position) < ternary_power,
                    f"premature coefficient crossing at {position}")
        else:
            require((1 << position) > ternary_power, "last coefficient does not contract")


def fixed_block(source: int, endpoint: int, length: int, weight: int,
                local: dict[int, dict[str, Any]]) -> dict[str, Any]:
    head = local[source]["head"]
    tail = local[endpoint]["tail"]["word"]
    head_weight = head.count("1")
    middle_weight = weight - head_weight - TAIL_ODDS
    middle_zeros = length - weight - HEAD_LENGTH + head_weight - 4 * TAIL_ODDS
    require(middle_weight >= 0 and middle_zeros >= 0, "negative fill count")
    head_positions = [j for j, bit in enumerate(head) if bit == "1"]
    tail_positions = [length - TAIL_LENGTH + j for j, bit in enumerate(tail) if bit == "1"]
    floor_positions = []
    ternary_power = 1
    for _ in range(weight):
        floor_positions.append(ternary_power.bit_length() - 1)
        ternary_power *= 3
    middle_indices = range(head_weight, weight - TAIL_ODDS)
    low_positions = head_positions + [HEAD_LENGTH + j - head_weight
                                     for j in middle_indices] + tail_positions
    high_positions = head_positions + [min(floor_positions[j],
        length - TAIL_LENGTH - (weight - TAIL_ODDS) + j)
        for j in middle_indices] + tail_positions
    require(all(p <= floor_positions[j] for j, p in enumerate(low_positions)),
            "lower word violates a first-hit deadline")
    require(all(p <= floor_positions[j] for j, p in enumerate(high_positions)),
            "upper word violates a first-hit deadline")
    low_word = positions_to_word(low_positions, length)
    high_word = positions_to_word(high_positions, length)
    require(low_word == head + "1" * middle_weight + "0" * middle_zeros + tail,
            "lower extremum differs from the stated construction")
    for word in (low_word, high_word):
        require(word[:HEAD_LENGTH] == head and word[-TAIL_LENGTH:] == tail,
                "extremum changed a fixed head/tail")
        verify_first_hit(word, weight)
    low_rho, high_rho = numerator(low_word), numerator(high_word)
    required_rho = (1 << length) * endpoint - 3 ** weight * source
    head_exit = local[source]["head_states"][-1]
    possible_ones = valuation(head_exit + 1, 2)
    require(possible_ones < middle_weight, "the minimum word unexpectedly has its odd run")
    require(head_exit + 1 < (1 << (HEAD_LENGTH + 20)), "head height estimate fails")
    return {
        "source": source, "endpoint": endpoint, "length": length, "weight": weight,
        "head": head, "tail": tail,
        "middle_ones": middle_weight, "middle_zeros": middle_zeros,
        "tail_fixed_hull_strictly_survives": low_rho < required_rho < high_rho,
        "tail_fixed_hull_survives": low_rho <= required_rho <= high_rho,
        "normalized_numerator_floors": {
            "lower": low_rho // 3 ** weight,
            "required": required_rho // 3 ** weight,
            "upper": high_rho // 3 ** weight,
        },
        "required_minus_lower_hex": hex(required_rho - low_rho),
        "upper_minus_required_hex": hex(high_rho - required_rho),
        "lower_word_sha256": hashlib.sha256(low_word.encode()).hexdigest(),
        "upper_word_sha256": hashlib.sha256(high_word.encode()).hexdigest(),
        "native_extra_ones_after_head": possible_ones,
        "first_wrong_source_index_in_lower_word": HEAD_LENGTH + possible_ones,
        "native_head_exit": head_exit,
        "lower_word_middle_connector_false": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    options = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024, 256 * 1024 * 1024))
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    signal.alarm(30)
    started = time.monotonic()
    receipt: dict[str, Any] = {
        "status": "running", "python": platform.python_version(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "parameters": {"roots": ROOTS, "head_length": HEAD_LENGTH,
                       "tail_odds": TAIL_ODDS, "tail_length": TAIL_LENGTH,
                       "counts": COUNTS},
        "local_controls": [], "blocks": [], "pairs": [],
    }

    def checkpoint() -> None:
        temporary = options.out.with_suffix(options.out.suffix + ".partial")
        temporary.write_text(json.dumps(receipt, indent=2) + "\n")
        temporary.replace(options.out)

    checkpoint()
    try:
        local: dict[int, dict[str, Any]] = {}
        for root in ROOTS:
            head, states = native_path(root, HEAD_LENGTH)
            expanding_head(head)
            require(all(x > root for x in states[1:]), "head does not rise above its root")
            tail = build_tail(root)
            require(tail["exact_ternary_valuation"] == TAIL_ODDS, "unit depth fails")
            record = {"root": root, "head": head, "head_states": states, "tail": tail}
            local[root] = record
            receipt["local_controls"].append(record)
            checkpoint()
            print(f"local root={root} head={head} native tail entrance={tail['entrance']}", flush=True)
        root = ROOTS[0]
        for endpoint in ROOTS[1:]:
            blocks = []
            for source, target, counts in ((root, endpoint, COUNTS[0]),
                                           (endpoint, root, COUNTS[1])):
                record = fixed_block(source, target, *counts, local)
                blocks.append(record)
                receipt["blocks"].append(record)
                checkpoint()
                print(f"block {source}->{target} counts={counts} "
                      f"hull_survives={record['tail_fixed_hull_strictly_survives']} "
                      f"normalized_floors={record['normalized_numerator_floors']} "
                      f"first_wrong_source={record['first_wrong_source_index_in_lower_word']}", flush=True)
            binary_modulus, ternary_modulus = 1 << HEAD_LENGTH, 3 ** TAIL_ODDS
            binary_residue = root % binary_modulus
            ternary_residue = local[root]["tail"]["endpoint_class_mod_3k"]
            gap = endpoint - root
            other_residue = local[endpoint]["tail"]["endpoint_class_mod_3k"]
            require((other_residue - ternary_residue - gap) % ternary_modulus == 0,
                    "paired ternary compatibility fails")
            crt = binary_residue + binary_modulus * (
                (ternary_residue - binary_residue) * pow(binary_modulus, -1, ternary_modulus)
                % ternary_modulus)
            require(crt == root, "CRT did not recover the fixed root")
            require(endpoint * 3 ** COUNTS[1][1] < root * (1 << COUNTS[1][0]),
                    "specific return-ratio guard fails")
            pair = {"m": root, "y": endpoint, "gap": gap,
                    "both_tail_fixed_hulls_strictly_survive": all(
                        x["tail_fixed_hull_strictly_survives"] for x in blocks),
                    "both_constructed_middle_connectors_false": True,
                    "crt_root": crt, "crt_modulus": binary_modulus * ternary_modulus,
                    "local_window_length_at_each_anchor": HEAD_LENGTH + TAIL_LENGTH,
                    "global_integer_connection_asserted": False}
            receipt["pairs"].append(pair)
            checkpoint()
            print(f"pair m={root} y={endpoint} d={gap} "
                  f"both_hulls_survive={pair['both_tail_fixed_hulls_strictly_survive']} "
                  f"unique_crt_root={crt}", flush=True)
        receipt["status"] = "completed"
    except BaseException as error:
        receipt["status"] = "failed"
        receipt["error"] = repr(error)
        raise
    finally:
        receipt["elapsed_seconds"] = time.monotonic() - started
        checkpoint()
        print(f"status={receipt['status']} elapsed={receipt['elapsed_seconds']:.3f}s", flush=True)


if __name__ == "__main__":
    main()
