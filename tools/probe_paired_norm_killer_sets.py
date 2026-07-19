#!/usr/bin/env python3
"""Classify paired-resultant killer sets from a prime-local census.

The input is the exact prime-power table emitted by
``probe_two_knight_prime_local.py``.  This pass does no new cap enumeration:
it groups the existing records by cap, records the two killer sets, and
classifies their overlap and cap-level divisibility relation.  Cap rows and
incomparable witnesses stream to disk, while progress and the summary are
refreshed throughout the run.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Iterator

CAP_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "cap_index",
    "a1",
    "b1",
    "a2",
    "b2",
    "prime_count",
    "killer_two",
    "killer_three",
    "killer_common",
    "killer_two_only",
    "killer_three_only",
    "killer_two_count",
    "killer_three_count",
    "killer_common_count",
    "killer_two_only_count",
    "killer_three_only_count",
    "common_prime_killer",
    "two_mod_p_killer_count",
    "two_hensel_killer_count",
    "three_mod_p_killer_count",
    "three_hensel_killer_count",
    "gcd_relation",
)

CAP_KEY_FIELDS = ("n", "u", "cap_index", "a1", "b1", "a2", "b2")


@dataclass
class State:
    prime_rows: int = 0
    caps: int = 0
    disjoint_caps: int = 0
    incomparable_caps: int = 0
    relation_counts: Counter[str] = field(default_factory=Counter)
    overlap_distribution: Counter[str] = field(default_factory=Counter)
    layer_counts: Counter[str] = field(default_factory=Counter)


def _as_int(record: dict[str, str], field: str) -> int:
    return int(record[field])


def cap_key(record: dict[str, str]) -> tuple[int, ...]:
    """Return the identity key used to group contiguous prime-power rows."""
    return tuple(_as_int(record, field) for field in CAP_KEY_FIELDS)


def iter_cap_groups(records: Iterable[dict[str, str]]) -> Iterator[list[dict[str, str]]]:
    """Yield validated contiguous prime-power groups, one per cap."""
    group: list[dict[str, str]] = []
    current: tuple[int, ...] | None = None
    for record in records:
        key = cap_key(record)
        if current is not None and key != current:
            validate_group(group)
            yield group
            group = []
        current = key
        group.append(record)
    if group:
        validate_group(group)
        yield group


def validate_group(group: list[dict[str, str]]) -> None:
    """Reject truncated or malformed cap groups."""
    expected = _as_int(group[0], "prime_count")
    indices = [_as_int(record, "prime_index") for record in group]
    if len(group) != expected or indices != list(range(expected)):
        raise ValueError(
            f"malformed cap group {cap_key(group[0])}: expected {expected} rows with ordered indices, got {indices}"
        )


def prime_power_label(record: dict[str, str]) -> str:
    """Return a stable ``p^e`` label for one local component."""
    return f"{record['prime']}^{record['exponent']}"


def gcd_relation(group: list[dict[str, str]]) -> str:
    """Classify ``gcd(D,R2)`` and ``gcd(D,R3)`` by capped local depths."""
    comparisons = [
        (
            _as_int(record, "resultant_two_depth"),
            _as_int(record, "resultant_three_depth"),
        )
        for record in group
    ]
    if all(two == three for two, three in comparisons):
        return "equal"
    if all(two <= three for two, three in comparisons):
        return "g2_proper_divides_g3"
    if all(three <= two for two, three in comparisons):
        return "g3_proper_divides_g2"
    return "incomparable"


def classify_cap(group: list[dict[str, str]]) -> dict[str, object]:
    """Return the exact paired-killer classifier for one cap."""
    first = group[0]
    two = {
        prime_power_label(record)
        for record in group
        if _as_int(record, "resultant_two_depth") < _as_int(record, "exponent")
    }
    three = {
        prime_power_label(record)
        for record in group
        if _as_int(record, "resultant_three_depth") < _as_int(record, "exponent")
    }
    common = two & three
    two_only = two - three
    three_only = three - two

    def joined(values: set[str]) -> str:
        return ";".join(sorted(values, key=lambda item: int(item.split("^", 1)[0])))

    two_mod_p = sum(_as_int(record, "resultant_two_depth") == 0 for record in group)
    three_mod_p = sum(_as_int(record, "resultant_three_depth") == 0 for record in group)
    two_hensel = sum(0 < _as_int(record, "resultant_two_depth") < _as_int(record, "exponent") for record in group)
    three_hensel = sum(0 < _as_int(record, "resultant_three_depth") < _as_int(record, "exponent") for record in group)
    base = {field: first[field] for field in CAP_KEY_FIELDS}
    base.update(
        {
            "z": first["z"],
            "denominator": first["denominator"],
            "prime_count": first["prime_count"],
            "killer_two": joined(two),
            "killer_three": joined(three),
            "killer_common": joined(common),
            "killer_two_only": joined(two_only),
            "killer_three_only": joined(three_only),
            "killer_two_count": len(two),
            "killer_three_count": len(three),
            "killer_common_count": len(common),
            "killer_two_only_count": len(two_only),
            "killer_three_only_count": len(three_only),
            "common_prime_killer": int(bool(common)),
            "two_mod_p_killer_count": two_mod_p,
            "two_hensel_killer_count": two_hensel,
            "three_mod_p_killer_count": three_mod_p,
            "three_hensel_killer_count": three_hensel,
            "gcd_relation": gcd_relation(group),
        }
    )
    return base


def _arguments(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _payload(status: str, state: State, started: float, args: argparse.Namespace) -> dict[str, object]:
    return {
        "status": status,
        "prime_rows": state.prime_rows,
        "caps": state.caps,
        "disjoint_caps": state.disjoint_caps,
        "incomparable_caps": state.incomparable_caps,
        "relation_counts": dict(state.relation_counts),
        "overlap_distribution": dict(state.overlap_distribution),
        "layer_counts": dict(state.layer_counts),
        "elapsed_seconds": time.monotonic() - started,
        "arguments": _arguments(args),
    }


def _write_summary(
    path: Path,
    *,
    status: str,
    state: State,
    started: float,
    args: argparse.Namespace,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "# Paired-Norm Killer-Set Summary\n\n"
        f"Status: {status} exact finite classifier.\n\n"
        f"- source prime-power rows: `{state.prime_rows}`\n"
        f"- classified caps: `{state.caps}`\n"
        f"- caps with disjoint killer sets: `{state.disjoint_caps}`\n"
        f"- incomparable cap gcd pairs: `{state.incomparable_caps}`\n"
        f"- gcd relations: `{json.dumps(dict(state.relation_counts), sort_keys=True)}`\n"
        f"- overlap distribution `(common,two-only,three-only)`: "
        f"`{json.dumps(dict(state.overlap_distribution), sort_keys=True)}`\n"
        f"- local killer layers: `{json.dumps(dict(state.layer_counts), sort_keys=True)}`\n"
        f"- cap classifiers: `{args.cap_output}`\n"
        f"- incomparable witnesses: `{args.incomparable_output}`\n"
        f"- progress: `{args.progress}`\n"
        f"- detached session: `{args.session_name}`\n"
        f"- launch script: `{args.launch_script}`\n"
        f"- stdout log: `{args.stdout_log}`\n"
        f"- stderr log: `{args.stderr_log}`\n"
        f"- command arguments: `{json.dumps(_arguments(args), sort_keys=True)}`\n\n"
        "The classifier uses the existing exact capped valuations for every "
        "prime power in each declared row modulus. A mod-$p$ killer has depth "
        "$0$; a Hensel-depth killer has depth strictly between $0$ and $e$. "
        "The statements are confined to the source census and select no proof "
        "direction.\n"
    )


def _checkpoint(status: str, state: State, started: float, args: argparse.Namespace) -> None:
    _write_json(args.progress, _payload(status, state, started, args))
    _write_summary(
        args.summary,
        status=status,
        state=state,
        started=started,
        args=args,
    )


def _update_state(state: State, cap: dict[str, object], group_size: int) -> None:
    state.prime_rows += group_size
    state.caps += 1
    relation = str(cap["gcd_relation"])
    state.relation_counts[relation] += 1
    state.incomparable_caps += int(relation == "incomparable")
    state.disjoint_caps += int(not bool(cap["common_prime_killer"]))
    distribution_key = ",".join(
        str(cap[field])
        for field in (
            "killer_common_count",
            "killer_two_only_count",
            "killer_three_only_count",
        )
    )
    state.overlap_distribution[distribution_key] += 1
    for layer_field in (
        "two_mod_p_killer_count",
        "two_hensel_killer_count",
        "three_mod_p_killer_count",
        "three_hensel_killer_count",
    ):
        state.layer_counts[layer_field] += int(cap[layer_field])


def run(args: argparse.Namespace) -> None:
    """Stream the paired-killer classification from the existing census."""
    started = time.monotonic()
    state = State()
    for path in (args.cap_output, args.incomparable_output):
        path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with (
            args.prime_input.open(newline="") as input_handle,
            args.cap_output.open("w", newline="") as cap_handle,
            args.incomparable_output.open("w") as incomparable_handle,
        ):
            reader = csv.DictReader(input_handle)
            writer = csv.DictWriter(cap_handle, fieldnames=CAP_FIELDS)
            writer.writeheader()
            cap_handle.flush()
            _checkpoint("running", state, started, args)
            last_report = started
            for group in iter_cap_groups(reader):
                cap = classify_cap(group)
                writer.writerow(cap)
                if cap["gcd_relation"] == "incomparable":
                    incomparable_handle.write(json.dumps(cap, separators=(",", ":")) + "\n")
                _update_state(state, cap, len(group))
                if state.caps % args.checkpoint_every == 0:
                    cap_handle.flush()
                    incomparable_handle.flush()
                    _checkpoint("running", state, started, args)
                now = time.monotonic()
                if now - last_report >= 3:
                    print(
                        f"[progress] caps={state.caps} prime_rows={state.prime_rows} "
                        f"disjoint={state.disjoint_caps} "
                        f"incomparable={state.incomparable_caps} "
                        f"elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_report = now
            cap_handle.flush()
            incomparable_handle.flush()
        _checkpoint("complete", state, started, args)
        print(
            f"[complete] caps={state.caps} prime_rows={state.prime_rows} "
            f"disjoint={state.disjoint_caps} incomparable={state.incomparable_caps}",
            flush=True,
        )
    except BaseException:
        _checkpoint("failed", state, started, args)
        raise


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-input", type=Path, required=True)
    parser.add_argument("--cap-output", type=Path, required=True)
    parser.add_argument("--incomparable-output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=10_000)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--launch-script", type=Path, required=True)
    parser.add_argument("--stdout-log", type=Path, required=True)
    parser.add_argument("--stderr-log", type=Path, required=True)
    args = parser.parse_args()
    if args.checkpoint_every <= 0:
        parser.error("checkpoint-every must be positive")
    return args


if __name__ == "__main__":
    run(parse_args())
