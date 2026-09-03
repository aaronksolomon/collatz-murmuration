#!/usr/bin/env python3
"""Run the exact IA14.5 coupled-slack survivor game."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shlex
import signal
import sys
import threading
import time
from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia14_hc0_reference import rho_by_definition
from tools.probe_ia142_ar0a import CarrierKey, RowSpec, parse_rows
from tools.probe_ia142_ar0b import (
    ChartProfile,
    FiberInfo,
    TargetSpec,
    _chart_profiles,
    _durable_flush,
    _fiber_info,
    _stable_key,
    _targets,
    _write_atomic,
    _write_jsonl,
    carrier_key,
    target_jet_state,
)
from tools.probe_ia142_ar1b import compile_fibers, compiled_state
from tools.probe_ia144_hq1a import (
    PINNED_DENOMINATOR,
    PINNED_INPUT_HASH,
    PINNED_MECHANICAL_NUMERATOR,
    PINNED_PROFILES,
    candidate_window,
    load_ap2a_profiles,
)

SCHEMA_VERSION = "ia14.5-sg1-v1"
DEFAULT_ROW = "27:17"
BASELINE_EXPECTED = {
    "zero": (2_752, 2_938),
    "low": (2_761, 2_934),
    "middle": (2_750, 2_939),
    "high": (2_746, 2_932),
}

NODE_FIELDS = (
    "schema_version",
    "node_id",
    "target_name",
    "target_kind",
    "target_residue",
    "b",
    "c",
    "modulus",
    "candidate",
    "carrier_key",
    "membership_sha256",
    "fiber_size",
    "variable_coordinates",
    "rho_minus",
    "rho_plus",
    "state",
    "low_slack",
    "high_slack",
    "width",
    "target_bearing_profiles",
)
EDGE_FIELDS = (
    "schema_version",
    "parent_id",
    "child_id",
    "action",
    "status",
    "terminal_reason",
    "selected_digit",
    "b",
    "c",
    "child_b",
    "child_c",
    "target_name",
    "candidate",
    "parent_key",
    "child_key",
    "parent_membership_sha256",
    "child_membership_sha256",
    "parent_low",
    "parent_high",
    "child_low_direct",
    "child_high_direct",
    "low_cost_direct",
    "high_cost_direct",
    "low_cost_symbolic",
    "high_cost_symbolic",
    "fiber_size",
    "variable_coordinates",
)
SUMMARY_FIELDS = (
    "schema_version",
    "target_name",
    "target_kind",
    "baseline_nodes",
    "min_forced_variables",
    "min_forced_fiber",
    "max_exist_variables",
    "max_exist_fiber",
    "max_exist_length",
    "forced_loss_types",
    "exist_loss_types",
    "game_vector_json",
    "disposition",
)


@dataclass(frozen=True)
class OutputPaths:
    nodes: Path
    edges: Path
    terminals: Path
    policies: Path
    worst: Path
    targets: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.nodes,
            self.edges,
            self.terminals,
            self.policies,
            self.worst,
            self.targets,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class Node:
    node_id: str
    target: TargetSpec
    b: int
    c: int
    candidate: int
    fiber: FiberInfo
    membership_hash: str
    state: int
    low: int
    high: int
    target_hits: int


@dataclass(frozen=True)
class Terminal:
    reason: str
    freedom: tuple[int, int]
    edge_ids: tuple[str, ...]


@dataclass(frozen=True)
class Action:
    name: str
    successors: tuple[str, ...]
    terminal: Terminal | None
    edge_count: int


@dataclass(frozen=True)
class GameValue:
    forced: tuple[int, int]
    forced_types: frozenset[str]
    forced_actions: tuple[str, ...]
    forced_successors: tuple[str, ...]
    exist_length: int
    exist_freedom: tuple[int, int]
    exist_types: frozenset[str]
    exist_actions: tuple[str, ...]
    exist_successors: tuple[str, ...]


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Internal cooperative-stop marker."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        nodes=prefix.with_name(prefix.name + "-nodes.csv"),
        edges=prefix.with_name(prefix.name + "-edges.csv"),
        terminals=prefix.with_name(prefix.name + "-terminals.jsonl"),
        policies=prefix.with_name(prefix.name + "-policies.jsonl"),
        worst=prefix.with_name(prefix.name + "-worst.jsonl"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _membership_hash(profiles: Sequence[ChartProfile]) -> str:
    digest = hashlib.sha256()
    for profile in sorted(profiles, key=lambda item: item.source.index):
        digest.update(profile.source.index.to_bytes(4, "big"))
    return digest.hexdigest()


def _node_id(target: TargetSpec, b: int, c: int, candidate: int, key: CarrierKey) -> str:
    payload = f"{target.name}|{b}|{c}|{candidate}|{_stable_key(key)}".encode()
    return hashlib.sha256(payload).hexdigest()[:24]


def _crt(two_value: int, two_modulus: int, three_value: int, three_modulus: int) -> int:
    multiplier = ((three_value - two_value) * pow(two_modulus, -1, three_modulus)) % three_modulus
    return two_value + two_modulus * multiplier


def prefix_lifts(key: CarrierKey, *, target: int, n: int, u: int, b: int, c: int) -> tuple[int, int]:
    """Return the two full CRT lifts at a prefix refinement."""
    two_modulus = 1 << (b + 1)
    three_modulus = 3**c
    r = sum(key.prefix)
    parent_lift = (
        pow(3, -u, two_modulus) * target - pow(3, -r, two_modulus) * rho_by_definition(key.prefix)
    ) % two_modulus
    suffix_state = (
        pow(2, -len(key.suffix), three_modulus) * rho_by_definition(key.suffix) - pow(2, -n, three_modulus) * target
    ) % three_modulus
    zero = _crt(parent_lift, two_modulus, suffix_state, three_modulus)
    one = _crt((parent_lift + (1 << b)) % two_modulus, two_modulus, suffix_state, three_modulus)
    return zero, one


def missing_suffix_lift(key: CarrierKey, *, target: int, n: int, u: int, b: int, c: int) -> int:
    """Return the structurally absent full CRT lift at a suffix refinement."""
    two_modulus = 1 << b
    three_modulus = 3 ** (c + 1)
    r = sum(key.prefix)
    prefix_state = (
        pow(3, -u, two_modulus) * target - pow(3, -r, two_modulus) * rho_by_definition(key.prefix)
    ) % two_modulus
    suffix_lift = (
        pow(2, -len(key.suffix), three_modulus) * rho_by_definition(key.suffix) - pow(2, -n, three_modulus) * target
    ) % three_modulus
    return _crt(prefix_state, two_modulus, suffix_lift, three_modulus)


def _tight_run_cost(fiber: FiberInfo, *, b: int, c: int) -> int:
    r = sum(fiber.key.prefix)
    positions = fiber.p_minus
    end = r
    while end + 1 < len(positions) and positions[end + 1] == positions[end] + 1:
        end += 1
    return sum((1 << (positions[t] - b)) * 3 ** (len(positions) - 1 - t - c) for t in range(r, end + 1))


def _one_cost(fiber: FiberInfo, *, b: int, c: int) -> int:
    r = sum(fiber.key.prefix)
    return ((1 << (fiber.p_plus[r] - b)) - 1) * 3 ** (len(fiber.p_plus) - 1 - r - c)


def _freedom(fibers: Iterable[FiberInfo]) -> tuple[int, int]:
    values = ((fiber.variable_coordinates, len(fiber.profiles)) for fiber in fibers)
    return max(values, default=(0, 0))


def _summary_text(state: dict[str, object], spec: RowSpec, paths: OutputPaths) -> str:
    return f"""# IA14.5 SG-1 Exact Slack Game — Operational Manifest

