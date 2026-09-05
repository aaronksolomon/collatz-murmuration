#!/usr/bin/env python3
"""Run the exact IA14.6 full-phase and all-marginal oracle games."""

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
from typing import Callable, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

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
    sha256_file,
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

SCHEMA_VERSION = "ia14.6-cg0-v1"
DEFAULT_ROW = "27:17"
DEFAULT_SG_NODES = Path("working_data/cross-row-structure/IA14.5-sg1-01-nodes.csv")
DEFAULT_SG_EDGES = Path("working_data/cross-row-structure/IA14.5-sg1-01-edges.csv")
BASELINE_EXPECTED = {
    "zero": (2_752, 2_938),
    "low": (2_761, 2_934),
    "middle": (2_750, 2_939),
    "high": (2_746, 2_932),
}
PINNED_Q_VALUES = (5, 71, 355, 14_303, 71_515, 1_015_513)
BOTTOM = (-1, 0)

NODE_FIELDS = (
    "schema_version",
    "node_id",
    "target_name",
    "target_kind",
    "target_residue",
    "b",
    "c",
    "modulus",
    "carrier_key",
    "membership_sha256",
    "fiber_size",
    "variable_coordinates",
    "rho_minus",
    "rho_plus",
    "width",
    "phase_d",
    "full_miss",
    "marginal_miss",
    "target_bearing_profiles",
    "factor_json",
)
EDGE_FIELDS = (
    "schema_version",
    "edge_id",
    "parent_id",
    "child_id",
    "action",
    "target_name",
    "b",
    "c",
    "child_b",
    "child_c",
    "parent_key",
    "child_key",
    "parent_membership_sha256",
    "child_membership_sha256",
    "fiber_size",
    "variable_coordinates",
    "rho_minus",
    "rho_plus",
    "width",
    "phase_d",
    "full_miss",
    "marginal_miss",
    "target_bearing_profiles",
    "factor_json",
    "sg_overlap",
)
ROOT_FIELDS = (
    "schema_version",
    "target_name",
    "target_kind",
    "root_kind",
    "root_id",
    "carrier_key",
    "membership_sha256",
    "fiber_size",
    "variable_coordinates",
    "width",
    "phase_d",
    "full_variables",
    "full_fiber",
    "marginal_variables",
    "marginal_fiber",
    "variable_gap",
    "root_disposition",
    "full_actions_json",
    "marginal_actions_json",
    "full_chain_json",
    "marginal_chain_json",
)


@dataclass(frozen=True)
class OutputPaths:
    nodes: Path
    edges: Path
    policies: Path
    roots: Path
    witnesses: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.nodes,
            self.edges,
            self.policies,
            self.roots,
            self.witnesses,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class Split:
    q: int
    r: int


@dataclass(frozen=True)
class FactorDatum:
    q: int
    r: int
    phase_q: int
    lift: int
    capacity: int
    marginal_miss: bool
    carry_overflow: bool


@dataclass(frozen=True)
class PhaseData:
    width: int
    phase_d: int
    full_miss: bool
    marginal_miss: bool
    factors: tuple[FactorDatum, ...]


@dataclass(frozen=True)
class Node:
    node_id: str
    target: TargetSpec
    b: int
    c: int
    fiber: FiberInfo
    membership_hash: str
    phase: PhaseData
    target_hits: int


@dataclass(frozen=True)
class Branch:
    edge_id: str
    child_id: str | None
    freedom: tuple[int, int]
    full_miss: bool
    marginal_miss: bool
    factor_json: str


@dataclass(frozen=True)
class Action:
    name: str
    branches: tuple[Branch, ...]


@dataclass(frozen=True)
class CoverValue:
    freedom: tuple[int, int]
    actions: tuple[str, ...]
    adversary_edges: tuple[str, ...]


