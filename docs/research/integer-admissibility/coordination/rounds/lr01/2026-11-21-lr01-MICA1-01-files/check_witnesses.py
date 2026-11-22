"""Bounded exact checks of MICA1's preregistered constructive fixtures."""

from __future__ import annotations

import hashlib
import itertools
import json
import platform
from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def numerator(word: str) -> int:
    rho = 0
    for index, bit in enumerate(word):
        if bit == "1":
            rho = 3 * rho + (1 << index)
        elif bit != "0":
            raise ValueError("Not a binary word")
    return rho


def fraction_data(value: Fraction) -> dict[str, Any]:
    return {
        "numerator": value.numerator,
        "denominator": value.denominator,
        "decimal": float(value),
    }


def trace_word(entrance: int, word: str) -> list[int]:
    require(entrance > 0, "Nonpositive entrance")
    values = [entrance]
    for bit in word:
        value = values[-1]
        require(value % 2 == int(bit), "Prescribed word is not native")
        values.append((3 * value + 1) // 2 if value % 2 else value // 2)
    return values


def trace_steps(entrance: int, length: int) -> tuple[str, list[int]]:
    values = [entrance]
    bits = []
    for _ in range(length):
        value = values[-1]
        bits.append(str(value % 2))
        values.append((3 * value + 1) // 2 if value % 2 else value // 2)
    return "".join(bits), values


def path_data(word: str, values: list[int]) -> dict[str, Any]:
    n, u = len(word), word.count("1")
    x, y = values[0], values[-1]
    d = 2**n - 3**u
    data: dict[str, Any] = {
        "entrance": x,
        "endpoint": y,
        "word": word,
        "length": n,
        "odd_sources": u,
        "minimum": min(values),
        "minimum_time": values.index(min(values)),
        "states": values,
        "determinant": d,
    }
    if d > 0:
        share = Fraction(numerator(word), d * x)
        data["root_share"] = fraction_data(share)
        data["delta"] = fraction_data(abs(1 - share))
        data["correction"] = fraction_data(Fraction(y * 2**n, x * 3**u))
    return data


def v3(value: int) -> int:
    value = abs(value)
    require(value != 0, "Infinite valuation not allowed")
    result = 0
    while value % 3 == 0:
        value //= 3
        result += 1
    return result


def endpoint_class(word: str) -> int:
    modulus = 3 ** word.count("1")
    return numerator(word) * pow(2 ** len(word), -1, modulus) % modulus


def binary_fixture(words: tuple[str, str], depth: int, name: str) -> dict[str, Any]:
    k, a = len(words[0]), words[0].count("1")
    require(len(words[1]) == k and words[1].count("1") == a, "Unequal counts")
    displacement = Fraction(numerator(words[0]) - numerator(words[1]), 3**a)
    require(displacement.denominator == 1, "Incompatible endpoint classes")
    width = v3(displacement.numerator)
    expected = 2 ** min(depth, 1 + width // a)
    full_zero = words[0] * depth
    modulus = 3 ** (a * depth)
    valley = endpoint_class(full_zero) or modulus
    admitted = []
    for inverse_choices in itertools.product((0, 1), repeat=depth):
        word = "".join(words[b] for b in reversed(inverse_choices))
        entrance_num = 2 ** len(word) * valley - numerator(word)
        if entrance_num % modulus:
            continue
        entrance = entrance_num // modulus
        values = trace_word(entrance, word)
        require(values[-1] == valley, "Wrong binary endpoint")
        require(min(values[:-1]) > valley, "Lost strict global valley")
        admitted.append({"inverse_choices": list(inverse_choices), **path_data(word, values)})
    require(len(admitted) == expected, "Binary branching count mismatch")
    require(len({row["entrance"] for row in admitted}) == expected, "Repeated entrance")
    return {
        "fixture": name,
        "depth": depth,
        "macro_length": k,
        "macro_odd_count": a,
        "displacement": displacement.numerator,
        "v3_displacement": width,
        "valley": valley,
        "expected_count": expected,
        "observed_count": len(admitted),
        "admitted": admitted,
    }


def ceiling(value: Fraction) -> int:
    return -(-value.numerator // value.denominator)


def four_letter_fixture(depth: int) -> dict[str, Any]:
    words = tuple("0" * position + "1" + "0" * (7 - position) for position in (0, 2, 4, 6))
    groups: dict[int, list[str]] = defaultdict(list)
    for labels in itertools.product(range(4), repeat=depth):
        word = "".join(words[label] for label in labels)
        groups[endpoint_class(word)].append(word)
    residue = min(groups, key=lambda item: (-len(groups[item]), item))
    require(len(groups) <= 3 ** (depth - 1), "Too many ternary classes")
    lower_count = ceiling(Fraction(4**depth, 3 ** (depth - 1)))
    require(len(groups[residue]) >= lower_count, "Pigeonhole count failed")
    with localcontext() as ctx:
        ctx.prec = 100
        beta = (8 * Decimal(2).ln() - Decimal(3).ln()) / (Decimal(3).ln() - Decimal(2).ln())
        recovery = int(beta * depth)
    n, u = 8 * depth + recovery, depth + recovery
    determinant = 2**n - 3**u
    require(determinant > 0, "Wrong determinant sign")
    theta = Fraction(3**u, 2**n)
    gap = 1 - theta
    ternary_modulus = 3**depth
    dyadic_modulus = 2 ** (recovery + 1)
    dyadic_residue = 2**recovery - 1
    valley0 = residue + ternary_modulus * (
        (dyadic_residue - residue) * pow(ternary_modulus, -1, dyadic_modulus) % dyadic_modulus
    )
    joint_modulus = ternary_modulus * dyadic_modulus
    lower_valley = max(2, ceiling(Fraction(2 * (depth + 3), 3) / gap**2) + 1)
    lift = max(0, ceiling(Fraction(lower_valley - valley0, joint_modulus)))
    valley = valley0 + lift * joint_modulus
    require(valley > 1 and valley % ternary_modulus == residue, "CRT ternary mismatch")
    require(valley % dyadic_modulus == dyadic_residue, "CRT dyadic mismatch")
    correction_bound = (1 + Fraction(1, 3 * valley)) ** depth * (1 + Fraction(1, valley))
    require(correction_bound - 1 <= gap**2, "Chosen valley insufficient")
    endpoint = (3**recovery * (valley + 1)) // 2**recovery - 1
    admitted = []
    for arrival_word in groups[residue]:
        entrance_num = 2 ** (8 * depth) * valley - numerator(arrival_word)
        require(entrance_num % ternary_modulus == 0, "Nonintegral heavy-class entrance")
        entrance = entrance_num // ternary_modulus
        word = arrival_word + "1" * recovery
        values = trace_word(entrance, word)
        require(values[8 * depth] == valley and values[-1] == endpoint, "Joined path mismatch")
        require(min(values) == valley and values.count(valley) == 1, "Lost unique minimum")
        share = Fraction(numerator(word), determinant * entrance)
        correction = Fraction(endpoint * 2**n, entrance * 3**u)
        require(correction <= correction_bound, "Correction upper bound failed")
        require(0 < share <= theta * gap, "Root-share bound failed")
        admitted.append(path_data(word, values))
    entrances = [row["entrance"] for row in admitted]
    require(len(set(entrances)) == len(admitted), "Four-letter duplicate entrance")
    diameter = max(entrances) - min(entrances)
    diameter_bound = Fraction(63, 253) * (Fraction(256, 3) ** depth - 1)
    require(diameter <= diameter_bound, "Diameter bound failed")
    return {
        "fixture": "four_letter_joined",
        "depth": depth,
        "macrostrings_checked": 4**depth,
        "occupied_classes": len(groups),
        "residue_counts": {str(key): len(value) for key, value in sorted(groups.items())},
        "selected_residue": residue,
        "guaranteed_ancestor_count": lower_count,
        "observed_ancestor_count": len(admitted),
        "recovery_length": recovery,
        "valley": valley,
        "valley_modulus": joint_modulus,
        "endpoint": endpoint,
        "theta": fraction_data(theta),
        "gap": fraction_data(gap),
        "correction_upper": fraction_data(correction_bound),
        "diameter": diameter,
        "diameter_upper": fraction_data(diameter_bound),
        "admitted": admitted,
    }


def main() -> None:
    summaries: list[dict[str, Any]] = []
    checkpoint = HERE / "checks.jsonl"
    with checkpoint.open("w", encoding="utf-8") as stream:
        def record(data: dict[str, Any]) -> None:
            stream.write(json.dumps(data, sort_keys=True) + "\n")
            stream.flush()
            summaries.append({key: value for key, value in data.items() if key not in {"admitted", "states"}})
            print(f"completed {data['fixture']} depth={data.get('depth', '-')} count={data.get('observed_count', data.get('observed_ancestor_count', '-'))}", flush=True)

        try:
            word, values = trace_steps(41, 62)
            control = {"fixture": "fixed_41_to_40", **path_data(word, values)}
            record(control)
            require(values[-1] == 40 and word.count("1") == 39, "Suggested fixed control was incorrect")
            require(min(values) > 2, "Fixed control entered the trivial basin")
            require(abs(1 - Fraction(numerator(word), (2**62 - 3**39) * 41)) <= Fraction(1, 4), "Control not quarter-aligned")
            for entrance, fixed_word in ((45, "10010100"), (46, "01110000")):
                fixed_values = trace_word(entrance, fixed_word)
                require(fixed_values[-1] == 5, "Wrong repaired example")
                record({"fixture": f"fixed_repair_{entrance}", **path_data(fixed_word, fixed_values)})
            base_words = ("010100", "110000")
            pairs: list[tuple[str, tuple[str, str]]] = [("csa1_pair", base_words)]
            for h in (2, 54):
                pairs.append((f"repair_h{h}", ("1" + "0" * (h - 1) + base_words[0], "01" + "0" * (h - 2) + base_words[1])))
            for name, pair in pairs:
                for depth in (1, 2, 3, 4):
                    record(binary_fixture(pair, depth, name))
            for depth in (1, 2, 3, 4):
                record(four_letter_fixture(depth))
        except Exception as error:
            stream.write(json.dumps({"status": "failed", "error": repr(error)}, sort_keys=True) + "\n")
            stream.flush()
            raise
    result = {
        "status": "completed",
        "python": platform.python_version(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "checkpoint_sha256": hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
        "fixture_count": len(summaries),
        "binary_macrostrings_checked": 90,
        "four_letter_macrostrings_checked": 340,
        "fixtures": summaries,
        "scope": "Fixed constructive verification only; no carrier coverage or asymptotic inference from the sample.",
    }
    (HERE / "summary.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "completed", "fixtures": len(summaries), "binary_words": 90, "four_letter_words": 340}), flush=True)


if __name__ == "__main__":
    main()
