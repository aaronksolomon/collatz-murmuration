#!/usr/bin/env python3
"""Census every neutral two-generator filter on frozen CTF v4 residuals."""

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
from collections import defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from functools import cache
from itertools import combinations
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402

SCHEMA_VERSION = "ctf-k2-filter-geometry-v1"
SOURCE_SCHEMA_VERSION = "ctf-neutral-filter-hierarchy-v4"
PINNED_INPUT = Path(
    "working_data/cap_tower_first_return/ctf_neutral_filter_component_ladder_k6_v4_20260801_records.csv"
)
PINNED_SHA256 = "48fa06213fa1a02e6da032b557eb0930ac917e94a157aedd4b998753370f1e1c"
PINNED_RECORDS = 75_793
EXPECTED_K2_PROFILES = 9_451

REQUIRED_FIELDS = {
    "schema_version",
    "source_label",
    "scope",
    "n",
    "u",
    "z",
    "denominator",
    "modulus",
    "input_ordinal",
    "height",
    "ideal_area",
    "descent_rank",
    "bridge",
    "proper_cap_zero_depths",
    "classification",
    "generator_minimum_status",
    "exact_minimum_generators",
    "witness_generator_count",
}

PAIR_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "modulus",
    "input_ordinal",
    "pair_ordinal",
    "parent_height",
    "parent_area",
    "parent_descent_rank",
    "x_phase",
    "x_height",
    "x_label",
    "x_top_codistance",
    "x_cone_size",
    "x_cone_residue",
    "x_depth_vector",
    "x_support_intervals",
    "x_max_slice_intervals",
    "x_is_staircase_arc",
    "y_phase",
    "y_height",
    "y_label",
    "y_top_codistance",
    "y_cone_size",
    "y_cone_residue",
    "y_depth_vector",
    "y_support_intervals",
    "y_max_slice_intervals",
    "y_is_staircase_arc",
    "intersection_topology",
    "intersection_size",
    "intersection_generator_count",
    "intersection_residue",
    "join_phase",
    "join_height",
    "join_label",
    "cancellation_identity",
    "union_size",
    "deletion_depth_vector",
    "maximum_deletion_depth",
    "deletion_support_intervals",
    "one_layer_pair",
    "same_root_height",
    "same_top_codistance",
    "child_bridge",
    "child_area",
    "child_descent_rank",
    "descent_rank_change",
)

PROFILE_FIELDS = (
    "schema_version",
    "source_label",
    "scope",
    "n",
    "u",
    "z",
    "denominator",
    "modulus",
    "input_ordinal",
    "height",
    "ideal_area",
    "descent_rank",
    "bridge",
    "candidate_pair_count",
    "neutral_pair_count",
    "one_layer_pair_count",
    "disjoint_pair_count",
    "single_join_pair_count",
    "minimum_union_size",
    "maximum_union_size",
    "maximum_deletion_depth",
    "profile_ladder",
)

PANEL_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "modulus",
    "profiles",
    "candidate_pairs",
    "neutral_pairs",
    "one_layer_pairs",
    "disjoint_pairs",
    "single_join_pairs",
    "one_layer_pair_profiles",
    "disjoint_thick_pair_profiles",
    "single_join_only_profiles",
    "minimum_neutral_pairs_per_profile",
    "maximum_neutral_pairs_per_profile",
    "maximum_deletion_depth",
)


@dataclass(frozen=True)
class Profile:
    """One validated schema-v4 exact-minimum-two residual profile."""

    source_label: str
    scope: str
    n: int
    u: int
    z: int
    denominator: int
    modulus: int
    input_ordinal: int
    height: int
    area: int
    descent_rank: int
    bridge: tuple[int, ...]
    increments: tuple[int, ...]
    weights: tuple[int, ...]

    @property
    def panel(self) -> tuple[int, int, int]:
        return self.n, self.u, self.modulus


@dataclass(frozen=True)
class Cell:
    """One SDP-R18 gap-poset cell and its projected deletion charge."""

    phase: int
    height: int
    label: int
    charge: int


@dataclass(frozen=True)
class CellPoset:
    """Bitset form of the finite profile ideal."""

    cells: tuple[Cell, ...]
    upper_masks: tuple[int, ...]
    lower_masks: tuple[int, ...]
    cone_residues: tuple[int, ...]


@dataclass(frozen=True)
class PairGeometry:
    """One exact neutral incomparable-generator pair."""

    x_index: int
    y_index: int
    x_mask: int
    y_mask: int
    intersection_mask: int
    union_mask: int
    intersection_generators: tuple[int, ...]
    child_bridge: tuple[int, ...]
    deletion_depths: tuple[int, ...]
    x_depths: tuple[int, ...]
    y_depths: tuple[int, ...]
    child_descent_rank: int

    @property
    def topology(self) -> str:
        return "disjoint" if not self.intersection_mask else "single_join"

    @property
    def one_layer(self) -> bool:
        return max(self.deletion_depths) == 1