@dataclass(frozen=True)
class SGIndexes:
    nodes: dict[tuple[str, int, int, str], tuple[object, ...]]
    edges: dict[tuple[str, int, int, str, str, str], tuple[object, ...]]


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
        policies=prefix.with_name(prefix.name + "-policies.jsonl"),
        roots=prefix.with_name(prefix.name + "-roots.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def unitary_splits(value: int) -> tuple[Split, ...]:
    """Return every ordered nontrivial coprime split ``q*r=value``."""
    if value < 2:
        return ()
    remainder = value
    prime_powers: list[int] = []
    prime = 2
    while prime * prime <= remainder:
        if remainder % prime:
            prime = 3 if prime == 2 else prime + 2
            continue
        power = 1
        while remainder % prime == 0:
            remainder //= prime
            power *= prime
        prime_powers.append(power)
        prime = 3 if prime == 2 else prime + 2
    if remainder > 1:
        prime_powers.append(remainder)
    divisors = {1}
    for power in prime_powers:
        divisors |= {divisor * power for divisor in tuple(divisors)}
    return tuple(Split(q, value // q) for q in sorted(divisors) if 1 < q < value)


def _membership_hash(profiles: Sequence[ChartProfile]) -> str:
    digest = hashlib.sha256()
    for profile in sorted(profiles, key=lambda item: item.source.index):
        digest.update(profile.source.index.to_bytes(4, "big"))
    return digest.hexdigest()


def _node_id(target: TargetSpec, b: int, c: int, key: CarrierKey) -> str:
    payload = f"{target.name}|{b}|{c}|{_stable_key(key)}".encode()
    return hashlib.sha256(payload).hexdigest()[:24]


def _edge_id(node: Node, action: str, child: FiberInfo) -> str:
    payload = f"{node.node_id}|{action}|{_stable_key(child.key)}".encode()
    return hashlib.sha256(payload).hexdigest()[:24]


def phase_data(
    fiber: FiberInfo,
    *,
    target: int,
    b: int,
    c: int,
    denominator: int,
    splits: Sequence[Split],
) -> PhaseData:
    """Compute and cross-audit the exact full and factor phases."""
    modulus = (1 << b) * 3**c
    span = fiber.rho_plus - fiber.rho_minus
    if span % modulus:
        raise ArithmeticError("carrier width is not integral")
    width = span // modulus
    phase_d = (pow(modulus, -1, denominator) * (target - fiber.rho_minus)) % denominator
    full_miss = width < denominator and phase_d > width
    factors = []
    for split in splits:
        direct_phase_q = (pow(modulus, -1, split.q) * (target - fiber.rho_minus)) % split.q
        phase_q = phase_d % split.q
        if direct_phase_q != phase_q:
            raise ArithmeticError("direct and projected factor phases disagree")
        numerator = phase_d - phase_q
        if numerator % split.q:
            raise ArithmeticError("CRT lift numerator is not divisible by Q")
        lift = numerator // split.q
        if not 0 <= lift < split.r:
            raise ArithmeticError("CRT lift lies outside its residue range")
        marginal_miss = phase_q > width
        capacity = -1 if marginal_miss else (width - phase_q) // split.q
        carry_overflow = not marginal_miss and lift > capacity
        if full_miss != (marginal_miss or carry_overflow):
            raise ArithmeticError("factor lift-capacity decomposition failed")
        factors.append(
            FactorDatum(
                q=split.q,
                r=split.r,
                phase_q=phase_q,
                lift=lift,
                capacity=capacity,
                marginal_miss=marginal_miss,
                carry_overflow=carry_overflow,
            )
        )
    marginal_miss = any(item.marginal_miss for item in factors)
    if marginal_miss and not full_miss:
        raise ArithmeticError("a marginal miss did not imply the full-D miss")
    return PhaseData(width, phase_d, full_miss, marginal_miss, tuple(factors))


def _factor_json(phase: PhaseData) -> str:
    return json.dumps(
        [
            {
                "q": item.q,
                "r": item.r,
                "phase_q": item.phase_q,
                "lift": item.lift,
                "capacity": item.capacity,
                "marginal_miss": item.marginal_miss,
                "carry_overflow": item.carry_overflow,
            }
            for item in phase.factors
        ],
        separators=(",", ":"),
        sort_keys=True,
    )


def _make_node(
    target: TargetSpec,
    b: int,
    c: int,
    fiber: FiberInfo,
    spec: RowSpec,
    splits: Sequence[Split],
) -> Node:
    phase = phase_data(
        fiber,
        target=target.residue,
        b=b,
        c=c,
        denominator=spec.denominator,
        splits=splits,
    )
    hits = sum(profile.numerator % spec.denominator == target.residue for profile in fiber.profiles)
    return Node(
        node_id=_node_id(target, b, c, fiber.key),
        target=target,
        b=b,
        c=c,
        fiber=fiber,
        membership_hash=_membership_hash(fiber.profiles),
        phase=phase,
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
    if parent_indexes != child_indexes:
        raise ArithmeticError("physical children do not partition the parent")
    return children


def _load_sg_indexes(nodes_path: Path | None, edges_path: Path | None) -> SGIndexes:
    if nodes_path is None or edges_path is None:
        return SGIndexes({}, {})
    node_index: dict[tuple[str, int, int, str], tuple[object, ...]] = {}
    with nodes_path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = (row["target_name"], int(row["b"]), int(row["c"]), row["carrier_key"])
            value = (
                row["membership_sha256"],
                int(row["fiber_size"]),
                int(row["variable_coordinates"]),
                int(row["rho_minus"]),
                int(row["rho_plus"]),
                int(row["width"]),
            )
            previous = node_index.setdefault(key, value)
            if previous != value:
                raise ArithmeticError("SG duplicate physical node is inconsistent")
    edge_index: dict[tuple[str, int, int, str, str, str], tuple[object, ...]] = {}
    with edges_path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = (
                row["target_name"],
                int(row["b"]),
                int(row["c"]),
                row["parent_key"],
                row["action"],
                row["child_key"],
            )
            value = (
                row["parent_membership_sha256"],
                row["child_membership_sha256"],
                int(row["fiber_size"]),
                int(row["variable_coordinates"]),
            )
            previous = edge_index.setdefault(key, value)
            if previous != value:
                raise ArithmeticError("SG duplicate physical edge is inconsistent")
    return SGIndexes(node_index, edge_index)


def _check_sg_node(node: Node, indexes: SGIndexes) -> bool:
    key = (node.target.name, node.b, node.c, _stable_key(node.fiber.key))
    expected = indexes.nodes.get(key)
    if expected is None:
        return False
    observed = (
        node.membership_hash,
        len(node.fiber.profiles),
        node.fiber.variable_coordinates,
        node.fiber.rho_minus,
        node.fiber.rho_plus,
        node.phase.width,
    )
    if observed != expected:
        raise ArithmeticError("CG-0 node disagrees with overlapping SG node")
    return True


def _check_sg_edge(node: Node, action: str, child: FiberInfo, indexes: SGIndexes) -> bool:
    key = (
        node.target.name,
        node.b,
        node.c,
        _stable_key(node.fiber.key),
        action,
        _stable_key(child.key),
    )
    expected = indexes.edges.get(key)
    if expected is None:
        return False
    observed = (
        node.membership_hash,
        _membership_hash(child.profiles),
        len(child.profiles),
        child.variable_coordinates,
    )
    if observed != expected:
        raise ArithmeticError("CG-0 edge disagrees with overlapping SG edge")
    return True


def _summary_text(state: dict[str, object], spec: RowSpec, paths: OutputPaths) -> str:
    return f"""# IA14.6 CG-0 Determinant-Carry Oracle — Operational Manifest

Status: {state["status"]}

Exact domain: complete canonical legal language on $({spec.n},{spec.u},{spec.z})$;
zero plus deterministic low-, middle-, and high-numerator controls.

- schema: `{SCHEMA_VERSION}`
- input: `{state["input_path"]}`
- input SHA-256: `{state["input_hash"]}`
- accepted profiles: {state["profiles"]}/{spec.expected_profiles}
- determinant: {spec.denominator}
- ordered unitary splits: `{state["q_values"]}`
- all baseline roots: {state["all_roots"]}
- false-hard baseline roots: {state["false_hard_roots"]}
- prior candidate incidences: {state["candidate_incidences"]}
- reachable marginal-survivor nodes: {state["nodes"]}
- physical child edges: {state["edges"]}
- completed paired-DP nodes: {state["policy_nodes"]}
- full-D leaf branches: {state["full_miss_edges"]}
- marginal leaf branches: {state["marginal_miss_edges"]}
- SG node overlaps: {state["sg_node_overlaps"]}
- SG edge overlaps: {state["sg_edge_overlaps"]}
- primary disposition: `{state["panel_disposition"]}`
- independent tags: `{state["tags"]}`
- false-hard control-envelope status: `{state["false_hard_envelope"]}`
- all-root control-envelope status: `{state["all_root_envelope"]}`
- target vectors: `{state["target_vectors"]}`
- current stage: `{state["stage"]}`
- current layer: `{state["current_layer"]}`
- current node: `{state["current_node"]}`
- frontier size: {state["frontier_size"]}
- frontier head/tail: `{state["frontier_sample"]}`
- stopped by: `{state["stopped_by"]}`
- failure: `{state["failure"]}`
- session: `{state["session_name"]}`
- command: `{state["command"]}`
- status check: `screen -ls | rg {state["session_name"]}`
- log: `{state["log_path"]}`

Artifacts: `{paths.nodes}`, `{paths.edges}`, `{paths.policies}`,
`{paths.roots}`, `{paths.witnesses}`, `{paths.failures}`, `{paths.events}`,
and `{paths.checkpoint}`.

Scope: one exact finite phase-only calibration row. No abstract-carry,
actual-window, all-row, scale-transfer, or cycle-exclusion claim follows.
"""


def _node_record(node: Node) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "node_id": node.node_id,
        "target_name": node.target.name,
        "target_kind": node.target.kind,
        "target_residue": node.target.residue,
        "b": node.b,
        "c": node.c,
        "modulus": (1 << node.b) * 3**node.c,
        "carrier_key": _stable_key(node.fiber.key),
        "membership_sha256": node.membership_hash,
        "fiber_size": len(node.fiber.profiles),
        "variable_coordinates": node.fiber.variable_coordinates,
        "rho_minus": node.fiber.rho_minus,
        "rho_plus": node.fiber.rho_plus,
        "width": node.phase.width,
        "phase_d": node.phase.phase_d,
        "full_miss": int(node.phase.full_miss),
        "marginal_miss": int(node.phase.marginal_miss),
        "target_bearing_profiles": node.target_hits,
        "factor_json": _factor_json(node.phase),
    }


def _build_action(
    node: Node,
    action_name: str,
    *,
    spec: RowSpec,
    splits: Sequence[Split],
    indexes: SGIndexes,
    edge_writer: csv.DictWriter,
    register: Callable[[Node], Node],
) -> tuple[Action, int, int, int]:
    child_b = node.b + int(action_name == "prefix")
    child_c = node.c + int(action_name == "suffix")
    children = _partition(node, child_b=child_b, child_c=child_c)
    branches = []
    full_misses = marginal_misses = overlaps = 0
    for child in children:
        child_node = _make_node(node.target, child_b, child_c, child, spec, splits)
        if child_node.phase.marginal_miss and not child_node.phase.full_miss:
            raise ArithmeticError("marginal/full miss nesting failed")
        registered: Node | None = None
        if not child_node.phase.marginal_miss:
            registered = register(child_node)
        edge_id = _edge_id(node, action_name, child)
        overlap = _check_sg_edge(node, action_name, child, indexes)
        factor_json = _factor_json(child_node.phase)
        edge_writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "edge_id": edge_id,
                "parent_id": node.node_id,
                "child_id": "" if registered is None else registered.node_id,
                "action": action_name,
                "target_name": node.target.name,
                "b": node.b,
                "c": node.c,
                "child_b": child_b,
                "child_c": child_c,
                "parent_key": _stable_key(node.fiber.key),
                "child_key": _stable_key(child.key),
                "parent_membership_sha256": node.membership_hash,
                "child_membership_sha256": child_node.membership_hash,
                "fiber_size": len(child.profiles),
                "variable_coordinates": child.variable_coordinates,
                "rho_minus": child.rho_minus,
                "rho_plus": child.rho_plus,
                "width": child_node.phase.width,
                "phase_d": child_node.phase.phase_d,
                "full_miss": int(child_node.phase.full_miss),
                "marginal_miss": int(child_node.phase.marginal_miss),
                "target_bearing_profiles": child_node.target_hits,
                "factor_json": factor_json,
                "sg_overlap": int(overlap),
            }
        )
        branches.append(
            Branch(
                edge_id=edge_id,
                child_id=None if registered is None else registered.node_id,
                freedom=(child.variable_coordinates, len(child.profiles)),
                full_miss=child_node.phase.full_miss,
                marginal_miss=child_node.phase.marginal_miss,
                factor_json=factor_json,
            )
        )
        full_misses += int(child_node.phase.full_miss)
        marginal_misses += int(child_node.phase.marginal_miss)
        overlaps += int(overlap)
    if not branches:
        raise ArithmeticError("boundary action has no physical children")
    return Action(action_name, tuple(branches)), full_misses, marginal_misses, overlaps


def _compute_mode(
    nodes: dict[str, Node],
    actions: dict[str, tuple[Action, ...]],
    *,
    mode: str,
) -> dict[str, CoverValue]:
    if mode not in {"full", "marginal"}:
        raise ValueError("unknown cover mode")
    values: dict[str, CoverValue] = {}
    ordered = sorted(nodes.values(), key=lambda item: (item.b + item.c, item.b, item.c), reverse=True)
    for node in ordered:
        node_actions = actions[node.node_id]
        if not node_actions:
            value = CoverValue(BOTTOM, (), ())
        else:
            options: list[tuple[tuple[int, int], str, tuple[str, ...]]] = []
            for action in node_actions:
                scored = []
                for branch in action.branches:
                    rejected = branch.full_miss if mode == "full" else branch.marginal_miss
                    if rejected:
                        score = branch.freedom
                    else:
                        if branch.child_id is None:
                            raise ArithmeticError("surviving branch lacks a registered child")
                        score = values[branch.child_id].freedom
                    scored.append((score, branch.edge_id))
                worst = min(score for score, _edge_id_value in scored)
                worst_edges = tuple(sorted(edge for score, edge in scored if score == worst))
                options.append((worst, action.name, worst_edges))
            best = max(score for score, _action_name, _edges in options)
            ties = [item for item in options if item[0] == best]
            value = CoverValue(
                freedom=best,
                actions=tuple(sorted(item[1] for item in ties)),
                adversary_edges=tuple(sorted({edge for item in ties for edge in item[2]})),
            )
        values[node.node_id] = value
    return values


def _canonical_chain(
    root_id: str,
    values: dict[str, CoverValue],
    edge_lookup: dict[str, Branch],
    *,
    mode: str,
) -> list[dict[str, object]]:
    chain = []
    current = root_id
    seen = set()
    while True:
        if current in seen:
            raise ArithmeticError("canonical policy chain is cyclic")
        seen.add(current)
        value = values[current]
        item: dict[str, object] = {
            "node_id": current,
            "value": value.freedom,
            "actions": value.actions,
        }
        if not value.adversary_edges:
            item["terminal"] = "exhausted_survivor"
            chain.append(item)
            return chain
        edge_id = min(value.adversary_edges)
        branch = edge_lookup[edge_id]
        item["edge_id"] = edge_id
        rejected = branch.full_miss if mode == "full" else branch.marginal_miss
        if rejected:
            item["terminal"] = f"{mode}_miss"
            item["leaf_freedom"] = branch.freedom
            chain.append(item)
            return chain
        if branch.child_id is None:
            raise ArithmeticError("canonical surviving edge has no child")
        chain.append(item)
        current = branch.child_id


def _find_joint_leaf(
    root_id: str,
    values: dict[str, CoverValue],
    actions: dict[str, tuple[Action, ...]],
    edge_lookup: dict[str, Branch],
) -> Branch | None:
    stack = [root_id]
    seen = set()
    while stack:
        node_id = stack.pop()
        if node_id in seen:
            continue
        seen.add(node_id)
        value = values[node_id]
        if not value.actions:
            continue
        selected_action = min(value.actions)
        action = next(item for item in actions[node_id] if item.name == selected_action)
        for branch in action.branches:
            if branch.full_miss:
                if not branch.marginal_miss:
                    return branch
                continue
            if branch.child_id is None:
                raise ArithmeticError("full-D survivor lacks a registered child")
            stack.append(branch.child_id)
    return None


def _lower_median(values: Sequence[int]) -> int:
    if not values:
        return -1
    ordered = sorted(values)
    return ordered[(len(ordered) - 1) // 2]


def _target_vector(records: Sequence[dict[str, object]]) -> tuple[int, ...]:
    if not records:
        return (-1,) * 7
    full = [int(item["full_variables"]) for item in records]
    marginal = [int(item["marginal_variables"]) for item in records]
    return (
        min(full),
        _lower_median(full),
        max(full),
        min(marginal),
        _lower_median(marginal),
        max(marginal),
        max(left - right for left, right in zip(full, marginal, strict=True)),
    )


def _inside_envelope(zero: Sequence[int], controls: Sequence[Sequence[int]]) -> bool:
    if not controls:
        raise ArithmeticError("control envelope is empty")
    return all(
        min(vector[index] for vector in controls) <= value <= max(vector[index] for vector in controls)
        for index, value in enumerate(zero)
    )


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    spec: RowSpec,
    input_path: Path,
    output_prefix: Path,
    sg_nodes_path: Path | None,
    sg_edges_path: Path | None,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    max_nodes: int,
    max_edges: int,
    session_name: str,
    log_path: Path,
    command: str,
    expected_hash: str | None = PINNED_INPUT_HASH,
    expected_denominator: int | None = PINNED_DENOMINATOR,
    expected_profiles: int | None = PINNED_PROFILES,
    expected_mechanical_numerator: int | None = PINNED_MECHANICAL_NUMERATOR,
    baseline_expected: dict[str, tuple[int, int]] | None = BASELINE_EXPECTED,
    expected_q_values: tuple[int, ...] | None = PINNED_Q_VALUES,
    require_sg_overlap: bool = True,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if checkpoint_every < 1 or not 0 < heartbeat_seconds <= 3:
        raise ValueError("checkpoint must be positive and heartbeat must lie in (0,3]")
    if wall_seconds <= 0 or max_nodes < 1 or max_edges < 1:
        raise ValueError("resource ceilings must be positive")
    if expected_denominator is not None and spec.denominator != expected_denominator:
        raise ArithmeticError("row denominator does not match pinned value")
    if expected_profiles is not None and spec.expected_profiles != expected_profiles:
        raise ArithmeticError("row population does not match pinned value")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if existing := [path for path in paths.all_paths() if path.exists()]:
        raise FileExistsError(f"refusing to overwrite {existing[0]}")

    actual_hash = sha256_file(input_path)
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "input_path": str(input_path),
        "input_hash": actual_hash,
        "profiles": 0,
        "q_values": [],
        "all_roots": 0,
        "false_hard_roots": 0,
        "candidate_incidences": 0,
        "nodes": 0,
        "edges": 0,
        "policy_nodes": 0,
        "full_miss_edges": 0,
        "marginal_miss_edges": 0,
        "sg_node_overlaps": 0,
        "sg_edge_overlaps": 0,
        "panel_disposition": None,
        "tags": [],
        "false_hard_envelope": None,
        "all_root_envelope": None,
        "target_vectors": {},
        "stage": "opening",
        "current_layer": None,
        "current_node": None,
        "frontier_size": 0,
        "frontier_sample": [],
        "completed_targets": [],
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
    nodes_h, edges_h, policies_h, roots_h, witnesses_h, failures_h, events_h = handles
    node_writer = csv.DictWriter(nodes_h, fieldnames=NODE_FIELDS)
    edge_writer = csv.DictWriter(edges_h, fieldnames=EDGE_FIELDS)
    root_writer = csv.DictWriter(roots_h, fieldnames=ROOT_FIELDS)
    for writer in (node_writer, edge_writer, root_writer):
        writer.writeheader()
    for handle in handles:
        _durable_flush(handle)

    frontier: deque[str] = deque()

    def persist() -> None:
        state["updated_unix"] = time.time()
        state["frontier_size"] = len(frontier)
        front = list(frontier)
        state["frontier_sample"] = front[:10] + (["..."] if len(front) > 20 else []) + front[-10:]
        _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")
        _write_atomic(paths.summary, _summary_text(state, spec, paths))

    def stop_if_requested() -> None:
        if deferred.signal_name is not None:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped
        if time.time() - float(state["started_unix"]) > wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped
        if int(state["nodes"]) > max_nodes:
            state["stopped_by"] = "node_ceiling"
            raise ProbeStopped
        if int(state["edges"]) > max_edges:
            state["stopped_by"] = "edge_ceiling"
            raise ProbeStopped

    def progress() -> None:
        stop_if_requested()
        for handle in handles:
            _durable_flush(handle)
        persist()
        print(
            f"[progress] stage={state['stage']} layer={state['current_layer']} "
            f"nodes={state['nodes']} edges={state['edges']} frontier={len(frontier)} "
            f"policy={state['policy_nodes']}",
            file=out,
            flush=True,
        )

    def heartbeat() -> None:
        while not stop_heartbeat.wait(heartbeat_seconds):
            print(
                f"[heartbeat] stage={state['stage']} layer={state['current_layer']} "
                f"nodes={state['nodes']} edges={state['edges']} frontier={len(frontier)}",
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
    edge_lookup: dict[str, Branch] = {}
    roots_by_target: dict[str, list[str]] = defaultdict(list)
    root_kind: dict[str, str] = {}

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
        if actual_hash != (expected_hash or actual_hash):
            raise ArithmeticError("input hash mismatch")
        if (
            expected_mechanical_numerator is not None
            and max(item.numerator for item in profiles) != expected_mechanical_numerator
        ):
            raise ArithmeticError("mechanical numerator does not match pinned value")

        splits = unitary_splits(spec.denominator)
        q_values = tuple(split.q for split in splits)
        state["q_values"] = list(q_values)
        if expected_q_values is not None and q_values != expected_q_values:
            raise ArithmeticError("ordered unitary factor split audit failed")
        indexes = _load_sg_indexes(sg_nodes_path, sg_edges_path)

        def register(node: Node) -> Node:
            previous = nodes.get(node.node_id)
            if previous is not None:
                if previous.membership_hash != node.membership_hash:
                    raise ArithmeticError("same physical node has inconsistent membership")
                return previous
            if len(nodes) >= max_nodes:
                state["stopped_by"] = "node_ceiling"
                raise ProbeStopped
            nodes[node.node_id] = node
            frontier.append(node.node_id)
            overlap = _check_sg_node(node, indexes)
            state["sg_node_overlaps"] = int(state["sg_node_overlaps"]) + int(overlap)
            node_writer.writerow(_node_record(node))
            state["nodes"] = len(nodes)
            return node

        state["stage"] = "baseline"
        chart = _chart_profiles(profiles, spec, 0)
        targets = _targets(profiles, spec, 0)
        fibers = compile_fibers(chart, spec=spec, b=2, c=1)
        for target in targets:
            false_hard = candidate_incidences = all_roots = 0
            for compiled in fibers:
                fiber = compiled.fiber
                phase = phase_data(
                    fiber,
                    target=target.residue,
                    b=2,
                    c=1,
                    denominator=spec.denominator,
                    splits=splits,
                )
                state_value = compiled_state(compiled, target.residue)
                window = candidate_window(
                    residue=target.residue,
                    denominator=spec.denominator,
                    rho_minus=fiber.rho_minus,
                    rho_plus=fiber.rho_plus,
                    state=state_value,
                    modulus=12,
                )
                if (window.count > 0) != (not phase.full_miss):
                    raise ArithmeticError("candidate aggregation and full phase disagree")
                if not window.count:
                    continue
                node = _make_node(target, 2, 1, fiber, spec, splits)
                registered = register(node)
                all_roots += 1
                candidate_incidences += window.count
                kind = "target_bearing" if node.target_hits else "false_hard"
                if kind == "false_hard":
                    false_hard += 1
                roots_by_target[target.name].append(registered.node_id)
                previous_kind = root_kind.setdefault(registered.node_id, kind)
                if previous_kind != kind:
                    raise ArithmeticError("root kind is inconsistent")
            if baseline_expected is not None:
                expected = baseline_expected[target.name]
                if (false_hard, candidate_incidences) != expected:
                    raise ArithmeticError(f"baseline checksum failed for {target.name}")
            state["all_roots"] = int(state["all_roots"]) + all_roots
            state["false_hard_roots"] = int(state["false_hard_roots"]) + false_hard
            state["candidate_incidences"] = int(state["candidate_incidences"]) + candidate_incidences
        progress()

        state["stage"] = "building_dag"
        processed = 0
        while frontier:
            stop_if_requested()
            node_id = frontier.popleft()
            node = nodes[node_id]
            state["current_node"] = node_id
            state["current_layer"] = node.b + node.c
            node_actions = []
            for action_name, available in (
                ("prefix", node.b < spec.n),
                ("suffix", node.c < spec.u),
            ):
                if not available:
                    continue
                action, full_count, marginal_count, overlap_count = _build_action(
                    node,
                    action_name,
                    spec=spec,
                    splits=splits,
                    indexes=indexes,
                    edge_writer=edge_writer,
                    register=register,
                )
                node_actions.append(action)
                for branch in action.branches:
                    previous = edge_lookup.setdefault(branch.edge_id, branch)
                    if previous != branch:
                        raise ArithmeticError("edge ID collision")
                state["edges"] = int(state["edges"]) + len(action.branches)
                state["full_miss_edges"] = int(state["full_miss_edges"]) + full_count
                state["marginal_miss_edges"] = int(state["marginal_miss_edges"]) + marginal_count
                state["sg_edge_overlaps"] = int(state["sg_edge_overlaps"]) + overlap_count
                stop_if_requested()
            actions[node_id] = tuple(node_actions)
            if not node_actions and not node.target_hits:
                raise ArithmeticError("false-hard branch survived the exhausted boundary")
            processed += 1
            if processed % checkpoint_every == 0:
                progress()
        if require_sg_overlap and (int(state["sg_node_overlaps"]) == 0 or int(state["sg_edge_overlaps"]) == 0):
            raise ArithmeticError("SG checksum had no physical overlap")
        progress()

        state["stage"] = "dynamic_programming"
        full_values = _compute_mode(nodes, actions, mode="full")
        marginal_values = _compute_mode(nodes, actions, mode="marginal")
        ordered_nodes = sorted(nodes.values(), key=lambda item: (item.b + item.c, item.b, item.c), reverse=True)
        for index, node in enumerate(ordered_nodes, start=1):
            full = full_values[node.node_id]
            marginal = marginal_values[node.node_id]
            if marginal.freedom > full.freedom:
                raise ArithmeticError("all-marginal value exceeds the full-D ceiling")
            _write_jsonl(
                policies_h,
                {
                    "schema_version": SCHEMA_VERSION,
                    "node_id": node.node_id,
                    "target_name": node.target.name,
                    "b": node.b,
                    "c": node.c,
                    "full_value": full.freedom,
                    "full_actions": full.actions,
                    "full_adversary_edges": full.adversary_edges,
                    "marginal_value": marginal.freedom,
                    "marginal_actions": marginal.actions,
                    "marginal_adversary_edges": marginal.adversary_edges,
                },
            )
            state["policy_nodes"] = index
            if index % checkpoint_every == 0:
                progress()

        state["stage"] = "summarizing"
        records_by_target: dict[str, list[dict[str, object]]] = defaultdict(list)
        for target in targets:
            for root_id in roots_by_target[target.name]:
                node = nodes[root_id]
                full = full_values[root_id]
                marginal = marginal_values[root_id]
                kind = root_kind[root_id]
                if kind == "false_hard" and (full.freedom == BOTTOM or marginal.freedom == BOTTOM):
                    raise ArithmeticError("false-hard root has an infeasible exhausted cover")
                full_chain = _canonical_chain(root_id, full_values, edge_lookup, mode="full")
                marginal_chain = _canonical_chain(root_id, marginal_values, edge_lookup, mode="marginal")
                if full.freedom[0] >= 3 and marginal.freedom[0] < 3:
                    disposition = "CG-0C"
                elif marginal.freedom[0] >= 3:
                    disposition = "CG-0Q"
                else:
                    disposition = "subthreshold"
                record: dict[str, object] = {
                    "schema_version": SCHEMA_VERSION,
                    "target_name": target.name,
                    "target_kind": target.kind,
                    "root_kind": kind,
                    "root_id": root_id,
                    "carrier_key": _stable_key(node.fiber.key),
                    "membership_sha256": node.membership_hash,
                    "fiber_size": len(node.fiber.profiles),
                    "variable_coordinates": node.fiber.variable_coordinates,
                    "width": node.phase.width,
                    "phase_d": node.phase.phase_d,
                    "full_variables": full.freedom[0],
                    "full_fiber": full.freedom[1],
                    "marginal_variables": marginal.freedom[0],
                    "marginal_fiber": marginal.freedom[1],
                    "variable_gap": full.freedom[0] - marginal.freedom[0],
                    "root_disposition": disposition,
                    "full_actions_json": json.dumps(full.actions),
                    "marginal_actions_json": json.dumps(marginal.actions),
                    "full_chain_json": json.dumps(full_chain, separators=(",", ":")),
                    "marginal_chain_json": json.dumps(marginal_chain, separators=(",", ":")),
                }
                root_writer.writerow(record)
                records_by_target[target.name].append(record)
                if kind == "false_hard" and disposition == "CG-0C":
                    joint_leaf = _find_joint_leaf(root_id, full_values, actions, edge_lookup)
                    if joint_leaf is None:
                        raise ArithmeticError("carry-essential value gap lacks a joint-carry leaf")
                    _write_jsonl(
                        witnesses_h,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "witness": "carry_essential_value_gap",
                            "target_name": target.name,
                            "root_id": root_id,
                            "full_value": full.freedom,
                            "marginal_value": marginal.freedom,
                            "joint_leaf_edge": joint_leaf.edge_id,
                            "joint_leaf_freedom": joint_leaf.freedom,
                            "joint_leaf_factors": json.loads(joint_leaf.factor_json),
                            "full_chain": full_chain,
                            "marginal_chain": marginal_chain,
                        },
                    )
            state["completed_targets"] = [*state["completed_targets"], target.name]
            progress()

        zero_false = [item for item in records_by_target["zero"] if item["root_kind"] == "false_hard"]
        full_variables = [int(item["full_variables"]) for item in zero_false]
        marginal_variables = [int(item["marginal_variables"]) for item in zero_false]
        if all(value >= 3 for value in full_variables):
            primary = "CG-0H"
        elif any(value >= 3 for value in full_variables):
            primary = "CG-0M"
        else:
            primary = "CG-0R"
        tags = []
        if splits and all(value >= 3 for value in marginal_variables):
            tags.append("CG-0Q")
        if splits and any(
            full >= 3 and marginal < 3 for full, marginal in zip(full_variables, marginal_variables, strict=True)
        ):
            tags.append("CG-0C")
        if not splits:
            tags.append("CG-0F")

        target_vectors: dict[str, dict[str, tuple[int, ...]]] = {}
        for target in targets:
            all_records = records_by_target[target.name]
            false_records = [item for item in all_records if item["root_kind"] == "false_hard"]
            target_vectors[target.name] = {
                "all": _target_vector(all_records),
                "false_hard": _target_vector(false_records),
            }
        controls = ("low", "middle", "high")
        false_inside = _inside_envelope(
            target_vectors["zero"]["false_hard"],
            [target_vectors[name]["false_hard"] for name in controls],
        )
        all_inside = _inside_envelope(
            target_vectors["zero"]["all"],
            [target_vectors[name]["all"] for name in controls],
        )
        if false_inside:
            tags.append("CG-0G")
        state["panel_disposition"] = primary
        state["tags"] = tags
        state["false_hard_envelope"] = "inside" if false_inside else "outside"
        state["all_root_envelope"] = "inside" if all_inside else "outside"
        state["target_vectors"] = target_vectors
        state["status"] = "complete"
        state["stage"] = "complete"
        state["current_node"] = None
        state["current_layer"] = None
        _write_jsonl(events_h, {"schema_version": SCHEMA_VERSION, "event": "complete", "state": state})
        progress()
        print(
            f"[complete] disposition={primary} tags={tags} nodes={state['nodes']} edges={state['edges']}",
            file=out,
            flush=True,
        )
    except ProbeStopped:
        state["status"] = "partial"
        state["panel_disposition"] = "CG-0U"
        state["stage"] = "stopped"
        _write_jsonl(events_h, {"schema_version": SCHEMA_VERSION, "event": "stopped", "state": state})
        persist()
        print(f"[stopped] reason={state['stopped_by']}", file=out, flush=True)
    except Exception as exc:
        state["status"] = "failed"
        state["panel_disposition"] = "CG-0A"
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
    parser.add_argument("--sg-nodes-path", type=Path, default=DEFAULT_SG_NODES)
    parser.add_argument("--sg-edges-path", type=Path, default=DEFAULT_SG_EDGES)
    parser.add_argument("--checkpoint-every", type=int, default=250)
    parser.add_argument("--heartbeat-seconds", type=float, default=2)
    parser.add_argument("--wall-seconds", type=float, default=7200)
    parser.add_argument("--max-nodes", type=int, default=500_000)
    parser.add_argument("--max-edges", type=int, default=2_000_000)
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
        sg_nodes_path=args.sg_nodes_path,
        sg_edges_path=args.sg_edges_path,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        max_nodes=args.max_nodes,
        max_edges=args.max_edges,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0 if state["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
