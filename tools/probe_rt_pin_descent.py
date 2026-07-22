#!/usr/bin/env python3
"""Trace RT-R7 descent and extract exact radius-two motifs from CBR data."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_cbr_pin_lift import pin_defects  # noqa: E402


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _crt_digit(*, index: int, a: tuple[int, ...], b: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, int]:
    """Return the least nonnegative RT-R7 digit and its modulus."""
    previous = (index - 1) % len(a)
    residue_b = pow(a[index], -1, b[index]) * q[index] % b[index]
    residue_a = -pow(b[previous], -1, a[previous]) * q[previous] % a[previous]
    correction = (residue_b - residue_a) * pow(a[previous], -1, b[index]) % b[index]
    modulus = a[previous] * b[index]
    return residue_a + a[previous] * correction, modulus


def crt_descent(  # noqa: C901
    *,
    a: tuple[int, ...],
    b: tuple[int, ...],
    q: tuple[int, ...],
    caps: tuple[int, ...],
) -> dict[str, object]:
    """Return the complete bounded RT-R7 descent trace."""
    count = len(a)
    if not count or not (len(b) == len(q) == len(caps) == count):
        raise ValueError("descent vectors must have one common positive length")
    if any(value < 2 or value & (value - 1) for value in a):
        raise ValueError("every A coefficient must be a positive power of two")
    if any(value < 3 for value in b):
        raise ValueError("every B coefficient must be a positive power of three")
    if any(value < 0 for value in caps):
        return {"accepted": False, "reason": "negative_initial_cap", "levels": []}

    current_a, current_b, current_q, current_caps = a, b, q, caps
    levels: list[dict[str, object]] = []
    while True:
        if not any(current_q):
            return {"accepted": True, "reason": "zero_residual_source", "levels": levels}
        if not any(current_caps):
            return {"accepted": False, "reason": "nonzero_terminal_source", "levels": levels}

        digits_and_moduli = tuple(
            _crt_digit(index=index, a=current_a, b=current_b, q=current_q) for index in range(count)
        )
        digits = tuple(item[0] for item in digits_and_moduli)
        moduli = tuple(item[1] for item in digits_and_moduli)
        overflow = tuple(index for index in range(count) if digits[index] > current_caps[index])
        level_record: dict[str, object] = {
            "level": len(levels),
            "a": current_a,
            "b": current_b,
            "source": current_q,
            "caps": current_caps,
            "digits": digits,
            "moduli": moduli,
            "overflow_indices": overflow,
        }
        levels.append(level_record)
        if overflow:
            return {"accepted": False, "reason": "digit_cap_overflow", "levels": levels}

        next_caps = tuple((current_caps[index] - digits[index]) // moduli[index] for index in range(count))
        next_q_values: list[int] = []
        for index in range(count):
            numerator = (
                current_q[index] - current_a[index] * digits[index] + current_b[index] * digits[(index + 1) % count]
            )
            denominator = current_a[index] * current_b[index]
            quotient, remainder = divmod(numerator, denominator)
            if remainder:
                raise ValueError(f"nonintegral descended source at index {index}")
            next_q_values.append(quotient)
        current_a = tuple(current_a[(index - 1) % count] for index in range(count))
        current_b = tuple(current_b[(index + 1) % count] for index in range(count))
        current_q = tuple(next_q_values)
        current_caps = next_caps


def _amplitude_caps(circuit: dict[str, object], pins: tuple[int, ...]) -> tuple[int, ...]:
    """Return exact caps for the first correction vector."""
    edges = list(circuit["edges"])
    count = len(edges)
    denominator = (1 << int(circuit["n"])) - 3 ** int(circuit["u"])
    a = tuple(1 << int(edge["alpha_i"]) for edge in edges)
    b = tuple(3 ** int(edge["m_next"]) for edge in edges)
    amplitudes: list[int] = []
    for index in range(count):
        previous = (index - 1) % count
        factor_denominator = int(edges[previous]["factor_denominator"])
        amplitude, remainder = divmod(factor_denominator, b[previous])
        if remainder:
            raise ValueError("circuit factor denominator does not recover an amplitude")
        amplitudes.append(amplitude)
    caps: list[int] = []
    for index in range(count):
        maximum_y = amplitudes[index] // denominator
        modulus = a[(index - 1) % count] * b[index]
        caps.append((maximum_y - pins[index]) // modulus)
    return tuple(caps)


def _motifs(circuit: dict[str, object], pin_record: dict[str, object]) -> tuple[dict[str, object], ...]:
    """Return all radius-two local motifs for one first-lift survivor."""
    edges = list(circuit["edges"])
    count = len(edges)
    original_a = tuple(1 << int(edge["alpha_i"]) for edge in edges)
    original_b = tuple(3 ** int(edge["m_next"]) for edge in edges)
    correction_a = tuple(original_a[(index - 1) % count] for index in range(count))
    correction_b = tuple(original_b[(index + 1) % count] for index in range(count))
    defects = tuple(int(value) for value in pin_record["defects"])
    pins = tuple(int(value) for value in pin_record["pins"])
    first_bounds = tuple(pin + int(lift) for pin, lift in zip(pins, pin_record["lift_multipliers"], strict=True))
    radius_two = tuple(int(value) for value in pin_record["radius_refinements"]["2"]["pins"])
    records: list[dict[str, object]] = []
    for index in range(count):
        next_index = (index + 1) % count
        second_defect = correction_a[next_index] * defects[index] + correction_b[index] * defects[next_index]
        key = (
            correction_a[index],
            correction_b[index],
            defects[index],
            defects[next_index],
            second_defect,
            int(edges[index]["source_q"]),
            int(edges[next_index]["source_q"]),
            int(edges[index]["m_i"]),
            int(edges[index]["m_next"]),
            int(edges[next_index]["m_next"]),
        )
        records.append(
            {
                "panel": pin_record["panel"],
                "ordinal": int(pin_record["ordinal"]),
                "n": int(pin_record["n"]),
                "u": int(pin_record["u"]),
                "center": index,
                "a_i": correction_a[index],
                "b_i": correction_b[index],
                "d_i": defects[index],
                "d_next": defects[next_index],
                "second_defect": second_defect,
                "pin": pins[index],
                "first_bound": first_bounds[index],
                "radius_two_pin": radius_two[index],
                "strengthens_first_bound": radius_two[index] > first_bounds[index],
                "edge": edges[index],
                "next_edge": edges[next_index],
                "canonical_key": list(key),
            }
        )
    return tuple(records)


def _summary_text(metadata: dict[str, object]) -> str:
    return f"""# Resonant Transfer Pin Descent And Motifs

