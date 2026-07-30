#!/usr/bin/env python3
"""Analyze exact atom decompositions inside repeated fixed-height CTF fibers."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import signal
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402
from tools.probe_ctf_cap_towers import cap_residues  # noqa: E402
from tools.probe_ctf_exchange_incidence import cyclic_support_span, exchange_response  # noqa: E402
from tools.probe_ctf_global_scale_wall import response_numerators  # noqa: E402

SCHEMA_VERSION = "ctf-closure-fixed-height-atoms-v1"

MEMBER_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "fixed_residue",
    "class_size",
    "contains_zero_control",
    "member_kind",
    "member_key",
    "input_ordinal",
    "height",
    "bridge",
    "native_source",
    "native_residue",
    "homogenization_multiplier",
    "fixed_source",
    "fixed_residue_scaled",
    "fixed_residue_direct",
    "cap_residues",
    "proper_zero_depths",
    "cap_primitive",
    "full_zero",
)

PAIR_FIELDS = (
    "schema_version",
    "pair_id",
    "n",
    "u",
    "z",
    "denominator",
    "fixed_residue",
    "fiber_size",
    "left_member_key",
    "right_member_key",
    "left_member_numeric_key",
    "right_member_numeric_key",
    "left_member_kind",
    "right_member_kind",
    "left_input_ordinal",
    "right_input_ordinal",
    "left_height",
    "right_height",
    "left_bridge",
    "right_bridge",
    "rank",
    "edit_support",
    "comparable",
    "comparability_direction",
    "geodesic_splitter_count",
    "strict_rank_splitter_count",
    "geodesic_splitter_member_keys",
    "strict_rank_splitter_member_keys",
    "canonical_splitter_member_key",
    "canonical_splitter_numeric_key",
    "canonical_left_rank",
    "canonical_right_rank",
    "canonical_left_pair_id",
    "canonical_right_pair_id",
    "fixed_height_interval_atom",
    "fixed_height_strict_rank_atom",
    "meet_bridge",
    "join_bridge",
    "meet_fixed_residue",
    "join_fixed_residue",
    "meet_in_endpoint_fiber",
    "join_in_endpoint_fiber",
    "valuation_source_identity",
    "valuation_class_identity",
    "delta_fixed_source",
    "integral_response",
    "response_numerators",
    "response_character_quotient",
    "response_integral_valid",
    "response_sign_pattern",
    "response_support",
    "response_support_size",
    "response_cyclic_span",
    "response_l1",
    "response_linf",
    "standard_tree_sha256",
    "least_standard_node",
    "least_standard_node_depth",
    "least_standard_left_child_length",
    "least_standard_right_child_length",
    "least_standard_seam_location",
    "least_standard_left_support",
    "least_standard_right_support",
    "left_mix",
    "right_mix",
    "standard_seam_splittable",
    "m3_expected_match",
    "m3_match",
    "m3_pair_id",
    "m3_history_pointer",
    "m3_endpoints_valid",
    "m3_same_height",
    "m3_delta_v_scaled_valid",
    "m3_delta_y_scaled_valid",
    "m3_tail_shared_exactly",
    "m3_terminal_zero",
    "m3_common_tail_scale",
    "m3_certificate_valid",
    "validation_ok",
    "validation_failures",
)

ATOM_FIELDS = PAIR_FIELDS

FIBER_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "fixed_residue",
    "members",
    "pairs",
    "interval_atoms",
    "strict_rank_atoms",
    "interval_only_atoms",
    "atom_union_records",
    "decomposable_pairs",
    "geodesically_splittable_pairs",
    "standard_seam_splittable_pairs",
    "comparable_pairs",
    "meet_in_fiber_pairs",
    "join_in_fiber_pairs",
    "m3_expected_matches",
    "m3_matches",
    "m3_certified_matches",
    "m3_missing_expected_matches",
    "validation_failures",
    "maximum_rank",
    "maximum_decomposition_depth",
)

ROW_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "repeated_fibers",
    "members",
    "pairs",
    "interval_atoms",
    "strict_rank_atoms",
    "interval_only_atoms",
    "atom_union_records",
    "decomposable_pairs",
    "geodesically_splittable_pairs",
    "standard_seam_splittable_pairs",
    "comparable_pairs",
    "meet_in_fiber_pairs",
    "join_in_fiber_pairs",
    "m3_expected_matches",
    "m3_matches",
    "m3_certified_matches",
    "m3_missing_expected_matches",
    "validation_failures",
    "maximum_fiber_size",
    "maximum_rank",
    "maximum_decomposition_depth",
)


class _SignalStop(RuntimeError):
    """Internal exception used to checkpoint a terminating process."""

    def __init__(self, signal_name: str) -> None:
        super().__init__(signal_name)
        self.signal_name = signal_name


@dataclass
class DeferredSignal:
    """Remember a process signal and raise only at a durable operation boundary."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        """Record the first requested signal without interrupting an active write."""
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name

    def raise_if_requested(self) -> None:
        """Raise the internal stop exception at a caller-declared safe boundary."""
        if self.signal_name is not None:
            raise _SignalStop(self.signal_name)


@dataclass(frozen=True)
class RowMath:
    """Exact arithmetic attached to one fixed mechanical row."""

    n: int
    u: int
    z: int
    denominator: int
    increments: tuple[int, ...]
    weights: tuple[int, ...]


@dataclass(frozen=True)
class Member:
    """One independently reconstructed member of a repeated fixed-height fiber."""

    row: RowMath
    fixed_residue: int
    class_size: int
    contains_zero_control: bool
    member_kind: str
    member_key: str
    input_ordinal: int | None
    height: int
    bridge: tuple[int, ...]
    native_source: tuple[int, ...]
    native_residue: int
    homogenization_multiplier: int
    fixed_source: tuple[int, ...]
    cap_residues: tuple[int, ...]

    @property
    def numeric_key(self) -> tuple[object, ...]:
        """Return the frozen numeric tie-break key for this member."""
        kind_code = 0 if self.member_kind == "zero_control" else 1
        ordinal = -1 if self.input_ordinal is None else self.input_ordinal
        return (self.height, self.bridge, kind_code, ordinal)


@dataclass(frozen=True)
class StandardNode:
    """One node of the lower-mechanical standard-word Farey tree."""

    start: int
    u: int
    z: int
    left: StandardNode | None = None
    right: StandardNode | None = None

    @property
    def stop(self) -> int:
        return self.start + self.u

    def payload(self) -> list[object]:
        """Return the canonical recursively nested serialization payload."""
        return [
            self.start,
            self.u,
            self.z,
            None if self.left is None else self.left.payload(),
            None if self.right is None else self.right.payload(),
        ]


@dataclass
class PairNode:
    """Mutable pair analysis used while canonical child identifiers are linked."""

    pair_id: str
    left: Member
    right: Member
    rank: int
    geodesic_splitters: tuple[Member, ...]
    strict_splitters: tuple[Member, ...]
    canonical_splitter: Member | None
    canonical_child_ranks: tuple[int, int] | None
    canonical_child_ids: tuple[str, str] | None = None
    record: dict[str, object] | None = None


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _bool_text(value: bool) -> str:
    return "1" if value else "0"


def _parse_bool(value: str, *, field: str) -> bool:
    if value in {"1", "true", "True"}:
        return True
    if value in {"0", "false", "False"}:
        return False
    raise ValueError(f"{field} is not a boolean flag: {value!r}")


def _parse_vector(value: str, *, field: str, length: int | None = None) -> tuple[int, ...]:
    try:
        decoded = json.loads(value)
    except json.JSONDecodeError as error:
        raise ValueError(f"{field} is not valid JSON") from error
    if not isinstance(decoded, list) or any(isinstance(item, bool) or not isinstance(item, int) for item in decoded):
        raise ValueError(f"{field} is not an integer vector")
    vector = tuple(decoded)
    if length is not None and len(vector) != length:
        raise ValueError(f"{field} has length {len(vector)}, expected {length}")
    return vector


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        _flush(handle, sync=True)
    temporary.replace(path)


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(text)
        _flush(handle, sync=True)
    temporary.replace(path)


def _flush(handle, *, sync: bool = False) -> None:
    handle.flush()
    if sync:
        os.fsync(handle.fileno())


def is_legal_bridge(bridge: Sequence[int], increments: Sequence[int]) -> bool:
    """Return whether ``bridge`` is endpoint-displayed and legal on ``increments``."""
    return (
        len(bridge) == len(increments) + 1
        and bridge[0] == 0
        and bridge[-1] == 0
        and all(value >= 0 for value in bridge)
        and all(bridge[index + 1] <= bridge[index] + increments[index] for index in range(len(increments)))
    )


def fixed_source(bridge: Sequence[int], *, homogeneous_height: int) -> tuple[int, ...]:
    """Return the exact source displayed at one common height."""
    if max(bridge) > homogeneous_height:
        raise ValueError("bridge exceeds the declared homogeneous height")
    return tuple(1 << (homogeneous_height - value) for value in bridge[:-1])


def character(source: Sequence[int], weights: Sequence[int]) -> int:
    """Return the exact scalar mechanical character."""
    if len(source) != len(weights):
        raise ValueError("source and weight dimensions differ")
    return sum(value * weight for value, weight in zip(source, weights, strict=True))


def profile_rank(left: Sequence[int], right: Sequence[int]) -> int:
    """Return the frozen L1 profile-edit rank."""
    if len(left) != len(right):
        raise ValueError("profile ranks require equal dimensions")
    return sum(abs(first - second) for first, second in zip(left[:-1], right[:-1], strict=True))


def coordinatewise_between(candidate: Sequence[int], left: Sequence[int], right: Sequence[int]) -> bool:
    """Return whether a profile lies in the coordinatewise lattice interval."""
    if len(candidate) != len(left) or len(left) != len(right):
        raise ValueError("betweenness vectors have incompatible dimensions")
    return all(
        min(first, second) <= value <= max(first, second)
        for value, first, second in zip(candidate, left, right, strict=True)
    )


def lower_mechanical_word(u: int, z: int) -> tuple[int, ...]:
    """Return the phase-zero lower-mechanical word of length ``u`` and weight ``z``."""
    if u < 1 or not 0 <= z <= u:
        raise ValueError("invalid lower-mechanical word parameters")
    return tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))


def farey_parents(u: int, z: int) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return the ordered determinant-one Farey parents of a coprime interior pair."""
    if not (u > 1 and 0 < z < u):
        raise ValueError("Farey parents require an interior non-leaf pair")
    for left_u in range(1, u):
        numerator = left_u * z - 1
        if numerator >= 0 and numerator % u == 0:
            left_z = numerator // u
            right = (u - left_u, z - left_z)
            if 0 <= left_z <= left_u and 0 <= right[1] <= right[0]:
                return (left_u, left_z), right
    raise ArithmeticError(f"no determinant-one parents for {(u, z)}")


