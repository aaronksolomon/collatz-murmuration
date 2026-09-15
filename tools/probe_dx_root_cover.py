"""Stream disjoint candidate-root covers by first forbidden canonical prefixes."""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_dx_family_lab import Row, Stream
from tools.probe_dx_prefix_cover import (
    canonical_root_cylinder,
    cylinder_step,
    interval_count,
    interval_first,
    legal_prefix,
    root_interval,
    selected_rows,
)


def root_count(depth: int, residue: int, lower: int, upper: int, omit_three: bool) -> int:
    effective = canonical_root_cylinder(depth, residue)
    if effective is None:
        return 0
    entrance, modulus = effective
    count = interval_count(entrance, modulus, lower, upper)
    if omit_three:
        ternary_lift = entrance + modulus * (-entrance * pow(modulus, -1, 3) % 3)
        count -= interval_count(ternary_lift, 3 * modulus, lower, upper)
    return count


def first_root(depth: int, residue: int, lower: int, omit_three: bool) -> int:
    effective = canonical_root_cylinder(depth, residue)
    if effective is None:
        raise ValueError("empty canonical entrance class")
    entrance, modulus = effective
    first = interval_first(entrance, modulus, lower)
    return first + modulus if omit_three and first % 3 == 0 else first


@dataclass(frozen=True)
class Node:
    bits: str
    residue: int
    endpoint: int
    weight: int
    count: int
    pinned_at: int | None


def forbidden_reason(row: Row, depth: int, weight: int) -> str:
    if row.n * weight < row.u * depth:
        return "deadline"
    if not legal_prefix(row.n, row.u, depth, weight):
        return "weight"
    return ""


class RootOutput:
    def __init__(self, base: Path, args: dict[str, Any]):
        self.stream = Stream(base, {**args, "schema": "dx-root-cover-v1"})
        self.checkpoints = (base / "frontier.jsonl").open("x")
        self.summaries = (base / "summary.jsonl").open("x")

    def checkpoint(self, row: Row, mode: str, pending: list[Node], processed: int, covered: int) -> None:
        record = dict(
            n=row.n,
            u=row.u,
            mode=mode,
            processed=processed,
            covered=covered,
            pending=[asdict(node) for node in pending],
        )
        self.checkpoints.write(json.dumps(record) + "\n")
        self.checkpoints.flush()
        self.stream.event(
            "checkpoint",
            n=row.n,
            u=row.u,
            mode=mode,
            processed=processed,
            covered=covered,
            pending_roots=sum(node.count for node in pending),
        )

    def finish(self, record: dict[str, Any]) -> None:
        self.summaries.write(json.dumps(record) + "\n")
        self.summaries.flush()
        self.stream.event("row_done", **record)

    def close(self, status: str) -> None:
        self.checkpoints.close()
        self.summaries.close()
        self.stream.close(status)


