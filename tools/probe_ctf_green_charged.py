#!/usr/bin/env python3
"""Audit Green order and charged standard-word data on the frozen E15 pairs."""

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
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402
from tools.probe_ctf_closure_atoms import (  # noqa: E402
    StandardNode,
    standard_tree_sha256,
    standard_word_tree,
)
from tools.probe_ctf_digit_excursions import interval_phases, top_entrances  # noqa: E402

SCHEMA_VERSION = "ctf-green-charged-e15-v1"
PINNED_INPUT = Path("working_data/cap_tower_first_return/ctf_closure_atoms_e1_v2_20260730_pairs.csv")
PINNED_SHA256 = "ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e"
EXPECTED_PAIRS = 5_261
EXPECTED_EQUAL_HEIGHT = 1_019
EXPECTED_NODE_OCCURRENCES = 173_831
EXPECTED_INTERNAL_NODES = 84_285
EXPECTED_ROWS = {
    (21, 13): 2,
    (27, 17): 5_142,
    (29, 18): 117,
}

REQUIRED_FIELDS = {
    "pair_id",
    "n",
    "u",
    "z",
    "denominator",
    "fixed_residue",
    "left_height",
    "right_height",
    "left_bridge",
    "right_bridge",
    "edit_support",
    "delta_fixed_source",
    "integral_response",
    "response_numerators",
    "response_character_quotient",
    "response_integral_valid",
    "response_sign_pattern",
    "standard_tree_sha256",
    "least_standard_node_depth",
    "least_standard_seam_location",
    "m3_expected_match",
    "m3_match",
    "m3_same_height",
    "m3_certificate_valid",
    "validation_ok",
    "validation_failures",
}

PAIR_FIELDS = (
    "schema_version",
    "pair_id",
    "n",
    "u",
    "z",
    "denominator",
    "fixed_residue",
    "left_height",
    "right_height",
    "equal_native_height",
    "m3_certified",
    "response_sign",
    "green_order_valid",
    "response_min_abs",
    "response_max_abs",
    "condition_ratio_numerator",
    "condition_ratio_denominator",
    "delta_y_0",
    "response_character_quotient",
    "character_quotient_valid",
    "source_difference_mixed",
    "left_return_boundaries",
    "right_return_boundaries",
    "common_refinement_interval_count",
    "standard_tree_sha256",
    "standard_node_count",
    "standard_internal_node_count",
    "inactive_zero_nodes",
    "active_nonzero_nodes",
    "active_zero_nodes",
    "proper_active_neutral_nodes",
    "root_seam_location",
    "root_boundary_response",
    "root_left_theta",
    "root_right_theta",
    "oriented_root_charge_signs",
    "root_children_active",
    "root_children_nonneutral",
)

NODE_FIELDS = (
    "schema_version",
    "pair_id",
    "n",
    "u",
    "node_path",
    "node_depth",
    "node_start",
    "node_stop",
    "node_length",
    "node_zero_weight",
    "leaf",
    "active",
    "source_support",
    "dyadic_coefficient",
    "ternary_coefficient",
    "theta",
    "boundary_response_start",
    "boundary_response_stop",
    "contraction_lhs",
    "contraction_valid",
    "charge_residue",
    "charge_centered",
    "neutral",
    "proper_active_neutral",
    "left_theta",
    "right_theta",
    "child_composition_lhs",
    "child_composition_rhs",
    "child_composition_valid",
    "active_child_count",
    "active_neutral_child_count",
)

FALSIFIER_FIELDS = (
    "schema_version",
    "pair_id",
    "n",
    "u",
    "response_sign_pattern",
    "integral_response",
    "zero_coordinates",
    "positive_coordinates",
    "negative_coordinates",
)

ROW_FIELDS = (
    "n",
    "u",
    "pairs",
    "equal_native_height_pairs",
    "cross_height_pairs",
    "green_order_valid_pairs",
    "green_order_falsifiers",
    "common_refinement_intervals",
    "standard_nodes",
    "standard_internal_nodes",
    "inactive_zero_nodes",
    "active_nonzero_nodes",
    "active_zero_nodes",
    "proper_active_neutral_nodes",
    "root_charge_sign_pp",
    "root_charge_sign_pm",
    "root_charge_sign_mp",
    "root_charge_sign_mm",
)


@dataclass(frozen=True)
class OutputPaths:
    """Durable artifact paths for one run."""

    pair_metrics: Path
    standard_nodes: Path
    return_intervals: Path
    falsifiers: Path
    rows: Path
    events: Path
    failures: Path
    checkpoint: Path
    metadata: Path
    summary: Path