def standard_word_tree(u: int, z: int, *, start: int = 0) -> StandardNode:
    """Build and independently verify the canonical phase-zero standard-word tree."""
    if (u, z) in {(1, 0), (1, 1)}:
        return StandardNode(start=start, u=u, z=z)
    left_pair, right_pair = farey_parents(u, z)
    left = standard_word_tree(*left_pair, start=start)
    right = standard_word_tree(*right_pair, start=start + left_pair[0])
    node = StandardNode(start=start, u=u, z=z, left=left, right=right)
    reconstructed = standard_tree_word(node)
    if reconstructed != lower_mechanical_word(u, z):
        raise ArithmeticError("standard-word Farey tree failed phase-zero reconstruction")
    return node


def standard_tree_word(node: StandardNode) -> tuple[int, ...]:
    """Read the exact lower-mechanical word from the tree leaves."""
    if node.left is None or node.right is None:
        if node.left is not None or node.right is not None or node.u != 1 or node.z not in {0, 1}:
            raise ValueError("malformed standard-word leaf")
        return (node.z,)
    return standard_tree_word(node.left) + standard_tree_word(node.right)


def least_standard_node(node: StandardNode, support: Sequence[int]) -> StandardNode:
    """Return the smallest standard-tree interval containing nonempty ``support``."""
    points = tuple(sorted(set(support)))
    if not points or points[0] < node.start or points[-1] >= node.stop:
        raise ValueError("edit support lies outside the standard-tree root")
    current = node
    while current.left is not None and current.right is not None:
        if points[-1] < current.left.stop:
            current = current.left
        elif points[0] >= current.right.start:
            current = current.right
        else:
            break
    return current


def standard_node_depth(root: StandardNode, target: StandardNode) -> int:
    """Return the edge depth of ``target`` inside ``root``."""
    if root is target:
        return 0
    for child in (root.left, root.right):
        if child is not None and child.start <= target.start and target.stop <= child.stop:
            return 1 + standard_node_depth(child, target)
    raise ValueError("target node is not contained in the standard-word tree")


def standard_tree_sha256(tree: StandardNode) -> str:
    """Return the digest of the canonical compact tree payload."""
    payload = _json(tree.payload()).encode()
    return hashlib.sha256(payload).hexdigest()


def _row_math(n: int, u: int, z: int, denominator: int) -> RowMath:
    if z != n - u or denominator != (1 << n) - 3**u or denominator <= 1:
        raise ValueError(f"invalid row arithmetic for {(n, u)}")
    increments = mechanical_increments(u, z)
    weights = mechanical_weights(u, z)
    return RowMath(n=n, u=u, z=z, denominator=denominator, increments=increments, weights=weights)


def reconstruct_member(  # noqa: C901
    raw: dict[str, str],
    *,
    expected_schema: str | None = None,
) -> Member:
    """Independently reconstruct and validate one incidence-member row."""
    missing = tuple(field for field in MEMBER_FIELDS if field not in raw)
    if missing:
        raise ValueError(f"member input is missing fields: {missing}")
    schema = raw["schema_version"]
    if not schema or (expected_schema is not None and schema != expected_schema):
        raise ValueError("member schema version is empty or inconsistent")
    n = int(raw["n"])
    u = int(raw["u"])
    z = int(raw["z"])
    denominator = int(raw["denominator"])
    row = _row_math(n, u, z, denominator)
    bridge = _parse_vector(raw["bridge"], field="bridge", length=u + 1)
    if not is_legal_bridge(bridge, row.increments):
        raise ValueError(f"member {raw['member_key']!r} is not a legal endpoint-displayed bridge")
    height = max(bridge)
    if height != int(raw["height"]) or height > z:
        raise ValueError("stored member height failed reconstruction")
    native_source = tuple(1 << (height - value) for value in bridge[:-1])
    if native_source != _parse_vector(raw["native_source"], field="native_source", length=u):
        raise ValueError("stored native source failed reconstruction")
    native_residue = character(native_source, row.weights) % denominator
    if native_residue != int(raw["native_residue"]):
        raise ValueError("stored native residue failed reconstruction")
    multiplier = 1 << (z - height)
    if multiplier != int(raw["homogenization_multiplier"]):
        raise ValueError("stored homogenization multiplier failed reconstruction")
    source = fixed_source(bridge, homogeneous_height=z)
    if source != _parse_vector(raw["fixed_source"], field="fixed_source", length=u):
        raise ValueError("stored fixed source failed reconstruction")
    fixed_residue = character(source, row.weights) % denominator
    if (
        fixed_residue != int(raw["fixed_residue"])
        or fixed_residue != int(raw["fixed_residue_scaled"])
        or fixed_residue != int(raw["fixed_residue_direct"])
        or fixed_residue != multiplier * native_residue % denominator
    ):
        raise ValueError("stored fixed-height residue failed reconstruction")
    stored_caps = _parse_vector(raw["cap_residues"], field="cap_residues", length=height + 1)
    reconstructed_caps = cap_residues(bridge, weights=row.weights, denominator=denominator)
    if stored_caps != reconstructed_caps:
        raise ValueError("stored raw cap residues failed reconstruction")
    proper_zeros = tuple(index for index, residue in enumerate(stored_caps[:-1]) if residue == 0)
    if proper_zeros != _parse_vector(raw["proper_zero_depths"], field="proper_zero_depths"):
        raise ValueError("stored proper-zero depths failed reconstruction")
    if _parse_bool(raw["cap_primitive"], field="cap_primitive") != (not proper_zeros):
        raise ValueError("stored cap-primitivity flag failed reconstruction")
    if _parse_bool(raw["full_zero"], field="full_zero") != (stored_caps[-1] == 0):
        raise ValueError("stored full-zero flag failed reconstruction")
    member_kind = raw["member_kind"]
    if member_kind not in {"positive", "zero_control"}:
        raise ValueError(f"unknown member kind {member_kind!r}")
    ordinal = None if raw["input_ordinal"] == "" else int(raw["input_ordinal"])
    if (member_kind == "positive") != (ordinal is not None):
        raise ValueError("member kind and input ordinal disagree")
    if member_kind == "zero_control" and (height != 0 or any(bridge)):
        raise ValueError("zero control is not the zero ideal")
    if member_kind == "positive" and (height == 0 or not any(bridge)):
        raise ValueError("positive member is the zero ideal")
    if ordinal is not None and ordinal < 1:
        raise ValueError("positive member ordinal must be positive")
    class_size = int(raw["class_size"])
    if class_size < 2:
        raise ValueError("repeated-member input contains a singleton class")
    return Member(
        row=row,
        fixed_residue=fixed_residue,
        class_size=class_size,
        contains_zero_control=_parse_bool(raw["contains_zero_control"], field="contains_zero_control"),
        member_kind=member_kind,
        member_key=raw["member_key"],
        input_ordinal=ordinal,
        height=height,
        bridge=bridge,
        native_source=native_source,
        native_residue=native_residue,
        homogenization_multiplier=multiplier,
        fixed_source=source,
        cap_residues=stored_caps,
    )


