#!/usr/bin/env python3
"""Bounded-memory exact audit of the FS-3b streamed profile census."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from collections.abc import Sequence
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ctf_closure_atoms import character, fixed_source, is_legal_bridge
from tools.probe_ia142_ar0a import RowSpec, parse_rows
from tools.probe_ia142_ed1 import _row_increments, _row_weights

SCHEMA_VERSION = "ia14.2-fs3b-audit-v1"
DEFAULT_COLLISION_COUNTS = {(31, 19): 10, (28, 17): 0, (28, 15): 0}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _line_count(path: Path) -> int:
    with path.open("rb") as handle:
        return sum(chunk.count(b"\n") for chunk in iter(lambda: handle.read(1 << 20), b""))


def audit_profiles(  # noqa: C901
    *,
    input_path: Path,
    rows: Sequence[RowSpec],
    expected_collision_counts: dict[tuple[int, int], int],
    output_path: Path,
    heartbeat_every: int,
) -> dict[str, object]:
    """Validate all profiles and count distinct fixed residues by external sort."""
    if heartbeat_every < 1:
        raise ValueError("heartbeat interval must be positive")
    if output_path.exists():
        raise FileExistsError(f"refusing to overwrite {output_path}")
    specs = {(row.n, row.u): row for row in rows}
    if set(specs) != set(expected_collision_counts):
        raise ValueError("row panel and expected collision keys differ")
    counts = dict.fromkeys(specs, 0)
    started = time.monotonic()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ia142-fs3b-audit-") as temporary:
        temporary_path = Path(temporary)
        residue_paths = {key: temporary_path / f"{key[0]}-{key[1]}.txt" for key in specs}
        handles = {key: path.open("x", encoding="ascii") for key, path in residue_paths.items()}
        try:
            with input_path.open(newline="", encoding="utf-8") as source:
                reader = csv.DictReader(source)
                for total, raw in enumerate(reader, start=1):
                    key = (int(raw["n"]), int(raw["u"]))
                    spec = specs.get(key)
                    if spec is None:
                        raise ValueError(f"unexpected profile row {key}")
                    counts[key] += 1
                    if int(raw["profile_index"]) != counts[key]:
                        raise ArithmeticError("profile indices are not rowwise sequential")
                    bridge = tuple(json.loads(raw["bridge_json"]))
                    increments = _row_increments(spec.u, spec.z)
                    if not is_legal_bridge(bridge, increments):
                        raise ArithmeticError("streamed bridge is not legal")
                    fixed = fixed_source(bridge, homogeneous_height=spec.z)
                    exact_character = character(fixed, _row_weights(spec.u, spec.z))
                    if exact_character != (1 << spec.z) * int(raw["rho"]):
                        raise ArithmeticError("fixed-height character normalization failed")
                    handles[key].write(f"{exact_character % spec.denominator}\n")
                    if total % heartbeat_every == 0:
                        for handle in handles.values():
                            handle.flush()
                        print(
                            f"[audit] profiles={total} elapsed={time.monotonic() - started:.2f}s",
                            flush=True,
                        )
        finally:
            for handle in handles.values():
                handle.close()

        row_results: dict[str, dict[str, int]] = {}
        sort_environment = {**os.environ, "LC_ALL": "C"}
        for key, spec in specs.items():
            if counts[key] != spec.expected_profiles:
                raise ArithmeticError(f"profile population mismatch on {key}")
            unique_path = temporary_path / f"{key[0]}-{key[1]}-unique.txt"
            print(f"[sort] row={key} profiles={counts[key]}", flush=True)
            subprocess.run(
                ["sort", "-n", "-u", str(residue_paths[key]), "-o", str(unique_path)],
                check=True,
                env=sort_environment,
            )
            unique = _line_count(unique_path)
            collisions = counts[key] - unique
            if collisions != expected_collision_counts[key]:
                raise ArithmeticError(
                    f"collision count mismatch on {key}: {collisions} != {expected_collision_counts[key]}"
                )
            row_results[f"{key[0]}:{key[1]}"] = {
                "profiles": counts[key],
                "distinct_fixed_residues": unique,
                "collision_excess": collisions,
            }
            print(
                f"[row-audit] row={key} profiles={counts[key]} distinct={unique} collisions={collisions}",
                flush=True,
            )

    result: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "complete",
        "input_path": str(input_path),
        "input_sha256": _sha256(input_path),
        "profiles": sum(counts.values()),
        "rows": row_results,
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }
    temporary_output = output_path.with_suffix(output_path.suffix + ".tmp")
    temporary_output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary_output.replace(output_path)
    print(f"[complete] profiles={result['profiles']} output={output_path}", flush=True)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-path",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/IA14.2-fs3b-01-profiles.csv"),
    )
    parser.add_argument("--rows", default="31:19,28:17,28:15")
    parser.add_argument(
        "--output-path",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/IA14.2-fs3b-01-audit.json"),
    )
    parser.add_argument("--heartbeat-every", type=int, default=250_000)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    audit_profiles(
        input_path=args.input_path,
        rows=parse_rows(args.rows),
        expected_collision_counts=DEFAULT_COLLISION_COUNTS,
        output_path=args.output_path,
        heartbeat_every=args.heartbeat_every,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
