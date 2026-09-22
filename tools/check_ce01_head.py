"""Independently replay a saved CE-01 certificate without collector imports."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
from typing import Any


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def roots() -> tuple[int, ...]:
    entrance, remainder = divmod(5969 * 2**67 - 1568693, 7153)
    values = tuple(entrance + index * 2**70 for index in range(32))
    require(remainder == 0, "integral entrance")
    require(0 < entrance < 2**70, "least entrance representative")
    require(values[-1] < 2**75 <= entrance + 32 * 2**70, "complete roots below ceiling")
    return values


def read_json(path: Path) -> Any:
    return json.loads(path.read_text())


def expected_transition(
    root_index: int,
    initial_root: int,
    length: int,
    state: int,
    odd_count: int,
) -> tuple[dict[str, int], int, int]:
    parity = state & 1
    next_state = (3 * state + 1) // 2 if parity else state // 2
    next_odd_count = odd_count + parity
    row = {
        "root_index": root_index,
        "initial_root": initial_root,
        "N": length,
        "before": state,
        "parity": parity,
        "state": next_state,
        "A": next_odd_count,
        "density": 65 * next_odd_count - 41 * length,
    }
    return row, next_state, next_odd_count


def validate(directory: Path, repo: Path) -> dict[str, Any]:
    expected_roots = roots()
    config = read_json(directory / "config.json")
    summary = read_json(directory / "summary.json")
    checkpoint = read_json(directory / "checkpoint.json")
    require(tuple(config["roots"]) == expected_roots, "configured root coverage")
    require(
        config["config"] == {"max_per_root": 512, "max_total": 16384, "max_bits": 4096, "seconds": 30},
        "registered ceilings",
    )
    require(summary == checkpoint, "final checkpoint equals summary")
    require(summary["status"] == "complete" and summary["reason"] == "all_roots_certified", "complete status")
    require(summary["unresolved_root_indices"] == summary["unstarted_root_indices"] == [], "full resolution")

    rows = [json.loads(line) for line in (directory / "transitions.jsonl").read_text().splitlines()]
    with (directory / "transitions.csv").open() as handle:
        csv_rows = [{key: int(value) for key, value in row.items()} for row in csv.DictReader(handle)]
    require(rows == csv_rows, "CSV/JSONL agreement")
    by_root: dict[int, list[dict[str, int]]] = {index: [] for index in range(32)}
    for row in rows:
        by_root[row["root_index"]].append(row)
    first_witnesses = []
    for index, initial in enumerate(expected_roots):
        state, odd_count = initial, 0
        recorded = by_root[index]
        require(recorded, f"root {index}: nonempty trace")
        for length, row in enumerate(recorded, 1):
            expected, state, odd_count = expected_transition(index, initial, length, state, odd_count)
            require(row == expected, f"root {index}: transition {length}")
            require(row["density"] > 0 or length == len(recorded), f"root {index}: stopped after first witness")
        require(recorded[-1]["density"] <= 0, f"root {index}: density witness")
        first_witnesses.append(
            {"root_index": index, "N": recorded[-1]["N"], "A": recorded[-1]["A"], "density": recorded[-1]["density"]}
        )

    summaries = summary["root_summaries"]
    require(len(summaries) == 32, "32 root summaries")
    for witness, root_summary in zip(first_witnesses, summaries, strict=True):
        require(root_summary["reason"] == "density_witness", "density-only terminal reason")
        require(all(root_summary[key] == value for key, value in witness.items()), "summary witness")
        require(root_summary["certified"] and root_summary["density_witness"], "certified summary")
    require(summary["transitions"] == len(rows), "transition total")

    for name, digest in config["source_hashes"].items():
        require(hashlib.sha256((repo / name).read_bytes()).hexdigest() == digest, f"source hash: {name}")
    require((directory / "exit-code.txt").read_text().strip() == "0", "process exit code")
    return {
        "status": "pass",
        "roots_verified": 32,
        "transitions_verified": len(rows),
        "first_density_witnesses": first_witnesses,
        "source_hashes": config["source_hashes"],
        "input_hashes": {
            name: hashlib.sha256((directory / name).read_bytes()).hexdigest()
            for name in (
                "config.json",
                "transitions.csv",
                "transitions.jsonl",
                "roots.jsonl",
                "checkpoint.json",
                "summary.json",
                "probe.log",
                "exit-code.txt",
            )
        },
        "validator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = validate(args.directory, Path(__file__).resolve().parents[1])
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        f"[pass] roots={result['roots_verified']} transitions={result['transitions_verified']}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
