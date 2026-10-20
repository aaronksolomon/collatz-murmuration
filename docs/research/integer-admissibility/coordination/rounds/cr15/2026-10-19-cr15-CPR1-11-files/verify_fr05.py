"""Independent finite arithmetic check of the existing M17 certificate."""

import hashlib
import json
from fractions import Fraction
from functools import cache
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
EVIDENCE = ROOT / "docs/research/integer-admissibility/coordination/rounds/fr05/2026-10-18-fr05-MAPLE5-03-files"
U, Z = 137528045312, 80448749305


def require(value: bool, message: str) -> None:
    if not value:
        raise ValueError(message)


@cache
def count_stops(length: int, budget: int) -> int:
    # Enumerate only stopping position and preceding surplus total, independently
    # of the saved implementation's closed binomial sum.
    total = 0
    for previous in range((length + 1) // 2):
        for surplus in range(max(0, budget + 1)):
            if 2 * previous + surplus < length and max(surplus, length - 2 * (previous + 1)) <= budget:
                total += int(surplus == 0) if previous == 0 else comb(surplus + previous - 1, previous - 1)
    return total


@cache
def capacity(ell: int, precision: int) -> Fraction:
    total = Fraction()
    for run in range(1, 48):
        k, rem = divmod((run + ell) * Z, U)
        v = Fraction(U - rem, U)
        beta = 1 - Fraction(4, 7) * v if 2 * v <= 1 else Fraction(13, 14) - Fraction(3, 7) * v
        cone = (3 * run + 29 - 2 * ell) // 5
        for height in range(10):
            low = min(cone, height + k - ell)
            high = min(cone, height + k + 1 - ell)
            total += Fraction(1, 2**height) * (
                (1 - beta) * count_stops(height + precision - run, low)
                + beta * count_stops(height + precision - run, high)
            )
    return total


def main() -> None:
    cert_path = EVIDENCE / "root_source_capacity.json"
    cert = json.loads(cert_path.read_text())
    script_sha = hashlib.sha256((EVIDENCE / "root_source_capacity.py").read_bytes()).hexdigest()
    require(script_sha == cert["script_sha256"], "Source script fingerprint mismatch")

    def rat(item: dict[str, int | str]) -> Fraction:
        return Fraction(int(item["numerator"]), int(item["denominator"]))

    c0 = Fraction(23343 * 1036078, 5440000 * 2**20 * (2**40 + 1))
    alpha = c0 * 2**71
    require(alpha == rat(cert["baseline_c0_times_2^71"]), "Base source lower mismatch")
    checks = 0
    for row in cert["rows"]:
        ell, band = row["selected_length"], row["root_band_J"]
        direct, fixed = capacity(ell, band), capacity(ell, 72)
        failures = []
        for run in range(1, 48):
            count = ((run + ell) * Z) // U
            cone = (3 * run + 29 - 2 * ell) // 5
            for height in range(10):
                high = min(cone, height + count + 1 - ell)
                for surplus in range(max(0, high + 1)):
                    if run + 2 * ell + surplus < height + band:
                        failures.append(
                            {
                                "run": run,
                                "height": height,
                                "surplus": surplus,
                                "exponent": run + 2 * ell + surplus,
                                "required": height + band,
                            }
                        )
        require(row["direct_valid"] == (not failures), "Physical capture validity mismatch")
        require(row["uniform_capture_failures"] == failures, "Physical capture failures mismatch")
        require(direct == rat(row["B_direct"]), f"Direct capacity mismatch {ell, band}")
        require(fixed == rat(row["fixed72_B"]), f"Fixed capacity mismatch {ell, band}")
        fixed_upper = 1 + 2 ** (band - 72) * fixed
        require(fixed_upper == rat(row["fixed72_upper"]), "Fixed upper mismatch")
        used = min(fixed_upper, 1 + direct) if row["direct_valid"] else fixed_upper
        require(used == rat(row["used_upper"]), "Used upper mismatch")
        require(rat(row["root_threshold"]) == used / c0, "Root threshold mismatch")
        if 41 <= ell <= 44:
            require(1 + fixed < 9000000 < alpha, "Selected-class contradiction failed")
        checks += 1
    controls = {
        44: Fraction(634391158453785979889, 61612564299776),
        45: Fraction(125292584731082421473, 15403141074944),
        46: Fraction(49363946710860102891, 7701570537472),
    }
    require(all(capacity(ell, 75) == v for ell, v in controls.items()), "Adopted controls mismatch")
    report = {
        "status": "PASS",
        "saved_rows_checked": checks,
        "independent_inventory_arguments": count_stops.cache_info().currsize,
        "adopted_controls_checked": 3,
        "selected_classes_excluded": [41, 42, 43, 44],
        "script_sha256": script_sha,
        "certificate_sha256": hashlib.sha256(cert_path.read_bytes()).hexdigest(),
        "frozen_script_executed": False,
        "new_research_cases": 0,
    }
    (Path(__file__).parent / "fr05-verification.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