Status: {state["status"]}

Exact domain: complete canonical legal language on $({spec.n},{spec.u},{spec.z})$;
zero plus deterministic low-, middle-, and high-numerator planted controls.

- schema: `{SCHEMA_VERSION}`
- input: `{state["input_path"]}`
- input SHA-256: `{state["input_hash"]}`
- accepted profiles: {state["profiles"]}/{spec.expected_profiles}
- baseline candidate nodes: {state["baseline_nodes"]}
- reachable hard nodes: {state["nodes"]}
- legal child edges: {state["edges"]}
- terminal actions: {state["terminals"]}
- completed dynamic-programming nodes: {state["policy_nodes"]}
- panel disposition: `{state["panel_disposition"]}`
- zero selectivity: `{state["selectivity"]}`
- separating coordinates: `{state["separating_coordinates"]}`
- current stage: `{state["stage"]}`
- frontier size: {state["frontier_size"]}
- stopped by: `{state["stopped_by"]}`
- failure: `{state["failure"]}`
- session: `{state["session_name"]}`
- command: `{state["command"]}`
- status check: `screen -ls | rg {state["session_name"]}`
- log: `{state["log_path"]}`

Artifacts: `{paths.nodes}`, `{paths.edges}`, `{paths.terminals}`,
`{paths.policies}`, `{paths.worst}`, `{paths.targets}`, `{paths.failures}`,
`{paths.events}`, and `{paths.checkpoint}`.

