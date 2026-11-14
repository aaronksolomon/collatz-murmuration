"""Exact fixed-domain checks for JASPER3/03; see the published run.md."""

from __future__ import annotations

import json
import platform
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any


def ratio(value: Fraction) -> list[int]:
    return [value.numerator, value.denominator]


def affine(word: tuple[int, ...]) -> tuple[int, int, int]:
    slope_numerator, translation, exponent_sum = 1, 0, 0
    for exponent in word:
        translation = 3 * translation + 2**exponent_sum
        slope_numerator *= 3
        exponent_sum += exponent
    return slope_numerator, translation, exponent_sum


def native_path(start: int, word: tuple[int, ...]) -> dict[str, Any]:
    states = [start]
    valuations: list[int] = []
    shortcut_word: list[int] = []
    shortcut_states = [start]
    for prescribed in word:
        value = 3 * states[-1] + 1
        actual = 0
        while value % 2 == 0:
            value //= 2
            actual += 1
        if actual != prescribed:
            raise ValueError((start, word, states[-1], prescribed, actual))
        valuations.append(actual)
        states.append(value)
        current = (3 * shortcut_states[-1] + 1) // 2
        shortcut_word.append(1)
        shortcut_states.append(current)
        for _ in range(actual - 1):
            if current % 2:
                raise ValueError("invalid even shortcut step")
            current //= 2
            shortcut_word.append(0)
            shortcut_states.append(current)
        if current != value:
            raise ValueError("odd and shortcut endpoints disagree")
    return {
        "start": start,
        "odd_exponents": list(word),
        "odd_states": states,
        "actual_valuations": valuations,
        "shortcut_word": "".join(map(str, shortcut_word)),
        "shortcut_states": shortcut_states,
        "shortcut_time": sum(valuations),
        "endpoint": states[-1],
        "signed_endpoint_error": states[-1] - start,
        "band_parameter": 131,
    }


def main() -> None:
    folder = Path(__file__).resolve().parent
    progress_path = folder / "phase_clock_progress.jsonl"
    result_path = folder / "phase_clock_results.json"
    if progress_path.exists() or result_path.exists():
        raise FileExistsError("preserve existing evidence before an authorized correction")
    started = time.perf_counter()
    with progress_path.open("x", encoding="utf-8") as progress:
        def emit(event: dict[str, Any]) -> None:
            encoded = json.dumps(event, sort_keys=True)
            progress.write(encoded + "\n")
            progress.flush()
            print(encoded, flush=True)
            if time.perf_counter() - started > 30:
                raise TimeoutError("preregistered 30-second ceiling")

        emit({"event": "start", "python": sys.version, "platform": platform.platform()})
        connectors: list[dict[str, Any]] = []
        for word, source in [((1, 1, 3), 55), ((1, 2, 2), 43)]:
            coefficient, translation, total = affine(word)
            modulus = 2 ** (total + 1)
            endpoint = (coefficient * source + translation) // 2**total
            if (coefficient * source + translation) % modulus != 2**total:
                raise ValueError("terminal oddness failed")
            item = {
                "word": list(word), "coefficient": coefficient,
                "translation": translation, "shortcut_time": total,
                "source_residue": source, "source_modulus": modulus,
                "endpoint_residue": endpoint, "endpoint_step": 2 * coefficient,
            }
            native_path(source, word)
            connectors.append(item)
            emit({"event": "connector", **item})

        fixtures = [
            native_path(247, (1, 1, 3, 2, 3)),
            native_path(185, (2, 1, 2, 3)),
            native_path(235, (1, 2, 2, 1)),
        ]
        for item in fixtures:
            emit({"event": "fixed_path", **item})

        lower_minimum = 605
        allowance = Fraction(18 * lower_minimum, 16 * lower_minimum - 5)
        rows: list[dict[str, Any]] = []
        admissible: list[list[int]] = []
        for length in range(1, 13):
            depth = length + 2
            correction = Fraction(3 * lower_minimum + 1, 3 * lower_minimum) ** depth
            for total in range(length + 4, 2 * length + 4):
                multiplier = Fraction(3**depth, 2**total)
                upper_margin = allowance - multiplier
                lower_margin = multiplier * correction - 1 / allowance
                possible = upper_margin > 0 and lower_margin > 0
                item = {
                    "low_length": length, "odd_depth": depth,
                    "shortcut_time": total, "multiplier": ratio(multiplier),
                    "upper_margin": ratio(upper_margin),
                    "lower_margin": ratio(lower_margin),
                    "necessary_clock_pass": possible,
                }
                rows.append(item)
                if possible:
                    admissible.append([length, total])
                emit({"event": "clock_row", **item})
        if len(rows) != 78:
            raise RuntimeError("fixed domain count changed")
        result = {
            "status": "completed", "comparison_count": len(rows),
            "minimum_guard": lower_minimum, "low_length_domain": [1, 12],
            "allowance": ratio(allowance), "passing_pairs": admissible,
            "connectors": connectors, "fixtures": fixtures, "rows": rows,
            "python": sys.version, "platform": platform.platform(),
            "elapsed_seconds": time.perf_counter() - started,
        }
        with result_path.open("x", encoding="utf-8") as output:
            json.dump(result, output, indent=2, sort_keys=True)
            output.write("\n")
        emit({"event": "complete", "comparison_count": len(rows), "passing_pairs": admissible})


if __name__ == "__main__":
    main()
