#!/usr/bin/env python3
"""Audit defect rank and shortest-arc pins on minimal projected CTF zeros."""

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
from itertools import combinations
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402
from tools.probe_ctf_cap_towers import cap_residues  # noqa: E402

SCHEMA_VERSION = "ctf-projected-atom-rank-v1"
SOURCE_SCHEMA_VERSION = "ctf-conditioned-incidence-e1-v1"
PINNED_INPUT = Path("working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_minimal_qzero_profiles.csv")
PINNED_SHA256 = "92d5ee72194193853d3f81c8aea9cf6d0aa81c8278d9539a52d9643188f1fff7"
PINNED_RECORDS = 277

REQUIRED_INPUT_FIELDS = {
    "schema_version",
    "scope",
    "n",
    "u",
    "z",
    "denominator",
    "denominator_factorization",
    "prime",
    "exponent",
    "modulus",
    "complementary_modulus",
    "input_ordinal",
    "height",
    "bridge",
    "native_full_residue",
    "fixed_residue",
    "complementary_full_residue",
    "proper_cap_count",
    "proper_raw_cap_residues",
    "proper_normalized_cap_residues",
    "proper_raw_zero_depths",
    "projected_c1_holds",
    "q_cap_primitive_counterexample",
    "proper_raw_collision_pairs",
    "proper_normalized_collision_pairs",
    "raw_proper_path_injective",
    "normalized_proper_path_injective",
    "ideal_rank",
    "legal_predecessor_count",
    "minimal_qzero",
}

RECORD_FIELDS = (
    "schema_version",
    "source_schema_version",
    "scope",
    "input_sequence",
    "input_ordinal",
    "n",
    "u",
    "z",
    "denominator",
    "modulus",
    "complementary_modulus",
    "height",
    "ideal_rank",
    "bridge",
    "mechanical_increments",
    "gap_word",
    "descent_rank",
    "positive_gap_phases",
    "defect_arc_count",
    "shortest_h_plus_d",
    "shortest_arc_count",
    "shortest_sources_below_modulus",
    "shortest_exact_least_residues",
    "all_shortest_exact_least_residues",
    "projected_zero",
    "projected_cap_primitive",
    "minimal_projected_zero",
    "full_modulus_zero",
    "full_cap_primitive",
    "full_proper_zero_depths",
)

ARC_FIELDS = (
    "schema_version",
    "input_sequence",
    "input_ordinal",
    "n",
    "u",
    "z",
    "denominator",
    "modulus",
    "descent_rank",
    "arc_ordinal",
    "root_phase",
    "next_root_phase",
    "h",
    "d",
    "h_plus_d",
    "A_i",
    "B_i",
    "q_i",
    "A_J",
    "B_J",
    "q_J",
    "predicted_residue",
    "actual_residue",
    "residue_identity_holds",
    "source_positive_below_modulus",
    "exact_least_residue",
)

AGGREGATE_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "modulus",
    "complementary_modulus",
    "descent_rank",
    "profiles",
    "shortest_arcs",
    "shortest_arcs_residue_identity",
    "shortest_sources_below_modulus",
    "shortest_exact_least_residues",
    "all_shortest_exact_profiles",
    "full_modulus_zero_profiles",
    "minimum_shortest_h_plus_d",
    "maximum_shortest_h_plus_d",
    "minimum_shortest_source",
    "maximum_shortest_source",
)


class AnalyzerSignalInterruption(InterruptedError):
    """Raised at a durable record boundary after a termination signal."""

    def __init__(self, signal_name: str) -> None:
        self.signal_name = signal_name
        super().__init__(f"received {signal_name}")


@dataclass
class DeferredSignal:
    """Remember the first requested signal until the current record is durable."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        """Record the first requested signal."""
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


@dataclass(frozen=True)
class DefectArc:
    """One positive-gap defect arc in cyclic root order."""

    ordinal: int
    root_phase: int
    next_root_phase: int
    h: int
    d: int
    A: int
    B: int
    source: int

    @property
    def length(self) -> int:
        """Return the shortest-arc objective ``h+d``."""
        return self.h + self.d


@dataclass(frozen=True)
class DefectBlock:
    """A composed consecutive block of defect arcs."""

    A: int
    B: int
    source: int


@dataclass(frozen=True)
class ShortestArcAudit:
    """Complementary residue audit for one shortest defect arc."""

    arc: DefectArc
    complement: DefectBlock
    predicted_residue: int
    actual_residue: int
    residue_identity_holds: bool
    source_positive_below_modulus: bool
    exact_least_residue: bool


@dataclass(frozen=True)
class ProfileAnalysis:
    """One independently validated minimal projected-zero profile."""

    source_schema_version: str
    scope: str
    input_ordinal: int
    n: int
    u: int
    z: int
    denominator: int
    modulus: int
    complementary_modulus: int
    height: int
    ideal_rank: int
    bridge: tuple[int, ...]
    increments: tuple[int, ...]
    gaps: tuple[int, ...]
    arcs: tuple[DefectArc, ...]
    shortest_audits: tuple[ShortestArcAudit, ...]
    full_modulus_zero: bool
    full_proper_zero_depths: tuple[int, ...]

    @property
    def descent_rank(self) -> int:
        """Return the minimal semimodule-generator count ``# {t: g_t>0}``."""
        return len(self.arcs)

    @property
    def full_cap_primitive(self) -> bool:
        """Return whether no proper full-modulus cap vanishes."""
        return not self.full_proper_zero_depths