Date: 2026-07-22  
Status: {metadata["status"]}

- records: `{metadata["records"]}`
- exact rejections: `{metadata["rejected"]}`
- accepted descents: `{metadata["accepted"]}`
- first-lift survivors: `{metadata["survivors"]}`
- radius-two motif rows: `{metadata["motifs"]}`
- shared strengthened canonical motifs: `{metadata["shared_strengthened_motifs"]}`
- failures: `{metadata["failures"]}`
- trace JSONL: [`{Path(str(metadata["trace_path"])).name}`]({Path(str(metadata["trace_path"])).name})
- motif JSONL: [`{Path(str(metadata["motif_path"])).name}`]({Path(str(metadata["motif_path"])).name})
- record CSV: [`{Path(str(metadata["record_path"])).name}`]({Path(str(metadata["record_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

The descent is the literal bounded nonnegative CRT iteration of RT-R7.  Its
rejection depth is not the same quantity as the earlier radius-based sufficient
gap sign.  The motif extraction is exact on the two recorded first-lift
survivors and makes no uniform radius-two claim.

If the source population is already known to have nonintegral rational
repayment, a negative initial cap is only a consistency check and does not
provide evidence for a uniform no-acceptance theorem.
"""


def run_probe(  # noqa: C901
    *,
    structure_prefix: Path,
    pin_prefix: Path,
    output_prefix: Path,
    checkpoint_every: int,
    session_name: str,
    command: str,
) -> dict[str, object]:
    """Run the exact derived descent and motif pass."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    trace_path = output_prefix.with_name(output_prefix.name + "_traces.jsonl")
    motif_path = output_prefix.with_name(output_prefix.name + "_motifs.jsonl")
    record_path = output_prefix.with_name(output_prefix.name + "_records.csv")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (trace_path, motif_path, record_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    circuit_path = structure_prefix.with_name(structure_prefix.name + "_circuits.jsonl")
    pin_path = pin_prefix.with_name(pin_prefix.name + "_records.jsonl")
    metadata: dict[str, object] = {
        "status": "running",
        "records": 0,
        "rejected": 0,
        "accepted": 0,
        "survivors": 0,
        "motifs": 0,
        "shared_strengthened_motifs": 0,
        "failures": 0,
        "trace_path": str(trace_path),
        "motif_path": str(motif_path),
        "record_path": str(record_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    reasons: Counter[str] = Counter()
    survivor_keys: list[set[tuple[int, ...]]] = []

    def checkpoint() -> None:
        metadata["reason_counts"] = dict(reasons)
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    with (
        circuit_path.open(encoding="utf-8") as circuit_handle,
        pin_path.open(encoding="utf-8") as pin_handle,
        trace_path.open("x", encoding="utf-8") as trace_handle,
        motif_path.open("x", encoding="utf-8") as motif_handle,
        record_path.open("x", newline="", encoding="utf-8") as record_handle,
    ):
        writer = csv.DictWriter(
            record_handle,
            fieldnames=("panel", "ordinal", "n", "u", "accepted", "reason", "depth", "survivor"),
        )
        writer.writeheader()
        checkpoint()
        for circuit_line, pin_line in zip(circuit_handle, pin_handle, strict=True):
            circuit = json.loads(circuit_line)
            pin_record = json.loads(pin_line)
            key = (str(circuit["panel"]), int(circuit["ordinal"]))
            if key != (str(pin_record["panel"]), int(pin_record["ordinal"])):
                raise ValueError("circuit and pin streams are misaligned")
            try:
                edges = list(circuit["edges"])
                count = len(edges)
                original_a = tuple(1 << int(edge["alpha_i"]) for edge in edges)
                original_b = tuple(3 ** int(edge["m_next"]) for edge in edges)
                pins = tuple(int(value) for value in pin_record["pins"])
                defects = pin_defects(
                    a=original_a,
                    b=original_b,
                    q=tuple(int(edge["source_q"]) for edge in edges),
                    pins=pins,
                )
                if defects != tuple(int(value) for value in pin_record["defects"]):
                    raise ValueError("stored and reconstructed defects disagree")
                caps = _amplitude_caps(circuit, pins)
                descent = crt_descent(
                    a=tuple(original_a[(index - 1) % count] for index in range(count)),
                    b=tuple(original_b[(index + 1) % count] for index in range(count)),
                    q=defects,
                    caps=caps,
                )
                trace_record = {
                    "panel": key[0],
                    "ordinal": key[1],
                    "n": int(circuit["n"]),
                    "u": int(circuit["u"]),
                    "initial_caps": caps,
                    **descent,
                }
                trace_handle.write(json.dumps(trace_record, separators=(",", ":")) + "\n")
                accepted = bool(descent["accepted"])
                reason = str(descent["reason"])
                metadata["accepted"] = int(metadata["accepted"]) + int(accepted)
                metadata["rejected"] = int(metadata["rejected"]) + int(not accepted)
                reasons[reason] += 1
                survivor = bool(pin_record["survives_first_lift"])
                if survivor:
                    metadata["survivors"] = int(metadata["survivors"]) + 1
                    local_keys: set[tuple[int, ...]] = set()
                    for motif in _motifs(circuit, pin_record):
                        motif_handle.write(json.dumps(motif, separators=(",", ":")) + "\n")
                        metadata["motifs"] = int(metadata["motifs"]) + 1
                        if motif["strengthens_first_bound"]:
                            local_keys.add(tuple(int(value) for value in motif["canonical_key"]))
                    survivor_keys.append(local_keys)
                writer.writerow(
                    {
                        "panel": key[0],
                        "ordinal": key[1],
                        "n": circuit["n"],
                        "u": circuit["u"],
                        "accepted": int(accepted),
                        "reason": reason,
                        "depth": len(descent["levels"]),
                        "survivor": int(survivor),
                    }
                )
            except Exception as error:
                metadata["failures"] = int(metadata["failures"]) + 1
                trace_handle.write(
                    json.dumps({"panel": key[0], "ordinal": key[1], "error": str(error)}, separators=(",", ":")) + "\n"
                )
            metadata["records"] = int(metadata["records"]) + 1
            trace_handle.flush()
            motif_handle.flush()
            record_handle.flush()
            if int(metadata["records"]) % checkpoint_every == 0:
                checkpoint()
                print(
                    f"[progress] records={metadata['records']} rejected={metadata['rejected']} "
                    f"accepted={metadata['accepted']} failures={metadata['failures']}",
                    flush=True,
                )

    if survivor_keys:
        metadata["shared_strengthened_motifs"] = len(set.intersection(*survivor_keys))
    metadata["status"] = "complete exact derived computation"
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    checkpoint()
    print(
        f"[summary] records={metadata['records']} rejected={metadata['rejected']} "
        f"accepted={metadata['accepted']} motifs={metadata['motifs']} failures={metadata['failures']}",
        flush=True,
    )
    return metadata


def main() -> None:
    """Parse command-line arguments and run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structure-prefix", required=True, type=Path)
    parser.add_argument("--pin-prefix", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=50)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_rt_pin_descent.py "
        f"--structure-prefix {args.structure_prefix} --pin-prefix {args.pin_prefix} "
        f"--output-prefix {args.output_prefix} --checkpoint-every {args.checkpoint_every} "
        f"--session-name {args.session_name}"
    )
    run_probe(
        structure_prefix=args.structure_prefix,
        pin_prefix=args.pin_prefix,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
