#!/usr/bin/env python3
"""Extract the exact two-block intercept quotient from completed RT pair files."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from pathlib import Path

PANEL = (
    (
        "23_14",
        23,
        14,
        Path("working_data/resonant_transfer/rt_legal_loss_wall_20260722_collisions.jsonl"),
    ),
    (
        "27_17",
        27,
        17,
        Path("working_data/resonant_transfer/rt_reduced_code_fibers_27_17_20260722_short_pairs.jsonl"),
    ),
    (
        "29_18",
        29,
        18,
        Path("working_data/resonant_transfer/rt_reduced_code_fibers_29_18_20260722_short_pairs.jsonl"),
    ),
    (
        "31_19",
        31,
        19,
        Path("working_data/resonant_transfer/rt_reduced_code_fibers_31_19_20260722_short_pairs.jsonl"),
    ),
    (
        "34_21",
        34,
        21,
        Path("working_data/resonant_transfer/rt_reduced_code_fibers_34_21_20260722_short_pairs.jsonl"),
    ),
)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def intercept_quotient(*, n0: int, u0: int, h: int, loss_chord: int) -> tuple[int, int]:
    """Return ``(e, residual)`` with chord-target ``= e*D0``."""
    if h % 2:
        raise ValueError("a two-block cyclic carry requires even code displacement")
    mathsf_u = 1 << n0
    mathsf_v = 3**u0
    d0 = mathsf_u - mathsf_v
    target = (h // 2) * (mathsf_u + mathsf_v)
    quotient, remainder = divmod(loss_chord - target, d0)
    if remainder:
        raise ArithmeticError("code-compatible chord residual is not divisible by D0")
    return quotient, loss_chord - target


def _summary_text(metadata: dict[str, object]) -> str:
    rows = "\n".join(
        f"| $({record['n0']},{record['u0']})$ | {record['pairs']:,} | "
        f"{record['distinct_quotients']} | {record['minimum_absolute_quotient']} | "
        f"{record['zero_quotients']} |"
        for record in metadata.get("row_summaries", [])
    )
    return rf"""# RT Two-Block Intercept Quotients

Date: 2026-07-22  
Status: {metadata["status"]}

| Reduced row | Decoder-reaching pairs | Distinct quotients | Minimum $|e|$ | $e=0$ |
|---|---:|---:|---:|---:|
{rows}

- total pairs: `{metadata["pairs"]}`
- zero quotients: `{metadata["zero_quotients"]}`
- global minimum nonzero absolute quotient:
  `{metadata["minimum_absolute_quotient"]}`
- records: [`{Path(str(metadata["record_path"])).name}`]({Path(str(metadata["record_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

For every retained two-block pair with even centered code displacement $h$,
the pass computes

```math
e(K,K')
=
\frac{{
\Delta_0(K')-\Delta_0(K)
-\frac h2(\mathsf U+\mathsf V)
}}{{D_0}}.
```

RT-R9 constant-intercept closure is exactly $e=0$, and the intercept
oscillation is $|e|D_0$.  The displayed gap is an exact finite observation on
the completed input pair languages, not a uniform lower bound.
"""


def run_probe(
    *,
    output_prefix: Path,
    session_name: str,
    command: str,
    log_path: Path,
) -> dict[str, object]:
    """Extract and summarize all exact intercept quotients."""
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    record_path = output_prefix.with_name(output_prefix.name + "_records.csv")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (record_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    metadata: dict[str, object] = {
        "status": "running",
        "pairs": 0,
        "zero_quotients": 0,
        "minimum_absolute_quotient": None,
        "record_path": str(record_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    fields = (
        "row",
        "source_index",
        "n0",
        "u0",
        "h",
        "loss_chord",
        "target_chord",
        "residual",
        "quotient",
        "absolute_quotient",
    )
    row_summaries: list[dict[str, object]] = []
    global_minimum: int | None = None
    with record_path.open("x", newline="", encoding="utf-8") as record_handle:
        writer = csv.DictWriter(record_handle, fieldnames=fields)
        writer.writeheader()
        checkpoint()
        for label, n0, u0, input_path in PANEL:
            counts: Counter[int] = Counter()
            row_minimum: int | None = None
            row_pairs = 0
            with input_path.open(encoding="utf-8") as input_handle:
                for source_index, line in enumerate(input_handle, start=1):
                    source = json.loads(line)
                    h = int(source["h"])
                    chord = int(source["loss_chord"])
                    quotient, residual = intercept_quotient(n0=n0, u0=u0, h=h, loss_chord=chord)
                    oscillation = int(source["intercept_oscillation"])
                    d0 = (1 << n0) - 3**u0
                    if oscillation != abs(quotient) * d0:
                        raise ArithmeticError("intercept oscillation and quotient disagree")
                    absolute = abs(quotient)
                    counts[quotient] += 1
                    row_pairs += 1
                    if absolute:
                        row_minimum = absolute if row_minimum is None else min(row_minimum, absolute)
                        global_minimum = absolute if global_minimum is None else min(global_minimum, absolute)
                    writer.writerow(
                        {
                            "row": label,
                            "source_index": source_index,
                            "n0": n0,
                            "u0": u0,
                            "h": h,
                            "loss_chord": chord,
                            "target_chord": (h // 2) * ((1 << n0) + 3**u0),
                            "residual": residual,
                            "quotient": quotient,
                            "absolute_quotient": absolute,
                        }
                    )
            record_handle.flush()
            row_summaries.append(
                {
                    "row": label,
                    "n0": n0,
                    "u0": u0,
                    "pairs": row_pairs,
                    "distinct_quotients": len(counts),
                    "minimum_absolute_quotient": row_minimum,
                    "zero_quotients": counts[0],
                    "quotient_counts": dict(counts),
                    "input_path": str(input_path),
                }
            )
            metadata["pairs"] = int(metadata["pairs"]) + row_pairs
            metadata["zero_quotients"] = int(metadata["zero_quotients"]) + counts[0]
            metadata["row_summaries"] = row_summaries
            metadata["minimum_absolute_quotient"] = global_minimum
            checkpoint()
            print(
                f"[row] row=({n0},{u0}) pairs={row_pairs} min_abs={row_minimum} zero={counts[0]}",
                flush=True,
            )
    metadata["status"] = "complete exact two-block intercept-quotient audit"
    checkpoint()
    print(
        f"[summary] pairs={metadata['pairs']} min_abs={global_minimum} zero={metadata['zero_quotients']}",
        flush=True,
    )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--command", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    arguments = parser.parse_args()
    run_probe(
        output_prefix=arguments.output_prefix,
        session_name=arguments.session_name,
        command=arguments.command,
        log_path=arguments.log_path,
    )


if __name__ == "__main__":
    main()
