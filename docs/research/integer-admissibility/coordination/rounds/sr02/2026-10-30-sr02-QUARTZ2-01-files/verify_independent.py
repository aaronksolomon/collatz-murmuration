#!/usr/bin/env python3
"""QZNUM2 independent evaluator of QUARTZ2's fixed SRNP-R8 controls.

The domain is fixed by the adjacent run.md. No author code is imported.
Numerators use the explicit odd-position sum. Upper extreme positions are
placed backwards by a greedy upper-bound algorithm.
"""

from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import resource
import signal
from time import monotonic


ROOTS = (614395, 614399, 614911)
COUNTS = ((6809, 4296), (3647, 2301))
H, K, T = 10, 7, 35


def check(condition: bool, label: str) -> None:
    if not condition:
        raise RuntimeError(label)


def digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def rho_positions(positions: list[int]) -> int:
    count = len(positions)
    return sum(pow(3, count - 1 - j) << position
               for j, position in enumerate(positions))


def one_positions(word: str) -> list[int]:
    return [j for j, value in enumerate(word) if value == "1"]


def numerator(word: str) -> int:
    return rho_positions(one_positions(word))


def integer_path(start: int, number_of_steps: int) -> tuple[str, list[int]]:
    states = [start]
    bits = []
    for _ in range(number_of_steps):
        value = states[-1]
        if value & 1:
            bits.append("1")
            states.append((value * 3 + 1) >> 1)
        else:
            bits.append("0")
            states.append(value >> 1)
    return "".join(bits), states


def first_crossing(word: str) -> int | None:
    odd_count = 0
    for boundary, bit in enumerate(word, start=1):
        odd_count += bit == "1"
        if (1 << boundary) > pow(3, odd_count):
            return boundary
    return None


def construct_tail(endpoint: int) -> dict:
    value = endpoint
    reverse_blocks = []
    exponents = []
    for _ in range(K):
        admissible = []
        for exponent in range(2, 6):
            dividend = (value << exponent) - 1
            quotient, remainder = divmod(dividend, 3)
            if remainder == 0 and quotient & 1 and quotient % 3 and quotient > value:
                admissible.append((exponent, quotient))
        check(bool(admissible), "no safe backwards odd predecessor")
        exponent, value = admissible[0]
        exponents.append(exponent)
        reverse_blocks.append("1" + "0" * (exponent - 1))
    padding = T - sum(exponents)
    word = "0" * padding + "".join(reversed(reverse_blocks))
    start = value << padding
    observed, states = integer_path(start, T)
    check(observed == word and states[-1] == endpoint, "tail native identity")
    check(len(word) == T and word.count("1") == K, "tail count identity")
    check(all(value > endpoint for value in states[:-1]), "tail minimum condition")
    check(all(value > 0 and value % 3 for value in states), "tail unit condition")
    for cut in range(T):
        rest = word[cut:]
        check(4 * pow(3, rest.count("1")) <= 3 * (1 << len(rest)),
              "tail suffix coefficient condition")
    tail_rho = numerator(word)
    check(3 ** K * start + tail_rho == (endpoint << T), "tail affine identity")
    dividend = (endpoint << T) - tail_rho
    check(dividend % 3 ** K == 0 and dividend % 3 ** (K + 1) != 0,
          "tail extra unit digit")
    return {"word": word, "entrance": start, "states": states,
            "reverse_exponents_nearest_first": exponents,
            "leading_zero_padding": padding, "rho": tail_rho,
            "endpoint_class_mod_3k": tail_rho * pow(1 << T, -1, 3 ** K) % 3 ** K,
            "excluded_unit_class_mod_3k1": tail_rho * pow(1 << T, -1, 3 ** (K + 1)) % 3 ** (K + 1),
            "exact_ternary_valuation": K}


def word_from_positions(positions: list[int], length: int) -> str:
    selected = set(positions)
    check(len(selected) == len(positions), "position collision")
    check(positions == sorted(positions), "position ordering")
    check(positions[0] >= 0 and positions[-1] < length, "position range")
    return "".join("1" if j in selected else "0" for j in range(length))


