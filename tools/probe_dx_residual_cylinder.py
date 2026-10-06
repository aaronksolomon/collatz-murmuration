"""Construct covered subcylinders in every finite ternary unit address."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import defaultdict
from dataclasses import asdict
from pathlib import Path

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_prefix_cover import cylinder_step
from tools.probe_dx_preimage_cover import PreimageMap
from tools.probe_dx_preimage_finite import lower_survives


def precision_allowance(k: int) -> int:
    if k < 1:
        raise ValueError("positive ternary precision required")
    m = 0
    while 3 ** (k + m) <= 1 << (4 * k - 2 + m):
        m += 1
    return m


def covered_refinement(address: int, k: int) -> tuple[PreimageMap, int, int]:
    if k < 1 or not 0 < address < 3**k or address % 3 == 0:
        raise ValueError("a least positive unit address is required")
    reverse: list[int] = []
    residue = address
    q = 0
    for remaining in range(k, 0, -1):
        exponent = 1 if residue % 3 == 2 else 2
        ancestor = ((1 << exponent) * residue - 1) // 3
        if remaining > 1 and ancestor % 3 == 0:
            exponent += 2
            ancestor = ((1 << exponent) * residue - 1) // 3
        reverse.extend([0] * (exponent - 1) + [1])
        q += 1
        if 3**q > 1 << len(reverse):
            break
        residue = ancestor % (3 ** (remaining - 1))
    while 3**q <= 1 << len(reverse):
        reverse.append(1)
        q += 1
    word = "".join(str(bit) for bit in reversed(reverse))
    entrance = endpoint = weight = 0
    for j, bit in enumerate(word):
        entrance, endpoint, weight = cylinder_step(j, entrance, endpoint, weight, int(bit))
        if 3**weight <= 1 << (j + 1):
            raise ArithmeticError("reversed first crossing is not universal")
    mapping = PreimageMap(word, weight, entrance, endpoint)
    if (endpoint - address) % (3 ** min(k, weight)):
        raise ArithmeticError("constructed image misses the prescribed cylinder")
    precision = max(k, weight)
    subresidue = address if k >= weight else endpoint
    allowance = precision_allowance(k)
    if precision > k + allowance or len(word) > 4 * k - 2 + allowance:
        raise ArithmeticError("linear precision/length bound violated")
    return mapping, precision, subresidue


def mixed_witness(mapping: PreimageMap, precision: int, residue: int, dyadic: int, bits: int) -> dict:
    if bits < 2 or not 0 <= dyadic < 1 << bits or dyadic % 4 != 3:
        raise ValueError("a positive 3 mod 4 binary cylinder is required")
    modulus = 3**precision
    target = residue + modulus * (((dyadic - residue) * pow(modulus, -1, 1 << bits)) % (1 << bits))
    parent = mapping.ancestor(target)
    if parent is None:
        raise ArithmeticError("positive CRT witness lacks the constructed ancestor")
    state = parent
    for bit in mapping.word:
        if state % 2 != int(bit):
            raise ArithmeticError("constructed ancestor parity mismatch")
        state = (3 * state + 1) // 2 if bit == "1" else state // 2
    if state != target or not 0 < parent < target <= (1 << bits) * modulus:
        raise ArithmeticError("constructed ancestor endpoint/size mismatch")
    return dict(target=target, parent=parent, dyadic=dyadic, binary_bits=bits)


def bank_remainders(output: Stream, handle) -> bool:  # noqa: C901 -- independent streamed source/edge/target audits
    """Audit exact saved banks; counts overestimate unions when paths overlap."""
    for run in ("DX-Q0-01", "DX-Q0-02"):
        path = Path("working_data/direct_exclusion") / run
        totals: dict[tuple[int, int, int], dict] = defaultdict(lambda: defaultdict(int))
        with (path / "sources.jsonl").open() as source:
            for index, line in enumerate(source, 1):
                row = json.loads(line)
                if row["status"] != "complete" or not row["upward_stop"]:
                    raise ArithmeticError("remainder audit requires complete source banks")
                for cutoff in (24, 48, 96):
                    item = totals[row["n"], row["bits"], cutoff]
                    item["sources"] += 1
                    item["stopping_tail_bound"] += max(0, row["upward_stop"] - cutoff - 1)
                if index % 4096 == 0:
                    output.event("remainder_sources", run=run, processed=index)
                    if time.monotonic() - output.start >= 60:
                        return False
        with (path / "edges.csv").open() as source:
            for index, row in enumerate(csv.DictReader(source), 1):
                for cutoff in (24, 48, 96):
                    if int(row["depth"]) > cutoff:
                        totals[int(row["n"]), int(row["bits"]), cutoff]["late_first_edges"] += 1
                if index % 4096 == 0:
                    output.event("remainder_edges", run=run, processed=index)
                    if time.monotonic() - output.start >= 60:
                        return False
        with (path / "rows.csv").open() as source:
            for index, row in enumerate(csv.DictReader(source), 1):
                for cutoff in (24, 48, 96):
                    if int(row["first_ancestor_depth"]) > cutoff:
                        totals[int(row["n"]), int(row["bits"]), cutoff]["late_only_targets"] += 1
                if index % 4096 == 0:
                    output.event("remainder_targets", run=run, processed=index)
                    if time.monotonic() - output.start >= 60:
                        return False
        for (n, bits, cutoff), counts in sorted(totals.items()):
            if not counts["late_only_targets"] <= counts["late_first_edges"] <= counts["stopping_tail_bound"]:
                raise ArithmeticError("invalid remainder ordering")
            row = dict(run=run, n=n, bits=bits, cutoff=cutoff, **counts)
            handle.write(json.dumps(row) + "\n")
            handle.flush()
            output.event("remainder_done", **row)
    return True


def main() -> None:  # noqa: C901 -- finite levels, mixed controls and separate capped remainder phase
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = Stream(args.output, {"schema": "dx-residual-cylinder-v1", "max_precision": 8, "seconds": 60})
    status = "complete"
    try:
        binary = [x for x in range(3, 256, 4) if lower_survives(x, 8, 100, 63)]
        with (
            (args.output / "attempts.jsonl").open("x") as attempts,
            (args.output / "mixed.jsonl").open("x") as mixed,
            (args.output / "summary.jsonl").open("x") as summary,
            (args.output / "remainders.jsonl").open("x") as remainders,
        ):
            for k in range(1, 9):
                count = mixed_count = escaped = max_depth = max_precision = 0
                for address in range(1, 3**k):
                    if address % 3 == 0:
                        continue
                    attempts.write(json.dumps(dict(k=k, address=address)) + "\n")
                    attempts.flush()
                    if time.monotonic() - output.start >= 60:
                        status = "time_cap"
                        return
                    mapping, precision, residue = covered_refinement(address, k)
                    witness = mixed_witness(mapping, precision, residue, 3, 2)
                    output.emit(
                        dict(
                            k=k, address=address, precision=precision, subresidue=residue, **asdict(mapping), **witness
                        )
                    )
                    count += 1
                    max_depth = max(max_depth, mapping.depth)
                    max_precision = max(max_precision, precision)
                    if k <= 4:
                        for dyadic in binary:
                            witness = mixed_witness(mapping, precision, residue, dyadic, 8)
                            if not lower_survives(witness["target"], 8, 100, 63):
                                raise ArithmeticError("mixed witness lost its legal forward prefix")
                            mixed.write(json.dumps(dict(k=k, address=address, precision=precision, **witness)) + "\n")
                            mixed_count += 1
                            escaped += witness["target"] >= 256
                        mixed.flush()
                    if count % 128 == 0:
                        output.event("progress", k=k, addresses=count, mixed=mixed_count)
                row = dict(
                    k=k,
                    addresses=count,
                    mixed=mixed_count,
                    escaped_window=escaped,
                    max_depth=max_depth,
                    max_precision=max_precision,
                )
                summary.write(json.dumps(row) + "\n")
                summary.flush()
                output.event("level_done", **row)
            if not bank_remainders(output, remainders):
                status = "time_cap"
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
