#!/usr/bin/env python3
"""Independent checker for the single preregistered MAPLE7 P2 capacity domain.

WRITE-ONLY PREPARATION: this file has not been executed or compiled by its
author. The main agent must publish the run record before authorizing a run.

Independence:
* No producer source is read, imported, or executed.
* Mechanical factors use a backwards phase walk from the LEFT cut itself.
* Incoming source residues use ternary digit lifting through reverse edges.
  No forward affine numerator or inverse modulo 3**54 is used.
* Saved witness choices may differ from the checker's enumeration order.
* Negative controls mutate saved data in memory and reuse one computed census;
  they do not enumerate more profiles or run another native orbit.

Usage after authorization:
    python3 profile_capacity_check.py ARTIFACT_DIRECTORY --output CHECK_JSON

Only candidates.jsonl, cells.json, summary.json, and manifest.json are read
from ARTIFACT_DIRECTORY. The reported producer-source hash is format-checked,
not verified by opening that source.
"""

import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import resource
import signal
import sys
import time


N = 217976794617
U = 137528045312
Z = 80448749305
DEPTH = 54
HEIGHTS = tuple(range(10))
CELL_COUNT = 56
PROFILES_PER_CELL = 1486
DESCRIPTION_LIMIT = 83216
WEIGHT_DENOMINATOR = 512
LOWER = 1 << 71
UPPER = 1 << 85
SOURCE_MODULUS = 3 ** DEPTH
WALL_SECONDS = 45
ADDRESS_SPACE_BYTES = 256 * 1024 * 1024
OUTPUT_BYTES = 8 * 1024 * 1024
SCHEMA = "maple7-p2-capacity-v1"
CHECK_SCHEMA = "maple7-p2-capacity-independent-check-v1"
DATA_FILES = ("candidates.jsonl", "cells.json", "summary.json")
INPUT_FILES = DATA_FILES + ("manifest.json",)
COUNTER_NAMES = (
    "descriptions",
    "rejected_nonpositive_exponent",
    "rejected_incoming_nonreset",
    "rejected_source_not_reset",
    "rejected_source_cap",
    "accepted_descriptions",
    "duplicate_cell_source_descriptions",
    "distinct_cell_source_pairs",
)
CONSTANTS = {
    "n": str(N),
    "u": str(U),
    "z": str(Z),
    "incoming_length": DEPTH,
    "cell_count": CELL_COUNT,
    "profiles_per_cell": PROFILES_PER_CELL,
    "description_count_expected": DESCRIPTION_LIMIT,
    "height_min": 0,
    "height_max": 9,
    "weight_denominator": WEIGHT_DENOMINATOR,
    "global_source_lower_exclusive": str(LOWER),
    "global_source_upper_exclusive": str(UPPER),
    "source_modulus": str(SOURCE_MODULUS),
}
LIMITS = {
    "wall_seconds": WALL_SECONDS,
    "address_space_bytes": ADDRESS_SPACE_BYTES,
    "output_bytes": OUTPUT_BYTES,
}


class CheckFailure(Exception):
    """A mathematical value or data-contract requirement did not match."""


class BudgetFailure(Exception):
    """The declared resource budget was exceeded."""


def require(condition, message):
    if not condition:
        raise CheckFailure(message)


def exact_keys(value, keys, label):
    require(type(value) is dict, label + " must be an object")
    require(set(value) == set(keys), label + " has unexpected or missing keys")


def nonnegative_int(value, label):
    require(type(value) is int and value >= 0, label + " must be a nonnegative integer")
    return value


def decimal_string(value, label):
    require(type(value) is str, label + " must be a decimal string")
    require(0 < len(value) <= 32, label + " has an invalid decimal length")
    require(value.isascii() and value.isdigit(), label + " is not unsigned decimal")
    require(value == "0" or value[0] != "0", label + " is not canonical decimal")
    return int(value)


def hex_digest(value, label):
    require(
        type(value) is str
        and len(value) == 64
        and all(c in "0123456789abcdef" for c in value),
        label + " must be a lowercase SHA256",
    )
    return value


def int_list(value, length, label):
    require(type(value) is list and len(value) == length, label + " has the wrong length")
    for index, item in enumerate(value):
        nonnegative_int(item, label + "[" + str(index) + "]")
    return value


def typed_equal(actual, expected, label):
    """Require exact JSON types as well as values; bool is not an integer."""
    require(type(actual) is type(expected), label + " has the wrong type")
    if type(expected) is dict:
        exact_keys(actual, expected, label)
        for key, value in expected.items():
            typed_equal(actual[key], value, label + "." + key)
    elif type(expected) is list:
        require(len(actual) == len(expected), label + " has the wrong length")
        for index, value in enumerate(expected):
            typed_equal(actual[index], value, label + "[" + str(index) + "]")
    else:
        require(actual == expected, label + " does not match the independent result")


