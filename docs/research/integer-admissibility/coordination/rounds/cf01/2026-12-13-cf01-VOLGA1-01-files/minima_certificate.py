"""Exact finite minimum-state certificate for CF01; see run.md."""
from __future__ import annotations

import json
import time
from pathlib import Path

MULTIPLIER = 0b111
SEEDS = tuple(range(1, 128, 2))
STEP_LIMIT = 2000
DEGREE_LIMIT = 256
WALL_SECONDS = 30.0


def bit_step(value: int) -> int:
    if value <= 0:
        raise ValueError("Only nonzero polynomial states belong to this check.")
    if value & 1:
        return (value ^ (value << 1) ^ (value << 2) ^ 1) >> 1
    return value >> 1


def coefficient_step(value: int) -> int:
    coeffs = [(value >> index) & 1 for index in range(value.bit_length())]
    if coeffs[0] == 0:
        out = coeffs[1:]
    else:
        out = [0] * (len(coeffs) + 2)
        for index, coeff in enumerate(coeffs):
            for offset in range(3):
                out[index + offset] ^= coeff
        out[0] ^= 1
        if out[0] != 0:
            raise ValueError("The odd numerator was not divisible by x.")
        out = out[1:]
    return sum(coeff << index for index, coeff in enumerate(out))


def canonical_cycle(states: list[int]) -> tuple[int, ...]:
    index = min(range(len(states)), key=states.__getitem__)
    return tuple(states[index:] + states[:index])


def trace_seed(seed: int, deadline: float) -> dict:
    positions: dict[int, int] = {}
    states: list[int] = []
    value = seed
    for index in range(STEP_LIMIT + 1):
        if value in positions:
            return {
                "seed": seed, "status": "resolved", "states": states,
                "repeat_state": value, "cycle_start": positions[value],
                "transitions": index,
            }
        reason = None
        if time.monotonic() >= deadline:
            reason = "wall limit"
        elif value.bit_length() - 1 > DEGREE_LIMIT:
            reason = "degree limit"
        elif index == STEP_LIMIT:
            reason = "step limit"
        if reason is not None:
            return {
                "seed": seed, "status": "unresolved", "reason": reason,
                "states": states, "next_state": value, "transitions": index,
            }
        positions[value] = len(states)
        states.append(value)
        value = bit_step(value)
    raise RuntimeError("Unreachable trace exit.")


def verify(records: list[dict]) -> tuple[list[dict], int]:
    if tuple(record["seed"] for record in records) != SEEDS:
        raise ValueError("Seed coverage is not exact.")
    cycles: dict[tuple[int, ...], dict] = {}
    checked_edges = 0
    for record in records:
        states = record["states"]
        if states and states[0] != record["seed"]:
            raise ValueError("Wrong initial state.")
        if len(set(states)) != len(states):
            raise ValueError("A repeated state was not cut at its first repetition.")
        terminal = record.get("repeat_state", record.get("next_state"))
        for left, right in zip(states, states[1:] + [terminal]):
            if coefficient_step(left) != right:
                raise ValueError("Coefficientwise transition check failed.")
            checked_edges += 1
        if record["status"] != "resolved":
            continue
        start = record["cycle_start"]
        if not 0 <= start < len(states) or states[start] != terminal:
            raise ValueError("Repeated endpoint does not close the listed cycle.")
        cycle = canonical_cycle(states[start:])
        odd_count = sum(value & 1 for value in cycle)
        if len(cycle) != 2 * odd_count:
            raise ValueError("Cycle violates degree balance.")
        cycles[cycle] = {
            "states": list(cycle), "length": len(cycle), "odd_steps": odd_count,
            "parity_word": "".join(str(value & 1) for value in cycle),
            "minimum_degree": min(value.bit_length() - 1 for value in cycle),
        }
    return sorted(cycles.values(), key=lambda c: (c["odd_steps"], c["states"])), checked_edges


def main() -> None:
    try:
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (1 << 30, 1 << 30))
    except (ImportError, ValueError, OSError):
        pass
    started = time.monotonic()
    deadline = started + WALL_SECONDS
    folder = Path(__file__).resolve().parent
    checkpoint = folder / "minima_checkpoints.jsonl"
    records: list[dict] = []
    with checkpoint.open("x", encoding="utf-8") as stream:
        for seed in SEEDS:
            record = trace_seed(seed, deadline)
            records.append(record)
            stream.write(json.dumps(record, sort_keys=True) + "\n")
            stream.flush()
            print(json.dumps({
                "seed": seed, "status": record["status"],
                "transitions": record["transitions"],
            }), flush=True)
    cycles, checked_edges = verify(records)
    unresolved = [record["seed"] for record in records if record["status"] != "resolved"]
    summary = {
        "field": "F_2", "multiplier_encoding": MULTIPLIER,
        "seed_count": len(SEEDS), "resolved_count": len(SEEDS) - len(unresolved),
        "unresolved_seeds": unresolved, "unique_cycles": len(cycles),
        "primitive_odd_counts": sorted({cycle["odd_steps"] for cycle in cycles}),
        "checked_edges": checked_edges,
        "max_transitions": max(record["transitions"] for record in records),
        "maximum_visited_degree": max(
            value.bit_length() - 1 for record in records for value in record["states"]
        ),
        "elapsed_seconds": time.monotonic() - started,
        "independent_coefficient_edge_check": "passed",
    }
    certificate = {"summary": summary, "cycles": cycles, "seed_records": records}
    (folder / "minima_certificate.json").write_text(
        json.dumps(certificate, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({"summary": summary, "cycles": cycles}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
