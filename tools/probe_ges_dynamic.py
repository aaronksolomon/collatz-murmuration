#!/usr/bin/env python3
"""Run the bounded Green-envelope and integer-shadowing probe series.

The exact finite probe has three parts:

1. hash monotone common-clock paths by their source numerator modulo D and
   seek an integral ordered-pulse response with positive 4-divisible root
   value that later becomes nonpositive;
2. audit the envelope flux and energy identities for every qualifying
   same-class collision in the same panel; and
3. audit pseudo-orbit departure/rejoining only for previously certified
   first-crossing cores whose parent actually decodes.

It is a falsification and structure probe, not evidence for unbounded Collatz
closure.  All arithmetic is exact and every accepted collision/core streams
to disk as it is processed.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from typing import Iterable, Iterator, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
    row_denominator,
)

ROW_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "paths",
    "residue_buckets",
    "largest_bucket",
    "same_class_pairs",
    "integral_response_pairs",
    "opi_scope_pairs",
    "zero_contact_falsifiers",
    "mixed_sign_falsifiers",
    "crossing_pairs",
    "neutral_flux_pairs",
    "proper_neutral_subflux_pairs",
    "identity_failures",
]

COLLISION_FIELDS = [
    "source_kind",
    "source_id",
    "n",
    "u",
    "z",
    "denominator",
    "path_p",
    "path_q",
    "bridge_p",
    "bridge_q",
    "equal_bridge_height",
    "delta",
    "delta_0",
    "opi_scope",
    "zero_contact",
    "mixed_sign",
    "crossing_set",
    "crossing_count",
    "upper_path",
    "local_flux",
    "odd_coefficients",
    "global_flux",
    "flux_mod_denominator",
    "proper_neutral_subflux",
    "proper_neutral_crossings",
    "energy_drop",
    "identity_ok",
]

PSEUDO_FIELDS = [
    "source_csv",
    "n",
    "u",
    "z",
    "denominator",
    "parent_bridge",
    "child_bridge",
    "parent_numerator",
    "parent_decoded",
    "parent_root_state",
    "filter_normalized_mass",
    "rung_jump",
    "overshoot",
    "corner_count",
    "integer_target",
    "drift_numerator",
    "drift_denominator",
    "first_departure_step",
    "terminal_suffix_start",
    "formal_state_rejoins",
    "last_formal_state_rejoin",
    "child_word",
    "actual_word",
    "identity_ok",
]


@dataclass(frozen=True)
class CommonClockProfile:
    path: tuple[int, ...]
    numerator: int
    states: tuple[Fraction, ...]


@dataclass
class Totals:
    rows_completed: int = 0
    paths: int = 0
    same_class_pairs: int = 0
    integral_response_pairs: int = 0
    opi_scope_pairs: int = 0
    zero_contact_falsifiers: int = 0
    mixed_sign_falsifiers: int = 0
    crossing_pairs: int = 0
    neutral_flux_pairs: int = 0
    proper_neutral_subflux_pairs: int = 0
    identity_failures: int = 0
    cores_read: int = 0
    decoded_parent_cores: int = 0
    pseudo_rows: int = 0
    max_bucket: int = 0
    max_crossings: int = 0
    certified_pairs_read: int = 0


def positive_rows(min_u: int, max_u: int) -> list[tuple[int, int, int]]:
    return [
        (u, z, denominator)
        for u in range(min_u, max_u + 1)
        for z in range(1, u)
        if (denominator := row_denominator(u, z)) > 1
    ]


def upper_path(u: int, z: int) -> tuple[int, ...]:
    return tuple((phase * z) // u for phase in range(u + 1))


def monotone_paths(u: int, z: int) -> Iterator[tuple[int, ...]]:
    """Yield all nondecreasing P with P_0=0, P_u=z, and P_t<=U_t."""
    upper = upper_path(u, z)
    current = [0] * (u + 1)

    def visit(phase: int) -> Iterator[tuple[int, ...]]:
        if phase == u:
            current[u] = z
            yield tuple(current)
            return
        for value in range(current[phase - 1], upper[phase] + 1):
            current[phase] = value
            yield from visit(phase + 1)

    yield from visit(1)


def source_numerator(path: tuple[int, ...]) -> int:
    u = len(path) - 1
    return sum((1 << (phase + path[phase])) * 3 ** (u - 1 - phase) for phase in range(u))


def common_clock_states(path: tuple[int, ...], denominator: int) -> tuple[Fraction, ...]:
    states = [Fraction(source_numerator(path), denominator)]
    for phase in range(len(path) - 1):
        states.append((3 * states[-1] + (1 << path[phase])) / 2)
    if states[-1] != (1 << path[-1]) * states[0]:
        raise ArithmeticError("common-clock boundary failed")
    return tuple(states)


def bridge_from_path(path: tuple[int, ...], *, u: int, z: int) -> tuple[int, ...]:
    return tuple(bound - value for bound, value in zip(upper_path(u, z), path, strict=True))


def response_deltas(left: CommonClockProfile, right: CommonClockProfile) -> tuple[Fraction, ...]:
    return tuple(a - b for a, b in zip(left.states, right.states, strict=True))


def proper_neutral_subset(terms: tuple[int, ...], denominator: int) -> tuple[int, ...]:
    """Return indices of a nonempty proper D-neutral subflux, if present."""
    if len(terms) < 2:
        return ()
    residues: dict[int, tuple[int, ...]] = {0: ()}
    for index, term in enumerate(terms):
        prior = tuple(residues.items())
        for residue, indices in prior:
            candidate = indices + (index,)
            new_residue = (residue + term) % denominator
            if new_residue == 0 and len(candidate) < len(terms):
                return candidate
            residues.setdefault(new_residue, candidate)
    return ()


def collision_record(
    first: CommonClockProfile,
    second: CommonClockProfile,
    *,
    u: int,
    z: int,
    denominator: int,
) -> dict[str, object] | None:
    delta = response_deltas(first, second)
    if not all(value.denominator == 1 for value in delta):
        return None
    if delta[0] == 0:
        return None
    if delta[0] < 0:
        first, second = second, first
        delta = tuple(-value for value in delta)

    delta_int = tuple(value.numerator for value in delta)
    opi_scope = delta_int[0] > 0 and delta_int[0] % 4 == 0
    zero_contact = opi_scope and any(value == 0 for value in delta_int[1:])
    mixed_sign = opi_scope and any(value < 0 for value in delta_int[1:])
    if not opi_scope and not any(a * b < 0 for a, b in zip(delta_int, delta_int[1:])):
        return {
            "_summary_only": True,
            "opi_scope": False,
            "zero_contact": False,
            "mixed_sign": False,
            "crossing_count": 0,
            "neutral_flux": False,
            "proper_neutral_subflux": False,
            "identity_ok": True,
        }

    crossings = tuple(phase for phase, (now, later) in enumerate(zip(delta_int, delta_int[1:])) if now * later < 0)
    upper_selector = tuple(0 if value > 0 else 1 for value in delta_int)
    upper_common_path = tuple(
        (first.path, second.path)[selector][phase] for phase, selector in enumerate(upper_selector)
    )
    lower_common_path = tuple(
        (second.path, first.path)[selector][phase] for phase, selector in enumerate(upper_selector)
    )
    local_flux = tuple(2 * abs(delta_int[phase + 1]) if phase in crossings else 0 for phase in range(u))
    upper_states = tuple(max(a, b) for a, b in zip(first.states, second.states, strict=True))
    lower_states = tuple(min(a, b) for a, b in zip(first.states, second.states, strict=True))
    odd_coefficients: list[int] = []
    local_ok = True
    for phase in range(u):
        flux = local_flux[phase]
        upper_source = (1 << upper_common_path[phase]) + flux
        lower_source = (1 << lower_common_path[phase]) - flux
        local_ok &= 2 * upper_states[phase + 1] - 3 * upper_states[phase] == upper_source
        local_ok &= 2 * lower_states[phase + 1] - 3 * lower_states[phase] == lower_source
        if phase in crossings:
            base = 1 << upper_common_path[phase]
            quotient, remainder = divmod(upper_source, base)
            local_ok &= remainder == 0 and quotient >= 3 and quotient % 2 == 1
            odd_coefficients.append(quotient)

    legal_upper = (
        upper_common_path[0] == 0
        and upper_common_path[-1] == z
        and all(a <= b for a, b in zip(upper_common_path, upper_common_path[1:]))
        and all(value <= bound for value, bound in zip(upper_common_path, upper_path(u, z), strict=True))
    )
    weighted_terms = tuple((1 << phase) * 3 ** (u - 1 - phase) * local_flux[phase] for phase in crossings)
    global_flux = sum(weighted_terms)
    flux_identity = denominator * first.states[0] == source_numerator(upper_common_path) + global_flux
    original_energy = sum((1 << first.path[t]) ** 2 + (1 << second.path[t]) ** 2 for t in range(u))
    envelope_energy = sum(
        ((1 << upper_common_path[t]) + local_flux[t]) ** 2 + ((1 << lower_common_path[t]) - local_flux[t]) ** 2
        for t in range(u)
    )
    energy_drop = original_energy - envelope_energy
    expected_drop = 12 * sum(abs(delta_int[t] * delta_int[t + 1]) for t in crossings)
    proper_subset = proper_neutral_subset(weighted_terms, denominator)
    identity_ok = local_ok and legal_upper and flux_identity and energy_drop == expected_drop

    bridge_first = bridge_from_path(first.path, u=u, z=z)
    bridge_second = bridge_from_path(second.path, u=u, z=z)
    return {
        "source_kind": "",
        "source_id": "",
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "path_p": json.dumps(first.path),
        "path_q": json.dumps(second.path),
        "bridge_p": json.dumps(bridge_first),
        "bridge_q": json.dumps(bridge_second),
        "equal_bridge_height": int(max(bridge_first) == max(bridge_second)),
        "delta": json.dumps(delta_int),
        "delta_0": delta_int[0],
        "opi_scope": int(opi_scope),
        "zero_contact": int(zero_contact),
        "mixed_sign": int(mixed_sign),
        "crossing_set": json.dumps(crossings),
        "crossing_count": len(crossings),
        "upper_path": json.dumps(upper_common_path),
        "local_flux": json.dumps(local_flux),
        "odd_coefficients": json.dumps(odd_coefficients),
        "global_flux": global_flux,
        "flux_mod_denominator": global_flux % denominator,
        "proper_neutral_subflux": int(bool(proper_subset)),
        "proper_neutral_crossings": json.dumps(tuple(crossings[i] for i in proper_subset)),
        "energy_drop": energy_drop,
        "identity_ok": int(identity_ok),
        "_summary_only": False,
        "neutral_flux": bool(crossings and global_flux % denominator == 0),
    }


def _physical_word(gaps: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(bit for gap in gaps for bit in (1, *(0 for _ in range(gap))))


def _formal_step(value: Fraction, bit: int) -> Fraction:
    return (3 * value + 1) / 2 if bit else value / 2


def _actual_step(value: int) -> int:
    return (3 * value + 1) // 2 if value % 2 else value // 2


def pseudo_record(row: dict[str, str], source_csv: Path) -> dict[str, object]:
    u = int(row["u"])
    z = int(row["z"])
    n = int(row["n"])
    denominator = int(row["denominator"])
    parent = tuple(json.loads(row["parent_bridge"]))
    child = tuple(json.loads(row["child_bridge"]))
    upper = upper_path(u, z)
    parent_path = tuple(bound - height for bound, height in zip(upper, parent, strict=True))
    parent_numerator = source_numerator(parent_path)
    decoded = parent_numerator % denominator == 0
    normalized_mass = int(row["filter_normalized_mass"])
    rung_jump, overshoot = divmod(normalized_mass, denominator)
    record: dict[str, object] = {
        "source_csv": str(source_csv),
        "n": n,
        "u": u,
        "z": z,
        "denominator": denominator,
        "parent_bridge": json.dumps(parent),
        "child_bridge": json.dumps(child),
        "parent_numerator": parent_numerator,
        "parent_decoded": int(decoded),
        "parent_root_state": "",
        "filter_normalized_mass": normalized_mass,
        "rung_jump": rung_jump,
        "overshoot": overshoot,
        "corner_count": int(row["corner_count"]),
        "integer_target": "",
        "drift_numerator": 4 * overshoot,
        "drift_denominator": 1 << n,
        "first_departure_step": "",
        "terminal_suffix_start": "",
        "formal_state_rejoins": "[]",
        "last_formal_state_rejoin": "",
        "child_word": "",
        "actual_word": "",
        "identity_ok": "",
    }
    if not decoded:
        return record

    root_state = parent_numerator // denominator
    target = root_state + 4 * rung_jump
    increments = lower_mechanical_increments(u, z)
    gaps = legal_gap_word(child, increments)
    word = _physical_word(gaps)
    if len(word) != n:
        raise ArithmeticError("child word length disagrees with row")
    actual = target
    formal = Fraction(target)
    actual_bits: list[int] = []
    departure: int | None = None
    rejoins: list[int] = []
    for index, expected in enumerate(word):
        observed = actual & 1
        actual_bits.append(observed)
        if departure is None and observed != expected:
            departure = index
        actual = _actual_step(actual)
        formal = _formal_step(formal, expected)
        if departure is not None and formal == actual:
            rejoins.append(index + 1)

    terminal_suffix_start = n
    while terminal_suffix_start > 0 and actual_bits[terminal_suffix_start - 1] == word[terminal_suffix_start - 1]:
        terminal_suffix_start -= 1
    expected_terminal = Fraction(target) + Fraction(4 * overshoot, 1 << n)
    identity_ok = formal == expected_terminal
    record.update(
        {
            "parent_root_state": root_state,
            "integer_target": target,
            "first_departure_step": "" if departure is None else departure,
            "terminal_suffix_start": terminal_suffix_start,
            "formal_state_rejoins": json.dumps(rejoins),
            "last_formal_state_rejoin": "" if not rejoins else rejoins[-1],
            "child_word": "".join(map(str, word)),
            "actual_word": "".join(map(str, actual_bits)),
            "identity_ok": int(identity_ok),
        }
    )
    return record


def _write_checkpoint(path: Path, *, args: argparse.Namespace, totals: Totals, status: str) -> None:
    payload = {
        "status": status,
        "updated_unix": time.time(),
        "arguments": {
            "min_u": args.min_u,
            "max_u": args.max_u,
            "ctf_pairs_csv": [str(p) for p in args.ctf_pairs_csv],
            "core_csv": [str(p) for p in args.core_csv],
        },
        "arithmetic": "exact Python integers and fractions",
        "random_seed": None,
        "totals": totals.__dict__,
    }
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _write_summary(
    path: Path,
    *,
    args: argparse.Namespace,
    totals: Totals,
    row_csv: Path,
    collision_csv: Path,
    pseudo_csv: Path,
    events_jsonl: Path,
    checkpoint_json: Path,
    log_path: Path,
    status: str,
    elapsed: float,
) -> None:
    lines = [
        "# GES Dynamic Probe Series",
        "",
        f"Status: {status}",
        "",
        "## Exact Domain",
        "",
        (f"- ordered-pulse search: every positive-$D$ row with $u$ in $[{args.min_u},{args.max_u}]$;"),
        "- common-clock paths: all nondecreasing integer paths with fixed endpoints and mechanical upper bound;",
        "- envelope audit: every pair in the listed frozen CTF same-class certificates;",
        (
            "- pseudo-orbit audit: only cores read from the listed prior exact CSV "
            "certificates whose parent numerator is divisible by $D$;"
        ),
        "- arithmetic: exact Python integers and `Fraction`; no randomness.",
        "",
        "## Current Counts",
        "",
        f"- completed rows: `{totals.rows_completed}`",
        f"- common-clock paths: `{totals.paths}`",
        f"- same-class pairs: `{totals.same_class_pairs}`",
        f"- pairs with integral response: `{totals.integral_response_pairs}`",
        f"- pairs in decoded-root OPI scope $Y_0\\in4\\mathbb Z_{{>0}}$: `{totals.opi_scope_pairs}`",
        f"- OPI zero-contact falsifiers: `{totals.zero_contact_falsifiers}`",
        f"- OPI mixed-sign falsifiers: `{totals.mixed_sign_falsifiers}`",
        f"- crossing pairs: `{totals.crossing_pairs}`",
        f"- $D$-neutral crossing-flux pairs: `{totals.neutral_flux_pairs}`",
        f"- pairs with a proper nonempty $D$-neutral crossing subflux: `{totals.proper_neutral_subflux_pairs}`",
        f"- identity failures: `{totals.identity_failures}`",
        f"- frozen CTF pairs read: `{totals.certified_pairs_read}`",
        f"- prior first-crossing cores read: `{totals.cores_read}`",
        f"- cores with decoded parents: `{totals.decoded_parent_cores}`",
        f"- pseudo-orbit rows written: `{totals.pseudo_rows}`",
        f"- largest residue bucket: `{totals.max_bucket}`",
        f"- maximum crossing count: `{totals.max_crossings}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        "",
        "## Artifacts",
        "",
        f"- row statistics: `{row_csv}`",
        f"- qualifying collisions and envelope audits: `{collision_csv}`",
        f"- decoded-parent pseudo-orbit audits: `{pseudo_csv}`",
        f"- streaming events and witnesses: `{events_jsonl}`",
        f"- checkpoint: `{checkpoint_json}`",
        f"- combined stdout/stderr log: `{log_path}`",
        "",
        "## Boundary",
        "",
        "The ordered-pulse result is only an exact finite theorem on the stated",
        "path domain.  The envelope rows audit algebraic same-class collisions;",
        "they do not assert that either individual profile decodes.  The",
        "pseudo-orbit section is intentionally empty when the supplied core",
        "certificates contain no genuinely decoded parent.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _rows_from_csvs(paths: Iterable[Path]) -> Iterator[tuple[Path, dict[str, str]]]:
    seen: set[tuple[str, ...]] = set()
    for path in paths:
        with path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                key = (
                    row["u"],
                    row["z"],
                    row["parent_bridge"],
                    row["child_bridge"],
                    row["filter_normalized_mass"],
                )
                if key not in seen:
                    seen.add(key)
                    yield path, row


def _increment_collision_counts(
    record: dict[str, object], totals: Totals, row_counts: dict[str, int] | None = None
) -> None:
    def add(name: str, amount: int = 1) -> None:
        setattr(totals, name, getattr(totals, name) + amount)
        if row_counts is not None:
            row_counts[name] += amount

    add("integral_response_pairs")
    if record["opi_scope"]:
        add("opi_scope_pairs")
    if record["zero_contact"]:
        add("zero_contact_falsifiers")
    if record["mixed_sign"]:
        add("mixed_sign_falsifiers")
    crossing_count = int(record["crossing_count"])
    if crossing_count:
        add("crossing_pairs")
        totals.max_crossings = max(totals.max_crossings, crossing_count)
    if record["neutral_flux"]:
        add("neutral_flux_pairs")
    if record["proper_neutral_subflux"]:
        add("proper_neutral_subflux_pairs")
    if not record["identity_ok"]:
        add("identity_failures")


def _profile_from_bridge(raw_bridge: str, *, u: int, z: int, denominator: int) -> CommonClockProfile:
    bridge = tuple(json.loads(raw_bridge))
    if len(bridge) != u + 1:
        raise ValueError("CTF bridge length disagrees with row")
    path = tuple(bound - height for bound, height in zip(upper_path(u, z), bridge, strict=True))
    numerator = source_numerator(path)
    return CommonClockProfile(path, numerator, common_clock_states(path, denominator))


def run_probe(args: argparse.Namespace, out: TextIO | None = sys.stdout) -> Totals:  # noqa: C901
    if args.min_u < 2 or args.min_u > args.max_u:
        raise ValueError("require 2 <= min-u <= max-u")
    prefix = args.output_prefix
    paths = {
        "rows": Path(f"{prefix}_rows.csv"),
        "collisions": Path(f"{prefix}_collisions.csv"),
        "pseudo": Path(f"{prefix}_pseudo_orbits.csv"),
        "events": Path(f"{prefix}_events.jsonl"),
        "checkpoint": Path(f"{prefix}_checkpoint.json"),
        "summary": Path(f"{prefix}_summary.md"),
    }
    for path in paths.values():
        path.parent.mkdir(parents=True, exist_ok=True)
    totals = Totals()
    started = time.monotonic()
    last_heartbeat = started

    with (
        paths["rows"].open("w", newline="", encoding="utf-8") as row_handle,
        paths["collisions"].open("w", newline="", encoding="utf-8") as collision_handle,
        paths["pseudo"].open("w", newline="", encoding="utf-8") as pseudo_handle,
        paths["events"].open("w", encoding="utf-8") as event_handle,
    ):
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        collision_writer = csv.DictWriter(collision_handle, fieldnames=COLLISION_FIELDS)
        pseudo_writer = csv.DictWriter(pseudo_handle, fieldnames=PSEUDO_FIELDS)
        row_writer.writeheader()
        collision_writer.writeheader()
        pseudo_writer.writeheader()
        event_handle.write(json.dumps({"event": "start", "min_u": args.min_u, "max_u": args.max_u}) + "\n")
        for handle in (row_handle, collision_handle, pseudo_handle, event_handle):
            handle.flush()

        for u, z, denominator in positive_rows(args.min_u, args.max_u):
            buckets: dict[int, list[CommonClockProfile]] = defaultdict(list)
            row_paths = 0
            for path in monotone_paths(u, z):
                numerator = source_numerator(path)
                profile = CommonClockProfile(path, numerator, common_clock_states(path, denominator))
                buckets[numerator % denominator].append(profile)
                row_paths += 1
                totals.paths += 1
                now = time.monotonic()
                if row_paths % args.checkpoint_interval == 0:
                    _write_checkpoint(paths["checkpoint"], args=args, totals=totals, status="running")
                if out is not None and now - last_heartbeat >= args.heartbeat_seconds:
                    print(
                        f"[heartbeat] stage=paths row=({u},{z}) paths={row_paths} total={totals.paths}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now

            largest_bucket = max(map(len, buckets.values()), default=0)
            totals.max_bucket = max(totals.max_bucket, largest_bucket)
            row_counts = {
                "same_class_pairs": 0,
                "integral_response_pairs": 0,
                "opi_scope_pairs": 0,
                "zero_contact_falsifiers": 0,
                "mixed_sign_falsifiers": 0,
                "crossing_pairs": 0,
                "neutral_flux_pairs": 0,
                "proper_neutral_subflux_pairs": 0,
                "identity_failures": 0,
            }
            for bucket in buckets.values():
                for first, second in combinations(bucket, 2):
                    row_counts["same_class_pairs"] += 1
                    totals.same_class_pairs += 1
                    record = collision_record(first, second, u=u, z=z, denominator=denominator)
                    if record is None:
                        continue
                    _increment_collision_counts(record, totals, row_counts)
                    if not record["_summary_only"]:
                        record["source_kind"] = "abstract_path_hash"
                        record["source_id"] = f"u{u}_z{z}_pair{row_counts['same_class_pairs']}"
                        collision_writer.writerow({field: record[field] for field in COLLISION_FIELDS})
                        collision_handle.flush()
                        event_handle.write(json.dumps({"event": "collision", **record}, default=str) + "\n")
                        event_handle.flush()
                    now = time.monotonic()
                    if out is not None and now - last_heartbeat >= args.heartbeat_seconds:
                        print(
                            f"[heartbeat] stage=pairs row=({u},{z}) "
                            f"pairs={row_counts['same_class_pairs']} "
                            f"collisions={row_counts['crossing_pairs']}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now

            row_writer.writerow(
                {
                    "n": u + z,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "paths": row_paths,
                    "residue_buckets": len(buckets),
                    "largest_bucket": largest_bucket,
                    **row_counts,
                }
            )
            totals.rows_completed += 1
            row_handle.flush()
            event_handle.write(
                json.dumps({"event": "row_complete", "u": u, "z": z, "paths": row_paths, **row_counts}) + "\n"
            )
            event_handle.flush()
            _write_checkpoint(paths["checkpoint"], args=args, totals=totals, status="running")
            _write_summary(
                paths["summary"],
                args=args,
                totals=totals,
                row_csv=paths["rows"],
                collision_csv=paths["collisions"],
                pseudo_csv=paths["pseudo"],
                events_jsonl=paths["events"],
                checkpoint_json=paths["checkpoint"],
                log_path=args.log_path,
                status="running",
                elapsed=time.monotonic() - started,
            )
            if out is not None:
                print(
                    f"[row] (u,z)=({u},{z}) paths={row_paths} "
                    f"same_class={row_counts['same_class_pairs']} "
                    f"opi={row_counts['opi_scope_pairs']} "
                    f"mixed={row_counts['mixed_sign_falsifiers']}",
                    file=out,
                    flush=True,
                )

        for ctf_path in args.ctf_pairs_csv:
            with ctf_path.open(newline="", encoding="utf-8") as ctf_handle:
                for raw in csv.DictReader(ctf_handle):
                    u = int(raw["u"])
                    z = int(raw["z"])
                    denominator = int(raw["denominator"])
                    first = _profile_from_bridge(raw["left_bridge"], u=u, z=z, denominator=denominator)
                    second = _profile_from_bridge(raw["right_bridge"], u=u, z=z, denominator=denominator)
                    totals.certified_pairs_read += 1
                    totals.same_class_pairs += 1
                    if first.numerator % denominator != second.numerator % denominator:
                        raise ArithmeticError(f"{raw['pair_id']}: CTF pair is not common-clock same-class")
                    record = collision_record(first, second, u=u, z=z, denominator=denominator)
                    if record is None:
                        raise ArithmeticError(f"{raw['pair_id']}: CTF pair has nonintegral common-clock response")
                    _increment_collision_counts(record, totals)
                    record["source_kind"] = "frozen_ctf_pair"
                    record["source_id"] = raw["pair_id"]
                    collision_writer.writerow({field: record[field] for field in COLLISION_FIELDS})
                    collision_handle.flush()
                    event_handle.write(json.dumps({"event": "ctf_pair", **record}, default=str) + "\n")
                    event_handle.flush()
                    if totals.certified_pairs_read % args.checkpoint_interval == 0:
                        _write_checkpoint(paths["checkpoint"], args=args, totals=totals, status="running")
                    now = time.monotonic()
                    if out is not None and now - last_heartbeat >= args.heartbeat_seconds:
                        print(
                            "[heartbeat] stage=ctf "
                            f"pairs={totals.certified_pairs_read} crossings={totals.crossing_pairs}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now

        _write_checkpoint(paths["checkpoint"], args=args, totals=totals, status="running")

        for source_csv, core_row in _rows_from_csvs(args.core_csv):
            totals.cores_read += 1
            record = pseudo_record(core_row, source_csv)
            if not record["parent_decoded"]:
                continue
            totals.decoded_parent_cores += 1
            totals.pseudo_rows += 1
            pseudo_writer.writerow(record)
            pseudo_handle.flush()
            event_handle.write(json.dumps({"event": "pseudo_orbit", **record}) + "\n")
            event_handle.flush()
            if not record["identity_ok"]:
                totals.identity_failures += 1
            if out is not None:
                print(
                    f"[pseudo] row=({record['u']},{record['z']}) "
                    f"departure={record['first_departure_step']} "
                    f"suffix={record['terminal_suffix_start']}",
                    file=out,
                    flush=True,
                )

    _write_checkpoint(paths["checkpoint"], args=args, totals=totals, status="completed")
    _write_summary(
        paths["summary"],
        args=args,
        totals=totals,
        row_csv=paths["rows"],
        collision_csv=paths["collisions"],
        pseudo_csv=paths["pseudo"],
        events_jsonl=paths["events"],
        checkpoint_json=paths["checkpoint"],
        log_path=args.log_path,
        status="completed",
        elapsed=time.monotonic() - started,
    )
    if out is not None:
        print(f"[done] {totals}", file=out, flush=True)
    return totals


def build_arg_parser() -> argparse.ArgumentParser:
    today = date.today().isoformat().replace("-", "")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=12)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-interval", type=int, default=500)
    parser.add_argument(
        "--ctf-pairs-csv",
        type=Path,
        action="append",
        default=[],
        help="Frozen CTF same-class pair certificate; may be repeated.",
    )
    parser.add_argument(
        "--core-csv",
        type=Path,
        action="append",
        default=[],
        help="Prior exact first-crossing core CSV; may be repeated.",
    )
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path(f"working_data/green_envelope_shadowing/ges_dynamic_{today}"),
    )
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path(f"working_data/green_envelope_shadowing/ges_dynamic_{today}.log"),
    )
    return parser


def main() -> None:
    run_probe(build_arg_parser().parse_args())


if __name__ == "__main__":
    main()
