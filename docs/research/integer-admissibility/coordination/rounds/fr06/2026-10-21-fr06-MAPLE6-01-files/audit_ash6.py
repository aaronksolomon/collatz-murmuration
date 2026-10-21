"""Independent finite ASH6/02 reproduction with prefix-composition DP."""

from __future__ import annotations

import hashlib
import json
import runpy
from fractions import Fraction
from functools import cache
from pathlib import Path

ODD_PERIOD = 137528045312
SURPLUS = 80448749305
ROUNDING = 2**32
MASS_FACTOR = Fraction(23343 * 1036078, 5440000 * 2**20 * (2**40 + 1))
ROOT_UNIT_MASS = MASS_FACTOR * 2**71


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


@cache
def compositions(parts: int, surplus: int) -> int:
    if parts == 0:
        return int(surplus == 0)
    if surplus < 0:
        return 0
    return sum(compositions(parts - 1, surplus - last) for last in range(surplus + 1))


@cache
def prefix_inventory(threshold: int, budget: int) -> int:
    if budget < 0:
        return 0
    count = 0
    # parts is the number of complete positive letters strictly before crossing.
    for parts in range((threshold - 1) // 2 + 1):
        maximum_prefix_surplus = min(budget, threshold - 2 * parts - 1)
        if threshold - 2 * (parts + 1) > budget:
            continue
        count += sum(
            compositions(parts, excess)
            for excess in range(maximum_prefix_surplus + 1)
        )
    return count


def ceiling(value: Fraction) -> int:
    quotient, remainder = divmod(value.numerator, value.denominator)
    return quotient + int(remainder != 0)


def upward(value: Fraction) -> Fraction:
    return Fraction(ceiling(value * ROUNDING), ROUNDING)


def secant(phase: Fraction) -> Fraction:
    return (
        1 - Fraction(4, 7) * phase
        if 2 * phase <= 1
        else Fraction(13, 14) - Fraction(3, 7) * phase
    )


def independent_row(length: int, band: int) -> dict[str, object]:
    adaptive = Fraction(0)
    positional = Fraction(0)
    baseline = Fraction(0)
    viable_mixed: list[list[int]] = []
    largest_multiplicity = 1
    for initial_run in range(1, 48):
        quotient, remainder = divmod((initial_run + length) * SURPLUS, ODD_PERIOD)
        phase = Fraction(ODD_PERIOD - remainder, ODD_PERIOD)
        slope_bound = secant(phase)
        cone_budget = (3 * initial_run + 29 - 2 * length) // 5
        for height in range(10):
            stop = min(height + band, initial_run + 2 * length)
            threshold = stop - initial_run
            multiplicity = 2 ** (height + band - stop)
            low_budget = min(cone_budget, height + quotient - length)
            high_budget = min(cone_budget, height + quotient + 1 - length)
            low_count = prefix_inventory(threshold, low_budget)
            extra_count = prefix_inventory(threshold, high_budget) - low_count
            require(extra_count >= 0, "Nested code sets failed")
            if length >= 34:
                old_precision = 72 if length == 34 else band
                old_threshold = height + old_precision - initial_run
                old_lifts = 2 ** (band - old_precision)
                old_low = prefix_inventory(old_threshold, low_budget)
                old_high = prefix_inventory(old_threshold, high_budget)
                baseline += Fraction(old_lifts, 2**height) * (
                    old_low + slope_bound * (old_high - old_low)
                )
            if low_count + extra_count == 0:
                continue
            largest_multiplicity = max(largest_multiplicity, multiplicity)
            if multiplicity > 1:
                viable_mixed.append([initial_run, height, stop, multiplicity, low_count, extra_count])
            adaptive += Fraction(multiplicity, 2**height) * (low_count + slope_bound * extra_count)
            if length >= 34:
                ordinary = sum(
                    (upward(Fraction(multiplicity, multiplicity + index)) for index in range(multiplicity)),
                    Fraction(0),
                )
                phase_floor = (1 + Fraction(2, 3) * phase) / (1 + Fraction(1, 2**40))
                high_lifts = ceiling(multiplicity * (2 - phase_floor))
                require(1 <= high_lifts <= multiplicity, "Invalid high-only lift count")
                high_harmonic = sum(
                    (
                        upward(1 / (phase_floor + Fraction(index, multiplicity)))
                        for index in range(high_lifts)
                    ),
                    Fraction(0),
                )
                high_weight = min(multiplicity * slope_bound, high_harmonic)
                positional += Fraction(1, 2**height) * (
                    low_count * ordinary + extra_count * high_weight
                )
    used = positional if length >= 34 else adaptive
    row: dict[str, object] = {
        "ell": length,
        "J": band,
        "adaptive": str(adaptive),
        "positional": str(positional) if length >= 34 else None,
        "fr05_baseline": str(baseline) if length >= 34 else None,
        "used": str(used),
        "cutoff_over_2pow71": str((1 + used) / ROOT_UNIT_MASS),
        "full_band_excluded": 1 + used <= MASS_FACTOR * 2 ** (band - 1),
        "max_K": largest_multiplicity,
        "mixed_strata": viable_mixed,
    }
    if length >= 34:
        require(positional <= adaptive, "Rounded positional bound lost dominance")
        if length >= 35 or band == 72:
            require(adaptive == baseline, "Uniform-stop baseline disagreement")
    return row


def main() -> None:
    artifact_dir = Path(__file__).resolve().parent
    peer_code = artifact_dir.parent / "2026-10-21-fr06-ASH6-01-files" / "mixed_capacity_v2.py"
    peer_bytes = peer_code.read_bytes()
    normalized_peer_hash = hashlib.sha256(peer_bytes.rstrip(b"\n") + b"\n").hexdigest()
    require(
        normalized_peer_hash == "4c8ee28e342da7d2f7b28c4763ccf76543b2f12ace4e3b50910be6e804572ca8",
        "Published peer source hash mismatch after mirror newline normalization",
    )
    peer = runpy.run_path(str(peer_code), run_name="ash6_reviewed_definitions")
    stream_path = artifact_dir / "ash6_audit.jsonl"
    final_path = artifact_dir / "ash6_audit.json"
    if stream_path.exists() or final_path.exists():
        raise FileExistsError("Existing evidence must be preserved")
    rows: list[dict[str, object]] = []
    with stream_path.open("x", encoding="utf-8") as stream:
        for length in range(31, 41):
            for band in range(72, 76):
                row = independent_row(length, band)
                author = peer["one_row"](length, band)
                require(row["adaptive"] == author["B_adaptive"], f"Adaptive mismatch {(length, band)}")
                require(row["max_K"] == author["max_K"], f"Multiplicity mismatch {(length, band)}")
                require(len(row["mixed_strata"]) == author["nonuniform_stop_strata"], "Mixed-stop count mismatch")
                if length >= 34:
                    require(row["positional"] == author["B_positional_outer"], "Positional mismatch")
                    require(row["fr05_baseline"] == author["B_FR05_best_valid"], "FR05 mismatch")
                row["matches_published_algorithm"] = True
                stream.write(json.dumps(row, sort_keys=True) + "\n")
                stream.flush()
                rows.append(row)
                print(json.dumps({"ell": length, "J": band, "match": True}), flush=True)
    indexed = {(row["ell"], row["J"]): row for row in rows}
    anchors = (
        (32, 75, "adaptive", "8851717082969595534341/61612564299776"),
        (33, 75, "adaptive", "7164636441121534179869/61612564299776"),
        (34, 75, "adaptive", "2899384173399510922025/30806282149888"),
        (34, 75, "positional", "389030998577834535823684552569/4134749198284922814464"),
        (34, 75, "fr05_baseline", "2390164644104456904351/7701570537472"),
    )
    for length, band, field, expected in anchors:
        require(Fraction(indexed[length, band][field]) == Fraction(expected), "Published anchor mismatch")
    require(len(indexed[34, 75]["mixed_strata"]) == 6, "Expected six viable mixed-stop strata")
    numerators = {32: 15779, 33: 12772, 34: 10334, 35: 8361, 36: 5027, 37: 4067, 38: 2460, 39: 1481, 40: 1193}
    global_ceilings: list[dict[str, object]] = []
    for length in range(31, 41):
        surviving: list[tuple[Fraction, int]] = []
        old_surviving: list[Fraction] = []
        for band in range(72, 76):
            cutoff = Fraction(indexed[length, band]["cutoff_over_2pow71"])
            if cutoff > 2 ** (band - 72):
                surviving.append((min(Fraction(2 ** (band - 71)), cutoff), band))
            if length >= 34:
                old_cutoff = (1 + Fraction(indexed[length, band]["fr05_baseline"])) / ROOT_UNIT_MASS
                if old_cutoff > 2 ** (band - 72):
                    old_surviving.append(min(Fraction(2 ** (band - 71)), old_cutoff))
        require(bool(surviving), "Unexpected full selected-length exclusion")
        last_cutoff, active_band = max(surviving)
        if length in numerators:
            require(last_cutoff < Fraction(numerators[length], 1000), "Published root ceiling failed")
        else:
            require(last_cutoff == 16, "Length31 nonfiring control failed")
        global_ceilings.append({
            "ell": length,
            "active_band": active_band,
            "largest_surviving_cutoff": str(last_cutoff),
            "display_decimal": f"{float(last_cutoff):.9f}",
            "accepted_coarse_numerator_over_1000": numerators.get(length),
            "old_exact_global_cutoff": str(max(old_surviving)) if old_surviving else None,
            "old_exact_global_display": f"{float(max(old_surviving)):.9f}" if old_surviving else None,
            "coarse_ceiling_stronger_than_old_exact": (
                Fraction(numerators[length], 1000) < max(old_surviving)
                if old_surviving and length in numerators
                else None
            ),
        })
    evidence = {
        "status": "completed; all exact arithmetic comparisons passed",
        "rows": rows,
        "global_ceilings": global_ceilings,
        "source_strata": 18800,
        "published_fraction_anchors": len(anchors),
        "peer_code_sha256_local": hashlib.sha256(peer_code.read_bytes()).hexdigest(),
        "peer_code_sha256_published_normalized": normalized_peer_hash,
        "inventory_method": "independent prefix-composition dynamic programming",
    }
    final_path.write_text(json.dumps(evidence, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "complete", "rows": len(rows), "anchors": len(anchors), "ceilings": 9}), flush=True)


if __name__ == "__main__":
    main()
