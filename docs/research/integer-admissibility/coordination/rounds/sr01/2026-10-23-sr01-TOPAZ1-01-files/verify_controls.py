"""Independent exact validation of TOPAZ1's saved, preregistered 25 controls.

This checker does not import controls.py. It reconstructs words from zero gaps,
solves each rational fixed point by composing Fraction-valued branch maps on
zero and one, and verifies integer cylinders by direct parity lifting and
bounded actual-prefix propagation. It writes no files; capture stdout as the
validation receipt. No additional words, rows, or trajectory domain are used.
"""

from __future__ import annotations

import hashlib
import json
import time
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
N = 65
U = 41
Z = 24
D = 2**N - 3**U
CAP = 1152
MAX_SECONDS = 30


def check(condition: bool, label: str) -> None:
    if not condition:
        raise ValueError(label)


def exact_pair(value: Fraction) -> list[int]:
    return [value.numerator, value.denominator]


def apply_branches(start: Fraction, bits: list[int]) -> Fraction:
    value = start
    for bit in bits:
        value = value / 2 if bit == 0 else (3 * value + 1) / 2
    return value


def actual_step(value: int) -> int:
    return value // 2 if value % 2 == 0 else (3 * value + 1) // 2


def has_prefix(start: int, bits: list[int]) -> bool:
    value = start
    for bit in bits:
        if value % 2 != bit:
            return False
        value = actual_step(value)
    return True