def load_members(  # noqa: C901
    path: Path,
) -> tuple[dict[tuple[int, int, int], tuple[Member, ...]], str]:
    """Load, reconstruct, and validate every complete repeated-fiber membership."""
    groups: dict[tuple[int, int, int], list[Member]] = defaultdict(list)
    expected_schema: str | None = None
    member_keys: set[str] = set()
    ordinals: set[int] = set()
    with path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = tuple(field for field in MEMBER_FIELDS if field not in (reader.fieldnames or ()))
        if missing:
            raise ValueError(f"input header is missing fields: {missing}")
        for raw in reader:
            if expected_schema is None:
                expected_schema = raw["schema_version"]
            member = reconstruct_member(raw, expected_schema=expected_schema)
            if member.member_key in member_keys:
                raise ValueError(f"duplicate member key {member.member_key!r}")
            member_keys.add(member.member_key)
            if member.input_ordinal is not None:
                if member.input_ordinal in ordinals:
                    raise ValueError(f"duplicate positive ordinal {member.input_ordinal}")
                ordinals.add(member.input_ordinal)
            groups[(member.row.n, member.row.u, member.fixed_residue)].append(member)
    if expected_schema is None:
        raise ValueError("repeated-member input is empty")
    completed: dict[tuple[int, int, int], tuple[Member, ...]] = {}
    for key, values in groups.items():
        members = tuple(sorted(values, key=lambda member: member.numeric_key))
        expected_size = members[0].class_size
        expected_control = members[0].contains_zero_control
        if len(members) != expected_size or any(member.class_size != expected_size for member in members):
            raise ValueError(f"fiber {key} membership is incomplete")
        actual_control = any(member.member_kind == "zero_control" for member in members)
        if actual_control != expected_control or any(
            member.contains_zero_control != expected_control for member in members
        ):
            raise ValueError(f"fiber {key} zero-control annotation is inconsistent")
        if len({member.bridge for member in members}) != len(members):
            raise ValueError(f"fiber {key} contains duplicate profiles")
        completed[key] = members
    return completed, expected_schema


def _member_pair_key(
    first: Member,
    second: Member,
) -> tuple[tuple[object, ...], tuple[object, ...]]:
    return tuple(sorted((first.numeric_key, second.numeric_key)))


def _mix_analysis(
    *,
    base: Member,
    donor: Member,
    start: int,
    stop: int,
    common_residue: int,
    parent_rank: int,
    bridge_members: dict[tuple[int, ...], Member],
) -> dict[str, object]:
    mixed = list(base.bridge)
    mixed[start:stop] = donor.bridge[start:stop]
    bridge = tuple(mixed)
    legal = is_legal_bridge(bridge, base.row.increments)
    residue: int | None = None
    if legal:
        source = fixed_source(bridge, homogeneous_height=base.row.z)
        residue = character(source, base.row.weights) % base.row.denominator
    left_rank = profile_rank(base.bridge, bridge)
    right_rank = profile_rank(bridge, donor.bridge)
    member = bridge_members.get(bridge)
    decreasing = 0 < left_rank < parent_rank and 0 < right_rank < parent_rank
    accepted = legal and residue == common_residue and decreasing and member is not None
    return {
        "interval": [start, stop],
        "bridge": list(bridge),
        "legal": legal,
        "fixed_residue": residue,
        "same_fixed_class": residue == common_residue,
        "left_rank": left_rank,
        "right_rank": right_rank,
        "decreasing": decreasing,
        "member_key": None if member is None else member.member_key,
        "complete_fiber_membership": member is not None,
        "accepted": accepted,
    }


def _m3_tail_checks(raw: dict[str, str], *, dimension: int) -> tuple[bool, bool, int | None]:
    history = json.loads(raw["signed_digit_debt_history"])
    if not isinstance(history, dict):
        raise ValueError("M3 signed history is not an object")
    shared = history.get("tail_shared_exactly") is True
    terminal_debt = history.get("terminal_delta_debt")
    terminal_response = history.get("terminal_delta_response")

    def is_zero_vector(value: object) -> bool:
        return (
            isinstance(value, list)
            and len(value) == dimension
            and all(isinstance(item, int) and not isinstance(item, bool) and item == 0 for item in value)
        )

    terminal_zero = is_zero_vector(terminal_debt) and is_zero_vector(terminal_response)
    scale = history.get("common_tail_scale")
    common_tail_scale = scale if isinstance(scale, int) and not isinstance(scale, bool) and scale >= 0 else None
    return shared, terminal_zero, common_tail_scale


def load_m3_records(
    path: Path,
    *,
    relevant_ordinals: set[tuple[int, int, int, int]],
    progress_seconds: float,
    on_progress: Callable[[int, int], None] | None = None,
) -> dict[tuple[int, int, int, int], dict[str, object]]:
    """Load only M3 records whose positive endpoint ordinals occur in this panel."""
    required = {
        "pair_id",
        "n",
        "u",
        "endpoint1_ordinal",
        "endpoint2_ordinal",
        "endpoint1_height",
        "endpoint2_height",
        "endpoint1_bridge",
        "endpoint2_bridge",
        "delta_v",
        "delta_y",
        "signed_digit_debt_history",
    }
    found: dict[tuple[int, int, int, int], dict[str, object]] = {}
    started = time.time()
    last_progress = started
    scanned = 0
    with path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = required.difference(reader.fieldnames or ())
        if missing:
            raise ValueError(f"M3 input is missing fields: {sorted(missing)}")
        for raw in reader:
            scanned += 1
            n = int(raw["n"])
            u = int(raw["u"])
            first = int(raw["endpoint1_ordinal"])
            second = int(raw["endpoint2_ordinal"])
            key = (n, u, min(first, second), max(first, second))
            if key in relevant_ordinals:
                if key in found:
                    raise ValueError(f"duplicate M3 endpoint pair {key}")
                shared, terminal_zero, common_tail_scale = _m3_tail_checks(raw, dimension=u)
                found[key] = {
                    "pair_id": raw["pair_id"],
                    "endpoint1_ordinal": first,
                    "endpoint2_ordinal": second,
                    "endpoint1_height": int(raw["endpoint1_height"]),
                    "endpoint2_height": int(raw["endpoint2_height"]),
                    "endpoint1_bridge": _parse_vector(
                        raw["endpoint1_bridge"],
                        field="M3 endpoint1_bridge",
                        length=u + 1,
                    ),
                    "endpoint2_bridge": _parse_vector(
                        raw["endpoint2_bridge"],
                        field="M3 endpoint2_bridge",
                        length=u + 1,
                    ),
                    "delta_v": _parse_vector(raw["delta_v"], field="M3 delta_v", length=u),
                    "delta_y": _parse_vector(raw["delta_y"], field="M3 delta_y", length=u),
                    "tail_shared_exactly": shared,
                    "terminal_zero": terminal_zero,
                    "common_tail_scale": common_tail_scale,
                }
            now = time.time()
            if now - last_progress >= progress_seconds:
                if on_progress is not None:
                    on_progress(scanned, len(found))
                print(f"[m3-scan] rows={scanned} matches={len(found)} elapsed={now - started:.1f}s", flush=True)
                last_progress = now
    if on_progress is not None:
        on_progress(scanned, len(found))
    print(f"[m3-scan] complete rows={scanned} matches={len(found)}", flush=True)
    return found


def build_pair_catalog(  # noqa: C901
    groups: dict[tuple[int, int, int], tuple[Member, ...]],
    *,
    on_progress: Callable[[int, int, int, int], None] | None = None,
    on_pair: Callable[[PairNode], None] | None = None,
) -> tuple[list[PairNode], dict[tuple[tuple[object, ...], tuple[object, ...]], PairNode]]:
    """Enumerate all pairs and freeze their canonical strict-rank splitters."""
    catalog: list[PairNode] = []
    lookup: dict[tuple[tuple[object, ...], tuple[object, ...]], PairNode] = {}
    next_id = 1
    total_fibers = len(groups)
    pairs_built = 0
    splitter_checks = 0
    for fiber_index, key in enumerate(sorted(groups), start=1):
        members = groups[key]
        distances: dict[tuple[tuple[object, ...], tuple[object, ...]], int] = {}
        distance_checks = 0
        for index, first in enumerate(members):
            for second in members[index + 1 :]:
                distances[_member_pair_key(first, second)] = profile_rank(first.bridge, second.bridge)
                distance_checks += 1
                if on_progress is not None and distance_checks % 1_024 == 0:
                    on_progress(fiber_index - 1, total_fibers, pairs_built, splitter_checks)
        for index, left in enumerate(members):
            for right in members[index + 1 :]:
                pair_key = _member_pair_key(left, right)
                rank = distances[pair_key]
                geodesic: list[Member] = []
                strict: list[tuple[tuple[object, ...], Member, int, int]] = []
                for candidate in members:
                    if candidate in {left, right}:
                        continue
                    splitter_checks += 1
                    left_rank = distances[_member_pair_key(left, candidate)]
                    right_rank = distances[_member_pair_key(candidate, right)]
                    coordinate_between = coordinatewise_between(candidate.bridge, left.bridge, right.bridge)
                    rank_geodesic = left_rank + right_rank == rank
                    if coordinate_between != rank_geodesic:
                        raise ArithmeticError("coordinate and rank geodesic predicates disagree")
                    if coordinate_between:
                        geodesic.append(candidate)
                    if left_rank < rank and right_rank < rank:
                        strict.append(
                            (
                                (max(left_rank, right_rank), left_rank + right_rank, candidate.numeric_key),
                                candidate,
                                left_rank,
                                right_rank,
                            )
                        )
                    if on_progress is not None and splitter_checks % 1_024 == 0:
                        on_progress(fiber_index - 1, total_fibers, pairs_built, splitter_checks)
                strict.sort(key=lambda item: item[0])
                canonical = strict[0] if strict else None
                node = PairNode(
                    pair_id=f"CSA-{next_id:09d}",
                    left=left,
                    right=right,
                    rank=rank,
                    geodesic_splitters=tuple(sorted(geodesic, key=lambda member: member.numeric_key)),
                    strict_splitters=tuple(item[1] for item in strict),
                    canonical_splitter=None if canonical is None else canonical[1],
                    canonical_child_ranks=None if canonical is None else (canonical[2], canonical[3]),
                )
                catalog.append(node)
                lookup[pair_key] = node
                next_id += 1
                pairs_built += 1
                if on_pair is not None:
                    on_pair(node)
        if on_progress is not None:
            on_progress(fiber_index, total_fibers, pairs_built, splitter_checks)
    for node in catalog:
        if node.canonical_splitter is None:
            continue
        first = lookup[_member_pair_key(node.left, node.canonical_splitter)]
        second = lookup[_member_pair_key(node.canonical_splitter, node.right)]
        if first.rank >= node.rank or second.rank >= node.rank:
            raise ArithmeticError("canonical atom decomposition did not decrease rank")
        node.canonical_child_ids = (first.pair_id, second.pair_id)
    return catalog, lookup


