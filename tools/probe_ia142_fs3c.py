#!/usr/bin/env python3
"""Audit counter-lobe defects across the frozen complete collision catalogs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import shlex
import signal
import sys
import time
from collections import Counter
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia142_ar0a import RowSpec, parse_rows
from tools.probe_ia142_ar0b import _durable_flush, _write_atomic, _write_jsonl
from tools.probe_ia142_ed1 import (
    _frobenius_coordinates,
    _profile_from_bridge,
    audit_equal_endpoint_pair,
)

SCHEMA_VERSION = "ia14.2-fs3c-v1"
DEFAULT_CATALOG = Path("working_data/cap_tower_first_return/ctf_closure_atoms_e1_v2_20260730_pairs.csv")
DEFAULT_FS3B = Path("working_data/endpoint-image-tractability/IA14.2-fs3b-01-fibers.jsonl")
PINNED_CATALOG_SHA256 = "ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e"
PINNED_FS3B_SHA256 = "118828e9f154b510649cb775343948392a25baad9ee74d92891cbf85394bdf44"
EXPECTED_PAIRS = {(21, 13): 2, (27, 17): 5_142, (29, 18): 117, (31, 19): 10}
EXPECTED_COHERENT = {(21, 13): 0, (27, 17): 1_301, (29, 18): 0, (31, 19): 0}
SAMPLE_SIZES = (5_000, 50_000, 100_000, 250_000, 500_000, 1_000_000)

PAIR_FIELDS = (
    "schema_version",
    "pair_index",
    "source",
    "n",
    "u",
    "z",
    "denominator",
    "target_residue",
    "coherent",
    "signed_wrap_multiplier",
    "absolute_wrap_multiplier",
    "component_count",
    "component_signs_json",
    "component_sizes_json",
    "component_masses_json",
    "component_coordinates_json",
    "main_component_count",
    "main_cardinality",
    "main_mass",
    "defect_component_count",
    "defect_cardinality",
    "defect_mass",
    "defect_cells_json",
    "defect_coordinates_json",
    "terminal_triple",
)
ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "pairs",
    "coherent_pairs",
    "incomparable_pairs",
    "terminal_triples",
    "single_component_defects",
    "wrap_histogram_json",
    "defect_cardinality_histogram_json",
    "defect_component_histogram_json",
    "defect_mass_histogram_json",
)
SAMPLING_FIELDS = (
    "schema_version",
    "population",
    "disjoint_collision_pairs",
    "sample_label",
    "sample_size",
    "sample_fraction",
    "expected_selected_pairs",
    "exact_detection_probability",
)


@dataclass(frozen=True)
class OutputPaths:
    pairs: Path
    rows: Path
    sampling: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.pairs, self.rows, self.sampling, self.events, self.failures

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Cooperative partial-run stop."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        pairs=prefix.with_name(prefix.name + "-pairs.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        sampling=prefix.with_name(prefix.name + "-sampling.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _json_histogram(values: Iterable[int]) -> str:
    counts = Counter(values)
    return json.dumps({str(key): counts[key] for key in sorted(counts)}, separators=(",", ":"))


def _terminal_triple(*, u: int, z: int) -> frozenset[tuple[int, int]]:
    if u < 4:
        return frozenset()
    return frozenset(((1, u - 4), (1, u - 3), (1, u - 2)))


def classify_audit(record: dict[str, object]) -> dict[str, object]:
    """Orient a signed component audit by its nonzero full-D wrap."""
    u = int(record["u"])
    z = int(record["z"])
    signs = tuple(int(value) for value in json.loads(str(record["component_signs_json"])))
    sizes = tuple(int(value) for value in json.loads(str(record["component_sizes_json"])))
    masses = tuple(int(value) for value in json.loads(str(record["component_masses_json"])))
    cells = tuple(
        tuple(int(cell) for cell in component) for component in json.loads(str(record["component_cells_json"]))
    )
    if not (len(signs) == len(sizes) == len(masses) == len(cells)):
        raise ArithmeticError("component arrays have inconsistent lengths")
    signed_mass = int(record["signed_mass"])
    denominator = int(record["denominator"])
    wrap, remainder = divmod(signed_mass, denominator)
    if remainder or wrap == 0:
        raise ArithmeticError("collision lacks a nonzero integral full-D wrap")
    main_sign = 1 if signed_mass > 0 else -1
    main_indices = tuple(index for index, sign in enumerate(signs) if sign == main_sign)
    defect_indices = tuple(index for index, sign in enumerate(signs) if sign == -main_sign)
    main_mass = sum(masses[index] for index in main_indices)
    defect_mass = sum(masses[index] for index in defect_indices)
    if main_mass - defect_mass != abs(signed_mass):
        raise ArithmeticError("oriented main and defect masses do not recover the wrap")
    coherent = not defect_indices
    if coherent != bool(int(record["coherent_signs"])):
        raise ArithmeticError("defect classification disagrees with coherent-sign audit")
    defect_cells = frozenset(cell for index in defect_indices for cell in cells[index])
    defect_coordinates = frozenset(_frobenius_coordinates(cell, u=u, z=z) for cell in defect_cells)
    component_coordinates = tuple(
        tuple(_frobenius_coordinates(cell, u=u, z=z) for cell in component) for component in cells
    )
    return {
        "coherent": int(coherent),
        "signed_wrap_multiplier": wrap,
        "absolute_wrap_multiplier": abs(wrap),
        "component_count": len(cells),
        "component_signs_json": json.dumps(signs, separators=(",", ":")),
        "component_sizes_json": json.dumps(sizes, separators=(",", ":")),
        "component_masses_json": json.dumps(masses, separators=(",", ":")),
        "component_coordinates_json": json.dumps(component_coordinates, separators=(",", ":")),
        "main_component_count": len(main_indices),
        "main_cardinality": sum(sizes[index] for index in main_indices),
        "main_mass": main_mass,
        "defect_component_count": len(defect_indices),
        "defect_cardinality": len(defect_cells),
        "defect_mass": defect_mass,
        "defect_cells_json": json.dumps(sorted(defect_cells), separators=(",", ":")),
        "defect_coordinates_json": json.dumps(sorted(defect_coordinates), separators=(",", ":")),
        "terminal_triple": int(bool(defect_cells) and defect_coordinates == _terminal_triple(u=u, z=z)),
    }


def collision_detection_probability(population: int, pairs: int, sample_size: int) -> float:
    """Exact probability that a sample contains both endpoints of a disjoint pair."""
    if population < 2 * pairs or not 0 <= sample_size <= population:
        raise ValueError("invalid population, pair count, or sample size")
    no_detection = 0.0
    for selected_pairs in range(pairs + 1):
        endpoints = 2 * selected_pairs
        if endpoints > sample_size:
            break
        ratio = 1.0
        for offset in range(endpoints):
            ratio *= (sample_size - offset) / (population - offset)
        term = math.comb(pairs, selected_pairs) * ratio
        no_detection += -term if selected_pairs % 2 else term
    return min(1.0, max(0.0, 1.0 - no_detection))


def _least_sample_for_probability(population: int, pairs: int, target: float) -> int:
    low, high = 0, population
    while low < high:
        middle = (low + high) // 2
        if collision_detection_probability(population, pairs, middle) >= target:
            high = middle
        else:
            low = middle + 1
    return low


def _catalog_pairs(
    path: Path, specs: dict[tuple[int, int], RowSpec]
) -> Iterator[tuple[str, RowSpec, int, int, tuple[int, ...], tuple[int, ...]]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for ordinal, raw in enumerate(reader, start=1):
            key = int(raw["n"]), int(raw["u"])
            spec = specs.get(key)
            if spec is None or key == (31, 19):
                raise ValueError(f"unexpected catalog row {key}")
            yield (
                "pinned_catalog",
                spec,
                ordinal,
                int(raw["fixed_residue"]),
                tuple(json.loads(raw["left_bridge"])),
                tuple(json.loads(raw["right_bridge"])),
            )


def _fs3b_pairs(path: Path, spec: RowSpec) -> Iterator[tuple[str, RowSpec, int, int, tuple[int, ...], tuple[int, ...]]]:
    with path.open(encoding="utf-8") as handle:
        for ordinal, line in enumerate(handle, start=1):
            raw = json.loads(line)
            if (int(raw["n"]), int(raw["u"])) != (spec.n, spec.u):
                raise ValueError("unexpected FS-3b row")
            bridges = tuple(tuple(int(value) for value in bridge) for bridge in raw["bridges"])
            if len(bridges) != 2:
                raise ArithmeticError("FS-3b fiber is not a two-member fiber")
            yield "fs3b", spec, ordinal, int(raw["residue"]), bridges[0], bridges[1]


def _summary_text(
    *, state: dict[str, object], paths: OutputPaths, command: str, session_name: str, log_path: Path
) -> str:
    return f"""# IA14.2 FS-3c 01 Operational Manifest

