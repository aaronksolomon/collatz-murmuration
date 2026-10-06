#!/usr/bin/env python3
"""Decompose rooted small-ball multiplicity and rotation-offset overlap."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import resource
import signal
import statistics
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_smallballs import centered_distance

SCHEMA_VERSION = 1
PANEL_NAMES = ("fixed-k8", "fixed-k12", "scaled-q50")
EXPECTED_HASHES = {
    "profiles": "c55b5005172fbdd4c5d62622af0e494971532f0deb59faae213ff0cfbc9b9395",
    "labels": "a17090e4893ab19c5765ca9accaf4eb6977511324b35244ac7ff03ee1db952f3",
    "rows": "17b77c8f581543c714142dae78dfcc75ad83b1cdfa48547c3a60de407484acdd",
}
TOPOLOGY_LABEL_COUNT = 8
OFFSET_LABEL_COUNT = 4
CHECKPOINT_EVERY = 100
HEARTBEAT_SECONDS = 3.0
WALL_CEILING_SECONDS = 30 * 60
RSS_CEILING_BYTES = 4 * 1024**3


@dataclass(frozen=True)
class InputPaths:
    profiles: Path
    labels: Path
    rows: Path


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    labels: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.profiles, self.labels, self.rows, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ResourceStop(RuntimeError):
    """Raised after checkpointing when a declared resource ceiling is met."""


def input_paths(prefix: Path) -> InputPaths:
    return InputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        labels=prefix.with_name(prefix.name + "-labels.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.jsonl"),
    )


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.jsonl"),
        labels=prefix.with_name(prefix.name + "-labels.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def decode_word(word_hex: str, n: int) -> tuple[int, ...]:
    bits = tuple(int(bit) for bit in bin(int(word_hex, 16))[2:].zfill(n))
    if len(bits) != n or bits[0] != 1:
        raise ArithmeticError("packed canonical word has invalid length or root")
    return bits


def root_multipliers(bits: Sequence[int], determinant: int) -> tuple[int, ...]:
    inverse_two = pow(2, -1, determinant)
    multiplier = 1
    values = []
    for bit in bits:
        values.append(multiplier)
        multiplier = multiplier * (3 if bit else 1) * inverse_two % determinant
    if multiplier != 1:
        raise ArithmeticError("root multiplier orbit did not close")
    return tuple(values)


def rotate_mask(mask: int, offset: int, n: int) -> int:
    full = (1 << n) - 1
    offset %= n
    if offset == 0:
        return mask & full
    return ((mask << offset) & full) | (mask >> (n - offset))


def mask_components(mask: int, n: int) -> int:
    if mask == 0:
        return 0
    full = (1 << n) - 1
    if mask == full:
        return 1
    predecessor = rotate_mask(mask, 1, n)
    return (mask & (~predecessor & full)).bit_count()


def longest_cyclic_run(mask: int, n: int) -> int:
    if mask == 0:
        return 0
    full = (1 << n) - 1
    if mask == full:
        return n
    text = format(mask, f"0{n}b")
    return min(n, max(len(run) for run in (text + text).split("0")))


def offset_spectrum(mask: int, n: int) -> list[int]:
    return [(mask & rotate_mask(mask, offset, n)).bit_count() for offset in range(1, (n + 1) // 2)]


def sparse_histogram(histogram: Sequence[int]) -> dict[str, int]:
    return {str(index): value for index, value in enumerate(histogram) if value}


def empty_stat(n: int, *, topology: bool) -> dict[str, object]:
    record: dict[str, object] = {
        "histogram": [0] * (n + 1),
        "total_hits": 0,
        "any_profiles": 0,
        "pair_count": 0,
        "triple_count": 0,
        "sum_squares": 0,
        "maximum_hits": 0,
    }
    if topology:
        record.update(
            {
                "component_histogram": [0] * (n + 1),
                "run_histogram": [0] * (n + 1),
                "component_sum_on_hits": 0,
                "run_sum_on_hits": 0,
                "maximum_components": 0,
                "maximum_run": 0,
            }
        )
    return record


def update_stat(stat: dict[str, object], hits: int, components: int | None = None, run: int | None = None) -> None:
    histogram = stat["histogram"]
    assert isinstance(histogram, list)
    histogram[hits] += 1
    stat["total_hits"] = int(stat["total_hits"]) + hits
    stat["any_profiles"] = int(stat["any_profiles"]) + int(hits > 0)
    stat["pair_count"] = int(stat["pair_count"]) + math.comb(hits, 2)
    stat["triple_count"] = int(stat["triple_count"]) + math.comb(hits, 3)
    stat["sum_squares"] = int(stat["sum_squares"]) + hits * hits
    stat["maximum_hits"] = max(int(stat["maximum_hits"]), hits)
    if components is None or run is None:
        return
    component_histogram = stat["component_histogram"]
    run_histogram = stat["run_histogram"]
    assert isinstance(component_histogram, list) and isinstance(run_histogram, list)
    component_histogram[components] += 1
    run_histogram[run] += 1
    if hits:
        stat["component_sum_on_hits"] = int(stat["component_sum_on_hits"]) + components
        stat["run_sum_on_hits"] = int(stat["run_sum_on_hits"]) + run
    stat["maximum_components"] = max(int(stat["maximum_components"]), components)
    stat["maximum_run"] = max(int(stat["maximum_run"]), run)


def serialize_stat(stat: dict[str, object]) -> dict[str, object]:
    total = int(stat["total_hits"])
    any_profiles = int(stat["any_profiles"])
    sum_squares = int(stat["sum_squares"])
    record: dict[str, object] = {
        "histogram": sparse_histogram(stat["histogram"]),
        "total_hits": total,
        "any_profiles": any_profiles,
        "pair_count": int(stat["pair_count"]),
        "triple_count": int(stat["triple_count"]),
        "sum_squares": sum_squares,
        "maximum_hits": int(stat["maximum_hits"]),
        "conditional_hit_mean_numerator": total,
        "conditional_hit_mean_denominator": any_profiles,
        "effective_profiles_numerator": total * total,
        "effective_profiles_denominator": sum_squares,
    }
    if "component_histogram" in stat:
        record.update(
            {
                "component_histogram": sparse_histogram(stat["component_histogram"]),
                "run_histogram": sparse_histogram(stat["run_histogram"]),
                "component_sum_on_hits": int(stat["component_sum_on_hits"]),
                "run_sum_on_hits": int(stat["run_sum_on_hits"]),
                "maximum_components": int(stat["maximum_components"]),
                "maximum_run": int(stat["maximum_run"]),
            }
        )
    return record


def rank_record(values: Sequence[int]) -> dict[str, object]:
    zero = values[0]
    controls = tuple(values[1:])
    median = int(statistics.median(controls))
    deviation = abs(zero - median)
    return {
        "zero": zero,
        "control_median": median,
        "control_minimum": min(controls),
        "control_maximum": max(controls),
        "zero_rank_low": 1 + sum(value < zero for value in controls),
        "zero_rank_high": 1 + sum(value <= zero for value in controls),
        "p_mc_numerator": 1 + sum(abs(value - median) >= deviation for value in controls),
        "p_mc_denominator": len(values),
        "ratio": zero / median if median else None,
    }


def disposition(fixed: dict[str, object], covariant: dict[str, object]) -> str:
    q_fixed = fixed["ratio"]
    q_covariant = covariant["ratio"]
    if not isinstance(q_fixed, float) or not isinstance(q_covariant, float) or q_fixed <= 0 or q_covariant <= 0:
        return "mixed"
    if (
        int(covariant["p_mc_numerator"]) >= 2
        and 0.8 <= q_covariant <= 1.25
        and abs(math.log(q_covariant)) <= 0.5 * abs(math.log(q_fixed))
    ):
        return "covariant_absorption"
    if int(covariant["p_mc_numerator"]) == 1 and not 0.8 < q_covariant < 1.25:
        return "persistent_residual"
    return "mixed"


def append_json(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()


def write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def max_rss_bytes() -> int:
    value = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    return value if sys.platform == "darwin" else value * 1024


def summary_text(state: dict[str, object]) -> str:
    return "\n".join(
        [
            "# EIS Rooted-Overlap 01 — Operational Manifest",
            "",
            f"Status: {state['status']}",
            "",
            f"- termination: `{state.get('termination')}`",
            f"- rows completed: `{state['rows_completed']}`/`{state['rows_scheduled']}`",
            f"- profiles processed: `{state['profiles_processed']}`/`{state['profiles_scheduled']}`",
            f"- rooted residues reconstructed: `{state['rooted_residues']}`",
            f"- maximum RSS bytes: `{state.get('max_rss_bytes')}`",
            f"- input prefix: `{state['input_prefix']}`",
            f"- output prefix: `{state['output_prefix']}`",
            f"- log: `{state['log_path']}`",
            f"- session: `{state['session_name']}`",
            f"- command: `{state['command']}`",
            "",
            "## Artifacts",
            "",
            f"- derived profiles: `{state['output_prefix']}-profiles.jsonl`",
            f"- label panels: `{state['output_prefix']}-labels.jsonl`",
            f"- row decompositions: `{state['output_prefix']}-rows.jsonl`",
            f"- events: `{state['output_prefix']}-events.jsonl`",
            f"- checkpoint: `{state['output_prefix']}-checkpoint.json`",
            "- status check while active: `screen -ls` and tail the recorded log",
            "",
            "This is deterministic postprocessing of EIS-smallball-01 discovery profiles.",
            "It is not held-out replication or RT-2.",
            "",
        ]
    )


def checkpoint(state: dict[str, object], paths: OutputPaths, handles: Iterable[TextIO] = ()) -> None:
    for handle in handles:
        handle.flush()
    state["updated_unix"] = time.time()
    state["max_rss_bytes"] = max_rss_bytes()
    write_json_atomic(paths.checkpoint, state)
    paths.summary.write_text(summary_text(state), encoding="utf-8")


def load_jsonl(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def validate_inputs(paths: InputPaths, expected_hashes: dict[str, str] | None) -> dict[str, str]:
    hashes = {
        "profiles": sha256_file(paths.profiles),
        "labels": sha256_file(paths.labels),
        "rows": sha256_file(paths.rows),
    }
    if expected_hashes is not None and hashes != expected_hashes:
        raise ValueError(f"input hash mismatch: {hashes}")
    return hashes


def _row_stats(n: int, label_count: int, topology_count: int) -> tuple[dict[str, object], dict[str, object]]:
    all_fixed = {
        panel: [empty_stat(n, topology=False) for _ in range(label_count)] for panel in PANEL_NAMES
    }
    topology = {
        mode: {
            panel: [empty_stat(n, topology=True) for _ in range(topology_count)] for panel in PANEL_NAMES
        }
        for mode in ("fixed", "covariant")
    }
    return all_fixed, topology


def _empty_offsets(n: int, offset_count: int) -> tuple[dict[str, object], dict[str, object]]:
    offsets = {
        mode: {
            panel: [[0] * ((n - 1) // 2) for _ in range(offset_count)] for panel in PANEL_NAMES
        }
        for mode in ("fixed", "covariant")
    }
    marginals = {
        mode: {panel: [[0] * n for _ in range(offset_count)] for panel in PANEL_NAMES}
        for mode in ("fixed", "covariant")
    }
    return offsets, marginals


def _update_offset_aggregate(target: list[int], mask: int, n: int) -> None:
    for index, value in enumerate(offset_spectrum(mask, n)):
        target[index] += value


def _serialize_offset(
    observed: list[int], marginals: list[int], samples: int, pair_count: int
) -> dict[str, object]:
    n = len(marginals)
    if sum(observed) != pair_count:
        raise ArithmeticError("offset spectrum did not reconstruct pair count")
    expectation_numerators = []
    ratio_records = []
    for offset, value in enumerate(observed, start=1):
        expectation = sum(marginals[j] * marginals[(j + offset) % n] for j in range(n))
        expectation_numerators.append(expectation)
        if expectation:
            ratio_records.append((samples * value / expectation, offset))
    maximum_ratio, maximizing_offset = max(ratio_records, default=(None, None))
    maximum_observed = max(observed, default=0)
    return {
        "observed": observed,
        "phase_marginals": marginals,
        "independence_expectation_numerators": expectation_numerators,
        "independence_denominator": samples,
        "maximum_observed": maximum_observed,
        "maximizing_observed_offsets": [
            index + 1 for index, value in enumerate(observed) if value == maximum_observed
        ],
        "maximum_observed_to_independence_ratio": maximum_ratio,
        "maximizing_ratio_offset": maximizing_offset,
        "maximizing_ratio_normalized_offset": maximizing_offset / n if maximizing_offset else None,
    }


def _row_rank_records(topology: dict[str, object], panel: str) -> dict[str, object]:
    records: dict[str, object] = {}
    for mode in ("fixed", "covariant"):
        stats = topology[mode][panel]
        records[mode] = {
            metric: rank_record([int(stat[metric]) for stat in stats])
            for metric in ("total_hits", "any_profiles", "pair_count", "triple_count")
        }
    fixed_any = records["fixed"]["any_profiles"]
    covariant_any = records["covariant"]["any_profiles"]
    records["profile_union_disposition"] = disposition(fixed_any, covariant_any)
    return records


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    input_prefix: Path,
    output_prefix: Path,
    topology_label_count: int,
    offset_label_count: int,
    checkpoint_every: int,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_hashes: dict[str, str] | None = EXPECTED_HASHES,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if not 2 <= topology_label_count or not 1 <= offset_label_count <= topology_label_count:
        raise ValueError("invalid label panel sizes")
    if checkpoint_every < 1 or heartbeat_seconds <= 0:
        raise ValueError("invalid streaming controls")
    inputs = input_paths(input_prefix)
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists() or path.with_suffix(path.suffix + ".tmp").exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing artifacts: {existing}")
    hashes = validate_inputs(inputs, expected_hashes)
    label_rows = load_jsonl(inputs.labels)
    predecessor_rows = load_jsonl(inputs.rows)
    if len(label_rows) != len(predecessor_rows) or not label_rows:
        raise ValueError("predecessor row streams disagree")
    scheduled_profiles = sum(int(row["samples"]) for row in predecessor_rows)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for path in paths.streams():
        path.touch()

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "termination": None,
        "rows_scheduled": len(predecessor_rows),
        "rows_completed": 0,
        "profiles_scheduled": scheduled_profiles,
        "profiles_processed": 0,
        "rooted_residues": 0,
        "topology_label_count": topology_label_count,
        "offset_label_count": offset_label_count,
        "input_hashes": hashes,
        "input_prefix": str(input_prefix),
        "output_prefix": str(output_prefix),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "current": None,
        "started_unix": time.time(),
    }
    started_monotonic = time.monotonic()
    last_heartbeat = started_monotonic
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    try:
        with (
            inputs.profiles.open(newline="", encoding="utf-8") as input_handle,
            paths.profiles.open("a", encoding="utf-8") as profile_handle,
            paths.labels.open("a", encoding="utf-8") as label_handle,
            paths.rows.open("a", encoding="utf-8") as row_handle,
            paths.events.open("a", encoding="utf-8") as event_handle,
        ):
            handles = (profile_handle, label_handle, row_handle, event_handle)
            reader = csv.DictReader(input_handle)
            append_json(event_handle, {"event": "started", "time": time.time(), "input_hashes": hashes})
            checkpoint(state, paths, handles)

            def service(*, force: bool = False) -> None:
                nonlocal last_heartbeat
                now = time.monotonic()
                if force or now - last_heartbeat >= heartbeat_seconds:
                    current = state["current"] or {}
                    print(
                        f"[heartbeat] row={current.get('row_index')} sample={current.get('sample')} "
                        f"profiles={state['profiles_processed']} roots={state['rooted_residues']} "
                        f"rss={max_rss_bytes()}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now
                if deferred.signal_name:
                    state["status"] = "stopped"
                    state["termination"] = f"signal_{deferred.signal_name}"
                    checkpoint(state, paths, handles)
                    raise ResourceStop(str(state["termination"]))
                if now - started_monotonic >= WALL_CEILING_SECONDS:
                    state["status"] = "stopped"
                    state["termination"] = "wall_ceiling"
                    checkpoint(state, paths, handles)
                    raise ResourceStop("wall ceiling")
                if max_rss_bytes() >= RSS_CEILING_BYTES:
                    state["status"] = "stopped"
                    state["termination"] = "rss_ceiling"
                    checkpoint(state, paths, handles)
                    raise ResourceStop("RSS ceiling")

            for row_offset, (label_row, predecessor_row) in enumerate(zip(label_rows, predecessor_rows), start=1):
                row_started = time.monotonic()
                n = int(predecessor_row["n"])
                u = int(predecessor_row["u"])
                determinant = int(predecessor_row["D"])
                samples = int(predecessor_row["samples"])
                if n % 2 == 0:
                    raise ValueError("offset half-spectrum requires odd row length")
                if any(int(label_row[key]) != int(predecessor_row[key]) for key in ("row_index", "n", "u", "D")):
                    raise ValueError("predecessor label and row records disagree")
                labels = tuple(int(value) for value in label_row["labels"])
                if topology_label_count > len(labels):
                    raise ValueError("topology label panel exceeds predecessor labels")
                rooted_panel_names = tuple(predecessor_row["rooted_panel_names"])
                panel_indices = {panel: rooted_panel_names.index(panel) for panel in PANEL_NAMES}
                rooted_panels = {record["name"]: int(record["radius"]) for record in label_row["rooted_panels"]}
                radii = tuple(rooted_panels[panel] for panel in PANEL_NAMES)
                append_json(
                    label_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_offset,
                        "n": n,
                        "u": u,
                        "D": determinant,
                        "panels": [{"name": panel, "radius": rooted_panels[panel]} for panel in PANEL_NAMES],
                        "topology_labels": [
                            {
                                "label_index": index,
                                "label": labels[index],
                                "gcd_D": math.gcd(labels[index], determinant),
                            }
                            for index in range(topology_label_count)
                        ],
                        "offset_label_indices": list(range(offset_label_count)),
                    },
                )
                all_fixed, topology = _row_stats(n, len(labels), topology_label_count)
                offsets, marginals = _empty_offsets(n, offset_label_count)
                orbit_histograms = [[0] * (n + 1) for _ in range(topology_label_count)]
                multiplier_orbit_histogram = [0] * (n + 1)
                state["current"] = {"row_index": row_offset, "n": n, "u": u, "sample": 0}

                for sample_index in range(1, samples + 1):
                    service()
                    try:
                        record = next(reader)
                    except StopIteration as error:
                        raise ValueError("profile stream ended before scheduled count") from error
                    if (
                        int(record["row_index"]) != row_offset
                        or int(record["sample_index"]) != sample_index
                        or int(record["n"]) != n
                        or int(record["u"]) != u
                    ):
                        raise ValueError("profile stream order or row identity changed")
                    word_hex = record["word_hex"]
                    if hashlib.sha256(word_hex.encode()).hexdigest() != record["word_sha256"]:
                        raise ArithmeticError("packed word digest mismatch")
                    bits = decode_word(word_hex, n)
                    if sum(bits) != u:
                        raise ArithmeticError("packed word weight changed")
                    canonical_residue = int(record["canonical_residue"])
                    multipliers = root_multipliers(bits, determinant)
                    roots = tuple(multiplier * canonical_residue % determinant for multiplier in multipliers)
                    zero_rotation = min(
                        range(n),
                        key=lambda phase: (
                            centered_distance(roots[phase], 0, determinant),
                            roots[phase],
                            phase,
                        ),
                    )
                    if (
                        centered_distance(roots[zero_rotation], 0, determinant)
                        != int(record["rooted_zero_minimum"])
                        or zero_rotation != int(record["rooted_zero_rotation"])
                    ):
                        raise ArithmeticError("stored rooted-zero witness did not reconstruct")
                    stored_hits = json.loads(record["rooted_hits_json"])
                    if len(stored_hits) != len(rooted_panel_names) * len(labels):
                        raise ArithmeticError("stored rooted hit array has wrong shape")
                    for panel, source_index in panel_indices.items():
                        for label_index in range(len(labels)):
                            hits = int(stored_hits[source_index * len(labels) + label_index])
                            update_stat(all_fixed[panel][label_index], hits)

                    fixed_masks = [[0] * len(PANEL_NAMES) for _ in range(topology_label_count)]
                    covariant_masks = [[0] * len(PANEL_NAMES) for _ in range(topology_label_count)]
                    fixed_components = [[0] * len(PANEL_NAMES) for _ in range(topology_label_count)]
                    covariant_components = [[0] * len(PANEL_NAMES) for _ in range(topology_label_count)]
                    fixed_runs = [[0] * len(PANEL_NAMES) for _ in range(topology_label_count)]
                    covariant_runs = [[0] * len(PANEL_NAMES) for _ in range(topology_label_count)]
                    selected_labels = labels[:topology_label_count]
                    for phase, (root, multiplier) in enumerate(zip(roots, multipliers)):
                        phase_bit = 1 << phase
                        for label_index, label in enumerate(selected_labels):
                            fixed_distance = centered_distance(root, label, determinant)
                            covariant_residue = multiplier * ((canonical_residue - label) % determinant) % determinant
                            covariant_distance = centered_distance(covariant_residue, 0, determinant)
                            for panel_index, radius in enumerate(radii):
                                if fixed_distance <= radius:
                                    fixed_masks[label_index][panel_index] |= phase_bit
                                    if label_index < offset_label_count:
                                        marginals["fixed"][PANEL_NAMES[panel_index]][label_index][phase] += 1
                                if covariant_distance <= radius:
                                    covariant_masks[label_index][panel_index] |= phase_bit
                                    if label_index < offset_label_count:
                                        marginals["covariant"][PANEL_NAMES[panel_index]][label_index][phase] += 1
                    for panel_index, panel in enumerate(PANEL_NAMES):
                        for label_index in range(topology_label_count):
                            fixed_mask = fixed_masks[label_index][panel_index]
                            covariant_mask = covariant_masks[label_index][panel_index]
                            expected_hits = int(
                                stored_hits[panel_indices[panel] * len(labels) + label_index]
                            )
                            if fixed_mask.bit_count() != expected_hits:
                                raise ArithmeticError("fixed mask did not reproduce predecessor hit count")
                            if label_index == 0 and fixed_mask != covariant_mask:
                                raise ArithmeticError("zero fixed and covariant masks differ")
                            for mode, mask in (("fixed", fixed_mask), ("covariant", covariant_mask)):
                                hits = mask.bit_count()
                                components = mask_components(mask, n)
                                run = longest_cyclic_run(mask, n)
                                if mode == "fixed":
                                    fixed_components[label_index][panel_index] = components
                                    fixed_runs[label_index][panel_index] = run
                                else:
                                    covariant_components[label_index][panel_index] = components
                                    covariant_runs[label_index][panel_index] = run
                                update_stat(topology[mode][panel][label_index], hits, components, run)
                                if label_index < offset_label_count:
                                    _update_offset_aggregate(offsets[mode][panel][label_index], mask, n)
                    orbit_sizes = []
                    multiplier_orbit_size = len(set(multipliers))
                    multiplier_orbit_histogram[multiplier_orbit_size] += 1
                    for label_index, label in enumerate(selected_labels):
                        size = len({multiplier * label % determinant for multiplier in multipliers})
                        orbit_histograms[label_index][size] += 1
                        orbit_sizes.append(size)
                    if orbit_sizes[0] != 1:
                        raise ArithmeticError("zero transported-target orbit is not fixed")
                    append_json(
                        profile_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_offset,
                            "n": n,
                            "u": u,
                            "sample_index": sample_index,
                            "word_sha256": record["word_sha256"],
                            "fixed_hits": [value.bit_count() for masks in fixed_masks for value in masks],
                            "covariant_hits": [value.bit_count() for masks in covariant_masks for value in masks],
                            "fixed_components": [value for values in fixed_components for value in values],
                            "covariant_components": [value for values in covariant_components for value in values],
                            "fixed_longest_runs": [value for values in fixed_runs for value in values],
                            "covariant_longest_runs": [value for values in covariant_runs for value in values],
                            "transported_target_orbit_sizes": orbit_sizes,
                            "multiplier_orbit_size": multiplier_orbit_size,
                        },
                    )
                    state["profiles_processed"] = int(state["profiles_processed"]) + 1
                    state["rooted_residues"] = int(state["rooted_residues"]) + n
                    state["current"] = {
                        "row_index": row_offset,
                        "n": n,
                        "u": u,
                        "sample": sample_index,
                        "zero_fixed_any": {
                            panel: int(topology["fixed"][panel][0]["any_profiles"]) for panel in PANEL_NAMES
                        },
                        "zero_covariant_any": {
                            panel: int(topology["covariant"][panel][0]["any_profiles"]) for panel in PANEL_NAMES
                        },
                    }
                    if sample_index % checkpoint_every == 0:
                        checkpoint(state, paths, handles)
                    service()

                for panel in PANEL_NAMES:
                    for label_index in range(topology_label_count):
                        stored = all_fixed[panel][label_index]
                        reconstructed = topology["fixed"][panel][label_index]
                        for key in (
                            "histogram",
                            "total_hits",
                            "any_profiles",
                            "pair_count",
                            "triple_count",
                            "sum_squares",
                            "maximum_hits",
                        ):
                            if stored[key] != reconstructed[key]:
                                raise ArithmeticError(f"fixed topology statistic mismatch: {panel} {label_index} {key}")
                serialized_topology = {
                    mode: {
                        panel: [serialize_stat(stat) for stat in topology[mode][panel]] for panel in PANEL_NAMES
                    }
                    for mode in ("fixed", "covariant")
                }
                serialized_offsets = {
                    mode: {
                        panel: [
                            _serialize_offset(
                                offsets[mode][panel][label_index],
                                marginals[mode][panel][label_index],
                                samples,
                                int(topology[mode][panel][label_index]["pair_count"]),
                            )
                            for label_index in range(offset_label_count)
                        ]
                        for panel in PANEL_NAMES
                    }
                    for mode in ("fixed", "covariant")
                }
                ranks = {panel: _row_rank_records(topology, panel) for panel in PANEL_NAMES}
                row_record = {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_offset,
                    "n": n,
                    "u": u,
                    "D": determinant,
                    "samples": samples,
                    "panels": list(PANEL_NAMES),
                    "topology_label_indices": list(range(topology_label_count)),
                    "offset_label_indices": list(range(offset_label_count)),
                    "fixed_all_label_stats": {
                        panel: [serialize_stat(stat) for stat in all_fixed[panel]] for panel in PANEL_NAMES
                    },
                    "topology_stats": serialized_topology,
                    "offset_stats": serialized_offsets,
                    "target_orbit_histograms": [sparse_histogram(hist) for hist in orbit_histograms],
                    "multiplier_orbit_histogram": sparse_histogram(multiplier_orbit_histogram),
                    "ranks_and_dispositions": ranks,
                    "elapsed_seconds": time.monotonic() - row_started,
                }
                append_json(row_handle, row_record)
                append_json(
                    event_handle,
                    {
                        "event": "row_complete",
                        "time": time.time(),
                        "row_index": row_offset,
                        "n": n,
                        "u": u,
                        "samples": samples,
                        "dispositions": {
                            panel: ranks[panel]["profile_union_disposition"] for panel in PANEL_NAMES
                        },
                    },
                )
                state["rows_completed"] = int(state["rows_completed"]) + 1
                state["current"] = {"row_index": row_offset, "mode": "complete"}
                checkpoint(state, paths, handles)
                print(
                    f"[row-complete] row={row_offset}/{len(predecessor_rows)} n={n} u={u} "
                    f"profiles={samples} dispositions="
                    f"{','.join(str(ranks[p]['profile_union_disposition']) for p in PANEL_NAMES)} "
                    f"elapsed={row_record['elapsed_seconds']:.3f}s",
                    file=out,
                    flush=True,
                )

            try:
                extra = next(reader)
            except StopIteration:
                extra = None
            if extra is not None:
                raise ValueError("profile stream contains unscheduled trailing rows")
            state["status"] = "complete"
            state["termination"] = "stored_profile_decomposition_complete"
            state["current"] = None
            state["completed_unix"] = time.time()
            append_json(
                event_handle,
                {"event": "complete", "time": state["completed_unix"], "termination": state["termination"]},
            )
            checkpoint(state, paths, handles)
            print(
                f"[complete] termination={state['termination']} rows={state['rows_completed']} "
                f"profiles={state['profiles_processed']} roots={state['rooted_residues']}",
                file=out,
                flush=True,
            )
    except ResourceStop:
        print(
            f"[stopped] termination={state['termination']} rows={state['rows_completed']} "
            f"profiles={state['profiles_processed']}",
            file=out,
            flush=True,
        )
    except BaseException as error:
        state["status"] = "failed"
        state["termination"] = "correctness_failure"
        state["error"] = f"{type(error).__name__}: {error}"
        checkpoint(state, paths)
        raise
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
    return state


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-prefix",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/EIS-smallball-01"),
    )
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/EIS-overlap-01"),
    )
    parser.add_argument("--topology-label-count", type=int, default=TOPOLOGY_LABEL_COUNT)
    parser.add_argument("--offset-label-count", type=int, default=OFFSET_LABEL_COUNT)
    parser.add_argument("--checkpoint-every", type=int, default=CHECKPOINT_EVERY)
    parser.add_argument("--heartbeat-seconds", type=float, default=HEARTBEAT_SECONDS)
    parser.add_argument("--session-name", default="eis_overlap_01")
    parser.add_argument(
        "--log-path", type=Path, default=Path("working_data/endpoint-image-tractability/EIS-overlap-01.log")
    )
    parser.add_argument("--command", default="tools/probe_eis_overlap.py")
    args = parser.parse_args()
    state = run_probe(
        input_prefix=args.input_prefix,
        output_prefix=args.output_prefix,
        topology_label_count=args.topology_label_count,
        offset_label_count=args.offset_label_count,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )
    if state["status"] not in {"complete", "stopped"}:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