def _catalog_record(node: PairNode) -> dict[str, object]:
    """Return one durable pre-analysis pair-catalog record."""
    canonical = node.canonical_splitter
    child_ranks = node.canonical_child_ranks
    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "pair_catalog",
        "pair_id": node.pair_id,
        "n": node.left.row.n,
        "u": node.left.row.u,
        "z": node.left.row.z,
        "denominator": node.left.row.denominator,
        "fixed_residue": node.left.fixed_residue,
        "fiber_size": node.left.class_size,
        "left_member_key": node.left.member_key,
        "right_member_key": node.right.member_key,
        "left_member_numeric_key": node.left.numeric_key,
        "right_member_numeric_key": node.right.numeric_key,
        "rank": node.rank,
        "geodesic_splitter_member_keys": [member.member_key for member in node.geodesic_splitters],
        "strict_rank_splitter_member_keys": [member.member_key for member in node.strict_splitters],
        "canonical_splitter_member_key": None if canonical is None else canonical.member_key,
        "canonical_splitter_numeric_key": None if canonical is None else canonical.numeric_key,
        "canonical_child_ranks": None if child_ranks is None else list(child_ranks),
        "fixed_height_interval_atom": not node.geodesic_splitters,
        "fixed_height_strict_rank_atom": canonical is None,
    }


def _pair_record(  # noqa: C901
    node: PairNode,
    *,
    members: tuple[Member, ...],
    tree: StandardNode,
    m3_records: dict[tuple[int, int, int, int], dict[str, object]],
    m3_authoritative: bool,
) -> dict[str, object]:
    left = node.left
    right = node.right
    row = left.row
    failures: list[str] = []
    bridge_members = {member.bridge: member for member in members}
    if left.fixed_residue != right.fixed_residue:
        failures.append("endpoint_fixed_classes_differ")
    if node.rank == 1:
        failures.append("rank_one_neutral_pair")
    meet = tuple(min(first, second) for first, second in zip(left.bridge, right.bridge, strict=True))
    join = tuple(max(first, second) for first, second in zip(left.bridge, right.bridge, strict=True))
    if not is_legal_bridge(meet, row.increments) or not is_legal_bridge(join, row.increments):
        failures.append("lattice_meet_or_join_not_legal")
    meet_source = fixed_source(meet, homogeneous_height=row.z)
    join_source = fixed_source(join, homogeneous_height=row.z)
    meet_residue = character(meet_source, row.weights) % row.denominator
    join_residue = character(join_source, row.weights) % row.denominator
    valuation_source = all(
        first + second == lower + upper
        for first, second, lower, upper in zip(
            left.fixed_source,
            right.fixed_source,
            meet_source,
            join_source,
            strict=True,
        )
    )
    valuation_class = (2 * left.fixed_residue - meet_residue - join_residue) % row.denominator == 0
    if not valuation_source or not valuation_class:
        failures.append("valuation_identity_failed")
    delta = tuple(second - first for first, second in zip(left.fixed_source, right.fixed_source, strict=True))
    quotient, remainder = divmod(character(delta, row.weights), row.denominator)
    response_valid = remainder == 0
    integral_response: tuple[int, ...] = ()
    numerators: tuple[int, ...] = ()
    if response_valid:
        try:
            integral_response = exchange_response(
                increments=row.increments,
                source_difference=delta,
                weights=row.weights,
                denominator=row.denominator,
            )
            numerators = response_numerators(row.increments, delta)
            response_valid = numerators == tuple(row.denominator * value for value in integral_response)
        except (ArithmeticError, ValueError):
            response_valid = False
    if not response_valid:
        failures.append("fixed_source_response_not_exactly_integral")
    response_pattern = "".join("+" if value > 0 else "-" if value < 0 else "0" for value in integral_response)
    response_support = tuple(index for index, value in enumerate(integral_response) if value)
    response_span = cyclic_support_span(response_support, period=row.u)
    response_l1 = sum(abs(value) for value in integral_response)
    response_linf = max((abs(value) for value in integral_response), default=0)
    support = tuple(
        phase
        for phase, (first, second) in enumerate(zip(left.bridge[:-1], right.bridge[:-1], strict=True))
        if first != second
    )
    standard_node = least_standard_node(tree, support)
    standard_depth = standard_node_depth(tree, standard_node)
    left_standard_support: tuple[int, ...] = ()
    right_standard_support: tuple[int, ...] = ()
    seam_location: int | None = None
    left_child_length: int | None = None
    right_child_length: int | None = None
    left_mix: dict[str, object]
    right_mix: dict[str, object]
    if standard_node.left is None or standard_node.right is None:
        left_mix = {"accepted": False, "reason": "least_node_is_leaf"}
        right_mix = {"accepted": False, "reason": "least_node_is_leaf"}
    else:
        seam_location = standard_node.left.stop
        left_child_length = standard_node.left.u
        right_child_length = standard_node.right.u
        left_standard_support = tuple(phase for phase in support if phase < seam_location)
        right_standard_support = tuple(phase for phase in support if phase >= seam_location)
        if not left_standard_support or not right_standard_support:
            failures.append("least_standard_node_does_not_split_support")
        left_mix = _mix_analysis(
            base=left,
            donor=right,
            start=standard_node.left.start,
            stop=standard_node.left.stop,
            common_residue=left.fixed_residue,
            parent_rank=node.rank,
            bridge_members=bridge_members,
        )
        right_mix = _mix_analysis(
            base=left,
            donor=right,
            start=standard_node.right.start,
            stop=standard_node.right.stop,
            common_residue=left.fixed_residue,
            parent_rank=node.rank,
            bridge_members=bridge_members,
        )
    standard_splittable = left_mix.get("accepted") is True and right_mix.get("accepted") is True
    interval_atom = not node.geodesic_splitters
    strict_rank_atom = node.canonical_splitter is None
    if interval_atom and standard_splittable:
        failures.append("interval_atom_is_standard_seam_splittable")
    if strict_rank_atom and standard_splittable:
        failures.append("strict_rank_atom_is_standard_seam_splittable")

    m3_match = False
    m3_pair_id = ""
    m3_history_pointer = ""
    m3_endpoints_valid: bool | None = None
    m3_same_height: bool | None = None
    m3_delta_v_valid: bool | None = None
    m3_delta_y_valid: bool | None = None
    m3_tail_shared: bool | None = None
    m3_terminal_zero: bool | None = None
    m3_common_tail_scale: int | None = None
    m3_valid: bool | None = None
    m3_expected = (
        m3_authoritative
        and left.input_ordinal is not None
        and right.input_ordinal is not None
        and left.height == right.height
    )
    if left.input_ordinal is not None and right.input_ordinal is not None:
        m3_key = (
            row.n,
            row.u,
            min(left.input_ordinal, right.input_ordinal),
            max(left.input_ordinal, right.input_ordinal),
        )
        m3 = m3_records.get(m3_key)
        if m3 is not None:
            m3_match = True
            m3_pair_id = str(m3["pair_id"])
            m3_history_pointer = f"pair_id={m3_pair_id}:signed_digit_debt_history"
            endpoint1 = int(m3["endpoint1_ordinal"])
            endpoint2 = int(m3["endpoint2_ordinal"])
            by_ordinal = {left.input_ordinal: left, right.input_ordinal: right}
            first = by_ordinal[endpoint1]
            second = by_ordinal[endpoint2]
            m3_endpoints_valid = (
                first.height == int(m3["endpoint1_height"])
                and second.height == int(m3["endpoint2_height"])
                and first.bridge == tuple(m3["endpoint1_bridge"])  # type: ignore[arg-type]
                and second.bridge == tuple(m3["endpoint2_bridge"])  # type: ignore[arg-type]
            )
            m3_same_height = m3_endpoints_valid and first.height == second.height
            m3_tail_shared = bool(m3["tail_shared_exactly"])
            m3_terminal_zero = bool(m3["terminal_zero"])
            m3_common_tail_scale = m3["common_tail_scale"]  # type: ignore[assignment]
            if not m3_endpoints_valid:
                failures.append("m3_endpoint_reconstruction_failed")
            if m3_same_height:
                stored_delta_v = tuple(m3["delta_v"])  # type: ignore[arg-type]
                stored_delta_y = tuple(m3["delta_y"])  # type: ignore[arg-type]
                native_delta = tuple(
                    value2 - value1 for value1, value2 in zip(first.native_source, second.native_source, strict=True)
                )
                m3_delta_v_valid = stored_delta_v == native_delta
                m3_native_response = exchange_response(
                    increments=row.increments,
                    source_difference=native_delta,
                    weights=row.weights,
                    denominator=row.denominator,
                )
                m3_delta_y_valid = stored_delta_y == m3_native_response
                fixed_delta_m3 = tuple(first.homogenization_multiplier * value for value in stored_delta_v)
                fixed_response_m3 = tuple(first.homogenization_multiplier * value for value in stored_delta_y)
                m3_delta_v_valid = m3_delta_v_valid and fixed_delta_m3 == tuple(
                    value2 - value1 for value1, value2 in zip(first.fixed_source, second.fixed_source, strict=True)
                )
                expected_response = integral_response
                if first is right and second is left:
                    expected_response = tuple(-value for value in integral_response)
                m3_delta_y_valid = m3_delta_y_valid and fixed_response_m3 == expected_response
                m3_valid = (
                    m3_endpoints_valid
                    and m3_delta_v_valid
                    and m3_delta_y_valid
                    and m3_tail_shared
                    and m3_terminal_zero
                    and m3_common_tail_scale is not None
                )
                if not m3_valid:
                    failures.append("m3_same_height_certificate_failed")
            else:
                m3_valid = bool(
                    m3_endpoints_valid and m3_tail_shared and m3_terminal_zero and m3_common_tail_scale is not None
                )
                if not m3_valid:
                    failures.append("m3_terminal_certificate_failed")
        elif m3_expected:
            m3_valid = False
            failures.append("m3_expected_same_height_match_missing")

    comparable = all(first <= second for first, second in zip(left.bridge, right.bridge, strict=True)) or all(
        second <= first for first, second in zip(left.bridge, right.bridge, strict=True)
    )
    if all(first <= second for first, second in zip(left.bridge, right.bridge, strict=True)):
        direction = "left_le_right"
    elif all(second <= first for first, second in zip(left.bridge, right.bridge, strict=True)):
        direction = "right_le_left"
    else:
        direction = "incomparable"

    canonical = node.canonical_splitter
    child_ranks = node.canonical_child_ranks
    child_ids = node.canonical_child_ids
    record: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "pair_id": node.pair_id,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "fixed_residue": left.fixed_residue,
        "fiber_size": len(members),
        "left_member_key": left.member_key,
        "right_member_key": right.member_key,
        "left_member_numeric_key": _json(left.numeric_key),
        "right_member_numeric_key": _json(right.numeric_key),
        "left_member_kind": left.member_kind,
        "right_member_kind": right.member_kind,
        "left_input_ordinal": "" if left.input_ordinal is None else left.input_ordinal,
        "right_input_ordinal": "" if right.input_ordinal is None else right.input_ordinal,
        "left_height": left.height,
        "right_height": right.height,
        "left_bridge": _json(left.bridge),
        "right_bridge": _json(right.bridge),
        "rank": node.rank,
        "edit_support": _json(support),
        "comparable": _bool_text(comparable),
        "comparability_direction": direction,
        "geodesic_splitter_count": len(node.geodesic_splitters),
        "strict_rank_splitter_count": len(node.strict_splitters),
        "geodesic_splitter_member_keys": _json([member.member_key for member in node.geodesic_splitters]),
        "strict_rank_splitter_member_keys": _json([member.member_key for member in node.strict_splitters]),
        "canonical_splitter_member_key": "" if canonical is None else canonical.member_key,
        "canonical_splitter_numeric_key": "" if canonical is None else _json(canonical.numeric_key),
        "canonical_left_rank": "" if child_ranks is None else child_ranks[0],
        "canonical_right_rank": "" if child_ranks is None else child_ranks[1],
        "canonical_left_pair_id": "" if child_ids is None else child_ids[0],
        "canonical_right_pair_id": "" if child_ids is None else child_ids[1],
        "fixed_height_interval_atom": _bool_text(interval_atom),
        "fixed_height_strict_rank_atom": _bool_text(strict_rank_atom),
        "meet_bridge": _json(meet),
        "join_bridge": _json(join),
        "meet_fixed_residue": meet_residue,
        "join_fixed_residue": join_residue,
        "meet_in_endpoint_fiber": _bool_text(meet_residue == left.fixed_residue and meet in bridge_members),
        "join_in_endpoint_fiber": _bool_text(join_residue == left.fixed_residue and join in bridge_members),
        "valuation_source_identity": _bool_text(valuation_source),
        "valuation_class_identity": _bool_text(valuation_class),
        "delta_fixed_source": _json(delta),
        "integral_response": _json(integral_response),
        "response_numerators": _json(numerators),
        "response_character_quotient": quotient,
        "response_integral_valid": _bool_text(response_valid),
        "response_sign_pattern": response_pattern,
        "response_support": _json(response_support),
        "response_support_size": len(response_support),
        "response_cyclic_span": response_span,
        "response_l1": response_l1,
        "response_linf": response_linf,
        "standard_tree_sha256": standard_tree_sha256(tree),
        "least_standard_node": _json([standard_node.start, standard_node.stop, standard_node.u, standard_node.z]),
        "least_standard_node_depth": standard_depth,
        "least_standard_left_child_length": "" if left_child_length is None else left_child_length,
        "least_standard_right_child_length": "" if right_child_length is None else right_child_length,
        "least_standard_seam_location": "" if seam_location is None else seam_location,
        "least_standard_left_support": _json(left_standard_support),
        "least_standard_right_support": _json(right_standard_support),
        "left_mix": _json(left_mix),
        "right_mix": _json(right_mix),
        "standard_seam_splittable": _bool_text(standard_splittable),
        "m3_expected_match": _bool_text(m3_expected),
        "m3_match": _bool_text(m3_match),
        "m3_pair_id": m3_pair_id,
        "m3_history_pointer": m3_history_pointer,
        "m3_endpoints_valid": "" if m3_endpoints_valid is None else _bool_text(m3_endpoints_valid),
        "m3_same_height": "" if m3_same_height is None else _bool_text(m3_same_height),
        "m3_delta_v_scaled_valid": "" if m3_delta_v_valid is None else _bool_text(m3_delta_v_valid),
        "m3_delta_y_scaled_valid": "" if m3_delta_y_valid is None else _bool_text(m3_delta_y_valid),
        "m3_tail_shared_exactly": "" if m3_tail_shared is None else _bool_text(m3_tail_shared),
        "m3_terminal_zero": "" if m3_terminal_zero is None else _bool_text(m3_terminal_zero),
        "m3_common_tail_scale": "" if m3_common_tail_scale is None else m3_common_tail_scale,
        "m3_certificate_valid": "" if m3_valid is None else _bool_text(m3_valid),
        "validation_ok": _bool_text(not failures),
        "validation_failures": _json(failures),
    }
    return record


