#!/usr/bin/env python3
"""Re-score legal-bridge records by the exact CBR-R5 packing obstruction."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from datetime import date
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_central_bridge_falsification import boundary_polynomial  # noqa: E402

FIELDS = (
    "ordinal",
    "n",
    "u",
    "z",
    "class",
    "K",
    "M_height",
    "boundary_l1",
    "source_gap_lengths",
    "max_source_gap",
    "r5_profile_lhs",
    "r5_profile_rhs",
    "r5_profile_margin",
    "r5_profile_log2_ratio",
    "r5_profile_excluded",
    "r5_envelope_A",
    "r5_envelope_lhs",
    "r5_envelope_rhs",
    "r5_envelope_margin",
    "r5_envelope_log2_ratio",
    "r5_envelope_excluded",
    "rank_sqrt_ratio",
    "height_rank_ratio",
    "admissibility_deficit",
    "deficit_fraction_log2",
)


def log2_integer(value: int) -> float:
    """Return a stable base-two logarithm without converting a huge int."""
    if value <= 0:
        raise ValueError("logarithm input must be positive")
    shift = max(0, value.bit_length() - 53)
    return math.log2(value >> shift) + shift


def source_gap_lengths(coefficients: tuple[int, ...], *, z: int) -> tuple[int, ...]:
    """Return cyclic source-block lengths in CBR-R5 Knight order."""
    u = len(coefficients)
    if u == 0 or math.gcd(u, z) != 1:
        raise ValueError("source gaps require a nonempty coprime Knight row")
    ordered = tuple(coefficients[(t * z) % u] for t in range(u))
    positions = tuple(index for index, value in enumerate(ordered) if value)
    if len(positions) < 2:
        raise ValueError("a nonzero legal boundary must have at least two sources")
    gaps = tuple((positions[(index + 1) % len(positions)] - position) % u for index, position in enumerate(positions))
    if any(gap <= 0 for gap in gaps) or sum(gaps) != u:
        raise ArithmeticError("source gaps do not partition the Knight cycle")
    return gaps


def score_r5_record(input_record: dict[str, str]) -> dict[str, object]:
    """Return the exact profile and envelope forms of CBR-R5.5."""
    n = int(input_record["n"])
    u = int(input_record["u"])
    z = int(input_record["z"])
    bridge = tuple(int(value) for value in json.loads(input_record["bridge"]))
    boundary = boundary_polynomial(bridge, u=u, z=z)
    if boundary.plateau_count != int(input_record["K"]):
        raise ArithmeticError("recomputed plateau rank disagrees with input")
    if boundary.max_height != int(input_record["M_height"]):
        raise ArithmeticError("recomputed bridge height disagrees with input")

    denominator = (1 << n) - 3**u
    if denominator <= 0:
        raise ValueError("CBR-R5 requires a positive denominator")
    gaps = source_gap_lengths(boundary.coefficients, z=z)
    max_gap = max(gaps)
    boundary_l1 = sum(abs(value) for value in boundary.coefficients)
    profile_lhs = 3**max_gap * denominator
    profile_rhs = (1 << (n + 1)) * boundary_l1
    profile_margin = profile_rhs - profile_lhs
    profile_log_ratio = log2_integer(profile_rhs) - log2_integer(profile_lhs)

    rank = boundary.plateau_count
    height = boundary.max_height
    envelope_a = (rank + 1) * (1 << height) - rank
    envelope_lhs = 3 ** math.ceil(u / rank) * denominator
    envelope_rhs = (1 << (n + 1)) * envelope_a
    envelope_margin = envelope_rhs - envelope_lhs
    envelope_log_ratio = log2_integer(envelope_rhs) - log2_integer(envelope_lhs)
    return {
        "ordinal": int(input_record["ordinal"]),
        "n": n,
        "u": u,
        "z": z,
        "class": input_record.get("class", "unclassified"),
        "K": rank,
        "M_height": height,
        "boundary_l1": boundary_l1,
        "source_gap_lengths": json.dumps(gaps),
        "max_source_gap": max_gap,
        "r5_profile_lhs": profile_lhs,
        "r5_profile_rhs": profile_rhs,
        "r5_profile_margin": profile_margin,
        "r5_profile_log2_ratio": f"{profile_log_ratio:.17g}",
        "r5_profile_excluded": int(profile_margin <= 0),
        "r5_envelope_A": envelope_a,
        "r5_envelope_lhs": envelope_lhs,
        "r5_envelope_rhs": envelope_rhs,
        "r5_envelope_margin": envelope_margin,
        "r5_envelope_log2_ratio": f"{envelope_log_ratio:.17g}",
        "r5_envelope_excluded": int(envelope_margin <= 0),
        "rank_sqrt_ratio": f"{rank / math.sqrt(u):.17g}",
        "height_rank_ratio": f"{height / rank:.17g}",
        "admissibility_deficit": input_record.get("admissibility_deficit", ""),
        "deficit_fraction_log2": input_record.get("deficit_fraction_log2", ""),
    }


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary_text(metadata: dict[str, object]) -> str:
    by_class = dict(metadata["by_class"])
    lines = [
        "# CBR-R5 Residual Reclassification",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {metadata['status']}",
        "",
        f"- input: `{metadata['input_path']}`",
        f"- records: `{metadata['records']}`",
        f"- exact-profile exclusions: `{metadata['profile_excluded']}`",
        f"- envelope-only exclusions: `{metadata['envelope_excluded']}`",
        f"- not excluded by exact profile: `{metadata['profile_not_excluded']}`",
        f"- not-excluded records with $M\\le2$: `{metadata['residual_low_height']}`",
        f"- not-excluded records with $K\\le5$: `{metadata['residual_low_rank']}`",
        f"- certificate failures: `{metadata['failures']}`",
        f"- output: [`{Path(str(metadata['output_path'])).name}`]({Path(str(metadata['output_path'])).name})",
        f"- witnesses: [`{Path(str(metadata['witnesses_path'])).name}`]({Path(str(metadata['witnesses_path'])).name})",
        f"- metadata: [`{Path(str(metadata['metadata_path'])).name}`]({Path(str(metadata['metadata_path'])).name})",
        f"- command: `{metadata['command']}`",
        f"- detached session: `{metadata['session_name']}`",
        f"- status check: `screen -ls | rg {metadata['session_name']}`",
        "",
        "## Exact Profile Exclusion By Retained Generator Class",
        "",
        "| class | records | excluded | fraction |",
        "|---|---:|---:|---:|",
    ]
    for kind in sorted(by_class):
        values = by_class[kind]
        count = int(values["records"])
        excluded = int(values["profile_excluded"])
        lines.append(f"| {kind} | {count} | {excluded} | {excluded / count:.6f} |")
    lines.extend(
        [
            "",
            "A record is `excluded` exactly when it violates the necessary",
            "CBR-R5 inequality",
            "",
            "```math",
            r"3^{m_{\max}}D<2^{n+1}\lVert Q_L^\partial\rVert_1.",
            "```",
            "",
            "Records that are not excluded are not asserted to be admissible.",
            "The retained generator labels are sampling provenance, not a",
            "probability model or a theorem-level partition.",
            "",
        ]
    )
    return "\n".join(lines)


def run_analysis(  # noqa: C901
    *,
    input_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
) -> dict[str, object]:
    """Stream a CBR-R5 reclassification of an existing bridge CSV."""
    output_path = output_prefix.with_name(output_prefix.name + "_records.csv")
    witnesses_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (output_path, witnesses_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "input_path": str(input_path),
        "output_path": str(output_path),
        "witnesses_path": str(witnesses_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "records": 0,
        "profile_excluded": 0,
        "profile_not_excluded": 0,
        "envelope_excluded": 0,
        "residual_low_height": 0,
        "residual_low_rank": 0,
        "failures": 0,
        "by_class": {},
        "closest_not_excluded": None,
        "closest_excluded": None,
        "command": " ".join(sys.argv),
        "session_name": session_name,
        "started_unix": started,
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    checkpoint()
    last_progress = started
    status = "interrupted / partial"
    try:
        with (
            input_path.open(newline="", encoding="utf-8") as input_file,
            output_path.open("x", newline="", encoding="utf-8") as output_file,
            witnesses_path.open("x", encoding="utf-8") as witnesses_file,
        ):
            reader = csv.DictReader(input_file)
            writer = csv.DictWriter(output_file, fieldnames=FIELDS)
            writer.writeheader()
            output_file.flush()
            for ordinal, input_record in enumerate(reader, start=1):
                try:
                    record = score_r5_record(input_record)
                except (ArithmeticError, KeyError, TypeError, ValueError) as error:
                    metadata["failures"] = int(metadata["failures"]) + 1
                    witnesses_file.write(
                        json.dumps({"input_ordinal": ordinal, "error": str(error)}, sort_keys=True) + "\n"
                    )
                    witnesses_file.flush()
                    continue
                writer.writerow(record)
                output_file.flush()
                metadata["records"] = int(metadata["records"]) + 1
                excluded = bool(record["r5_profile_excluded"])
                metadata["profile_excluded"] = int(metadata["profile_excluded"]) + int(excluded)
                metadata["profile_not_excluded"] = int(metadata["profile_not_excluded"]) + int(not excluded)
                metadata["envelope_excluded"] = int(metadata["envelope_excluded"]) + int(record["r5_envelope_excluded"])
                if not excluded and int(record["M_height"]) <= 2:
                    metadata["residual_low_height"] = int(metadata["residual_low_height"]) + 1
                if not excluded and int(record["K"]) <= 5:
                    metadata["residual_low_rank"] = int(metadata["residual_low_rank"]) + 1

                kind = str(record["class"])
                by_class = {key: dict(value) for key, value in dict(metadata["by_class"]).items()}
                class_counts = by_class.setdefault(kind, {"records": 0, "profile_excluded": 0})
                class_counts["records"] = int(class_counts["records"]) + 1
                class_counts["profile_excluded"] = int(class_counts["profile_excluded"]) + int(excluded)
                metadata["by_class"] = by_class

                ratio = float(record["r5_profile_log2_ratio"])
                key = "closest_excluded" if excluded else "closest_not_excluded"
                current = metadata[key]
                if current is None or abs(ratio) < abs(float(current["log2_ratio"])):
                    metadata[key] = {
                        "ordinal": record["ordinal"],
                        "n": record["n"],
                        "u": record["u"],
                        "class": kind,
                        "K": record["K"],
                        "M": record["M_height"],
                        "max_source_gap": record["max_source_gap"],
                        "log2_ratio": ratio,
                    }
                if (not excluded and int(record["M_height"]) <= 2) or (not excluded and int(record["K"]) <= 5):
                    witnesses_file.write(json.dumps(record, sort_keys=True) + "\n")
                    witnesses_file.flush()

                now = time.time()
                if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                    checkpoint()
                    print(
                        f"[progress] input={ordinal} records={metadata['records']} "
                        f"excluded={metadata['profile_excluded']} "
                        f"residual={metadata['profile_not_excluded']} "
                        f"elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_progress = now
        status = "complete exact reclassification"
    finally:
        metadata["status"] = status
        metadata["finished_unix"] = time.time()
        checkpoint()
        print(
            f"[summary] status={status} records={metadata['records']} "
            f"excluded={metadata['profile_excluded']} "
            f"residual={metadata['profile_not_excluded']} failures={metadata['failures']} "
            f"elapsed={metadata['elapsed_seconds']:.1f}s",
            flush=True,
        )
    return metadata


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=500)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="cbr_r5_residual")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    run_analysis(
        input_path=args.input,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
    )


if __name__ == "__main__":
    main()