@dataclass
class DeferredSignal:
    """Defer a process signal until the current pair is fully durable."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        """Remember the first requested signal."""
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _parse_vector(value: str, *, field: str, length: int | None = None) -> tuple[int, ...]:
    try:
        decoded = json.loads(value)
    except json.JSONDecodeError as error:
        raise ValueError(f"{field} is not valid JSON") from error
    if not isinstance(decoded, list) or any(isinstance(item, bool) or not isinstance(item, int) for item in decoded):
        raise ValueError(f"{field} must encode an integer vector")
    vector = tuple(decoded)
    if length is not None and len(vector) != length:
        raise ValueError(f"{field} has length {len(vector)}, expected {length}")
    return vector


def _parse_flag(value: str, *, field: str, allow_blank: bool = False) -> bool | None:
    if allow_blank and value == "":
        return None
    if value in {"1", "true", "True"}:
        return True
    if value in {"0", "false", "False"}:
        return False
    raise ValueError(f"{field} is not a valid flag")


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _flush(*handles: object) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def centered_residue(value: int, modulus: int) -> int:
    """Return the canonical centered representative for odd ``modulus``."""
    if modulus <= 0 or modulus % 2 == 0:
        raise ValueError("centered residue requires a positive odd modulus")
    residue = value % modulus
    return residue if residue <= modulus // 2 else residue - modulus


def interval_coefficients(
    phases: Sequence[int],
    increments: Sequence[int],
    source: Sequence[int],
) -> tuple[int, int, int]:
    """Return ``(A_I, B_I, Theta_I(source))`` in forward interval order."""
    if not phases:
        raise ValueError("interval must be nonempty")
    if len(increments) != len(source):
        raise ValueError("increment and source dimensions differ")
    dyadic = 1
    ternary = 1
    theta = 0
    for phase in phases:
        theta = 3 * theta + dyadic * source[phase]
        dyadic *= 1 << (increments[phase] + 1)
        ternary *= 3
    return dyadic, ternary, theta


def iter_standard_nodes(
    node: StandardNode,
    *,
    path: str = "",
    depth: int = 0,
) -> Iterator[tuple[str, int, StandardNode]]:
    """Yield every standard-tree node in deterministic preorder."""
    yield path, depth, node
    if node.left is not None and node.right is not None:
        yield from iter_standard_nodes(node.left, path=path + "L", depth=depth + 1)
        yield from iter_standard_nodes(node.right, path=path + "R", depth=depth + 1)
    elif node.left is not None or node.right is not None:
        raise ValueError("standard tree has a one-sided internal node")


def _node_values(
    node: StandardNode,
    *,
    increments: Sequence[int],
    source: Sequence[int],
    response: Sequence[int],
    denominator: int,
) -> dict[str, object]:
    phases = tuple(range(node.start, node.stop))
    dyadic, ternary, theta = interval_coefficients(phases, increments, source)
    response_start = response[node.start]
    response_stop = response[node.stop % len(response)]
    lhs = dyadic * response_stop - ternary * response_start
    support = tuple(phase for phase in phases if source[phase] != 0)
    active = bool(support)
    neutral = theta % denominator == 0
    return {
        "phases": phases,
        "dyadic": dyadic,
        "ternary": ternary,
        "theta": theta,
        "response_start": response_start,
        "response_stop": response_stop,
        "lhs": lhs,
        "valid": lhs == theta,
        "support": support,
        "active": active,
        "neutral": neutral,
    }


def analyze_standard_tree(
    *,
    pair_id: str,
    n: int,
    u: int,
    tree: StandardNode,
    increments: Sequence[int],
    source: Sequence[int],
    response: Sequence[int],
    denominator: int,
) -> tuple[list[dict[str, object]], dict[str, object]]:
    """Return every charged node and aggregate exact tree statistics."""
    rows: list[dict[str, object]] = []
    by_path: dict[str, dict[str, object]] = {}
    nodes = tuple(iter_standard_nodes(tree))
    for path, _depth, node in nodes:
        by_path[path] = _node_values(
            node,
            increments=increments,
            source=source,
            response=response,
            denominator=denominator,
        )

    inactive_zero = 0
    active_nonzero = 0
    active_zero = 0
    proper_active_neutral = 0
    internal = 0
    for path, depth, node in nodes:
        values = by_path[path]
        leaf = node.left is None
        left_theta: int | str = ""
        right_theta: int | str = ""
        composition_lhs: int | str = ""
        composition_rhs: int | str = ""
        composition_valid: bool | str = ""
        active_child_count: int | str = ""
        active_neutral_child_count: int | str = ""
        if not leaf:
            internal += 1
            left = by_path[path + "L"]
            right = by_path[path + "R"]
            left_theta = int(left["theta"])
            right_theta = int(right["theta"])
            composition_lhs = int(values["theta"])
            composition_rhs = int(right["ternary"]) * left_theta + int(left["dyadic"]) * right_theta
            composition_valid = composition_lhs == composition_rhs
            active_child_count = int(bool(left["active"])) + int(bool(right["active"]))
            active_neutral_child_count = int(bool(left["active"]) and bool(left["neutral"])) + int(
                bool(right["active"]) and bool(right["neutral"])
            )

        active = bool(values["active"])
        theta = int(values["theta"])
        neutral = bool(values["neutral"])
        if not active and theta == 0:
            inactive_zero += 1
        elif active and theta != 0:
            active_nonzero += 1
        elif active:
            active_zero += 1
        if path and active and neutral:
            proper_active_neutral += 1

        rows.append(
            {
                "schema_version": SCHEMA_VERSION,
                "pair_id": pair_id,
                "n": n,
                "u": u,
                "node_path": path or "root",
                "node_depth": depth,
                "node_start": node.start,
                "node_stop": node.stop,
                "node_length": node.u,
                "node_zero_weight": node.z,
                "leaf": int(leaf),
                "active": int(active),
                "source_support": _json(values["support"]),
                "dyadic_coefficient": values["dyadic"],
                "ternary_coefficient": values["ternary"],
                "theta": theta,
                "boundary_response_start": values["response_start"],
                "boundary_response_stop": values["response_stop"],
                "contraction_lhs": values["lhs"],
                "contraction_valid": int(bool(values["valid"])),
                "charge_residue": theta % denominator,
                "charge_centered": centered_residue(theta, denominator),
                "neutral": int(neutral),
                "proper_active_neutral": int(bool(path) and active and neutral),
                "left_theta": left_theta,
                "right_theta": right_theta,
                "child_composition_lhs": composition_lhs,
                "child_composition_rhs": composition_rhs,
                "child_composition_valid": ("" if composition_valid == "" else int(bool(composition_valid))),
                "active_child_count": active_child_count,
                "active_neutral_child_count": active_neutral_child_count,
            }
        )

    root_left = by_path["L"]
    root_right = by_path["R"]
    orientation = 1 if all(value > 0 for value in response) else -1

    def sign(value: int) -> str:
        oriented = orientation * value
        return "+" if oriented > 0 else "-" if oriented < 0 else "0"

    return rows, {
        "nodes": len(nodes),
        "internal": internal,
        "inactive_zero": inactive_zero,
        "active_nonzero": active_nonzero,
        "active_zero": active_zero,
        "proper_active_neutral": proper_active_neutral,
        "root_left_theta": root_left["theta"],
        "root_right_theta": root_right["theta"],
        "root_signs": sign(int(root_left["theta"])) + sign(int(root_right["theta"])),
        "root_children_active": bool(root_left["active"]) and bool(root_right["active"]),
        "root_children_nonneutral": not bool(root_left["neutral"]) and not bool(root_right["neutral"]),
        "all_contractions_valid": all(bool(row["contraction_valid"]) for row in rows),
        "all_compositions_valid": all(row["child_composition_valid"] in {"", 1} for row in rows),
    }


def analyze_returns(
    *,
    left_bridge: Sequence[int],
    right_bridge: Sequence[int],
    increments: Sequence[int],
    source: Sequence[int],
    response: Sequence[int],
) -> dict[str, object]:
    """Return exact top-return common-refinement data for one pair."""
    left = top_entrances(left_bridge)
    right = top_entrances(right_bridge)
    boundaries = tuple(sorted(set(left) | set(right)))
    if not boundaries:
        raise ArithmeticError("positive pair has no top-return boundary")
    intervals: list[dict[str, object]] = []
    for index, start in enumerate(boundaries):
        stop = boundaries[(index + 1) % len(boundaries)]
        phases = interval_phases(start=start, stop=stop, period=len(increments))
        dyadic, ternary, theta = interval_coefficients(phases, increments, source)
        lhs = dyadic * response[stop] - ternary * response[start]
        intervals.append(
            {
                "start": start,
                "stop": stop,
                "phases": phases,
                "length": len(phases),
                "dyadic_coefficient": dyadic,
                "ternary_coefficient": ternary,
                "delta_theta": theta,
                "delta_response_start": response[start],
                "delta_response_stop": response[stop],
                "contraction_lhs": lhs,
                "contraction_valid": lhs == theta,
            }
        )
    return {
        "left_return_boundaries": left,
        "right_return_boundaries": right,
        "removed_boundaries": tuple(sorted(set(left) - set(right))),
        "added_boundaries": tuple(sorted(set(right) - set(left))),
        "common_boundaries": boundaries,
        "intervals": intervals,
        "all_contractions_valid": all(bool(interval["contraction_valid"]) for interval in intervals),
    }


def analyze_pair(  # noqa: C901
    raw: dict[str, str],
    *,
    trees: dict[tuple[int, int], StandardNode],
) -> tuple[dict[str, object], list[dict[str, object]], dict[str, object], dict[str, object] | None]:
    """Independently validate one catalog row and derive all requested data."""
    pair_id = raw["pair_id"]
    n, u, z = int(raw["n"]), int(raw["u"]), int(raw["z"])
    denominator = int(raw["denominator"])
    if z != n - u or denominator != (1 << n) - 3**u or denominator <= 1:
        raise ValueError(f"{pair_id}: invalid row arithmetic")
    increments = mechanical_increments(u, z)
    weights = mechanical_weights(u, z)
    tree = trees.get((u, z))
    if tree is None:
        tree = standard_word_tree(u, z)
        trees[(u, z)] = tree
    tree_hash = standard_tree_sha256(tree)
    if tree_hash != raw["standard_tree_sha256"]:
        raise ArithmeticError(f"{pair_id}: standard-tree hash mismatch")
    if int(raw["least_standard_node_depth"]) != 0:
        raise ArithmeticError(f"{pair_id}: edit support does not cross the root seam")

    left_bridge = _parse_vector(raw["left_bridge"], field="left_bridge", length=u + 1)
    right_bridge = _parse_vector(raw["right_bridge"], field="right_bridge", length=u + 1)
    if left_bridge[0] != 0 or left_bridge[-1] != 0 or right_bridge[0] != 0 or right_bridge[-1] != 0:
        raise ValueError(f"{pair_id}: bridge endpoints are not zero")
    if max(left_bridge) != int(raw["left_height"]) or max(right_bridge) != int(raw["right_height"]):
        raise ArithmeticError(f"{pair_id}: stored native height mismatch")
    for bridge in (left_bridge, right_bridge):
        if any(bridge[index + 1] > bridge[index] + increments[index] for index in range(u)):
            raise ValueError(f"{pair_id}: illegal bridge step")

    source = tuple((1 << (z - right_bridge[index])) - (1 << (z - left_bridge[index])) for index in range(u))
    stored_source = _parse_vector(raw["delta_fixed_source"], field="delta_fixed_source", length=u)
    if source != stored_source:
        raise ArithmeticError(f"{pair_id}: source difference mismatch")
    edit_support = _parse_vector(raw["edit_support"], field="edit_support")
    if edit_support != tuple(index for index, value in enumerate(source) if value):
        raise ArithmeticError(f"{pair_id}: edit support mismatch")

    response = _parse_vector(raw["integral_response"], field="integral_response", length=u)
    numerators = _parse_vector(raw["response_numerators"], field="response_numerators", length=u)
    if numerators != tuple(denominator * value for value in response):
        raise ArithmeticError(f"{pair_id}: response-numerator mismatch")
    if _parse_flag(raw["response_integral_valid"], field="response_integral_valid") is not True:
        raise ArithmeticError(f"{pair_id}: source marks response nonintegral")
    for phase in range(u):
        lhs = (1 << (increments[phase] + 1)) * response[(phase + 1) % u] - 3 * response[phase]
        if lhs != source[phase]:
            raise ArithmeticError(f"{pair_id}: bridge response equation failed at {phase}")

    quotient = sum(value * weight for value, weight in zip(source, weights, strict=True))
    if quotient % denominator:
        raise ArithmeticError(f"{pair_id}: same-class character is not divisible by D")
    quotient //= denominator
    stored_quotient = int(raw["response_character_quotient"])
    if quotient != stored_quotient or quotient != response[0]:
        raise ArithmeticError(f"{pair_id}: character quotient mismatch")

    signs = {0 if value == 0 else 1 if value > 0 else -1 for value in response}
    green_valid = signs in ({1}, {-1})
    expected_pattern = "".join("+" if value > 0 else "-" if value < 0 else "0" for value in response)
    if expected_pattern != raw["response_sign_pattern"]:
        raise ArithmeticError(f"{pair_id}: response sign pattern mismatch")
    absolute = tuple(abs(value) for value in response)
    minimum = min(absolute)
    maximum = max(absolute)
    ratio = Fraction(maximum, minimum) if minimum else None
    left_height = int(raw["left_height"])
    right_height = int(raw["right_height"])
    equal_height = left_height == right_height
    stored_same_height = _parse_flag(raw["m3_same_height"], field="m3_same_height", allow_blank=True)
    if equal_height:
        if (
            stored_same_height is not True
            or _parse_flag(raw["m3_expected_match"], field="m3_expected_match") is not True
            or _parse_flag(raw["m3_match"], field="m3_match") is not True
            or _parse_flag(raw["m3_certificate_valid"], field="m3_certificate_valid") is not True
        ):
            raise ArithmeticError(f"{pair_id}: equal-height M3 certificate failed")
    elif stored_same_height is not None:
        raise ArithmeticError(f"{pair_id}: cross-height pair has an M3 same-height flag")
    if _parse_flag(raw["validation_ok"], field="validation_ok") is not True or raw["validation_failures"] != "[]":
        raise ArithmeticError(f"{pair_id}: source pair validation failed")

    node_rows, node_stats = analyze_standard_tree(
        pair_id=pair_id,
        n=n,
        u=u,
        tree=tree,
        increments=increments,
        source=source,
        response=response,
        denominator=denominator,
    )
    returns = analyze_returns(
        left_bridge=left_bridge,
        right_bridge=right_bridge,
        increments=increments,
        source=source,
        response=response,
    )
    if (
        not node_stats["all_contractions_valid"]
        or not node_stats["all_compositions_valid"]
        or not returns["all_contractions_valid"]
    ):
        raise ArithmeticError(f"{pair_id}: exact charged identity failed")
    root_seam = tree.left.stop if tree.left is not None else 0
    if root_seam != int(raw["least_standard_seam_location"]):
        raise ArithmeticError(f"{pair_id}: root seam mismatch")

    pair_record = {
        "schema_version": SCHEMA_VERSION,
        "pair_id": pair_id,
        "n": n,
        "u": u,
        "z": z,
        "denominator": denominator,
        "fixed_residue": int(raw["fixed_residue"]),
        "left_height": left_height,
        "right_height": right_height,
        "equal_native_height": int(equal_height),
        "m3_certified": int(equal_height),
        "response_sign": "+" if signs == {1} else "-" if signs == {-1} else "mixed_or_zero",
        "green_order_valid": int(green_valid),
        "response_min_abs": minimum,
        "response_max_abs": maximum,
        "condition_ratio_numerator": "" if ratio is None else ratio.numerator,
        "condition_ratio_denominator": "" if ratio is None else ratio.denominator,
        "delta_y_0": response[0],
        "response_character_quotient": stored_quotient,
        "character_quotient_valid": 1,
        "source_difference_mixed": int(any(value > 0 for value in source) and any(value < 0 for value in source)),
        "left_return_boundaries": _json(returns["left_return_boundaries"]),
        "right_return_boundaries": _json(returns["right_return_boundaries"]),
        "common_refinement_interval_count": len(returns["intervals"]),
        "standard_tree_sha256": tree_hash,
        "standard_node_count": node_stats["nodes"],
        "standard_internal_node_count": node_stats["internal"],
        "inactive_zero_nodes": node_stats["inactive_zero"],
        "active_nonzero_nodes": node_stats["active_nonzero"],
        "active_zero_nodes": node_stats["active_zero"],
        "proper_active_neutral_nodes": node_stats["proper_active_neutral"],
        "root_seam_location": root_seam,
        "root_boundary_response": _json((response[0], response[root_seam])),
        "root_left_theta": node_stats["root_left_theta"],
        "root_right_theta": node_stats["root_right_theta"],
        "oriented_root_charge_signs": node_stats["root_signs"],
        "root_children_active": int(bool(node_stats["root_children_active"])),
        "root_children_nonneutral": int(bool(node_stats["root_children_nonneutral"])),
    }
    return_record = {
        "schema_version": SCHEMA_VERSION,
        "pair_id": pair_id,
        "n": n,
        "u": u,
        **returns,
    }
    falsifier: dict[str, object] | None = None
    if not green_valid:
        falsifier = {
            "schema_version": SCHEMA_VERSION,
            "pair_id": pair_id,
            "n": n,
            "u": u,
            "response_sign_pattern": expected_pattern,
            "integral_response": _json(response),
            "zero_coordinates": _json(tuple(index for index, value in enumerate(response) if value == 0)),
            "positive_coordinates": _json(tuple(index for index, value in enumerate(response) if value > 0)),
            "negative_coordinates": _json(tuple(index for index, value in enumerate(response) if value < 0)),
        }
    return pair_record, node_rows, return_record, falsifier


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        pair_metrics=prefix.with_name(prefix.name + "_pairs.csv"),
        standard_nodes=prefix.with_name(prefix.name + "_standard_nodes.csv"),
        return_intervals=prefix.with_name(prefix.name + "_return_intervals.jsonl"),
        falsifiers=prefix.with_name(prefix.name + "_green_falsifiers.csv"),
        rows=prefix.with_name(prefix.name + "_rows.csv"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        failures=prefix.with_name(prefix.name + "_failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


def _summary(metadata: dict[str, object]) -> str:
    counters = metadata["counters"]
    return f"""# CTF Green/Charged E15 Probe

