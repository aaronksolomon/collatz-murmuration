#!/usr/bin/env python3
"""Stream the exact PPA small-row plateau and boundary atlas.

The probe enumerates every canonical legal bridge through a declared length
cap. It records Knight-ordered plateaux, the exact boundary polynomial,
native rooted-word geometry, and three nested forms of the finite plateau
margin. A passing margin is only a necessary-condition survivor.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
import time
from collections import Counter
from collections.abc import Sequence
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_central_bridge_falsification import BoundaryPolynomial, boundary_polynomial
from tools.probe_oac_variational_bottom_shapes import legal_gap_word, lower_mechanical_increments
from tools.probe_ssr_quick_fail import atlas_rows
from tools.probe_ut_charged_bridge import rooted_numerator, translation_numerator, word_from_bridge

SCHEMA_VERSION = "ppa-p1-v1"
PREREGISTRATION_PATH = (
    "docs/research/integer-admissibility/direct-exclusion/plateau-polynomial-atlas/preregistrations/2026-08-30-PPA-p1-01.md"
)

PROFILE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "ordinal",
    "mechanical",
    "bridge",
    "gaps",
    "word",
    "rho",
    "rho_mod_D",
    "gcd_D_rho",
    "endpoint_zero",
    "height",
    "area",
    "temporal_support",
    "temporal_changes",
    "temporal_rise",
    "word_changes",
    "word_one_runs",
    "max_zero_run",
    "positive_zero_gaps",
    "knight_heights",
    "plateau_heads",
    "plateau_lengths",
    "plateau_values",
    "k_plateau",
    "k_over_sqrt_u",
    "profile_coefficients",
    "boundary_coefficients",
    "boundary_support",
    "boundary_signs",
    "boundary_l1",
    "boundary_linf",
    "pulled_support",
    "pulled_spacings",
    "max_boundary_zero_run",
    "pigeonhole_zero_run",
    "gap_excess",
    "height_slack",
    "height_envelope",
    "k_envelope",
    "profile_mass_loss",
    "height_to_k_loss",
    "actual_margin",
    "height_margin",
    "k_margin",
    "actual_pass",
    "height_pass",
    "k_pass",
)

ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "expected_profiles",
    "profiles",
    "mechanical",
    "nonzero",
    "endpoint_zero",
    "actual_passes",
    "actual_rejections",
    "height_passes",
    "height_rejections",
    "k_passes",
    "k_rejections",
    "k_min_nonzero",
    "k_max_nonzero",
    "k_hist_all",
    "height_hist_all",
    "word_one_runs_hist",
    "direct_reject_k_hist",
    "min_actual_margin",
    "min_actual_ordinal",
    "max_actual_margin",
    "max_actual_ordinal",
)

EXTREMA_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "kind",
    "ordinal",
    "k_plateau",
    "height",
    "boundary_l1",
    "actual_margin",
    "height_margin",
    "k_margin",
    "word",
    "bridge",
    "boundary_coefficients",
)


class ProbeInvariantError(ArithmeticError):
    """Raised when an exact PPA identity fails."""


class EndpointZeroError(ArithmeticError):
    """Raised when a nonmechanical legal bridge has endpoint residue zero."""


def _json(values: Sequence[object]) -> str:
    return json.dumps(tuple(values), separators=(",", ":"))


def _json_counter(counter: Counter[int]) -> str:
    return json.dumps(dict(sorted(counter.items())), separators=(",", ":"), sort_keys=True)


def inverse_boundary(coefficients: Sequence[int]) -> tuple[int, ...]:
    """Recover polynomial coefficients of V from Q=(X-1)V mod X^u-2."""
    if not coefficients:
        raise ValueError("boundary coefficient vector must be nonempty")
    size = len(coefficients)
    recovered = [0] * size
    for degree, coefficient in enumerate(coefficients):
        for shift in range(size):
            exponent = degree + shift
            if exponent >= size:
                recovered[exponent - size] += 2 * coefficient
            else:
                recovered[exponent] += coefficient
    return tuple(recovered)


def cyclic_spacings(support: Sequence[int], size: int) -> tuple[int, ...]:
    """Return positive cyclic spacings between sorted occupied indices."""
    if size < 1:
        raise ValueError("size must be positive")
    occupied = tuple(sorted(support))
    if not occupied or len(set(occupied)) != len(occupied):
        raise ValueError("support must contain distinct occupied indices")
    if occupied[0] < 0 or occupied[-1] >= size:
        raise ValueError("support index lies outside the cyclic domain")
    return tuple((occupied[(index + 1) % len(occupied)] - value) % size or size for index, value in enumerate(occupied))


def plateau_lengths(heads: Sequence[int], size: int) -> tuple[int, ...]:
    """Return linear plateau lengths from ordered plateau heads."""
    ordered = tuple(heads)
    if not ordered or ordered[0] != 0 or tuple(sorted(ordered)) != ordered:
        raise ValueError("plateau heads must be increasing and begin at zero")
    return tuple(
        (ordered[index + 1] if index + 1 < len(ordered) else size) - head for index, head in enumerate(ordered)
    )


def _sign(value: int) -> int:
    return (value > 0) - (value < 0)


def _bound_data(*, n: int, u: int, denominator: int, boundary: BoundaryPolynomial) -> dict[str, int]:
    k_plateau = boundary.plateau_count
    height = boundary.max_height
    if height < 1 or k_plateau < 3:
        raise ProbeInvariantError("nonzero bridge violates the general K >= 3 floor")
    boundary_l1 = sum(abs(value) for value in boundary.coefficients)
    height_envelope = (k_plateau + 1) * (1 << height) - k_plateau
    k_envelope = (k_plateau + 1) * (1 << (k_plateau - 2)) - k_plateau
    if not boundary_l1 <= height_envelope <= k_envelope:
        raise ProbeInvariantError("boundary mass envelopes are not nested")
    gap_floor = math.ceil(u / k_plateau) - 1
    lower_term = 3 * denominator * 3**gap_floor
    actual_margin = (1 << (n + 1)) * boundary_l1 - lower_term
    height_margin = (1 << (n + 1)) * height_envelope - lower_term
    k_margin = (1 << (n + 1)) * k_envelope - lower_term
    if not actual_margin <= height_margin <= k_margin:
        raise ProbeInvariantError("finite plateau margins are not nested")
    return {
        "height_slack": k_plateau - 2 - height,
        "height_envelope": height_envelope,
        "k_envelope": k_envelope,
        "profile_mass_loss": height_envelope - boundary_l1,
        "height_to_k_loss": k_envelope - height_envelope,
        "actual_margin": actual_margin,
        "height_margin": height_margin,
        "k_margin": k_margin,
        "actual_pass": int(actual_margin > 0),
        "height_pass": int(height_margin > 0),
        "k_pass": int(k_margin > 0),
    }


def profile_record(
    bridge: tuple[int, ...],
    *,
    row_index: int,
    ordinal: int,
    u: int,
    z: int,
    denominator: int,
) -> dict[str, object]:
    """Return one exact PPA profile record after all local audits."""
    n = u + z
    increments = lower_mechanical_increments(u, z)
    gaps = legal_gap_word(bridge, increments)
    word = word_from_bridge(bridge, u=u, z=z)
    if gaps != tuple(increments[phase] + bridge[phase] - bridge[phase + 1] for phase in range(u)):
        raise ProbeInvariantError("bridge-to-gap reconstruction mismatch")
    if len(word) != n or sum(word) != u:
        raise ProbeInvariantError("rooted word has incorrect length or weight")

    rho_bridge = rooted_numerator(bridge, u=u, z=z)
    rho_word = translation_numerator(word)
    if rho_bridge != rho_word:
        raise ProbeInvariantError("bridge and word numerator formulas disagree")

    boundary = boundary_polynomial(bridge, u=u, z=z)
    heights = boundary.knight_heights
    height = boundary.max_height
    profile = tuple(1 << (height - value) for value in heights)
    polynomial_coefficients = tuple(reversed(profile))
    if inverse_boundary(boundary.coefficients) != polynomial_coefficients:
        raise ProbeInvariantError("boundary inverse did not recover the dense profile polynomial")

    support = tuple(index for index, value in enumerate(boundary.coefficients) if value)
    if len(support) != boundary.plateau_count:
        raise ProbeInvariantError("boundary support does not equal plateau count")
    pulled_support = tuple(phase for phase in range(u) if boundary.coefficients[(u - 1 - ((phase * z) % u)) % u])
    spacings = cyclic_spacings(pulled_support, u)
    if len(spacings) != boundary.plateau_count or sum(spacings) != u:
        raise ProbeInvariantError("pulled boundary spacings are inconsistent")

    heads = boundary.plateau_heads
    lengths = plateau_lengths(heads, u)
    plateau_values = tuple(heights[head] for head in heads)
    mechanical = int(height == 0)
    word_changes = sum(word[index] != word[(index + 1) % n] for index in range(n))
    if word_changes % 2:
        raise ProbeInvariantError("cyclic binary word has an odd transition count")
    pigeonhole_zero_run = math.ceil(u / boundary.plateau_count) - 1
    max_boundary_zero_run = max(spacings) - 1
    if max_boundary_zero_run < pigeonhole_zero_run:
        raise ProbeInvariantError("boundary gap violates the pigeonhole floor")

    record: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "row_index": row_index,
        "n": n,
        "u": u,
        "z": z,
        "denominator": denominator,
        "ordinal": ordinal,
        "mechanical": mechanical,
        "bridge": _json(bridge),
        "gaps": _json(gaps),
        "word": "".join(map(str, word)),
        "rho": rho_bridge,
        "rho_mod_D": rho_bridge % denominator,
        "gcd_D_rho": math.gcd(denominator, rho_bridge),
        "endpoint_zero": int(rho_bridge % denominator == 0),
        "height": height,
        "area": sum(bridge),
        "temporal_support": sum(value > 0 for value in bridge[:-1]),
        "temporal_changes": sum(bridge[phase] != bridge[phase + 1] for phase in range(u)),
        "temporal_rise": sum(max(0, bridge[phase + 1] - bridge[phase]) for phase in range(u)),
        "word_changes": word_changes,
        "word_one_runs": word_changes // 2,
        "max_zero_run": max(gaps),
        "positive_zero_gaps": sum(value > 0 for value in gaps),
        "knight_heights": _json(heights),
        "plateau_heads": _json(heads),
        "plateau_lengths": _json(lengths),
        "plateau_values": _json(plateau_values),
        "k_plateau": boundary.plateau_count,
        "k_over_sqrt_u": boundary.plateau_count / math.sqrt(u),
        "profile_coefficients": _json(profile),
        "boundary_coefficients": _json(boundary.coefficients),
        "boundary_support": _json(support),
        "boundary_signs": _json(tuple(_sign(boundary.coefficients[index]) for index in support)),
        "boundary_l1": sum(abs(value) for value in boundary.coefficients),
        "boundary_linf": max(abs(value) for value in boundary.coefficients),
        "pulled_support": _json(pulled_support),
        "pulled_spacings": _json(spacings),
        "max_boundary_zero_run": max_boundary_zero_run,
        "pigeonhole_zero_run": pigeonhole_zero_run,
        "gap_excess": max_boundary_zero_run - pigeonhole_zero_run,
    }
    if mechanical:
        record.update({field: "" for field in PROFILE_FIELDS[41:]})
    else:
        record.update(_bound_data(n=n, u=u, denominator=denominator, boundary=boundary))
    return record


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _write_event(handle: TextIO, event: dict[str, object]) -> None:
    handle.write(json.dumps(event, sort_keys=True) + "\n")
    handle.flush()


def _summary_text(metadata: dict[str, object]) -> str:
    return "\n".join(
        [
            "# PPA P1 Exact Geometry Baseline 01 — Operational Manifest",
            "",
            f"Status: {metadata['status']}",
            "",
            f"- schema: `{metadata['schema_version']}`",
            f"- preregistration: `{metadata['preregistration_path']}`",
            f"- exact domain: all positive coprime legal rows with `n <= {metadata['max_n']}`",
            f"- rows scheduled/completed: `{metadata['scheduled_rows']}` / `{metadata['completed_rows']}`",
            f"- profiles visited: `{metadata['profiles']}`",
            f"- nonzero profiles: `{metadata['nonzero']}`",
            f"- direct actual-boundary rejections: `{metadata['actual_rejections']}`",
            f"- height-envelope rejections: `{metadata['height_rejections']}`",
            f"- plateau-envelope rejections: `{metadata['k_rejections']}`",
            f"- endpoint-zero hits: `{metadata['endpoint_zero']}`",
            f"- profiles: `{metadata['profiles_path']}`",
            f"- rows: `{metadata['rows_path']}`",
            f"- extrema: `{metadata['extrema_path']}`",
            f"- events: `{metadata['events_path']}`",
            f"- checkpoint: `{metadata['checkpoint_path']}`",
            f"- log: `{metadata['log_path']}`",
            f"- detached session: `{metadata['session_name']}`",
            f"- command: `{metadata['command']}`",
            "",
            "This is an exact finite probe outcome on ambient canonical legal bridges. Passing a plateau margin",
            "does not establish integral realizability, and the small-row distribution is not extrapolated.",
            "",
        ]
    )


def _persist(metadata: dict[str, object], *, checkpoint_path: Path, summary_path: Path) -> None:
    _write_json_atomic(checkpoint_path, metadata)
    temporary = summary_path.with_suffix(summary_path.suffix + ".tmp")
    temporary.write_text(_summary_text(metadata), encoding="utf-8")
    os.replace(temporary, summary_path)


def _extremum_row(kind: str, record: dict[str, object]) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "row_index": record["row_index"],
        "n": record["n"],
        "u": record["u"],
        "z": record["z"],
        "kind": kind,
        "ordinal": record["ordinal"],
        "k_plateau": record["k_plateau"],
        "height": record["height"],
        "boundary_l1": record["boundary_l1"],
        "actual_margin": record["actual_margin"],
        "height_margin": record["height_margin"],
        "k_margin": record["k_margin"],
        "word": record["word"],
        "bridge": record["bridge"],
        "boundary_coefficients": record["boundary_coefficients"],
    }


def _select_extrema(records: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    eligible = [record for record in records if not record["mechanical"]]
    if not eligible:
        return []
    selected: list[tuple[str, dict[str, object]]] = [
        ("min_k", min(eligible, key=lambda record: (int(record["k_plateau"]), int(record["ordinal"])))),
        ("max_k", max(eligible, key=lambda record: (int(record["k_plateau"]), -int(record["ordinal"])))),
        ("max_gap_excess", max(eligible, key=lambda record: (int(record["gap_excess"]), -int(record["ordinal"])))),
        (
            "max_profile_mass_loss",
            max(eligible, key=lambda record: (int(record["profile_mass_loss"]), -int(record["ordinal"]))),
        ),
        (
            "max_height_to_k_loss",
            max(eligible, key=lambda record: (int(record["height_to_k_loss"]), -int(record["ordinal"]))),
        ),
    ]
    positive = [record for record in eligible if int(record["actual_margin"]) > 0]
    nonpositive = [record for record in eligible if int(record["actual_margin"]) <= 0]
    if positive:
        selected.append(
            ("least_positive_actual_margin", min(positive, key=lambda record: int(record["actual_margin"])))
        )
    if nonpositive:
        selected.append(
            ("greatest_nonpositive_actual_margin", max(nonpositive, key=lambda record: int(record["actual_margin"])))
        )
    return [_extremum_row(kind, record) for kind, record in selected]


def run_probe(  # noqa: C901
    *,
    max_n: int,
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None,
) -> dict[str, object]:
    """Run the exact small-row PPA atlas with durable streaming output."""
    if max_n < 1 or heartbeat_seconds <= 0 or checkpoint_every < 1:
        raise ValueError("max_n and streaming intervals must be positive")
    rows = atlas_rows(max_n)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    profiles_path = output_prefix.with_name(output_prefix.name + "_profiles.csv")
    rows_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    extrema_path = output_prefix.with_name(output_prefix.name + "_extrema.csv")
    events_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (profiles_path, rows_path, extrema_path, events_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")

    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "preregistration_path": PREREGISTRATION_PATH,
        "status": "running",
        "max_n": max_n,
        "scheduled_rows": len(rows),
        "completed_rows": 0,
        "profiles": 0,
        "nonzero": 0,
        "actual_rejections": 0,
        "height_rejections": 0,
        "k_rejections": 0,
        "endpoint_zero": 0,
        "current": None,
        "least_actual_margin": None,
        "first_actual_rejection": None,
        "profiles_path": str(profiles_path),
        "rows_path": str(rows_path),
        "extrema_path": str(extrema_path),
        "events_path": str(events_path),
        "checkpoint_path": str(checkpoint_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    _persist(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)

    with (
        profiles_path.open("w", newline="", encoding="utf-8") as profiles_handle,
        rows_path.open("w", newline="", encoding="utf-8") as rows_handle,
        extrema_path.open("w", newline="", encoding="utf-8") as extrema_handle,
        events_path.open("w", encoding="utf-8") as events_handle,
    ):
        profiles_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
        rows_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
        extrema_writer = csv.DictWriter(extrema_handle, fieldnames=EXTREMA_FIELDS)
        for writer in (profiles_writer, rows_writer, extrema_writer):
            writer.writeheader()
        for handle in (profiles_handle, rows_handle, extrema_handle):
            handle.flush()
        _write_event(events_handle, {"event": "start", "schema_version": SCHEMA_VERSION, "max_n": max_n})

        try:
            for row_index, (u, z, denominator) in enumerate(rows, start=1):
                n = u + z
                if out is not None:
                    print(f"[progress] row=({n},{u}) z={z} D={denominator} start", file=out, flush=True)
                _write_event(
                    events_handle,
                    {"event": "row_start", "row_index": row_index, "n": n, "u": u, "z": z},
                )
                row_records: list[dict[str, object]] = []
                k_hist: Counter[int] = Counter()
                height_hist: Counter[int] = Counter()
                runs_hist: Counter[int] = Counter()
                reject_k_hist: Counter[int] = Counter()
                row_counts: Counter[str] = Counter()
                word_keys: set[str] = set()
                last_heartbeat = time.monotonic()

                for ordinal, bridge in enumerate(iter_legal_bridges(u, z), start=1):
                    record = profile_record(
                        bridge,
                        row_index=row_index,
                        ordinal=ordinal,
                        u=u,
                        z=z,
                        denominator=denominator,
                    )
                    profiles_writer.writerow(record)
                    word_key = str(record["word"])
                    if word_key in word_keys:
                        raise ProbeInvariantError("canonical rooted word was enumerated more than once")
                    word_keys.add(word_key)
                    row_records.append(record)
                    metadata["profiles"] = int(metadata["profiles"]) + 1
                    row_counts["profiles"] += 1
                    row_counts["mechanical"] += int(record["mechanical"])
                    row_counts["endpoint_zero"] += int(record["endpoint_zero"])
                    k_hist[int(record["k_plateau"])] += 1
                    height_hist[int(record["height"])] += 1
                    runs_hist[int(record["word_one_runs"])] += 1

                    if not record["mechanical"]:
                        metadata["nonzero"] = int(metadata["nonzero"]) + 1
                        row_counts["nonzero"] += 1
                        for label in ("actual", "height", "k"):
                            passed = int(record[f"{label}_pass"])
                            row_counts[f"{label}_passes"] += passed
                            row_counts[f"{label}_rejections"] += 1 - passed
                            if not passed:
                                metadata[f"{label}_rejections"] = int(metadata[f"{label}_rejections"]) + 1
                        if not record["actual_pass"]:
                            reject_k_hist[int(record["k_plateau"])] += 1
                            witness = {
                                "n": n,
                                "u": u,
                                "z": z,
                                "ordinal": ordinal,
                                "k_plateau": record["k_plateau"],
                                "actual_margin": record["actual_margin"],
                                "word": record["word"],
                            }
                            if metadata["first_actual_rejection"] is None:
                                metadata["first_actual_rejection"] = witness
                            _write_event(events_handle, {"event": "actual_margin_rejection", **witness})
                        least = metadata["least_actual_margin"]
                        if least is None or int(record["actual_margin"]) < int(least["actual_margin"]):
                            metadata["least_actual_margin"] = {
                                "n": n,
                                "u": u,
                                "z": z,
                                "ordinal": ordinal,
                                "k_plateau": record["k_plateau"],
                                "actual_margin": record["actual_margin"],
                                "word": record["word"],
                            }

                    if record["endpoint_zero"] and not record["mechanical"]:
                        metadata["endpoint_zero"] = int(metadata["endpoint_zero"]) + 1
                        profiles_handle.flush()
                        _write_event(
                            events_handle,
                            {
                                "event": "endpoint_zero",
                                "n": n,
                                "u": u,
                                "z": z,
                                "ordinal": ordinal,
                                "word": record["word"],
                            },
                        )
                        raise EndpointZeroError("nonmechanical endpoint-zero bridge requires audit")

                    if int(metadata["profiles"]) % checkpoint_every == 0:
                        profiles_handle.flush()
                        metadata["current"] = {
                            "row": [n, u, z],
                            "ordinal": ordinal,
                            "row_profiles": row_counts["profiles"],
                        }
                        _persist(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)
                    now = time.monotonic()
                    if now - last_heartbeat >= heartbeat_seconds:
                        profiles_handle.flush()
                        if out is not None:
                            print(
                                f"[heartbeat] row=({n},{u}) ordinal={ordinal} "
                                f"actual_rejections={row_counts['actual_rejections']}",
                                file=out,
                                flush=True,
                            )
                        last_heartbeat = now

                expected = math.comb(n, u) // n
                if row_counts["profiles"] != expected:
                    raise ProbeInvariantError("row population disagrees with rational-Catalan count")
                if row_counts["mechanical"] != 1:
                    raise ProbeInvariantError("row does not contain exactly one mechanical bridge")
                if len(word_keys) != expected:
                    raise ProbeInvariantError("canonical rooted words are not unique on the row")

                eligible = [record for record in row_records if not record["mechanical"]]
                margins = [int(record["actual_margin"]) for record in eligible]
                min_record = min(eligible, key=lambda record: int(record["actual_margin"]))
                max_record = max(eligible, key=lambda record: int(record["actual_margin"]))
                row_summary = {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": n,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "expected_profiles": expected,
                    "profiles": row_counts["profiles"],
                    "mechanical": row_counts["mechanical"],
                    "nonzero": row_counts["nonzero"],
                    "endpoint_zero": row_counts["endpoint_zero"],
                    "actual_passes": row_counts["actual_passes"],
                    "actual_rejections": row_counts["actual_rejections"],
                    "height_passes": row_counts["height_passes"],
                    "height_rejections": row_counts["height_rejections"],
                    "k_passes": row_counts["k_passes"],
                    "k_rejections": row_counts["k_rejections"],
                    "k_min_nonzero": min(int(record["k_plateau"]) for record in eligible),
                    "k_max_nonzero": max(int(record["k_plateau"]) for record in eligible),
                    "k_hist_all": _json_counter(k_hist),
                    "height_hist_all": _json_counter(height_hist),
                    "word_one_runs_hist": _json_counter(runs_hist),
                    "direct_reject_k_hist": _json_counter(reject_k_hist),
                    "min_actual_margin": min(margins),
                    "min_actual_ordinal": min_record["ordinal"],
                    "max_actual_margin": max(margins),
                    "max_actual_ordinal": max_record["ordinal"],
                }
                rows_writer.writerow(row_summary)
                extrema_writer.writerows(_select_extrema(row_records))
                for handle in (profiles_handle, rows_handle, extrema_handle):
                    handle.flush()
                metadata["completed_rows"] = int(metadata["completed_rows"]) + 1
                metadata["current"] = {"row": [n, u, z], "stage": "complete"}
                _persist(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)
                _write_event(events_handle, {"event": "row_complete", **row_summary})
                if out is not None:
                    print(
                        f"[row-complete] row=({n},{u}) profiles={expected} "
                        f"direct={row_counts['actual_passes']}/{row_counts['actual_rejections']} "
                        f"height={row_counts['height_passes']}/{row_counts['height_rejections']} "
                        f"k={row_counts['k_passes']}/{row_counts['k_rejections']}",
                        file=out,
                        flush=True,
                    )
        except EndpointZeroError:
            metadata["status"] = "endpoint_zero"
            metadata["completed_unix"] = time.time()
            _persist(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)
            raise
        except Exception as error:
            metadata["status"] = "identity_failure"
            metadata["error"] = f"{type(error).__name__}: {error}"
            metadata["completed_unix"] = time.time()
            _write_event(events_handle, {"event": "identity_failure", "error": metadata["error"]})
            _persist(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)
            raise

        metadata["status"] = "complete_exact"
        metadata["current"] = None
        metadata["completed_unix"] = time.time()
        _persist(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)
        _write_event(
            events_handle,
            {
                "event": "complete_exact",
                "rows": metadata["completed_rows"],
                "profiles": metadata["profiles"],
                "actual_rejections": metadata["actual_rejections"],
            },
        )
        if out is not None:
            print(
                f"[complete] rows={metadata['completed_rows']} profiles={metadata['profiles']} "
                f"direct_rejections={metadata['actual_rejections']} "
                f"height_rejections={metadata['height_rejections']} k_rejections={metadata['k_rejections']}",
                file=out,
                flush=True,
            )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=18)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--session-name", default="ppa_p1_01")
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    metadata = run_probe(
        max_n=args.max_n,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
        out=sys.stdout,
    )
    if metadata["status"] != "complete_exact":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
