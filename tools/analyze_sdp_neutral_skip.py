#!/usr/bin/env python3
"""Replay exact bi-adic/triadic skip constraints on comparable SDP intervals.

The default input is the frozen 1,301-row full-``D`` comparable-pair catalog.
For every child/parent bridge pair this tool independently reconstructs the
rooted mechanical losses and checks the contact/skip identities used by the
coprime signed-descent-polygon argument.  The source endpoints are not assumed
to be full-zero profiles; this is a finite replay of neutral intervals only.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import signal
import sys
import time
from collections import Counter
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import TextIO

SCHEMA_VERSION = "sdp-neutral-skip-replay-v1"
SOURCE_SCHEMA_VERSION = "ctf-full-neutral-filter-atoms-v2"
DEFAULT_INPUT = Path("working_data/cap_tower_first_return/ctf_full_neutral_filter_atoms_v2_20260801_records.csv")
DEFAULT_INPUT_SHA256 = "7dd993291cb411eb514287e4ddafb869e53f3207b1e668b87cc737bd1cfc80c5"
DEFAULT_INPUT_RECORDS = 1_301
DEFAULT_OUTPUT_PREFIX = Path("working_data/signed_descent_polygon/neutral_skip_replay_20260802")

REQUIRED_FIELDS = {
    "schema_version",
    "pair_id",
    "n",
    "u",
    "z",
    "denominator",
    "child_height",
    "parent_height",
    "child_area",
    "parent_area",
    "filter_area",
    "child_bridge",
    "parent_bridge",
    "filter_generators",
    "positive_filter_weight",
    "positive_weight_quotient",
    "positive_winding",
    "root_state_gap",
}

RECORD_FIELDS = (
    "schema_version",
    "source_schema_version",
    "source_ordinal",
    "pair_id",
    "n",
    "u",
    "z",
    "denominator",
    "filter_generators",
    "d",
    "v2_d",
    "v3_d",
    "odd_d",
    "first_contact_p",
    "last_contact_q",
    "terminal_distance_Q",
    "first_contact_exponent_e_p",
    "contact_count",
    "contact_phases",
    "child_root_loss",
    "parent_root_loss",
    "root_loss_difference",
    "input_positive_filter_weight",
    "recomputed_positive_filter_weight",
    "input_positive_weight_quotient",
    "recomputed_positive_weight_quotient",
    "input_positive_winding",
    "recomputed_positive_winding",
    "input_root_state_gap",
    "recomputed_root_state_gap",
    "exact_first_exponent",
    "front_contact_bound",
    "terminal_contact_bound",
    "terminal_contact_if_3_coprime",
    "odd_skip_inequality",
    "scaled_skip_inequality",
    "front_bound_saturated",
    "terminal_bound_saturated",
    "front_terminal_seam_saturated",
    "odd_skip_slack",
    "scaled_skip_slack",
    "all_checks_hold",
)


@dataclass(frozen=True)
class InputPin:
    """Immutable declaration for one replay source."""

    path: Path
    sha256: str
    records: int


@dataclass(frozen=True)
class OutputPaths:
    """All exclusive durable outputs derived from one prefix."""

    records: Path
    failures: Path
    events: Path
    checkpoint: Path
    metadata: Path
    summary: Path


@dataclass
class DeferredSignal:
    """Remember a stop request until the active source row is durable."""

    name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.name is None:
            self.name = signal.Signals(signum).name


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _utc_now() -> str:
    return datetime.now(UTC).isoformat()


def _json_integer_tuple(encoded: str, *, field_name: str) -> tuple[int, ...]:
    value = json.loads(encoded)
    if not isinstance(value, list) or any(type(item) is not int for item in value):
        raise ValueError(f"{field_name} must encode a JSON integer list")
    return tuple(value)


def _valuation(value: int, prime: int) -> int:
    if value <= 0:
        raise ValueError("valuation requires a positive integer")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def _validate_bridge(bridge: tuple[int, ...], *, u: int, z: int, field_name: str) -> None:
    if len(bridge) != u + 1 or bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError(f"{field_name} must have zero endpoints and length u+1")
    if any(type(height) is not int or height < 0 for height in bridge):
        raise ValueError(f"{field_name} must contain nonnegative integer heights")
    gaps = tuple(((phase + 1) * z) // u - (phase * z) // u + bridge[phase] - bridge[phase + 1] for phase in range(u))
    if any(gap < 0 for gap in gaps) or sum(gaps) != z:
        raise ArithmeticError(f"{field_name} does not reconstruct a legal gap word")


def bridge_root_loss(bridge: tuple[int, ...], *, u: int, z: int) -> int:
    """Independently evaluate the exact rooted mechanical loss."""
    loss = 0
    for phase, height in enumerate(bridge[:-1]):
        weight = (1 << (phase + (phase * z) // u)) * 3 ** (u - 1 - phase)
        divisor = 1 << height
        quotient, remainder = divmod(weight, divisor)
        if remainder:
            raise ArithmeticError("bridge height does not divide its mechanical 2-weight")
        loss += weight - quotient
    return loss


def analyze_source_row(raw: dict[str, str], *, source_ordinal: int) -> dict[str, object]:  # noqa: C901
    """Validate and annotate one comparable interval using exact integers."""
    missing = REQUIRED_FIELDS - set(raw)
    if missing:
        raise ValueError(f"source row is missing fields: {sorted(missing)}")
    if raw["schema_version"] != SOURCE_SCHEMA_VERSION:
        raise ValueError(f"unexpected source schema {raw['schema_version']!r}")

    n, u, z = int(raw["n"]), int(raw["u"]), int(raw["z"])
    denominator = int(raw["denominator"])
    if n != u + z or not 1 < z < u or math.gcd(u, z) != 1:
        raise ValueError("source row lies outside the coprime positive-row coordinate")
    if denominator != (1 << n) - 3**u or denominator <= 1:
        raise ArithmeticError("source denominator failed exact reconstruction")

    child = _json_integer_tuple(raw["child_bridge"], field_name="child_bridge")
    parent = _json_integer_tuple(raw["parent_bridge"], field_name="parent_bridge")
    _validate_bridge(child, u=u, z=z, field_name="child_bridge")
    _validate_bridge(parent, u=u, z=z, field_name="parent_bridge")
    if child == parent or any(left > right for left, right in zip(child, parent, strict=True)):
        raise ArithmeticError("source bridges are not strictly coordinatewise comparable")
    if max(child) != int(raw["child_height"]) or max(parent) != int(raw["parent_height"]):
        raise ArithmeticError("source bridge height failed reconstruction")
    child_area = sum(child[:-1])
    parent_area = sum(parent[:-1])
    if child_area != int(raw["child_area"]) or parent_area != int(raw["parent_area"]):
        raise ArithmeticError("source bridge area failed reconstruction")
    if parent_area - child_area != int(raw["filter_area"]):
        raise ArithmeticError("source filter area failed reconstruction")

    contacts = tuple(phase for phase, (left, right) in enumerate(zip(child, parent, strict=True)) if left < right)
    if not contacts or contacts[-1] >= u:
        raise ArithmeticError("source interval has no proper interior contact support")
    p, q = contacts[0], contacts[-1]

    child_loss = bridge_root_loss(child, u=u, z=z)
    parent_loss = bridge_root_loss(parent, u=u, z=z)
    loss_difference = parent_loss - child_loss
    if loss_difference <= 0:
        raise ArithmeticError("comparable parent did not have larger rooted loss")

    input_root_state_gap = int(raw["root_state_gap"])
    d, d_remainder = divmod(input_root_state_gap, 4)
    if d <= 0 or d_remainder:
        raise ArithmeticError("input root-state gap is not a positive multiple of 4")
    v2_d, v3_d = _valuation(d, 2), _valuation(d, 3)
    odd_d = d >> v2_d
    terminal_distance = u - q
    first_exponent = p + (p * z) // u - parent[p]

    recomputed_weight = 6 * loss_difference
    quotient, quotient_remainder = divmod(recomputed_weight, denominator)
    root_gap, root_gap_remainder = divmod(recomputed_weight, 6 * denominator)
    winding, winding_remainder = divmod(recomputed_weight, 3 * denominator)
    if quotient_remainder or root_gap_remainder or winding_remainder:
        raise ArithmeticError("recomputed loss difference is not full-D neutral")

    input_weight = int(raw["positive_filter_weight"])
    input_quotient = int(raw["positive_weight_quotient"])
    input_winding = int(raw["positive_winding"])
    reconstruction_checks = {
        "positive weight": input_weight == recomputed_weight,
        "positive quotient": input_quotient == quotient == 24 * d,
        "positive winding": input_winding == winding == 8 * d,
        "root-state gap": input_root_state_gap == root_gap == 4 * d,
    }
    failed_reconstruction = [name for name, holds in reconstruction_checks.items() if not holds]
    if failed_reconstruction:
        raise ArithmeticError(f"source/recomputed mismatch: {', '.join(failed_reconstruction)}")

    exact_first = first_exponent == 2 + v2_d
    front_bound = p <= 2 + v2_d
    terminal_bound = terminal_distance <= 1 + v3_d
    terminal_if_coprime = d % 3 == 0 or q == u - 1
    odd_rhs = 3 ** (u - 1 - p)
    odd_lhs = odd_d * denominator
    scaled_rhs = 3**u
    scaled_lhs = odd_d * denominator * 3 ** (3 + v2_d)
    odd_skip = odd_lhs >= odd_rhs
    scaled_skip = scaled_lhs >= scaled_rhs
    theorem_checks = {
        "exact first exponent": exact_first,
        "front contact bound": front_bound,
        "terminal contact bound": terminal_bound,
        "terminal contact for 3-coprime skip": terminal_if_coprime,
        "odd-part skip inequality": odd_skip,
        "scaled skip inequality": scaled_skip,
    }
    failed_theorems = [name for name, holds in theorem_checks.items() if not holds]
    if failed_theorems:
        raise ArithmeticError(f"skip theorem replay failed: {', '.join(failed_theorems)}")

    front_saturated = p == 2 + v2_d
    terminal_saturated = terminal_distance == 1 + v3_d
    return {
        "schema_version": SCHEMA_VERSION,
        "source_schema_version": SOURCE_SCHEMA_VERSION,
        "source_ordinal": source_ordinal,
        "pair_id": raw["pair_id"],
        "n": n,
        "u": u,
        "z": z,
        "denominator": denominator,
        "filter_generators": int(raw["filter_generators"]),
        "d": d,
        "v2_d": v2_d,
        "v3_d": v3_d,
        "odd_d": odd_d,
        "first_contact_p": p,
        "last_contact_q": q,
        "terminal_distance_Q": terminal_distance,
        "first_contact_exponent_e_p": first_exponent,
        "contact_count": len(contacts),
        "contact_phases": json.dumps(contacts, separators=(",", ":")),
        "child_root_loss": child_loss,
        "parent_root_loss": parent_loss,
        "root_loss_difference": loss_difference,
        "input_positive_filter_weight": input_weight,
        "recomputed_positive_filter_weight": recomputed_weight,
        "input_positive_weight_quotient": input_quotient,
        "recomputed_positive_weight_quotient": quotient,
        "input_positive_winding": input_winding,
        "recomputed_positive_winding": winding,
        "input_root_state_gap": input_root_state_gap,
        "recomputed_root_state_gap": root_gap,
        "exact_first_exponent": int(exact_first),
        "front_contact_bound": int(front_bound),
        "terminal_contact_bound": int(terminal_bound),
        "terminal_contact_if_3_coprime": int(terminal_if_coprime),
        "odd_skip_inequality": int(odd_skip),
        "scaled_skip_inequality": int(scaled_skip),
        "front_bound_saturated": int(front_saturated),
        "terminal_bound_saturated": int(terminal_saturated),
        "front_terminal_seam_saturated": int(front_saturated and terminal_saturated),
        "odd_skip_slack": odd_lhs - odd_rhs,
        "scaled_skip_slack": scaled_lhs - scaled_rhs,
        "all_checks_hold": 1,
    }


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        records=prefix.with_name(prefix.name + "_records.csv"),
        failures=prefix.with_name(prefix.name + "_failures.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


def _write_atomic(path: Path, text: str) -> None:
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def _write_json_atomic(path: Path, payload: object) -> None:
    _write_atomic(path, json.dumps(payload, indent=2, sort_keys=True) + "\n")


def _append_jsonl(handle: TextIO, payload: object) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()
    os.fsync(handle.fileno())


def _stats_snapshot(state: dict[str, object]) -> dict[str, object]:
    snapshot = dict(state)
    for key in ("d_histogram", "v2_histogram", "v3_histogram", "generator_histogram", "panel_histogram"):
        counter = snapshot[key]
        if not isinstance(counter, Counter):
            raise TypeError(f"{key} is not a Counter")
        snapshot[key] = {str(label): count for label, count in sorted(counter.items(), key=lambda item: str(item[0]))}
    return snapshot


def _relative_link(path: Path, summary: Path) -> str:
    return os.path.relpath(path, summary.parent)


def _summary_text(
    *,
    metadata: dict[str, object],
    state: dict[str, object],
    paths: OutputPaths,
) -> str:
    status = str(metadata["status"])
    complete = status == "complete"
    qualifier = "complete / all exact checks passed" if complete else status
    minimum = state.get("minimum_odd_skip_slack")
    minimum_scaled = state.get("minimum_scaled_skip_slack")
    return "\n".join(
        (
            "# SDP Neutral-Skip Replay",
            "",
            f"Status: **{qualifier}**",
            "",
            "This deterministic exact-integer replay checks the pinned full-`D` comparable-interval catalog. "
            "It independently reconstructs both bridge losses and then verifies the bi-adic front contact, "
            "triadic terminal contact, and odd-part skip inequalities. The source endpoints are not asserted "
            "to be full-zero profiles, and no claim is made outside this finite catalog.",
            "",
            f"- pinned source: `{metadata['input']['path']}`",
            f"- pinned source SHA-256: `{metadata['input']['observed_sha256']}`",
            f"- expected source records: `{metadata['input']['expected_records']}`",
            f"- source rows processed: `{state['processed']}`",
            f"- accepted exact replays: `{state['accepted']}`",
            f"- failure witnesses: `{state['failed']}`",
            f"- distinct `(n,u,z,D)` panels: `{len(state['panel_histogram'])}`",
            f"- `d=1` intervals: `{state['d_one']}`",
            f"- principal (`filter_generators=1`) intervals: `{state['principal']}`",
            f"- principal `d=1` intervals: `{state['d_one_principal']}`",
            f"- `gcd(d,6)=1` intervals: `{state['coprime_six']}`",
            f"- `gcd(d,6)=1` intervals on the front/terminal seam: `{state['coprime_six_seam']}`",
            f"- exact front-bound saturations: `{state['front_saturated']}`",
            f"- exact terminal-bound saturations: `{state['terminal_saturated']}`",
            f"- simultaneous seam saturations: `{state['seam_saturated']}`",
            f"- terminal contacts (`q=u-1`): `{state['terminal_contacts']}`",
            f"- minimum odd-part skip slack: `{minimum}` at `{state.get('minimum_odd_skip_pair')}`",
            f"- minimum scaled skip slack: `{minimum_scaled}` at `{state.get('minimum_scaled_skip_pair')}`",
            f"- skip-distance histogram: `{json.dumps(_stats_snapshot(state)['d_histogram'], sort_keys=True)}`",
            f"- dyadic-valuation histogram: `{json.dumps(_stats_snapshot(state)['v2_histogram'], sort_keys=True)}`",
            f"- triadic-valuation histogram: `{json.dumps(_stats_snapshot(state)['v3_histogram'], sort_keys=True)}`",
            f"- [append-only annotated records](./{_relative_link(paths.records, paths.summary)})",
            f"- [failure witnesses](./{_relative_link(paths.failures, paths.summary)})",
            f"- [event stream](./{_relative_link(paths.events, paths.summary)})",
            f"- [checkpoint](./{_relative_link(paths.checkpoint, paths.summary)})",
            f"- [metadata](./{_relative_link(paths.metadata, paths.summary)})",
            f"- combined log: `{metadata['log_path']}`",
            f"- launch command: `{metadata['command']}`",
            f"- screen session: `{metadata['session_name']}`",
            f"- status check: `screen -ls | rg {metadata['session_name']}`",
            "",
        )
    )


def _update_state(state: dict[str, object], record: dict[str, object]) -> None:  # noqa: C901
    state["accepted"] = int(state["accepted"]) + 1
    d = int(record["d"])
    v2_d = int(record["v2_d"])
    v3_d = int(record["v3_d"])
    generators = int(record["filter_generators"])
    panel = f"{record['n']},{record['u']},{record['z']},{record['denominator']}"
    for key, label in (
        ("d_histogram", d),
        ("v2_histogram", v2_d),
        ("v3_histogram", v3_d),
        ("generator_histogram", generators),
        ("panel_histogram", panel),
    ):
        counter = state[key]
        if not isinstance(counter, Counter):
            raise TypeError(f"{key} is not a Counter")
        counter[label] += 1
    if d == 1:
        state["d_one"] = int(state["d_one"]) + 1
    if generators == 1:
        state["principal"] = int(state["principal"]) + 1
    if d == generators == 1:
        state["d_one_principal"] = int(state["d_one_principal"]) + 1
    if math.gcd(d, 6) == 1:
        state["coprime_six"] = int(state["coprime_six"]) + 1
        if int(record["first_contact_p"]) == 2 and int(record["last_contact_q"]) == int(record["u"]) - 1:
            state["coprime_six_seam"] = int(state["coprime_six_seam"]) + 1
    if int(record["front_bound_saturated"]):
        state["front_saturated"] = int(state["front_saturated"]) + 1
    if int(record["terminal_bound_saturated"]):
        state["terminal_saturated"] = int(state["terminal_saturated"]) + 1
    if int(record["front_terminal_seam_saturated"]):
        state["seam_saturated"] = int(state["seam_saturated"]) + 1
    if int(record["last_contact_q"]) == int(record["u"]) - 1:
        state["terminal_contacts"] = int(state["terminal_contacts"]) + 1

    odd_slack = int(record["odd_skip_slack"])
    scaled_slack = int(record["scaled_skip_slack"])
    if state["minimum_odd_skip_slack"] is None or odd_slack < int(state["minimum_odd_skip_slack"]):
        state["minimum_odd_skip_slack"] = odd_slack
        state["minimum_odd_skip_pair"] = record["pair_id"]
    if state["minimum_scaled_skip_slack"] is None or scaled_slack < int(state["minimum_scaled_skip_slack"]):
        state["minimum_scaled_skip_slack"] = scaled_slack
        state["minimum_scaled_skip_pair"] = record["pair_id"]


def _initial_state() -> dict[str, object]:
    return {
        "processed": 0,
        "accepted": 0,
        "failed": 0,
        "d_one": 0,
        "principal": 0,
        "d_one_principal": 0,
        "coprime_six": 0,
        "coprime_six_seam": 0,
        "front_saturated": 0,
        "terminal_saturated": 0,
        "seam_saturated": 0,
        "terminal_contacts": 0,
        "minimum_odd_skip_slack": None,
        "minimum_odd_skip_pair": None,
        "minimum_scaled_skip_slack": None,
        "minimum_scaled_skip_pair": None,
        "d_histogram": Counter(),
        "v2_histogram": Counter(),
        "v3_histogram": Counter(),
        "generator_histogram": Counter(),
        "panel_histogram": Counter(),
    }


def run_replay(  # noqa: C901
    *,
    input_pin: InputPin,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the pinned replay with exclusive, streaming outputs."""
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint/progress intervals must be positive")
    if not input_pin.path.is_file():
        raise FileNotFoundError(input_pin.path)
    observed_hash = _sha256(input_pin.path)
    if observed_hash != input_pin.sha256:
        raise ValueError(f"input SHA-256 mismatch: expected {input_pin.sha256}, observed {observed_hash}")
    with input_pin.path.open(newline="", encoding="utf-8") as source:
        header = csv.DictReader(source).fieldnames
    if header is None or not REQUIRED_FIELDS <= set(header):
        raise ValueError("input header does not provide the required replay fields")

    paths = _paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.__dict__.values() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")

    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "starting",
        "started_at_utc": _utc_now(),
        "completed_at_utc": None,
        "elapsed_seconds": 0.0,
        "sampling": "none_exhaustive_pinned_replay",
        "random_seed": None,
        "input": {
            "path": str(input_pin.path),
            "expected_sha256": input_pin.sha256,
            "observed_sha256": observed_hash,
            "expected_records": input_pin.records,
            "source_schema_version": SOURCE_SCHEMA_VERSION,
        },
        "analyzer_source": {"path": str(Path(__file__).resolve()), "sha256": _sha256(Path(__file__))},
        "output_prefix": str(output_prefix),
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    state = _initial_state()
    deferred = DeferredSignal()
    old_handlers: dict[int, object] = {}
    for signum in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        old_handlers[signum] = signal.getsignal(signum)
        signal.signal(signum, deferred.request)

    def persist(status: str, *, message: str, force_print: bool = False) -> None:
        metadata["status"] = status
        metadata["elapsed_seconds"] = time.time() - started
        checkpoint = {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "updated_at_utc": _utc_now(),
            "message": message,
            "state": _stats_snapshot(state),
            "input": metadata["input"],
            "random_seed": None,
            "command": command,
            "session_name": session_name,
        }
        _write_json_atomic(paths.checkpoint, checkpoint)
        _write_json_atomic(paths.metadata, metadata)
        _write_atomic(paths.summary, _summary_text(metadata=metadata, state=state, paths=paths))
        if force_print:
            print(
                f"[progress] status={status} processed={state['processed']} accepted={state['accepted']} "
                f"failed={state['failed']} elapsed={metadata['elapsed_seconds']:.3f}s message={message}",
                flush=True,
            )

    terminal_error: BaseException | None = None
    last_progress = started
    try:
        with (
            input_pin.path.open(newline="", encoding="utf-8") as source,
            paths.records.open("x", newline="", encoding="utf-8", buffering=1) as records_handle,
            paths.failures.open("x", encoding="utf-8", buffering=1) as failures_handle,
            paths.events.open("x", encoding="utf-8", buffering=1) as events_handle,
        ):
            writer = csv.DictWriter(records_handle, fieldnames=RECORD_FIELDS)
            writer.writeheader()
            records_handle.flush()
            os.fsync(records_handle.fileno())
            _append_jsonl(
                events_handle,
                {
                    "event": "start",
                    "at_utc": _utc_now(),
                    "input_sha256": observed_hash,
                    "expected_records": input_pin.records,
                },
            )
            persist("running", message="source pin validated; replay started", force_print=True)

            for ordinal, raw in enumerate(csv.DictReader(source), start=1):
                state["processed"] = ordinal
                try:
                    record = analyze_source_row(raw, source_ordinal=ordinal)
                except Exception as error:  # noqa: BLE001 - a malformed source row is a durable witness
                    state["failed"] = int(state["failed"]) + 1
                    _append_jsonl(
                        failures_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "source_ordinal": ordinal,
                            "pair_id": raw.get("pair_id"),
                            "error_type": type(error).__name__,
                            "error": str(error),
                            "at_utc": _utc_now(),
                        },
                    )
                else:
                    writer.writerow(record)
                    records_handle.flush()
                    _update_state(state, record)

                now = time.time()
                checkpoint_due = ordinal % checkpoint_every == 0
                progress_due = now - last_progress >= progress_seconds
                if checkpoint_due or progress_due:
                    os.fsync(records_handle.fileno())
                    _append_jsonl(
                        events_handle,
                        {
                            "event": "checkpoint",
                            "at_utc": _utc_now(),
                            "processed": state["processed"],
                            "accepted": state["accepted"],
                            "failed": state["failed"],
                            "minimum_odd_skip_slack": state["minimum_odd_skip_slack"],
                        },
                    )
                    persist("running", message="durable source-row checkpoint", force_print=True)
                    last_progress = now
                if deferred.name is not None:
                    raise InterruptedError(f"received {deferred.name} after durable row {ordinal}")

            os.fsync(records_handle.fileno())
            if int(state["processed"]) != input_pin.records:
                raise ArithmeticError(
                    f"source record-count mismatch: expected {input_pin.records}, observed {state['processed']}"
                )
            if int(state["failed"]):
                raise ArithmeticError(f"{state['failed']} source rows failed exact replay")
            if int(state["accepted"]) != input_pin.records:
                raise ArithmeticError("accepted replay count did not match the input pin")
            _append_jsonl(
                events_handle,
                {
                    "event": "complete",
                    "at_utc": _utc_now(),
                    "processed": state["processed"],
                    "accepted": state["accepted"],
                    "failed": state["failed"],
                },
            )
        metadata["status"] = "complete"
        metadata["completed_at_utc"] = _utc_now()
        metadata["elapsed_seconds"] = time.time() - started
        metadata["output_hashes"] = {str(path): _sha256(path) for path in (paths.records, paths.failures, paths.events)}
        persist("complete", message="all pinned intervals passed exact replay", force_print=True)
    except BaseException as error:
        terminal_error = error
        metadata["status"] = "interrupted" if isinstance(error, (KeyboardInterrupt, InterruptedError)) else "failed"
        metadata["completed_at_utc"] = _utc_now()
        metadata["terminal_error"] = {"type": type(error).__name__, "message": str(error)}
        metadata["elapsed_seconds"] = time.time() - started
        if paths.events.exists():
            with paths.events.open("a", encoding="utf-8") as events_handle:
                _append_jsonl(
                    events_handle,
                    {
                        "event": metadata["status"],
                        "at_utc": _utc_now(),
                        "processed": state["processed"],
                        "accepted": state["accepted"],
                        "failed": state["failed"],
                        "error_type": type(error).__name__,
                        "error": str(error),
                    },
                )
        persist(str(metadata["status"]), message=str(error), force_print=True)
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)

    if terminal_error is not None:
        raise terminal_error
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--expected-sha256", default=DEFAULT_INPUT_SHA256)
    parser.add_argument("--expected-records", type=int, default=DEFAULT_INPUT_RECORDS)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--checkpoint-every", type=int, default=50)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="sdp-neutral-skip-20260802")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/signed_descent_polygon/neutral_skip_replay_20260802.log"),
    )
    parser.add_argument("--command", default="direct invocation; detached screen wrapper not supplied")
    return parser


def main() -> int:
    args = _parser().parse_args()
    try:
        run_replay(
            input_pin=InputPin(args.input, args.expected_sha256, args.expected_records),
            output_prefix=args.output_prefix,
            checkpoint_every=args.checkpoint_every,
            progress_seconds=args.progress_seconds,
            session_name=args.session_name,
            log_path=args.log_path,
            command=args.command,
        )
    except Exception as error:  # noqa: BLE001 - CLI reports a durable terminal state when outputs exist
        print(f"error: {error}", file=sys.stderr, flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
