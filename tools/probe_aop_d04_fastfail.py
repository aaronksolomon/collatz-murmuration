#!/usr/bin/env python3
"""Run the AOP Direction-04 lift/root/profile fast-fail sequence.

Gate L searches the frozen first-hit shell for controlled counterexamples to
least-lift monotonicity. Gate R replays the six full-return rows with exact
root-minimum pruning. Gate S extends the same necessary-condition window to
the sharp depth profiles B^(S), S=1,2,3. This is not a cycle search.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from fractions import Fraction
from pathlib import Path

import gmpy2

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_d04_root_window import (  # noqa: E402
    certified_full_return_upper,
    first_candidate_at_least,
)
from tools.verify_aop_dir04 import log2_three_interval, optimizer_excursion  # noqa: E402

ROWS = (
    (114_208_327_604, 72_057_431_991),
    (217_976_794_617, 137_528_045_312),
    (1_411_629_234_715, 890_638_885_193),
    (2_605_281_674_813, 1_643_749_725_074),
    (3_798_934_114_911, 2_396_860_564_955),
    (4_992_586_555_009, 3_149_971_404_836),
)

RADIUS_FIELDS = (
    "gate",
    "n",
    "u",
    "depth",
    "radius",
    "source_states",
    "survivor_states",
    "root_minimum_pruned",
    "minimum_candidate",
    "sample_word",
    "status",
    "elapsed_seconds",
)


@dataclass(frozen=True, slots=True)
class RootState:
    """One exact root cylinder for a unit-even odd-run prefix."""

    word: tuple[int, ...]
    dyadic_residue: int
    dyadic_modulus: int
    endpoint: int
    odd_steps: int
    physical_steps: int
    counts: tuple[int, int, int]


@dataclass(frozen=True, slots=True)
class LiftRecord:
    """The metrics needed for one controlled least-lift comparison."""

    ordinal: int
    n: int
    u: int
    k: int
    shell: str
    positions: str
    delays: str
    max_delay: int
    support: int
    defect: Fraction
    lift: int
    determinant: int


@dataclass
class Totals:
    lift_records: int = 0
    lift_groups: int = 0
    lift_counterexamples: dict[str, bool] = field(default_factory=dict)
    root_rows_completed: int = 0
    root_rows_excluded: int = 0
    root_rows_capped: int = 0
    depth_runs_completed: int = 0
    depth_runs_excluded: int = 0
    depth_runs_capped: int = 0
    radii_completed: int = 0
    states_examined: int = 0
    root_minimum_pruned: int = 0
    maximum_frontier: int = 0
    gate_status: dict[str, str] = field(default_factory=dict)


def append_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, sort_keys=True) + "\n")
        handle.flush()


def replace_json(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def fraction_text(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def parse_delays(value: str) -> tuple[tuple[int, int], ...]:
    return tuple(tuple(int(part) for part in pair) for pair in json.loads(value))


def read_lift_records(path: Path) -> list[LiftRecord]:
    records = []
    with path.open(newline="", encoding="utf-8") as handle:
        for ordinal, row in enumerate(csv.DictReader(handle), start=1):
            delays = parse_delays(row["delays"])
            records.append(
                LiftRecord(
                    ordinal=ordinal,
                    n=int(row["n"]),
                    u=int(row["u"]),
                    k=int(row["K"]),
                    shell=row["shell"],
                    positions=row["positions"],
                    delays=row["delays"],
                    max_delay=max((delay for _, delay in delays), default=0),
                    support=int(row["delayed_bits"]),
                    defect=Fraction(row["mechanical_defect"]),
                    lift=int(row["lift"]),
                    determinant=int(row["D_K"]),
                )
            )
    return records


def lift_record_json(record: LiftRecord) -> dict[str, object]:
    payload = asdict(record)
    payload["defect"] = fraction_text(record.defect)
    return payload


def first_single_metric_counterexample(
    records: list[LiftRecord], metric: str
) -> tuple[LiftRecord, LiftRecord] | None:
    """Find lower metric but higher lift at fixed K."""
    ordered = sorted(records, key=lambda record: (getattr(record, metric), record.ordinal))
    best: LiftRecord | None = None
    best_lift = -1
    index = 0
    while index < len(ordered):
        value = getattr(ordered[index], metric)
        end = index
        while end < len(ordered) and getattr(ordered[end], metric) == value:
            current = ordered[end]
            if best is not None and best_lift > current.lift:
                return best, current
            end += 1
        for current in ordered[index:end]:
            if current.lift > best_lift:
                best = current
                best_lift = current.lift
        index = end
    return None


def first_joint_counterexample(records: list[LiftRecord]) -> tuple[LiftRecord, LiftRecord] | None:
    """Find coordinatewise larger delay metrics with a smaller least lift."""
    ordered = sorted(records, key=lambda record: (record.support, record.max_delay, record.defect))
    for lower in ordered:
        for upper in ordered:
            weakly_larger = (
                upper.support >= lower.support
                and upper.max_delay >= lower.max_delay
                and upper.defect >= lower.defect
            )
            strictly_larger = (
                upper.support > lower.support
                or upper.max_delay > lower.max_delay
                or upper.defect > lower.defect
            )
            if weakly_larger and strictly_larger and upper.lift < lower.lift:
                return lower, upper
    return None


def run_lift_gate(source: Path, events: Path, totals: Totals) -> None:
    groups: dict[int, list[LiftRecord]] = defaultdict(list)
    records = read_lift_records(source)
    totals.lift_records = len(records)
    for record in records:
        groups[record.k].append(record)
    totals.lift_groups = len(groups)
    targets = ("max_delay", "support", "defect")
    witnesses: dict[str, tuple[LiftRecord, LiftRecord] | None] = {target: None for target in targets}
    witnesses["joint"] = None
    for k in sorted(groups):
        group = groups[k]
        for target in targets:
            if witnesses[target] is None:
                witnesses[target] = first_single_metric_counterexample(group, target)
        if witnesses["joint"] is None:
            witnesses["joint"] = first_joint_counterexample(group)
        if all(witnesses.values()):
            break
    for target, witness in witnesses.items():
        totals.lift_counterexamples[target] = witness is not None
        payload: dict[str, object] = {
            "event": "lift_monotonicity",
            "target": target,
            "counterexample": witness is not None,
        }
        if witness is not None:
            payload["lower_metrics_higher_lift"] = lift_record_json(witness[0])
            payload["higher_metrics_lower_lift"] = lift_record_json(witness[1])
        append_json(events, payload)
        print(f"[lift] target={target} counterexample={witness is not None}", flush=True)
    totals.gate_status["L"] = (
        "joint_monotonicity_counterexample"
        if witnesses["joint"] is not None
        else "no_joint_counterexample_in_frozen_shell"
    )


def start_residue(run_length: int) -> tuple[int, int]:
    modulus = 1 << (run_length + 2)
    residue = (
        (1 << run_length) * pow(3, -run_length, modulus) * 3 - 1
    ) % modulus
    return residue, modulus


def initial_state(run_length: int) -> RootState:
    residue, modulus = start_residue(run_length)
    counts = [0, 0, 0]
    counts[run_length - 1] = 1
    return RootState(
        word=(run_length,),
        dyadic_residue=residue,
        dyadic_modulus=modulus,
        endpoint=optimizer_excursion(residue, run_length),
        odd_steps=run_length,
        physical_steps=run_length + 1,
        counts=tuple(counts),
    )


def extend_state(state: RootState, run_length: int) -> RootState:
    target, target_modulus = start_residue(run_length)
    lift_count = 1 << (run_length + 1)
    odd_multiplier = 3**state.odd_steps
    lifted_endpoint = None
    chosen_lift = None
    for lift in range(lift_count):
        candidate_endpoint = state.endpoint + 2 * odd_multiplier * lift
        if candidate_endpoint % target_modulus == target:
            chosen_lift = lift
            lifted_endpoint = candidate_endpoint
            break
    if chosen_lift is None or lifted_endpoint is None:
        raise ArithmeticError("root cylinder does not have a unique dyadic lift")
    counts = list(state.counts)
    counts[run_length - 1] += 1
    return RootState(
        word=(*state.word, run_length),
        dyadic_residue=state.dyadic_residue + chosen_lift * state.dyadic_modulus,
        dyadic_modulus=state.dyadic_modulus * lift_count,
        endpoint=optimizer_excursion(lifted_endpoint, run_length),
        odd_steps=state.odd_steps + run_length,
        physical_steps=state.physical_steps + run_length + 1,
        counts=tuple(counts),
    )


def coefficient_ballot(state: RootState) -> bool:
    return 2**state.physical_steps < 3**state.odd_steps


def combined_root_class(state: RootState) -> tuple[int, int]:
    residue = state.dyadic_residue
    modulus = state.dyadic_modulus
    multiplier = ((1 - residue) * pow(modulus, -1, 3)) % 3
    return residue + multiplier * modulus, 3 * modulus


def root_minimum_at(word: tuple[int, ...], root: int) -> bool:
    current = root
    for run_length in word:
        current = optimizer_excursion(current, run_length)
        if current < root:
            return False
    return True


def profile_return_upper(n: int, u: int, depth: int, precision: int = 384) -> int:
    """Return the directed upper floor using the AOP-R38 depth subtraction."""
    if depth == 0:
        return certified_full_return_upper(n, u, precision)
    interval = log2_three_interval(precision)
    base = gmpy2.get_context().copy()
    base.precision = precision
    lower_context = base.copy()
    lower_context.round = gmpy2.RoundDown
    upper_context = base.copy()
    upper_context.round = gmpy2.RoundUp
    with gmpy2.context(lower_context):
        epsilon_lower = gmpy2.mpfr(n) - gmpy2.mpfr(u) * interval.upper
        delta_lower = gmpy2.exp2(epsilon_lower) - 1
    numerator = 12 * (319 * u + 344) - 1215 * depth
    denominator = 12 * 1215
    if numerator <= 0 or delta_lower <= 0:
        raise ValueError("depth-adjusted return interval is empty or uncertified")
    with gmpy2.context(upper_context):
        quotient_upper = gmpy2.mpfr(numerator) / (gmpy2.mpfr(denominator) * delta_lower)
    return int(gmpy2.floor(quotient_upper))


def profile_multiplicities(n: int, u: int, depth: int) -> tuple[int, int, int]:
    z = n - u
    a = 2 * z - u
    b = u - z
    multiplicities = (a + depth, b - 2 * depth, depth)
    if min(multiplicities) < 0 or sum(multiplicities) != z:
        raise ValueError(f"invalid depth profile for row {(n, u)} at S={depth}")
    return multiplicities


def word_text(word: tuple[int, ...]) -> str:
    return "".join(str(value) for value in word)


def write_checkpoint(path: Path, totals: Totals, current: dict[str, object]) -> None:
    replace_json(
        path,
        {
            "status": "running",
            "current": current,
            "totals": asdict(totals),
            "updated_unix": time.time(),
        },
    )


def run_root_profile(  # noqa: C901
    *,
    gate: str,
    n: int,
    u: int,
    depth: int,
    lower: int,
    max_radius: int,
    state_cap: int,
    heartbeat_seconds: float,
    writer: csv.DictWriter,
    output_handle: object,
    events: Path,
    checkpoint: Path,
    totals: Totals,
) -> str:
    multiplicities = profile_multiplicities(n, u, depth)
    upper = profile_return_upper(n, u, depth)
    append_json(
        events,
        {
            "event": "profile_start",
            "gate": gate,
            "n": n,
            "u": u,
            "depth": depth,
            "multiplicities": multiplicities,
            "lower": lower,
            "upper": upper,
        },
    )
    print(
        f"[profile] gate={gate} n={n} u={u} S={depth} lower={lower} upper={upper}",
        flush=True,
    )
    if upper < lower:
        return "excluded"
    frontier = []
    pruned_at_radius = 0
    for run_length in (2, 3):
        if multiplicities[run_length - 1] == 0:
            continue
        state = initial_state(run_length)
        if not coefficient_ballot(state):
            continue
        residue, modulus = combined_root_class(state)
        candidate = first_candidate_at_least(residue, modulus, lower)
        if candidate <= upper and root_minimum_at(state.word, candidate):
            frontier.append(state)
        elif candidate <= upper:
            pruned_at_radius += 1
            totals.root_minimum_pruned += 1
    started = time.monotonic()
    last_heartbeat = started
    status = "survives"
    z = n - u
    for radius in range(1, min(max_radius, z - 1) + 1):
        source_count = len(frontier)
        if radius > 1:
            next_frontier = []
            pruned_at_radius = 0
            for ordinal, state in enumerate(frontier, start=1):
                totals.states_examined += 1
                for run_length in (1, 2, 3):
                    if state.counts[run_length - 1] >= multiplicities[run_length - 1]:
                        continue
                    extension = extend_state(state, run_length)
                    if not coefficient_ballot(extension):
                        continue
                    residue, modulus = combined_root_class(extension)
                    candidate = first_candidate_at_least(residue, modulus, lower)
                    if candidate > upper:
                        continue
                    if not root_minimum_at(extension.word, candidate):
                        pruned_at_radius += 1
                        totals.root_minimum_pruned += 1
                        continue
                    next_frontier.append(extension)
                    if len(next_frontier) > state_cap:
                        status = "state_cap"
                        break
                now = time.monotonic()
                if now - last_heartbeat >= heartbeat_seconds:
                    current = {
                        "gate": gate,
                        "n": n,
                        "u": u,
                        "depth": depth,
                        "radius": radius,
                        "processed": ordinal,
                        "source_states": source_count,
                        "accepted": len(next_frontier),
                    }
                    append_json(events, {"event": "heartbeat", **current})
                    write_checkpoint(checkpoint, totals, current)
                    print(
                        f"[heartbeat] gate={gate} u={u} S={depth} radius={radius} "
                        f"processed={ordinal}/{source_count} accepted={len(next_frontier)}",
                        flush=True,
                    )
                    last_heartbeat = now
                if status == "state_cap":
                    break
            frontier = next_frontier
        candidates = []
        for state in frontier:
            residue, modulus = combined_root_class(state)
            candidates.append(first_candidate_at_least(residue, modulus, lower))
        if not frontier:
            status = "excluded"
        elif status != "state_cap":
            status = "survives"
        minimum_candidate = min(candidates) if candidates else ""
        sample_word = word_text(frontier[0].word) if frontier else ""
        writer.writerow(
            {
                "gate": gate,
                "n": n,
                "u": u,
                "depth": depth,
                "radius": radius,
                "source_states": source_count,
                "survivor_states": len(frontier),
                "root_minimum_pruned": pruned_at_radius,
                "minimum_candidate": minimum_candidate,
                "sample_word": sample_word,
                "status": status,
                "elapsed_seconds": f"{time.monotonic() - started:.6f}",
            }
        )
        output_handle.flush()
        totals.radii_completed += 1
        totals.maximum_frontier = max(totals.maximum_frontier, len(frontier))
        current = {
            "gate": gate,
            "n": n,
            "u": u,
            "depth": depth,
            "radius": radius,
            "survivors": len(frontier),
            "root_minimum_pruned": pruned_at_radius,
            "status": status,
        }
        append_json(events, {"event": "radius_complete", **current})
        write_checkpoint(checkpoint, totals, current)
        print(
            f"[radius] gate={gate} u={u} S={depth} radius={radius} "
            f"survivors={len(frontier)} pruned={pruned_at_radius} status={status}",
            flush=True,
        )
        if status in {"excluded", "state_cap"}:
            break
    append_json(
        events,
        {"event": "profile_complete", "gate": gate, "n": n, "u": u, "depth": depth, "status": status},
    )
    return status


def manifest_text(status: str, args: argparse.Namespace, totals: Totals) -> str:
    rows = tuple(args.row) if args.row else ROWS
    depths = tuple(args.depth) if args.depth else (1, 2, 3)
    return f"""# AOP D04 Fast-Fail 02 Operational Manifest

