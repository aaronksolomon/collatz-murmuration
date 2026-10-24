"""Bounded SR01 actual-prefix comparison; exact arithmetic, standard library."""

from __future__ import annotations

import json
import math
import platform
import signal
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

N = 65
U = 41
Z = N - U
D = 2**N - 3**U
BASE = Path(__file__).resolve().parent


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def fraction_pair(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def numerator(word: list[int]) -> int:
    value = 0
    for j, bit in enumerate(word):
        value = (3 if bit else 1) * value + bit * 2**j
    return value


def inspect_start(m: int) -> dict:
    states = [m]
    bits: list[int] = []
    odd_counts = [0]
    descent = None
    parity_failure = None
    product_failure = None
    product_failure_data = None
    early_return = None
    for j in range(1, N + 1):
        bit = states[-1] % 2
        bits.append(bit)
        states.append(step(states[-1]))
        s = odd_counts[-1] + bit
        odd_counts.append(s)
        x = states[-1]
        if descent is None and x < m:
            descent = j
        if parity_failure is None and (s > U or j - s > Z):
            parity_failure = j
        if early_return is None and j < N and x == m:
            early_return = j
        if product_failure is None and s <= U:
            left = 2**j * 3 ** (U - s) * x
            right = 2**N * m
            failed = left >= right if s < U else left != right
            if failed:
                product_failure = j
                product_failure_data = {
                    "j": j, "s_j": s, "x_j": x,
                    "left": left, "right": right,
                    "requirement": "strictly_less" if s < U else "equal",
                }
        prefix_rho = numerator(bits)
        require(2**j * x == 3**s * m + prefix_rho,
                f"affine prefix check failed at {m}, {j}")

    row = {
        "m": m, "states": states, "word": "".join(map(str, bits)),
        "odd_counts": odd_counts, "odd_count": odd_counts[-1],
        "first_descent": descent, "first_parity_budget_failure": parity_failure,
        "first_product_budget_failure": product_failure,
        "product_failure_data": product_failure_data,
        "first_early_return": early_return, "endpoint": states[-1],
        "return_defect": states[-1] - m,
        "target_accepted": (
            states[-1] == m and odd_counts[-1] == U and early_return is None
            and len(set(states[:-1])) == N and min(states[:-1]) == m
        ),
    }
    if odd_counts[-1] == U:
        rho = numerator(bits)
        fixed = Fraction(rho, D)
        defect = states[-1] - m
        require(fixed - m == Fraction(2**N * defect, D), "return lattice")
        require(fixed.denominator == D // math.gcd(D, defect), "denominator")
        row["same_row_fixed_point"] = fraction_pair(fixed)
        row["same_row_fixed_point_offset"] = fraction_pair(fixed - m)
        row["rho"] = rho
    return row


def rational_control() -> dict:
    word = [1] * U + [0] * Z
    rho = numerator(word)
    root = Fraction(rho, D)
    require(rho == 3**U - 2**U, "one-run numerator")
    states = [root]
    for bit in word:
        x = states[-1]
        require(x.denominator % 2 == 1, "rational denominator not odd")
        require(x.numerator % 2 == bit, "rational native parity")
        states.append((3 * x + 1) / 2 if bit else x / 2)
    odd_states = states[:U]
    product = math.prod(1 + Fraction(1, 3) / x for x in odd_states)
    require(states[-1] == root, "rational return")
    require(len(set(states[:-1])) == N, "rational least period")
    require(min(states[:-1]) == root, "rational global minimum")
    require(86 < root < 87, "rational minimum interval")
    require(product == Fraction(2**N, 3**U), "rational product")
    require(all(x >= root + 2 * j for j, x in enumerate(odd_states)),
            "rational numerical odd spacing")
    require(root.denominator > 1, "control unexpectedly integral")
    require(D > 2**Z - 1, "one-run divisor obstruction")
    require(2**11 - 1 > 1152, "entrance cylinder does not miss window")
    return {
        "word": "".join(map(str, word)), "rho": rho, "D": D,
        "root": fraction_pair(root),
        "root_mod_12": (root.numerator * pow(root.denominator, -1, 12)) % 12,
        "states": [fraction_pair(x) for x in states],
        "minimum": fraction_pair(min(states[:-1])),
        "minimum_odd_spacing": fraction_pair(min(
            odd_states[j + 1] - odd_states[j] for j in range(U - 1))),
        "period": N, "odd_count": U, "denominator": root.denominator,
        "first_11_odd_least_integer_entrance": 2**11 - 1,
        "full_odd_run_least_integer_entrance": 2**U - 1,
        "all_native_parities_checked": True,
    }


def first_at_most(value: int | None, j: int) -> bool:
    return value is not None and value <= j


def main() -> None:
    signal.alarm(30)
    require(step(1) == 2 and step(2) == 1, "trivial orbit control")
    ceiling = 1 + Fraction(2 * U, 1) / (Fraction(2**N, 3**U) ** 6 - 1)
    strict_integer_ceiling = (ceiling.numerator - 1) // ceiling.denominator
    require(strict_integer_ceiling == 1152, "minimum ceiling")
    starts = [m for m in range(2, 1153) if m % 12 in (7, 11)]
    require(len(starts) == 192, "carrier count")
    rows: list[dict] = []
    with (BASE / "prefixes.jsonl").open("x", encoding="utf-8") as out, (
        BASE / "run.log"
    ).open("x", encoding="utf-8") as log:
        def progress(message: str) -> None:
            print(message, flush=True)
            print(message, file=log, flush=True)
        progress(f"start {datetime.now(timezone.utc).isoformat()} Python {platform.python_version()}")
        for index, m in enumerate(starts, 1):
            row = inspect_start(m)
            out.write(json.dumps(row, separators=(",", ":")) + "\n")
            out.flush()
            rows.append(row)
            if index % 16 == 0:
                progress(f"completed {index}/192 starts; {index * N}/12480 shortcut steps")
        control = rational_control()
        checkpoints = []
        for j in (0, 5, 10, 15, 20, 30, 40, 50, 60, 64, 65):
            no_min = [r for r in rows if not first_at_most(r["first_descent"], j)]
            no_min_parity = [r for r in no_min if not first_at_most(r["first_parity_budget_failure"], j)]
            joint = [r for r in no_min_parity if not first_at_most(r["first_product_budget_failure"], j)]
            checkpoints.append({
                "j": j, "minimum_survivors": len(no_min),
                "minimum_parity_survivors": len(no_min_parity),
                "all_three_survivors": len(joint),
                "product_additional_rejections": [r["m"] for r in no_min_parity
                    if first_at_most(r["first_product_budget_failure"], j)],
            })
        summary = {
            "status": "completed", "python": platform.python_version(),
            "n": N, "u": U, "z": Z, "D": D, "carrier_count": len(rows),
            "strict_integer_minimum_ceiling": strict_integer_ceiling,
            "branch_evaluations": N * len(rows),
            "accepted_targets": [r["m"] for r in rows if r["target_accepted"]],
            "odd_count_distribution": dict(sorted(Counter(r["odd_count"] for r in rows).items())),
            "never_descended_within_65": [r["m"] for r in rows if r["first_descent"] is None],
            "parity_budget_survivors": [r["m"] for r in rows if r["first_parity_budget_failure"] is None],
            "product_budget_survivors": [r["m"] for r in rows if r["first_product_budget_failure"] is None],
            "product_strictly_first": [r["m"] for r in rows
                if r["first_product_budget_failure"] is not None
                and r["first_product_budget_failure"] < (r["first_descent"] or N + 1)
                and r["first_product_budget_failure"] < (r["first_parity_budget_failure"] or N + 1)],
            "same_row_itineraries": [
                {key: r[key] for key in ("m", "endpoint", "return_defect", "first_descent",
                    "same_row_fixed_point", "same_row_fixed_point_offset")}
                for r in rows if r["odd_count"] == U],
            "checkpoints": checkpoints, "rational_control": control,
        }
        with (BASE / "summary.json").open("x", encoding="utf-8") as output:
            json.dump(summary, output, indent=2)
            output.write("\n")
        progress(f"complete: target hits={len(summary['accepted_targets'])}; "
                 f"same-row itineraries={len(summary['same_row_itineraries'])}")
        print(json.dumps({k: v for k, v in summary.items()
            if k != "rational_control"}, indent=2), flush=True)
    signal.alarm(0)


if __name__ == "__main__":
    main()
