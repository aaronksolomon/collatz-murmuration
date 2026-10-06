#!/usr/bin/env python3
"""Classify neutral CTF deletions from cap ribbons through bounded filters.

The default run is pinned to the two frozen CTF-E16 projected-zero tables and
the companion inclusion-minimal table.  It is deliberately a proper-quotient
control: no output from this analyzer is a full-modulus obstruction witness.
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
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Sequence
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
from tools.probe_ctf_cap_towers import cap_residues  # noqa: E402

SCHEMA_VERSION = "ctf-neutral-filter-hierarchy-v4"
SOURCE_SCHEMA_VERSION = "ctf-conditioned-incidence-e1-v1"
MAX_GENERATOR_BOUND = 6


@dataclass(frozen=True)
class InputPin:
    """One immutable input declaration."""

    label: str
    path: Path
    sha256: str
    records: int


PRIMARY_PIN = InputPin(
    label="primary",
    path=Path("working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_projected_zero_profiles.csv"),
    sha256="fec0cae837e98957ec39996a63ca2b31bb99d23dc5770963fb1f25d57fdbd22c",
    records=74_943,
)
LADDER_PIN = InputPin(
    label="row_27_ladder",
    path=Path("working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_row_27_ladder_profiles.csv"),
    sha256="1cfb135fe3a2ea3fcba44ad4bc1ad587117d3ee68b1e35401b69ffe5d5150be6",
    records=66_480,
)
MINIMAL_PIN = InputPin(
    label="minimal_atoms",
    path=Path("working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_minimal_qzero_profiles.csv"),
    sha256="92d5ee72194193853d3f81c8aea9cf6d0aa81c8278d9539a52d9643188f1fff7",
    records=277,
)
EXPECTED_UNIQUE_PROFILES = 75_793

REQUIRED_FIELDS = {
    "schema_version",
    "scope",
    "n",
    "u",
    "z",
    "denominator",
    "modulus",
    "complementary_modulus",
    "input_ordinal",
    "height",
    "bridge",
    "native_full_residue",
    "fixed_residue",
    "proper_cap_count",
    "proper_raw_cap_residues",
    "proper_normalized_cap_residues",
    "proper_raw_zero_depths",
    "projected_c1_holds",
    "q_cap_primitive_counterexample",
}

RECORD_FIELDS = (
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
    "flat_one_defects",
    "strict_drop_roots",
    "superlevel_component_counts",
    "maximum_superlevel_components",
    "bridge",
    "proper_cap_zero_depths",
    "classification",
    "minimal_projected_atom",
    "arbitrary_neutral_filter_exists",
    "generator_minimum_status",
    "exact_minimum_generators",
    "minimum_generators_lower_bound",
    "witness_generators_upper_bound",
    "witness_kind",
    "witness_subprofile",
    "witness_removed_cells",
    "witness_generator_count",
    "witness_generator_cells",
    "cap_witness_depth",
    "cap_witness_superlevel",
    "component_witness_superlevel",
    "component_witness_indices",
    "component_witness_total_components",
    "bounded_candidates_by_k",
)

AGGREGATE_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "modulus",
    "classification",
    "profiles",
    "minimum_ideal_area",
    "maximum_ideal_area",
    "minimum_height",
    "maximum_height",
    "minimum_descent_rank",
    "maximum_descent_rank",
    "minimum_flat_one_defects",
    "maximum_flat_one_defects",
    "minimum_strict_drop_roots",
    "maximum_strict_drop_roots",
    "maximum_superlevel_components",
    "minimum_witness_generators",
    "maximum_witness_generators",
    "bounded_candidates_tested",
)


@dataclass(frozen=True)
class Profile:
    """One independently checked projected-zero profile."""

    source_label: str
    scope: str
    input_ordinal: int
    n: int
    u: int
    z: int
    denominator: int
    modulus: int
    complement: int
    height: int
    bridge: tuple[int, ...]
    increments: tuple[int, ...]
    weights: tuple[int, ...]
    cap_zero_depths: tuple[int, ...]

    @property
    def panel(self) -> tuple[int, int, int]:
        return self.n, self.u, self.modulus

    @property
    def key(self) -> tuple[int, int, int, tuple[int, ...]]:
        return self.n, self.u, self.modulus, self.bridge

    @property
    def area(self) -> int:
        return sum(self.bridge[:-1])

    @property
    def gaps(self) -> tuple[int, ...]:
        """Return the exact legal gap word."""
        return legal_gap_word(self.bridge, self.increments)

    @property
    def descent_rank(self) -> int:
        """Return the SDP-R18a semimodule generator number."""
        return sum(gap > 0 for gap in self.gaps)

    @property
    def flat_one_defects(self) -> int:
        """Count unused one-edges on which the profile stays flat."""
        return sum(
            increment == 1 and self.bridge[phase + 1] == self.bridge[phase]
            for phase, increment in enumerate(self.increments)
        )

    @property
    def strict_drop_roots(self) -> int:
        """Count temporal edges on which the profile strictly drops."""
        return sum(self.bridge[phase + 1] < self.bridge[phase] for phase in range(self.u))

    @property
    def superlevel_component_counts(self) -> tuple[int, ...]:
        """Count cyclic temporal components at every positive superlevel."""
        return tuple(
            sum(self.bridge[phase] < height <= self.bridge[phase + 1] for phase in range(self.u))
            for height in range(1, self.height + 1)
        )


@dataclass(frozen=True)
class Cell:
    """One CTF-R13/SDP-R18 gap-poset cell."""

    phase: int
    height: int
    label: int
    deletion_charge: int


@dataclass(frozen=True)
class CellPoset:
    """Bitset representation of the cells in one profile ideal."""

    cells: tuple[Cell, ...]
    upper_masks: tuple[int, ...]
    lower_masks: tuple[int, ...]
    index_by_coordinate: dict[tuple[int, int], int]


@dataclass(frozen=True)
class FilterWitness:
    """One neutral strict upper-filter deletion."""

    kind: str
    mask: int
    generator_indices: tuple[int, ...]
    subprofile: tuple[int, ...]
    residue: int
    cap_depth: int | None = None
    cap_superlevel: int | None = None
    component_indices: tuple[int, ...] = ()
    component_total: int | None = None

    @property
    def removed_cells(self) -> int:
        return self.mask.bit_count()

    @property
    def generator_count(self) -> int:
        return len(self.generator_indices)


@dataclass(frozen=True)
class HierarchyAnalysis:
    """The exact hierarchical classification of one profile."""

    classification: str
    is_atom: bool
    arbitrary_exists: bool
    minimum_status: str
    exact_minimum: int | None
    lower_bound: int | None
    witness_upper_bound: int | None
    witness: FilterWitness | None
    bounded_candidates: dict[int, int]


@dataclass(frozen=True)
class OutputPaths:
    """All exclusive output paths derived from one prefix."""

    records: Path
    aggregates: Path
    witnesses: Path
    events: Path
    failures: Path
    checkpoint: Path
    metadata: Path
    summary: Path


@dataclass
class DeferredSignal:
    """Remember the first signal until the active profile is durable."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class AnalyzerInterrupted(InterruptedError):
    """Raised after a requested signal reaches a durable profile boundary."""


