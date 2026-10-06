#!/usr/bin/env python3
"""Decompose frozen SZA spectra by preregistered toggle-energy families."""

from __future__ import annotations

import argparse
import csv
import json
import os
import time
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

import numpy as np

QUANTILES = (0.001, 0.005, 0.01, 0.02, 0.05, 0.10, 0.25, 0.50)
FIXED_THRESHOLDS = (0.02, 0.03, 0.04, 0.045, 0.05, 0.06)
CAPTURE_LEVELS = (0.50, 0.90, 0.99)


@dataclass(frozen=True)
class SpectrumRow:
    """The nontrivial frequency arrays for one exact legal-spectrum row."""

    n: int
    u: int
    denominator: int
    legal_count: int
    frequencies: np.ndarray
    energies: np.ndarray
    magnitudes: np.ndarray
    normalized_magnitudes: np.ndarray
    target_terms: np.ndarray


OUTPUT_FIELDS = (
    "n",
    "u",
    "denominator",
    "legal_count",
    "record_type",
    "family_kind",
    "parameter",
    "energy_cutoff",
    "selected_count",
    "selected_density",
    "l1_share",
    "l2_share",
    "target_real",
    "target_imag",
    "complement_target_real",
    "complement_target_imag",
    "complement_triangle_budget",
    "maximum_omitted_normalized_magnitude",
)


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _write_summary(path: Path, metadata: dict[str, object]) -> None:
    status = "complete" if metadata["status"] == "complete" else "running / partial"
    path.write_text(
        "\n".join(
            [
                "# SZA Target-Budget Decomposition",
                "",
                f"Date: {metadata['date']}  ",
                f"Status: {status}",
                "",
                f"- input files: `{metadata['input_files']}`",
                f"- completed rows: `{metadata['completed_rows']}`",
                f"- input frequency records read: `{metadata['records_read']}`",
                f"- budget records streamed: `{metadata['budget_records']}`",
                f"- budget CSV: `{metadata['budget_path']}`",
                f"- events: `{metadata['events_path']}`",
                f"- checkpoint: `{metadata['checkpoint_path']}`",
                f"- log: `{metadata['log_path']}`",
                f"- command: `{metadata['command']}`",
                f"- detached session: `{metadata['session_name']}`",
                "",
                "This is a finite route-assessment probe under the governing SZA",
                "target-budget preregistration. Energy families are diagnostics,",
                "not proved major arcs, and finite target cancellation is not",
                "positive-cycle exclusion.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def _checkpoint(metadata: dict[str, object], summary_path: Path, checkpoint_path: Path) -> None:
    metadata["updated_unix"] = time.time()
    _write_json_atomic(checkpoint_path, metadata)
    _write_summary(summary_path, metadata)


def _row_key(record: dict[str, str]) -> tuple[int, int, int]:
    return int(record["n"]), int(record["u"]), int(record["denominator"])


def _iter_csv_groups(
    paths: Iterable[Path],
    *,
    metadata: dict[str, object],
    summary_path: Path,
    checkpoint_path: Path,
    heartbeat_seconds: float,
    out: TextIO | None,
) -> Iterator[tuple[tuple[int, int, int], list[dict[str, str]]]]:
    current_key: tuple[int, int, int] | None = None
    current_records: list[dict[str, str]] = []
    last_heartbeat = time.time()
    for path in paths:
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            for record in reader:
                key = _row_key(record)
                if current_key is not None and key != current_key:
                    yield current_key, current_records
                    current_records = []
                current_key = key
                current_records.append(record)
                metadata["records_read"] = int(metadata["records_read"]) + 1
                now = time.time()
                if now - last_heartbeat >= heartbeat_seconds:
                    metadata["current"] = {
                        "source": str(path),
                        "row": list(key[:2]),
                        "stage": "read",
                        "row_records": len(current_records),
                    }
                    _checkpoint(metadata, summary_path, checkpoint_path)
                    if out is not None:
                        print(
                            f"[heartbeat] source={path.name} row={key[:2]} records={len(current_records)}",
                            file=out,
                            flush=True,
                        )
                    last_heartbeat = now
    if current_key is not None:
        yield current_key, current_records


def spectrum_row(records: Sequence[dict[str, str]]) -> SpectrumRow:
    """Parse one contiguous CSV row group and discard the trivial frequency."""
    if not records:
        raise ValueError("spectrum row group is empty")
    n, u, denominator = _row_key(records[0])
    nontrivial = [record for record in records if int(record["frequency"]) != 0]
    if len(nontrivial) != denominator - 1:
        raise ValueError("spectrum row is incomplete")
    frequencies = np.asarray([int(record["frequency"]) for record in nontrivial], dtype=np.int64)
    if len(np.unique(frequencies)) != denominator - 1:
        raise ValueError("spectrum row has duplicate frequencies")
    legal_count = round(float(records[0]["magnitude"]))
    return SpectrumRow(
        n=n,
        u=u,
        denominator=denominator,
        legal_count=legal_count,
        frequencies=frequencies,
        energies=np.asarray([float(record["toggle_phase_energy"]) for record in nontrivial]),
        magnitudes=np.asarray([float(record["magnitude"]) for record in nontrivial]),
        normalized_magnitudes=np.asarray([float(record["normalized_magnitude"]) for record in nontrivial]),
        target_terms=np.asarray(
            [complex(float(record["target_real"]), float(record["target_imag"])) / denominator for record in nontrivial]
        ),
    )


def family_record(
    row: SpectrumRow,
    *,
    mask: np.ndarray,
    record_type: str,
    family_kind: str,
    parameter: float,
    energy_cutoff: float,
) -> dict[str, object]:
    """Compute one cumulative energy-family budget record."""
    total_l1 = float(row.magnitudes.sum())
    total_l2 = float(np.square(row.magnitudes).sum())
    selected_target = complex(row.target_terms[mask].sum())
    complement = ~mask
    complement_target = complex(row.target_terms[complement].sum())
    return {
        "n": row.n,
        "u": row.u,
        "denominator": row.denominator,
        "legal_count": row.legal_count,
        "record_type": record_type,
        "family_kind": family_kind,
        "parameter": f"{parameter:.17g}",
        "energy_cutoff": f"{energy_cutoff:.17g}",
        "selected_count": int(mask.sum()),
        "selected_density": f"{float(mask.mean()):.17g}",
        "l1_share": f"{float(row.magnitudes[mask].sum()) / total_l1:.17g}",
        "l2_share": f"{float(np.square(row.magnitudes[mask]).sum()) / total_l2:.17g}",
        "target_real": f"{selected_target.real:.17g}",
        "target_imag": f"{selected_target.imag:.17g}",
        "complement_target_real": f"{complement_target.real:.17g}",
        "complement_target_imag": f"{complement_target.imag:.17g}",
        "complement_triangle_budget": f"{float(row.magnitudes[complement].sum()) / row.denominator:.17g}",
        "maximum_omitted_normalized_magnitude": f"{float(row.normalized_magnitudes[complement].max(initial=0.0)):.17g}",
    }


def budget_records(row: SpectrumRow) -> list[dict[str, object]]:
    """Return all preregistered energy and inverse-concentration records."""
    output: list[dict[str, object]] = []
    for quantile in QUANTILES:
        cutoff = float(np.quantile(row.energies, quantile))
        output.append(
            family_record(
                row,
                mask=row.energies <= cutoff,
                record_type="family",
                family_kind="energy_quantile",
                parameter=quantile,
                energy_cutoff=cutoff,
            )
        )
    for cutoff in FIXED_THRESHOLDS:
        output.append(
            family_record(
                row,
                mask=row.energies <= cutoff,
                record_type="family",
                family_kind="fixed_energy",
                parameter=cutoff,
                energy_cutoff=cutoff,
            )
        )

    order = np.lexsort((row.frequencies, row.energies))
    for norm_name, mass in (
        ("l1_capture", row.magnitudes),
        ("l2_capture", np.square(row.magnitudes)),
    ):
        cumulative = np.cumsum(mass[order])
        total = float(cumulative[-1])
        for level in CAPTURE_LEVELS:
            prefix_size = int(np.searchsorted(cumulative, level * total, side="left")) + 1
            mask = np.zeros(len(order), dtype=bool)
            mask[order[:prefix_size]] = True
            output.append(
                family_record(
                    row,
                    mask=mask,
                    record_type="inverse",
                    family_kind=norm_name,
                    parameter=level,
                    energy_cutoff=float(row.energies[order[prefix_size - 1]]),
                )
            )
    return output


def run_probe(
    *,
    input_paths: Sequence[Path],
    output_prefix: Path,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = None,
) -> dict[str, object]:
    """Run the streamed target-budget decomposition."""
    budget_path = output_prefix.with_name(output_prefix.name + "_budget.csv")
    events_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (budget_path, events_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    metadata: dict[str, object] = {
        "date": time.strftime("%Y-%m-%d"),
        "status": "running",
        "input_files": [str(path) for path in input_paths],
        "completed_rows": 0,
        "records_read": 0,
        "budget_records": 0,
        "budget_path": str(budget_path),
        "events_path": str(events_path),
        "checkpoint_path": str(checkpoint_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": time.time(),
        "current": None,
    }
    _checkpoint(metadata, summary_path, checkpoint_path)
    with (
        budget_path.open("w", newline="", encoding="utf-8") as budget_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        writer = csv.DictWriter(budget_handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        budget_handle.flush()
        groups = _iter_csv_groups(
            input_paths,
            metadata=metadata,
            summary_path=summary_path,
            checkpoint_path=checkpoint_path,
            heartbeat_seconds=heartbeat_seconds,
            out=out,
        )
        for _, raw_records in groups:
            row = spectrum_row(raw_records)
            if out is not None:
                print(
                    f"[progress] row=({row.n},{row.u}) frequencies={len(row.frequencies)} budget=start",
                    file=out,
                    flush=True,
                )
            records = budget_records(row)
            for record in records:
                writer.writerow(record)
                budget_handle.flush()
                metadata["budget_records"] = int(metadata["budget_records"]) + 1
            fixed = next(
                record
                for record in records
                if record["family_kind"] == "fixed_energy" and record["parameter"] == "0.044999999999999998"
            )
            inverse = next(
                record
                for record in records
                if record["family_kind"] == "l2_capture" and record["parameter"] == "0.90000000000000002"
            )
            event_handle.write(
                json.dumps(
                    {
                        "event": "row_complete",
                        "n": row.n,
                        "u": row.u,
                        "fixed_0_045_density": float(fixed["selected_density"]),
                        "fixed_0_045_l2_share": float(fixed["l2_share"]),
                        "l2_90_density": float(inverse["selected_density"]),
                        "l2_90_energy": float(inverse["energy_cutoff"]),
                    }
                )
                + "\n"
            )
            event_handle.flush()
            metadata["completed_rows"] = int(metadata["completed_rows"]) + 1
            metadata["current"] = {"row": [row.n, row.u], "stage": "complete"}
            _checkpoint(metadata, summary_path, checkpoint_path)
            if out is not None:
                print(
                    f"[progress] row=({row.n},{row.u}) complete "
                    f"fixed_density={fixed['selected_density']} fixed_l2={fixed['l2_share']} "
                    f"l2_90_density={inverse['selected_density']}",
                    file=out,
                    flush=True,
                )
    metadata["status"] = "complete"
    metadata["current"] = None
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    _checkpoint(metadata, summary_path, checkpoint_path)
    if out is not None:
        print(
            f"[complete] rows={metadata['completed_rows']} records={metadata['records_read']} "
            f"budgets={metadata['budget_records']}",
            file=out,
            flush=True,
        )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", nargs="+", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    return parser


def main() -> None:
    args = _parser().parse_args()
    run_probe(
        input_paths=args.inputs,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
        out=None if args.heartbeat_seconds <= 0 else __import__("sys").stdout,
    )


if __name__ == "__main__":
    main()