@dataclass(frozen=True)
class OutputPaths:
    """All exclusive durable outputs derived from one prefix."""

    records: Path
    shortest_arcs: Path
    aggregates: Path
    witnesses: Path
    events: Path
    failures: Path
    checkpoint: Path
    metadata: Path
    summary: Path


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def lower_mechanical_increments(u: int, z: int) -> tuple[int, ...]:
    """Return the lower-mechanical binary increment word of slope ``z/u``."""
    if not 0 < z < u:
        raise ValueError("mechanical increments require 0 < z < u")
    return tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))


def legal_gap_word(bridge: Sequence[int], increments: Sequence[int]) -> tuple[int, ...]:
    """Reconstruct ``g_t=a_t+L_t-L_(t+1)`` from an endpoint-displayed bridge."""
    if len(bridge) != len(increments) + 1 or bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge must have zero endpoints and one more coordinate than the clock")
    if any(type(level) is not int or level < 0 for level in bridge):
        raise ValueError("bridge levels must be nonnegative integers")
    gaps = tuple(
        int(increment) + int(bridge[phase]) - int(bridge[phase + 1]) for phase, increment in enumerate(increments)
    )
    if any(gap < 0 for gap in gaps):
        raise ValueError("bridge violates the legal step inequality")
    if sum(gaps) != sum(increments):
        raise ArithmeticError("gap reconstruction changed the total gap mass")
    return gaps


def defect_arcs(gaps: Sequence[int]) -> tuple[DefectArc, ...]:
    """Construct the exact cyclic defect arcs rooted at positive gaps."""
    if not gaps or any(type(gap) is not int or gap < 0 for gap in gaps):
        raise ValueError("gaps must be a nonempty vector of nonnegative integers")
    roots = tuple(phase for phase, gap in enumerate(gaps) if gap > 0)
    if not roots:
        raise ValueError("a positive total gap word must have a positive root")
    period = len(gaps)
    arcs: list[DefectArc] = []
    for ordinal, root in enumerate(roots):
        next_root = roots[(ordinal + 1) % len(roots)]
        distance = (next_root - root) % period or period
        height = int(gaps[root])
        arcs.append(
            DefectArc(
                ordinal=ordinal,
                root_phase=root,
                next_root_phase=next_root,
                h=height,
                d=distance,
                A=1 << (height + distance),
                B=3**distance,
                source=3 ** (distance - 1) * ((1 << height) - 1),
            )
        )
    if sum(arc.h for arc in arcs) != sum(gaps) or sum(arc.d for arc in arcs) != period:
        raise ArithmeticError("defect arcs do not partition height and temporal mass")
    return tuple(arcs)


def compose_defect_arcs(arcs: Sequence[DefectArc]) -> DefectBlock:
    """Compose consecutive equations ``A_i x_(i+1)-B_i x_i=q_i``."""
    aggregate = DefectBlock(A=1, B=1, source=0)
    for arc in arcs:
        aggregate = DefectBlock(
            A=aggregate.A * arc.A,
            B=aggregate.B * arc.B,
            source=aggregate.A * arc.source + arc.B * aggregate.source,
        )
    return aggregate


def audit_shortest_arcs(
    arcs: Sequence[DefectArc],
    *,
    modulus: int,
    denominator: int,
) -> tuple[ShortestArcAudit, ...]:
    """Audit every shortest ``h+d`` arc against its cyclic complement."""
    if not arcs or modulus <= 1 or denominator <= modulus or denominator % modulus:
        raise ValueError("shortest-arc audit requires a proper divisor of the denominator")
    minimum_length = min(arc.length for arc in arcs)
    audits: list[ShortestArcAudit] = []
    for index, arc in enumerate(arcs):
        if arc.length != minimum_length:
            continue
        complement_arcs = tuple(arcs[index + 1 :]) + tuple(arcs[:index])
        complement = compose_defect_arcs(complement_arcs)
        if complement.A * arc.A - complement.B * arc.B != denominator:
            raise ArithmeticError("arc and complement do not reconstruct the full determinant")
        full_source = complement.A * arc.source + arc.B * complement.source
        if full_source % modulus:
            raise ArithmeticError("projected defect closure does not vanish modulo the declared modulus")
        predicted = (-pow(complement.A, -1, modulus) * arc.B * complement.source) % modulus
        actual = arc.source % modulus
        identity_holds = actual == predicted
        if not identity_holds:
            raise ArithmeticError("shortest-arc complementary residue identity failed")
        below = 0 < arc.source < modulus
        audits.append(
            ShortestArcAudit(
                arc=arc,
                complement=complement,
                predicted_residue=predicted,
                actual_residue=actual,
                residue_identity_holds=identity_holds,
                source_positive_below_modulus=below,
                exact_least_residue=below and identity_holds,
            )
        )
    return tuple(audits)


def legal_predecessors(
    bridge: Sequence[int],
    increments: Sequence[int],
) -> tuple[tuple[int, ...], ...]:
    """Return every legal one-cell predecessor of an endpoint-displayed bridge."""
    predecessors: list[tuple[int, ...]] = []
    for phase in range(1, len(bridge) - 1):
        level = int(bridge[phase])
        if level > 0 and bridge[phase + 1] <= level - 1 + increments[phase]:
            candidate = list(bridge)
            candidate[phase] -= 1
            predecessors.append(tuple(candidate))
    return tuple(predecessors)


def fixed_character_residue(
    bridge: Sequence[int],
    *,
    z: int,
    weights: Sequence[int],
    denominator: int,
) -> int:
    """Return the fixed-height source character modulo the full denominator."""
    return sum((1 << (z - level)) * weight for level, weight in zip(bridge[:-1], weights, strict=True)) % denominator