def lower_mechanical_increments(u: int, z: int) -> tuple[int, ...]:
    """Return the canonical lower-mechanical word of slope ``z/u``."""
    if not 0 < z < u:
        raise ValueError("mechanical increments require 0 < z < u")
    return tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))


def legal_gap_word(bridge: Sequence[int], increments: Sequence[int]) -> tuple[int, ...]:
    """Validate a bridge and return its exact gap word."""
    if len(bridge) != len(increments) + 1 or bridge[0] or bridge[-1]:
        raise ValueError("bridge must have zero endpoints and the declared clock length")
    if any(type(level) is not int or level < 0 for level in bridge):
        raise ValueError("bridge levels must be nonnegative integers")
    gaps = tuple(increment + bridge[phase] - bridge[phase + 1] for phase, increment in enumerate(increments))
    if any(gap < 0 for gap in gaps):
        raise ValueError("bridge violates a legal step inequality")
    return gaps


def fixed_character_residue(
    bridge: Sequence[int],
    *,
    z: int,
    weights: Sequence[int],
    modulus: int,
) -> int:
    """Evaluate the common-height character modulo ``modulus``."""
    return sum((1 << (z - level)) * weight for level, weight in zip(bridge[:-1], weights, strict=True)) % modulus


def _integer_tuple(encoded: str, *, field_name: str) -> tuple[int, ...]:
    value = json.loads(encoded)
    if not isinstance(value, list) or any(type(item) is not int for item in value):
        raise ValueError(f"{field_name} must encode a JSON integer list")
    return tuple(value)


def _binary_flag(value: str, *, field_name: str) -> bool:
    if value not in {"0", "1"}:
        raise ValueError(f"{field_name} must be 0 or 1")
    return value == "1"


def _raw_collision_pairs(values: Sequence[int], modulus: int) -> tuple[tuple[int, int, int], ...]:
    return tuple(
        (left, right, values[left] % modulus)
        for left, right in combinations(range(len(values)), 2)
        if values[left] % modulus == values[right] % modulus
    )


def parse_profile(raw: dict[str, str], *, source_label: str) -> Profile:  # noqa: C901
    """Independently validate one frozen projected-zero record."""
    missing = REQUIRED_FIELDS - set(raw)
    if missing:
        raise ValueError(f"input record is missing required fields: {sorted(missing)}")
    if raw["schema_version"] != SOURCE_SCHEMA_VERSION:
        raise ValueError(f"unexpected source schema {raw['schema_version']!r}")
    n, u, z = int(raw["n"]), int(raw["u"]), int(raw["z"])
    if not (0 < z < u) or n != u + z or math.gcd(u, z) != 1:
        raise ValueError(f"row {(n, u, z)} is outside the coprime binary strip")
    denominator = int(raw["denominator"])
    if denominator != (1 << n) - 3**u or denominator <= 1:
        raise ArithmeticError("denominator failed exact reconstruction")
    modulus, complement = int(raw["modulus"]), int(raw["complementary_modulus"])
    if not 1 < modulus < denominator or modulus * complement != denominator:
        raise ArithmeticError("modulus is not a proper divisor of the denominator")

    bridge = _integer_tuple(raw["bridge"], field_name="bridge")
    increments = lower_mechanical_increments(u, z)
    gaps = legal_gap_word(bridge, increments)
    if sum(gaps) != z:
        raise ArithmeticError("gap budget failed exact reconstruction")
    height = int(raw["height"])
    if len(bridge) != u + 1 or height <= 0 or height != max(bridge) or height > z:
        raise ValueError("bridge height or dimension is invalid")
    weights = mechanical_weights(u, z)
    native_caps = cap_residues(bridge, weights=weights, denominator=denominator)
    if int(raw["native_full_residue"]) != native_caps[-1]:
        raise ArithmeticError("native full residue failed exact reconstruction")
    fixed = fixed_character_residue(bridge, z=z, weights=weights, modulus=denominator)
    if int(raw["fixed_residue"]) != fixed or fixed % modulus:
        raise ArithmeticError("fixed projected-zero residue failed exact reconstruction")
    if fixed != (1 << (z - height)) * native_caps[-1] % denominator:
        raise ArithmeticError("native/fixed height normalization failed")

    proper_caps = native_caps[:-1]
    projected_caps = tuple(value % modulus for value in proper_caps)
    normalized_caps = tuple(value * pow(2, -depth, modulus) % modulus for depth, value in enumerate(proper_caps))
    zero_depths = tuple(depth for depth, value in enumerate(projected_caps) if value == 0)
    if int(raw["proper_cap_count"]) != len(proper_caps):
        raise ArithmeticError("proper cap count failed exact reconstruction")
    if _integer_tuple(raw["proper_raw_cap_residues"], field_name="proper_raw_cap_residues") != projected_caps:
        raise ArithmeticError("projected raw cap path failed exact reconstruction")
    if (
        _integer_tuple(raw["proper_normalized_cap_residues"], field_name="proper_normalized_cap_residues")
        != normalized_caps
    ):
        raise ArithmeticError("normalized cap path failed exact reconstruction")
    if _integer_tuple(raw["proper_raw_zero_depths"], field_name="proper_raw_zero_depths") != zero_depths:
        raise ArithmeticError("proper cap-zero depths failed exact reconstruction")
    if _binary_flag(raw["projected_c1_holds"], field_name="projected_c1_holds") != bool(zero_depths):
        raise ArithmeticError("projected CTF-C1 flag failed exact reconstruction")
    if _binary_flag(raw["q_cap_primitive_counterexample"], field_name="q_cap_primitive_counterexample") != (
        not zero_depths
    ):
        raise ArithmeticError("cap-primitivity flag failed exact reconstruction")

    ordinal = int(raw["input_ordinal"])
    if ordinal < 1:
        raise ValueError("input ordinal must be positive")
    profile = Profile(
        source_label=source_label,
        scope=raw["scope"],
        input_ordinal=ordinal,
        n=n,
        u=u,
        z=z,
        denominator=denominator,
        modulus=modulus,
        complement=complement,
        height=height,
        bridge=bridge,
        increments=increments,
        weights=weights,
        cap_zero_depths=zero_depths,
    )
    if profile.descent_rank != profile.flat_one_defects + profile.strict_drop_roots:
        raise ArithmeticError("descent-rank edge decomposition failed")
    if not profile.superlevel_component_counts or any(count < 1 for count in profile.superlevel_component_counts):
        raise ArithmeticError("positive superlevel has no temporal component")
    return profile