@dataclass(frozen=True)
class OutputPaths:
    """All exclusive durable artifacts."""

    pairs: Path
    profiles: Path
    panels: Path
    representatives: Path
    events: Path
    failures: Path
    checkpoint: Path
    metadata: Path
    summary: Path


@dataclass
class DeferredSignal:
    """Remember the first termination signal until a durable batch boundary."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class AnalyzerInterrupted(InterruptedError):
    """Raised after a signal request has been durably checkpointed."""


def lower_mechanical_increments(u: int, z: int) -> tuple[int, ...]:
    """Return the lower-mechanical word of slope ``z/u``."""
    if not 0 < z < u:
        raise ValueError("mechanical increments require 0 < z < u")
    return tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))


def legal_gap_word(bridge: Sequence[int], increments: Sequence[int]) -> tuple[int, ...]:
    """Validate a bridge and return ``a_t + L_t - L_(t+1)``."""
    if len(bridge) != len(increments) + 1 or bridge[0] or bridge[-1]:
        raise ValueError("bridge endpoints or clock dimension are invalid")
    if any(type(level) is not int or level < 0 for level in bridge):
        raise ValueError("bridge levels must be nonnegative integers")
    gaps = tuple(increment + bridge[phase] - bridge[phase + 1] for phase, increment in enumerate(increments))
    if any(gap < 0 for gap in gaps):
        raise ValueError("bridge violates the legal step inequalities")
    return gaps


def fixed_character_residue(profile: Profile, bridge: Sequence[int]) -> int:
    """Evaluate the common-height character modulo the projected modulus."""
    return (
        sum((1 << (profile.z - level)) * weight for level, weight in zip(bridge[:-1], profile.weights, strict=True))
        % profile.modulus
    )


def _integer_tuple(encoded: str, *, field_name: str) -> tuple[int, ...]:
    value = json.loads(encoded)
    if not isinstance(value, list) or any(type(item) is not int for item in value):
        raise ValueError(f"{field_name} must encode a JSON integer list")
    return tuple(value)


def parse_profile(raw: dict[str, str]) -> Profile:  # noqa: C901
    """Validate one source row selected as an exact-minimum-two residual."""
    missing = REQUIRED_FIELDS - set(raw)
    if missing:
        raise ValueError(f"input row is missing required fields: {sorted(missing)}")
    if raw["schema_version"] != SOURCE_SCHEMA_VERSION:
        raise ValueError(f"unexpected source schema {raw['schema_version']!r}")
    if raw["classification"] != "upper_filter_k2":
        raise ValueError("parse_profile requires an upper_filter_k2 source row")
    if raw["generator_minimum_status"] != "exact" or raw["exact_minimum_generators"] != "2":
        raise ArithmeticError("source k2 row does not declare an exact two-generator minimum")
    if raw["witness_generator_count"] != "2":
        raise ArithmeticError("source k2 row lacks its canonical two-generator witness")
    if _integer_tuple(raw["proper_cap_zero_depths"], field_name="proper_cap_zero_depths"):
        raise ArithmeticError("source k2 residual unexpectedly has a neutral proper cap")

    n, u, z = int(raw["n"]), int(raw["u"]), int(raw["z"])
    if n != u + z or not 0 < z < u or math.gcd(u, z) != 1:
        raise ValueError(f"row {(n, u, z)} is outside the coprime binary strip")
    denominator = int(raw["denominator"])
    if denominator != (1 << n) - 3**u or denominator <= 1:
        raise ArithmeticError("denominator failed exact reconstruction")
    modulus = int(raw["modulus"])
    if not 1 < modulus < denominator or denominator % modulus:
        raise ArithmeticError("modulus is not a proper divisor of the denominator")
    bridge = _integer_tuple(raw["bridge"], field_name="bridge")
    increments = lower_mechanical_increments(u, z)
    gaps = legal_gap_word(bridge, increments)
    height, area, descent_rank = int(raw["height"]), int(raw["ideal_area"]), int(raw["descent_rank"])
    if len(bridge) != u + 1 or height != max(bridge) or area != sum(bridge[:-1]):
        raise ArithmeticError("stored bridge dimension, height, or area failed reconstruction")
    if descent_rank != sum(gap > 0 for gap in gaps):
        raise ArithmeticError("stored descent rank failed reconstruction")
    ordinal = int(raw["input_ordinal"])
    if ordinal < 1:
        raise ValueError("input ordinal must be positive")
    profile = Profile(
        source_label=raw["source_label"],
        scope=raw["scope"],
        n=n,
        u=u,
        z=z,
        denominator=denominator,
        modulus=modulus,
        input_ordinal=ordinal,
        height=height,
        area=area,
        descent_rank=descent_rank,
        bridge=bridge,
        increments=increments,
        weights=mechanical_weights(u, z),
    )
    if fixed_character_residue(profile, bridge):
        raise ArithmeticError("source parent is not projected obstruction-zero")
    return profile


@cache
def _in_semigroup(value: int, u: int, z: int) -> bool:
    """Return whether ``value`` belongs to the numerical semigroup ``<u,z>``."""
    if value < 0:
        return False
    return any((value - coefficient * z) % u == 0 for coefficient in range(value // z + 1))


def _mask_residue(mask: int, cells: Sequence[Cell], modulus: int) -> int:
    return sum(cell.charge for index, cell in enumerate(cells) if mask & (1 << index)) % modulus


def build_cell_poset(profile: Profile) -> CellPoset:
    """Build the exact gap labels, principal cones, and lower relations."""
    cells = tuple(
        Cell(
            phase=phase,
            height=height,
            label=(phase * profile.z) % profile.u + profile.u * (height - 1),
            charge=(1 << (profile.z - height)) * profile.weights[phase] % profile.modulus,
        )
        for phase in range(1, profile.u)
        for height in range(1, profile.bridge[phase] + 1)
    )
    if len(cells) != profile.area or len({cell.label for cell in cells}) != len(cells):
        raise ArithmeticError("gap-poset cells failed area or label injectivity")
    upper: list[int] = []
    lower: list[int] = []
    for left, cell in enumerate(cells):
        upper_mask = 0
        lower_mask = 0
        for right, other in enumerate(cells):
            difference = other.label - cell.label
            if _in_semigroup(difference, profile.u, profile.z):
                upper_mask |= 1 << right
            if right != left and _in_semigroup(-difference, profile.u, profile.z):
                lower_mask |= 1 << right
        upper.append(upper_mask)
        lower.append(lower_mask)
    cone_residues = tuple(_mask_residue(mask, cells, profile.modulus) for mask in upper)
    return CellPoset(cells, tuple(upper), tuple(lower), cone_residues)


def filter_generator_indices(poset: CellPoset, mask: int) -> tuple[int, ...]:
    """Return the minimal antichain of an upper filter, validating closure."""
    if mask <= 0 or mask >> len(poset.cells):
        raise ValueError("filter mask is empty or references an absent cell")
    for index in range(len(poset.cells)):
        if mask & (1 << index) and poset.upper_masks[index] & ~mask:
            raise ArithmeticError("cell set is not an upper filter")
    return tuple(
        index for index in range(len(poset.cells)) if mask & (1 << index) and not (poset.lower_masks[index] & mask)
    )


def depth_vector(profile: Profile, poset: CellPoset, mask: int) -> tuple[int, ...]:
    """Return removed-cell counts by temporal column."""
    depths = [0] * len(profile.bridge)
    removed_heights: dict[int, set[int]] = defaultdict(set)
    for index, cell in enumerate(poset.cells):
        if mask & (1 << index):
            depths[cell.phase] += 1
            removed_heights[cell.phase].add(cell.height)
    for phase, removed in removed_heights.items():
        count = len(removed)
        if removed != set(range(profile.bridge[phase] - count + 1, profile.bridge[phase] + 1)):
            raise ArithmeticError("filter does not remove a column-top suffix")
    return tuple(depths)


def subprofile_from_depths(profile: Profile, depths: Sequence[int]) -> tuple[int, ...]:
    """Return and validate the bridge after a deletion-depth vector."""
    if len(depths) != len(profile.bridge):
        raise ValueError("deletion depth vector has the wrong clock length")
    child = tuple(parent - depth for parent, depth in zip(profile.bridge, depths, strict=True))
    if any(level < 0 for level in child):
        raise ArithmeticError("deletion depth exceeds its parent column")
    legal_gap_word(child, profile.increments)
    return child


def _interval_count(indicators: Sequence[bool]) -> int:
    return sum(value and (index == 0 or not indicators[index - 1]) for index, value in enumerate(indicators))


def support_intervals(depths: Sequence[int]) -> int:
    """Count linear temporal intervals supporting a positive depth."""
    return _interval_count(tuple(depth > 0 for depth in depths))


def max_slice_intervals(depths: Sequence[int]) -> int:
    """Return the maximum interval count among all positive depth slices."""
    maximum = max(depths)
    return max(_interval_count(tuple(depth >= level for depth in depths)) for level in range(1, maximum + 1))


def analyze_pair(profile: Profile, poset: CellPoset, x_index: int, y_index: int) -> PairGeometry | None:
    """Return exact geometry for a neutral incomparable pair, otherwise ``None``."""
    x_mask, y_mask = poset.upper_masks[x_index], poset.upper_masks[y_index]
    if x_mask & (1 << y_index) or y_mask & (1 << x_index):
        raise ValueError("pair generators must be incomparable")
    intersection = x_mask & y_mask
    intersection_residue = _mask_residue(intersection, poset.cells, profile.modulus)
    if (poset.cone_residues[x_index] + poset.cone_residues[y_index] - intersection_residue) % profile.modulus:
        return None
    union = x_mask | y_mask
    if filter_generator_indices(poset, union) != (x_index, y_index):
        raise ArithmeticError("incomparable roots failed to generate their union exactly")
    intersection_generators = filter_generator_indices(poset, intersection) if intersection else ()
    if len(intersection_generators) > 1:
        raise ArithmeticError("neutral k2 pair has a nonprincipal nonempty intersection")
    depths = depth_vector(profile, poset, union)
    child = subprofile_from_depths(profile, depths)
    if fixed_character_residue(profile, child):
        raise ArithmeticError("neutral filter did not preserve the projected-zero fiber")
    child_rank = sum(gap > 0 for gap in legal_gap_word(child, profile.increments))
    return PairGeometry(
        x_index=x_index,
        y_index=y_index,
        x_mask=x_mask,
        y_mask=y_mask,
        intersection_mask=intersection,
        union_mask=union,
        intersection_generators=intersection_generators,
        child_bridge=child,
        deletion_depths=depths,
        x_depths=depth_vector(profile, poset, x_mask),
        y_depths=depth_vector(profile, poset, y_mask),
        child_descent_rank=child_rank,
    )


def _pair_record(profile: Profile, poset: CellPoset, pair: PairGeometry, pair_ordinal: int) -> dict[str, object]:
    x, y = poset.cells[pair.x_index], poset.cells[pair.y_index]
    intersection_residue = _mask_residue(pair.intersection_mask, poset.cells, profile.modulus)
    join = poset.cells[pair.intersection_generators[0]] if pair.intersection_generators else None
    x_support = support_intervals(pair.x_depths)
    y_support = support_intervals(pair.y_depths)
    x_slices = max_slice_intervals(pair.x_depths)
    y_slices = max_slice_intervals(pair.y_depths)
    return {
        "schema_version": SCHEMA_VERSION,
        "n": profile.n,
        "u": profile.u,
        "z": profile.z,
        "denominator": profile.denominator,
        "modulus": profile.modulus,
        "input_ordinal": profile.input_ordinal,
        "pair_ordinal": pair_ordinal,
        "parent_height": profile.height,
        "parent_area": profile.area,
        "parent_descent_rank": profile.descent_rank,
        "x_phase": x.phase,
        "x_height": x.height,
        "x_label": x.label,
        "x_top_codistance": profile.bridge[x.phase] - x.height,
        "x_cone_size": pair.x_mask.bit_count(),
        "x_cone_residue": poset.cone_residues[pair.x_index],
        "x_depth_vector": json.dumps(pair.x_depths, separators=(",", ":")),
        "x_support_intervals": x_support,
        "x_max_slice_intervals": x_slices,
        "x_is_staircase_arc": int(x_support == x_slices == 1),
        "y_phase": y.phase,
        "y_height": y.height,
        "y_label": y.label,
        "y_top_codistance": profile.bridge[y.phase] - y.height,
        "y_cone_size": pair.y_mask.bit_count(),
        "y_cone_residue": poset.cone_residues[pair.y_index],
        "y_depth_vector": json.dumps(pair.y_depths, separators=(",", ":")),
        "y_support_intervals": y_support,
        "y_max_slice_intervals": y_slices,
        "y_is_staircase_arc": int(y_support == y_slices == 1),
        "intersection_topology": pair.topology,
        "intersection_size": pair.intersection_mask.bit_count(),
        "intersection_generator_count": len(pair.intersection_generators),
        "intersection_residue": intersection_residue,
        "join_phase": "" if join is None else join.phase,
        "join_height": "" if join is None else join.height,
        "join_label": "" if join is None else join.label,
        "cancellation_identity": "two_term" if join is None else "single_join_inclusion_exclusion",
        "union_size": pair.union_mask.bit_count(),
        "deletion_depth_vector": json.dumps(pair.deletion_depths, separators=(",", ":")),
        "maximum_deletion_depth": max(pair.deletion_depths),
        "deletion_support_intervals": support_intervals(pair.deletion_depths),
        "one_layer_pair": int(pair.one_layer),
        "same_root_height": int(x.height == y.height),
        "same_top_codistance": int(profile.bridge[x.phase] - x.height == profile.bridge[y.phase] - y.height),
        "child_bridge": json.dumps(pair.child_bridge, separators=(",", ":")),
        "child_area": sum(pair.child_bridge[:-1]),
        "child_descent_rank": pair.child_descent_rank,
        "descent_rank_change": pair.child_descent_rank - profile.descent_rank,
    }


def classify_profile_ladder(*, one_layer_pairs: int, disjoint_pairs: int, single_join_pairs: int) -> str:
    """Apply the preregistered factual profile hierarchy."""
    if one_layer_pairs:
        return "one_layer_pair"
    if disjoint_pairs:
        return "disjoint_thick_pair"
    if single_join_pairs:
        return "single_join_only"
    raise ArithmeticError("exact-minimum-two source profile has no neutral pair")


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        pairs=prefix.with_name(prefix.name + "_neutral_pairs.csv"),
        profiles=prefix.with_name(prefix.name + "_profiles.csv"),
        panels=prefix.with_name(prefix.name + "_panel_aggregates.csv"),
        representatives=prefix.with_name(prefix.name + "_representatives.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        failures=prefix.with_name(prefix.name + "_failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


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
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _write_text_atomic(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _durable_flush(handles: Sequence[object]) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def _summary(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# CTF exact two-generator filter geometry census

Status: {metadata["status"]}

- input: `{metadata["input_path"]}`
- verified source SHA-256: `{metadata["input_sha256"]}`
- source rows read: `{metadata["input_rows_read"]}`
- exact-minimum-two profiles completed: `{metadata["k2_profiles_completed"]}`
- incomparable pairs tested: `{metadata["candidate_pairs_tested"]}`
- neutral pairs written: `{metadata["neutral_pairs_written"]}`
- one-layer neutral pairs: `{metadata["one_layer_pairs"]}`
- disjoint neutral pairs: `{metadata["disjoint_pairs"]}`
- single-join neutral pairs: `{metadata["single_join_pairs"]}`
- one-layer-pair profiles: `{metadata["one_layer_pair_profiles"]}`
- disjoint-thick-pair profiles: `{metadata["disjoint_thick_pair_profiles"]}`
- single-join-only profiles: `{metadata["single_join_only_profiles"]}`
- non-staircase constituent cones: `{metadata["non_staircase_cones"]}`
- elapsed seconds: `{float(metadata["elapsed_seconds"]):.3f}`
- analyzer source: `{metadata["analyzer_path"]}`
- analyzer SHA-256: `{metadata["analyzer_sha256"]}`

## Durable artifacts

- every neutral pair: [`{paths.pairs.name}`]({paths.pairs.name})
- profile aggregates: [`{paths.profiles.name}`]({paths.profiles.name})
- panel aggregates: [`{paths.panels.name}`]({paths.panels.name})
- class representatives: [`{paths.representatives.name}`]({paths.representatives.name})
- checkpoint: [`{paths.checkpoint.name}`]({paths.checkpoint.name})
- events: [`{paths.events.name}`]({paths.events.name})
- failures: [`{paths.failures.name}`]({paths.failures.name})

## Detached execution

- session: `{metadata["session_name"]}`
- log: `{metadata["log_path"]}`
- status: `screen -ls | grep {metadata["session_name"]}`
- command: `{metadata["command"]}`

## Scope boundary

This is an exact finite census of two-generator filters on the pinned
schema-v4 **proper-quotient** residuals.  It does not test full-`D`
coordination, a positive integral response, CTF-R2, CTF-R3, or the canonical
budget.  The profile ladder is a factual classification, not a choice of
proof architecture.
"""