Status: {status}

- Gate L source: `{args.first_hit_source}`; no new first-hit words.
- Gates R/S rows: `{rows}`; exact coefficient ballot, exact root cylinders,
  exact root-minimum pruning, and the verified-basin interval.
- Gate S profiles: `B^(S)=(z,b-S,S)` for `S={depths}`; the AOP-R38 defect
  subtraction is included in the certified upper endpoint.
- Streaming radius rows: `{args.output_dir / 'radius.csv'}`
- Append-only events and witnesses: `{args.output_dir / 'events.jsonl'}`
- Checkpoint: `{args.output_dir / 'checkpoint.json'}`
- Combined log: `{args.output_dir / 'fastfail.log'}`
- Detached launch: `screen -dmS aop_d04_fastfail_02 /bin/zsh {args.output_dir / 'run.zsh'}`
- Status check: `screen -ls | rg aop_d04_fastfail_02; tail -n 30 {args.output_dir / 'fastfail.log'}`
- Limits: radius `{args.max_radius}`, state cap `{args.state_cap}` per profile.
- Scope: finite necessary-condition audit only; a survivor is not a cycle,
  and a finite monotonicity counterexample does not preclude a different
  arithmetic lift bound.
- Current counters: `{json.dumps(asdict(totals), sort_keys=True)}`
"""


def parse_row(value: str) -> tuple[int, int]:
    try:
        n_text, u_text = value.split(",", 1)
        return int(n_text), int(u_text)
    except (TypeError, ValueError) as error:
        raise argparse.ArgumentTypeError("row must have form n,u") from error


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first-hit-source", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--depth", action="append", type=int, choices=(1, 2, 3))
    parser.add_argument("--skip-lift", action="store_true")
    parser.add_argument("--skip-root", action="store_true")
    parser.add_argument("--lower", type=int, default=2**71)
    parser.add_argument("--max-radius", type=int, default=48)
    parser.add_argument("--state-cap", type=int, default=5_000_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    args = parser.parse_args(argv)
    if not args.first_hit_source.is_file():
        parser.error("first-hit source does not exist")
    if args.lower <= 0 or args.max_radius <= 0 or args.state_cap <= 0:
        parser.error("limits must be positive")
    return args


def run(args: argparse.Namespace) -> Totals:
    args.output_dir.mkdir(parents=True, exist_ok=True)
    events = args.output_dir / "events.jsonl"
    checkpoint = args.output_dir / "checkpoint.json"
    manifest = args.output_dir / "probe-summary.md"
    radius_path = args.output_dir / "radius.csv"
    totals = Totals()
    manifest.write_text(manifest_text("running", args, totals), encoding="utf-8")
    arguments = vars(args) | {
        "output_dir": str(args.output_dir),
        "first_hit_source": str(args.first_hit_source),
    }
    append_json(events, {"event": "start", "arguments": arguments})
    rows = tuple(args.row) if args.row else ROWS
    depths = tuple(args.depth) if args.depth else (1, 2, 3)
    try:
        if not args.skip_lift:
            run_lift_gate(args.first_hit_source, events, totals)
        else:
            totals.gate_status["L"] = "skipped"
        with radius_path.open("w", newline="", encoding="utf-8") as output_handle:
            writer = csv.DictWriter(output_handle, fieldnames=RADIUS_FIELDS)
            writer.writeheader()
            output_handle.flush()
            if not args.skip_root:
                for n, u in rows:
                    status = run_root_profile(
                        gate="R",
                        n=n,
                        u=u,
                        depth=0,
                        lower=args.lower,
                        max_radius=args.max_radius,
                        state_cap=args.state_cap,
                        heartbeat_seconds=args.heartbeat_seconds,
                        writer=writer,
                        output_handle=output_handle,
                        events=events,
                        checkpoint=checkpoint,
                        totals=totals,
                    )
                    totals.root_rows_completed += 1
                    totals.root_rows_excluded += status == "excluded"
                    totals.root_rows_capped += status == "state_cap"
                totals.gate_status["R"] = (
                    "all_rows_excluded"
                    if totals.root_rows_excluded == len(rows)
                    else "root_minimum_hard_band"
                )
            else:
                totals.gate_status["R"] = "skipped"
            for depth in depths:
                for n, u in rows:
                    status = run_root_profile(
                        gate="S",
                        n=n,
                        u=u,
                        depth=depth,
                        lower=args.lower,
                        max_radius=args.max_radius,
                        state_cap=args.state_cap,
                        heartbeat_seconds=args.heartbeat_seconds,
                        writer=writer,
                        output_handle=output_handle,
                        events=events,
                        checkpoint=checkpoint,
                        totals=totals,
                    )
                    totals.depth_runs_completed += 1
                    totals.depth_runs_excluded += status == "excluded"
                    totals.depth_runs_capped += status == "state_cap"
            totals.gate_status["S"] = (
                "all_depth_runs_excluded"
                if totals.depth_runs_excluded == len(depths) * len(rows)
                else "sharp_profile_hard_band"
            )
    except BaseException as error:
        replace_json(
            checkpoint,
            {"status": "failed", "error": repr(error), "totals": asdict(totals)},
        )
        manifest.write_text(manifest_text("failed", args, totals), encoding="utf-8")
        raise
    replace_json(checkpoint, {"status": "completed", "totals": asdict(totals)})
    manifest.write_text(manifest_text("completed", args, totals), encoding="utf-8")
    append_json(events, {"event": "complete", "totals": asdict(totals)})
    print(f"[complete] totals={json.dumps(asdict(totals), sort_keys=True)}", flush=True)
    return totals


def main(argv: list[str] | None = None) -> int:
    run(parse_args(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