@cache
def _in_semigroup(value: int, u: int, z: int) -> bool:
    """Return whether ``value`` belongs to ``<u,z>``."""
    if value < 0:
        return False
    return any((value - b * z) % u == 0 for b in range(value // z + 1))


def build_cell_poset(profile: Profile) -> CellPoset:
    """Build exact SDP-R18 labels and bitset order relations for ``I(L)``."""
    cells = tuple(
        Cell(
            phase=phase,
            height=height,
            label=(phase * profile.z) % profile.u + profile.u * (height - 1),
            deletion_charge=(1 << (profile.z - height)) * profile.weights[phase] % profile.modulus,
        )
        for phase in range(1, profile.u)
        for height in range(1, profile.bridge[phase] + 1)
    )
    if len(cells) != profile.area or len({cell.label for cell in cells}) != len(cells):
        raise ArithmeticError("cell labels failed the gap-poset injection")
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
    return CellPoset(
        cells=cells,
        upper_masks=tuple(upper),
        lower_masks=tuple(lower),
        index_by_coordinate={(cell.phase, cell.height): index for index, cell in enumerate(cells)},
    )


def filter_generator_indices(poset: CellPoset, mask: int) -> tuple[int, ...]:
    """Return the unique minimal antichain generating an upper filter."""
    if mask <= 0:
        raise ValueError("a filter mask must be nonempty")
    full_mask = (1 << len(poset.cells)) - 1
    if mask & ~full_mask:
        raise ValueError("filter mask references a cell outside the ideal")
    for index in range(len(poset.cells)):
        if mask & (1 << index) and poset.upper_masks[index] & ~mask:
            raise ValueError("cell set is not an upper filter")
    return tuple(
        index for index in range(len(poset.cells)) if mask & (1 << index) and not (poset.lower_masks[index] & mask)
    )


def subprofile_from_filter(profile: Profile, poset: CellPoset, mask: int) -> tuple[int, ...]:
    """Delete an upper filter and return the resulting legal bridge."""
    filter_generator_indices(poset, mask)
    removed_by_phase: dict[int, set[int]] = defaultdict(set)
    for index, cell in enumerate(poset.cells):
        if mask & (1 << index):
            removed_by_phase[cell.phase].add(cell.height)
    result = list(profile.bridge)
    for phase, removed in removed_by_phase.items():
        count = len(removed)
        expected = set(range(profile.bridge[phase] - count + 1, profile.bridge[phase] + 1))
        if removed != expected:
            raise ArithmeticError("upper filter did not remove a column-top suffix")
        result[phase] -= count
    legal_gap_word(result, profile.increments)
    return tuple(result)


def filter_mask_between(profile: Profile, subprofile: Sequence[int], poset: CellPoset) -> int:
    """Return ``I(profile) - I(subprofile)`` as a validated upper-filter mask."""
    if len(subprofile) != len(profile.bridge) or any(
        type(level) is not int or not 0 <= level <= parent
        for level, parent in zip(subprofile, profile.bridge, strict=True)
    ):
        raise ValueError("declared subprofile is not coordinatewise below the parent")
    legal_gap_word(subprofile, profile.increments)
    mask = 0
    for index, cell in enumerate(poset.cells):
        if cell.height > subprofile[cell.phase]:
            mask |= 1 << index
    if not mask:
        raise ValueError("strict deletion requires a nonempty filter")
    filter_generator_indices(poset, mask)
    return mask


def filter_residue(profile: Profile, poset: CellPoset, mask: int) -> int:
    """Return the common-height deletion charge modulo the panel modulus."""
    return sum(cell.deletion_charge for index, cell in enumerate(poset.cells) if mask & (1 << index)) % profile.modulus


def _mask_residue_evaluator(profile: Profile, poset: CellPoset) -> Callable[[int], int]:
    """Build byte tables for repeated exact filter-residue queries."""
    tables: list[tuple[int, ...]] = []
    for start in range(0, len(poset.cells), 8):
        charges = tuple(cell.deletion_charge for cell in poset.cells[start : start + 8])
        table = [0] * 256
        for byte in range(1, 256):
            low = byte & -byte
            index = low.bit_length() - 1
            table[byte] = (table[byte ^ low] + (charges[index] if index < len(charges) else 0)) % profile.modulus
        tables.append(tuple(table))

    def evaluate(mask: int) -> int:
        residue = 0
        for table in tables:
            residue += table[mask & 0xFF]
            mask >>= 8
        if mask:
            raise ValueError("filter mask references a cell outside the ideal")
        return residue % profile.modulus

    return evaluate


def _witness_from_mask(
    profile: Profile,
    poset: CellPoset,
    mask: int,
    *,
    kind: str,
    cap_depth: int | None = None,
    cap_superlevel: int | None = None,
    component_indices: tuple[int, ...] = (),
    component_total: int | None = None,
) -> FilterWitness:
    generators = filter_generator_indices(poset, mask)
    subprofile = subprofile_from_filter(profile, poset, mask)
    residue = filter_residue(profile, poset, mask)
    if residue or fixed_character_residue(
        subprofile,
        z=profile.z,
        weights=profile.weights,
        modulus=profile.modulus,
    ):
        raise ArithmeticError("declared neutral filter did not preserve the projected-zero fiber")
    return FilterWitness(
        kind=kind,
        mask=mask,
        generator_indices=generators,
        subprofile=subprofile,
        residue=residue,
        cap_depth=cap_depth,
        cap_superlevel=cap_superlevel,
        component_indices=component_indices,
        component_total=component_total,
    )


def cap_witnesses(profile: Profile, poset: CellPoset) -> tuple[FilterWitness, ...]:
    """Reconstruct every neutral CTF-R13b single-superlevel ribbon."""
    witnesses: list[FilterWitness] = []
    for depth in profile.cap_zero_depths:
        superlevel = profile.height - depth
        mask = 0
        for phase in range(1, profile.u):
            if profile.bridge[phase] >= superlevel:
                index = poset.index_by_coordinate[(phase, profile.bridge[phase])]
                mask |= 1 << index
        witnesses.append(
            _witness_from_mask(
                profile,
                poset,
                mask,
                kind="cap_ribbon",
                cap_depth=depth,
                cap_superlevel=superlevel,
            )
        )
    return tuple(witnesses)


def superlevel_components(profile: Profile, height: int) -> tuple[tuple[int, ...], ...]:
    """Return the cyclic components of ``{phase: L_phase >= height}``."""
    if not 1 <= height <= profile.height:
        raise ValueError("superlevel height lies outside the positive profile range")
    components: list[list[int]] = []
    active: list[int] = []
    for phase in range(profile.u):
        if profile.bridge[phase] >= height:
            active.append(phase)
        elif active:
            components.append(active)
            active = []
    if active:
        components.append(active)
    if not components or any(0 in component for component in components):
        raise ArithmeticError("endpoint-displayed positive superlevel decomposition failed")
    return tuple(tuple(component) for component in components)


def component_union_witnesses(profile: Profile, poset: CellPoset) -> tuple[FilterWitness, ...]:
    """Return neutral proper unions of CTF-R15 superlevel components."""
    witnesses: list[FilterWitness] = []
    for height in range(1, profile.height + 1):
        components = superlevel_components(profile, height)
        for selected_count in range(1, len(components)):
            for selected in combinations(range(len(components)), selected_count):
                mask = 0
                for component_index in selected:
                    for phase in components[component_index]:
                        index = poset.index_by_coordinate[(phase, profile.bridge[phase])]
                        mask |= 1 << index
                if filter_residue(profile, poset, mask):
                    continue
                witnesses.append(
                    _witness_from_mask(
                        profile,
                        poset,
                        mask,
                        kind="component_union",
                        cap_superlevel=height,
                        component_indices=selected,
                        component_total=len(components),
                    )
                )
    return tuple(witnesses)


def search_bounded_neutral_filters(  # noqa: C901
    profile: Profile,
    poset: CellPoset,
    *,
    max_generators: int,
    progress_batch: int = 2048,
    on_progress: Callable[[int, int], None] | None = None,
) -> tuple[FilterWitness | None, dict[int, int]]:
    """Search all upper filters in increasing minimal-generator count.

    If a witness is returned, its generator count is the exact minimum among
    all strict neutral upper filters.  If none is returned, the search proves
    only the lower bound ``minimum > max_generators``.
    """
    if not 1 <= max_generators <= MAX_GENERATOR_BOUND:
        raise ValueError(f"max_generators must lie in [1,{MAX_GENERATOR_BOUND}]")
    tested: dict[int, int] = {}
    cell_count = len(poset.cells)
    mask_residue = _mask_residue_evaluator(profile, poset)
    for generator_count in range(1, min(max_generators, cell_count) + 1):
        candidates = 0
        pending = 0
        best: FilterWitness | None = None
        for indices in combinations(range(cell_count), generator_count):
            if any(
                poset.upper_masks[left] & (1 << right) or poset.upper_masks[right] & (1 << left)
                for left, right in combinations(indices, 2)
            ):
                continue
            mask = 0
            for index in indices:
                mask |= poset.upper_masks[index]
            candidates += 1
            pending += 1
            if mask_residue(mask) == 0:
                witness = _witness_from_mask(profile, poset, mask, kind=f"upper_filter_k{generator_count}")
                if tuple(witness.generator_indices) != indices:
                    raise ArithmeticError("antichain did not reconstruct the filter's minimal generators")
                key = (
                    witness.removed_cells,
                    tuple(poset.cells[index].label for index in witness.generator_indices),
                    witness.subprofile,
                )
                if best is None:
                    best = witness
                else:
                    best_key = (
                        best.removed_cells,
                        tuple(poset.cells[index].label for index in best.generator_indices),
                        best.subprofile,
                    )
                    if key < best_key:
                        best = witness
            if pending >= progress_batch and on_progress is not None:
                on_progress(generator_count, pending)
                pending = 0
        if pending and on_progress is not None:
            on_progress(generator_count, pending)
        tested[generator_count] = candidates
        if best is not None:
            return best, tested
    return None, tested


def _coordinatewise_below(left: Sequence[int], right: Sequence[int]) -> bool:
    return all(a <= b for a, b in zip(left, right, strict=True))


def atom_filter_witness(
    profile: Profile,
    poset: CellPoset,
    atoms: Sequence[tuple[int, ...]],
) -> FilterWitness | None:
    """Return the best contained strict minimal-atom witness, if one exists."""
    best: FilterWitness | None = None
    for atom in atoms:
        if atom == profile.bridge or not _coordinatewise_below(atom, profile.bridge):
            continue
        mask = filter_mask_between(profile, atom, poset)
        witness = _witness_from_mask(profile, poset, mask, kind="contained_minimal_atom")
        key = (witness.generator_count, witness.removed_cells, witness.subprofile)
        if best is None or key < (best.generator_count, best.removed_cells, best.subprofile):
            best = witness
    return best


def classify_profile(
    profile: Profile,
    *,
    atoms: Sequence[tuple[int, ...]],
    max_generators: int,
    poset: CellPoset | None = None,
    include_component_unions: bool = True,
    on_progress: Callable[[int, int], None] | None = None,
) -> HierarchyAnalysis:
    """Classify one zero profile in the preregistered deletion hierarchy."""
    contained = tuple(atom for atom in atoms if _coordinatewise_below(atom, profile.bridge))
    if not contained:
        raise ArithmeticError("projected-zero profile contains no declared minimal atom")
    is_atom = profile.bridge in atoms
    if is_atom and any(atom != profile.bridge for atom in contained):
        raise ArithmeticError("declared minimal atom contains another declared atom")
    poset = poset or build_cell_poset(profile)
    caps = cap_witnesses(profile, poset)
    if caps:
        witness = min(
            caps,
            key=lambda item: (
                item.removed_cells,
                item.generator_count,
                item.cap_depth if item.cap_depth is not None else -1,
            ),
        )
        return HierarchyAnalysis(
            classification="cap_ribbon",
            is_atom=is_atom,
            arbitrary_exists=True,
            minimum_status="not_searched_cap_priority",
            exact_minimum=None,
            lower_bound=None,
            witness_upper_bound=witness.generator_count,
            witness=witness,
            bounded_candidates={},
        )
    if is_atom:
        return HierarchyAnalysis(
            classification="atomic_no_strict_neutral_filter",
            is_atom=True,
            arbitrary_exists=False,
            minimum_status="none",
            exact_minimum=None,
            lower_bound=None,
            witness_upper_bound=None,
            witness=None,
            bounded_candidates={},
        )

    component_witnesses = component_union_witnesses(profile, poset) if include_component_unions else ()
    if component_witnesses:
        witness = min(
            component_witnesses,
            key=lambda item: (
                item.removed_cells,
                item.generator_count,
                item.cap_superlevel if item.cap_superlevel is not None else -1,
                item.component_indices,
            ),
        )
        return HierarchyAnalysis(
            classification="component_union",
            is_atom=False,
            arbitrary_exists=True,
            minimum_status="not_searched_component_priority",
            exact_minimum=None,
            lower_bound=None,
            witness_upper_bound=witness.generator_count,
            witness=witness,
            bounded_candidates={},
        )

    witness, tested = search_bounded_neutral_filters(
        profile,
        poset,
        max_generators=max_generators,
        on_progress=on_progress,
    )
    if witness is not None:
        return HierarchyAnalysis(
            classification=witness.kind,
            is_atom=False,
            arbitrary_exists=True,
            minimum_status="exact",
            exact_minimum=witness.generator_count,
            lower_bound=witness.generator_count,
            witness_upper_bound=witness.generator_count,
            witness=witness,
            bounded_candidates=tested,
        )

    atom_witness = atom_filter_witness(profile, poset, atoms)
    if atom_witness is None:
        raise ArithmeticError("nonminimal profile has no strict contained minimal atom")
    if atom_witness.generator_count <= max_generators:
        raise ArithmeticError("bounded filter search missed a contained-atom witness")
    return HierarchyAnalysis(
        classification="arbitrary_beyond_bound",
        is_atom=False,
        arbitrary_exists=True,
        minimum_status="bounded_interval",
        exact_minimum=None,
        lower_bound=max_generators + 1,
        witness_upper_bound=atom_witness.generator_count,
        witness=atom_witness,
        bounded_candidates=tested,
    )


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        records=prefix.with_name(prefix.name + "_records.csv"),
        aggregates=prefix.with_name(prefix.name + "_panel_aggregates.csv"),
        witnesses=prefix.with_name(prefix.name + "_witnesses.jsonl"),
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


def _validate_pin(pin: InputPin) -> None:
    actual = _sha256(pin.path)
    if actual != pin.sha256:
        raise ValueError(f"SHA-256 mismatch for {pin.label}: expected {pin.sha256}, found {actual}")
    with pin.path.open(newline="", encoding="utf-8") as handle:
        records = sum(1 for _ in csv.DictReader(handle))
    if records != pin.records:
        raise ValueError(f"record-count mismatch for {pin.label}: expected {pin.records}, found {records}")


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
    analyzer_source = metadata["analyzer_source"]
    if not isinstance(analyzer_source, dict):
        raise TypeError("analyzer_source metadata must be a dictionary")
    if metadata["include_component_unions"]:
        hierarchy = """The classification order is: neutral CTF-R13b cap ribbon; neutral proper
unions of CTF-R15 superlevel components; exhaustive upper-filter search by
minimal-generator count through the registered bound; then a contained
inclusion-minimal projected atom as an arbitrary-filter witness."""
    else:
        hierarchy = """The classification order is: neutral CTF-R13b cap ribbon; exhaustive
upper-filter search by minimal-generator count through the registered bound;
then a contained inclusion-minimal projected atom as an arbitrary-filter
witness.  The CTF-R15 component-union priority stage is intentionally
disabled, so the bounded classes measure exact non-cap filter minima."""
    return f"""# CTF neutral-filter hierarchy control

Status: {metadata["status"]}

- pinned projected-zero input rows read: `{metadata["input_rows_read"]}`
- duplicate panel/profile rows skipped: `{metadata["duplicate_rows_skipped"]}`
- unique projected-zero profiles classified: `{metadata["unique_profiles_classified"]}`
- neutral cap-ribbon profiles: `{metadata["cap_ribbon_profiles"]}`
- CTF-R15 component-union stage enabled: `{metadata["include_component_unions"]}`
- neutral proper component-union profiles: `{metadata["component_union_profiles"]}`
- bounded non-cap filter profiles: `{metadata["bounded_filter_profiles"]}`
- arbitrary filters beyond the registered bound: `{metadata["arbitrary_beyond_bound_profiles"]}`
- inclusion-minimal projected atoms: `{metadata["atomic_profiles"]}`
- bounded generator limit: `{metadata["max_filter_generators"]}`
- exact bounded candidates tested: `{metadata["bounded_candidates_tested"]}`
- elapsed seconds: `{float(metadata["elapsed_seconds"]):.3f}`
- analyzer source: `{analyzer_source["path"]}`
- analyzer SHA-256: `{analyzer_source["sha256"]}`

## Durable artifacts

- per-profile classifications: [`{paths.records.name}`]({paths.records.name})
- panel aggregates: [`{paths.aggregates.name}`]({paths.aggregates.name})
- neutral witnesses: [`{paths.witnesses.name}`]({paths.witnesses.name})
- checkpoint: [`{paths.checkpoint.name}`]({paths.checkpoint.name})
- events: [`{paths.events.name}`]({paths.events.name})
- failures: [`{paths.failures.name}`]({paths.failures.name})

## Detached execution

- session: `{metadata["session_name"]}`
- log: `{metadata["log_path"]}`
- status: `screen -ls | grep {metadata["session_name"]}`
- command: `{metadata["command"]}`

## Exact hierarchy and scope boundary

{hierarchy}
`arbitrary_beyond_bound` therefore gives an exact lower bound and a certified
upper bound, not an unreported exact minimum.

Every modulus in this run is a proper divisor of `D`.  These are
proper-quotient controls only.  They neither test full-`D` coordination nor
certify a positive integral response, CTF-R2, CTF-R3, or the canonical budget.
"""


def _record(profile: Profile, analysis: HierarchyAnalysis, poset: CellPoset | None = None) -> dict[str, object]:
    witness = analysis.witness
    if witness is not None and poset is None:
        poset = build_cell_poset(profile)
    generator_cells = []
    if witness is not None and poset is not None:
        generator_cells = [
            [poset.cells[index].phase, poset.cells[index].height, poset.cells[index].label]
            for index in witness.generator_indices
        ]
    return {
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
        "flat_one_defects": profile.flat_one_defects,
        "strict_drop_roots": profile.strict_drop_roots,
        "superlevel_component_counts": json.dumps(
            profile.superlevel_component_counts,
            separators=(",", ":"),
        ),
        "maximum_superlevel_components": max(profile.superlevel_component_counts),
        "bridge": json.dumps(profile.bridge, separators=(",", ":")),
        "proper_cap_zero_depths": json.dumps(profile.cap_zero_depths, separators=(",", ":")),
        "classification": analysis.classification,
        "minimal_projected_atom": int(analysis.is_atom),
        "arbitrary_neutral_filter_exists": int(analysis.arbitrary_exists),
        "generator_minimum_status": analysis.minimum_status,
        "exact_minimum_generators": "" if analysis.exact_minimum is None else analysis.exact_minimum,
        "minimum_generators_lower_bound": "" if analysis.lower_bound is None else analysis.lower_bound,
        "witness_generators_upper_bound": "" if analysis.witness_upper_bound is None else analysis.witness_upper_bound,
        "witness_kind": "" if witness is None else witness.kind,
        "witness_subprofile": "" if witness is None else json.dumps(witness.subprofile, separators=(",", ":")),
        "witness_removed_cells": "" if witness is None else witness.removed_cells,
        "witness_generator_count": "" if witness is None else witness.generator_count,
        "witness_generator_cells": json.dumps(generator_cells, separators=(",", ":")),
        "cap_witness_depth": "" if witness is None or witness.cap_depth is None else witness.cap_depth,
        "cap_witness_superlevel": "" if witness is None or witness.cap_superlevel is None else witness.cap_superlevel,
        "component_witness_superlevel": (
            ""
            if witness is None or witness.kind != "component_union" or witness.cap_superlevel is None
            else witness.cap_superlevel
        ),
        "component_witness_indices": json.dumps(
            () if witness is None else witness.component_indices,
            separators=(",", ":"),
        ),
        "component_witness_total_components": (
            "" if witness is None or witness.component_total is None else witness.component_total
        ),
        "bounded_candidates_by_k": json.dumps(analysis.bounded_candidates, separators=(",", ":"), sort_keys=True),
    }


def _serialize_aggregates(
    aggregates: dict[tuple[int, int, int, str], dict[str, int | None]],
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for (n, u, modulus, classification), values in sorted(aggregates.items()):
        witness_min = values["minimum_witness_generators"]
        witness_max = values["maximum_witness_generators"]
        rows.append(
            {
                "schema_version": SCHEMA_VERSION,
                "n": n,
                "u": u,
                "z": n - u,
                "denominator": (1 << n) - 3**u,
                "modulus": modulus,
                "classification": classification,
                "profiles": values["profiles"],
                "minimum_ideal_area": values["minimum_ideal_area"],
                "maximum_ideal_area": values["maximum_ideal_area"],
                "minimum_height": values["minimum_height"],
                "maximum_height": values["maximum_height"],
                "minimum_descent_rank": values["minimum_descent_rank"],
                "maximum_descent_rank": values["maximum_descent_rank"],
                "minimum_flat_one_defects": values["minimum_flat_one_defects"],
                "maximum_flat_one_defects": values["maximum_flat_one_defects"],
                "minimum_strict_drop_roots": values["minimum_strict_drop_roots"],
                "maximum_strict_drop_roots": values["maximum_strict_drop_roots"],
                "maximum_superlevel_components": values["maximum_superlevel_components"],
                "minimum_witness_generators": "" if witness_min is None else witness_min,
                "maximum_witness_generators": "" if witness_max is None else witness_max,
                "bounded_candidates_tested": values["bounded_candidates_tested"],
            }
        )
    return rows


def run_analyzer(  # noqa: C901, PLR0913
    *,
    zero_pins: Sequence[InputPin],
    minimal_pin: InputPin,
    output_prefix: Path,
    max_filter_generators: int,
    expected_unique_profiles: int,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    include_component_unions: bool = True,
) -> dict[str, object]:
    """Run the exact streaming hierarchy analyzer."""
    if not zero_pins:
        raise ValueError("at least one projected-zero input is required")
    if not 1 <= max_filter_generators <= MAX_GENERATOR_BOUND:
        raise ValueError(f"max_filter_generators must lie in [1,{MAX_GENERATOR_BOUND}]")
    if expected_unique_profiles < 1 or checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("expected count and progress intervals must be positive")
    for pin in (*zero_pins, minimal_pin):
        _validate_pin(pin)

    atoms_by_panel: dict[tuple[int, int, int], list[tuple[int, ...]]] = defaultdict(list)
    atom_keys: set[tuple[int, int, int, tuple[int, ...]]] = set()
    with minimal_pin.path.open(newline="", encoding="utf-8") as handle:
        for raw in csv.DictReader(handle):
            if raw.get("minimal_qzero") != "1":
                raise ArithmeticError("minimal input contains a record not marked minimal_qzero")
            atom = parse_profile(raw, source_label=minimal_pin.label)
            if atom.cap_zero_depths:
                raise ArithmeticError("declared minimal atom has a neutral proper cap ribbon")
            if atom.key in atom_keys:
                raise ArithmeticError("minimal input contains a duplicate atom")
            atom_keys.add(atom.key)
            atoms_by_panel[atom.panel].append(atom.bridge)
    for atoms in atoms_by_panel.values():
        atoms.sort()

    paths = _paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for path in paths.__dict__.values():
        if path.exists() or path.with_suffix(path.suffix + ".tmp").exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "analyzer_source": {
            "path": str(Path(__file__).resolve()),
            "sha256": _sha256(Path(__file__).resolve()),
        },
        "zero_inputs": [
            {"label": pin.label, "path": str(pin.path), "sha256": pin.sha256, "records": pin.records}
            for pin in zero_pins
        ],
        "minimal_input": {
            "label": minimal_pin.label,
            "path": str(minimal_pin.path),
            "sha256": minimal_pin.sha256,
            "records": minimal_pin.records,
        },
        "max_filter_generators": max_filter_generators,
        "include_component_unions": include_component_unions,
        "expected_unique_profiles": expected_unique_profiles,
        "input_rows_read": 0,
        "duplicate_rows_skipped": 0,
        "unique_profiles_classified": 0,
        "cap_ribbon_profiles": 0,
        "component_union_profiles": 0,
        "bounded_filter_profiles": 0,
        "arbitrary_beyond_bound_profiles": 0,
        "atomic_profiles": 0,
        "bounded_candidates_tested": 0,
        "bounded_candidates_by_k": {},
        "by_classification": {},
        "by_panel_classification": {},
        "atoms_declared": len(atom_keys),
        "atoms_seen": 0,
        "current_profile": None,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": started,
        "elapsed_seconds": 0.0,
    }
    aggregates: dict[tuple[int, int, int, str], dict[str, int | None]] = {}
    seen: dict[tuple[int, int, int, tuple[int, ...]], tuple[object, ...]] = {}
    seen_atoms: set[tuple[int, int, int, tuple[int, ...]]] = set()
    deferred = DeferredSignal()
    prior_handlers: dict[int, object] = {}

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        metadata["atoms_seen"] = len(seen_atoms)
        metadata["by_classification"] = dict(sorted(Counter(metadata["by_classification"]).items()))
        metadata["by_panel_classification"] = {
            f"{n},{u},{modulus},{classification}": {name: value for name, value in sorted(values.items())}
            for (n, u, modulus, classification), values in sorted(aggregates.items())
        }
        _write_json_atomic(paths.checkpoint, metadata)
        _write_json_atomic(paths.metadata, metadata)
        _write_text_atomic(paths.summary, _summary(metadata, paths))

    def event(handle: object, name: str, **payload: object) -> None:
        handle.write(json.dumps({"event": name, "unix": time.time(), **payload}, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())

    for signum in (signal.SIGINT, signal.SIGTERM):
        prior_handlers[signum] = signal.getsignal(signum)
        signal.signal(signum, deferred.request)

    try:
        with (
            paths.records.open("x", newline="", encoding="utf-8") as record_handle,
            paths.aggregates.open("x", newline="", encoding="utf-8") as aggregate_handle,
            paths.witnesses.open("x", encoding="utf-8") as witness_handle,
            paths.events.open("x", encoding="utf-8") as event_handle,
            paths.failures.open("x", encoding="utf-8") as failure_handle,
        ):
            record_writer = csv.DictWriter(record_handle, fieldnames=RECORD_FIELDS)
            aggregate_writer = csv.DictWriter(aggregate_handle, fieldnames=AGGREGATE_FIELDS)
            record_writer.writeheader()
            aggregate_writer.writeheader()
            _durable_flush((record_handle, aggregate_handle, witness_handle, event_handle, failure_handle))
            event(event_handle, "started", command=command)
            checkpoint()
            last_progress = time.time()

            for pin in zero_pins:
                rows_in_pin = 0
                with pin.path.open(newline="", encoding="utf-8") as input_handle:
                    for raw in csv.DictReader(input_handle):
                        rows_in_pin += 1
                        metadata["input_rows_read"] = int(metadata["input_rows_read"]) + 1
                        profile = parse_profile(raw, source_label=pin.label)
                        consistency = (
                            profile.n,
                            profile.u,
                            profile.z,
                            profile.denominator,
                            profile.modulus,
                            profile.complement,
                            profile.input_ordinal,
                            profile.height,
                            profile.cap_zero_depths,
                        )
                        if profile.key in seen:
                            if seen[profile.key] != consistency:
                                raise ArithmeticError("duplicate profile disagrees across frozen inputs")
                            metadata["duplicate_rows_skipped"] = int(metadata["duplicate_rows_skipped"]) + 1
                            now = time.time()
                            if now - last_progress >= progress_seconds:
                                checkpoint()
                                print(
                                    f"[dedupe] input_rows={metadata['input_rows_read']} "
                                    f"duplicates={metadata['duplicate_rows_skipped']} "
                                    f"classified={metadata['unique_profiles_classified']} "
                                    f"elapsed={now - started:.1f}s",
                                    flush=True,
                                )
                                last_progress = now
                            if deferred.signal_name is not None:
                                checkpoint()
                                raise AnalyzerInterrupted(f"received {deferred.signal_name}")
                            continue
                        seen[profile.key] = consistency
                        atoms = atoms_by_panel.get(profile.panel)
                        if not atoms:
                            raise ArithmeticError(f"panel {profile.panel} has no declared minimal atom")
                        for atom in atoms:
                            if atom != profile.bridge and _coordinatewise_below(profile.bridge, atom):
                                raise ArithmeticError("declared minimal atom has a strict projected-zero subprofile")
                        if profile.key in atom_keys:
                            seen_atoms.add(profile.key)

                        metadata["current_profile"] = {
                            "source": pin.label,
                            "n": profile.n,
                            "u": profile.u,
                            "modulus": profile.modulus,
                            "input_ordinal": profile.input_ordinal,
                        }

                        def search_progress(generator_count: int, delta: int) -> None:
                            nonlocal last_progress
                            metadata["bounded_candidates_tested"] = int(metadata["bounded_candidates_tested"]) + delta
                            by_k = Counter(
                                {
                                    int(key): int(value)
                                    for key, value in dict(metadata["bounded_candidates_by_k"]).items()
                                }
                            )
                            by_k[generator_count] += delta
                            metadata["bounded_candidates_by_k"] = dict(sorted(by_k.items()))
                            now = time.time()
                            if now - last_progress >= progress_seconds:
                                checkpoint()
                                print(
                                    f"[filter-search] profile={metadata['unique_profiles_classified'] + 1} "
                                    f"panel={profile.panel} k={generator_count} candidates="
                                    f"{metadata['bounded_candidates_tested']} elapsed={now - started:.1f}s",
                                    flush=True,
                                )
                                last_progress = now
                            if deferred.signal_name is not None:
                                checkpoint()
                                raise AnalyzerInterrupted(f"received {deferred.signal_name}")

                        poset = build_cell_poset(profile)
                        analysis = classify_profile(
                            profile,
                            atoms=atoms,
                            max_generators=max_filter_generators,
                            poset=poset,
                            include_component_unions=include_component_unions,
                            on_progress=search_progress,
                        )
                        record_writer.writerow(_record(profile, analysis, poset))
                        if analysis.witness is not None:
                            witness = analysis.witness
                            witness_handle.write(
                                json.dumps(
                                    {
                                        "schema_version": SCHEMA_VERSION,
                                        "n": profile.n,
                                        "u": profile.u,
                                        "z": profile.z,
                                        "denominator": profile.denominator,
                                        "modulus": profile.modulus,
                                        "input_ordinal": profile.input_ordinal,
                                        "classification": analysis.classification,
                                        "parent_bridge": profile.bridge,
                                        "subprofile": witness.subprofile,
                                        "removed_cells": witness.removed_cells,
                                        "generator_cells": [
                                            (
                                                poset.cells[index].phase,
                                                poset.cells[index].height,
                                                poset.cells[index].label,
                                            )
                                            for index in witness.generator_indices
                                        ],
                                        "deletion_residue": witness.residue,
                                        "component_superlevel": witness.cap_superlevel
                                        if witness.kind == "component_union"
                                        else None,
                                        "component_indices": witness.component_indices,
                                        "component_total": witness.component_total,
                                        "scope_boundary": "proper quotient only; not a full-D neutral-filter witness",
                                    },
                                    separators=(",", ":"),
                                    sort_keys=True,
                                )
                                + "\n"
                            )

                        classified = int(metadata["unique_profiles_classified"]) + 1
                        metadata["unique_profiles_classified"] = classified
                        classes = Counter(metadata["by_classification"])
                        classes[analysis.classification] += 1
                        metadata["by_classification"] = dict(classes)
                        if analysis.classification == "cap_ribbon":
                            metadata["cap_ribbon_profiles"] = int(metadata["cap_ribbon_profiles"]) + 1
                        elif analysis.classification == "component_union":
                            metadata["component_union_profiles"] = int(metadata["component_union_profiles"]) + 1
                        elif analysis.classification.startswith("upper_filter_k"):
                            metadata["bounded_filter_profiles"] = int(metadata["bounded_filter_profiles"]) + 1
                        elif analysis.classification == "arbitrary_beyond_bound":
                            metadata["arbitrary_beyond_bound_profiles"] = (
                                int(metadata["arbitrary_beyond_bound_profiles"]) + 1
                            )
                        else:
                            metadata["atomic_profiles"] = int(metadata["atomic_profiles"]) + 1

                        aggregate_key = (*profile.panel, analysis.classification)
                        aggregate = aggregates.setdefault(
                            aggregate_key,
                            {
                                "profiles": 0,
                                "minimum_ideal_area": profile.area,
                                "maximum_ideal_area": profile.area,
                                "minimum_height": profile.height,
                                "maximum_height": profile.height,
                                "minimum_descent_rank": profile.descent_rank,
                                "maximum_descent_rank": profile.descent_rank,
                                "minimum_flat_one_defects": profile.flat_one_defects,
                                "maximum_flat_one_defects": profile.flat_one_defects,
                                "minimum_strict_drop_roots": profile.strict_drop_roots,
                                "maximum_strict_drop_roots": profile.strict_drop_roots,
                                "maximum_superlevel_components": max(profile.superlevel_component_counts),
                                "minimum_witness_generators": None,
                                "maximum_witness_generators": None,
                                "bounded_candidates_tested": 0,
                            },
                        )
                        aggregate["profiles"] = int(aggregate["profiles"]) + 1
                        aggregate["minimum_ideal_area"] = min(int(aggregate["minimum_ideal_area"]), profile.area)
                        aggregate["maximum_ideal_area"] = max(int(aggregate["maximum_ideal_area"]), profile.area)
                        aggregate["minimum_height"] = min(int(aggregate["minimum_height"]), profile.height)
                        aggregate["maximum_height"] = max(int(aggregate["maximum_height"]), profile.height)
                        aggregate["minimum_descent_rank"] = min(
                            int(aggregate["minimum_descent_rank"]), profile.descent_rank
                        )
                        aggregate["maximum_descent_rank"] = max(
                            int(aggregate["maximum_descent_rank"]), profile.descent_rank
                        )
                        aggregate["minimum_flat_one_defects"] = min(
                            int(aggregate["minimum_flat_one_defects"]), profile.flat_one_defects
                        )
                        aggregate["maximum_flat_one_defects"] = max(
                            int(aggregate["maximum_flat_one_defects"]), profile.flat_one_defects
                        )
                        aggregate["minimum_strict_drop_roots"] = min(
                            int(aggregate["minimum_strict_drop_roots"]), profile.strict_drop_roots
                        )
                        aggregate["maximum_strict_drop_roots"] = max(
                            int(aggregate["maximum_strict_drop_roots"]), profile.strict_drop_roots
                        )
                        aggregate["maximum_superlevel_components"] = max(
                            int(aggregate["maximum_superlevel_components"]),
                            max(profile.superlevel_component_counts),
                        )
                        aggregate["bounded_candidates_tested"] = int(aggregate["bounded_candidates_tested"]) + sum(
                            analysis.bounded_candidates.values()
                        )
                        if analysis.witness is not None:
                            count = analysis.witness.generator_count
                            current_min = aggregate["minimum_witness_generators"]
                            current_max = aggregate["maximum_witness_generators"]
                            aggregate["minimum_witness_generators"] = (
                                count if current_min is None else min(int(current_min), count)
                            )
                            aggregate["maximum_witness_generators"] = (
                                count if current_max is None else max(int(current_max), count)
                            )

                        now = time.time()
                        if classified % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                            _durable_flush((record_handle, witness_handle))
                            checkpoint()
                            print(
                                f"[filters] classified={classified} input_rows={metadata['input_rows_read']} "
                                f"caps={metadata['cap_ribbon_profiles']} components="
                                f"{metadata['component_union_profiles']} bounded={metadata['bounded_filter_profiles']} "
                                f"beyond={metadata['arbitrary_beyond_bound_profiles']} "
                                f"atoms={metadata['atomic_profiles']} "
                                f"elapsed={now - started:.1f}s",
                                flush=True,
                            )
                            last_progress = now
                        if deferred.signal_name is not None:
                            _durable_flush((record_handle, witness_handle))
                            checkpoint()
                            raise AnalyzerInterrupted(f"received {deferred.signal_name}")
                if rows_in_pin != pin.records:
                    raise ArithmeticError(f"input {pin.label} changed record count during execution")

            if len(seen) != expected_unique_profiles:
                raise ArithmeticError(f"expected {expected_unique_profiles} unique profiles, classified {len(seen)}")
            if seen_atoms != atom_keys:
                missing = atom_keys - seen_atoms
                raise ArithmeticError(f"{len(missing)} declared minimal atoms were absent from projected-zero inputs")

            for row in _serialize_aggregates(aggregates):
                aggregate_writer.writerow(row)
            _durable_flush((record_handle, aggregate_handle, witness_handle))
            metadata["current_profile"] = None
            metadata["status"] = "complete"
            checkpoint()
            event(event_handle, "complete", profiles=len(seen))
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
    """Build the detached-run command-line interface."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primary-input", type=Path, default=PRIMARY_PIN.path)
    parser.add_argument("--primary-sha256", default=PRIMARY_PIN.sha256)
    parser.add_argument("--primary-records", type=int, default=PRIMARY_PIN.records)
    parser.add_argument("--ladder-input", type=Path, default=LADDER_PIN.path)
    parser.add_argument("--ladder-sha256", default=LADDER_PIN.sha256)
    parser.add_argument("--ladder-records", type=int, default=LADDER_PIN.records)
    parser.add_argument("--minimal-input", type=Path, default=MINIMAL_PIN.path)
    parser.add_argument("--minimal-sha256", default=MINIMAL_PIN.sha256)
    parser.add_argument("--minimal-records", type=int, default=MINIMAL_PIN.records)
    parser.add_argument("--expected-unique-profiles", type=int, default=EXPECTED_UNIQUE_PROFILES)
    parser.add_argument("--max-filter-generators", type=int, default=2)
    parser.add_argument(
        "--skip-component-unions",
        action="store_true",
        help="skip the CTF-R15 component-union priority stage and measure exact non-cap filter minima",
    )
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_neutral_filter_hierarchy_20260801"),
    )
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", default="ctf-filter-hierarchy-20260801")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_neutral_filter_hierarchy_20260801.log"),
    )
    parser.add_argument("--command", default="")
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = build_parser().parse_args(argv)
    command = args.command or " ".join([Path(sys.argv[0]).as_posix(), *sys.argv[1:]])
    run_analyzer(
        zero_pins=(
            InputPin("primary", args.primary_input, args.primary_sha256, args.primary_records),
            InputPin("row_27_ladder", args.ladder_input, args.ladder_sha256, args.ladder_records),
        ),
        minimal_pin=InputPin("minimal_atoms", args.minimal_input, args.minimal_sha256, args.minimal_records),
        output_prefix=args.output_prefix,
        max_filter_generators=args.max_filter_generators,
        expected_unique_profiles=args.expected_unique_profiles,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
        include_component_unions=not args.skip_component_unions,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
