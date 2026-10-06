"""Exact R32 support-budget and quarter-contact routing diagnostic.

For each positive-denominator IA AB row, the probe records the exact R32
weighted-support budget, minimum legal support weights through a fixed rank,
and the existing R18--R19 scalar classifier at the lower and upper mechanical
contacts bracketing ``ceil(n/4)``.  It does not assert that either contact is
the unproved F8-to-R21 quarter interface.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from collatz.christoffel import mechanical_ab_numerator
from tools.probe_ia_contact_cut import ContactCutRecord, contact_cut_record
from tools.probe_ia_width_band import VERIFIED_BASIN, positive_ab_rows


@dataclass(frozen=True)
class QuarterRoutingRecord:
    n: int
    u: int
    z: int
    quarter_target: int
    contact_side: str
    k: int
    cut_b: int
    cut_offset: int
    basin_width_numerator: int
    weighted_support_budget: int
    crude_support_cap: int
    minimum_legal_weight_rank_1: int
    minimum_legal_weight_rank_2: int
    minimum_legal_weight_rank_3: int
    minimum_legal_weight_rank_4: int
    first_weight_excluded_rank: int
    support_route: str
    pinned_loss_k: int
    loss_v2: int
    forced_phase: int
    forced_phase_eligible: bool
    local_support_cap: int
    rank_one_exact: bool
    passes_basin: bool
    passes_cap: bool
    passes_prefix_range: bool
    disposition: str


def ceil_div(numerator: int, denominator: int) -> int:
    return -(-numerator // denominator)


def support_cap(width_numerator: int, baseline: int) -> int:
    """Largest integer ``s`` allowed by ``s < 4*width/baseline``."""
    if width_numerator < 0:
        return -1
    return max(0, ceil_div(4 * width_numerator, baseline) - 1)


def mechanical_weights(n: int, u: int) -> tuple[int, ...]:
    z = n - u
    return tuple(2 ** (t + (t * z) // u) * 3 ** (u - 1 - t) for t in range(u))


def minimum_legal_support_weights(n: int, u: int, max_rank: int) -> tuple[int, ...]:
    """Return exact minimum ``sum omega_t`` for legal supports of ranks 1..r."""
    if max_rank < 1:
        raise ValueError("max_rank must be positive")
    z = n - u
    weights = mechanical_weights(n, u)
    # State is (current height, support already charged) -> minimum weight.
    states: dict[tuple[int, int], int] = {(0, 0): 0}
    for t in range(u):
        increment = ((t + 1) * z) // u - (t * z) // u
        next_states: dict[tuple[int, int], int] = {}
        for (height, support), cost in states.items():
            charged_support = support + (height > 0)
            if charged_support > max_rank:
                continue
            charged_cost = cost + (weights[t] if height > 0 else 0)
            for next_height in range(height + increment + 1):
                key = (next_height, charged_support)
                prior = next_states.get(key)
                if prior is None or charged_cost < prior:
                    next_states[key] = charged_cost
        states = next_states
    missing = -1
    return tuple(states.get((0, rank), missing) for rank in range(1, max_rank + 1))


def quarter_contacts(n: int, u: int) -> tuple[tuple[str, int], ...]:
    """Return distinct lower/upper one-bit contacts around ``ceil(n/4)``."""
    target = ceil_div(n, 4)
    upper = min(u - 1, max(1, ceil_div(target * u, n)))
    lower = min(u - 1, max(1, (target * u) // n))
    contacts = [("lower", lower)]
    if upper != lower:
        contacts.append(("upper", upper))
    return tuple(contacts)


def support_route(minimums: tuple[int, ...], budget: int) -> tuple[int, str]:
    if budget < 0:
        return 0, "mechanical_ceiling_below_basin"
    for rank, minimum in enumerate(minimums, start=1):
        if minimum < 0 or minimum > budget:
            if rank == 1:
                return rank, "rank_zero"
            if rank == 2:
                return rank, "rank_at_most_one"
            if rank == 3:
                return rank, "rank_at_most_two"
            return rank, f"rank_at_most_{rank - 1}"
    return -1, f"support_at_least_{len(minimums) + 1}_not_tested"


def build_record(
    n: int,
    u: int,
    side: str,
    k: int,
    minimums: tuple[int, ...],
) -> QuarterRoutingRecord:
    mechanical = mechanical_ab_numerator(u, n - u)
    denominator = 2**n - 3**u
    width = mechanical - VERIFIED_BASIN * denominator
    budget = 2 * width
    first_excluded, route = support_route(minimums, budget)
    contact: ContactCutRecord = contact_cut_record(n, u, k)
    target = ceil_div(n, 4)
    return QuarterRoutingRecord(
        n=n,
        u=u,
        z=n - u,
        quarter_target=target,
        contact_side=side,
        k=k,
        cut_b=contact.cut_b,
        cut_offset=contact.cut_b - target,
        basin_width_numerator=width,
        weighted_support_budget=budget,
        crude_support_cap=support_cap(width, 3 ** (u - 1)),
        minimum_legal_weight_rank_1=minimums[0],
        minimum_legal_weight_rank_2=minimums[1],
        minimum_legal_weight_rank_3=minimums[2],
        minimum_legal_weight_rank_4=minimums[3],
        first_weight_excluded_rank=first_excluded,
        support_route=route,
        pinned_loss_k=contact.pinned_loss_k,
        loss_v2=contact.loss_v2,
        forced_phase=contact.forced_phase,
        forced_phase_eligible=contact.forced_phase_eligible,
        local_support_cap=contact.support_cap,
        rank_one_exact=contact.rank_one_exact,
        passes_basin=contact.passes_basin,
        passes_cap=contact.passes_cap,
        passes_prefix_range=contact.passes_prefix_range,
        disposition=contact.disposition,
    )


def write_checkpoint(path: Path, status: str, attempted: int, recorded: int, started: float) -> None:
    path.write_text(
        json.dumps(
            {
                "status": status,
                "rows_attempted": attempted,
                "records": recorded,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
        )
        + "\n"
    )


def write_summary(
    path: Path,
    *,
    status: str,
    max_n: int,
    rows: int,
    records: int,
    routes: Counter[str],
    dispositions: Counter[str],
    output_csv: Path,
    checkpoint: Path,
    log_path: Path,
) -> None:
    lines = [
        "# IA R32 And Quarter-Contact Routing Diagnostic",
        "",
        f"Status: {status}",
        "",
        f"- domain: all positive-denominator IA AB rows with `n <= {max_n}`",
        f"- rows: `{rows}`",
        f"- lower/upper contact records: `{records}`",
        "- legal weighted-support minima computed exactly through rank `4`",
        "",
        "## R32 support routes",
        "",
    ]
    lines.extend(f"- `{key}`: `{value}`" for key, value in sorted(routes.items()))
    lines.extend(("", "## Quarter-contact scalar dispositions", ""))
    lines.extend(f"- `{key}`: `{value}`" for key, value in sorted(dispositions.items()))
    lines.extend(
        (
            "",
            "## Artifacts",
            "",
            f"- records: [`{output_csv.name}`]({output_csv.name})",
            f"- checkpoint: [`{checkpoint.name}`]({checkpoint.name})",
            f"- log: [`{log_path.name}`]({log_path.name})",
            "",
            "Both mechanical contacts bracketing the quarter target are reported.",
            "The computation does not assert the unproved F8-to-R21 contact interface",
            "and makes no research recommendation.",
            "",
        )
    )
    path.write_text("\n".join(lines))


def run(args: argparse.Namespace) -> None:
    output_csv = Path(args.output_csv)
    checkpoint = Path(args.checkpoint)
    summary = Path(args.summary)
    log_path = Path(args.log_path)
    for path in (output_csv, checkpoint, summary, log_path):
        path.parent.mkdir(parents=True, exist_ok=True)
    rows = tuple(positive_ab_rows(args.max_n))
    started = time.monotonic()
    routes: Counter[str] = Counter()
    dispositions: Counter[str] = Counter()
    recorded = 0
    print(f"[quarter-routing] rows={len(rows)} max_n={args.max_n}", flush=True)
    with output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(QuarterRoutingRecord.__dataclass_fields__))
        writer.writeheader()
        handle.flush()
        for attempted, (n, u) in enumerate(rows, start=1):
            minimums = minimum_legal_support_weights(n, u, args.max_rank)
            if len(minimums) != 4:
                raise ValueError("this probe schema requires --max-rank 4")
            for side, k in quarter_contacts(n, u):
                record = build_record(n, u, side, k, minimums)
                writer.writerow(asdict(record))
                recorded += 1
                routes[record.support_route] += 1
                dispositions[record.disposition] += 1
            handle.flush()
            write_checkpoint(checkpoint, "running", attempted, recorded, started)
            if attempted % args.progress_rows == 0 or attempted == len(rows):
                print(
                    f"[quarter-routing] rows={attempted}/{len(rows)} records={recorded} "
                    f"elapsed={time.monotonic() - started:.2f}s",
                    flush=True,
                )
    write_checkpoint(checkpoint, "complete", len(rows), recorded, started)
    write_summary(
        summary,
        status="complete exact computation",
        max_n=args.max_n,
        rows=len(rows),
        records=recorded,
        routes=routes,
        dispositions=dispositions,
        output_csv=output_csv,
        checkpoint=checkpoint,
        log_path=log_path,
    )
    print(f"[quarter-routing] complete summary={summary}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, required=True)
    parser.add_argument("--max-rank", type=int, default=4)
    parser.add_argument("--progress-rows", type=int, default=25)
    parser.add_argument("--output-csv", required=True)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--log-path", required=True)
    return parser


if __name__ == "__main__":
    run(build_parser().parse_args())