def _decomposition_tree(
    node: PairNode,
    by_id: dict[str, PairNode],
    *,
    memo: dict[str, dict[str, object]],
) -> dict[str, object]:
    cached = memo.get(node.pair_id)
    if cached is not None:
        return cached
    if node.canonical_child_ids is None:
        result = {
            "pair_id": node.pair_id,
            "rank": node.rank,
            "atom": True,
            "splitter_member_key": None,
            "children": [],
            "leaf_atom_pair_ids": [node.pair_id],
            "leaf_atom_multiset": [node.pair_id],
            "distinct_leaf_atom_pair_ids": [node.pair_id],
            "depth": 0,
        }
    else:
        children = tuple(by_id[pair_id] for pair_id in node.canonical_child_ids)
        child_trees = tuple(_decomposition_tree(child, by_id, memo=memo) for child in children)
        leaves = sorted(
            str(pair_id)
            for tree in child_trees
            for pair_id in tree["leaf_atom_pair_ids"]  # type: ignore[union-attr]
        )
        result = {
            "pair_id": node.pair_id,
            "rank": node.rank,
            "atom": False,
            "splitter_member_key": node.canonical_splitter.member_key if node.canonical_splitter else None,
            "children": list(node.canonical_child_ids),
            "child_ranks": [child.rank for child in children],
            "leaf_atom_pair_ids": leaves,
            "leaf_atom_multiset": leaves,
            "distinct_leaf_atom_pair_ids": sorted(set(leaves)),
            "depth": 1 + max(int(tree["depth"]) for tree in child_trees),
        }
    memo[node.pair_id] = result
    return result


