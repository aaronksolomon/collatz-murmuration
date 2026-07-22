#!/usr/bin/env python3
"""Classify RT-R6 carry closures and finite legal lift images from RT-C9."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import defaultdict
from pathlib import Path


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def least_period(values: tuple[object, ...]) -> int:
    """Return the least ordinary period of a cyclic tuple."""
    for period in range(1, len(values) + 1):
        if len(values) % period == 0 and all(values[index] == values[index % period] for index in range(len(values))):
            return period
    raise ArithmeticError("finite tuples have a least period")


def carry_solution(*, capital_u: int, capital_v: int, defects: tuple[int, ...]) -> dict[str, object]:
    """Return and verify the RT-R6 outer solution for a cofactor-closed source."""
    d = len(defects)
    denominator0 = capital_u - capital_v
    cofactor = sum(capital_u**j * capital_v ** (d - 1 - j) for j in range(d))
    numerators = tuple(
        sum(capital_u**j * capital_v ** (d - 1 - j) * defects[(root + j) % d] for j in range(d)) for root in range(d)
    )
    if any(value % cofactor for value in numerators):
        return {"closed": False, "cofactor": cofactor}
    states = tuple(value // cofactor for value in numerators)
    if any(
        capital_u * states[(index + 1) % d] - capital_v * states[index] != denominator0 * defects[index]
        for index in range(d)
    ):
        raise ArithmeticError("RT-R6 outer recurrence failed")
    carries: list[int] = []
    for state, defect in zip(states, defects, strict=True):
        carry, remainder = divmod(state - defect, capital_u)
        if remainder:
            raise ArithmeticError("RT-R6 carry is nonintegral")
        carries.append(carry)
    if any(states[(index + 1) % d] - defects[index] != capital_v * carries[index] for index in range(d)) or sum(
        carries
    ):
        raise ArithmeticError("RT-R6 carry identities failed")
    nonzero_carries = sum(value != 0 for value in carries)
    return {
        "closed": True,
        "cofactor": cofactor,
        "states": states,
        "carries": tuple(carries),
        "constant": len(set(defects)) == 1,
        "nonzero_carries": nonzero_carries,
        "elementary_adjacent_carry": nonzero_carries == 2,
    }


def _summary_text(metadata: dict[str, object]) -> str:
    classification_name = Path(str(metadata["classification_path"])).name
    closed_name = Path(str(metadata["closed_path"])).name
    journal_name = Path(str(metadata["journal_path"])).name
    group_name = Path(str(metadata["group_path"])).name
    metadata_name = Path(str(metadata["metadata_path"])).name
    return f"""# RT Decorated Legal Carry And Lift-Image Screen

Date: 2026-07-22  
Status: {metadata["status"]}

