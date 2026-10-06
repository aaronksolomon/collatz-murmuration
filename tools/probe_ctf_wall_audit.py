#!/usr/bin/env python3
"""Derive exact cylinder-wall statistics from an existing CTF bridge census."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sys
import time
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cylinders import cylinder_pair, word_summary  # noqa: E402
from tools.probe_constrained_rho_floor_loss import (  # noqa: E402
    loss_from_bridge,
    mechanical_weights,
    rooted_from_bridge,
)


def bridge_wall(bridge: tuple[int, ...], *, n: int, u: int) -> dict[str, int]:
    """Return the exact canonical wall decoration of one rooted bridge."""
    if len(bridge) != u + 1:
        raise ValueError("bridge dimension does not match row")
    gaps = rooted_from_bridge(bridge, n - u)
    word = tuple(bit for gap in gaps for bit in (1, *(0,) * gap))
    pair = cylinder_pair(word_summary(word))
    weights = mechanical_weights(u, n - u)
    loss = loss_from_bridge(bridge, weights)
    mechanical_numerator = sum(weights)
    translation_numerator = mechanical_numerator - loss
    denominator = (1 << n) - 3**u
    wall = pair.residue - pair.endpoint
    representative = (-pow(1 << n, -1, denominator) * translation_numerator) % denominator
    lift, remainder = divmod(representative - wall, denominator)
    if remainder:
        raise ArithmeticError("wall and obstruction representative disagree")
    if (1 << n) * wall != denominator * pair.residue + loss - mechanical_numerator:
        raise ArithmeticError("canonical wall budget identity failed")
    return {
        "entrance": pair.residue,
        "endpoint": pair.endpoint,
        "wall": wall,
        "representative": representative,
        "wall_lift": lift,
        "loss": loss,
        "mechanical_numerator": mechanical_numerator,
        "translation_numerator": translation_numerator,
        "denominator": denominator,
    }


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


def _summary(metadata: dict[str, object]) -> str:
    return f"""# CTF Existing-Census Cylinder-Wall Audit

Date: 2026-07-27
Status: {metadata["status"]}