Status: {metadata["status"]}

Input: `{metadata["input_path"]}`
SHA-256: `{metadata["input_sha256"]}`

## Durable Counters

- pairs scanned: {counters["pairs"]}
- equal-native-height / cross-height: {counters["equal_height"]} / {counters["cross_height"]}
- Green-order finite passes / falsifiers: {counters["green_valid"]} / {counters["green_falsifiers"]}
- common first-return refinement intervals: {counters["return_intervals"]}
- standard nodes / internal nodes: {counters["nodes"]} / {counters["internal_nodes"]}
- inactive zero nodes: {counters["inactive_zero_nodes"]}
- active nonzero nodes: {counters["active_nonzero_nodes"]}
- active zero nodes: {counters["active_zero_nodes"]}
- proper active neutral nodes: {counters["proper_active_neutral_nodes"]}
- root children active and nonneutral: {counters["root_children_active_nonneutral"]}
- oriented root-child sign patterns: `{_json(counters["root_sign_patterns"])}`
- global minimum nonzero response magnitude: {counters["global_min_abs"]}
- global maximum response magnitude: {counters["global_max_abs"]}
- largest within-pair exact condition ratio: {counters["max_condition_ratio"]}

## Raw Artifacts

- pair metrics: `{metadata["pair_metrics_path"]}`
- standard-node records: `{metadata["standard_nodes_path"]}`
- first-return records: `{metadata["return_intervals_path"]}`
- Green falsifiers: `{metadata["falsifiers_path"]}`
- row aggregates: `{metadata["rows_path"]}`
- events: `{metadata["events_path"]}`
- failures: `{metadata["failures_path"]}`
- checkpoint: `{metadata["checkpoint_path"]}`
- log: `{metadata["log_path"]}`