class MinimalityOracle:
    """Memoize exact strict-downset projected-zero checks by arithmetic panel."""

    def __init__(self, on_progress: Callable[[int], None] | None = None, *, progress_every: int = 2048) -> None:
        if progress_every < 1:
            raise ValueError("minimality progress interval must be positive")
        self._on_progress = on_progress
        self._progress_every = progress_every
        self._cache: dict[tuple[int, int, int], dict[tuple[int, ...], bool]] = defaultdict(dict)
        self.states_examined = 0

    def _subtree_has_zero(
        self,
        bridge: tuple[int, ...],
        *,
        n: int,
        u: int,
        z: int,
        modulus: int,
        denominator: int,
        increments: tuple[int, ...],
        weights: tuple[int, ...],
    ) -> bool:
        panel_cache = self._cache[(n, u, modulus)]
        if bridge in panel_cache:
            return panel_cache[bridge]
        self.states_examined += 1
        if self._on_progress is not None and self.states_examined % self._progress_every == 0:
            self._on_progress(self.states_examined)
        if fixed_character_residue(bridge, z=z, weights=weights, denominator=denominator) % modulus == 0:
            panel_cache[bridge] = True
            return True
        has_zero = any(
            self._subtree_has_zero(
                predecessor,
                n=n,
                u=u,
                z=z,
                modulus=modulus,
                denominator=denominator,
                increments=increments,
                weights=weights,
            )
            for predecessor in legal_predecessors(bridge, increments)
        )
        panel_cache[bridge] = has_zero
        return has_zero

    def strict_downset_has_zero(
        self,
        bridge: tuple[int, ...],
        *,
        n: int,
        u: int,
        z: int,
        modulus: int,
        denominator: int,
        increments: tuple[int, ...],
        weights: tuple[int, ...],
    ) -> bool:
        """Return whether any strict legal subprofile is projected zero."""
        return any(
            self._subtree_has_zero(
                predecessor,
                n=n,
                u=u,
                z=z,
                modulus=modulus,
                denominator=denominator,
                increments=increments,
                weights=weights,
            )
            for predecessor in legal_predecessors(bridge, increments)
        )


def _parse_json_list(encoded: str, *, field_name: str) -> list[object]:
    value = json.loads(encoded)
    if not isinstance(value, list):
        raise ValueError(f"{field_name} must encode a JSON list")
    return value


def _integer_tuple(encoded: str, *, field_name: str) -> tuple[int, ...]:
    value = _parse_json_list(encoded, field_name=field_name)
    if any(type(item) is not int for item in value):
        raise ValueError(f"{field_name} must encode an integer list")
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


def _validate_factorization(raw: dict[str, str], *, denominator: int, modulus: int) -> None:
    encoded = _parse_json_list(raw["denominator_factorization"], field_name="denominator_factorization")
    factors: list[tuple[int, int]] = []
    for item in encoded:
        if not isinstance(item, list) or len(item) != 2 or any(type(coordinate) is not int for coordinate in item):
            raise ValueError("denominator_factorization must encode [prime, exponent] pairs")
        prime, exponent = item
        if prime <= 1 or exponent <= 0 or (factors and prime <= factors[-1][0]):
            raise ValueError("denominator factor coordinates must be positive and strictly ordered")
        factors.append((prime, exponent))
    if math.prod(prime**exponent for prime, exponent in factors) != denominator:
        raise ArithmeticError("stored denominator factorization failed exact reconstruction")
    if bool(raw["prime"]) != bool(raw["exponent"]):
        raise ValueError("prime and exponent coordinates must both be present or both be blank")
    if raw["prime"]:
        prime, exponent = int(raw["prime"]), int(raw["exponent"])
        if modulus != prime**exponent or not any(p == prime and e >= exponent for p, e in factors):
            raise ArithmeticError("prime-power panel coordinates disagree with the modulus")
    elif "proper_prime_power" in raw["scope"]:
        raise ValueError("a proper-prime-power scope requires prime and exponent coordinates")


