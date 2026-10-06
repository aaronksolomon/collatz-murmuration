#!/usr/bin/env python3
"""Classify finite positive-denominator nondecreasing ``Psi_+`` blocks."""

from __future__ import annotations

import argparse
import csv
import json
import signal
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path

from collatz.syracuse_descent import positive_descent_transition

SCHEMA_VERSION = "syracuse-one-block-v1"
ROW_FIELDS = (
    "schema_version",
    "p",
    "crossing_h",
    "denominator",
    "max_quotient",
    "odd_quotients_tested",
    "solutions",
)
SOLUTION_FIELDS = (
    "schema_version",
    "p",
    "h",
    "quotient",
    "source",
    "target",
    "denominator",
)


@dataclass(frozen=True)
class OneBlockRow:
    """Exact finite candidate row for one source exponent."""

    p: int
    crossing_h: int
    denominator: int
    max_quotient: int
    odd_quotients_tested: int
    solutions: tuple[dict[str, int | str], ...]


@dataclass
class ProbeState:
    """Durable counters for the finite classifier."""

    exponents_completed: int = 0
    quotients_tested: int = 0
    solutions: int = 0
    current_p: int = 1
    current_h: int = 1
    current_max_quotient: int = 0
    stopped_by_signal: str | None = None
    complete: bool = False


def first_positive_denominator_height(p: int) -> int:
    """Return the least positive ``h`` with ``2**(p+h) > 3**p``."""
    if p <= 0:
        raise ValueError("p must be positive")
    power_three = pow(3, p)
    h = 1
    while 1 << (p + h) <= power_three:
        h += 1
    return h


def classify_exponent(p: int) -> OneBlockRow:
    """Classify every quotient allowed by the exact nondecrease size gate."""
    h = first_positive_denominator_height(p)
    power_two_h = 1 << h
    denominator = (1 << (p + h)) - pow(3, p)
    max_quotient = (power_two_h - 1) // denominator
    solutions: list[dict[str, int | str]] = []
    tested = 0
    for quotient in range(1, max_quotient + 1, 2):
        tested += 1
        source = (1 << p) * quotient - 1
        transition = positive_descent_transition(source)
        if transition.h != h or transition.target < source:
            continue
        solutions.append(
            {
                "schema_version": SCHEMA_VERSION,
                "p": p,
                "h": h,
                "quotient": quotient,
                "source": source,
                "target": transition.target,
                "denominator": denominator,
            }
        )
    return OneBlockRow(
        p=p,
        crossing_h=h,
        denominator=denominator,
        max_quotient=max_quotient,
        odd_quotients_tested=tested,
        solutions=tuple(solutions),
    )


def _paths(prefix: Path) -> dict[str, Path]:
    return {
        "rows": prefix.with_name(prefix.name + "_rows.csv"),
        "solutions": prefix.with_name(prefix.name + "_solutions.csv"),
        "events": prefix.with_name(prefix.name + "_events.jsonl"),
        "checkpoint": prefix.with_name(prefix.name + "_checkpoint.json"),
        "metadata": prefix.with_name(prefix.name + "_metadata.json"),
        "status": prefix.with_name(prefix.name + "_status.md"),
    }