## Boundary

All claims are exact only on the frozen E15 full same-class pair catalog.
Finite absence of a Green-order falsifier is not a general proof. Standard
node charge records test exact interval identities and active neutrality;
they do not establish a finite-state recursion or cone theorem.
"""


def _serialize_rows(row_counts: dict[tuple[int, int], Counter[str]]) -> list[dict[str, object]]:
    records: list[dict[str, object]] = []
    for (n, u), counts in sorted(row_counts.items()):
        records.append(
            {
                "n": n,
                "u": u,
                "pairs": counts["pairs"],
                "equal_native_height_pairs": counts["equal_height"],
                "cross_height_pairs": counts["cross_height"],
                "green_order_valid_pairs": counts["green_valid"],
                "green_order_falsifiers": counts["green_falsifiers"],
                "common_refinement_intervals": counts["return_intervals"],
                "standard_nodes": counts["nodes"],
                "standard_internal_nodes": counts["internal_nodes"],
                "inactive_zero_nodes": counts["inactive_zero_nodes"],
                "active_nonzero_nodes": counts["active_nonzero_nodes"],
                "active_zero_nodes": counts["active_zero_nodes"],
                "proper_active_neutral_nodes": counts["proper_active_neutral_nodes"],
                "root_charge_sign_pp": counts["root_++"],
                "root_charge_sign_pm": counts["root_+-"],
                "root_charge_sign_mp": counts["root_-+"],
                "root_charge_sign_mm": counts["root_--"],
            }
        )
    return records


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    output_prefix: Path,
    expected_sha256: str | None,
    expected_pairs: int | None,
    expected_equal_height: int | None,
    expected_nodes: int | None,
    expected_internal_nodes: int | None,
    expected_rows: dict[tuple[int, int], int] | None,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    deferred_signal: DeferredSignal | None = None,
) -> dict[str, object]:
    """Run the durable finite Green/charged audit."""
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("invalid checkpoint or progress interval")
    actual_hash = _sha256(input_path)
    if expected_sha256 is not None and actual_hash != expected_sha256:
        raise ValueError(f"input hash mismatch: expected {expected_sha256}, found {actual_hash}")
    paths = _paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for path in paths.__dict__.values():
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    counters: dict[str, object] = {
        "pairs": 0,
        "equal_height": 0,
        "cross_height": 0,
        "green_valid": 0,
        "green_falsifiers": 0,
        "return_intervals": 0,
        "nodes": 0,
        "internal_nodes": 0,
        "inactive_zero_nodes": 0,
        "active_nonzero_nodes": 0,
        "active_zero_nodes": 0,
        "proper_active_neutral_nodes": 0,
        "root_children_active_nonneutral": 0,
        "root_sign_patterns": {},
        "global_min_abs": None,
        "global_max_abs": 0,
        "max_condition_ratio": None,
        "last_pair_id": None,
    }
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": actual_hash,
        "output_prefix": str(output_prefix),
        "pair_metrics_path": str(paths.pair_metrics),
        "standard_nodes_path": str(paths.standard_nodes),
        "return_intervals_path": str(paths.return_intervals),
        "falsifiers_path": str(paths.falsifiers),
        "rows_path": str(paths.rows),
        "events_path": str(paths.events),
        "failures_path": str(paths.failures),
        "checkpoint_path": str(paths.checkpoint),
        "summary_path": str(paths.summary),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "started_unix": started,
        "counters": counters,
    }
    row_counts: dict[tuple[int, int], Counter[str]] = defaultdict(Counter)
    root_signs: Counter[str] = Counter()
    maximum_ratio: Fraction | None = None
    trees: dict[tuple[int, int], StandardNode] = {}
    seen_pairs: set[str] = set()

    with (
        paths.pair_metrics.open("x", newline="", encoding="utf-8") as pair_handle,
        paths.standard_nodes.open("x", newline="", encoding="utf-8") as node_handle,
        paths.return_intervals.open("x", encoding="utf-8") as return_handle,
        paths.falsifiers.open("x", newline="", encoding="utf-8") as falsifier_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
        paths.failures.open("x", encoding="utf-8") as failure_handle,
    ):
        pair_writer = csv.DictWriter(pair_handle, fieldnames=PAIR_FIELDS)
        node_writer = csv.DictWriter(node_handle, fieldnames=NODE_FIELDS)
        falsifier_writer = csv.DictWriter(falsifier_handle, fieldnames=FALSIFIER_FIELDS)
        pair_writer.writeheader()
        node_writer.writeheader()
        falsifier_writer.writeheader()
        _flush(
            pair_handle,
            node_handle,
            return_handle,
            falsifier_handle,
            event_handle,
            failure_handle,
        )

        def checkpoint(event: str) -> None:
            counters["root_sign_patterns"] = dict(sorted(root_signs.items()))
            counters["max_condition_ratio"] = (
                None if maximum_ratio is None else f"{maximum_ratio.numerator}/{maximum_ratio.denominator}"
            )
            metadata["elapsed_seconds"] = time.time() - started
            event_handle.write(
                _json(
                    {
                        "event": event,
                        "elapsed_seconds": metadata["elapsed_seconds"],
                        "counters": counters,
                    }
                )
                + "\n"
            )
            _flush(
                pair_handle,
                node_handle,
                return_handle,
                falsifier_handle,
                event_handle,
                failure_handle,
            )
            _write_json_atomic(paths.checkpoint, metadata)
            _write_json_atomic(paths.metadata, metadata)
            _write_text_atomic(paths.summary, _summary(metadata))

        checkpoint("initialized")
        last_progress = started
        try:
            with input_path.open("r", newline="", encoding="utf-8") as input_handle:
                reader = csv.DictReader(input_handle)
                missing = REQUIRED_FIELDS.difference(reader.fieldnames or ())
                if missing:
                    raise ValueError(f"input header missing fields: {sorted(missing)}")
                for raw in reader:
                    pair_id = raw["pair_id"]
                    if pair_id in seen_pairs:
                        raise ValueError(f"duplicate pair identifier {pair_id}")
                    seen_pairs.add(pair_id)
                    pair_record, nodes, returns, falsifier = analyze_pair(raw, trees=trees)
                    pair_writer.writerow(pair_record)
                    node_writer.writerows(nodes)
                    return_handle.write(
                        _json(
                            {
                                **returns,
                                "left_return_boundaries": list(returns["left_return_boundaries"]),
                                "right_return_boundaries": list(returns["right_return_boundaries"]),
                                "removed_boundaries": list(returns["removed_boundaries"]),
                                "added_boundaries": list(returns["added_boundaries"]),
                                "common_boundaries": list(returns["common_boundaries"]),
                            }
                        )
                        + "\n"
                    )
                    if falsifier is not None:
                        falsifier_writer.writerow(falsifier)

                    row = (int(pair_record["n"]), int(pair_record["u"]))
                    counts = row_counts[row]
                    counts["pairs"] += 1
                    counters["pairs"] = int(counters["pairs"]) + 1
                    equal = bool(pair_record["equal_native_height"])
                    key = "equal_height" if equal else "cross_height"
                    counts[key] += 1
                    counters[key] = int(counters[key]) + 1
                    valid = bool(pair_record["green_order_valid"])
                    key = "green_valid" if valid else "green_falsifiers"
                    counts[key] += 1
                    counters[key] = int(counters[key]) + 1
                    for source_key, counter_key in (
                        ("common_refinement_interval_count", "return_intervals"),
                        ("standard_node_count", "nodes"),
                        ("standard_internal_node_count", "internal_nodes"),
                        ("inactive_zero_nodes", "inactive_zero_nodes"),
                        ("active_nonzero_nodes", "active_nonzero_nodes"),
                        ("active_zero_nodes", "active_zero_nodes"),
                        ("proper_active_neutral_nodes", "proper_active_neutral_nodes"),
                    ):
                        amount = int(pair_record[source_key])
                        counts[counter_key] += amount
                        counters[counter_key] = int(counters[counter_key]) + amount
                    sign_pattern = str(pair_record["oriented_root_charge_signs"])
                    root_signs[sign_pattern] += 1
                    counts["root_" + sign_pattern] += 1
                    if bool(pair_record["root_children_active"]) and bool(pair_record["root_children_nonneutral"]):
                        counters["root_children_active_nonneutral"] = (
                            int(counters["root_children_active_nonneutral"]) + 1
                        )
                    minimum = int(pair_record["response_min_abs"])
                    maximum = int(pair_record["response_max_abs"])
                    if minimum:
                        previous = counters["global_min_abs"]
                        counters["global_min_abs"] = minimum if previous is None else min(int(previous), minimum)
                        ratio = Fraction(
                            int(pair_record["condition_ratio_numerator"]),
                            int(pair_record["condition_ratio_denominator"]),
                        )
                        if maximum_ratio is None or ratio > maximum_ratio:
                            maximum_ratio = ratio
                    counters["global_max_abs"] = max(int(counters["global_max_abs"]), maximum)
                    counters["last_pair_id"] = pair_id

                    now = time.time()
                    if int(counters["pairs"]) % checkpoint_every == 0:
                        checkpoint("checkpoint")
                    if now - last_progress >= progress_seconds:
                        print(
                            "[green-charged] "
                            f"pairs={counters['pairs']} "
                            f"nodes={counters['nodes']} "
                            f"falsifiers={counters['green_falsifiers']} "
                            f"elapsed={now - started:.1f}s",
                            flush=True,
                        )
                        last_progress = now
                    if deferred_signal is not None and deferred_signal.signal_name:
                        metadata["status"] = f"stopped / partial after {deferred_signal.signal_name}"
                        checkpoint("signal_stop")
                        return metadata

            actual_rows = {row: counts["pairs"] for row, counts in row_counts.items()}
            if expected_pairs is not None and counters["pairs"] != expected_pairs:
                raise ArithmeticError(f"pair gate failed: expected {expected_pairs}, found {counters['pairs']}")
            if expected_equal_height is not None and counters["equal_height"] != expected_equal_height:
                raise ArithmeticError(
                    f"equal-height gate failed: expected {expected_equal_height}, found {counters['equal_height']}"
                )
            if expected_nodes is not None and counters["nodes"] != expected_nodes:
                raise ArithmeticError(f"node gate failed: expected {expected_nodes}, found {counters['nodes']}")
            if expected_internal_nodes is not None and counters["internal_nodes"] != expected_internal_nodes:
                raise ArithmeticError(
                    f"internal-node gate failed: expected {expected_internal_nodes}, found {counters['internal_nodes']}"
                )
            if expected_rows is not None and actual_rows != expected_rows:
                raise ArithmeticError(f"row gate failed: expected {expected_rows}, found {actual_rows}")

            with paths.rows.open("x", newline="", encoding="utf-8") as rows_handle:
                writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
                writer.writeheader()
                writer.writerows(_serialize_rows(row_counts))
                _flush(rows_handle)
            metadata["status"] = "complete"
            metadata["completed_unix"] = time.time()
            checkpoint("complete")
            print(
                "[green-charged] complete "
                f"pairs={counters['pairs']} nodes={counters['nodes']} "
                f"falsifiers={counters['green_falsifiers']}",
                flush=True,
            )
            return metadata
        except Exception as error:
            failure_handle.write(
                _json(
                    {
                        "event": "failure",
                        "error_type": type(error).__name__,
                        "error": str(error),
                        "counters": counters,
                    }
                )
                + "\n"
            )
            metadata["status"] = "failed / partial"
            metadata["error_type"] = type(error).__name__
            metadata["error"] = str(error)
            checkpoint("failure")
            raise


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=PINNED_INPUT)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=50)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="ctf-green-20260730")
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", default="")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    deferred = DeferredSignal()
    signal.signal(signal.SIGINT, deferred.request)
    signal.signal(signal.SIGTERM, deferred.request)
    signal.signal(signal.SIGHUP, deferred.request)
    command = args.command or " ".join([sys.executable, *sys.argv])
    run_probe(
        input_path=args.input,
        output_prefix=args.output_prefix,
        expected_sha256=PINNED_SHA256,
        expected_pairs=EXPECTED_PAIRS,
        expected_equal_height=EXPECTED_EQUAL_HEIGHT,
        expected_nodes=EXPECTED_NODE_OCCURRENCES,
        expected_internal_nodes=EXPECTED_INTERNAL_NODES,
        expected_rows=EXPECTED_ROWS,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
        deferred_signal=deferred,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
