#!/usr/bin/env python3
"""Apply the exact RT-R9 short-carry decoder to RT-C9 legal sources."""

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

from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def centered_residue(value: int, modulus: int) -> int:
    """Return the unique centered residue for an odd positive modulus."""
    if modulus <= 0 or modulus % 2 == 0:
        raise ValueError("centered decoder requires an odd positive modulus")
    residue = value % modulus
    return residue - modulus if residue > modulus // 2 else residue


def decode_short_carry(
    *, defects: tuple[int, ...], mathsf_u: int, mathsf_v: int, carry_bound: int
) -> dict[str, object]:
    """Return the complete RT-R9.13--RT-R9.15 decoder state."""
    if not defects or mathsf_u <= mathsf_v or carry_bound < 0:
        raise ValueError("invalid defect vector, reduced coefficients, or carry bound")
    d = len(defects)
    d0 = mathsf_u - mathsf_v
    no_wrap = 4 * carry_bound < d0
    inverse_u = pow(mathsf_u, -1, d0)
    codes = tuple(inverse_u * value % d0 for value in defects)
    differences = tuple(centered_residue(code - codes[0], d0) for code in codes)
    difference_sum = sum(differences)
    divisible = difference_sum % d == 0
    carries: tuple[int, ...] = ()
    potential: tuple[int, ...] = ()
    intercepts: tuple[int, ...] = ()
    range_ok = False
    cyclic = False
    constant_intercept = False
    first_intercept_change: int | None = None
    if no_wrap and divisible:
        carry_zero = -(difference_sum // d)
        carries = tuple(carry_zero + value for value in differences)
        range_ok = all(abs(value) <= carry_bound for value in carries)
        running = 0
        potential_values = [0]
        for value in carries:
            running += value
            potential_values.append(running)
        cyclic = running == 0
        potential = tuple(potential_values[:-1])
        if range_ok and cyclic:
            intercepts = tuple(
                defects[index]
                - (mathsf_u * potential[(index + 1) % d] - mathsf_v * potential[index])
                for index in range(d)
            )
            constant_intercept = len(set(intercepts)) == 1
            if not constant_intercept:
                first_intercept_change = next(
                    index for index in range(d) if intercepts[(index + 1) % d] != intercepts[index]
                )
    return {
        "no_wrap": no_wrap,
        "codes": codes,
        "centered_differences": differences,
        "difference_sum_divisible": divisible,
        "carries": carries,
        "carry_range_ok": range_ok,
        "potential": potential,
        "cyclic_potential": cyclic,
        "intercepts": intercepts,
        "constant_intercept": constant_intercept,
        "first_intercept_change": first_intercept_change,
    }


def _summary_text(metadata: dict[str, object]) -> str:
    return rf"""# RT-R9 Short-Carry Decoder

Date: 2026-07-22  
Status: {metadata["status"]}

- input sources: `{metadata["records"]}`
- no-wrap sources: `{metadata["no_wrap"]}`
- zero cofactor classes: `{metadata["cofactor_closed"]}`
- decoder acceptances: `{metadata["decoder_accepted"]}`
- closure/decoder disagreements: `{metadata["equivalence_failures"]}`
- nonconstant accepted tuples: `{metadata["heterogeneous_acceptances"]}`
- first-failure counts: `{json.dumps(metadata.get("failure_stage_counts", {}), sort_keys=True)}`
- records: [`{Path(str(metadata["record_path"])).name}`]({Path(str(metadata["record_path"])).name})
- failures: [`{Path(str(metadata["failure_path"])).name}`]({Path(str(metadata["failure_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

For each RT-C9 defect vector $\boldsymbol\delta$, this pass computes the exact
height bound $C_H^{{\mathrm{{sh}}}}$, centered code differences from
$\chi_{{\mathrm{{sh}}}}=[\mathsf U^{{-1}}\Delta_0]_{{D_0}}$, the decoded
zero-sum carry, its integrated sheet potential, and the intercepts
$q_j=\delta_j-(\mathsf U r_{{j+1}}-\mathsf V r_j)$.  Acceptance means that
the RT-R9 no-wrap checks pass and all $q_j$ are equal.
"""


def run_probe(  # noqa: C901
    *, input_path: Path, output_prefix: Path, checkpoint_every: int, session_name: str, command: str
) -> dict[str, object]:
    """Decode every RT-C9 source with durable streamed outputs."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    record_path = output_prefix.with_name(output_prefix.name + "_records.csv")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (record_path, failure_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    metadata: dict[str, object] = {
        "status": "running",
        "records": 0,
        "no_wrap": 0,
        "cofactor_closed": 0,
        "decoder_accepted": 0,
        "equivalence_failures": 0,
        "heterogeneous_acceptances": 0,
        "construction_failures": 0,
        "input_path": str(input_path),
        "record_path": str(record_path),
        "failure_path": str(failure_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    stages: Counter[str] = Counter()

    def checkpoint() -> None:
        metadata["failure_stage_counts"] = dict(stages)
        metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    fields = (
        "source_index",
        "case",
        "n0",
        "u0",
        "d",
        "height",
        "carry_bound",
        "no_wrap",
        "cofactor_closed",
        "decoder_accepted",
        "first_failure_stage",
        "first_intercept_change",
        "intercept_oscillation",
        "constant_blocks",
    )
    with (
        input_path.open(encoding="utf-8") as input_handle,
        record_path.open("x", newline="", encoding="utf-8") as record_handle,
        failure_path.open("x", encoding="utf-8") as failure_handle,
    ):
        writer = csv.DictWriter(record_handle, fieldnames=fields)
        writer.writeheader()
        checkpoint()
        for source_index, line in enumerate(input_handle, start=1):
            try:
                source = json.loads(line)
                n0 = int(source["n0"])
                u0 = int(source["u0"])
                d = int(source["d"])
                mathsf_u = 1 << n0
                mathsf_v = 3**u0
                blocks = tuple(tuple(int(value) for value in block) for block in source["blocks"])
                defects = tuple(int(value) for value in source["block_defects"])
                height = max(value for block in blocks for value in block)
                mechanical_numerator = sum(mechanical_weights(u0, n0 - u0))
                carry_bound = ((1 << height) - 1) * mechanical_numerator // ((1 << height) * mathsf_u)
                decoded = decode_short_carry(
                    defects=defects, mathsf_u=mathsf_u, mathsf_v=mathsf_v, carry_bound=carry_bound
                )
                cofactor_closed = int(source["cofactor_defect_class_mod_Sd"]) == 0
                accepted = bool(decoded["constant_intercept"])
                if not decoded["no_wrap"]:
                    stage = "no_wrap"
                elif not decoded["difference_sum_divisible"]:
                    stage = "difference_sum"
                elif not decoded["carry_range_ok"]:
                    stage = "carry_range"
                elif not decoded["cyclic_potential"]:
                    stage = "cyclic_potential"
                elif not decoded["constant_intercept"]:
                    stage = "intercept_variation"
                else:
                    stage = "accepted"
                stages[stage] += 1
                constant_blocks = len(set(blocks)) == 1
                intercepts = tuple(int(value) for value in decoded["intercepts"])
                oscillation = max(intercepts) - min(intercepts) if intercepts else ""
                metadata["records"] = source_index
                metadata["no_wrap"] = int(metadata["no_wrap"]) + int(bool(decoded["no_wrap"]))
                metadata["cofactor_closed"] = int(metadata["cofactor_closed"]) + int(cofactor_closed)
                metadata["decoder_accepted"] = int(metadata["decoder_accepted"]) + int(accepted)
                metadata["equivalence_failures"] = int(metadata["equivalence_failures"]) + int(
                    cofactor_closed != accepted
                )
                metadata["heterogeneous_acceptances"] = int(metadata["heterogeneous_acceptances"]) + int(
                    accepted and not constant_blocks
                )
                writer.writerow(
                    {
                        "source_index": source_index,
                        "case": source["case"],
                        "n0": n0,
                        "u0": u0,
                        "d": d,
                        "height": height,
                        "carry_bound": carry_bound,
                        "no_wrap": int(bool(decoded["no_wrap"])),
                        "cofactor_closed": int(cofactor_closed),
                        "decoder_accepted": int(accepted),
                        "first_failure_stage": stage,
                        "first_intercept_change": decoded["first_intercept_change"]
                        if decoded["first_intercept_change"] is not None
                        else "",
                        "intercept_oscillation": oscillation,
                        "constant_blocks": int(constant_blocks),
                    }
                )
            except Exception as error:  # noqa: BLE001 - preserve failed source
                metadata["construction_failures"] = int(metadata["construction_failures"]) + 1
                failure_handle.write(
                    json.dumps(
                        {"source_index": source_index, "error": f"{type(error).__name__}: {error}"},
                        separators=(",", ":"),
                    )
                    + "\n"
                )
            if source_index % checkpoint_every == 0:
                record_handle.flush()
                failure_handle.flush()
                checkpoint()
                print(
                    f"[progress] sources={source_index} accepted={metadata['decoder_accepted']} "
                    f"equivalence_failures={metadata['equivalence_failures']} "
                    f"failures={metadata['construction_failures']}",
                    flush=True,
                )
    metadata["status"] = "complete exact RT-R9 decoder pass"
    checkpoint()
    print(
        f"[summary] sources={metadata['records']} accepted={metadata['decoder_accepted']} "
        f"heterogeneous={metadata['heterogeneous_acceptances']} failures={metadata['construction_failures']}",
        flush=True,
    )
    return metadata


def main() -> None:
    """Parse arguments and run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_rt_short_carry_decoder.py "
        f"--input-path {args.input_path} --output-prefix {args.output_prefix} "
        f"--checkpoint-every {args.checkpoint_every} --session-name {args.session_name}"
    )
    run_probe(
        input_path=args.input_path,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
