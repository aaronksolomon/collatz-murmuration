#!/usr/bin/env python3
"""OAK7/02: exactly twelve sources at one fixed finite-head root."""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import resource
import sys
import time
import traceback

N_ROW = 217976794617
U_ROW = 137528045312
Z_ROW = 80448749305
ROOT = (1 << 73) - 1
SOURCE_COUNT = 12
B_STAR = Fraction(21218888209, 10)
NATIVE_EDGES = 0
PHASE_TESTS = 0


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def valuation2(value: int) -> int:
    require(value > 0, "valuation input must be positive")
    return (value & -value).bit_length() - 1


def native_step(value: int) -> tuple[int, int]:
    global NATIVE_EDGES
    require(value > 0 and value % 2 == 1, "native input must be positive odd")
    raw = 3 * value + 1
    exponent = valuation2(raw)
    NATIVE_EDGES += 1
    return raw >> exponent, exponent


def mechanical(index: int) -> tuple[int, int, int]:
    height_zero_position, phase = divmod(index * Z_ROW, U_ROW)
    return height_zero_position, phase, index + height_zero_position


def multiplier(index: int, height: int = 0) -> Fraction:
    mech, _phase, position = mechanical(index)
    del mech
    return Fraction(3 ** index, 1 << (position - height))


def next_flat(previous: int) -> int:
    global PHASE_TESTS
    for index in range(previous + 800, previous + 803):
        PHASE_TESTS += 1
        phase = (index * Z_ROW) % U_ROW
        if 0 < phase < U_ROW - Z_ROW:
            return index
    raise ValueError("registered three-index phase search failed")


def least_source(threshold: Fraction) -> int:
    first_integer = threshold.numerator // threshold.denominator + 1
    source = first_integer + (27 - first_integer) % 32
    if source % 3 == 0:
        source += 32
    require(source % 32 == 27 and source % 3 != 0, "source residue failed")
    previous = source - 32
    if previous % 3 == 0:
        previous -= 32
    require(Fraction(previous) <= threshold < source, "source is not least")
    return source


def check_head() -> dict:
    value = ROOT
    exponents: list[int] = []
    states: list[int] = [value]
    for j in range(1, 36):
        value, exponent = native_step(value)
        exponents.append(exponent)
        states.append(value)
        require(exponent == 1, "the fixed head has an unexpected exponent")
        require(value == (3 ** j) * (1 << (73 - j)) - 1, "head formula failed")
        require(value > ROOT, "head descends below root")
        clock = Fraction(value, 1) / Fraction(3 ** j, 1 << j) - ROOT
        require(clock == 1 - Fraction(2, 3) ** j, "head clock formula failed")
        require(0 < clock < 1, "head clock interval failed")
    require(ROOT % 4 == 3 and ROOT % 3 != 0, "root residue failed")
    first_shift = valuation2(7153 * ROOT + 1568693)
    require(first_shift == 2, "S129 first departure is not r=2")
    return {
        "root": ROOT,
        "head_exponents": exponents[:34],
        "head_end_index": 34,
        "head_total_exponent": 34,
        "boundary_next_exponent": exponents[34],
        "S129_first_shift": first_shift,
        "S129_first_support": 2,
        "states_through_guard": states,
        "finite_head_only": True,
    }