def _status_text(metadata: dict[str, object]) -> str:
    return f"""CTF fixed-height closure atom analysis
status: {metadata["status"]}
repeated_fibers: {metadata["repeated_fibers"]}
members: {metadata["members"]}
total_pairs: {metadata["total_pairs"]}
pairs_processed: {metadata["pairs_processed"]}
interval_atoms: {metadata["interval_atoms"]}
strict_rank_atoms: {metadata["strict_rank_atoms"]}
atom_union_records: {metadata["atom_union_records"]}
decomposable_pairs: {metadata["decomposable_pairs"]}
standard_seam_splittable_pairs: {metadata["standard_seam_splittable_pairs"]}
m3_matches: {metadata["m3_matches"]}
m3_certified_matches: {metadata["m3_certified_matches"]}
m3_expected_matches: {metadata["m3_expected_matches"]}
m3_missing_expected_matches: {metadata["m3_missing_expected_matches"]}
validation_failures: {metadata["validation_failures"]}
catalog_path: {metadata["catalog_path"]}
pair_path: {metadata["pair_path"]}
atom_path: {metadata["atom_path"]}
decomposition_path: {metadata["decomposition_path"]}
fiber_path: {metadata["fiber_path"]}
row_path: {metadata["row_path"]}
checkpoint_path: {metadata["checkpoint_path"]}
event_path: {metadata["event_path"]}
failure_path: {metadata["failure_path"]}
metadata_path: {metadata["metadata_path"]}
log_path: {metadata["log_path"]}
command: {metadata["command"]}
session_name: {metadata["session_name"]}
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    expected_input_sha256: str,
    expected_members: int,
    expected_fibers: int,
    expected_max_fiber_size: int,
    expected_pairs: int,
    expected_splitter_checks: int,
    m3_pair_path: Path | None,
    expected_m3_sha256: str | None,
    output_prefix: Path,
    max_pairs: int,
    max_splitter_checks: int,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the complete repeated-fiber atom analyzer."""
    expected_counts = (
        expected_members,
        expected_fibers,
        expected_max_fiber_size,
        expected_pairs,
        expected_splitter_checks,
    )
    if any(value < 1 for value in expected_counts[:4]) or expected_splitter_checks < 0:
        raise ValueError("expected incidence counts must be positive, except splitter checks may be zero")
    if max_pairs < 1 or max_splitter_checks < 0:
        raise ValueError("resource bounds must be positive")
    if checkpoint_every < 1 or not 0 < progress_seconds <= 3:
        raise ValueError("checkpoint_every must be positive and progress_seconds must lie in (0,3]")
    if (m3_pair_path is None) != (expected_m3_sha256 is None):
        raise ValueError("M3 path and expected SHA-256 must be supplied together")
    paths = {
        "catalog_path": output_prefix.with_name(output_prefix.name + "_catalog.jsonl"),
        "pair_path": output_prefix.with_name(output_prefix.name + "_pairs.csv"),
        "atom_path": output_prefix.with_name(output_prefix.name + "_atoms.csv"),
        "decomposition_path": output_prefix.with_name(output_prefix.name + "_decompositions.jsonl"),
        "fiber_path": output_prefix.with_name(output_prefix.name + "_fibers.csv"),
        "row_path": output_prefix.with_name(output_prefix.name + "_rows.csv"),
        "metadata_path": output_prefix.with_name(output_prefix.name + "_metadata.json"),
        "checkpoint_path": output_prefix.with_name(output_prefix.name + "_checkpoint.json"),
        "event_path": output_prefix.with_name(output_prefix.name + "_events.jsonl"),
        "failure_path": output_prefix.with_name(output_prefix.name + "_failures.jsonl"),
        "status_path": output_prefix.with_name(output_prefix.name + "_status.txt"),
    }
    for path in paths.values():
        if path.exists() or path.with_suffix(path.suffix + ".tmp").exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    input_sha256 = _sha256(input_path)
    if input_sha256 != expected_input_sha256:
        raise ValueError("repeated-member input SHA-256 does not match the pinned digest")
    groups, input_schema = load_members(input_path)
    members_count = sum(map(len, groups.values()))
    fibers_count = len(groups)
    maximum_fiber_size = max(map(len, groups.values()))
    total_pairs = sum(len(members) * (len(members) - 1) // 2 for members in groups.values())
    splitter_checks = sum(len(members) * (len(members) - 1) * (len(members) - 2) // 2 for members in groups.values())
    actual_counts = (
        members_count,
        fibers_count,
        maximum_fiber_size,
        total_pairs,
        splitter_checks,
    )
    if actual_counts != expected_counts:
        raise ValueError(f"exact incidence gate failed: actual={actual_counts}, expected={expected_counts}")
    if total_pairs > max_pairs:
        raise ValueError(f"pair resource gate failed: {total_pairs} > {max_pairs}")
    if splitter_checks > max_splitter_checks:
        raise ValueError(f"splitter-check resource gate failed: {splitter_checks} > {max_splitter_checks}")
    relevant_ordinals = {
        (
            members[0].row.n,
            members[0].row.u,
            min(first.input_ordinal, second.input_ordinal),
            max(first.input_ordinal, second.input_ordinal),
        )
        for members in groups.values()
        for index, first in enumerate(members)
        if first.input_ordinal is not None
        for second in members[index + 1 :]
        if second.input_ordinal is not None
    }
    m3_sha256: str | None = None
    m3_records: dict[tuple[int, int, int, int], dict[str, object]] = {}
    if m3_pair_path is not None and expected_m3_sha256 is not None:
        m3_sha256 = _sha256(m3_pair_path)
        if m3_sha256 != expected_m3_sha256:
            raise ValueError("M3 input SHA-256 does not match the pinned digest")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "input_schema_version": input_schema,
        "input_path": str(input_path),
        "input_sha256": input_sha256,
        "expected_members": expected_members,
        "expected_fibers": expected_fibers,
        "expected_max_fiber_size": expected_max_fiber_size,
        "expected_pairs": expected_pairs,
        "expected_splitter_checks": expected_splitter_checks,
        "m3_pair_path": None if m3_pair_path is None else str(m3_pair_path),
        "m3_sha256": m3_sha256,
        "max_pairs": max_pairs,
        "max_splitter_checks": max_splitter_checks,
        "splitter_checks": splitter_checks,
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": started,
        "repeated_fibers": fibers_count,
        "members": members_count,
        "total_pairs": total_pairs,
        "pairs_processed": 0,
        "interval_atoms": 0,
        "strict_rank_atoms": 0,
        "atom_union_records": 0,
        "decomposable_pairs": 0,
        "standard_seam_splittable_pairs": 0,
        "m3_expected_matches": 0,
        "m3_matches": 0,
        "m3_certified_matches": 0,
        "m3_missing_expected_matches": 0,
        "validation_failures": 0,
        "maximum_rank": 0,
        "maximum_fiber_size": maximum_fiber_size,
        "maximum_decomposition_depth": 0,
        "fiber_records_written": 0,
        "m3_rows_scanned": 0,
        "m3_scan_matches": 0,
        "catalog_fibers_processed": 0,
        "catalog_pairs_built": 0,
        "catalog_splitter_checks_done": 0,
        **{name: str(path) for name, path in paths.items()},
    }
    checkpoint_payload: dict[str, object] = {}

    def checkpoint(*, stage: str, current_pair_id: str | None, sync_handles=()) -> None:
        for handle in sync_handles:
            _flush(handle, sync=True)
        metadata["elapsed_seconds"] = time.time() - started
        checkpoint_payload.clear()
        checkpoint_payload.update(
            {
                "schema_version": SCHEMA_VERSION,
                "status": metadata["status"],
                "stage": stage,
                "pairs_processed": metadata["pairs_processed"],
                "total_pairs": total_pairs,
                "interval_atoms": metadata["interval_atoms"],
                "strict_rank_atoms": metadata["strict_rank_atoms"],
                "atom_union_records": metadata["atom_union_records"],
                "decomposable_pairs": metadata["decomposable_pairs"],
                "m3_expected_matches": metadata["m3_expected_matches"],
                "m3_missing_expected_matches": metadata["m3_missing_expected_matches"],
                "validation_failures": metadata["validation_failures"],
                "current_pair_id": current_pair_id,
                "maximum_rank": metadata["maximum_rank"],
                "maximum_fiber_size": metadata["maximum_fiber_size"],
                "m3_rows_scanned": metadata["m3_rows_scanned"],
                "m3_scan_matches": metadata["m3_scan_matches"],
                "catalog_fibers_processed": metadata["catalog_fibers_processed"],
                "catalog_pairs_built": metadata["catalog_pairs_built"],
                "catalog_splitter_checks_done": metadata["catalog_splitter_checks_done"],
                "fiber_records_written": metadata["fiber_records_written"],
                "elapsed_seconds": metadata["elapsed_seconds"],
            }
        )
        _write_json_atomic(paths["checkpoint_path"], checkpoint_payload)
        _write_json_atomic(paths["metadata_path"], metadata)
        _write_text_atomic(paths["status_path"], _status_text(metadata))

    previous_handlers: dict[int, object] = {}
    signal_request = DeferredSignal()

    for signum in (signal.SIGINT, signal.SIGTERM):
        previous_handlers[signum] = signal.getsignal(signum)
        signal.signal(signum, signal_request.request)

    def append_event(payload: dict[str, object]) -> None:
        with paths["event_path"].open("a", encoding="utf-8") as handle:
            handle.write(_json({"schema_version": SCHEMA_VERSION, **payload}) + "\n")
            _flush(handle, sync=True)

    with paths["event_path"].open("x", encoding="utf-8") as event_handle:
        event_handle.write(
            _json(
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "resource-gate-passed",
                    "repeated_fibers": len(groups),
                    "members": metadata["members"],
                    "total_pairs": total_pairs,
                    "splitter_checks": splitter_checks,
                }
            )
            + "\n"
        )
        _flush(event_handle, sync=True)
    paths["failure_path"].touch(exist_ok=False)
    checkpoint(stage="resource-gate-passed", current_pair_id=None)

    phase_last_progress = time.time()

    def m3_progress(scanned: int, matches: int) -> None:
        metadata["m3_rows_scanned"] = scanned
        metadata["m3_scan_matches"] = matches
        append_event({"event": "m3-scan-progress", "rows_scanned": scanned, "matches": matches})
        checkpoint(stage="m3-scan", current_pair_id=None)
        signal_request.raise_if_requested()

    try:
        signal_request.raise_if_requested()
        if m3_pair_path is not None:
            append_event({"event": "m3-scan-start", "path": str(m3_pair_path)})
            checkpoint(stage="m3-scan-start", current_pair_id=None)
            m3_records = load_m3_records(
                m3_pair_path,
                relevant_ordinals=relevant_ordinals,
                progress_seconds=progress_seconds,
                on_progress=m3_progress,
            )
            append_event(
                {
                    "event": "m3-scan-complete",
                    "rows_scanned": metadata["m3_rows_scanned"],
                    "matches": len(m3_records),
                }
            )
            checkpoint(stage="m3-scan-complete", current_pair_id=None)
            signal_request.raise_if_requested()
        append_event({"event": "catalog-start", "fibers": len(groups), "total_pairs": total_pairs})
        checkpoint(stage="catalog-start", current_pair_id=None)
        with paths["catalog_path"].open("x", encoding="utf-8") as catalog_handle:

            def catalog_progress(processed: int, total: int, pairs_built: int, checks_done: int) -> None:
                nonlocal phase_last_progress
                metadata["catalog_fibers_processed"] = processed
                metadata["catalog_pairs_built"] = max(int(metadata["catalog_pairs_built"]), pairs_built)
                metadata["catalog_splitter_checks_done"] = checks_done
                now = time.time()
                must_checkpoint = (
                    processed == total
                    or now - phase_last_progress >= progress_seconds
                    or signal_request.signal_name is not None
                )
                if must_checkpoint:
                    append_event(
                        {
                            "event": "catalog-progress",
                            "fibers_processed": processed,
                            "fibers_total": total,
                            "pairs_built": metadata["catalog_pairs_built"],
                            "splitter_checks_done": checks_done,
                        }
                    )
                    checkpoint(
                        stage="catalog-build",
                        current_pair_id=None,
                        sync_handles=(catalog_handle,),
                    )
                    print(
                        f"[catalog] fibers={processed}/{total} "
                        f"pairs={metadata['catalog_pairs_built']}/{total_pairs} "
                        f"checks={checks_done}/{splitter_checks} elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    phase_last_progress = now
                signal_request.raise_if_requested()

            def catalog_pair(node: PairNode) -> None:
                nonlocal phase_last_progress
                catalog_handle.write(_json(_catalog_record(node)) + "\n")
                _flush(catalog_handle)
                metadata["catalog_pairs_built"] = int(metadata["catalog_pairs_built"]) + 1
                now = time.time()
                must_checkpoint = (
                    int(metadata["catalog_pairs_built"]) % checkpoint_every == 0
                    or now - phase_last_progress >= progress_seconds
                    or signal_request.signal_name is not None
                )
                if must_checkpoint:
                    append_event(
                        {
                            "event": "catalog-pair-checkpoint",
                            "pair_id": node.pair_id,
                            "pairs_built": metadata["catalog_pairs_built"],
                            "total_pairs": total_pairs,
                        }
                    )
                    checkpoint(
                        stage="catalog-build",
                        current_pair_id=node.pair_id,
                        sync_handles=(catalog_handle,),
                    )
                    phase_last_progress = now
                signal_request.raise_if_requested()

            catalog, pair_lookup = build_pair_catalog(
                groups,
                on_progress=catalog_progress,
                on_pair=catalog_pair,
            )
            _flush(catalog_handle, sync=True)
        if len(catalog) != total_pairs or len(pair_lookup) != total_pairs:
            raise ArithmeticError("pair catalog cardinality mismatch")
        append_event({"event": "catalog-complete", "pairs": len(catalog)})
        checkpoint(stage="catalog-complete", current_pair_id=None)
    except _SignalStop as error:
        metadata["status"] = f"terminated / partial ({error.signal_name})"
        checkpoint(stage="terminated", current_pair_id=None)
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
        raise
    except BaseException as error:
        metadata["status"] = "failed / partial"
        metadata["error_type"] = type(error).__name__
        metadata["error_message"] = str(error)
        checkpoint(stage="failed", current_pair_id=None)
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
        raise

    row_stats: dict[tuple[int, int], Counter[str]] = defaultdict(Counter)
    fiber_stats: dict[tuple[int, int, int], Counter[str]] = defaultdict(Counter)
    row_dimensions: dict[tuple[int, int], RowMath] = {}
    trees: dict[tuple[int, int], StandardNode] = {}
    by_pair_id = {node.pair_id: node for node in catalog}
    decomposition_memo: dict[str, dict[str, object]] = {}
    last_progress = started
    try:
        with (
            paths["pair_path"].open("x", newline="", encoding="utf-8") as pair_handle,
            paths["atom_path"].open("x", newline="", encoding="utf-8") as atom_handle,
            paths["decomposition_path"].open("x", encoding="utf-8") as decomposition_handle,
            paths["fiber_path"].open("x", newline="", encoding="utf-8") as fiber_handle,
            paths["row_path"].open("x", newline="", encoding="utf-8") as row_handle,
            paths["event_path"].open("a", encoding="utf-8") as event_handle,
            paths["failure_path"].open("a", encoding="utf-8") as failure_handle,
        ):
            pair_writer = csv.DictWriter(pair_handle, fieldnames=PAIR_FIELDS)
            atom_writer = csv.DictWriter(atom_handle, fieldnames=ATOM_FIELDS)
            fiber_writer = csv.DictWriter(fiber_handle, fieldnames=FIBER_FIELDS)
            row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
            pair_writer.writeheader()
            atom_writer.writeheader()
            fiber_writer.writeheader()
            row_writer.writeheader()
            for handle in (
                pair_handle,
                atom_handle,
                fiber_handle,
                row_handle,
                decomposition_handle,
                event_handle,
                failure_handle,
            ):
                _flush(handle, sync=True)
            event_handle.write(_json({"event": "pair-analysis-start", "total_pairs": total_pairs}) + "\n")
            _flush(event_handle, sync=True)
            checkpoint(stage="pair-analysis-start", current_pair_id=None)

            member_groups = {
                (members[0].row.n, members[0].row.u, members[0].fixed_residue): members for members in groups.values()
            }
            for node in catalog:
                signal_request.raise_if_requested()
                key = (node.left.row.n, node.left.row.u, node.left.fixed_residue)
                members = member_groups[key]
                row_key = (node.left.row.n, node.left.row.u)
                row_dimensions[row_key] = node.left.row
                tree = trees.setdefault(row_key, standard_word_tree(node.left.row.u, node.left.row.z))
                record = _pair_record(
                    node,
                    members=members,
                    tree=tree,
                    m3_records=m3_records,
                    m3_authoritative=m3_pair_path is not None,
                )
                node.record = record
                pair_writer.writerow(record)
                interval_atom = record["fixed_height_interval_atom"] == "1"
                strict_rank_atom = record["fixed_height_strict_rank_atom"] == "1"
                stats_targets = (row_stats[row_key], fiber_stats[key])
                if interval_atom or strict_rank_atom:
                    atom_writer.writerow({field: record[field] for field in ATOM_FIELDS})
                    metadata["atom_union_records"] = int(metadata["atom_union_records"]) + 1
                    for stats in stats_targets:
                        stats["atom_union_records"] += 1
                if interval_atom:
                    metadata["interval_atoms"] = int(metadata["interval_atoms"]) + 1
                    for stats in stats_targets:
                        stats["interval_atoms"] += 1
                if strict_rank_atom:
                    metadata["strict_rank_atoms"] = int(metadata["strict_rank_atoms"]) + 1
                    for stats in stats_targets:
                        stats["strict_rank_atoms"] += 1
                else:
                    metadata["decomposable_pairs"] = int(metadata["decomposable_pairs"]) + 1
                    for stats in stats_targets:
                        stats["decomposable_pairs"] += 1
                if interval_atom and not strict_rank_atom:
                    for stats in stats_targets:
                        stats["interval_only_atoms"] += 1
                decomposition = _decomposition_tree(node, by_pair_id, memo=decomposition_memo)
                if any(
                    by_pair_id[str(pair_id)].canonical_splitter is not None
                    for pair_id in decomposition["leaf_atom_multiset"]  # type: ignore[union-attr]
                ):
                    raise ArithmeticError("recursive decomposition contains a non-atom leaf")
                decomposition_handle.write(_json({"schema_version": SCHEMA_VERSION, **decomposition}) + "\n")
                depth = int(decomposition["depth"])
                metadata["maximum_decomposition_depth"] = max(int(metadata["maximum_decomposition_depth"]), depth)
                for stats in stats_targets:
                    stats["maximum_decomposition_depth"] = max(stats["maximum_decomposition_depth"], depth)
                    stats["pairs"] += 1
                    stats["maximum_rank"] = max(stats["maximum_rank"], node.rank)
                if node.geodesic_splitters:
                    for stats in stats_targets:
                        stats["geodesically_splittable_pairs"] += 1
                if record["standard_seam_splittable"] == "1":
                    metadata["standard_seam_splittable_pairs"] = int(metadata["standard_seam_splittable_pairs"]) + 1
                    for stats in stats_targets:
                        stats["standard_seam_splittable_pairs"] += 1
                if record["comparable"] == "1":
                    for stats in stats_targets:
                        stats["comparable_pairs"] += 1
                if record["meet_in_endpoint_fiber"] == "1":
                    for stats in stats_targets:
                        stats["meet_in_fiber_pairs"] += 1
                if record["join_in_endpoint_fiber"] == "1":
                    for stats in stats_targets:
                        stats["join_in_fiber_pairs"] += 1
                if record["m3_expected_match"] == "1":
                    metadata["m3_expected_matches"] = int(metadata["m3_expected_matches"]) + 1
                    for stats in stats_targets:
                        stats["m3_expected_matches"] += 1
                if record["m3_match"] == "1":
                    metadata["m3_matches"] = int(metadata["m3_matches"]) + 1
                    for stats in stats_targets:
                        stats["m3_matches"] += 1
                if record["m3_certificate_valid"] == "1":
                    metadata["m3_certified_matches"] = int(metadata["m3_certified_matches"]) + 1
                    for stats in stats_targets:
                        stats["m3_certified_matches"] += 1
                if record["m3_expected_match"] == "1" and record["m3_match"] != "1":
                    metadata["m3_missing_expected_matches"] = int(metadata["m3_missing_expected_matches"]) + 1
                    for stats in stats_targets:
                        stats["m3_missing_expected_matches"] += 1
                if record["validation_ok"] != "1":
                    metadata["validation_failures"] = int(metadata["validation_failures"]) + 1
                    for stats in stats_targets:
                        stats["validation_failures"] += 1
                    failure_handle.write(
                        _json(
                            {
                                "schema_version": SCHEMA_VERSION,
                                "pair_id": node.pair_id,
                                "failures": json.loads(str(record["validation_failures"])),
                            }
                        )
                        + "\n"
                    )
                metadata["pairs_processed"] = int(metadata["pairs_processed"]) + 1
                metadata["maximum_rank"] = max(int(metadata["maximum_rank"]), node.rank)
                _flush(pair_handle)
                _flush(atom_handle)
                _flush(decomposition_handle)
                _flush(failure_handle)
                now = time.time()
                must_checkpoint = (
                    int(metadata["pairs_processed"]) % checkpoint_every == 0
                    or now - last_progress >= progress_seconds
                    or signal_request.signal_name is not None
                )
                if must_checkpoint:
                    event_handle.write(
                        _json(
                            {
                                "event": ("signal-boundary" if signal_request.signal_name is not None else "progress"),
                                "pair_id": node.pair_id,
                                "pairs_processed": metadata["pairs_processed"],
                                "total_pairs": total_pairs,
                                "interval_atoms": metadata["interval_atoms"],
                                "strict_rank_atoms": metadata["strict_rank_atoms"],
                                "maximum_rank": metadata["maximum_rank"],
                                "elapsed_seconds": now - started,
                            }
                        )
                        + "\n"
                    )
                    checkpoint(
                        stage="pair-analysis",
                        current_pair_id=node.pair_id,
                        sync_handles=(
                            pair_handle,
                            atom_handle,
                            decomposition_handle,
                            event_handle,
                            failure_handle,
                        ),
                    )
                    print(
                        f"[atoms] pairs={metadata['pairs_processed']}/{total_pairs} "
                        f"interval={metadata['interval_atoms']} strict={metadata['strict_rank_atoms']} "
                        f"max_rank={metadata['maximum_rank']} "
                        f"elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_progress = now
                signal_request.raise_if_requested()

            for key, members in groups.items():
                row_key = (members[0].row.n, members[0].row.u)
                row_stats[row_key]["repeated_fibers"] += 1
                row_stats[row_key]["members"] += len(members)
                row_stats[row_key]["maximum_fiber_size"] = max(row_stats[row_key]["maximum_fiber_size"], len(members))
                fiber_stats[key]["members"] = len(members)
            aggregate_last_progress = time.time()
            for key in sorted(fiber_stats):
                members = member_groups[key]
                row = members[0].row
                stats = fiber_stats[key]
                fiber_writer.writerow(
                    {
                        "n": row.n,
                        "u": row.u,
                        "z": row.z,
                        "denominator": row.denominator,
                        "fixed_residue": key[2],
                        **{field: stats[field] for field in FIBER_FIELDS[5:]},
                    }
                )
                metadata["fiber_records_written"] = int(metadata["fiber_records_written"]) + 1
                _flush(fiber_handle)
                now = time.time()
                aggregate_checkpoint = (
                    int(metadata["fiber_records_written"]) % checkpoint_every == 0
                    or now - aggregate_last_progress >= progress_seconds
                    or signal_request.signal_name is not None
                )
                if aggregate_checkpoint:
                    event_handle.write(
                        _json(
                            {
                                "event": "fiber-output-progress",
                                "fibers_written": metadata["fiber_records_written"],
                                "fibers_total": fibers_count,
                            }
                        )
                        + "\n"
                    )
                    checkpoint(
                        stage="fiber-output",
                        current_pair_id=None,
                        sync_handles=(
                            pair_handle,
                            atom_handle,
                            decomposition_handle,
                            fiber_handle,
                            event_handle,
                            failure_handle,
                        ),
                    )
                    print(
                        f"[fiber-output] fibers={metadata['fiber_records_written']}/{fibers_count} "
                        f"elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    aggregate_last_progress = now
                signal_request.raise_if_requested()
            for row_key in sorted(row_stats):
                row = row_dimensions[row_key]
                stats = row_stats[row_key]
                row_writer.writerow(
                    {
                        "n": row.n,
                        "u": row.u,
                        "z": row.z,
                        "denominator": row.denominator,
                        **{field: stats[field] for field in ROW_FIELDS[4:]},
                    }
                )
                _flush(row_handle)
                if signal_request.signal_name is not None:
                    event_handle.write(
                        _json(
                            {
                                "event": "row-output-signal-boundary",
                                "n": row.n,
                                "u": row.u,
                            }
                        )
                        + "\n"
                    )
                    checkpoint(
                        stage="row-output",
                        current_pair_id=None,
                        sync_handles=(
                            pair_handle,
                            atom_handle,
                            decomposition_handle,
                            fiber_handle,
                            row_handle,
                            event_handle,
                            failure_handle,
                        ),
                    )
                signal_request.raise_if_requested()
            validation_failed = int(metadata["validation_failures"]) > 0
            event_handle.write(
                _json(
                    {
                        "event": "failed-validation" if validation_failed else "complete",
                        "pairs_processed": metadata["pairs_processed"],
                        "interval_atoms": metadata["interval_atoms"],
                        "strict_rank_atoms": metadata["strict_rank_atoms"],
                        "validation_failures": metadata["validation_failures"],
                    }
                )
                + "\n"
            )
            metadata["status"] = "failed validation" if validation_failed else "complete"
            checkpoint(
                stage="failed-validation" if validation_failed else "complete",
                current_pair_id=None,
                sync_handles=(
                    pair_handle,
                    atom_handle,
                    decomposition_handle,
                    fiber_handle,
                    row_handle,
                    event_handle,
                    failure_handle,
                ),
            )
            signal_request.raise_if_requested()
    except _SignalStop as error:
        metadata["status"] = f"terminated / partial ({error.signal_name})"
        checkpoint(stage="terminated", current_pair_id=None)
        raise
    except BaseException as error:
        metadata["status"] = "failed / partial"
        metadata["error_type"] = type(error).__name__
        metadata["error_message"] = str(error)
        if paths["checkpoint_path"].exists():
            checkpoint(stage="failed", current_pair_id=None)
        raise
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
    if metadata["status"] == "failed validation":
        raise ArithmeticError(f"closure atom analysis recorded {metadata['validation_failures']} validation failures")
    print(
        f"[complete] pairs={metadata['pairs_processed']} interval={metadata['interval_atoms']} "
        f"strict={metadata['strict_rank_atoms']} "
        f"failures={metadata['validation_failures']} elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--expected-input-sha256", required=True)
    parser.add_argument("--expected-members", type=int, required=True)
    parser.add_argument("--expected-fibers", type=int, required=True)
    parser.add_argument("--expected-max-fiber-size", type=int, required=True)
    parser.add_argument("--expected-pairs", type=int, required=True)
    parser.add_argument("--expected-splitter-checks", type=int, required=True)
    parser.add_argument("--m3-pairs", type=Path)
    parser.add_argument("--expected-m3-sha256")
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--max-pairs", type=int, required=True)
    parser.add_argument("--max-splitter-checks", type=int, default=50_000_000)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input_path,
        expected_input_sha256=args.expected_input_sha256,
        expected_members=args.expected_members,
        expected_fibers=args.expected_fibers,
        expected_max_fiber_size=args.expected_max_fiber_size,
        expected_pairs=args.expected_pairs,
        expected_splitter_checks=args.expected_splitter_checks,
        m3_pair_path=args.m3_pairs,
        expected_m3_sha256=args.expected_m3_sha256,
        output_prefix=args.output_prefix,
        max_pairs=args.max_pairs,
        max_splitter_checks=args.max_splitter_checks,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