def limited_json_int(text):
    require(len(text.lstrip("-")) <= 32, "JSON integer is too long for this fixed domain")
    return int(text)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON object key: " + key)
        result[key] = value
    return result


def load_json_bytes(raw, label):
    try:
        text = raw.decode("utf-8")
        return json.loads(
            text,
            parse_int=limited_json_int,
            object_pairs_hook=unique_object,
            parse_constant=lambda token: (_ for _ in ()).throw(
                CheckFailure(label + " contains nonfinite JSON number " + token)
            ),
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise CheckFailure(label + " is not valid UTF-8 JSON") from exc


def load_inputs(directory):
    """Read the four fixed DATA paths only; never follow a producer-source path."""
    require(
        not (directory / "failure.json").exists(),
        "producer failure.json is authoritative; this is not a complete successful run",
    )
    raw = {}
    total_bytes = 0
    for name in INPUT_FILES:
        path = directory / name
        require(not path.is_symlink(), name + " must not be a symlink")
        require(path.is_file(), "missing complete artifact: " + name)
        size = path.stat().st_size
        require(0 <= size <= OUTPUT_BYTES, name + " exceeds the artifact budget")
        total_bytes += size
        require(total_bytes <= OUTPUT_BYTES, "combined producer artifacts exceed 8 MiB")
        with path.open("rb") as handle:
            data = handle.read(OUTPUT_BYTES + 1)
        require(len(data) == size, name + " changed size while being read")
        raw[name] = data

    rows = []
    for line_number, line in enumerate(raw["candidates.jsonl"].splitlines(), 1):
        require(line.strip() != b"", "blank candidate line " + str(line_number))
        require(len(rows) < DESCRIPTION_LIMIT, "too many saved candidate rows")
        rows.append(load_json_bytes(line, "candidate line " + str(line_number)))

    cells = load_json_bytes(raw["cells.json"], "cells.json")
    summary = load_json_bytes(raw["summary.json"], "summary.json")
    manifest = load_json_bytes(raw["manifest.json"], "manifest.json")
    return raw, rows, cells, summary, manifest


def validate_manifest(raw, manifest):
    exact_keys(manifest, ("schema_version", "status", "producer", "files"), "manifest")
    typed_equal(manifest["schema_version"], SCHEMA, "manifest.schema_version")
    typed_equal(manifest["status"], "COMPLETE", "manifest.status")
    exact_keys(manifest["producer"], ("name", "sha256", "bytes"), "manifest.producer")
    producer = manifest["producer"]
    require(
        type(producer["name"]) is str and 0 < len(producer["name"]) <= 200,
        "manifest producer name is invalid",
    )
    hex_digest(producer["sha256"], "manifest.producer.sha256")
    require(
        0 < nonnegative_int(producer["bytes"], "manifest.producer.bytes") <= OUTPUT_BYTES,
        "manifest producer size is invalid",
    )
    exact_keys(manifest["files"], DATA_FILES, "manifest.files")
    for name in DATA_FILES:
        entry = manifest["files"][name]
        exact_keys(entry, ("sha256", "bytes"), "manifest.files." + name)
        expected_sha = hashlib.sha256(raw[name]).hexdigest()
        typed_equal(entry["sha256"], expected_sha, "manifest hash for " + name)
        typed_equal(entry["bytes"], len(raw[name]), "manifest byte size for " + name)


def backward_mechanical_factor(left):
    """Chronological incoming54 factor, derived backwards at the LEFT boundary."""
    phase = left
    backwards = []
    for _ in range(DEPTH):
        # sigma at the edge entering phase q is 1 exactly when q < z.
        # At equality q=z it is 0: this is the right-continuous cut convention.
        backwards.append(1 if phase < Z else 0)
        phase = (phase - Z) % U
    return tuple(reversed(backwards))


def profile_exponents(sigma, hot_sites):
    """Use sparse profile differences; b_54 is fixed to zero."""
    exponents = [1 + bit for bit in sigma]
    for position in hot_sites:
        exponents[position] += 1
        if position:
            exponents[position - 1] -= 1
    return exponents


def ternary_source_residue(exponents):
    """Lift the source's ternary digits from its reverse integer divisions.

    After j reverse edges, M=3**j, and r is the source residue modulo M.
    zback is the oldest value obtained from that residue, while pow2 is
    the product of the processed powers of two. Increasing r by digit*M
    increases the next reverse numerator by digit*A.
    """
    residue = 0
    modulus = 1
    zback = 0
    pow2 = 1
    for exponent in reversed(exponents):
        edge_power = 1 << exponent
        coefficient = edge_power * pow2
        numerator = edge_power * zback - 1
        mod_three = coefficient % 3
        require(mod_three in (1, 2), "ternary lifting coefficient became noninvertible")
        inverse_mod_three = 1 if mod_three == 1 else 2
        digit = (-numerator * inverse_mod_three) % 3
        adjusted = numerator + digit * coefficient
        require(adjusted % 3 == 0, "ternary lifting divisibility invariant failed")
        residue += digit * modulus
        zback = adjusted // 3
        pow2 = coefficient
        modulus *= 3
    require(modulus == SOURCE_MODULUS, "ternary lifting used the wrong depth")
    require(0 <= residue < modulus, "ternary lifting residue is not least nonnegative")
    return residue


def new_counters():
    return {name: 0 for name in COUNTER_NAMES}


def independent_census():
    """Exactly 56*1486 descriptions; no orbit extension and no larger family."""
    cuts = sorted({(index * Z) % U for index in range(-1, 55)})
    require(len(cuts) == CELL_COUNT and cuts[0] == 0, "fixed cut domain is inconsistent")
    profiles = [()]
    profiles.extend((position,) for position in range(DEPTH))
    profiles.extend(itertools.combinations(range(DEPTH), 2))
    require(len(profiles) == PROFILES_PER_CELL, "fixed profile domain is inconsistent")

    totals = new_counters()
    cell_counters = []
    cell_records = []
    candidate_sets = []
    witness_values = {}
    all_sources = set()

    for cell, left in enumerate(cuts):
        right = cuts[cell + 1] if cell + 1 < CELL_COUNT else U
        require(left + 1 < right, "fixed strict cell has no requested interior sample")
        sigma = backward_mechanical_factor(left)
        counts = new_counters()
        cell_sources = set()

        for profile in profiles:
            counts["descriptions"] += 1
            require(
                totals["descriptions"] + counts["descriptions"] <= DESCRIPTION_LIMIT,
                "checker attempted to enlarge the description domain",
            )
            exponents = profile_exponents(sigma, profile)
            if any(exponent <= 0 for exponent in exponents):
                counts["rejected_nonpositive_exponent"] += 1
                continue
            if exponents[-1] < 2:
                counts["rejected_incoming_nonreset"] += 1
                continue

            source = ternary_source_residue(exponents)
            if source % 4 != 3:
                counts["rejected_source_not_reset"] += 1
                continue
            if not LOWER < source < UPPER:
                counts["rejected_source_cap"] += 1
                continue

            counts["accepted_descriptions"] += 1
            witness_values[(cell, profile)] = source
            cell_sources.add(source)

        counts["distinct_cell_source_pairs"] = len(cell_sources)
        counts["duplicate_cell_source_descriptions"] = (
            counts["accepted_descriptions"] - len(cell_sources)
        )
        require(counts["descriptions"] == PROFILES_PER_CELL, "incomplete cell census")
        partition = sum(
            counts[name]
            for name in (
                "rejected_nonpositive_exponent",
                "rejected_incoming_nonreset",
                "rejected_source_not_reset",
                "rejected_source_cap",
                "accepted_descriptions",
            )
        )
        require(partition == PROFILES_PER_CELL, "stage counters do not partition the domain")

        height_counts = [
            sum((1 << (height + 71)) < source < (1 << (height + 76))
                for source in cell_sources)
            for height in HEIGHTS
        ]
        units = [
            height_counts[height] * (1 << (9 - height))
            for height in HEIGHTS
        ]
        cell_records.append({
            "cell": cell,
            "left": str(left),
            "right": str(right),
            "q_sample": str(left + 1),
            "sigma": list(sigma),
            "counts": height_counts,
            "weight_units512": units,
            "candidate_count": len(cell_sources),
        })
        cell_counters.append({"cell": cell, **counts})
        candidate_sets.append(cell_sources)
        all_sources.update(cell_sources)
        for name in COUNTER_NAMES:
            totals[name] += counts[name]

    require(totals["descriptions"] == DESCRIPTION_LIMIT, "incomplete fixed census")
    eta_units = max(
        record["weight_units512"][height]
        for record in cell_records for height in HEIGHTS
    )
    maximizers = [
        {
            "cell": record["cell"],
            "height": height,
            "count": record["counts"][height],
            "weight_units512": eta_units,
        }
        for record in cell_records for height in HEIGHTS
        if record["weight_units512"][height] == eta_units
    ]

    hmin_counts = [0] * len(HEIGHTS)
    global_units = 0
    for source in all_sources:
        hmin = max(0, source.bit_length() - 76)
        require(hmin in HEIGHTS, "source minimum-height formula left the fixed domain")
        require(
            (1 << (hmin + 71)) < source < (1 << (hmin + 76)),
            "source minimum-height formula failed its strict interval",
        )
        hmin_counts[hmin] += 1
        global_units += 1 << (9 - hmin)

    table = [
        [record["cell"], record["counts"], record["weight_units512"]]
        for record in cell_records
    ]
    table_bytes = json.dumps(table, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    expected_summary = {
        "schema_version": SCHEMA,
        "status": "COMPLETE",
        "constants": CONSTANTS,
        "limits": LIMITS,
        "description_count_processed": DESCRIPTION_LIMIT,
        "counters": totals,
        "cell_counters": cell_counters,
        "eta_units512": eta_units,
        "eta_le_5": eta_units <= 5 * WEIGHT_DENOMINATOR,
        "eta_maximizers": maximizers,
        "global_count": len(all_sources),
        "global_weight_units512": global_units,
        "global_hmin_counts": hmin_counts,
        "global_min_x": str(min(all_sources)) if all_sources else None,
        "global_max_x": str(max(all_sources)) if all_sources else None,
        "table_sha256": hashlib.sha256(table_bytes).hexdigest(),
    }
    return {
        "cells": cell_records,
        "summary": expected_summary,
        "candidate_sets": candidate_sets,
        "witness_values": witness_values,
    }


def validate_candidate_rows(rows, reference):
    require(type(rows) is list, "candidate rows must be a list")
    observed = set()
    for row_index, row in enumerate(rows):
        label = "candidate[" + str(row_index) + "]"
        exact_keys(row, ("cell", "x", "profile"), label)
        cell = nonnegative_int(row["cell"], label + ".cell")
        require(cell < CELL_COUNT, label + " has an out-of-domain cell")
        source = decimal_string(row["x"], label + ".x")
        require(LOWER < source < UPPER and source % 4 == 3, label + " fails source gates")
        profile = row["profile"]
        require(type(profile) is list and len(profile) <= 2, label + " has an invalid profile")
        for position in profile:
            require(type(position) is int and 0 <= position < DEPTH,
                    label + " has an out-of-domain profile site")
        require(profile == sorted(set(profile)), label + " profile is not strictly increasing")
        expected_source = reference["witness_values"].get((cell, tuple(profile)))
        require(expected_source == source, label + " witness/source binding disagrees")
        pair = (cell, source)
        require(pair not in observed, label + " duplicates a saved (cell,source)")
        observed.add(pair)

    expected = {
        (cell, source)
        for cell, sources in enumerate(reference["candidate_sets"])
        for source in sources
    }
    require(observed == expected, "saved (cell,source) set differs from the independent census")


def normalized_maximizers(value):
    require(type(value) is list, "eta_maximizers must be a list")
    records = []
    for index, row in enumerate(value):
        label = "eta_maximizers[" + str(index) + "]"
        exact_keys(row, ("cell", "height", "count", "weight_units512"), label)
        record = tuple(nonnegative_int(row[key], label + "." + key)
                       for key in ("cell", "height", "count", "weight_units512"))
        require(record[0] < CELL_COUNT and record[1] in HEIGHTS, label + " is out of domain")
        records.append(record)
    require(len(records) == len(set(records)), "eta_maximizers contains duplicates")
    return sorted(records)


def verify_saved_semantics(rows, cells, summary, reference):
    typed_equal(cells, reference["cells"], "cells")
    expected_summary = reference["summary"]
    exact_keys(summary, expected_summary, "summary")
    for key, value in expected_summary.items():
        if key == "eta_maximizers":
            require(
                normalized_maximizers(summary[key]) == normalized_maximizers(value),
                "summary.eta_maximizers differs from the independent maximizers",
            )
        else:
            typed_equal(summary[key], value, "summary." + key)
    validate_candidate_rows(rows, reference)


def expect_control_rejection(operation, rows, cells, summary, reference):
    try:
        verify_saved_semantics(rows, cells, summary, reference)
    except CheckFailure as exc:
        return {"status": "REJECTED", "operation": operation, "reason": str(exc)}
    raise CheckFailure("negative control was incorrectly accepted: " + operation)


def negative_controls(rows, cells, summary, reference):
    """No decoder calls: mutate one saved datum, compare, and restore in memory."""
    if rows:
        original_x = rows[0]["x"]
        value = int(original_x)
        changed = value + 4 if value + 4 < UPPER else value - 4
        rows[0]["x"] = str(changed)
        try:
            source_control = expect_control_rejection(
                "changed one saved X by four", rows, cells, summary, reference
            )
        finally:
            rows[0]["x"] = original_x
    else:
        # A null census still needs a source-data corruption control.
        rows.append({"cell": 0, "x": str(LOWER + 3), "profile": []})
        try:
            source_control = expect_control_rejection(
                "inserted one X into an empty saved candidate set",
                rows, cells, summary, reference,
            )
        finally:
            rows.pop()

    original_count = cells[0]["counts"][0]
    cells[0]["counts"][0] = original_count + 1
    try:
        count_control = expect_control_rejection(
            "increased one cell/height count by one", rows, cells, summary, reference
        )
    finally:
        cells[0]["counts"][0] = original_count
    return {"changed_source": source_control, "changed_count": count_control}


def activate_limits():
    old_soft, old_hard = resource.getrlimit(resource.RLIMIT_AS)
    hard = ADDRESS_SPACE_BYTES
    if old_hard != resource.RLIM_INFINITY:
        hard = min(hard, old_hard)
    resource.setrlimit(resource.RLIMIT_AS, (hard, hard))

    def deadline(_signum, _frame):
        raise BudgetFailure("45-second wall-time budget exceeded")

    signal.signal(signal.SIGALRM, deadline)
    signal.setitimer(signal.ITIMER_REAL, WALL_SECONDS)


def write_report(path, report):
    payload = (json.dumps(report, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode("utf-8")
    require(len(payload) <= OUTPUT_BYTES, "checker report exceeds 8 MiB")
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("wb") as handle:
        handle.write(payload)
    os.replace(temporary, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact_directory", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    directory = args.artifact_directory.resolve()
    output = args.output.resolve()
    require(
        output not in {(directory / name).resolve() for name in INPUT_FILES},
        "checker output must not overwrite a producer data artifact",
    )

    started = time.monotonic()
    report = {
        "schema_version": CHECK_SCHEMA,
        "status": "ERROR",
        "limits": LIMITS,
        "producer_source_read": False,
        "producer_source_hash_verified": False,
        "producer_exit_status_is_external_gate": True,
        "independent_methods": {
            "mechanical_factor": "backward phase walk from left cut, right-continuous",
            "source_decoder": "reverse ternary digit lifting",
            "comparison": "exact distinct cell/source sets, saved witnesses, all tables and counters",
            "negative_controls": "in-memory mutations, single cached census, no extra native orbit",
        },
    }
    exit_code = 1
    try:
        activate_limits()
        raw, rows, cells, summary, manifest = load_inputs(directory)
        validate_manifest(raw, manifest)
        report["input_files"] = {
            name: {"bytes": len(raw[name]), "sha256": hashlib.sha256(raw[name]).hexdigest()}
            for name in INPUT_FILES
        }
        report["reported_producer_source"] = manifest["producer"]
        reference = independent_census()
        verify_saved_semantics(rows, cells, summary, reference)
        controls = negative_controls(rows, cells, summary, reference)
        report.update({
            "status": "ACCEPT",
            "description_count_checked": DESCRIPTION_LIMIT,
            "saved_candidate_pairs_checked": len(rows),
            "eta_units512": reference["summary"]["eta_units512"],
            "eta_le_5": reference["summary"]["eta_le_5"],
            "global_count": reference["summary"]["global_count"],
            "global_weight_units512": reference["summary"]["global_weight_units512"],
            "global_hmin_counts": reference["summary"]["global_hmin_counts"],
            "table_sha256": reference["summary"]["table_sha256"],
            "negative_controls": controls,
        })
        exit_code = 0
    except CheckFailure as exc:
        report["status"] = "REJECT"
        report["reason"] = str(exc)
    except (BudgetFailure, MemoryError) as exc:
        report["status"] = "RESOURCE_FAILURE"
        report["reason"] = str(exc) or "256-MiB address-space budget exceeded"
    except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
        report["status"] = "ERROR"
        report["reason"] = type(exc).__name__ + ": " + str(exc)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        report["wall_seconds"] = round(time.monotonic() - started, 6)

    write_report(output, report)
    print(json.dumps({
        "status": report["status"],
        "report": str(output),
        "description_count_checked": report.get("description_count_checked", 0),
    }, separators=(",", ":")))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