def _serialize_panels(panel_stats: dict[tuple[int, int, int], dict[str, int]]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for (n, u, modulus), stats in sorted(panel_stats.items()):
        rows.append(
            {
                "schema_version": SCHEMA_VERSION,
                "n": n,
                "u": u,
                "z": n - u,
                "denominator": (1 << n) - 3**u,
                "modulus": modulus,
                **{field: stats[field] for field in PANEL_FIELDS[6:]},
            }
        )
    return rows


def run_analyzer(  # noqa: C901, PLR0913
    *,
    input_path: Path,
    expected_sha256: str,
    expected_records: int,
    expected_k2_profiles: int,
    output_prefix: Path,
    checkpoint_every: int,
    candidate_batch: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the streaming exact two-generator geometry census."""
    if expected_records < 1 or expected_k2_profiles < 1:
        raise ValueError("expected record counts must be positive")
    if checkpoint_every < 1 or candidate_batch < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint, candidate, and progress intervals must be positive")
    actual_hash = _sha256(input_path)
    if actual_hash != expected_sha256:
        raise ValueError(f"SHA-256 mismatch: expected {expected_sha256}, found {actual_hash}")
    with input_path.open(newline="", encoding="utf-8") as handle:
        actual_records = sum(1 for _ in csv.DictReader(handle))
    if actual_records != expected_records:
        raise ValueError(f"expected {expected_records} input records, found {actual_records}")

    paths = _paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for path in paths.__dict__.values():
        if path.exists() or path.with_suffix(path.suffix + ".tmp").exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    analyzer_path = Path(__file__).resolve()
    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": actual_hash,
        "input_records_expected": expected_records,
        "k2_profiles_expected": expected_k2_profiles,
        "input_rows_read": 0,
        "k2_profiles_started": 0,
        "k2_profiles_completed": 0,
        "candidate_pairs_tested": 0,
        "neutral_pairs_written": 0,
        "one_layer_pairs": 0,
        "disjoint_pairs": 0,
        "single_join_pairs": 0,
        "one_layer_pair_profiles": 0,
        "disjoint_thick_pair_profiles": 0,
        "single_join_only_profiles": 0,
        "non_staircase_cones": 0,
        "current_profile": None,
        "current_candidate_pair": 0,
        "by_panel": {},
        "analyzer_path": str(analyzer_path),
        "analyzer_sha256": _sha256(analyzer_path),
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": started,
        "elapsed_seconds": 0.0,
    }
    panel_stats: dict[tuple[int, int, int], dict[str, int]] = {}
    representatives_seen: set[tuple[tuple[int, int, int], str]] = set()
    deferred = DeferredSignal()
    prior_handlers: dict[int, object] = {}

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        metadata["by_panel"] = {
            f"{n},{u},{modulus}": dict(sorted(stats.items())) for (n, u, modulus), stats in sorted(panel_stats.items())
        }
        _write_json_atomic(paths.checkpoint, metadata)
        _write_json_atomic(paths.metadata, metadata)
        _write_text_atomic(paths.summary, _summary(metadata, paths))

    for signum in (signal.SIGINT, signal.SIGTERM):
        prior_handlers[signum] = signal.getsignal(signum)
        signal.signal(signum, deferred.request)

    try:
        with (
            input_path.open(newline="", encoding="utf-8") as input_handle,
            paths.pairs.open("x", newline="", encoding="utf-8") as pair_handle,
            paths.profiles.open("x", newline="", encoding="utf-8") as profile_handle,
            paths.panels.open("x", newline="", encoding="utf-8") as panel_handle,
            paths.representatives.open("x", encoding="utf-8") as representative_handle,
            paths.events.open("x", encoding="utf-8") as event_handle,
            paths.failures.open("x", encoding="utf-8") as failure_handle,
        ):
            input_reader = csv.DictReader(input_handle)
            pair_writer = csv.DictWriter(pair_handle, fieldnames=PAIR_FIELDS)
            profile_writer = csv.DictWriter(profile_handle, fieldnames=PROFILE_FIELDS)
            panel_writer = csv.DictWriter(panel_handle, fieldnames=PANEL_FIELDS)
            pair_writer.writeheader()
            profile_writer.writeheader()
            panel_writer.writeheader()
            event_handle.write(json.dumps({"event": "started", "unix": time.time(), "command": command}) + "\n")
            _durable_flush(
                (pair_handle, profile_handle, panel_handle, representative_handle, event_handle, failure_handle)
            )
            checkpoint()
            last_progress = time.time()

            for raw in input_reader:
                metadata["input_rows_read"] = int(metadata["input_rows_read"]) + 1
                missing = REQUIRED_FIELDS - set(raw)
                if missing:
                    raise ValueError(f"input row is missing required fields: {sorted(missing)}")
                if raw["schema_version"] != SOURCE_SCHEMA_VERSION:
                    raise ValueError(f"unexpected source schema {raw['schema_version']!r}")
                if raw["classification"] != "upper_filter_k2":
                    continue
                profile = parse_profile(raw)
                metadata["k2_profiles_started"] = int(metadata["k2_profiles_started"]) + 1
                metadata["current_profile"] = {
                    "n": profile.n,
                    "u": profile.u,
                    "modulus": profile.modulus,
                    "input_ordinal": profile.input_ordinal,
                }
                poset = build_cell_poset(profile)
                if any(residue == 0 for residue in poset.cone_residues):
                    raise ArithmeticError("source exact minimum two is contradicted by a neutral principal filter")
                candidate_count = 0
                neutral_count = 0
                one_layer_count = 0
                disjoint_count = 0
                single_join_count = 0
                minimum_union_size: int | None = None
                maximum_union_size = 0
                profile_max_depth = 0
                pending_candidates = 0

                for x_index, y_index in combinations(range(len(poset.cells)), 2):
                    x_mask, y_mask = poset.upper_masks[x_index], poset.upper_masks[y_index]
                    if x_mask & (1 << y_index) or y_mask & (1 << x_index):
                        continue
                    candidate_count += 1
                    pending_candidates += 1
                    metadata["candidate_pairs_tested"] = int(metadata["candidate_pairs_tested"]) + 1
                    metadata["current_candidate_pair"] = candidate_count
                    pair = analyze_pair(profile, poset, x_index, y_index)
                    if pair is not None:
                        neutral_count += 1
                        metadata["neutral_pairs_written"] = int(metadata["neutral_pairs_written"]) + 1
                        record = _pair_record(profile, poset, pair, neutral_count)
                        pair_writer.writerow(record)
                        one_layer_count += int(pair.one_layer)
                        disjoint_count += int(pair.topology == "disjoint")
                        single_join_count += int(pair.topology == "single_join")
                        metadata["one_layer_pairs"] = int(metadata["one_layer_pairs"]) + int(pair.one_layer)
                        metadata["disjoint_pairs"] = int(metadata["disjoint_pairs"]) + int(pair.topology == "disjoint")
                        metadata["single_join_pairs"] = int(metadata["single_join_pairs"]) + int(
                            pair.topology == "single_join"
                        )
                        non_staircase = 2 - int(record["x_is_staircase_arc"]) - int(record["y_is_staircase_arc"])
                        metadata["non_staircase_cones"] = int(metadata["non_staircase_cones"]) + non_staircase
                        union_size = pair.union_mask.bit_count()
                        minimum_union_size = (
                            union_size if minimum_union_size is None else min(minimum_union_size, union_size)
                        )
                        maximum_union_size = max(maximum_union_size, union_size)
                        profile_max_depth = max(profile_max_depth, max(pair.deletion_depths))
                        representative_key = (profile.panel, "one_layer" if pair.one_layer else pair.topology)
                        if representative_key not in representatives_seen:
                            representatives_seen.add(representative_key)
                            representative_handle.write(
                                json.dumps(record, separators=(",", ":"), sort_keys=True) + "\n"
                            )

                    now = time.time()
                    if pending_candidates >= candidate_batch or now - last_progress >= progress_seconds:
                        _durable_flush((pair_handle, representative_handle))
                        checkpoint()
                        if now - last_progress >= progress_seconds:
                            print(
                                f"[k2-geometry] profiles={metadata['k2_profiles_completed']} "
                                f"current={profile.panel}/{profile.input_ordinal} candidates="
                                f"{metadata['candidate_pairs_tested']} neutral={metadata['neutral_pairs_written']} "
                                f"elapsed={now - started:.1f}s",
                                flush=True,
                            )
                            last_progress = now
                        pending_candidates = 0
                        if deferred.signal_name is not None:
                            raise AnalyzerInterrupted(f"received {deferred.signal_name}")

                if neutral_count == 0 or minimum_union_size is None:
                    raise ArithmeticError("exact-minimum-two profile has no neutral incomparable pair")
                if raw.get("bounded_candidates_by_k"):
                    stored_candidates = json.loads(raw["bounded_candidates_by_k"])
                    if int(stored_candidates.get("2", -1)) != candidate_count:
                        raise ArithmeticError("source k2 candidate count failed exact reconstruction")
                ladder = classify_profile_ladder(
                    one_layer_pairs=one_layer_count,
                    disjoint_pairs=disjoint_count,
                    single_join_pairs=single_join_count,
                )
                profile_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "source_label": profile.source_label,
                        "scope": profile.scope,
                        "n": profile.n,
                        "u": profile.u,
                        "z": profile.z,
                        "denominator": profile.denominator,
                        "modulus": profile.modulus,
                        "input_ordinal": profile.input_ordinal,
                        "height": profile.height,
                        "ideal_area": profile.area,
                        "descent_rank": profile.descent_rank,
                        "bridge": json.dumps(profile.bridge, separators=(",", ":")),
                        "candidate_pair_count": candidate_count,
                        "neutral_pair_count": neutral_count,
                        "one_layer_pair_count": one_layer_count,
                        "disjoint_pair_count": disjoint_count,
                        "single_join_pair_count": single_join_count,
                        "minimum_union_size": minimum_union_size,
                        "maximum_union_size": maximum_union_size,
                        "maximum_deletion_depth": profile_max_depth,
                        "profile_ladder": ladder,
                    }
                )
                completed = int(metadata["k2_profiles_completed"]) + 1
                metadata["k2_profiles_completed"] = completed
                metadata[f"{ladder}_profiles"] = int(metadata[f"{ladder}_profiles"]) + 1
                stats = panel_stats.setdefault(
                    profile.panel,
                    {
                        "profiles": 0,
                        "candidate_pairs": 0,
                        "neutral_pairs": 0,
                        "one_layer_pairs": 0,
                        "disjoint_pairs": 0,
                        "single_join_pairs": 0,
                        "one_layer_pair_profiles": 0,
                        "disjoint_thick_pair_profiles": 0,
                        "single_join_only_profiles": 0,
                        "minimum_neutral_pairs_per_profile": neutral_count,
                        "maximum_neutral_pairs_per_profile": neutral_count,
                        "maximum_deletion_depth": profile_max_depth,
                    },
                )
                stats["profiles"] += 1
                stats["candidate_pairs"] += candidate_count
                stats["neutral_pairs"] += neutral_count
                stats["one_layer_pairs"] += one_layer_count
                stats["disjoint_pairs"] += disjoint_count
                stats["single_join_pairs"] += single_join_count
                stats[f"{ladder}_profiles"] += 1
                stats["minimum_neutral_pairs_per_profile"] = min(
                    stats["minimum_neutral_pairs_per_profile"], neutral_count
                )
                stats["maximum_neutral_pairs_per_profile"] = max(
                    stats["maximum_neutral_pairs_per_profile"], neutral_count
                )
                stats["maximum_deletion_depth"] = max(stats["maximum_deletion_depth"], profile_max_depth)
                metadata["current_profile"] = None
                metadata["current_candidate_pair"] = 0

                now = time.time()
                if completed % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                    _durable_flush((pair_handle, profile_handle, representative_handle))
                    checkpoint()
                    print(
                        f"[k2-profiles] completed={completed} candidates={metadata['candidate_pairs_tested']} "
                        f"neutral={metadata['neutral_pairs_written']} one_layer="
                        f"{metadata['one_layer_pair_profiles']} disjoint_thick="
                        f"{metadata['disjoint_thick_pair_profiles']} single_join="
                        f"{metadata['single_join_only_profiles']} elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_progress = now
                if deferred.signal_name is not None:
                    _durable_flush((pair_handle, profile_handle, representative_handle))
                    checkpoint()
                    raise AnalyzerInterrupted(f"received {deferred.signal_name}")

            if int(metadata["input_rows_read"]) != expected_records:
                raise ArithmeticError("input row count changed during execution")
            if int(metadata["k2_profiles_completed"]) != expected_k2_profiles:
                raise ArithmeticError(
                    f"expected {expected_k2_profiles} k2 profiles, completed {metadata['k2_profiles_completed']}"
                )
            if int(metadata["non_staircase_cones"]):
                raise ArithmeticError("a neutral pair contained a non-staircase principal cone")
            for row in _serialize_panels(panel_stats):
                panel_writer.writerow(row)
            _durable_flush((pair_handle, profile_handle, panel_handle, representative_handle))
            metadata["status"] = "complete"
            checkpoint()
            event_handle.write(
                json.dumps(
                    {
                        "event": "complete",
                        "unix": time.time(),
                        "profiles": metadata["k2_profiles_completed"],
                        "neutral_pairs": metadata["neutral_pairs_written"],
                    },
                    sort_keys=True,
                )
                + "\n"
            )
            _durable_flush((event_handle,))
    except BaseException as error:
        metadata["status"] = "interrupted / partial" if isinstance(error, AnalyzerInterrupted) else "failed / partial"
        metadata["error_type"] = type(error).__name__
        metadata["error"] = str(error)
        metadata["elapsed_seconds"] = time.time() - started
        if paths.failures.exists():
            with paths.failures.open("a", encoding="utf-8") as handle:
                handle.write(
                    json.dumps(
                        {
                            "unix": time.time(),
                            "error_type": type(error).__name__,
                            "error": str(error),
                            "current_profile": metadata.get("current_profile"),
                            "current_candidate_pair": metadata.get("current_candidate_pair"),
                        },
                        sort_keys=True,
                    )
                    + "\n"
                )
                handle.flush()
                os.fsync(handle.fileno())
        if paths.events.exists():
            with paths.events.open("a", encoding="utf-8") as handle:
                handle.write(
                    json.dumps(
                        {
                            "event": "interrupted" if isinstance(error, AnalyzerInterrupted) else "failed",
                            "unix": time.time(),
                            "error_type": type(error).__name__,
                            "error": str(error),
                        },
                        sort_keys=True,
                    )
                    + "\n"
                )
                handle.flush()
                os.fsync(handle.fileno())
        if paths.checkpoint.exists():
            checkpoint()
        raise
    finally:
        for signum, handler in prior_handlers.items():
            signal.signal(signum, handler)
    return metadata


def build_parser() -> argparse.ArgumentParser:
    """Build the detached-run CLI."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=PINNED_INPUT)
    parser.add_argument("--expected-sha256", default=PINNED_SHA256)
    parser.add_argument("--expected-records", type=int, default=PINNED_RECORDS)
    parser.add_argument("--expected-k2-profiles", type=int, default=EXPECTED_K2_PROFILES)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_k2_filter_geometry_20260801"),
    )
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--candidate-batch", type=int, default=2048)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", default="ctf_k2_filter_geometry_20260801")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_k2_filter_geometry_20260801.log"),
    )
    parser.add_argument("--command", default="")
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = build_parser().parse_args(argv)
    command = args.command or " ".join([Path(sys.argv[0]).as_posix(), *sys.argv[1:]])
    run_analyzer(
        input_path=args.input,
        expected_sha256=args.expected_sha256,
        expected_records=args.expected_records,
        expected_k2_profiles=args.expected_k2_profiles,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        candidate_batch=args.candidate_batch,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