- input records: `{metadata["input_path"]}`
- input SHA-256: `{metadata["input_sha256"]}`
- bridges audited: `{metadata["bridges_audited"]}`
- positive walls: `{metadata["positive_walls"]}`
- zero walls: `{metadata["zero_walls"]}`
- negative walls: `{metadata["negative_walls"]}`
- minimum wall: `{metadata["minimum_wall"]}`
- maximum wall: `{metadata["maximum_wall"]}`
- nonzero wall-lift indices: `{metadata["nonzero_wall_lifts"]}`
- minimum wall-lift index: `{metadata["minimum_wall_lift"]}`
- maximum wall-lift index: `{metadata["maximum_wall_lift"]}`
- identity failures: `{metadata["identity_failures"]}`
- row statistics: [`{Path(str(metadata["row_path"])).name}`]({Path(str(metadata["row_path"])).name})
- capped witnesses: [`{Path(str(metadata["witness_path"])).name}`]({Path(str(metadata["witness_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

For each retained bridge the probe reconstructs its parity word and exact
least cylinder pair, then verifies

```math
2^n(\\operatorname{{ent}}-\\operatorname{{end}})
=D\\operatorname{{ent}}
+\\Delta_{{\\mathrm{{mech}}}}^{{\\mathrm{{root}}}}
-\\rho_{{\\mathrm{{mech}}}}.
```

It also compares the signed wall with the least nonnegative representative
of its obstruction class. The result is exhaustive only for the bridges in
the cited input census.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    max_witnesses: int,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Audit every retained bridge while writing compact durable checkpoints."""
    if checkpoint_every < 1 or progress_seconds <= 0 or max_witnesses < 0:
        raise ValueError("invalid checkpoint, progress, or witness limit")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    witness_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (row_path, witness_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": _sha256(input_path),
        "bridges_audited": 0,
        "positive_walls": 0,
        "zero_walls": 0,
        "negative_walls": 0,
        "minimum_wall": None,
        "maximum_wall": None,
        "nonzero_wall_lifts": 0,
        "minimum_wall_lift": None,
        "maximum_wall_lift": None,
        "identity_failures": 0,
        "witnesses_written": 0,
        "max_witnesses": max_witnesses,
        "row_path": str(row_path),
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": started,
    }
    row_stats: dict[tuple[int, int], dict[str, int | None]] = defaultdict(
        lambda: {
            "bridges": 0,
            "positive": 0,
            "zero": 0,
            "negative": 0,
            "min_wall": None,
            "max_wall": None,
            "nonzero_lifts": 0,
        }
    )

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary(metadata), encoding="utf-8")
        with row_path.open("w", newline="", encoding="utf-8") as handle:
            fields = ("n", "u", "bridges", "positive", "zero", "negative", "min_wall", "max_wall", "nonzero_lifts")
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            for (n, u), stats in sorted(row_stats.items()):
                writer.writerow({"n": n, "u": u, **stats})

    checkpoint()
    last_progress = started
    with (
        _open_csv(input_path) as input_handle,
        witness_path.open("x", encoding="utf-8") as witness_handle,
    ):
        reader = csv.DictReader(input_handle)
        required = {"n", "u", "bridge"}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError("input does not contain the CTF bridge fields")
        for ordinal, row in enumerate(reader, start=1):
            n, u = int(row["n"]), int(row["u"])
            bridge = tuple(int(value) for value in json.loads(row["bridge"]))
            decoration = bridge_wall(bridge, n=n, u=u)
            wall = decoration["wall"]
            lift = decoration["wall_lift"]
            sign = "positive" if wall > 0 else "negative" if wall < 0 else "zero"
            metadata["bridges_audited"] = ordinal
            metadata[f"{sign}_walls"] = int(metadata[f"{sign}_walls"]) + 1
            metadata["nonzero_wall_lifts"] = int(metadata["nonzero_wall_lifts"]) + int(lift != 0)
            for key, value in (("minimum_wall", wall), ("maximum_wall", wall)):
                current = metadata[key]
                metadata[key] = (
                    value
                    if current is None
                    else (min(current, value) if key.startswith("minimum") else max(current, value))
                )
            for key, value in (("minimum_wall_lift", lift), ("maximum_wall_lift", lift)):
                current = metadata[key]
                metadata[key] = (
                    value
                    if current is None
                    else (min(current, value) if key.startswith("minimum") else max(current, value))
                )
            stats = row_stats[(n, u)]
            stats["bridges"] = int(stats["bridges"]) + 1
            stats[sign] = int(stats[sign]) + 1
            stats["nonzero_lifts"] = int(stats["nonzero_lifts"]) + int(lift != 0)
            stats["min_wall"] = wall if stats["min_wall"] is None else min(int(stats["min_wall"]), wall)
            stats["max_wall"] = wall if stats["max_wall"] is None else max(int(stats["max_wall"]), wall)
            if (wall <= 0 or lift != 0) and int(metadata["witnesses_written"]) < max_witnesses:
                witness_handle.write(
                    json.dumps({"ordinal": ordinal, "n": n, "u": u, "bridge": bridge, **decoration}, sort_keys=True)
                    + "\n"
                )
                witness_handle.flush()
                metadata["witnesses_written"] = int(metadata["witnesses_written"]) + 1
            now = time.time()
            if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                checkpoint()
                print(
                    f"[wall] bridges={ordinal} positive={metadata['positive_walls']} "
                    f"zero={metadata['zero_walls']} negative={metadata['negative_walls']} "
                    f"nonzero_lifts={metadata['nonzero_wall_lifts']} elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now

    metadata["status"] = "complete"
    checkpoint()
    print(
        f"[complete] bridges={metadata['bridges_audited']} min_wall={metadata['minimum_wall']} "
        f"negative={metadata['negative_walls']} nonzero_lifts={metadata['nonzero_wall_lifts']} "
        f"elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=10_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--max-witnesses", type=int, default=100)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        max_witnesses=args.max_witnesses,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