def declared_words() -> dict[str, tuple[list[int], list[int]]]:
    """Reconstruct the declared family by modifying zero-gap counts."""
    mechanical_gaps = [((t + 1) * Z) // U - (t * Z) // U for t in range(U)]
    gap_words: list[tuple[str, list[int], list[int]]] = [
        ("mechanical", mechanical_gaps, [0] * (U + 1))
    ]
    for t in range(1, U):
        if mechanical_gaps[t - 1] == 0:
            continue
        gaps = mechanical_gaps.copy()
        gaps[t - 1] -= 1
        gaps[t] += 1
        bridge = [0] * (U + 1)
        bridge[t] = 1
        gap_words.append((f"singleton-{t:02d}", gaps, bridge))
    gap_words.append(("grouped", [0] * (U - 1) + [Z], [t * Z // U for t in range(U)] + [0]))
    result: dict[str, tuple[list[int], list[int]]] = {}
    for name, gaps, bridge in gap_words:
        bits = [bit for gap in gaps for bit in [1] + [0] * gap]
        check(len(bits) == N and sum(bits) == U, f"family row: {name}")
        check(all(g >= 0 for g in gaps), f"negative gap: {name}")
        check(bridge[0] == bridge[-1] == 0, f"bridge endpoints: {name}")
        check(all(gaps[t] == mechanical_gaps[t] + bridge[t] - bridge[t + 1] for t in range(U)), f"bridge/gap crosswalk: {name}")
        result[name] = (bits, bridge)
    check(len(result) == 25, "declared family must contain 25 distinct named controls")
    check(len({tuple(bits) for bits, _ in result.values()}) == 25, "duplicate rooted control words")
    return result


def verify_profile(record: dict[str, Any], bits: list[int], bridge: list[int], carrier: list[int]) -> dict[str, Any]:
    name = record["name"]
    check(record["bridge"] == bridge, f"bridge: {name}")
    check(record["word"] == "".join(map(str, bits)), f"word: {name}")
    check(record["positions"] == [j for j, bit in enumerate(bits) if bit], f"positions: {name}")

    # Compose the maps directly, without the generator's numerator recurrence.
    intercept = apply_branches(Fraction(0), bits)
    slope = apply_branches(Fraction(1), bits) - intercept
    check(slope == Fraction(3**U, 2**N), f"full slope: {name}")
    root = intercept / (1 - slope)
    affine_numerator = intercept * 2**N
    check(affine_numerator.denominator == 1, f"affine numerator integral: {name}")
    check(record["rho"] == affine_numerator.numerator, f"affine numerator: {name}")
    check(record["root"] == exact_pair(root), f"root: {name}")
    check(record["root_floor"] == root.numerator // root.denominator, f"root floor: {name}")

    profile = []
    value = root
    for j, bit in enumerate(bits):
        profile.append(value)
        check(value > 0, f"positive phase {name}:{j}")
        check(value.denominator % 2 == 1, f"odd denominator {name}:{j}")
        check(value.numerator % 2 == bit, f"native rational parity {name}:{j}")
        value = value / 2 if bit == 0 else (3 * value + 1) / 2
    check(value == root, f"rational closure: {name}")
    check(len(set(profile)) == N, f"distinct rational states: {name}")
    check(record["least_period"] == N, f"least period: {name}")
    check(min(profile) == root and profile.index(min(profile)) == record["minimum_phase"] == 0, f"minimum root: {name}")
    check(record["maximum"] == exact_pair(max(profile)), f"maximum: {name}")
    check({value.denominator for value in profile} == {record["denominator"]}, f"phase denominators: {name}")
    scaled = [value * D for value in profile]
    check(all(value.denominator == 1 for value in scaled), f"integral scaled phases: {name}")
    check(record["rotation_numerators"] == [value.numerator for value in scaled], f"rotated numerators: {name}")
    check(record["root_mod_12"] == root.numerator * pow(root.denominator, -1, 12) % 12, f"root modulus12: {name}")

    odd_values = sorted(value for value, bit in zip(profile, bits) if bit)
    spacing = min(b - a for a, b in zip(odd_values, odd_values[1:]))
    check(record["odd_min_spacing"] == exact_pair(spacing), f"odd spacing: {name}")
    check(record["odd_spacing_at_least_two"] == (spacing >= 2), f"spacing boolean: {name}")
    product = Fraction(1)
    for value in odd_values:
        product *= (3 * value + 1) / (3 * value)
    check(product == Fraction(2**N, 3**U) and record["product_identity"] is True, f"odd product: {name}")
    run = next((j for j, bit in enumerate(bits) if bit == 0), N)
    check(record["initial_odd_run"] == run, f"initial odd run: {name}")

    check(len(record["prefixes"]) == N, f"prefix coverage: {name}")
    states = {start: start for start in carrier}
    residue = 0
    first_cap_failure = None
    first_carrier_failure = None
    for length, saved in enumerate(record["prefixes"], start=1):
        prefix = bits[:length]
        check(saved["length"] == length, f"prefix index: {name}:{length}")
        # Each successive parity bit selects exactly one of the two dyadic lifts.
        lifts = [residue, residue + 2 ** (length - 1)]
        matching_lifts = [candidate for candidate in lifts if has_prefix(candidate, prefix)]
        check(len(matching_lifts) == 1, f"unique lifted residue: {name}:{length}")
        residue = matching_lifts[0]
        address = residue or 2**length
        check(saved["address"] == address, f"prefix address: {name}:{length}")
        prefix_intercept = apply_branches(Fraction(0), prefix) * 2**length
        check(prefix_intercept.denominator == 1 and saved["rho"] == prefix_intercept.numerator, f"prefix numerator: {name}:{length}")
        check(saved["ones"] == sum(prefix), f"prefix odd count: {name}:{length}")
        bit = bits[length - 1]
        states = {start: actual_step(value) for start, value in states.items() if value % 2 == bit}
        check(saved["carrier"] == sorted(states), f"actual prefix carrier: {name}:{length}")
        if first_cap_failure is None and address > CAP:
            first_cap_failure = length
        if first_carrier_failure is None and not states:
            first_carrier_failure = length
    check(record["first_cap_failure"] == first_cap_failure, f"first cap failure: {name}")
    check(record["first_carrier_failure"] == first_carrier_failure, f"first carrier failure: {name}")
    check(not states and record["full_prefix_candidates"] == [], f"unexpected full-prefix survivor: {name}")

    if name.startswith("singleton-"):
        t = int(name.split("-")[1])
        expected_loss = 2 ** (N * t // U - 1) * 3 ** (U - t - 1)
        check(record["mechanical_numerator_loss"] == expected_loss, f"singleton loss field: {name}")
        check(gcd(expected_loss, D) == 1, f"singleton unit: {name}")
    return {
        "name": name,
        "root": exact_pair(root),
        "denominator": root.denominator,
        "cancellation": gcd(D, affine_numerator.numerator),
        "first_cap_failure": first_cap_failure,
        "first_carrier_failure": first_carrier_failure,
        "prefixes_checked": N,
        "rational_phases_checked": N,
    }


def main() -> None:
    started = time.monotonic()
    source_paths = [ROOT / "controls.jsonl", ROOT / "summary.json", Path(__file__).resolve()]
    check(D == 420491770248316829, "D constant")
    check(2**19 < 3**12 and 3**41 < 2**65, "exact Farey inequalities")
    check(617 * 3**246 <= 576 * 2**390, "AOP-R2 ceiling arithmetic")
    lines = (ROOT / "controls.jsonl").read_text(encoding="utf-8").splitlines()
    check(len(lines) == 25 and all(lines), "evidence line coverage")
    records = [json.loads(line) for line in lines]
    summary = json.loads((ROOT / "summary.json").read_text(encoding="utf-8"))
    family = declared_words()
    check([r["name"] for r in records] == list(family), "complete ordered family coverage")
    carrier = [12 * k + residue for k in range(96) for residue in (7, 11)]
    results = []
    by_name = {r["name"]: r for r in records}
    for record in records:
        check(time.monotonic() - started < MAX_SECONDS, "validation wall ceiling")
        bits, bridge = family[record["name"]]
        result = verify_profile(record, bits, bridge, carrier)
        results.append(result)
        print(json.dumps({"status": "word_verified", "completed": len(results), **result}, separators=(",", ":")), flush=True)

    mechanical = by_name["mechanical"]
    grouped = by_name["grouped"]
    check(mechanical["rho"] == 364625035073295549935, "mechanical numerator constant")
    check(grouped["rho"] == 3**U - 2**U == 36472994178147530851, "grouped numerator constant")
    lower = Fraction(*grouped["root"])
    upper = Fraction(*mechanical["root"])
    check(86 < lower < 87 and 867 < upper < 868, "minimum endpoint integer comparisons")
    reduced = [x for x in carrier if lower <= x <= upper]
    check(reduced == [12 * k + residue for k in range(7, 72) for residue in (7, 11)], "130-start progression")
    check(len(reduced) == 130 and reduced[0] == 91 and reduced[-1] == 863, "130-start endpoints/count")
    for record in records:
        if record["name"].startswith("singleton-"):
            check(mechanical["rho"] - record["rho"] == record["mechanical_numerator_loss"], f"numerator loss comparison: {record['name']}")
            check(lcm(mechanical["denominator"], record["denominator"]) == D, f"denominator-lcm: {record['name']}")
    cancellations = {r["name"]: r["cancellation"] for r in results if r["cancellation"] > 1}
    check(cancellations == {"singleton-26": 29, "singleton-28": 19}, "exact cancellation exceptions")
    for name in ("singleton-26", "singleton-28"):
        check(by_name[name]["word"][:12] == mechanical["word"][:12], f"preserved prefix: {name}")

    # Validate the exact selected rows quoted in Entry2, not just the generator.
    selected = {
        "mechanical": (2, 12, [1019], 3067, 12),
        "singleton-02": (3, 11, [71], 1095, 15),
        "singleton-04": (2, 14, [859], 9051, 14),
        "singleton-26": (2, 12, [1019], 3067, 12),
        "singleton-28": (2, 12, [1019], 3067, 12),
        "grouped": (41, 10, [511], 1023, 11),
    }
    for name, expected in selected.items():
        r = by_name[name]
        depth = r["first_carrier_failure"]
        actual = (r["initial_odd_run"], depth, r["prefixes"][depth - 2]["carrier"], r["prefixes"][depth - 1]["address"], r["first_cap_failure"])
        check(actual == expected, f"Entry2 selected row: {name}")

    expected_summary = {
        "status": "complete", "n": N, "u": U, "z": Z, "D": D,
        "profiles": 25, "singleton_profiles": 23,
        "minimum_interval": {"lower": exact_pair(lower), "upper": exact_pair(upper), "integer_lower": 87, "integer_upper": 867},
        "original_carrier_count": 192, "reduced_carrier_count": 130, "reduced_carrier": reduced,
        "all_product_identities": all(r["product_identity"] for r in records),
        "spacing_ge_two_count": sum(r["odd_spacing_at_least_two"] for r in records),
        "denominators": sorted({r["denominator"] for r in results}),
        "full_prefix_survivors": 0,
        "controls": [{k: r[k] for k in ("name", "rho", "root", "root_floor", "denominator", "odd_min_spacing", "odd_spacing_at_least_two", "initial_odd_run", "first_cap_failure", "first_carrier_failure")} for r in records],
    }
    check(summary == expected_summary, "complete summary equality")
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths}
    print(json.dumps({"status": "verified", "profiles": 25, "rational_phases": 25 * N, "prefixes": 25 * N, "original_carrier_count": 192, "reduced_carrier_count": 130, "cancellation_exceptions": cancellations, "selected_table_rows": len(selected), "input_sha256": hashes}, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "failed", "error": str(exc)}, separators=(",", ":")), flush=True)
        raise SystemExit(1) from exc
