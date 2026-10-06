"""Stream exact integer-root parity-cylinder covers of canonical legal rows.

The completion dynamic program counts legal word families without enumerating
their members. Prefix rejection uses only the canonical-root interval, the
known canonical entrance class x = 3 mod 4, and its parity cylinder.
Root-pinned cylinders are explicitly reconstructive, including at depth zero. Matching
all parity bits does not itself imply periodicity; final endpoints are audited
separately.
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_dx_family_lab import Row, Stream, row_panel


def cylinder_step(length: int, residue: int, endpoint: int, weight: int, bit: int) -> tuple[int, int, int]:
    """Lift a parity cylinder by one bit; return residue, endpoint, weight.

    The input encodes T_P(residue + 2**length * k) = endpoint + 3**weight * k.
    Residues always use the least nonnegative representative.
    """
    if length < 0 or not 0 <= residue < 1 << length or endpoint < 0 or not 0 <= weight <= length:
        raise ValueError("invalid parity cylinder")
    if bit not in (0, 1):
        raise ValueError("parity bit must be zero or one")
    if endpoint % 2 != bit:
        residue += 1 << length
        endpoint += 3**weight
    endpoint = (3 * endpoint + 1) // 2 if bit else endpoint // 2
    return residue, endpoint, weight + bit


def interval_count(residue: int, modulus: int, lower: int, upper: int) -> int:
    """Count integers in [lower, upper] congruent to residue modulo modulus."""
    if modulus < 1:
        raise ValueError("positive modulus required")
    if lower > upper:
        return 0
    return max(0, (upper - residue) // modulus - (lower - 1 - residue) // modulus)


def interval_first(residue: int, modulus: int, lower: int) -> int:
    if modulus < 1:
        raise ValueError("positive modulus required")
    return lower + (residue - lower) % modulus


def canonical_root_cylinder(length: int, residue: int) -> tuple[int, int] | None:
    """Intersect a parity cylinder with the already-known canonical prefix 11.

    Return the effective root residue/modulus, or None for an incompatible
    cylinder. The original parity modulus must still be used for its affine
    endpoint formula.
    """
    if length < 0 or not 0 <= residue < 1 << length:
        raise ValueError("invalid parity cylinder")
    modulus = 1 << length
    if (residue - 3) % min(modulus, 4):
        return None
    return (3, 4) if length < 2 else (residue, modulus)


def canonical_root_count(length: int, residue: int, lower: int, upper: int) -> int:
    effective = canonical_root_cylinder(length, residue)
    return interval_count(*effective, lower, upper) if effective is not None else 0


def legal_prefix(n: int, u: int, length: int, weight: int) -> bool:
    """Whether a prefix state can lie on a legal weight-u canonical word."""
    return 0 <= length <= n and max(0, u - (n - length)) <= weight <= min(u, length) and n * weight >= length * u


def completion_table(row: Row, check: Callable[[], None] | None = None) -> list[list[int]]:
    """C[b][q]: number of legal completions of a legal prefix with b bits/q ones."""
    counts = [[0] * (row.u + 1) for _ in range(row.n + 1)]
    counts[row.n][row.u] = 1
    for length in range(row.n - 1, -1, -1):
        if check is not None:
            check()
        lower = max((length * row.u + row.n - 1) // row.n, row.u - row.n + length)
        for weight in range(lower, min(row.u, length) + 1):
            counts[length][weight] = counts[length + 1][weight]
            if weight < row.u:
                counts[length][weight] += counts[length + 1][weight + 1]
    expected = math.comb(row.n, row.u) // row.n
    if counts[0][0] != expected:
        raise ArithmeticError("completion recurrence disagrees with rational Catalan count")
    return counts


def prefix_population(row: Row, completions: list[list[int]]) -> list[int]:
    """Count distinct legal prefixes at each depth, not their full completions."""
    previous = [0] * (row.u + 1)
    previous[0] = 1
    totals = [1]
    for length in range(1, row.n + 1):
        current = [0] * (row.u + 1)
        for weight in range(row.u + 1):
            if completions[length][weight]:
                current[weight] = previous[weight] + (previous[weight - 1] if weight else 0)
        totals.append(sum(current))
        previous = current
    return totals


def root_interval(row: Row) -> tuple[int, int]:
    lower_numerator = 3**row.u - 2**row.u
    return max(1, -(-lower_numerator // row.d)), row.root.numerator // row.root.denominator


def selected_rows(explicit: str, n_min: int | None, n_max: int | None) -> list[Row]:
    """Explicit rows followed by the exact nearest-upper coprime panel, deduplicated."""
    if (n_min is None) != (n_max is None):
        raise ValueError("--n-min and --n-max must be supplied together")
    rows = [Row(*(int(value) for value in item.split(":"))) for item in explicit.split(",") if item.strip()]
    if n_min is not None:
        rows.extend(row for row, _record in row_panel(n_min, n_max))
    if not rows:
        raise ValueError("at least one explicit row or a nonempty row panel is required")
    return list(dict.fromkeys(rows))


@dataclass(frozen=True)
class Prefix:
    bits: str
    residue: int
    endpoint: int
    weight: int
    candidates: int
    completions: int


class LimitReached(RuntimeError):
    """A declared run resource ceiling was reached."""


class ApparentCycleError(ArithmeticError):
    """An endpoint match has been persisted and requires independent audit."""


class PrefixOutput:
    """Per-node durable witnesses plus the shared depth/heartbeat stream."""

    fields = (
        "n",
        "u",
        "depth",
        "prefix",
        "weight",
        "residue",
        "modulus",
        "effective_root_residue",
        "effective_root_modulus",
        "endpoint",
        "root_lower",
        "root_upper",
        "candidate_count",
        "completion_count",
        "root_pinned",
        "candidate_first",
        "candidate_last",
        "parent_candidate_count",
        "parent_root_pinned",
        "kind",
        "cycle_hits",
    )

    def __init__(self, base: Path, args: dict[str, Any]):
        self.stream = Stream(base, {**args, "schema": "dx-prefix-v2", "root_residue": 3, "root_modulus": 4})
        self.handles = {
            kind: (base / filename).open("x", newline="")
            for kind, filename in (("survivor", "prefixes.csv"), ("pruned", "pruned.csv"))
        }
        self.writers = {kind: csv.DictWriter(handle, fieldnames=self.fields) for kind, handle in self.handles.items()}
        for kind, writer in self.writers.items():
            writer.writeheader()
            self.handles[kind].flush()

    def node(
        self,
        row: Row,
        prefix: Prefix,
        lower: int,
        upper: int,
        kind: str,
        parent_candidates: int | None = None,
    ) -> int:
        depth = len(prefix.bits)
        modulus = 1 << depth
        effective = canonical_root_cylinder(depth, prefix.residue)
        root_residue, root_modulus = effective if effective is not None else (None, None)
        if prefix.candidates != canonical_root_count(depth, prefix.residue, lower, upper):
            raise ArithmeticError("stored candidate count disagrees with canonical root cylinder")
        first = interval_first(root_residue, root_modulus, lower) if prefix.candidates else None
        last = first + (prefix.candidates - 1) * root_modulus if first is not None else None
        hits = 0
        if len(prefix.bits) == row.n and first is not None:
            # Endpoint audit is deliberately separate from cylinder acceptance.
            for candidate in range(first, last + 1, root_modulus):
                quotient = (candidate - prefix.residue) // modulus
                hits += prefix.endpoint + 3**prefix.weight * quotient == candidate
        self.writers[kind].writerow(
            dict(
                n=row.n,
                u=row.u,
                depth=len(prefix.bits),
                prefix=prefix.bits,
                weight=prefix.weight,
                residue=prefix.residue,
                modulus=modulus,
                effective_root_residue=root_residue,
                effective_root_modulus=root_modulus,
                endpoint=prefix.endpoint,
                root_lower=lower,
                root_upper=upper,
                candidate_count=prefix.candidates,
                completion_count=prefix.completions,
                root_pinned=prefix.candidates == 1,
                candidate_first=first,
                candidate_last=last,
                parent_candidate_count=parent_candidates,
                parent_root_pinned=parent_candidates == 1 if parent_candidates is not None else None,
                kind=kind,
                cycle_hits=hits,
            )
        )
        self.handles[kind].flush()
        if hits:
            self.stream.event(
                "apparent_cycle",
                n=row.n,
                u=row.u,
                prefix=prefix.bits,
                residue=prefix.residue,
                endpoint=prefix.endpoint,
                candidate_first=first,
                candidate_last=last,
                cycle_hits=hits,
            )
            raise ApparentCycleError("durable endpoint-match witness requires independent audit")
        return hits

    def close(self, status: str) -> None:
        for handle in self.handles.values():
            handle.close()
        self.stream.close(status)


def depth_record(
    row: Row,
    depth: int,
    total_prefixes: int | None,
    frontier: list[Prefix],
    pending: list[Prefix],
    rejected: int,
    nodes: int,
    lower: int,
    upper: int,
    status: str,
    cycle_hits: int,
) -> dict[str, Any]:
    """Pending parents occur only in an incomplete depth; never mix their counts."""
    surviving = sum(prefix.completions for prefix in frontier)
    pending_completions = sum(prefix.completions for prefix in pending)
    return dict(
        n=row.n,
        u=row.u,
        D=row.d,
        depth=depth,
        status=status,
        root_lower=lower,
        root_upper=upper,
        total_legal_words=math.comb(row.n, row.u) // row.n,
        total_legal_prefixes=total_prefixes,
        visited_nodes=nodes,
        surviving_prefixes=len(frontier),
        surviving_completions=surviving,
        surviving_root_incidences=sum(prefix.candidates for prefix in frontier),
        root_pinned_prefixes=sum(prefix.candidates == 1 for prefix in frontier),
        root_pinned_completions=sum(prefix.completions for prefix in frontier if prefix.candidates == 1),
        multiple_root_prefixes=sum(prefix.candidates > 1 for prefix in frontier),
        unexpanded_parents=len(pending),
        unexpanded_completions=pending_completions,
        unresolved_completions=surviving + pending_completions,
        cumulative_pruned_completions=rejected,
        fullword_cylinder_survivors=len(frontier) if depth == row.n and not pending else None,
        cycle_hits=cycle_hits,
    )


def run_row(  # noqa: C901 -- explicit streamed finite-state outcome tree
    row: Row,
    output: PrefixOutput,
    *,
    deadline: float,
    max_nodes: int,
    max_root_candidates: int,
    max_dp_cells: int,
) -> str:
    lower, upper = root_interval(row)
    total = math.comb(row.n, row.u) // row.n
    candidates = canonical_root_count(0, 0, lower, upper)
    root = Prefix("", 0, 0, 0, candidates, total)
    output.stream.event("row_start", n=row.n, u=row.u, root_lower=lower, root_upper=upper)
    if candidates == 0:
        output.node(row, root, lower, upper, "pruned")
        output.stream.emit(depth_record(row, 0, 1, [], [], total, 1, lower, upper, "root_class_empty", 0))
        return "complete"
    if candidates > max_root_candidates or (row.n + 1) * (row.u + 1) > max_dp_cells:
        status = "root_cap" if candidates > max_root_candidates else "dp_cell_cap"
        output.node(row, root, lower, upper, "survivor")
        output.stream.emit(depth_record(row, 0, 1, [root], [], 0, 1, lower, upper, status, 0))
        return status

    def check_time() -> None:
        if time.monotonic() >= deadline:
            raise LimitReached("time_cap")

    output.node(row, root, lower, upper, "survivor")
    try:
        completions = completion_table(row, check_time)
        populations = prefix_population(row, completions)
    except LimitReached:
        output.stream.emit(depth_record(row, 0, 1, [root], [], 0, 1, lower, upper, "time_cap", 0))
        return "time_cap"
    frontier = [root]
    nodes, rejected, cycle_hits = 1, 0, 0
    output.stream.emit(depth_record(row, 0, 1, frontier, [], rejected, nodes, lower, upper, "depth_complete", 0))
    for depth in range(1, row.n + 1):
        children: list[Prefix] = []
        for index, prefix in enumerate(frontier):
            status = "time_cap" if time.monotonic() >= deadline else "node_cap" if nodes + 2 > max_nodes else None
            if status is not None:
                output.stream.emit(
                    depth_record(
                        row,
                        depth,
                        populations[depth],
                        children,
                        frontier[index:],
                        rejected,
                        nodes,
                        lower,
                        upper,
                        status,
                        cycle_hits,
                    )
                )
                return status
            for bit in (0, 1):
                weight = prefix.weight + bit
                count = completions[depth][weight] if weight <= row.u else 0
                if count == 0:
                    continue
                residue, endpoint, weight = cylinder_step(
                    depth - 1,
                    prefix.residue,
                    prefix.endpoint,
                    prefix.weight,
                    bit,
                )
                count_roots = canonical_root_count(depth, residue, lower, upper)
                child = Prefix(prefix.bits + str(bit), residue, endpoint, weight, count_roots, count)
                nodes += 1
                if count_roots:
                    children.append(child)
                    cycle_hits += output.node(row, child, lower, upper, "survivor", prefix.candidates)
                else:
                    rejected += count
                    output.node(row, child, lower, upper, "pruned", prefix.candidates)
        frontier = children
        if rejected + sum(prefix.completions for prefix in frontier) != total:
            raise ArithmeticError("prefix cover does not partition the legal row")
        status = "cylinder_closed" if not frontier else "full_depth" if depth == row.n else "depth_complete"
        output.stream.emit(
            depth_record(
                row,
                depth,
                populations[depth],
                frontier,
                [],
                rejected,
                nodes,
                lower,
                upper,
                status,
                cycle_hits,
            )
        )
        output.stream.event("depth", n=row.n, u=row.u, depth=depth, surviving=len(frontier), pruned_words=rejected)
        if not frontier:
            return "complete"
    return "complete"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default="", help="comma-separated n:u pairs")
    parser.add_argument("--n-min", type=int, help="append nearest-upper coprime rows from this n")
    parser.add_argument("--n-max", type=int, help="inclusive appended row-panel maximum n")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seconds", type=float, default=600)
    parser.add_argument("--max-nodes", type=int, default=2_000_000)
    parser.add_argument("--max-root-candidates", type=int, default=100_000)
    parser.add_argument("--max-dp-cells", type=int, default=2_000_000)
    args = parser.parse_args()
    if args.seconds <= 0 or min(args.max_nodes, args.max_root_candidates, args.max_dp_cells) < 1:
        parser.error("all resource ceilings must be positive")
    try:
        rows = selected_rows(args.rows, args.n_min, args.n_max)
    except ValueError as error:
        parser.error(str(error))
    output = PrefixOutput(args.output, {**vars(args), "output": str(args.output)})
    deadline = time.monotonic() + args.seconds
    status = "complete"
    try:
        for row in rows:
            disposition = run_row(
                row,
                output,
                deadline=deadline,
                max_nodes=args.max_nodes,
                max_root_candidates=args.max_root_candidates,
                max_dp_cells=args.max_dp_cells,
            )
            output.stream.event("row_done", n=row.n, u=row.u, disposition=disposition)
            if disposition != "complete":
                status = "partial"
            if disposition == "time_cap":
                break
    except KeyboardInterrupt:
        status = "interrupted"
    except Exception:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
