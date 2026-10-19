"""One preregistered exact source-capacity comparison; see adjacent run.md."""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from math import comb
from pathlib import Path
import platform


U = 137528045312
Z = 80448749305
LENGTHS = tuple(range(34, 47))
BANDS = (72, 73, 74, 75)
C0 = Fraction(23343 * 1036078, 5440000 * 2**20 * (2**40 + 1))
CONTROLS = {
    44: Fraction(634391158453785979889, 61612564299776),
    45: Fraction(125292584731082421473, 15403141074944),
    46: Fraction(49363946710860102891, 7701570537472),
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=None)
def inventory(length: int, budget: int) -> int:
    if budget < 0:
        return 0
    lower = max(1, -(-(length - budget) // 2))
    upper = (length + 1) // 2
    result = sum(
        comb(min(budget, length - 2 * j + 1) + j - 1, j - 1)
        for j in range(lower, upper + 1)
    )
    # A separate sum over prior surplus and stopping position, without
    # enumerating any exponent words, representatives, roots or trajectories.
    other = 0
    for j in range(1, upper + 1):
        previous_letters = j - 1
        for surplus in range(budget + 1):
            if 2 * previous_letters + surplus >= length:
                continue
            if max(surplus, length - 2 * j) > budget:
                continue
            if previous_letters == 0:
                other += int(surplus == 0)
            else:
                other += comb(surplus + previous_letters - 1, previous_letters - 1)
    require(result == other, f"Inventory mismatch at {(length, budget)}")
    return result


def weight_line(value: Fraction) -> Fraction:
    if value <= Fraction(1, 2):
        return 1 - Fraction(4, 7) * value
    return Fraction(13, 14) - Fraction(3, 7) * value


def capacity(ell: int, band: int) -> tuple[Fraction, list[dict[str, int]]]:
    result = Fraction(0)
    failures = []
    for run in range(1, 48):
        packet_length = run + ell
        count, residue = divmod(packet_length * Z, U)
        beta_bound = weight_line(Fraction(U - residue, U))
        cone_budget = (3 * run + 29 - 2 * ell) // 5
        for height in range(10):
            low = min(cone_budget, height + count - ell)
            high = min(cone_budget, height + count + 1 - ell)
            n_low = inventory(height + band - run, low)
            n_high = inventory(height + band - run, high)
            require(n_low <= n_high, "Nested budget inventory reversed")
            result += Fraction(1, 2**height) * (
                beta_bound * n_high + (1 - beta_bound) * n_low
            )
            for surplus in range(high + 1):
                exponent = run + 2 * ell + surplus
                if exponent < height + band:
                    failures.append({
                        "run": run, "height": height, "surplus": surplus,
                        "exponent": exponent, "required": height + band,
                    })
    return result, failures


def rational(value: Fraction) -> dict[str, int | str]:
    return {"numerator": value.numerator, "denominator": value.denominator,
            "fraction": str(value)}


def decimal_floor(value: Fraction, places: int = 6) -> str:
    scale = 10**places
    whole = value.numerator * scale // value.denominator
    return f"{whole // scale}.{whole % scale:0{places}d}"


def main() -> None:
    here = Path(__file__).resolve().parent
    output = here / "root_source_capacity.json"
    require(not output.exists(), "Frozen one-run output already exists")
    raw: dict[tuple[int, int], tuple[Fraction, list[dict[str, int]]]] = {}
    for ell in LENGTHS:
        for band in BANDS:
            raw[ell, band] = capacity(ell, band)
    for ell, expected in CONTROLS.items():
        require(raw[ell, 75][0] == expected, f"Adopted control {ell} failed")
    require(all(not raw[ell, 72][1] for ell in LENGTHS),
            "Fixed-72 uniform capture failed")
    rows = []
    lines = ["ell J direct_valid B_direct U_used threshold_x_over_2^71 class"]
    for ell in LENGTHS:
        base = raw[ell, 72][0]
        for band in BANDS:
            direct, failures = raw[ell, band]
            multiplier = 2 ** (band - 72)
            coarse_upper = 1 + multiplier * base
            direct_upper = None if failures else 1 + direct
            used = min(coarse_upper, direct_upper) if direct_upper is not None else coarse_upper
            threshold = used / C0
            lower = 2 ** (band - 1)
            upper = 2**band
            status = ("empty" if threshold <= lower else
                      "partly_excluded" if threshold < upper else "unexcluded")
            row = {
                "selected_length": ell, "root_band_J": band,
                "control_only": ell > 44,
                "B_direct": rational(direct), "direct_valid": not failures,
                "uniform_capture_failures": failures,
                "fixed72_B": rational(base), "fixed72_multiplier": multiplier,
                "fixed72_upper": rational(coarse_upper),
                "direct_upper": None if direct_upper is None else rational(direct_upper),
                "used_upper": rational(used), "root_threshold": rational(threshold),
                "threshold_over_2^71": rational(threshold / 2**71),
                "threshold_over_2^71_decimal_floor": decimal_floor(threshold / 2**71),
                "class_disposition": status,
            }
            rows.append(row)
            lines.append(f"{ell} {band} {not failures} {decimal_floor(direct)} "
                         f"{decimal_floor(used)} {decimal_floor(threshold / 2**71)} {status}")
    payload = {
        "status": "candidate exact arithmetic; semantic review required",
        "domain": {"lengths": list(LENGTHS), "bands": list(BANDS),
                   "runs": [1, 47], "heights": [0, 9]},
        "python": platform.python_version(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "source_FR03_blob": "d8d37cefd34418db592c8c6b9101618cac0e3e46",
        "c0": rational(C0), "baseline_c0_times_2^71": rational(C0 * 2**71),
        "inventory_cache": inventory.cache_info()._asdict(),
        "all_three_adopted_controls_equal": True,
        "rows": rows,
    }
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    log = "\n".join(lines) + "\n"
    (here / "root_source_capacity.txt").write_text(log, encoding="utf-8")
    print(log, end="")
    print("JSON SHA-256", hashlib.sha256(output.read_bytes()).hexdigest())
    print("Inventory cache", inventory.cache_info())


if __name__ == "__main__":
    main()