def analyze_input_record(  # noqa: C901
    raw: dict[str, str],
    *,
    minimality_oracle: MinimalityOracle | None = None,
) -> ProfileAnalysis:
    """Independently validate and derive one minimal projected-zero record."""
    missing = REQUIRED_INPUT_FIELDS - set(raw)
    if missing:
        raise ValueError(f"input record is missing required fields: {sorted(missing)}")
    if raw["schema_version"] != SOURCE_SCHEMA_VERSION:
        raise ValueError(f"unexpected source schema {raw['schema_version']!r}")
    n, u, z = int(raw["n"]), int(raw["u"]), int(raw["z"])
    if not (1 <= u < n < 2 * u) or z != n - u or math.gcd(n, u) != 1:
        raise ValueError(f"row {(n, u, z)} is outside the coprime binary strip")
    denominator = int(raw["denominator"])
    if denominator != (1 << n) - 3**u or denominator <= 1:
        raise ArithmeticError("stored denominator failed exact reconstruction")
    modulus = int(raw["modulus"])
    complement = int(raw["complementary_modulus"])
    if not 1 < modulus < denominator or modulus * complement != denominator:
        raise ArithmeticError("declared modulus is not a proper divisor of the denominator")
    _validate_factorization(raw, denominator=denominator, modulus=modulus)

    input_ordinal = int(raw["input_ordinal"])
    if input_ordinal < 1:
        raise ValueError("input ordinal must be positive")
    bridge = _integer_tuple(raw["bridge"], field_name="bridge")
    increments = lower_mechanical_increments(u, z)
    gaps = legal_gap_word(bridge, increments)
    height = int(raw["height"])
    if len(bridge) != u + 1 or height <= 0 or height != max(bridge) or height > z:
        raise ValueError("stored bridge dimension or height is invalid")
    weights = mechanical_weights(u, z)
    caps = cap_residues(bridge, weights=weights, denominator=denominator)
    native_full_residue = caps[-1]
    if int(raw["native_full_residue"]) != native_full_residue:
        raise ArithmeticError("native full residue failed exact reconstruction")
    fixed_residue = fixed_character_residue(bridge, z=z, weights=weights, denominator=denominator)
    if int(raw["fixed_residue"]) != fixed_residue:
        raise ArithmeticError("fixed full residue failed exact reconstruction")
    if fixed_residue != (1 << (z - height)) * native_full_residue % denominator:
        raise ArithmeticError("native and fixed-height residues disagree")
    projected_zero = fixed_residue % modulus == 0
    if not projected_zero:
        raise ArithmeticError("minimal-qzero input record is not projected zero")
    if int(raw["complementary_full_residue"]) != fixed_residue // modulus % complement:
        raise ArithmeticError("complementary full residue failed exact reconstruction")

    proper_caps = caps[:-1]
    projected_caps = tuple(value % modulus for value in proper_caps)
    normalized_caps = tuple(value * pow(2, -depth, modulus) % modulus for depth, value in enumerate(proper_caps))
    projected_zero_depths = tuple(depth for depth, value in enumerate(projected_caps) if value == 0)
    raw_collisions = _raw_collision_pairs(projected_caps, modulus)
    normalized_collisions = _raw_collision_pairs(normalized_caps, modulus)
    stored_raw_collisions = _parse_json_list(raw["proper_raw_collision_pairs"], field_name="proper_raw_collision_pairs")
    stored_normalized_collisions = _parse_json_list(
        raw["proper_normalized_collision_pairs"],
        field_name="proper_normalized_collision_pairs",
    )
    if int(raw["proper_cap_count"]) != len(proper_caps):
        raise ArithmeticError("stored proper-cap count failed exact reconstruction")
    if _integer_tuple(raw["proper_raw_cap_residues"], field_name="proper_raw_cap_residues") != projected_caps:
        raise ArithmeticError("stored projected raw caps failed exact reconstruction")
    if (
        _integer_tuple(raw["proper_normalized_cap_residues"], field_name="proper_normalized_cap_residues")
        != normalized_caps
    ):
        raise ArithmeticError("stored projected normalized caps failed exact reconstruction")
    if _integer_tuple(raw["proper_raw_zero_depths"], field_name="proper_raw_zero_depths") != projected_zero_depths:
        raise ArithmeticError("stored projected cap-zero depths failed exact reconstruction")
    projected_c1 = _binary_flag(raw["projected_c1_holds"], field_name="projected_c1_holds")
    projected_cap_primitive = _binary_flag(
        raw["q_cap_primitive_counterexample"],
        field_name="q_cap_primitive_counterexample",
    )
    if projected_c1 != bool(projected_zero_depths) or projected_cap_primitive != (not projected_zero_depths):
        raise ArithmeticError("stored projected cap-primitivity flags failed exact reconstruction")
    if not projected_cap_primitive:
        raise ArithmeticError("minimal-qzero input record is not projected cap-primitive")
    if stored_raw_collisions != [list(item) for item in raw_collisions]:
        raise ArithmeticError("stored projected raw-cap collisions failed exact reconstruction")
    if stored_normalized_collisions != [list(item) for item in normalized_collisions]:
        raise ArithmeticError("stored projected normalized-cap collisions failed exact reconstruction")
    if _binary_flag(raw["raw_proper_path_injective"], field_name="raw_proper_path_injective") != (not raw_collisions):
        raise ArithmeticError("stored raw-path injectivity flag failed exact reconstruction")
    if _binary_flag(
        raw["normalized_proper_path_injective"],
        field_name="normalized_proper_path_injective",
    ) != (not normalized_collisions):
        raise ArithmeticError("stored normalized-path injectivity flag failed exact reconstruction")

    predecessors = legal_predecessors(bridge, increments)
    if int(raw["ideal_rank"]) != sum(bridge[:-1]) or int(raw["legal_predecessor_count"]) != len(predecessors):
        raise ArithmeticError("stored ideal area or legal-predecessor count failed exact reconstruction")
    stored_minimal = _binary_flag(raw["minimal_qzero"], field_name="minimal_qzero")
    oracle = minimality_oracle or MinimalityOracle()
    strict_zero = oracle.strict_downset_has_zero(
        bridge,
        n=n,
        u=u,
        z=z,
        modulus=modulus,
        denominator=denominator,
        increments=increments,
        weights=weights,
    )
    if stored_minimal != (projected_zero and not strict_zero) or not stored_minimal:
        raise ArithmeticError("stored inclusion-minimal projected-zero flag failed exact reconstruction")

    arcs = defect_arcs(gaps)
    if math.prod(arc.A for arc in arcs) != 1 << n or math.prod(arc.B for arc in arcs) != 3**u:
        raise ArithmeticError("defect-arc products failed full-row reconstruction")
    shortest_audits = audit_shortest_arcs(arcs, modulus=modulus, denominator=denominator)
    full_zero_depths = tuple(depth for depth, value in enumerate(proper_caps) if value == 0)
    return ProfileAnalysis(
        source_schema_version=raw["schema_version"],
        scope=raw["scope"],
        input_ordinal=input_ordinal,
        n=n,
        u=u,
        z=z,
        denominator=denominator,
        modulus=modulus,
        complementary_modulus=complement,
        height=height,
        ideal_rank=sum(bridge[:-1]),
        bridge=bridge,
        increments=increments,
        gaps=gaps,
        arcs=arcs,
        shortest_audits=shortest_audits,
        full_modulus_zero=fixed_residue == 0,
        full_proper_zero_depths=full_zero_depths,
    )


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        records=prefix.with_name(prefix.name + "_records.csv"),
        shortest_arcs=prefix.with_name(prefix.name + "_shortest_arcs.csv"),
        aggregates=prefix.with_name(prefix.name + "_panel_rank_aggregates.csv"),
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


