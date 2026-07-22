#!/usr/bin/env python3
"""Inventory exact decorated legal sources for the RT noncoprime sheet system."""

from __future__ import annotations

import argparse
import itertools
import json
import math
import time
from collections import Counter
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cyclic_numerator  # noqa: E402
from collatz.cylinders import cylinder_pair, word_summary  # noqa: E402
from collatz.resonant_transfer import boundary, evaluate, psi, sheet_parameters  # noqa: E402
from tools.probe_constrained_rho_floor_loss import (  # noqa: E402
    mechanical_weights,
    rooted_from_bridge,
)
from tools.probe_rt_sheet_crf_normalization import (  # noqa: E402
    legal_reduced_bridges,
    reduced_loss,
)

REDUCED_ROWS = ((5, 3), (8, 5), (13, 8))


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _single_replacement_cases(bridges: tuple[tuple[int, ...], ...], d: int) -> tuple[tuple[tuple[int, ...], ...], ...]:
    """Return unique repeated and single-replacement block tuples."""
    cases: set[tuple[tuple[int, ...], ...]] = set()
    for baseline in bridges:
        cases.add((baseline,) * d)
        for replacement in bridges:
            if replacement == baseline:
                continue
            for position in range(d):
                blocks = [baseline] * d
                blocks[position] = replacement
                cases.add(tuple(blocks))
    return tuple(sorted(cases))


def inventory_cases() -> tuple[tuple[str, int, int, tuple[tuple[int, ...], ...]], ...]:
    """Return the deterministic RT-C9 source language."""
    cases: list[tuple[str, int, int, tuple[tuple[int, ...], ...]]] = []
    dictionaries = {row: legal_reduced_bridges(*row) for row in REDUCED_ROWS}
    for n0, u0 in REDUCED_ROWS:
        cases.extend(
            ("d2_exhaustive", n0, u0, blocks) for blocks in itertools.product(dictionaries[(n0, u0)], repeat=2)
        )
    cases.extend(("d3_exhaustive", 5, 3, blocks) for blocks in itertools.product(dictionaries[(5, 3)], repeat=3))
    for d, label in ((5, "d5_single_replacement"), (13, "d13_wild_single_replacement")):
        cases.extend((label, 8, 5, blocks) for blocks in _single_replacement_cases(dictionaries[(8, 5)], d))
    return tuple(cases)


def _parity_word(gaps: tuple[int, ...]) -> tuple[int, ...]:
    """Return the odd-rooted parity word with the declared following-zero gaps."""
    return tuple(value for gap in gaps for value in (1, *(0,) * gap))


