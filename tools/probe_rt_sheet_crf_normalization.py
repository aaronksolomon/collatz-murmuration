#!/usr/bin/env python3
"""Audit the exact RT sheet-boundary normalization against CRF-R48."""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.resonant_transfer import (  # noqa: E402
    boundary,
    mechanical_increments,
    psi,
    psi_inverse,
    sheet_parameters,
)

REDUCED_ROWS = ((5, 3), (8, 5), (13, 8))


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def legal_reduced_bridges(n0: int, u0: int, *, height: int = 2) -> tuple[tuple[int, ...], ...]:
    """Enumerate every endpoint-zero legal reduced bridge under a height cap."""
    params = sheet_parameters(n0, u0)
    increments = mechanical_increments(params)[:u0]
    bridges: list[tuple[int, ...]] = []
    for interior in itertools.product(range(height + 1), repeat=u0 - 1):
        bridge = (0, *interior, 0)
        if all(increments[index] + bridge[index] - bridge[index + 1] >= 0 for index in range(u0)):
            bridges.append(bridge)
    return tuple(bridges)


def reduced_weights(n0: int, u0: int) -> tuple[int, ...]:
    """Return the CRF-R48 reduced mechanical weights."""
    z0 = n0 - u0
    return tuple(2 ** (phase + (phase * z0) // u0) * 3 ** (u0 - 1 - phase) for phase in range(u0))


def reduced_loss(bridge: tuple[int, ...], *, n0: int, u0: int) -> Fraction:
    """Return the exact CRF-R48 reduced loss."""
    return sum(
        (Fraction(weight) * (1 - Fraction(1, 1 << bridge[index])))
        for index, weight in enumerate(reduced_weights(n0, u0))
    )


def normalization_record(*, n0: int, u0: int, blocks: tuple[tuple[int, ...], ...]) -> dict[str, object]:
    """Return one exact sheet-boundary/CRF normalization record."""
    d = len(blocks)
    params = sheet_parameters(d * n0, d * u0)
    temporal_heights = tuple(value for block in blocks for value in block[:-1])
    maximum = max(temporal_heights)
    dense = tuple(1 << (maximum - value) for value in temporal_heights)
    representative = psi(params, dense)
    _, sheet_boundary = boundary(params, representative)
    temporal_sheet_boundary = psi_inverse(params, sheet_boundary)
    weights = reduced_weights(n0, u0)
    losses = tuple(reduced_loss(block, n0=n0, u0=u0) for block in blocks)
    functionals: list[int] = []
    expected: list[Fraction] = []
    checks: list[bool] = []
    for block_index in range(d):
        start = block_index * u0
        functional = sum(weights[offset] * temporal_sheet_boundary[start + offset] for offset in range(u0))
        target = -(1 << maximum) * (losses[(block_index + 1) % d] - losses[block_index])
        functionals.append(functional)
        expected.append(target)
        checks.append(Fraction(functional) == target)
    capital_u = 1 << n0
    capital_v = 3**u0
    crf_value = sum(capital_u**index * capital_v ** (d - 1 - index) * losses[index] for index in range(d))
    return {
        "n0": n0,
        "u0": u0,
        "d": d,
        "n": d * n0,
        "u": d * u0,
        "blocks": blocks,
        "maximum": maximum,
        "losses": [str(value) for value in losses],
        "sheet_functionals": functionals,
        "expected_functionals": [str(value) for value in expected],
        "normalization_ok": all(checks),
        "crf_value": str(crf_value),
    }


def _tuple_cases(
    n0: int, u0: int, bridges: tuple[tuple[int, ...], ...]
) -> tuple[tuple[str, tuple[tuple[int, ...], ...]], ...]:
    """Return the declared first-round tuple cases for one reduced row."""
    cases: list[tuple[str, tuple[tuple[int, ...], ...]]] = []
    if len(bridges) ** 2 <= 100_000:
        cases.extend(("d2_exhaustive", pair) for pair in itertools.product(bridges, repeat=2))
    if (n0, u0) == (5, 3):
        cases.extend(("d3_exhaustive", triple) for triple in itertools.product(bridges, repeat=3))
    if (n0, u0) == (8, 5):
        for baseline in bridges:
            for replacement in bridges:
                for position in range(13):
                    blocks = [baseline] * 13
                    blocks[position] = replacement
                    cases.append(("d13_single_replacement", tuple(blocks)))
    return tuple(cases)


def _summary_text(metadata: dict[str, object]) -> str:
    return rf"""# RT Sheet-Boundary / CRF Normalization Audit

Date: 2026-07-22  
Status: {metadata["status"]}

- reduced rows: `{metadata["reduced_rows"]}`
- retained legal reduced bridges: `{metadata["legal_bridges"]}`
- normalization records: `{metadata["records"]}`
- identity failures: `{metadata["failures"]}`
- case counts: `{json.dumps(metadata.get("case_counts", {}), sort_keys=True)}`
- language CSV: [`{Path(str(metadata["language_path"])).name}`]({Path(str(metadata["language_path"])).name})
- records JSONL: [`{Path(str(metadata["record_path"])).name}`]({Path(str(metadata["record_path"])).name})
- failures JSONL: [`{Path(str(metadata["failure_path"])).name}`]({Path(str(metadata["failure_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

The reduced height-two languages are exhaustive on $(5,3)$, $(8,5)$, and
$(13,8)$.  Tuple policies are those declared in the Resonant Transfer data
plan.  The computation tests the exact normalization

```math
\sum_s\omega_s^{{(0)}}(\Psi_d^{{-1}}Q_S)_{{j,s}}
=-2^M\bigl(\Delta_0(K^{{(j+1)}})-\Delta_0(K^{{(j)}})\bigr).
```

The audit is a normalization check; symbolic promotion requires a proof.
"""


def run_probe(  # noqa: C901
    *, output_prefix: Path, checkpoint_every: int, session_name: str, command: str
) -> dict[str, object]:
    """Run the declared exact normalization panel."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    language_path = output_prefix.with_name(output_prefix.name + "_languages.csv")
    record_path = output_prefix.with_name(output_prefix.name + "_records.jsonl")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (language_path, record_path, failure_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    metadata: dict[str, object] = {
        "status": "running",
        "reduced_rows": 0,
        "legal_bridges": 0,
        "records": 0,
        "failures": 0,
        "language_path": str(language_path),
        "record_path": str(record_path),
        "failure_path": str(failure_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    case_counts: Counter[str] = Counter()

    def checkpoint() -> None:
        metadata["case_counts"] = dict(case_counts)
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    with (
        language_path.open("x", newline="", encoding="utf-8") as language_handle,
        record_path.open("x", encoding="utf-8") as record_handle,
        failure_path.open("x", encoding="utf-8") as failure_handle,
    ):
        writer = csv.DictWriter(language_handle, fieldnames=("n0", "u0", "index", "bridge", "loss"))
        writer.writeheader()
        checkpoint()
        for n0, u0 in REDUCED_ROWS:
            bridges = legal_reduced_bridges(n0, u0)
            metadata["reduced_rows"] = int(metadata["reduced_rows"]) + 1
            metadata["legal_bridges"] = int(metadata["legal_bridges"]) + len(bridges)
            for index, bridge in enumerate(bridges):
                writer.writerow(
                    {
                        "n0": n0,
                        "u0": u0,
                        "index": index,
                        "bridge": json.dumps(bridge, separators=(",", ":")),
                        "loss": str(reduced_loss(bridge, n0=n0, u0=u0)),
                    }
                )
            language_handle.flush()
            for case, blocks in _tuple_cases(n0, u0, bridges):
                record = {"case": case, **normalization_record(n0=n0, u0=u0, blocks=blocks)}
                record_handle.write(json.dumps(record, separators=(",", ":")) + "\n")
                case_counts[case] += 1
                metadata["records"] = int(metadata["records"]) + 1
                if not record["normalization_ok"]:
                    metadata["failures"] = int(metadata["failures"]) + 1
                    failure_handle.write(json.dumps(record, separators=(",", ":")) + "\n")
                if int(metadata["records"]) % checkpoint_every == 0:
                    record_handle.flush()
                    failure_handle.flush()
                    checkpoint()
                    print(
                        f"[progress] records={metadata['records']} failures={metadata['failures']} case={case}",
                        flush=True,
                    )
    metadata["status"] = "complete exact normalization audit"
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    checkpoint()
    print(
        f"[summary] records={metadata['records']} legal_bridges={metadata['legal_bridges']} "
        f"failures={metadata['failures']}",
        flush=True,
    )
    return metadata


def main() -> None:
    """Parse arguments and run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_rt_sheet_crf_normalization.py "
        f"--output-prefix {args.output_prefix} --checkpoint-every {args.checkpoint_every} "
        f"--session-name {args.session_name}"
    )
    run_probe(
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
