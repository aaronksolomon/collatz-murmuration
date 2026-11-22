"""Exact, fixed LR01 ZIRCON1 arithmetic and native-control checks."""
from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path
import platform
from typing import Any

ROOT = Path(__file__).resolve().parent
BAND = 1 << 20


def rat(value: Fraction) -> dict[str, int | float]:
    return {
        "numerator": value.numerator,
        "denominator": value.denominator,
        "display_float": float(value),
    }


def record(name: str, passed: bool, payload: Any) -> None:
    row = {"check": name, "passed": passed, "payload": payload}
    with (ROOT / "checks.jsonl").open("a", encoding="utf-8") as output:
        output.write(json.dumps(row, sort_keys=True) + "\n")
        output.flush()
    print(json.dumps({"check": name, "passed": passed}), flush=True)
    if not passed:
        raise ValueError(f"Fixed check failed: {name}")


def trajectory(start: int, steps: int) -> list[int]:
    if not (0 <= steps <= 32 and start > 2):
        raise ValueError("Outside preregistered fixed-path domain")
    values = [start]
    for _ in range(steps):
        value = values[-1]
        values.append((3 * value + 1) // 2 if value & 1 else value // 2)
    return values


def odd_rank_data(values: list[int]) -> dict[str, Any]:
    if len(set(values)) != len(values) or not all(v > 2 for v in values):
        raise ValueError("Record control is not distinct above two")
    odd = [v for v in values if v & 1]
    ordered = sorted(odd)
    rank = {v: j for j, v in enumerate(ordered)}
    sigma = {rank[a]: rank[b] for a, b in zip(odd, odd[1:])}
    internal = []
    boundary = []
    for j in range(len(ordered) - 1):
        if j not in sigma or j + 1 not in sigma:
            boundary.append(j)
        elif sigma[j + 1] != sigma[j] + 1:
            internal.append(j)
    return {
        "odd_states": odd,
        "sorted_odd_states": ordered,
        "defined_rank_map": sigma,
        "internal_breaks": internal,
        "terminal_boundary_gaps": boundary,
        "shortcut_word": "".join(str(v & 1) for v in values[:-1]),
        "shortcut_steps": len(values) - 1,
        "odd_sources": sum(v & 1 for v in values[:-1]),
        "minimum": min(values),
        "endpoint": values[-1],
        "all_states": values,
    }


def main() -> None:
    results: dict[str, Any] = {"python": platform.python_version()}
    high = Fraction(102, BAND)
    large_d = (1 + Fraction(5, 4 * 977)) / 2048 + high
    record("d_at_least_9", large_d < Fraction(7, 10000), rat(large_d))
    cases = {}
    for d in (5, 6, 7, 8):
        lower_m = (BAND + 1) * Fraction(2, 3) ** (d + 1) - 1
        upper_log = Fraction(146, d + 1) / lower_m + high
        cases[str(d)] = {"m_strict_lower": rat(lower_m), "log_bound": rat(upper_log)}
        record(f"d_{d}", upper_log < Fraction(7, 10000), cases[str(d)])
    results["log_correction_cases"] = {"d_at_least_9": rat(large_d), **cases}
    fixed = {
        "d_at_least_5": (BAND + 1) * 2**5 > 96080 * 3**5,
        "root_below_MA": 3 * 96079 + 1 < 2 * 191069,
        "odd_future_bound": 2**241 < 3**153,
        "row_separation": 1000 * 2**485 > 1001 * 3**306,
        "exp_upper_vs_requirement": Fraction(10000, 9993) < Fraction(4003, 4000),
    }
    for name, okay in fixed.items():
        record(name, okay, {})
    results["fixed_integer_checks"] = fixed
    theta = Fraction(3**306, 2**485)
    required = (1 - (1 - theta) / 4) / theta
    results["quarter_alignment_correction_minimum"] = rat(required)
    results["unbroken_low_rank_correction_upper"] = rat(Fraction(10000, 9993))

    witnesses = {}
    ascent = trajectory(32767, 9)
    ascent_data = odd_rank_data(ascent)
    record(
        "pure_ascent_32767",
        ascent[-2] <= BAND < ascent[-1]
        and all(v & 1 for v in ascent)
        and ascent_data["internal_breaks"] == [],
        ascent_data,
    )
    witnesses["ascent_32767"] = ascent_data

    attached = trajectory(8284501, 25)
    recovery = attached[10:]
    joined_data = odd_rank_data(attached)
    recovery_data = odd_rank_data(recovery)
    expected_odd = [
        24271, 36407, 54611, 81917, 30719, 46079, 69119,
        103679, 155519, 233279, 349919, 524879, 787319, 1180979,
    ]
    record(
        "two_chain_attached_24271",
        attached[10] == 24271
        and recovery_data["odd_states"] == expected_odd
        and recovery_data["internal_breaks"] == [5, 6]
        and recovery_data["terminal_boundary_gaps"] == [12]
        and max(expected_odd[:-1]) <= BAND < expected_odd[-1]
        and joined_data["minimum"] == 24271
        and joined_data["odd_sources"] == 14,
        {"full_attached": joined_data, "recovery": recovery_data},
    )
    witnesses["attached_24271"] = {"full_attached": joined_data, "recovery": recovery_data}
    for parameter in (0, 1, 23):
        control = trajectory(719 + 1024 * parameter, 9)
        data = odd_rank_data(control)
        expected = [
            719 + 1024 * parameter, 1079 + 1536 * parameter,
            1619 + 2304 * parameter, 2429 + 3456 * parameter,
            911 + 1296 * parameter, 1367 + 1944 * parameter,
            2051 + 2916 * parameter, 3077 + 4374 * parameter,
        ]
        record(
            f"two_chain_parameter_{parameter}",
            data["odd_states"] == expected
            and data["internal_breaks"] == [5]
            and data["terminal_boundary_gaps"] == [6]
            and data["shortcut_word"] == "111100111",
            data,
        )
        witnesses[f"two_chain_t_{parameter}"] = data
    results["witnesses"] = witnesses
    results["status"] = "all preregistered fixed checks passed"
    (ROOT / "fixed_checks.json").write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": results["status"], "result_file": "fixed_checks.json"}), flush=True)


if __name__ == "__main__":
    main()