def legal_source_record(*, case: str, n0: int, u0: int, blocks: tuple[tuple[int, ...], ...]) -> dict[str, object]:
    """Return one exact RT-C9 decorated legal source record."""
    d = len(blocks)
    params = sheet_parameters(d * n0, d * u0)
    temporal_heights = tuple(value for block in blocks for value in block[:-1])
    endpoint_bridge = (*temporal_heights, 0)
    gaps = rooted_from_bridge(endpoint_bridge, params.n - params.u)
    parity_word = _parity_word(gaps)
    rooted_numerator = cyclic_numerator(parity_word)
    cylinders = cylinder_pair(word_summary(parity_word))
    weights = mechanical_weights(params.u, params.n - params.u)
    rooted_from_weights = sum(weight // (1 << temporal_heights[index]) for index, weight in enumerate(weights))
    if rooted_from_weights != rooted_numerator:
        raise ArithmeticError("bridge and parity rooted numerators disagree")
    mechanical_numerator = sum(weights)
    scalar_defect = mechanical_numerator - rooted_numerator
    block_defects = tuple(int(reduced_loss(block, n0=n0, u0=u0)) for block in blocks)
    defect_decomposition = sum(
        params.capital_u**index * params.capital_v ** (d - 1 - index) * block_defects[index] for index in range(d)
    )
    if defect_decomposition != scalar_defect:
        raise ArithmeticError("CRF block defects do not reconstruct the scalar defect")

    maximum = max(temporal_heights)
    dense_temporal = tuple(1 << (maximum - height) for height in temporal_heights)
    sheet_representative = psi(params, dense_temporal)
    q_y, q_s = boundary(params, sheet_representative)
    denominator0 = params.capital_u - params.capital_v
    cofactor = params.denominator // denominator0
    wild_gcd = math.gcd(denominator0, d)
    scalar_evaluation = evaluate(params, sheet_representative)
    return {
        "case": case,
        "n0": n0,
        "u0": u0,
        "d": d,
        "n": params.n,
        "u": params.u,
        "D0": denominator0,
        "Sd": cofactor,
        "D": params.denominator,
        "wild_gcd": wild_gcd,
        "is_wild": wild_gcd > 1,
        "blocks": blocks,
        "temporal_heights": temporal_heights,
        "gaps": gaps,
        "parity_word": parity_word,
        "rooted_numerator": rooted_numerator,
        "cylinder_residue": cylinders.residue,
        "cylinder_endpoint": cylinders.endpoint,
        "obstruction_class_mod_D": rooted_numerator % params.denominator,
        "augmentation_class_mod_D0": rooted_numerator % denominator0,
        "cofactor_defect_class_mod_Sd": scalar_defect % cofactor,
        "integer_admissible": rooted_numerator % params.denominator == 0,
        "mechanical_numerator": mechanical_numerator,
        "scalar_defect": scalar_defect,
        "block_defects": block_defects,
        "sheet_representative": sheet_representative,
        "sheet_boundary_y": q_y,
        "sheet_boundary_s": q_s,
        "sheet_scalar_evaluation": scalar_evaluation,
    }


def _summary_text(metadata: dict[str, object]) -> str:
    return f"""# RT Legal Noncoprime Source Inventory

Date: 2026-07-22  
Status: {metadata["status"]}

- unique legal sources: `{metadata["records"]}`
- exact construction failures: `{metadata["failures"]}`
- integer-admissible rooted numerators: `{metadata["integer_admissible"]}`
- zero cofactor-defect classes: `{metadata["zero_cofactor_class"]}`
- tame sources: `{metadata["tame_records"]}`
- wild sources: `{metadata["wild_records"]}`
- case counts: `{json.dumps(metadata.get("case_counts", {}), sort_keys=True)}`
- records: [`{Path(str(metadata["record_path"])).name}`]({Path(str(metadata["record_path"])).name})
- failures: [`{Path(str(metadata["failure_path"])).name}`]({Path(str(metadata["failure_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

The inventory is exhaustive for ordered $d=2$ pairs from the height-two
reduced legal languages on $(5,3)$, $(8,5)$, and $(13,8)$, and for the full
$d=3$ Cartesian language on $(5,3)$.  The $d=5$ tame and $d=13$ wild panels
contain every unique repeated background and single-block replacement from
the $(8,5)$ dictionary.  They are not exhaustive over arbitrary block tuples.

Each record retains the legal bridge and parity word, rooted numerator,
binary/ternary cylinder pair, obstruction and augmentation classes, scalar
and block defects, sheet representative, and both signed sheet boundaries.
Counts of absent classes are finite-domain facts only and do not imply legal
omission on a larger language.
"""


def run_probe(*, output_prefix: Path, checkpoint_every: int, session_name: str, command: str) -> dict[str, object]:
    """Run the deterministic RT-C9 legal-source inventory."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    record_path = output_prefix.with_name(output_prefix.name + "_records.jsonl")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (record_path, failure_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    metadata: dict[str, object] = {
        "status": "running",
        "records": 0,
        "failures": 0,
        "integer_admissible": 0,
        "zero_cofactor_class": 0,
        "tame_records": 0,
        "wild_records": 0,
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

    cases = inventory_cases()
    with (
        record_path.open("x", encoding="utf-8") as record_handle,
        failure_path.open("x", encoding="utf-8") as failure_handle,
    ):
        checkpoint()
        for index, (case, n0, u0, blocks) in enumerate(cases):
            try:
                record = legal_source_record(case=case, n0=n0, u0=u0, blocks=blocks)
                record_handle.write(json.dumps(record, separators=(",", ":")) + "\n")
                metadata["records"] = int(metadata["records"]) + 1
                case_counts[case] += 1
                if record["integer_admissible"]:
                    metadata["integer_admissible"] = int(metadata["integer_admissible"]) + 1
                if int(record["cofactor_defect_class_mod_Sd"]) == 0:
                    metadata["zero_cofactor_class"] = int(metadata["zero_cofactor_class"]) + 1
                key = "wild_records" if record["is_wild"] else "tame_records"
                metadata[key] = int(metadata[key]) + 1
            except Exception as error:  # noqa: BLE001 - retain exact failed source
                metadata["failures"] = int(metadata["failures"]) + 1
                failure_handle.write(
                    json.dumps(
                        {
                            "index": index,
                            "case": case,
                            "n0": n0,
                            "u0": u0,
                            "blocks": blocks,
                            "error": f"{type(error).__name__}: {error}",
                        },
                        separators=(",", ":"),
                    )
                    + "\n"
                )
            if (index + 1) % checkpoint_every == 0:
                record_handle.flush()
                failure_handle.flush()
                checkpoint()
                print(
                    f"[progress] attempted={index + 1}/{len(cases)} "
                    f"records={metadata['records']} failures={metadata['failures']}",
                    flush=True,
                )
    metadata["status"] = "complete exact legal-source inventory"
    metadata["attempted"] = len(cases)
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    checkpoint()
    print(
        f"[summary] records={metadata['records']} failures={metadata['failures']} "
        f"zero_cofactor={metadata['zero_cofactor_class']}",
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
        "tools/probe_rt_legal_source_inventory.py "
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