def extrema(head: str, tail: str, length: int, weight: int) -> tuple[str, str]:
    leading = one_positions(head)
    trailing = [length - T + p for p in one_positions(tail)]
    middle_count = weight - len(leading) - len(trailing)
    check(middle_count >= 0, "negative middle odd count")
    check(H + middle_count <= length - T, "middle does not fit")
    low_middle = list(range(H, H + middle_count))
    high_middle_reversed = []
    next_position = length - T
    for odd_index in range(weight - K - 1, len(leading) - 1, -1):
        deadline = pow(3, odd_index).bit_length() - 1
        chosen = min(deadline, next_position - 1)
        high_middle_reversed.append(chosen)
        next_position = chosen
    high_middle = list(reversed(high_middle_reversed))
    check(not high_middle or high_middle[0] >= H, "latest middle crosses fixed head")
    low = word_from_positions(leading + low_middle + trailing, length)
    high = word_from_positions(leading + high_middle + trailing, length)
    for word in (low, high):
        check(word.startswith(head) and word.endswith(tail), "extreme changed fixed word")
        check(word.count("1") == weight, "extreme weight")
        check(first_crossing(word) == length, "extreme is not a first-hit word")
    return low, high


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source-receipt", type=Path,
                        default=Path(__file__).with_name("receipt.json"))
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024,) * 2)
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    signal.alarm(30)
    start_time = monotonic()
    original = json.loads(args.source_receipt.read_text())
    parent_dir = args.source_receipt.parent
    results = {"reviewer": "QZNUM2", "status": "running",
               "python": platform.python_version(), "script_sha256": digest(Path(__file__)),
               "source_receipt_sha256": digest(args.source_receipt),
               "source_checker_sha256": digest(parent_dir / "check_fixed_tails.py"),
               "preregistration_sha256": digest(parent_dir / "run.md"),
               "scope": {"roots": ROOTS, "counts": COUNTS, "h": H, "k": K, "t": T,
                         "one_failure_word": "1101101101101010"},
               "local_controls": [], "blocks": [], "pairs": []}

    def save() -> None:
        partial = args.out.with_suffix(args.out.suffix + ".partial")
        partial.write_text(json.dumps(results, indent=2) + "\n")
        partial.replace(args.out)

    save()
    try:
        check(original["status"] == "completed", "author run incomplete")
        expected_parameters = {"roots": list(ROOTS), "head_length": H,
                               "tail_odds": K, "tail_length": T,
                               "counts": [list(c) for c in COUNTS]}
        check(original["parameters"] == expected_parameters, "author parameter mismatch")
        local = {}
        for root in ROOTS:
            head, states = integer_path(root, H)
            check(first_crossing(head) is None, "head coefficient contracts")
            check(all(value > root for value in states[1:]), "head falls below endpoint")
            tail = construct_tail(root)
            record = {"root": root, "head": head, "head_states": states, "tail": tail}
            author_record = next(item for item in original["local_controls"] if item["root"] == root)
            check(record == author_record, f"local record mismatch {root}")
            local[root] = record
            results["local_controls"].append(record)
            save()
            print(f"ACCEPT local control {root}: ten-bit head and native 35-bit tail", flush=True)

        for y in ROOTS[1:]:
            pair_outcomes = []
            for source, endpoint, (length, weight) in (
                (ROOTS[0], y, COUNTS[0]), (y, ROOTS[0], COUNTS[1])):
                head, tail = local[source]["head"], local[endpoint]["tail"]["word"]
                low, high = extrema(head, tail, length, weight)
                low_rho, high_rho = numerator(low), numerator(high)
                required = (endpoint << length) - pow(3, weight) * source
                x = local[source]["head_states"][-1]
                odd_run = 0
                integer = x + 1
                while integer % 2 == 0:
                    odd_run += 1
                    integer //= 2
                false_source = pow(3, odd_run) * integer - 1
                check(false_source % 2 == 0, "claimed wrong source is odd")
                middle_ones = weight - head.count("1") - K
                check(odd_run < middle_ones, "all-ones block unexpectedly native")
                author_record = next(b for b in original["blocks"]
                                     if b["source"] == source and b["endpoint"] == endpoint)
                comparison = {
                    "source": source, "endpoint": endpoint, "length": length, "weight": weight,
                    "strict_hull_survival": low_rho < required < high_rho,
                    "normalized_numerator_floors": {"lower": low_rho // pow(3, weight),
                        "required": required // pow(3, weight), "upper": high_rho // pow(3, weight)},
                    "required_minus_lower_hex": hex(required - low_rho),
                    "upper_minus_required_hex": hex(high_rho - required),
                    "lower_word_sha256": sha256(low.encode()).hexdigest(),
                    "upper_word_sha256": sha256(high.encode()).hexdigest(),
                    "first_wrong_source_index": H + odd_run,
                    "actual_even_value_at_wrong_source": false_source,
                }
                for key in ("normalized_numerator_floors", "required_minus_lower_hex",
                            "upper_minus_required_hex", "lower_word_sha256", "upper_word_sha256"):
                    check(comparison[key] == author_record[key], f"block mismatch {key}")
                check(comparison["strict_hull_survival"] == author_record["tail_fixed_hull_strictly_survives"],
                      "hull survival mismatch")
                check(H + odd_run == author_record["first_wrong_source_index_in_lower_word"],
                      "first wrong source mismatch")
                results["blocks"].append(comparison)
                pair_outcomes.append(comparison["strict_hull_survival"])
                save()
                print(f"ACCEPT block {source}->{endpoint}: strict hull={comparison['strict_hull_survival']} "
                      f"floors={comparison['normalized_numerator_floors']} "
                      f"wrong lower-word source={H + odd_run}", flush=True)
            m, gap = ROOTS[0], y - ROOTS[0]
            binary_address = -numerator(local[m]["head"]) * pow(3 ** local[m]["head"].count("1"), -1, 1 << H) % (1 << H)
            tau_m = local[m]["tail"]["endpoint_class_mod_3k"]
            tau_y = local[y]["tail"]["endpoint_class_mod_3k"]
            check((tau_y - tau_m - gap) % 3 ** K == 0, "paired ternary inconsistency")
            check(m % (1 << H) == binary_address and m % 3 ** K == tau_m,
                  "known root not in mixed cylinder")
            modulus = (1 << H) * 3 ** K
            check(0 <= m < modulus and modulus > 960407 - 68059,
                  "mixed modulus does not pin the root")
            check(y * pow(3, COUNTS[1][1]) < m * (1 << COUNTS[1][0]), "return ratio fails")
            verdict = {"m": m, "y": y, "gap": gap,
                       "both_strict_hulls_survive": all(pair_outcomes),
                       "unique_mixed_root": m, "modulus": modulus,
                       "binary_address": binary_address, "tail_residue_m": tau_m,
                       "tail_residue_y": tau_y}
            results["pairs"].append(verdict)
            save()
            print(f"ACCEPT pair d={gap}: joint hull={all(pair_outcomes)}; unique root={m}", flush=True)

        supplied = "1101101101101010"
        observed, path = integer_path(ROOTS[0], 16)
        check(observed == supplied, "supplied sixteen-bit word is wrong")
        check(path[-1] == 553582, "sixteen-step endpoint wrong")
        check(supplied.count("1") == 10 and first_crossing(supplied) == 16,
              "supplied word first crossing wrong")
        check(path[-1] < ROOTS[0], "sixteen-step state does not descend")
        results["failure_witness"] = {"root": ROOTS[0], "word": observed,
            "states": path, "odd_count": 10, "first_coefficient_crossing": 16,
            "endpoint": path[-1], "coefficient_numerator": 3 ** 10,
            "coefficient_denominator": 2 ** 16, "native_descent": True}
        check([pair["both_strict_hulls_survive"] for pair in results["pairs"]] == [False, True],
              "claimed pair outcomes differ")
        results["status"] = "completed"
        results["disposition"] = "ACCEPT all checked claims at the stated fixed-control scope"
        print("ACCEPT supplied first-hit/descent witness at boundary 16", flush=True)
    except BaseException as error:
        results["status"] = "failed"
        results["error"] = repr(error)
        raise
    finally:
        results["elapsed_seconds"] = monotonic() - start_time
        save()
        print(f"status={results['status']} elapsed={results['elapsed_seconds']:.3f}s", flush=True)


if __name__ == "__main__":
    main()