def run_row(  # noqa: C901 -- exact cover accounting and explicit terminal dispositions
    row: Row,
    omit_three: bool,
    output: RootOutput,
    deadline: float,
    max_nodes: int,
) -> dict[str, Any]:
    lower, upper = root_interval(row)
    initial = root_count(0, 0, lower, upper, False)
    eligible = root_count(0, 0, lower, upper, omit_three)
    mode = "nonmultiples3" if omit_three else "all"
    pending = [Node("", 0, 0, 0, eligible, 0 if eligible == 1 else None)] if eligible else []
    processed = covered = certificates = singleton_leaves = collective_mass = max_depth = 0
    pinned_roots = 0
    status = "closed"
    output.checkpoint(row, mode, pending, processed, covered)
    while pending:
        if processed >= max_nodes or time.monotonic() >= deadline:
            status = "node_cap" if processed >= max_nodes else "time_cap"
            break
        node = pending.pop()
        depth = len(node.bits)
        reason = forbidden_reason(row, depth, node.weight)
        first = first_root(depth, node.residue, lower, omit_three)
        if node.pinned_at == depth:
            pinned_roots += 1
        apparent_return = False
        children = []
        if not reason and depth == row.n:
            numerator = (1 << depth) * node.endpoint - 3**node.weight * node.residue
            fixed, remainder = divmod(numerator, row.d)
            apparent_return = (
                remainder == 0
                and lower <= fixed <= upper
                and fixed % 4 == 3
                and (fixed - node.residue) % (1 << depth) == 0
                and (not omit_three or fixed % 3 != 0)
            )
            reason = "apparent_return" if apparent_return else "nonreturn"
        if not reason:
            for bit in (0, 1):
                residue, endpoint, weight = cylinder_step(depth, node.residue, node.endpoint, node.weight, bit)
                count = root_count(depth + 1, residue, lower, upper, omit_three)
                if count:
                    pinned = node.pinned_at if node.pinned_at is not None else depth + 1 if count == 1 else None
                    children.append(Node(node.bits + str(bit), residue, endpoint, weight, count, pinned))
            if sum(child.count for child in children) != node.count:
                raise ArithmeticError("child root populations fail conservation")
            pending.extend(reversed(children))
        else:
            covered += node.count
            certificates += 1
            singleton_leaves += node.count == 1
            collective_mass += node.count if node.count > 1 else 0
        processed += 1
        max_depth = max(max_depth, depth)
        output.stream.emit(
            dict(
                n=row.n,
                u=row.u,
                mode=mode,
                root_lower=lower,
                root_upper=upper,
                node=processed,
                depth=depth,
                prefix=node.bits,
                weight=node.weight,
                residue=node.residue,
                endpoint=node.endpoint,
                root_count=node.count,
                first_root=first,
                pinned_at=node.pinned_at,
                reason=reason or "split",
                covered_roots=covered,
                pending_roots=eligible - covered,
            )
        )
        if apparent_return:
            output.checkpoint(row, mode, pending, processed, covered)
            output.stream.event("apparent_return", n=row.n, u=row.u, root=fixed, prefix=node.bits)
            raise ArithmeticError("apparent integral cycle persisted; independent audit required")
        if processed % 256 == 0:
            output.checkpoint(row, mode, pending, processed, covered)
    output.checkpoint(row, mode, pending, processed, covered)
    unresolved = sum(node.count for node in pending)
    if covered + unresolved != eligible:
        raise ArithmeticError("terminal cover and frontier fail conservation")
    record = dict(
        n=row.n,
        u=row.u,
        mode=mode,
        status=status,
        initial_roots=initial,
        eligible_roots=eligible,
        arithmetic_removed=initial - eligible,
        covered_roots=covered,
        unresolved_roots=unresolved,
        processed_nodes=processed,
        certificates=certificates,
        singleton_certificates=singleton_leaves,
        collective_certificates=certificates - singleton_leaves,
        collective_root_mass=collective_mass,
        pinned_roots=pinned_roots,
        max_depth=max_depth,
    )
    output.finish(record)
    return record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--rows", default="")
    parser.add_argument("--n-min", type=int)
    parser.add_argument("--n-max", type=int)
    parser.add_argument("--seconds", type=int, default=300)
    parser.add_argument("--max-nodes", type=int, default=1000000)
    args = parser.parse_args()
    if args.seconds < 1 or args.max_nodes < 1:
        raise ValueError("positive resource ceilings required")
    rows = selected_rows(args.rows, args.n_min, args.n_max)
    output = RootOutput(args.output, {key: str(value) for key, value in vars(args).items()})
    deadline = time.monotonic() + args.seconds
    status = "complete"
    try:
        for row in rows:
            for omit_three in (False, True):
                record = run_row(row, omit_three, output, deadline, args.max_nodes)
                if record["status"] != "closed":
                    status = "partial"
                if time.monotonic() >= deadline:
                    return
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
