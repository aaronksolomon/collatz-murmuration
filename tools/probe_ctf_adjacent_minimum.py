#!/usr/bin/env python3
"""Find an exact counterexample to zero-survivor relaxed adjacent-minimum testing."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sys
import time
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ctf_full_arc_graph import full_arcs  # noqa: E402


@dataclass(frozen=True, order=True)
class Arc:
    dyadic: int
    ternary: int
    source: int
    temporal_length: int
    physical_length: int


def adjacent_minimum_state(incoming: Arc, outgoing: Arc, *, state_bound: int) -> int | None:
    """Return the least CRT-pinned possible minimum state, if one exists."""
    if state_bound < 1 or min(incoming.dyadic, incoming.ternary, incoming.source) <= 0:
        raise ValueError("arc parameters and state bound must be positive")
    if min(outgoing.dyadic, outgoing.ternary, outgoing.source) <= 0:
        raise ValueError("arc parameters must be positive")
    incoming_difference = incoming.dyadic - incoming.ternary
    if incoming_difference <= 0:
        return None
    lower = (incoming.source + incoming_difference - 1) // incoming_difference
    if incoming.source > incoming_difference * state_bound:
        return None
    outgoing_difference = outgoing.dyadic - outgoing.ternary
    upper = min(state_bound, outgoing.source // outgoing_difference) if outgoing_difference > 0 else state_bound
    if lower > upper:
        return None
    incoming_residue = incoming.source * pow(incoming.dyadic, -1, incoming.ternary) % incoming.ternary
    outgoing_residue = -outgoing.source * pow(outgoing.ternary, -1, outgoing.dyadic) % outgoing.dyadic
    modulus = incoming.ternary * outgoing.dyadic
    residue = incoming_residue + incoming.ternary * (
        (outgoing_residue - incoming_residue) * pow(incoming.ternary, -1, outgoing.dyadic) % outgoing.dyadic
    )
    state = residue or modulus
    if state < lower:
        state += ((lower - state + modulus - 1) // modulus) * modulus
    return state if state <= upper else None


def _open_csv(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", newline="", encoding="utf-8")
    return path.open("r", newline="", encoding="utf-8")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def run_probe(  # noqa: C901, PLR0915
    *,
    catalog_path: Path,
    bridge_path: Path,
    state_bound: int,
    output_prefix: Path,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run a counterexample-first relaxed pair search and provenance check."""
    if state_bound < 1 or progress_seconds <= 0:
        raise ValueError("state bound and progress interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    witness_path = output_prefix.with_name(output_prefix.name + "_witness.json")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (witness_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "catalog_path": str(catalog_path),
        "catalog_sha256": _sha256(catalog_path),
        "bridge_path": str(bridge_path),
        "bridge_sha256": _sha256(bridge_path),
        "state_bound": state_bound,
        "catalog_arc_types": 0,
        "ordered_pairs_tested": 0,
        "relaxed_survivor_found": False,
        "provenance_bridges_scanned": 0,
        "common_rows": [],
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": started,
    }

    def summary() -> str:
        return f"""# CTF Relaxed All-Rank Adjacent-Minimum Probe

Date: 2026-07-27
Status: {metadata["status"]}

- catalog arc types loaded: `{metadata["catalog_arc_types"]}`
- relaxed state domain: `1 <= x < {state_bound + 1}`
- ordered source pairs tested before termination: `{metadata["ordered_pairs_tested"]}`
- relaxed adjacent-minimum survivor found: `{metadata["relaxed_survivor_found"]}`
- provenance bridges scanned: `{metadata["provenance_bridges_scanned"]}`
- rows containing both witness arc types: `{metadata["common_rows"]}`
- witness: [`{witness_path.name}`]({witness_path.name})
- metadata: [`{metadata_path.name}`]({metadata_path.name})
- log: [`{log_path.name}`]({log_path.name})
- command: `{metadata["command"]}`
- detached session: `{session_name}`

The probe freely mixes catalogued incoming and outgoing full arcs and stops at
the first exact determinant/interval/CRT survivor. A survivor falsifies the
proposed zero-survivor relaxation but is not itself a legal circuit. The
provenance scan reports whether both arc types occur on common input rows; it
does not assert that they occur adjacently in one legal bridge.
"""

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(summary(), encoding="utf-8")

    checkpoint()
    arcs: list[Arc] = []
    last_progress = started
    with _open_csv(catalog_path) as handle:
        reader = csv.DictReader(handle)
        required = {"dyadic", "ternary", "source", "temporal_length", "physical_length"}
        if set(reader.fieldnames or ()) != required:
            raise ValueError("catalog columns do not match the CTF full-arc schema")
        for index, row in enumerate(reader, start=1):
            arcs.append(Arc(*(int(row[name]) for name in required)))
            metadata["catalog_arc_types"] = index
            now = time.time()
            if now - last_progress >= progress_seconds:
                checkpoint()
                print(f"[catalog] arcs={index} elapsed={now - started:.1f}s", flush=True)
                last_progress = now
    arcs.sort()
    witness: tuple[Arc, Arc, int] | None = None
    for incoming in arcs:
        if incoming.dyadic <= incoming.ternary:
            continue
        for outgoing in arcs:
            metadata["ordered_pairs_tested"] = int(metadata["ordered_pairs_tested"]) + 1
            state = adjacent_minimum_state(incoming, outgoing, state_bound=state_bound)
            if state is not None:
                witness = (incoming, outgoing, state)
                break
        if witness is not None:
            break
    if witness is None:
        raise ArithmeticError("counterexample-first scan unexpectedly found no survivor")
    incoming, outgoing, state = witness
    metadata["relaxed_survivor_found"] = True
    print(
        f"[survivor] incoming={incoming} outgoing={outgoing} state={state} pairs={metadata['ordered_pairs_tested']}",
        flush=True,
    )
    occurrences: dict[Arc, dict[tuple[int, int], tuple[int, ...]]] = {
        incoming: {},
        outgoing: {},
    }
    with _open_csv(bridge_path) as handle:
        reader = csv.DictReader(handle)
        for index, row in enumerate(reader, start=1):
            n, u = int(row["n"]), int(row["u"])
            bridge = tuple(int(value) for value in json.loads(row["bridge"]))
            for raw_arc in full_arcs(bridge, n=n, u=u):
                arc = Arc(
                    raw_arc.dyadic,
                    raw_arc.ternary,
                    raw_arc.source,
                    raw_arc.temporal_length,
                    raw_arc.physical_length,
                )
                if arc in occurrences:
                    occurrences[arc].setdefault((n, u), bridge)
            metadata["provenance_bridges_scanned"] = index
            now = time.time()
            if now - last_progress >= progress_seconds:
                checkpoint()
                print(f"[provenance] bridges={index} elapsed={now - started:.1f}s", flush=True)
                last_progress = now
    common_rows = sorted(set(occurrences[incoming]) & set(occurrences[outgoing]))
    metadata["common_rows"] = [list(row) for row in common_rows]
    payload = {
        "incoming": incoming.__dict__,
        "outgoing": outgoing.__dict__,
        "state": state,
        "incoming_lower_bound": (incoming.source + incoming.dyadic - incoming.ternary - 1)
        // (incoming.dyadic - incoming.ternary),
        "outgoing_upper_bound": (
            outgoing.source // (outgoing.dyadic - outgoing.ternary)
            if outgoing.dyadic > outgoing.ternary
            else state_bound
        ),
        "common_rows": [list(row) for row in common_rows],
        "example_bridges": {
            f"{n},{u}": {
                "incoming": occurrences[incoming][(n, u)],
                "outgoing": occurrences[outgoing][(n, u)],
            }
            for n, u in common_rows
        },
    }
    witness_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    metadata["status"] = "complete — relaxed zero-survivor hypothesis falsified"
    checkpoint()
    print(
        f"[complete] survivor_state={state} common_rows={len(common_rows)} elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--bridges", type=Path, required=True)
    parser.add_argument("--state-bound", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        catalog_path=args.catalog,
        bridge_path=args.bridges,
        state_bound=args.state_bound,
        output_prefix=args.output_prefix,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