- input sources: `{metadata["records"]}`
- cofactor-closed walks: `{metadata["closed_walks"]}`
- constant walks: `{metadata["constant_walks"]}`
- heterogeneous walks: `{metadata["heterogeneous_walks"]}`
- elementary adjacent-carry walks: `{metadata["elementary_carry_walks"]}`
- proper-power closed walks: `{metadata["proper_power_walks"]}`
- full obstruction zero: `{metadata["full_obstruction_zero"]}`
- fixed reduced-class groups: `{metadata["lift_groups"]}`
- groups whose realized cofactor image contains zero: `{metadata["lift_groups_containing_zero"]}`
- groups realizing more than one cofactor class: `{metadata["multi_image_groups"]}`
- construction failures: `{metadata["failures"]}`
- classifications: [`{classification_name}`]({classification_name})
- closed-walk certificates: [`{closed_name}`]({closed_name})
- lift-image journal: [`{journal_name}`]({journal_name})
- grouped lift images: [`{group_name}`]({group_name})
- metadata: [`{metadata_name}`]({metadata_name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

This is an exact first-pass RT-C10 classification on the RT-C9 language, not
the full legal reduced-block language.  A closed walk means the RT-R6
cofactor recurrence has an exact integral cyclic solution.  A realized lift
image is only the set supplied by records sharing the displayed vector of
reduced defect classes in this finite language.

The absence of a heterogeneous walk or a cofactor class outside this declared
language is not a theorem about arbitrary legal bridges.
"""


def run_probe(  # noqa: C901
    *, input_records: Path, output_prefix: Path, checkpoint_every: int, session_name: str, command: str
) -> dict[str, object]:
    """Run the bounded RT-C10 classifier on an RT-C9 record stream."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    classification_path = output_prefix.with_name(output_prefix.name + "_classifications.csv")
    closed_path = output_prefix.with_name(output_prefix.name + "_closed_walks.jsonl")
    journal_path = output_prefix.with_name(output_prefix.name + "_lift_journal.jsonl")
    group_path = output_prefix.with_name(output_prefix.name + "_lift_groups.jsonl")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (
        classification_path,
        closed_path,
        journal_path,
        group_path,
        failure_path,
        metadata_path,
        summary_path,
    ):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    metadata: dict[str, object] = {
        "status": "running",
        "records": 0,
        "closed_walks": 0,
        "constant_walks": 0,
        "heterogeneous_walks": 0,
        "elementary_carry_walks": 0,
        "proper_power_walks": 0,
        "full_obstruction_zero": 0,
        "lift_groups": 0,
        "lift_groups_containing_zero": 0,
        "multi_image_groups": 0,
        "failures": 0,
        "input_records": str(input_records),
        "classification_path": str(classification_path),
        "closed_path": str(closed_path),
        "journal_path": str(journal_path),
        "group_path": str(group_path),
        "failure_path": str(failure_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    lift_images: dict[tuple[int, int, int, tuple[int, ...]], set[int]] = defaultdict(set)
    lift_counts: dict[tuple[int, int, int, tuple[int, ...]], int] = defaultdict(int)

    def checkpoint() -> None:
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    fields = (
        "index",
        "case",
        "n",
        "u",
        "d",
        "closed",
        "constant",
        "least_block_period",
        "cofactor_class",
        "obstruction_class",
    )
    with (
        input_records.open(encoding="utf-8") as input_handle,
        classification_path.open("x", newline="", encoding="utf-8") as classification_handle,
        closed_path.open("x", encoding="utf-8") as closed_handle,
        journal_path.open("x", encoding="utf-8") as journal_handle,
        failure_path.open("x", encoding="utf-8") as failure_handle,
    ):
        writer = csv.DictWriter(classification_handle, fieldnames=fields)
        writer.writeheader()
        checkpoint()
        for index, line in enumerate(input_handle):
            try:
                record = json.loads(line)
                defects = tuple(int(value) for value in record["block_defects"])
                blocks = tuple(tuple(int(value) for value in block) for block in record["blocks"])
                solution = carry_solution(
                    capital_u=1 << int(record["n0"]),
                    capital_v=3 ** int(record["u0"]),
                    defects=defects,
                )
                period = least_period(blocks)
                closed = bool(solution["closed"])
                constant = bool(solution.get("constant", False))
                if closed:
                    metadata["closed_walks"] = int(metadata["closed_walks"]) + 1
                    metadata["constant_walks" if constant else "heterogeneous_walks"] = (
                        int(metadata["constant_walks" if constant else "heterogeneous_walks"]) + 1
                    )
                    if solution["elementary_adjacent_carry"]:
                        metadata["elementary_carry_walks"] = int(metadata["elementary_carry_walks"]) + 1
                    if period < len(blocks):
                        metadata["proper_power_walks"] = int(metadata["proper_power_walks"]) + 1
                    closed_handle.write(
                        json.dumps(
                            {
                                "index": index,
                                "case": record["case"],
                                "n": record["n"],
                                "u": record["u"],
                                "blocks": blocks,
                                "block_defects": defects,
                                "least_block_period": period,
                                **solution,
                            },
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                if int(record["obstruction_class_mod_D"]) == 0:
                    metadata["full_obstruction_zero"] = int(metadata["full_obstruction_zero"]) + 1
                reduced_classes = tuple(value % int(record["D0"]) for value in defects)
                group_key = (int(record["n0"]), int(record["u0"]), len(defects), reduced_classes)
                cofactor_class = int(record["cofactor_defect_class_mod_Sd"])
                lift_images[group_key].add(cofactor_class)
                lift_counts[group_key] += 1
                journal_handle.write(
                    json.dumps(
                        {
                            "index": index,
                            "group": group_key,
                            "cofactor_class": cofactor_class,
                        },
                        separators=(",", ":"),
                    )
                    + "\n"
                )
                writer.writerow(
                    {
                        "index": index,
                        "case": record["case"],
                        "n": record["n"],
                        "u": record["u"],
                        "d": record["d"],
                        "closed": int(closed),
                        "constant": int(constant),
                        "least_block_period": period,
                        "cofactor_class": cofactor_class,
                        "obstruction_class": record["obstruction_class_mod_D"],
                    }
                )
                metadata["records"] = int(metadata["records"]) + 1
            except Exception as error:  # noqa: BLE001 - retain exact failed record
                metadata["failures"] = int(metadata["failures"]) + 1
                failure_handle.write(
                    json.dumps(
                        {"index": index, "error": f"{type(error).__name__}: {error}"},
                        separators=(",", ":"),
                    )
                    + "\n"
                )
            if (index + 1) % checkpoint_every == 0:
                classification_handle.flush()
                closed_handle.flush()
                journal_handle.flush()
                failure_handle.flush()
                checkpoint()
                print(
                    f"[progress] attempted={index + 1} records={metadata['records']} "
                    f"closed={metadata['closed_walks']} failures={metadata['failures']}",
                    flush=True,
                )

    with group_path.open("x", encoding="utf-8") as group_handle:
        for key in sorted(lift_images):
            n0, u0, d, reduced_classes = key
            image = sorted(lift_images[key])
            group_handle.write(
                json.dumps(
                    {
                        "n0": n0,
                        "u0": u0,
                        "d": d,
                        "reduced_class_vector": reduced_classes,
                        "source_count": lift_counts[key],
                        "realized_cofactor_image": image,
                        "contains_zero": 0 in image,
                    },
                    separators=(",", ":"),
                )
                + "\n"
            )
    metadata["lift_groups"] = len(lift_images)
    metadata["lift_groups_containing_zero"] = sum(0 in image for image in lift_images.values())
    metadata["multi_image_groups"] = sum(len(image) > 1 for image in lift_images.values())
    metadata["status"] = "complete exact bounded carry/lift-image screen"
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    checkpoint()
    print(
        f"[summary] records={metadata['records']} closed={metadata['closed_walks']} "
        f"heterogeneous={metadata['heterogeneous_walks']} groups={metadata['lift_groups']}",
        flush=True,
    )
    return metadata


def main() -> None:
    """Parse arguments and run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-records", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_rt_legal_carry_graph.py "
        f"--input-records {args.input_records} --output-prefix {args.output_prefix} "
        f"--checkpoint-every {args.checkpoint_every} --session-name {args.session_name}"
    )
    run_probe(
        input_records=args.input_records,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