def build_source(index: int, previous_clock: Fraction, ordinal: int) -> tuple[dict, Fraction]:
    mech, phase, position = mechanical(index)
    amp = multiplier(index)
    require(0 < phase < U_ROW - Z_ROW, "source phase is not flat")
    require(1 < amp < Fraction(4, 3), "flat multiplier bounds failed")
    threshold = amp * (ROOT + previous_clock + 4)
    source = least_source(threshold)
    clock = Fraction(source, 1) / amp - ROOT
    increment = clock - previous_clock
    require(4 < increment < 68, "clock increment outside registered bounds")
    require(4096 < clock < B_STAR - 2, "observed clocks not below inherited T lower")

    values = [source]
    exponents: list[int] = []
    heights = [0]
    exponent_sum = 0
    value = source
    for j in range(1, 5):
        value, exponent = native_step(value)
        exponent_sum += exponent
        exponents.append(exponent)
        values.append(value)
        end_mech, _end_phase, _end_position = mechanical(index + j)
        heights.append(j + end_mech - mech - exponent_sum)
    require(exponents[:3] == [1, 2, 1], "original packet/next edge changed")
    require(values[2] % 4 == 3, "original terminal reset marker failed")
    require(exponents[3] == valuation2(81 * source + 85) - 4, "fourth exponent formula failed")
    require(heights[4] == 2 - exponents[3], "fourth height formula failed")
    require(all(h >= 0 for h in heights[:4]), "unexpected earlier negative height")
    bad = source % 128 == 59
    require(bad == (exponents[3] >= 3), "exact residue guard disagrees with native value")
    require(bad == (heights[4] < 0), "residue guard disagrees with height")
    require(bad == (values[4] < ROOT), "residue guard disagrees with numerical floor")

    after_four = clock + Fraction(85, 81) / amp
    require(after_four < B_STAR, "four-edge clock exceeds inherited T lower")
    computed_amp = Fraction(3 ** 4, 1 << exponent_sum) * amp
    require(Fraction(values[4], 1) / computed_amp - ROOT == after_four,
            "four-edge clock identity failed")
    row = {
        "ordinal": ordinal,
        "index": index,
        "phase": phase,
        "U_index": mech,
        "B_index": position,
        "source": source,
        "source_mod128": source % 128,
        "source_mod3": source % 3,
        "clock_floor": clock.numerator // clock.denominator,
        "increment_floor": increment.numerator // increment.denominator,
        "native_exponents": exponents,
        "native_states": values,
        "canonical_heights": heights,
        "bad_residue": bad,
        "fourth_below_root": values[4] < ROOT,
        "fourth_minus_root": values[4] - ROOT,
    }
    return row, clock


def run(output: Path) -> None:
    started = time.monotonic()
    output.mkdir(parents=True, exist_ok=True)
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024, 256 * 1024 * 1024))
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    head = check_head()
    (output / "head.json").write_text(json.dumps(head, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"event": "head_complete", "native_edges": NATIVE_EDGES}), flush=True)
    index = 30000
    clock = Fraction(4096)
    bad_ordinals: list[int] = []
    max_index = index
    with (output / "sources.jsonl").open("w", encoding="utf-8") as stream:
        for ordinal in range(1, SOURCE_COUNT + 1):
            index = next_flat(index)
            row, clock = build_source(index, clock, ordinal)
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()
            if row["bad_residue"]:
                bad_ordinals.append(ordinal)
            max_index = index
            print(json.dumps({"event": "source_complete", "ordinal": ordinal,
                              "index": index, "mod128": row["source_mod128"],
                              "bad": row["bad_residue"]}), flush=True)
    require(NATIVE_EDGES == 83, "native edge counter exceeded registered domain")
    require(PHASE_TESTS <= 36, "phase search counter exceeded registered domain")
    summary = {
        "status": "COMPLETE_AUTHOR_CHECKED_FIXED_DOMAIN",
        "root": ROOT,
        "source_count": SOURCE_COUNT,
        "bad_count": len(bad_ordinals),
        "bad_ordinals": bad_ordinals,
        "max_source_index": max_index,
        "native_edges": NATIVE_EDGES,
        "head_edges": 35,
        "source_edges": 48,
        "phase_tests": PHASE_TESTS,
        "elapsed_seconds": time.monotonic() - started,
        "python": sys.version,
        "platform": platform.platform(),
        "producer_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "no_full_population_frequency_claim": True,
        "no_global_root_ARR_or_cycle_admission_claim": True,
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    try:
        run(args.output_dir)
    except BaseException as exc:
        args.output_dir.mkdir(parents=True, exist_ok=True)
        failure = {"status": "FAILED_OR_PARTIAL", "error": repr(exc),
                   "native_edges": NATIVE_EDGES, "phase_tests": PHASE_TESTS}
        (args.output_dir / "failure.json").write_text(json.dumps(failure, indent=2) + "\n", encoding="utf-8")
        traceback.print_exc()
        raise