def _atomic_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _write_status(
    path: Path,
    *,
    state: ProbeState,
    max_p: int,
    paths: dict[str, Path],
    command: str,
) -> None:
    status = "complete" if state.complete else "stopped" if state.stopped_by_signal else "running"
    lines = [
        "# Positive Syracuse One-Block Classifier — Live Status",
        "",
        f"Status: **{status}**",
        "",
        "Structural question: for every source exponent in the completed finite",
        "domain, which positive-denominator $\\Psi_+$ blocks can fail to decrease?",
        "For each $p$, the tool selects the least $h$ with",
        "$2^{p+h}>3^p$, applies the exact necessary gate",
        "$M(2^{p+h}-3^p)\\le2^h-1$, and checks every allowed odd quotient",
        "against the exact valuation and state inequality.",
        "",
        f"- requested exponent domain: `1 <= p <= {max_p}`",
        f"- exponents completed: `{state.exponents_completed}`",
        f"- odd quotients tested: `{state.quotients_tested}`",
        f"- exact solutions: `{state.solutions}`",
        f"- row records: [{paths['rows'].name}]({paths['rows'].name})",
        f"- solution records: [{paths['solutions'].name}]({paths['solutions'].name})",
        f"- event stream: [{paths['events'].name}]({paths['events'].name})",
        f"- reproducibility command: `{command}`",
        "",
        "## Boundary",
        "",
        "The rows are exhaustive only for the displayed finite exponent domain.",
        "A uniform theorem additionally requires the independently proved analytic",
        "reduction placing every possible exponent inside that domain.",
    ]
    path.write_text("\n".join(lines) + "\n")


def run_probe(*, max_p: int, output_prefix: Path) -> ProbeState:
    """Run and stream the exact finite one-block classification."""
    if max_p <= 0:
        raise ValueError("max_p must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = _paths(output_prefix)
    state = ProbeState()
    stop_requested = False
    command = "uv run python " + " ".join(sys.argv)
    _atomic_json(
        paths["metadata"],
        {
            "schema_version": SCHEMA_VERSION,
            "max_p": max_p,
            "output_prefix": str(output_prefix),
            "command": command,
            "random_seed": None,
            "started_unix": time.time(),
        },
    )

    def request_stop(signum: int, _frame: object) -> None:
        nonlocal stop_requested
        stop_requested = True
        state.stopped_by_signal = signal.Signals(signum).name

    previous_handlers = {signum: signal.signal(signum, request_stop) for signum in (signal.SIGINT, signal.SIGTERM)}

    def durable_update(event: str) -> None:
        checkpoint = {**asdict(state), "updated_unix": time.time()}
        _atomic_json(paths["checkpoint"], checkpoint)
        with paths["events"].open("a") as handle:
            handle.write(json.dumps({"event": event, **checkpoint}, sort_keys=True) + "\n")
            handle.flush()
        _write_status(paths["status"], state=state, max_p=max_p, paths=paths, command=command)

    try:
        with (
            paths["rows"].open("w", newline="") as row_handle,
            paths["solutions"].open("w", newline="") as solution_handle,
        ):
            row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
            solution_writer = csv.DictWriter(solution_handle, fieldnames=SOLUTION_FIELDS)
            row_writer.writeheader()
            solution_writer.writeheader()
            row_handle.flush()
            solution_handle.flush()
            durable_update("start")

            for p in range(1, max_p + 1):
                if stop_requested:
                    break
                row = classify_exponent(p)
                state.current_p = p
                state.current_h = row.crossing_h
                state.current_max_quotient = row.max_quotient
                row_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "p": p,
                        "crossing_h": row.crossing_h,
                        "denominator": row.denominator,
                        "max_quotient": row.max_quotient,
                        "odd_quotients_tested": row.odd_quotients_tested,
                        "solutions": len(row.solutions),
                    }
                )
                for solution in row.solutions:
                    solution_writer.writerow(solution)
                row_handle.flush()
                solution_handle.flush()
                state.exponents_completed += 1
                state.quotients_tested += row.odd_quotients_tested
                state.solutions += len(row.solutions)
                durable_update("exponent_complete")
                print(
                    f"[one-block] p={p} h={row.crossing_h} max_M={row.max_quotient} "
                    f"tested={row.odd_quotients_tested} solutions={len(row.solutions)}",
                    flush=True,
                )

        state.complete = not stop_requested
        durable_update("complete" if state.complete else "stopped")
        return state
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-p", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_probe(max_p=args.max_p, output_prefix=args.output_prefix)


if __name__ == "__main__":
    main()