Status: {state["status"]}

- exact domain: complete pinned collision catalogs on `(21,13)`, `(27,17)`, `(29,18)`, and `(31,19)`
- accepted pairs: `{state["pairs"]}`
- coherent pairs: `{state["coherent_pairs"]}`
- terminal-triple defects: `{state["terminal_triples"]}`
- catalog SHA-256: `{state["catalog_sha256"]}`
- FS-3b SHA-256: `{state["fs3b_sha256"]}`
- session: `{session_name}`
- command: `{command}`
- status check: `screen -ls | rg {session_name}`
- log: `{log_path}`
- pair stream: `{paths.pairs}`
- row summary: `{paths.rows}`
- sampling calibration: `{paths.sampling}`
- checkpoint: `{paths.checkpoint}`
- failure stream: `{paths.failures}`
"""


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    catalog_path: Path,
    fs3b_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_catalog_sha256: str = PINNED_CATALOG_SHA256,
    expected_fs3b_sha256: str = PINNED_FS3B_SHA256,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if checkpoint_every < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0:
        raise ValueError("checkpoint, heartbeat, and wall limits must be positive")
    paths = output_paths(output_prefix)
    if any(path.exists() for path in paths.all_paths()):
        raise FileExistsError("refusing to overwrite an FS-3c output")
    catalog_sha256 = _sha256(catalog_path)
    fs3b_sha256 = _sha256(fs3b_path)
    if catalog_sha256 != expected_catalog_sha256 or fs3b_sha256 != expected_fs3b_sha256:
        raise ValueError("frozen input SHA-256 mismatch")

    specs = {(spec.n, spec.u): spec for spec in parse_rows("21:13,27:17,29:18,31:19")}
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "pairs": 0,
        "coherent_pairs": 0,
        "terminal_triples": 0,
        "catalog_sha256": catalog_sha256,
        "fs3b_sha256": fs3b_sha256,
        "session_name": session_name,
        "command": command,
    }
    row_records: dict[tuple[int, int], list[dict[str, object]]] = {key: [] for key in EXPECTED_PAIRS}
    paths.pairs.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    last_heartbeat = started
    deferred = DeferredSignal()
    previous_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}

    def checkpoint() -> None:
        state["elapsed_seconds"] = round(time.monotonic() - started, 6)
        _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")

    try:
        with (
            paths.pairs.open("x", newline="", encoding="utf-8") as pair_handle,
            paths.rows.open("x", newline="", encoding="utf-8") as row_handle,
            paths.sampling.open("x", newline="", encoding="utf-8") as sampling_handle,
            paths.events.open("x", encoding="utf-8") as event_handle,
            paths.failures.open("x", encoding="utf-8") as failure_handle,
        ):
            pair_writer = csv.DictWriter(pair_handle, fieldnames=PAIR_FIELDS)
            row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
            sampling_writer = csv.DictWriter(sampling_handle, fieldnames=SAMPLING_FIELDS)
            pair_writer.writeheader()
            row_writer.writeheader()
            sampling_writer.writeheader()
            _write_jsonl(event_handle, {"event": "started", "schema_version": SCHEMA_VERSION}, durable=True)
            sources = (
                _catalog_pairs(catalog_path, specs),
                _fs3b_pairs(fs3b_path, specs[(31, 19)]),
            )
            for source_pairs in sources:
                for source, spec, source_ordinal, residue, left_bridge, right_bridge in source_pairs:
                    pair_index = int(state["pairs"]) + 1
                    left, _ = _profile_from_bridge(spec, 2 * pair_index - 1, left_bridge)
                    right, _ = _profile_from_bridge(spec, 2 * pair_index, right_bridge)
                    if left.endpoint != right.endpoint:
                        raise ArithmeticError("stored pair is not an equal flat-endpoint pair")
                    if source == "fs3b" and left.endpoint != residue:
                        raise ArithmeticError("FS-3b residue disagrees with reconstructed flat endpoint")
                    audit = audit_equal_endpoint_pair(
                        spec=spec,
                        row_index=0,
                        pair_index=pair_index,
                        comparable_index=int(state["coherent_pairs"]) + 1,
                        left=left,
                        right=right,
                    )
                    defect = classify_audit(audit.record)
                    record = {
                        "schema_version": SCHEMA_VERSION,
                        "pair_index": pair_index,
                        "source": f"{source}:{source_ordinal}",
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "target_residue": left.endpoint,
                        **defect,
                    }
                    pair_writer.writerow(record)
                    row_records[(spec.n, spec.u)].append(record)
                    state["pairs"] = pair_index
                    state["coherent_pairs"] = int(state["coherent_pairs"]) + int(defect["coherent"])
                    state["terminal_triples"] = int(state["terminal_triples"]) + int(defect["terminal_triple"])
                    now = time.monotonic()
                    if pair_index % checkpoint_every == 0 or now - last_heartbeat >= heartbeat_seconds:
                        _durable_flush(pair_handle)
                        checkpoint()
                        print(
                            f"[heartbeat] pairs={pair_index} coherent={state['coherent_pairs']} "
                            f"terminal_triples={state['terminal_triples']} elapsed={now - started:.2f}s",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now
                    if deferred.signal_name:
                        raise ProbeStopped(deferred.signal_name)
                    if now - started > wall_seconds:
                        raise ProbeStopped("wall_seconds")

            for key, expected_pairs in EXPECTED_PAIRS.items():
                records = row_records[key]
                coherent = sum(int(record["coherent"]) for record in records)
                if len(records) != expected_pairs or coherent != EXPECTED_COHERENT[key]:
                    raise ArithmeticError(f"frozen row gate failed on {key}")
                if key == (31, 19) and sum(int(record["terminal_triple"]) for record in records) != 10:
                    raise ArithmeticError("FS-3b terminal-triple hard control failed")
                spec = specs[key]
                row_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "pairs": len(records),
                        "coherent_pairs": coherent,
                        "incomparable_pairs": len(records) - coherent,
                        "terminal_triples": sum(int(record["terminal_triple"]) for record in records),
                        "single_component_defects": sum(
                            int(record["defect_component_count"] == 1) for record in records if not record["coherent"]
                        ),
                        "wrap_histogram_json": _json_histogram(
                            int(record["signed_wrap_multiplier"]) for record in records
                        ),
                        "defect_cardinality_histogram_json": _json_histogram(
                            int(record["defect_cardinality"]) for record in records
                        ),
                        "defect_component_histogram_json": _json_histogram(
                            int(record["defect_component_count"]) for record in records
                        ),
                        "defect_mass_histogram_json": _json_histogram(int(record["defect_mass"]) for record in records),
                    }
                )

            population, disjoint_pairs = 4_552_275, 10
            sample_cases = [(str(size), size) for size in SAMPLE_SIZES]
            sample_cases.extend(
                (
                    ("threshold_50", _least_sample_for_probability(population, disjoint_pairs, 0.50)),
                    ("threshold_95", _least_sample_for_probability(population, disjoint_pairs, 0.95)),
                )
            )
            for label, sample_size in sample_cases:
                expected_selected = disjoint_pairs * sample_size * (sample_size - 1) / (population * (population - 1))
                detection_probability = collision_detection_probability(population, disjoint_pairs, sample_size)
                sampling_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "population": population,
                        "disjoint_collision_pairs": disjoint_pairs,
                        "sample_label": label,
                        "sample_size": sample_size,
                        "sample_fraction": f"{sample_size / population:.12g}",
                        "expected_selected_pairs": f"{expected_selected:.12g}",
                        "exact_detection_probability": f"{detection_probability:.12g}",
                    }
                )
            for handle in (pair_handle, row_handle, sampling_handle, event_handle, failure_handle):
                _durable_flush(handle)
            state["status"] = "complete"
            checkpoint()
            _write_jsonl(event_handle, {"event": "complete", "pairs": state["pairs"]}, durable=True)
    except Exception as error:
        state["status"] = "stopped" if isinstance(error, ProbeStopped) else "failed"
        state["error_type"] = type(error).__name__
        state["error_message"] = str(error)
        checkpoint()
        if paths.failures.exists():
            with paths.failures.open("a", encoding="utf-8") as failure_handle:
                _write_jsonl(
                    failure_handle,
                    {"error_type": type(error).__name__, "error_message": str(error), "state": state},
                    durable=True,
                )
        raise
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)

    _write_atomic(
        paths.summary,
        _summary_text(state=state, paths=paths, command=command, session_name=session_name, log_path=log_path),
    )
    print(
        f"[complete] pairs={state['pairs']} coherent={state['coherent_pairs']} "
        f"terminal_triples={state['terminal_triples']}",
        file=out,
        flush=True,
    )
    return state


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-path", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--fs3b-path", type=Path, default=DEFAULT_FS3B)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/IA14.2-fs3c-01"),
    )
    parser.add_argument("--checkpoint-every", type=int, default=128)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=300.0)
    parser.add_argument("--session-name", default="ia142_fs3c_01")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/IA14.2-fs3c-01.log"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    run_probe(
        catalog_path=args.catalog_path,
        fs3b_path=args.fs3b_path,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=shlex.join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