def _serialize_panel_stats(
    panel_stats: dict[tuple[int, int, int, int], Counter[str]],
) -> dict[str, dict[str, int]]:
    return {
        f"{n},{u},{modulus},{rank}": {name: int(value) for name, value in sorted(stats.items())}
        for (n, u, modulus, rank), stats in sorted(panel_stats.items())
    }


def _summary(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# CTF projected-atom rank audit

Status: {metadata["status"]}

- input: `{metadata["input_path"]}`
- verified SHA-256: `{metadata["input_sha256"]}`
- validated records: `{metadata["records_validated"]}`
- descent-rank-greater-than-two projected atoms: `{metadata["rank_gt_two_records"]}`
- shortest arcs audited: `{metadata["shortest_arcs_written"]}`
- shortest sources with `0 < q_i < modulus`: `{metadata["shortest_sources_below_modulus"]}`
- exact complement-predicted least residues: `{metadata["shortest_exact_least_residues"]}`
- full-modulus zero records: `{metadata["full_modulus_zero_records"]}`
- maximum observed descent rank: `{metadata["maximum_descent_rank"]}`
- strict-downset states examined: `{metadata["minimality_states_examined"]}`
- elapsed seconds: `{float(metadata["elapsed_seconds"]):.3f}`

## Durable artifacts

- per-record audit: [`{paths.records.name}`]({paths.records.name})
- shortest-arc audit: [`{paths.shortest_arcs.name}`]({paths.shortest_arcs.name})
- panel/rank aggregates: [`{paths.aggregates.name}`]({paths.aggregates.name})
- witnesses: [`{paths.witnesses.name}`]({paths.witnesses.name})
- checkpoint: [`{paths.checkpoint.name}`]({paths.checkpoint.name})
- events: [`{paths.events.name}`]({paths.events.name})
- failures: [`{paths.failures.name}`]({paths.failures.name})

## Detached execution

- session: `{metadata["session_name"]}`
- log: `{metadata["log_path"]}`
- status: `screen -ls | grep {metadata["session_name"]}`
- command: `{metadata["command"]}`

## Scope boundary

This analyzer is an exact **proper-quotient falsification control**.  Every
declared modulus is checked to satisfy `1 < modulus < D` and `modulus | D`.
A minimal, cap-primitive zero after this projection is not a full-modulus
zero.  Consequently, rank-greater-than-two witnesses here do **not** test or
falsify full CTF-C2, and the analyzer does not certify the positive repayment,
CTF-R2, CTF-R3, or canonical-budget hypotheses.  It only tests which proposed
rank/source-pin mechanisms survive loss of full-modulus coordination.

All displayed arithmetic is exact Python integer arithmetic.
"""


def _record_row(analysis: ProfileAnalysis, *, input_sequence: int) -> dict[str, object]:
    exact_count = sum(audit.exact_least_residue for audit in analysis.shortest_audits)
    below_count = sum(audit.source_positive_below_modulus for audit in analysis.shortest_audits)
    return {
        "schema_version": SCHEMA_VERSION,
        "source_schema_version": analysis.source_schema_version,
        "scope": analysis.scope,
        "input_sequence": input_sequence,
        "input_ordinal": analysis.input_ordinal,
        "n": analysis.n,
        "u": analysis.u,
        "z": analysis.z,
        "denominator": analysis.denominator,
        "modulus": analysis.modulus,
        "complementary_modulus": analysis.complementary_modulus,
        "height": analysis.height,
        "ideal_rank": analysis.ideal_rank,
        "bridge": _json(analysis.bridge),
        "mechanical_increments": _json(analysis.increments),
        "gap_word": _json(analysis.gaps),
        "descent_rank": analysis.descent_rank,
        "positive_gap_phases": _json(tuple(arc.root_phase for arc in analysis.arcs)),
        "defect_arc_count": len(analysis.arcs),
        "shortest_h_plus_d": analysis.shortest_audits[0].arc.length,
        "shortest_arc_count": len(analysis.shortest_audits),
        "shortest_sources_below_modulus": below_count,
        "shortest_exact_least_residues": exact_count,
        "all_shortest_exact_least_residues": int(exact_count == len(analysis.shortest_audits)),
        "projected_zero": 1,
        "projected_cap_primitive": 1,
        "minimal_projected_zero": 1,
        "full_modulus_zero": int(analysis.full_modulus_zero),
        "full_cap_primitive": int(analysis.full_cap_primitive),
        "full_proper_zero_depths": _json(analysis.full_proper_zero_depths),
    }


def _arc_row(
    analysis: ProfileAnalysis,
    audit: ShortestArcAudit,
    *,
    input_sequence: int,
) -> dict[str, object]:
    arc = audit.arc
    return {
        "schema_version": SCHEMA_VERSION,
        "input_sequence": input_sequence,
        "input_ordinal": analysis.input_ordinal,
        "n": analysis.n,
        "u": analysis.u,
        "z": analysis.z,
        "denominator": analysis.denominator,
        "modulus": analysis.modulus,
        "descent_rank": analysis.descent_rank,
        "arc_ordinal": arc.ordinal,
        "root_phase": arc.root_phase,
        "next_root_phase": arc.next_root_phase,
        "h": arc.h,
        "d": arc.d,
        "h_plus_d": arc.length,
        "A_i": arc.A,
        "B_i": arc.B,
        "q_i": arc.source,
        "A_J": audit.complement.A,
        "B_J": audit.complement.B,
        "q_J": audit.complement.source,
        "predicted_residue": audit.predicted_residue,
        "actual_residue": audit.actual_residue,
        "residue_identity_holds": int(audit.residue_identity_holds),
        "source_positive_below_modulus": int(audit.source_positive_below_modulus),
        "exact_least_residue": int(audit.exact_least_residue),
    }


def _update_panel_stats(stats: Counter[str], analysis: ProfileAnalysis) -> None:
    shortest_sources = tuple(audit.arc.source for audit in analysis.shortest_audits)
    shortest_lengths = tuple(audit.arc.length for audit in analysis.shortest_audits)
    stats["profiles"] += 1
    stats["shortest_arcs"] += len(analysis.shortest_audits)
    stats["shortest_arcs_residue_identity"] += sum(audit.residue_identity_holds for audit in analysis.shortest_audits)
    stats["shortest_sources_below_modulus"] += sum(
        audit.source_positive_below_modulus for audit in analysis.shortest_audits
    )
    exact_count = sum(audit.exact_least_residue for audit in analysis.shortest_audits)
    stats["shortest_exact_least_residues"] += exact_count
    stats["all_shortest_exact_profiles"] += int(exact_count == len(analysis.shortest_audits))
    stats["full_modulus_zero_profiles"] += int(analysis.full_modulus_zero)
    new_min_length = min(shortest_lengths)
    new_max_length = max(shortest_lengths)
    new_min_source = min(shortest_sources)
    new_max_source = max(shortest_sources)
    if stats["profiles"] == 1:
        stats["minimum_shortest_h_plus_d"] = new_min_length
        stats["maximum_shortest_h_plus_d"] = new_max_length
        stats["minimum_shortest_source"] = new_min_source
        stats["maximum_shortest_source"] = new_max_source
    else:
        stats["minimum_shortest_h_plus_d"] = min(stats["minimum_shortest_h_plus_d"], new_min_length)
        stats["maximum_shortest_h_plus_d"] = max(stats["maximum_shortest_h_plus_d"], new_max_length)
        stats["minimum_shortest_source"] = min(stats["minimum_shortest_source"], new_min_source)
        stats["maximum_shortest_source"] = max(stats["maximum_shortest_source"], new_max_source)


def _aggregate_row(
    key: tuple[int, int, int, int],
    stats: Counter[str],
    contexts: dict[tuple[int, int, int], tuple[int, int, int]],
) -> dict[str, object]:
    n, u, modulus, rank = key
    z, denominator, complement = contexts[(n, u, modulus)]
    return {
        "schema_version": SCHEMA_VERSION,
        "n": n,
        "u": u,
        "z": z,
        "denominator": denominator,
        "modulus": modulus,
        "complementary_modulus": complement,
        "descent_rank": rank,
        **{field: stats[field] for field in AGGREGATE_FIELDS[8:]},
    }


def _witness(analysis: ProfileAnalysis, *, input_sequence: int) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "witness_type": "proper_quotient_minimal_cap_primitive_rank_gt_two",
        "input_sequence": input_sequence,
        "input_ordinal": analysis.input_ordinal,
        "n": analysis.n,
        "u": analysis.u,
        "z": analysis.z,
        "denominator": analysis.denominator,
        "modulus": analysis.modulus,
        "bridge": list(analysis.bridge),
        "gap_word": list(analysis.gaps),
        "descent_rank": analysis.descent_rank,
        "shortest_arcs": [
            {
                "root_phase": audit.arc.root_phase,
                "h": audit.arc.h,
                "d": audit.arc.d,
                "q_i": audit.arc.source,
                "predicted_residue": audit.predicted_residue,
                "exact_least_residue": audit.exact_least_residue,
            }
            for audit in analysis.shortest_audits
        ],
        "full_modulus_zero": analysis.full_modulus_zero,
        "scope_boundary": "proper quotient only; not a full CTF-C2 counterexample",
    }


def _emit_event(handle, metadata: dict[str, object], event: str, **payload: object) -> None:
    handle.write(
        _json(
            {
                "schema_version": SCHEMA_VERSION,
                "event": event,
                "stage": metadata["stage"],
                "records_validated": metadata["records_validated"],
                "unix_time": time.time(),
                **payload,
            }
        )
        + "\n"
    )
    handle.flush()
    os.fsync(handle.fileno())


def _checkpoint(
    *,
    metadata: dict[str, object],
    paths: OutputPaths,
    panel_stats: dict[tuple[int, int, int, int], Counter[str]],
    event_handle,
    output_handles: Sequence[object],
    event: str,
) -> None:
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    metadata["by_panel_rank"] = _serialize_panel_stats(panel_stats)
    _durable_flush(output_handles)
    _emit_event(event_handle, metadata, event)
    _write_json_atomic(paths.checkpoint, metadata)
    _write_json_atomic(paths.metadata, metadata)
    _write_text_atomic(paths.summary, _summary(metadata, paths))


def _new_metadata(
    *,
    input_path: Path,
    input_sha256: str,
    expected_sha256: str | None,
    expected_records: int | None,
    paths: OutputPaths,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "stage": "scan",
        "scope": "proper-quotient falsification control only; not full CTF-C2",
        "input_path": str(input_path),
        "input_sha256": input_sha256,
        "expected_input_sha256": expected_sha256,
        "expected_records": expected_records,
        "records_validated": 0,
        "records_written": 0,
        "shortest_arcs_written": 0,
        "shortest_sources_below_modulus": 0,
        "shortest_exact_least_residues": 0,
        "rank_gt_two_records": 0,
        "full_modulus_zero_records": 0,
        "witnesses_written": 0,
        "maximum_descent_rank": 0,
        "maximum_descent_rank_witness": None,
        "minimality_states_examined": 0,
        "record_path": str(paths.records),
        "shortest_arc_path": str(paths.shortest_arcs),
        "aggregate_path": str(paths.aggregates),
        "witness_path": str(paths.witnesses),
        "event_path": str(paths.events),
        "failure_path": str(paths.failures),
        "checkpoint_path": str(paths.checkpoint),
        "metadata_path": str(paths.metadata),
        "summary_path": str(paths.summary),
        "random_seed": "not applicable: deterministic derived audit",
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
        "elapsed_seconds": 0.0,
    }


def run_analyzer(  # noqa: C901
    *,
    input_path: Path,
    output_prefix: Path,
    expected_sha256: str | None,
    expected_records: int | None,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    deferred_signal: DeferredSignal | None = None,
) -> dict[str, object]:
    """Run the exact streaming projected-atom rank audit."""
    if checkpoint_every < 1 or not 0 < progress_seconds <= 3:
        raise ValueError("checkpoint interval must be positive and progress seconds must be in (0, 3]")
    if expected_records is not None and expected_records < 1:
        raise ValueError("expected record count must be positive when supplied")
    input_sha256 = _sha256(input_path)
    if expected_sha256 is not None and input_sha256 != expected_sha256:
        raise ValueError(f"input SHA-256 mismatch: expected {expected_sha256}, found {input_sha256}")

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = _paths(output_prefix)
    for path in vars(paths).values():
        for candidate in (path, path.with_suffix(path.suffix + ".tmp")):
            if candidate.exists():
                raise FileExistsError(f"refusing to overwrite {candidate}")

    metadata = _new_metadata(
        input_path=input_path,
        input_sha256=input_sha256,
        expected_sha256=expected_sha256,
        expected_records=expected_records,
        paths=paths,
        session_name=session_name,
        log_path=log_path,
        command=command,
    )
    panel_stats: dict[tuple[int, int, int, int], Counter[str]] = defaultdict(Counter)
    panel_contexts: dict[tuple[int, int, int], tuple[int, int, int]] = {}
    seen: set[tuple[int, int, int, tuple[int, ...]]] = set()

    with (
        paths.records.open("x", newline="", encoding="utf-8") as record_handle,
        paths.shortest_arcs.open("x", newline="", encoding="utf-8") as arc_handle,
        paths.aggregates.open("x", newline="", encoding="utf-8") as aggregate_handle,
        paths.witnesses.open("x", encoding="utf-8") as witness_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
        paths.failures.open("x", encoding="utf-8") as failure_handle,
    ):
        record_writer = csv.DictWriter(record_handle, fieldnames=RECORD_FIELDS)
        arc_writer = csv.DictWriter(arc_handle, fieldnames=ARC_FIELDS)
        aggregate_writer = csv.DictWriter(aggregate_handle, fieldnames=AGGREGATE_FIELDS)
        record_writer.writeheader()
        arc_writer.writeheader()
        aggregate_writer.writeheader()
        output_handles = (record_handle, arc_handle, aggregate_handle, witness_handle, failure_handle)
        _checkpoint(
            metadata=metadata,
            paths=paths,
            panel_stats=panel_stats,
            event_handle=event_handle,
            output_handles=output_handles,
            event="started",
        )
        print(f"[projected-atom-started] input={input_path} sha256={input_sha256}", flush=True)
        last_progress = time.time()

        def minimality_progress(states_examined: int) -> None:
            nonlocal last_progress
            metadata["minimality_states_examined"] = states_examined
            now = time.time()
            if now - last_progress < progress_seconds:
                return
            _checkpoint(
                metadata=metadata,
                paths=paths,
                panel_stats=panel_stats,
                event_handle=event_handle,
                output_handles=output_handles,
                event="heartbeat",
            )
            print(
                f"[projected-atom-heartbeat] records={metadata['records_validated']} "
                f"downset_states={states_examined} elapsed={metadata['elapsed_seconds']:.3f}s",
                flush=True,
            )
            last_progress = now

        oracle = MinimalityOracle(on_progress=minimality_progress)
        try:
            with input_path.open("r", newline="", encoding="utf-8") as input_handle:
                reader = csv.DictReader(input_handle)
                if not REQUIRED_INPUT_FIELDS.issubset(reader.fieldnames or ()):
                    missing = sorted(REQUIRED_INPUT_FIELDS - set(reader.fieldnames or ()))
                    raise ValueError(f"input is missing required fields: {missing}")
                for input_sequence, raw in enumerate(reader, start=1):
                    analysis = analyze_input_record(raw, minimality_oracle=oracle)
                    identity = (analysis.n, analysis.u, analysis.modulus, analysis.bridge)
                    if identity in seen:
                        raise ValueError(f"duplicate projected profile {identity}")
                    seen.add(identity)
                    record_writer.writerow(_record_row(analysis, input_sequence=input_sequence))
                    for audit in analysis.shortest_audits:
                        arc_writer.writerow(_arc_row(analysis, audit, input_sequence=input_sequence))
                    if analysis.descent_rank > 2:
                        witness_handle.write(_json(_witness(analysis, input_sequence=input_sequence)) + "\n")
                        metadata["rank_gt_two_records"] = int(metadata["rank_gt_two_records"]) + 1
                        metadata["witnesses_written"] = int(metadata["witnesses_written"]) + 1

                    panel_key = (analysis.n, analysis.u, analysis.modulus, analysis.descent_rank)
                    panel_contexts[(analysis.n, analysis.u, analysis.modulus)] = (
                        analysis.z,
                        analysis.denominator,
                        analysis.complementary_modulus,
                    )
                    _update_panel_stats(panel_stats[panel_key], analysis)
                    metadata["records_validated"] = input_sequence
                    metadata["records_written"] = input_sequence
                    metadata["shortest_arcs_written"] = int(metadata["shortest_arcs_written"]) + len(
                        analysis.shortest_audits
                    )
                    metadata["shortest_sources_below_modulus"] = int(metadata["shortest_sources_below_modulus"]) + sum(
                        audit.source_positive_below_modulus for audit in analysis.shortest_audits
                    )
                    metadata["shortest_exact_least_residues"] = int(metadata["shortest_exact_least_residues"]) + sum(
                        audit.exact_least_residue for audit in analysis.shortest_audits
                    )
                    metadata["full_modulus_zero_records"] = int(metadata["full_modulus_zero_records"]) + int(
                        analysis.full_modulus_zero
                    )
                    metadata["minimality_states_examined"] = oracle.states_examined
                    if analysis.descent_rank > int(metadata["maximum_descent_rank"]):
                        metadata["maximum_descent_rank"] = analysis.descent_rank
                        metadata["maximum_descent_rank_witness"] = {
                            "input_sequence": input_sequence,
                            "input_ordinal": analysis.input_ordinal,
                            "n": analysis.n,
                            "u": analysis.u,
                            "modulus": analysis.modulus,
                            "bridge": list(analysis.bridge),
                        }

                    now = time.time()
                    due = input_sequence % checkpoint_every == 0 or now - last_progress >= progress_seconds
                    if due:
                        _checkpoint(
                            metadata=metadata,
                            paths=paths,
                            panel_stats=panel_stats,
                            event_handle=event_handle,
                            output_handles=output_handles,
                            event="progress",
                        )
                        print(
                            f"[projected-atom-progress] records={input_sequence} "
                            f"arcs={metadata['shortest_arcs_written']} rank_max={metadata['maximum_descent_rank']} "
                            f"elapsed={metadata['elapsed_seconds']:.3f}s",
                            flush=True,
                        )
                        last_progress = now
                    if deferred_signal is not None and deferred_signal.signal_name is not None:
                        raise AnalyzerSignalInterruption(deferred_signal.signal_name)

            if expected_records is not None and int(metadata["records_validated"]) != expected_records:
                raise ArithmeticError(
                    f"input record count mismatch: expected {expected_records}, found {metadata['records_validated']}"
                )
            metadata["stage"] = "aggregate"
            for key, stats in sorted(panel_stats.items()):
                aggregate_writer.writerow(_aggregate_row(key, stats, panel_contexts))
            metadata["aggregate_records_written"] = len(panel_stats)
            metadata["status"] = "complete"
            metadata["stage"] = "complete"
            _checkpoint(
                metadata=metadata,
                paths=paths,
                panel_stats=panel_stats,
                event_handle=event_handle,
                output_handles=output_handles,
                event="complete",
            )
            print(
                f"[projected-atom-complete] records={metadata['records_validated']} "
                f"arcs={metadata['shortest_arcs_written']} rank_max={metadata['maximum_descent_rank']} "
                f"elapsed={metadata['elapsed_seconds']:.3f}s",
                flush=True,
            )
        except BaseException as error:
            interrupted = isinstance(error, (AnalyzerSignalInterruption, KeyboardInterrupt))
            metadata["status"] = "interrupted / partial" if interrupted else "failed / partial"
            metadata["stage"] = "interrupted" if interrupted else f"{metadata['stage']}:failed"
            metadata["minimality_states_examined"] = oracle.states_examined
            failure_handle.write(
                _json(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "error_type": type(error).__name__,
                        "error": str(error),
                        "stage": metadata["stage"],
                        "records_validated": metadata["records_validated"],
                        "unix_time": time.time(),
                    }
                )
                + "\n"
            )
            _checkpoint(
                metadata=metadata,
                paths=paths,
                panel_stats=panel_stats,
                event_handle=event_handle,
                output_handles=output_handles,
                event="interrupted" if interrupted else "failed",
            )
            print(f"[projected-atom-failed] {type(error).__name__}: {error}", file=sys.stderr, flush=True)
            raise
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=PINNED_INPUT)
    parser.add_argument("--expected-sha256", default=PINNED_SHA256)
    parser.add_argument(
        "--skip-sha256-check",
        action="store_true",
        help="allow an alternate input while retaining all record-level integrity checks",
    )
    parser.add_argument("--expected-records", type=int, default=PINNED_RECORDS)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_projected_atom_rank_20260801"),
    )
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", default="ctf_projected_atom_rank_20260801")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_projected_atom_rank_20260801.log"),
    )
    parser.add_argument("--command", default="")
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    command = args.command or " ".join([sys.executable, *sys.argv])
    deferred = DeferredSignal()
    signal.signal(signal.SIGINT, deferred.request)
    signal.signal(signal.SIGTERM, deferred.request)
    signal.signal(signal.SIGHUP, deferred.request)
    run_analyzer(
        input_path=args.input,
        output_prefix=args.output_prefix,
        expected_sha256=None if args.skip_sha256_check else args.expected_sha256,
        expected_records=args.expected_records,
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