Scope: exact finite minimax and existential boundary-grid game on one row and
four targets. No all-row exclusion, scalable policy, or zero-specific theorem
follows from this manifest.
"""


def _make_node(target: TargetSpec, b: int, c: int, candidate: int, fiber: FiberInfo, spec: RowSpec) -> Node:
    modulus = (1 << b) * 3**c
    state = target_jet_state(fiber.key, target_residue=target.residue, n=spec.n, u=spec.u, b=b, c=c)
    if candidate % modulus != state:
        raise ArithmeticError("candidate is incompatible with its carrier state")
    value = target.residue + candidate * spec.denominator
    low_num = value - fiber.rho_minus
    high_num = fiber.rho_plus - value
    if low_num % modulus or high_num % modulus:
        raise ArithmeticError("normalized carrier budgets are not integral")
    low, high = low_num // modulus, high_num // modulus
    if low < 0 or high < 0:
        raise ArithmeticError("attempted to register a non-hard game node")
    hits = sum(profile.numerator == value for profile in fiber.profiles)
    return Node(
        node_id=_node_id(target, b, c, candidate, fiber.key),
        target=target,
        b=b,
        c=c,
        candidate=candidate,
        fiber=fiber,
        membership_hash=_membership_hash(fiber.profiles),
        state=state,
        low=low,
        high=high,
        target_hits=hits,
    )


def _partition(node: Node, *, child_b: int, child_c: int) -> tuple[FiberInfo, ...]:
    groups: dict[CarrierKey, list[ChartProfile]] = defaultdict(list)
    for profile in node.fiber.profiles:
        groups[carrier_key(profile, b=child_b, c=child_c)].append(profile)
    children = tuple(
        _fiber_info(key, profiles) for key, profiles in sorted(groups.items(), key=lambda item: _stable_key(item[0]))
    )
    parent_indexes = sorted(profile.source.index for profile in node.fiber.profiles)
    child_indexes = sorted(profile.source.index for child in children for profile in child.profiles)
    if child_indexes != parent_indexes:
        raise ArithmeticError("child fibers do not form a complete parent partition")
    return children


def _edge_id(node: Node, action: str, child: FiberInfo | None, serial: int) -> str:
    suffix = "absent" if child is None else _stable_key(child.key)
    return hashlib.sha256(f"{node.node_id}|{action}|{serial}|{suffix}".encode()).hexdigest()[:24]


def _register_child(
    node: Node,
    child: FiberInfo,
    *,
    child_b: int,
    child_c: int,
    spec: RowSpec,
) -> tuple[Node | None, int, int, str]:
    modulus = (1 << child_b) * 3**child_c
    state = target_jet_state(
        child.key,
        target_residue=node.target.residue,
        n=spec.n,
        u=spec.u,
        b=child_b,
        c=child_c,
    )
    if state != node.candidate % modulus:
        return None, 0, 0, "incompatible_state"
    value = node.target.residue + node.candidate * spec.denominator
    low_num, high_num = value - child.rho_minus, child.rho_plus - value
    if low_num % modulus or high_num % modulus:
        raise ArithmeticError("refined compatible budgets are not integral")
    low, high = low_num // modulus, high_num // modulus
    if low >= 0 and high >= 0:
        return _make_node(node.target, child_b, child_c, node.candidate, child, spec), low, high, "hard"
    if low < 0 and high < 0:
        return None, low, high, "negative_both"
    return None, low, high, "negative_low" if low < 0 else "negative_high"


def _action(  # noqa: C901
    node: Node,
    action_name: str,
    *,
    spec: RowSpec,
    edge_writer: csv.DictWriter,
    terminal_handle: TextIO,
    register: object,
) -> Action:
    child_b = node.b + (action_name == "prefix")
    child_c = node.c + (action_name == "suffix")
    children = _partition(node, child_b=child_b, child_c=child_c)
    parent_modulus = (1 << node.b) * 3**node.c
    child_modulus = (1 << child_b) * 3**child_c
    compatible: list[tuple[FiberInfo, Node | None, int, int, str, str]] = []
    successors: list[str] = []
    edge_ids: list[str] = []

    selected: int
    missing = False
    if action_name == "prefix":
        lifts = prefix_lifts(
            node.fiber.key,
            target=node.target.residue,
            n=spec.n,
            u=spec.u,
            b=node.b,
            c=node.c,
        )
        residue = node.candidate % child_modulus
        if residue not in lifts:
            raise ArithmeticError("binary lift completeness failed")
        selected = lifts.index(residue)
    else:
        absent = missing_suffix_lift(
            node.fiber.key,
            target=node.target.residue,
            n=spec.n,
            u=spec.u,
            b=node.b,
            c=node.c,
        )
        residue = node.candidate % child_modulus
        missing = residue == absent
        selected = 0 if missing else 1

    prefix_bits = {child.key.prefix[-1] for child in children} if action_name == "prefix" else set()
    both_prefix = prefix_bits == {0, 1}
    for serial, child in enumerate(children, start=1):
        child_node, low, high, status = _register_child(
            node,
            child,
            child_b=child_b,
            child_c=child_c,
            spec=spec,
        )
        if action_name == "prefix":
            child_digit = child.key.prefix[-1]
            expected_compatible = child_digit == selected
        else:
            extra = len(child.key.suffix) - len(node.fiber.key.suffix) - 1
            if extra < 0 or child.key.suffix[1 + extra :] != node.fiber.key.suffix:
                raise ArithmeticError("suffix child does not extend the parent suffix")
            child_digit = extra % 2
            expected_compatible = not missing and status != "incompatible_state"
        if expected_compatible != (status != "incompatible_state"):
            raise ArithmeticError("lift digit disagrees with direct child state")

        low_cost = (child.rho_minus - node.fiber.rho_minus) // parent_modulus
        high_cost = (node.fiber.rho_plus - child.rho_plus) // parent_modulus
        if (
            child.rho_minus - node.fiber.rho_minus != low_cost * parent_modulus
            or node.fiber.rho_plus - child.rho_plus != high_cost * parent_modulus
            or low_cost < 0
            or high_cost < 0
        ):
            raise ArithmeticError("child endpoint costs are invalid")
        symbolic_low, symbolic_high = low_cost, high_cost
        if action_name == "prefix" and status != "incompatible_state":
            if selected == 0:
                if high_cost:
                    raise ArithmeticError("zero-bit child changed the parent maximum")
                if both_prefix:
                    symbolic_low = _tight_run_cost(node.fiber, b=node.b, c=node.c)
                elif low_cost:
                    raise ArithmeticError("one-child prefix transition has positive debit")
            else:
                if low_cost:
                    raise ArithmeticError("one-bit child changed the parent minimum")
                if both_prefix:
                    symbolic_high = _one_cost(node.fiber, b=node.b, c=node.c)
                elif high_cost:
                    raise ArithmeticError("one-child prefix transition has positive debit")
            if (symbolic_low, symbolic_high) != (low_cost, high_cost):
                raise ArithmeticError("prefix tight-run cost mismatch")
        if status != "incompatible_state":
            radix = 2 if action_name == "prefix" else 3
            symbolic_budget = (
                (node.low - symbolic_low) // radix,
                (node.high - symbolic_high) // radix,
            )
            if (
                (node.low - symbolic_low) % radix
                or (node.high - symbolic_high) % radix
                or symbolic_budget != (low, high)
            ):
                raise ArithmeticError("symbolic and direct budget updates differ")

        edge_id = _edge_id(node, action_name, child, serial)
        edge_ids.append(edge_id)
        if status != "incompatible_state":
            compatible.append((child, child_node, low, high, status, edge_id))
        if child_node is not None:
            registered = register(child_node)
            successors.append(registered.node_id)
        edge_writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "parent_id": node.node_id,
                "child_id": "" if child_node is None else child_node.node_id,
                "action": action_name,
                "status": status,
                "terminal_reason": "" if status == "hard" else status,
                "selected_digit": selected,
                "b": node.b,
                "c": node.c,
                "child_b": child_b,
                "child_c": child_c,
                "target_name": node.target.name,
                "candidate": node.candidate,
                "parent_key": _stable_key(node.fiber.key),
                "child_key": _stable_key(child.key),
                "parent_membership_sha256": node.membership_hash,
                "child_membership_sha256": _membership_hash(child.profiles),
                "parent_low": node.low,
                "parent_high": node.high,
                "child_low_direct": "" if status == "incompatible_state" else low,
                "child_high_direct": "" if status == "incompatible_state" else high,
                "low_cost_direct": low_cost,
                "high_cost_direct": high_cost,
                "low_cost_symbolic": symbolic_low,
                "high_cost_symbolic": symbolic_high,
                "fiber_size": len(child.profiles),
                "variable_coordinates": child.variable_coordinates,
            }
        )

    if successors:
        return Action(action_name, tuple(sorted(set(successors))), None, len(children))
    if missing:
        reason = "missing_suffix_lift"
        terminal_freedom = _freedom(children)
    elif not compatible:
        reason = "absent_compatible_child"
        terminal_freedom = _freedom(children)
    else:
        reasons = {item[4] for item in compatible}
        reason = next(iter(reasons)) if len(reasons) == 1 else "negative_mixed"
        terminal_freedom = _freedom(item[0] for item in compatible)
    terminal = Terminal(reason, terminal_freedom, tuple(edge_ids))
    _write_jsonl(
        terminal_handle,
        {
            "schema_version": SCHEMA_VERSION,
            "node_id": node.node_id,
            "target_name": node.target.name,
            "b": node.b,
            "c": node.c,
            "candidate": node.candidate,
            "action": action_name,
            "reason": reason,
            "freedom_variables": terminal_freedom[0],
            "freedom_fiber": terminal_freedom[1],
            "edge_ids": edge_ids,
        },
    )
    return Action(action_name, (), terminal, len(children))


def _compute_game(
    nodes: dict[str, Node], actions: dict[str, tuple[Action, ...]], policy_handle: TextIO
) -> dict[str, GameValue]:
    values: dict[str, GameValue] = {}
    ordered = sorted(nodes.values(), key=lambda node: (node.b + node.c, node.b, node.c), reverse=True)
    for node in ordered:
        node_actions = actions[node.node_id]
        if not node_actions:
            freedom = (node.fiber.variable_coordinates, len(node.fiber.profiles))
            value = GameValue(
                forced=freedom,
                forced_types=frozenset({"exhausted_boundary"}),
                forced_actions=(),
                forced_successors=(),
                exist_length=0,
                exist_freedom=freedom,
                exist_types=frozenset({"exhausted_boundary"}),
                exist_actions=(),
                exist_successors=(),
            )
        else:
            forced_options = []
            exist_options = []
            for action in node_actions:
                if action.terminal is not None:
                    forced_options.append(
                        (action.terminal.freedom, frozenset({action.terminal.reason}), action.name, ())
                    )
                    exist_options.append(
                        (1, action.terminal.freedom, frozenset({action.terminal.reason}), action.name, ())
                    )
                    continue
                child_values = [(child_id, values[child_id]) for child_id in action.successors]
                forced_score = min(child.forced for _, child in child_values)
                forced_ties = [(child_id, child) for child_id, child in child_values if child.forced == forced_score]
                forced_options.append(
                    (
                        forced_score,
                        frozenset().union(*(child.forced_types for _, child in forced_ties)),
                        action.name,
                        tuple(child_id for child_id, _ in forced_ties),
                    )
                )
                exist_score = max((1 + child.exist_length, child.exist_freedom) for _, child in child_values)
                exist_ties = [
                    (child_id, child)
                    for child_id, child in child_values
                    if (1 + child.exist_length, child.exist_freedom) == exist_score
                ]
                exist_options.append(
                    (
                        exist_score[0],
                        exist_score[1],
                        frozenset().union(*(child.exist_types for _, child in exist_ties)),
                        action.name,
                        tuple(child_id for child_id, _ in exist_ties),
                    )
                )
            best_forced = max(item[0] for item in forced_options)
            forced_ties = [item for item in forced_options if item[0] == best_forced]
            best_exist = max((item[0], item[1]) for item in exist_options)
            exist_ties = [item for item in exist_options if (item[0], item[1]) == best_exist]
            value = GameValue(
                forced=best_forced,
                forced_types=frozenset().union(*(item[1] for item in forced_ties)),
                forced_actions=tuple(item[2] for item in forced_ties),
                forced_successors=tuple(sorted({child for item in forced_ties for child in item[3]})),
                exist_length=best_exist[0],
                exist_freedom=best_exist[1],
                exist_types=frozenset().union(*(item[2] for item in exist_ties)),
                exist_actions=tuple(item[3] for item in exist_ties),
                exist_successors=tuple(sorted({child for item in exist_ties for child in item[4]})),
            )
        values[node.node_id] = value
        _write_jsonl(
            policy_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "node_id": node.node_id,
                "target_name": node.target.name,
                "b": node.b,
                "c": node.c,
                "candidate": node.candidate,
                "forced_variables": value.forced[0],
                "forced_fiber": value.forced[1],
                "forced_loss_types": sorted(value.forced_types),
                "forced_actions": value.forced_actions,
                "forced_successors": value.forced_successors,
                "exist_length": value.exist_length,
                "exist_variables": value.exist_freedom[0],
                "exist_fiber": value.exist_freedom[1],
                "exist_loss_types": sorted(value.exist_types),
                "exist_actions": value.exist_actions,
                "exist_successors": value.exist_successors,
            },
        )
    return values


def _canonical_chain(start: str, values: dict[str, GameValue], nodes: dict[str, Node], mode: str) -> list[str]:
    chain = [start]
    current = start
    while True:
        value = values[current]
        successors = value.forced_successors if mode == "forced" else value.exist_successors
        if not successors:
            return chain
        current = min(successors)
        chain.append(current)
        if len(chain) > len(nodes) + 1:
            raise ArithmeticError("game chain is cyclic")


def _target_record(target: TargetSpec, baseline: Sequence[str], values: dict[str, GameValue]) -> dict[str, object]:
    target_values = [values[node_id] for node_id in baseline]
    if not target_values:
        vector = (0, 0, 0, 0, 0, 0, 0)
        return {
            "schema_version": SCHEMA_VERSION,
            "target_name": target.name,
            "target_kind": target.kind,
            "baseline_nodes": 0,
            "min_forced_variables": 0,
            "min_forced_fiber": 0,
            "max_exist_variables": 0,
            "max_exist_fiber": 0,
            "max_exist_length": 0,
            "forced_loss_types": "[]",
            "exist_loss_types": "[]",
            "game_vector_json": json.dumps(vector),
            "disposition": "SG-1N",
        }
    min_forced_v = min(value.forced[0] for value in target_values)
    min_forced_f = min(value.forced[1] for value in target_values)
    max_exist_v = max(value.exist_freedom[0] for value in target_values)
    max_exist_f = max(value.exist_freedom[1] for value in target_values)
    max_length = max(value.exist_length for value in target_values)
    forced_types = sorted(set().union(*(value.forced_types for value in target_values)))
    exist_types = sorted(set().union(*(value.exist_types for value in target_values)))
    vector = (
        min_forced_v,
        min_forced_f,
        max_exist_v,
        max_exist_f,
        max_length,
        len(forced_types),
        len(exist_types),
    )
    if all(value.forced == (0, 1) and value.exist_freedom == (0, 1) for value in target_values):
        disposition = "SG-1N"
    elif all(value.forced[0] >= 3 for value in target_values):
        disposition = "SG-1P"
    elif all(value.forced[0] <= 2 for value in target_values):
        disposition = "SG-1W"
    else:
        disposition = "SG-1M"
    return {
        "schema_version": SCHEMA_VERSION,
        "target_name": target.name,
        "target_kind": target.kind,
        "baseline_nodes": len(baseline),
        "min_forced_variables": min_forced_v,
        "min_forced_fiber": min_forced_f,
        "max_exist_variables": max_exist_v,
        "max_exist_fiber": max_exist_f,
        "max_exist_length": max_length,
        "forced_loss_types": json.dumps(forced_types),
        "exist_loss_types": json.dumps(exist_types),
        "game_vector_json": json.dumps(vector),
        "disposition": disposition,
    }


def _audit_hq2h(nodes: dict[str, Node], actions: dict[str, tuple[Action, ...]]) -> None:
    prefix = [
        node
        for node in nodes.values()
        if node.target.name == "zero" and (node.b, node.c, node.candidate) == (18, 1, 47)
    ]
    if len(prefix) != 1 or (prefix[0].low, prefix[0].high) != (1, 14):
        raise ArithmeticError("HQ-2H prefix checksum parent mismatch")
    if _tight_run_cost(prefix[0].fiber, b=18, c=1) != 5:
        raise ArithmeticError("HQ-2H prefix cost checksum mismatch")
    prefix_action = next(action for action in actions[prefix[0].node_id] if action.name == "prefix")
    if prefix_action.terminal is None or prefix_action.terminal.reason != "negative_low":
        raise ArithmeticError("HQ-2H prefix checksum terminal mismatch")
    balanced = [
        node for node in nodes.values() if node.target.name == "zero" and (node.b, node.c, node.candidate) == (7, 5, 31)
    ]
    if sorted(node.low for node in balanced) != [33, 161] or len(balanced) != 2:
        raise ArithmeticError("HQ-2H balanced checksum mismatch")
    if any(_tight_run_cost(node.fiber, b=7, c=5) != 665 for node in balanced):
        raise ArithmeticError("HQ-2H balanced cost checksum mismatch")
    suffix = [
        node for node in nodes.values() if node.target.name == "zero" and (node.b, node.c, node.candidate) == (2, 9, 31)
    ]
    if len(suffix) != 1:
        raise ArithmeticError("HQ-2H suffix checksum parent mismatch")
    suffix_action = next(action for action in actions[suffix[0].node_id] if action.name == "suffix")
    if suffix_action.terminal is None or suffix_action.terminal.reason != "missing_suffix_lift":
        raise ArithmeticError("HQ-2H suffix missing-lift checksum mismatch")


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    spec: RowSpec,
    input_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_hash: str | None = PINNED_INPUT_HASH,
    expected_denominator: int | None = PINNED_DENOMINATOR,
    expected_profiles: int | None = PINNED_PROFILES,
    expected_mechanical_numerator: int | None = PINNED_MECHANICAL_NUMERATOR,
    baseline_expected: dict[str, tuple[int, int]] | None = BASELINE_EXPECTED,
    require_hq2h_checksums: bool = True,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if checkpoint_every < 1 or not 0 < heartbeat_seconds <= 3 or wall_seconds <= 0:
        raise ValueError("checkpoint and wall must be positive; heartbeat must lie in (0,3]")
    if expected_denominator is not None and spec.denominator != expected_denominator:
        raise ArithmeticError("row denominator does not match pinned value")
    if expected_profiles is not None and spec.expected_profiles != expected_profiles:
        raise ArithmeticError("row population does not match pinned value")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if existing := [path for path in paths.all_paths() if path.exists()]:
        raise FileExistsError(f"refusing to overwrite {existing[0]}")

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "input_path": str(input_path),
        "input_hash": expected_hash or "unchecked",
        "profiles": 0,
        "baseline_nodes": 0,
        "nodes": 0,
        "edges": 0,
        "terminals": 0,
        "policy_nodes": 0,
        "panel_disposition": None,
        "selectivity": None,
        "separating_coordinates": [],
        "stage": "opening",
        "frontier_size": 0,
        "frontier": [],
        "completed_targets": [],
        "current_node": None,
        "current_layer": None,
        "stopped_by": None,
        "failure": None,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
        "updated_unix": time.time(),
    }
    deferred = DeferredSignal()
    stop_heartbeat = threading.Event()
    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    (nodes_h, edges_h, terminals_h, policies_h, worst_h, targets_h, failures_h, events_h) = handles
    node_writer = csv.DictWriter(nodes_h, fieldnames=NODE_FIELDS)
    edge_writer = csv.DictWriter(edges_h, fieldnames=EDGE_FIELDS)
    target_writer = csv.DictWriter(targets_h, fieldnames=SUMMARY_FIELDS)
    for writer in (node_writer, edge_writer, target_writer):
        writer.writeheader()
    for handle in handles:
        _durable_flush(handle)

    frontier: deque[str] = deque()

    def persist() -> None:
        state["updated_unix"] = time.time()
        state["frontier_size"] = len(frontier)
        state["frontier"] = list(frontier)
        _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")
        _write_atomic(paths.summary, _summary_text(state, spec, paths))

    def stop_if_requested() -> None:
        if deferred.signal_name is not None:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped
        if time.time() - float(state["started_unix"]) > wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped

    def progress() -> None:
        stop_if_requested()
        for handle in handles:
            _durable_flush(handle)
        persist()
        print(
            f"[progress] stage={state['stage']} nodes={state['nodes']} edges={state['edges']} "
            f"frontier={len(frontier)} policy={state['policy_nodes']}",
            file=out,
            flush=True,
        )

    def heartbeat() -> None:
        while not stop_heartbeat.wait(heartbeat_seconds):
            print(
                f"[heartbeat] stage={state['stage']} nodes={state['nodes']} "
                f"edges={state['edges']} frontier={len(frontier)}",
                file=out,
                flush=True,
            )

    old_handlers = {sig: signal.getsignal(sig) for sig in (signal.SIGINT, signal.SIGTERM)}
    for sig in old_handlers:
        signal.signal(sig, deferred.request)
    heartbeat_thread = threading.Thread(target=heartbeat, daemon=True)
    heartbeat_thread.start()
    persist()
    nodes: dict[str, Node] = {}
    actions: dict[str, tuple[Action, ...]] = {}
    baseline: dict[str, list[str]] = defaultdict(list)

    def register(node: Node) -> Node:
        previous = nodes.get(node.node_id)
        if previous is not None:
            if previous.membership_hash != node.membership_hash:
                raise ArithmeticError("same game key has inconsistent membership")
            return previous
        nodes[node.node_id] = node
        frontier.append(node.node_id)
        node_writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "node_id": node.node_id,
                "target_name": node.target.name,
                "target_kind": node.target.kind,
                "target_residue": node.target.residue,
                "b": node.b,
                "c": node.c,
                "modulus": (1 << node.b) * 3**node.c,
                "candidate": node.candidate,
                "carrier_key": _stable_key(node.fiber.key),
                "membership_sha256": node.membership_hash,
                "fiber_size": len(node.fiber.profiles),
                "variable_coordinates": node.fiber.variable_coordinates,
                "rho_minus": node.fiber.rho_minus,
                "rho_plus": node.fiber.rho_plus,
                "state": node.state,
                "low_slack": node.low,
                "high_slack": node.high,
                "width": node.low + node.high,
                "target_bearing_profiles": node.target_hits,
            }
        )
        state["nodes"] = len(nodes)
        return node

    try:
        _write_jsonl(events_h, {"schema_version": SCHEMA_VERSION, "event": "start", "state": state})
        state["stage"] = "loading_profiles"
        profiles = load_ap2a_profiles(
            input_path=input_path,
            spec=spec,
            expected_hash=expected_hash,
            progress_every=checkpoint_every,
            progress=lambda _item: progress(),
        )
        state["profiles"] = len(profiles)
        if (
            expected_mechanical_numerator is not None
            and max(item.numerator for item in profiles) != expected_mechanical_numerator
        ):
            raise ArithmeticError("mechanical numerator does not match pinned value")
        chart = _chart_profiles(profiles, spec, 0)
        targets = _targets(profiles, spec, 0)
        state["stage"] = "baseline"
        fibers = compile_fibers(chart, spec=spec, b=2, c=1)
        for target in targets:
            false_hard = candidates = 0
            for compiled in fibers:
                fiber = compiled.fiber
                state_value = compiled_state(compiled, target.residue)
                window = candidate_window(
                    residue=target.residue,
                    denominator=spec.denominator,
                    rho_minus=fiber.rho_minus,
                    rho_plus=fiber.rho_plus,
                    state=state_value,
                    modulus=12,
                )
                if not window.count:
                    continue
                hits = any(profile.numerator % spec.denominator == target.residue for profile in fiber.profiles)
                false_hard += int(not hits)
                candidates += window.count
                assert window.first is not None and window.last is not None
                for candidate in range(window.first, window.last + 1, 12):
                    node = register(_make_node(target, 2, 1, candidate, fiber, spec))
                    baseline[target.name].append(node.node_id)
            if baseline_expected is not None and (false_hard, candidates) != baseline_expected[target.name]:
                raise ArithmeticError(f"baseline checksum failed for {target.name}")
        state["baseline_nodes"] = sum(len(values) for values in baseline.values())
        progress()

        state["stage"] = "building_dag"
        processed = 0
        while frontier:
            stop_if_requested()
            node_id = frontier.popleft()
            node = nodes[node_id]
            state["current_node"] = node_id
            node_actions = []
            if node.b < spec.n:
                node_actions.append(
                    _action(
                        node,
                        "prefix",
                        spec=spec,
                        edge_writer=edge_writer,
                        terminal_handle=terminals_h,
                        register=register,
                    )
                )
            if node.c < spec.u:
                node_actions.append(
                    _action(
                        node,
                        "suffix",
                        spec=spec,
                        edge_writer=edge_writer,
                        terminal_handle=terminals_h,
                        register=register,
                    )
                )
            actions[node_id] = tuple(node_actions)
            state["edges"] = int(state["edges"]) + sum(action.edge_count for action in node_actions)
            state["terminals"] = int(state["terminals"]) + sum(action.terminal is not None for action in node_actions)
            processed += 1
            if processed % checkpoint_every == 0:
                progress()
        if require_hq2h_checksums:
            _audit_hq2h(nodes, actions)
        progress()

        state["stage"] = "dynamic_programming"
        values = _compute_game(nodes, actions, policies_h)
        state["policy_nodes"] = len(values)
        progress()

        state["stage"] = "summarizing"
        records = []
        target_by_name = {target.name: target for target in targets}
        for name in ("zero", "low", "middle", "high"):
            record = _target_record(target_by_name[name], baseline[name], values)
            records.append(record)
            target_writer.writerow(record)
            for node_id in baseline[name]:
                value = values[node_id]
                _write_jsonl(
                    worst_h,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "target_name": name,
                        "baseline_node": node_id,
                        "forced_chain": _canonical_chain(node_id, values, nodes, "forced"),
                        "exist_chain": _canonical_chain(node_id, values, nodes, "exist"),
                        "forced_tie_dag": "policies.jsonl",
                        "exist_tie_dag": "policies.jsonl",
                        "forced_variables": value.forced[0],
                        "forced_fiber": value.forced[1],
                        "exist_length": value.exist_length,
                        "exist_variables": value.exist_freedom[0],
                        "exist_fiber": value.exist_freedom[1],
                    },
                )
            state["completed_targets"] = [*state["completed_targets"], name]
            progress()
        zero_record = records[0]
        controls = records[1:]
        zero_vector = tuple(json.loads(str(zero_record["game_vector_json"])))
        control_vectors = [tuple(json.loads(str(record["game_vector_json"]))) for record in controls]
        separating = [
            index
            for index, value in enumerate(zero_vector)
            if not min(vector[index] for vector in control_vectors)
            <= value
            <= max(vector[index] for vector in control_vectors)
        ]
        state["selectivity"] = "SG-1Z" if separating else "SG-1G"
        state["separating_coordinates"] = separating
        state["panel_disposition"] = zero_record["disposition"]
        state["status"] = "complete"
        state["stage"] = "complete"
        state["current_node"] = None
        _write_jsonl(events_h, {"schema_version": SCHEMA_VERSION, "event": "complete", "state": state})
        progress()
        print(
            f"[complete] disposition={state['panel_disposition']} selectivity={state['selectivity']} "
            f"nodes={state['nodes']} edges={state['edges']}",
            file=out,
            flush=True,
        )
    except ProbeStopped:
        state["status"] = "partial"
        state["stage"] = "stopped"
        _write_jsonl(events_h, {"schema_version": SCHEMA_VERSION, "event": "stopped", "state": state})
        persist()
        print(f"[stopped] reason={state['stopped_by']}", file=out, flush=True)
    except Exception as exc:
        state["status"] = "failed"
        state["stage"] = "failed"
        state["failure"] = f"{type(exc).__name__}: {exc}"
        _write_jsonl(failures_h, {"schema_version": SCHEMA_VERSION, "event": "failure", "state": state})
        _write_jsonl(events_h, {"schema_version": SCHEMA_VERSION, "event": "failure", "state": state})
        persist()
        print(f"[failure] {state['failure']}", file=out, flush=True)
        raise
    finally:
        stop_heartbeat.set()
        heartbeat_thread.join(timeout=heartbeat_seconds + 1)
        for handle in handles:
            _durable_flush(handle)
            handle.close()
        for sig, handler in old_handlers.items():
            signal.signal(sig, handler)
    return state


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", default=DEFAULT_ROW)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2)
    parser.add_argument("--wall-seconds", type=float, default=7200)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    spec = parse_rows(args.row)[0]
    command = shlex.join([str(Path(__file__).resolve()), *(argv if argv is not None else sys.argv[1:])])
    state = run_probe(
        spec=spec,
        input_path=args.input_path,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0 if state["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
