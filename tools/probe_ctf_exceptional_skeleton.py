#!/usr/bin/env python3
"""Audit exceptional-skeleton identities on the frozen exhaustive CTF corpus."""

from __future__ import annotations

import argparse
import csv
import json
import os
import signal
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ctf_closure_incidence import (  # noqa: E402
    EXPECTED_RECORDS,
    EXPECTED_ROWS,
    PINNED_INPUT,
    PINNED_SHA256,
    REQUIRED_INPUT_FIELDS,
    Profile,
    RowContext,
    _open_csv,
    _row_context,
    _sha256,
    validate_profile,
)
from tools.probe_ctf_digit_excursions import interval_phases, top_entrances  # noqa: E402

SCHEMA_VERSION = "ctf-exceptional-skeleton-e1-v1"
PINNED_PAIR_INPUT = Path("working_data/cap_tower_first_return/ctf_closure_atoms_e1_v2_20260730_pairs.csv")
PINNED_PAIR_SHA256 = "ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e"
EXPECTED_PAIRS = 5_261

PAIR_REQUIRED_FIELDS = {
    "pair_id",
    "n",
    "u",
    "left_height",
    "right_height",
    "left_bridge",
    "right_bridge",
    "m3_same_height",
    "response_sign_pattern",
    "validation_ok",
    "validation_failures",
}

PROFILE_FIELDS = (
    "schema_version",
    "input_ordinal",
    "n",
    "u",
    "z",
    "denominator",
    "height",
    "top_components",
    "coarea_slack",
    "rise_count",
    "unused_one_count",
    "component_counts",
    "top_arc_count",
    "standard_arc_count",
    "exceptional_arc_count",
    "cross_exceptional_count",
    "unused_one_exceptional_count",
    "standard_run_lengths",
    "maximum_standard_run",
    "exceptional_skeleton_rank",
    "skeleton_signature",
    "full_zero",
    "structural_falsifier_count",
)

ARC_FIELDS = (
    "schema_version",
    "input_ordinal",
    "n",
    "u",
    "height",
    "coarea_slack",
    "arc_index",
    "start",
    "stop",
    "temporal_length",
    "dyadic_exponent",
    "ternary_exponent",
    "dyadic_coefficient",
    "ternary_coefficient",
    "first_return_source",
    "increment_word",
    "codistance_word",
    "standard",
    "exceptional_reason",
    "charge_phase",
    "source_hminus1_component",
    "target_hminus1_component",
)

RANK_FIELDS = (
    "schema_version",
    "input_ordinal",
    "n",
    "u",
    "z",
    "denominator",
    "height",
    "top_components",
    "coarea_slack",
    "exceptional_skeleton_rank",
    "skeleton_signature",
    "rank_one_standard_count",
    "rank_one_exceptional_A",
    "rank_one_exceptional_B",
    "rank_one_exceptional_source",
    "rank_one_shifted_source",
    "rank_one_residue_mod_D",
    "rank_one_residue_mod_4D",
    "rank_one_positive_full_pin",
    "rank_two_A1",
    "rank_two_B1",
    "rank_two_q1",
    "rank_two_A2",
    "rank_two_B2",
    "rank_two_q2",
    "rank_two_numerator_y1",
    "rank_two_numerator_y2",
    "rank_two_residue_y1_mod_4D",
    "rank_two_residue_y2_mod_4D",
    "rank_two_positive_full_pin",
)

PAIR_FIELDS = (
    "schema_version",
    "pair_id",
    "n",
    "u",
    "left_height",
    "right_height",
    "equal_native_height",
    "response_sign",
    "left_coarea_slack",
    "right_coarea_slack",
    "left_exceptional_rank",
    "right_exceptional_rank",
    "left_skeleton_signature",
    "right_skeleton_signature",
    "same_skeleton_signature",
)

STRATUM_FIELDS = (
    "schema_version",
    "n",
    "u",
    "height",
    "top_components",
    "coarea_slack",
    "exceptional_rank",
    "profiles",
    "top_arcs",
    "standard_arcs",
    "exceptional_arcs",
    "cross_exceptional_arcs",
    "unused_one_exceptional_arcs",
    "maximum_standard_run",
    "full_zero_profiles",
    "rank_one_positive_full_pins",
    "rank_two_positive_full_pins",
)

SIGNATURE_FIELDS = (
    "schema_version",
    "n",
    "u",
    "height",
    "top_components",
    "coarea_slack",
    "exceptional_rank",
    "skeleton_signature",
    "profiles",
)


@dataclass(frozen=True)
class Arc:
    """One exact cyclic top-to-top contraction."""

    index: int
    start: int
    stop: int
    phases: tuple[int, ...]
    dyadic_exponent: int
    dyadic: int
    ternary: int
    source: int
    increment_word: str
    codistance_word: str
    standard: bool
    reason: str
    charge_phase: int | None
    source_component: int
    target_component: int

    @property
    def shifted_source(self) -> int:
        """Return the source after the fixed shift ``y=x+5``."""
        return self.source + 5 * (self.dyadic - self.ternary)


@dataclass(frozen=True)
class SkeletonBlock:
    """One exceptional arc followed by its maximal standard run."""

    exceptional_arc_index: int
    standard_run_length: int
    dyadic: int
    ternary: int
    source: int


@dataclass(frozen=True)
class BridgeAnalysis:
    """All profile-only exceptional-skeleton data for one bridge."""

    height: int
    top_components: int
    coarea_slack: int
    rise_count: int
    unused_one_count: int
    component_counts: tuple[int, ...]
    arcs: tuple[Arc, ...]
    standard_run_lengths: tuple[int, ...]
    skeleton_blocks: tuple[SkeletonBlock, ...]
    skeleton_signature: tuple[str, ...]
    falsifiers: tuple[dict[str, object], ...]

    @property
    def exceptional_rank(self) -> int:
        """Return the number of exceptional arcs."""
        return len(self.skeleton_blocks)


@dataclass(frozen=True)
class OutputPaths:
    """Durable outputs derived from one prefix."""

    profiles: Path
    arcs: Path
    rank12: Path
    green_pairs: Path
    strata: Path
    signatures: Path
    events: Path
    falsifiers: Path
    failures: Path
    checkpoint: Path
    metadata: Path
    summary: Path


@dataclass
class DeferredSignal:
    """Defer termination until the current record is durable."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        """Record the first received signal."""
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "_profiles.csv"),
        arcs=prefix.with_name(prefix.name + "_arcs.csv"),
        rank12=prefix.with_name(prefix.name + "_rank12.csv"),
        green_pairs=prefix.with_name(prefix.name + "_green_pairs.csv"),
        strata=prefix.with_name(prefix.name + "_strata.csv"),
        signatures=prefix.with_name(prefix.name + "_signature_counts.csv"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        falsifiers=prefix.with_name(prefix.name + "_falsifiers.jsonl"),
        failures=prefix.with_name(prefix.name + "_failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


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


def _integer_tuple(encoded: str, *, field: str) -> tuple[int, ...]:
    value = json.loads(encoded)
    if not isinstance(value, list) or any(type(item) is not int for item in value):
        raise ValueError(f"{field} must encode an integer list")
    return tuple(value)


def cyclic_component_labels(
    levels: Sequence[int],
    threshold: int,
) -> tuple[tuple[int, ...], int]:
    """Label cyclic components of ``{phase: levels[phase] >= threshold}``."""
    if not levels or threshold < 0:
        raise ValueError("component labels require nonempty levels and nonnegative threshold")
    mask = tuple(level >= threshold for level in levels)
    if all(mask):
        return (0,) * len(levels), 1
    if not any(mask):
        return (-1,) * len(levels), 0
    false_index = next(index for index, active in enumerate(mask) if not active)
    labels = [-1] * len(levels)
    component = -1
    for offset in range(1, len(levels) + 1):
        index = (false_index + offset) % len(levels)
        if not mask[index]:
            continue
        if not mask[(index - 1) % len(levels)]:
            component += 1
        labels[index] = component
    return tuple(labels), component + 1


def compose_interval(
    phases: Sequence[int],
    *,
    increments: Sequence[int],
    source: Sequence[int],
) -> tuple[int, int, int, int]:
    """Return ``(A exponent, A, B, q)`` for one temporal interval."""
    dyadic_exponent = 0
    dyadic = 1
    ternary = 1
    residual = 0
    for phase in phases:
        residual = 3 * residual + dyadic * source[phase]
        exponent = increments[phase] + 1
        dyadic_exponent += exponent
        dyadic <<= exponent
        ternary *= 3
    return dyadic_exponent, dyadic, ternary, residual


def compose_shifted_arcs(arcs: Sequence[Arc]) -> tuple[int, int, int]:
    """Compose shifted arc equations in temporal order."""
    dyadic = 1
    ternary = 1
    source = 0
    for arc in arcs:
        source = arc.ternary * source + dyadic * arc.shifted_source
        dyadic *= arc.dyadic
        ternary *= arc.ternary
    return dyadic, ternary, source


def _canonical_rotation(tokens: Sequence[str]) -> tuple[str, ...]:
    if not tokens:
        return ()
    rotations = tuple(tuple(tokens[offset:]) + tuple(tokens[:offset]) for offset in range(len(tokens)))
    return min(rotations)


def _skeleton_blocks(arcs: Sequence[Arc]) -> tuple[tuple[SkeletonBlock, ...], tuple[int, ...], tuple[str, ...]]:
    exceptional = tuple(index for index, arc in enumerate(arcs) if not arc.standard)
    if not exceptional:
        return (), (), ()
    blocks: list[SkeletonBlock] = []
    run_lengths: list[int] = []
    tokens: list[str] = []
    for position, arc_index in enumerate(exceptional):
        next_index = exceptional[(position + 1) % len(exceptional)]
        indices = [arc_index]
        cursor = (arc_index + 1) % len(arcs)
        while cursor != next_index:
            indices.append(cursor)
            cursor = (cursor + 1) % len(arcs)
        block_arcs = tuple(arcs[index] for index in indices)
        if any(not arc.standard for arc in block_arcs[1:]):
            raise ArithmeticError("skeleton block contains a second exceptional arc")
        run_length = len(block_arcs) - 1
        dyadic, ternary, source = compose_shifted_arcs(block_arcs)
        exceptional_arc = arcs[arc_index]
        block = SkeletonBlock(arc_index, run_length, dyadic, ternary, source)
        blocks.append(block)
        run_lengths.append(run_length)
        tokens.append(
            ":".join(
                (
                    str(len(exceptional_arc.phases)),
                    str(exceptional_arc.dyadic_exponent),
                    str(exceptional_arc.source),
                    exceptional_arc.increment_word,
                    exceptional_arc.codistance_word,
                    str(run_length),
                )
            )
        )
    return tuple(blocks), tuple(run_lengths), _canonical_rotation(tokens)


def analyze_bridge(bridge: Sequence[int], context: RowContext) -> BridgeAnalysis:  # noqa: C901
    """Independently reconstruct every exceptional-skeleton predicate."""
    if len(bridge) != context.u + 1 or bridge[0] != 0 or bridge[-1] != 0 or any(level < 0 for level in bridge):
        raise ValueError("invalid endpoint-displayed bridge")
    levels = tuple(bridge[:-1])
    height = max(levels)
    if height <= 0:
        raise ValueError("exceptional-skeleton analysis requires positive height")
    if any(levels[(phase + 1) % context.u] > levels[phase] + context.increments[phase] for phase in range(context.u)):
        raise ValueError("bridge violates the legal step inequality")

    component_counts = tuple(cyclic_component_labels(levels, threshold)[1] for threshold in range(1, height + 1))
    entrances = top_entrances(tuple(bridge))
    top_components = component_counts[-1]
    rise_count = sum(levels[(phase + 1) % context.u] == levels[phase] + 1 for phase in range(context.u))
    unused_one_phases = tuple(
        phase
        for phase, increment in enumerate(context.increments)
        if increment == 1 and levels[(phase + 1) % context.u] <= levels[phase]
    )
    coarea_slack = context.z + 1 - height - top_components
    top_indicator = tuple(level == height for level in levels)
    native_source = tuple(1 << (height - level) for level in levels)
    peeled_source = tuple(
        (native_source[phase] + int(top_indicator[phase])) // 2
        + int(top_indicator[phase])
        - (1 << context.increments[phase]) * int(top_indicator[(phase + 1) % context.u])
        for phase in range(context.u)
    )

    if height == 1:
        hminus_labels, hminus_components = (0,) * context.u, 1
    else:
        hminus_labels, hminus_components = cyclic_component_labels(levels, height - 1)

    arcs: list[Arc] = []
    falsifiers: list[dict[str, object]] = []
    used_charge_phases: set[int] = set()
    for arc_index, start in enumerate(entrances):
        stop = entrances[(arc_index + 1) % len(entrances)]
        phases = interval_phases(start=start, stop=stop, period=context.u)
        exponent, dyadic, ternary, residual = compose_interval(
            phases,
            increments=context.increments,
            source=peeled_source,
        )
        increment_word = "".join(str(context.increments[phase]) for phase in phases)
        endpoint_phases = (*phases, stop)
        codistance_word = ",".join(str(height - levels[phase]) for phase in endpoint_phases)
        source_component = hminus_labels[(start + 1) % context.u]
        target_component = hminus_labels[(stop + 1) % context.u]
        exact_pattern = (
            len(phases) == 2
            and increment_word == "10"
            and tuple(levels[phase] for phase in endpoint_phases) == (height - 1, height, height - 1)
        )
        standard = exact_pattern and (dyadic, ternary, residual) == (8, 9, 5)
        reason = ""
        charge_phase: int | None = None
        if not standard:
            if source_component != target_component:
                reason = "cross_hminus1"
            else:
                candidates = tuple(
                    phase
                    for phase in phases[1:]
                    if context.increments[phase] == 1 and levels[(phase + 1) % context.u] <= levels[phase]
                )
                if candidates:
                    reason = "unused_one"
                    charge_phase = candidates[0]
                    if charge_phase in used_charge_phases:
                        falsifiers.append(
                            {
                                "predicate": "distinct_unused_one_charge",
                                "arc_index": arc_index,
                                "charge_phase": charge_phase,
                            }
                        )
                    used_charge_phases.add(charge_phase)
                else:
                    reason = "missing_unused_one"
                    falsifiers.append(
                        {
                            "predicate": "same_component_exception_has_unused_one",
                            "arc_index": arc_index,
                            "start": start,
                            "stop": stop,
                            "phases": list(phases),
                        }
                    )
        if residual <= 0:
            falsifiers.append(
                {
                    "predicate": "positive_first_return_source",
                    "arc_index": arc_index,
                    "source": residual,
                }
            )
        arcs.append(
            Arc(
                index=arc_index,
                start=start,
                stop=stop,
                phases=phases,
                dyadic_exponent=exponent,
                dyadic=dyadic,
                ternary=ternary,
                source=residual,
                increment_word=increment_word,
                codistance_word=codistance_word,
                standard=standard,
                reason=reason,
                charge_phase=charge_phase,
                source_component=source_component,
                target_component=target_component,
            )
        )

    exceptional_count = sum(not arc.standard for arc in arcs)
    cross_count = sum(arc.reason == "cross_hminus1" for arc in arcs)
    same_count = sum(arc.reason == "unused_one" for arc in arcs)
    coarea_decomposition = (context.z - rise_count) + sum(count - 1 for count in component_counts[:-1])
    checks = {
        "top_component_count": len(entrances) == top_components,
        "rise_coarea_identity": rise_count == sum(component_counts),
        "coarea_slack_identity": coarea_slack == coarea_decomposition,
        "coarea_slack_nonnegative": coarea_slack >= 0,
        "positive_exceptional_count": exceptional_count >= 1,
        "cross_component_bound": cross_count <= hminus_components,
        "same_component_charge_bound": same_count <= len(unused_one_phases),
        "exceptional_bound": exceptional_count <= coarea_slack + 1,
        "arc_partition": sum(len(arc.phases) for arc in arcs) == context.u,
        "arc_product_A": _product(arc.dyadic for arc in arcs) == 1 << context.n,
        "arc_product_B": _product(arc.ternary for arc in arcs) == 3**context.u,
    }
    for predicate, passed in checks.items():
        if not passed:
            falsifiers.append(
                {
                    "predicate": predicate,
                    "height": height,
                    "top_components": top_components,
                    "coarea_slack": coarea_slack,
                    "rise_count": rise_count,
                    "component_counts": list(component_counts),
                    "exceptional_count": exceptional_count,
                    "cross_count": cross_count,
                    "same_count": same_count,
                    "unused_one_count": len(unused_one_phases),
                }
            )

    blocks, run_lengths, skeleton_signature = _skeleton_blocks(arcs)
    return BridgeAnalysis(
        height=height,
        top_components=top_components,
        coarea_slack=coarea_slack,
        rise_count=rise_count,
        unused_one_count=len(unused_one_phases),
        component_counts=component_counts,
        arcs=tuple(arcs),
        standard_run_lengths=run_lengths,
        skeleton_blocks=blocks,
        skeleton_signature=skeleton_signature,
        falsifiers=tuple(falsifiers),
    )


def _product(values: Sequence[int] | object) -> int:
    result = 1
    for value in values:
        result *= value
    return result


def rank_record(
    profile: Profile | None,
    analysis: BridgeAnalysis,
    context: RowContext,
    *,
    pair_label: str = "",
) -> dict[str, object]:
    """Build the full-modulus rank-one/rank-two arithmetic record."""
    rank = analysis.exceptional_rank
    record: dict[str, object] = {field: "" for field in RANK_FIELDS}
    record.update(
        {
            "schema_version": SCHEMA_VERSION,
            "input_ordinal": pair_label if profile is None else profile.ordinal,
            "n": context.n,
            "u": context.u,
            "z": context.z,
            "denominator": context.denominator,
            "height": analysis.height,
            "top_components": analysis.top_components,
            "coarea_slack": analysis.coarea_slack,
            "exceptional_skeleton_rank": rank,
            "skeleton_signature": _json(analysis.skeleton_signature),
        }
    )
    if rank == 1:
        exceptional_arc = next(arc for arc in analysis.arcs if not arc.standard)
        standard_count = len(analysis.arcs) - 1
        shifted = exceptional_arc.shifted_source
        expected_A = 1 << (context.n - 3 * standard_count)
        expected_B = 3 ** (context.u - 2 * standard_count)
        if (exceptional_arc.dyadic, exceptional_arc.ternary) != (expected_A, expected_B):
            raise ArithmeticError("rank-one exceptional multipliers failed the full-product reconstruction")
        record.update(
            {
                "rank_one_standard_count": standard_count,
                "rank_one_exceptional_A": exceptional_arc.dyadic,
                "rank_one_exceptional_B": exceptional_arc.ternary,
                "rank_one_exceptional_source": exceptional_arc.source,
                "rank_one_shifted_source": shifted,
                "rank_one_residue_mod_D": shifted % context.denominator,
                "rank_one_residue_mod_4D": shifted % (4 * context.denominator),
                "rank_one_positive_full_pin": int(shifted > 0 and shifted % (4 * context.denominator) == 0),
            }
        )
    elif rank == 2:
        first, second = analysis.skeleton_blocks
        numerator_y1 = second.ternary * first.source + first.dyadic * second.source
        numerator_y2 = second.dyadic * first.source + first.ternary * second.source
        if first.dyadic * second.dyadic != 1 << context.n:
            raise ArithmeticError("rank-two dyadic products do not recover the row")
        if first.ternary * second.ternary != 3**context.u:
            raise ArithmeticError("rank-two ternary products do not recover the row")
        modulus = 4 * context.denominator
        record.update(
            {
                "rank_two_A1": first.dyadic,
                "rank_two_B1": first.ternary,
                "rank_two_q1": first.source,
                "rank_two_A2": second.dyadic,
                "rank_two_B2": second.ternary,
                "rank_two_q2": second.source,
                "rank_two_numerator_y1": numerator_y1,
                "rank_two_numerator_y2": numerator_y2,
                "rank_two_residue_y1_mod_4D": numerator_y1 % modulus,
                "rank_two_residue_y2_mod_4D": numerator_y2 % modulus,
                "rank_two_positive_full_pin": int(
                    numerator_y1 > 0
                    and numerator_y2 > 0
                    and numerator_y1 % modulus == 0
                    and numerator_y2 % modulus == 0
                ),
            }
        )
    return record


def _profile_record(profile: Profile, analysis: BridgeAnalysis) -> dict[str, object]:
    arcs = analysis.arcs
    return {
        "schema_version": SCHEMA_VERSION,
        "input_ordinal": profile.ordinal,
        "n": profile.context.n,
        "u": profile.context.u,
        "z": profile.context.z,
        "denominator": profile.context.denominator,
        "height": analysis.height,
        "top_components": analysis.top_components,
        "coarea_slack": analysis.coarea_slack,
        "rise_count": analysis.rise_count,
        "unused_one_count": analysis.unused_one_count,
        "component_counts": _json(analysis.component_counts),
        "top_arc_count": len(arcs),
        "standard_arc_count": sum(arc.standard for arc in arcs),
        "exceptional_arc_count": analysis.exceptional_rank,
        "cross_exceptional_count": sum(arc.reason == "cross_hminus1" for arc in arcs),
        "unused_one_exceptional_count": sum(arc.reason == "unused_one" for arc in arcs),
        "standard_run_lengths": _json(analysis.standard_run_lengths),
        "maximum_standard_run": max(analysis.standard_run_lengths, default=0),
        "exceptional_skeleton_rank": analysis.exceptional_rank,
        "skeleton_signature": _json(analysis.skeleton_signature),
        "full_zero": int(profile.full_zero),
        "structural_falsifier_count": len(analysis.falsifiers),
    }


def _arc_record(profile: Profile, analysis: BridgeAnalysis, arc: Arc) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "input_ordinal": profile.ordinal,
        "n": profile.context.n,
        "u": profile.context.u,
        "height": analysis.height,
        "coarea_slack": analysis.coarea_slack,
        "arc_index": arc.index,
        "start": arc.start,
        "stop": arc.stop,
        "temporal_length": len(arc.phases),
        "dyadic_exponent": arc.dyadic_exponent,
        "ternary_exponent": len(arc.phases),
        "dyadic_coefficient": arc.dyadic,
        "ternary_coefficient": arc.ternary,
        "first_return_source": arc.source,
        "increment_word": arc.increment_word,
        "codistance_word": arc.codistance_word,
        "standard": int(arc.standard),
        "exceptional_reason": arc.reason,
        "charge_phase": "" if arc.charge_phase is None else arc.charge_phase,
        "source_hminus1_component": arc.source_component,
        "target_hminus1_component": arc.target_component,
    }


def _summary(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# CTF Exceptional-Skeleton Exact Scan

Date: 2026-07-30
Status: {metadata["status"]}
Schema: `{SCHEMA_VERSION}`

- profile input: `{metadata["input_path"]}`
- verified profile SHA-256: `{metadata["input_sha256"]}`
- Green-pair input: `{metadata["pair_input_path"]}`
- verified Green-pair SHA-256: `{metadata["pair_input_sha256"]}`
- profiles validated: `{metadata["profiles_validated"]}`
- top arcs written: `{metadata["top_arcs_written"]}`
- standard arcs: `{metadata["standard_arcs"]}`
- exceptional arcs: `{metadata["exceptional_arcs"]}`
- structural falsifiers: `{metadata["structural_falsifiers"]}`
- rank-one profiles: `{metadata["rank_one_profiles"]}`
- rank-one positive full pins: `{metadata["rank_one_positive_full_pins"]}`
- rank-two profiles: `{metadata["rank_two_profiles"]}`
- rank-two positive full pins: `{metadata["rank_two_positive_full_pins"]}`
- full-zero eligible profiles: `{metadata["full_zero_profiles"]}`
- Green pairs classified: `{metadata["green_pairs_classified"]}`
- profile rows: [`{paths.profiles.name}`]({paths.profiles.name})
- arc rows: [`{paths.arcs.name}`]({paths.arcs.name})
- low-rank rows: [`{paths.rank12.name}`]({paths.rank12.name})
- Green-pair classifications: [`{paths.green_pairs.name}`]({paths.green_pairs.name})
- strata: [`{paths.strata.name}`]({paths.strata.name})
- signature counts: [`{paths.signatures.name}`]({paths.signatures.name})
- mathematical falsifiers: [`{paths.falsifiers.name}`]({paths.falsifiers.name})
- integrity failures: [`{paths.failures.name}`]({paths.failures.name})
- checkpoint: [`{paths.checkpoint.name}`]({paths.checkpoint.name})
- metadata: [`{paths.metadata.name}`]({paths.metadata.name})
- log: `{metadata["log_path"]}`
- detached session: `{metadata["session_name"]}`
- status command: `screen -ls | grep {metadata["session_name"]}`
- command: `{metadata["command"]}`

All arithmetic in the structural, contraction, and full-modulus pin fields
is exact Python integer arithmetic. The E1 corpus contains no nonzero
full-zero profile, so orbit-amplitude predicates have
`{metadata["full_zero_profiles"]}` eligible records and are not counted as
finite passes when this number is zero. The Green section only classifies
the already established E15 pairs by endpoint skeleton.
"""


def _checkpoint(
    *,
    metadata: dict[str, object],
    paths: OutputPaths,
    handles: Sequence[object],
    event_handle: object,
    event: str,
) -> None:
    _durable_flush(handles)
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    _write_json_atomic(paths.checkpoint, metadata)
    _write_json_atomic(paths.metadata, metadata)
    _write_text_atomic(paths.summary, _summary(metadata, paths))
    event_handle.write(
        _json(
            {
                "schema_version": SCHEMA_VERSION,
                "event": event,
                "stage": metadata["stage"],
                "unix_time": time.time(),
                "profiles_validated": metadata["profiles_validated"],
                "green_pairs_classified": metadata["green_pairs_classified"],
                "top_arcs_written": metadata["top_arcs_written"],
                "structural_falsifiers": metadata["structural_falsifiers"],
            }
        )
        + "\n"
    )
    event_handle.flush()
    os.fsync(event_handle.fileno())


def _check_profile_headers(reader: csv.DictReader) -> None:
    fields = set(reader.fieldnames or ())
    missing = REQUIRED_INPUT_FIELDS - fields
    if missing:
        raise ValueError(f"profile input is missing fields: {sorted(missing)}")


def _check_pair_headers(reader: csv.DictReader) -> None:
    fields = set(reader.fieldnames or ())
    missing = PAIR_REQUIRED_FIELDS - fields
    if missing:
        raise ValueError(f"pair input is missing fields: {sorted(missing)}")


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    input_path: Path,
    expected_sha256: str,
    pair_input_path: Path,
    expected_pair_sha256: str,
    output_prefix: Path,
    expected_records: int,
    expected_pairs: int,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    deferred_signal: DeferredSignal | None = None,
) -> dict[str, object]:
    """Run the complete frozen profile and Green-pair scan."""
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint cadence must be positive")
    input_hash = _sha256(input_path)
    pair_hash = _sha256(pair_input_path)
    if input_hash != expected_sha256:
        raise ValueError(f"profile SHA-256 mismatch: expected {expected_sha256}, found {input_hash}")
    if pair_hash != expected_pair_sha256:
        raise ValueError(f"pair SHA-256 mismatch: expected {expected_pair_sha256}, found {pair_hash}")

    contexts = {row: _row_context(*row) for row in EXPECTED_ROWS}
    paths = _paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "stage": "profiles",
        "started_unix": time.time(),
        "elapsed_seconds": 0.0,
        "input_path": str(input_path),
        "input_sha256": input_hash,
        "pair_input_path": str(pair_input_path),
        "pair_input_sha256": pair_hash,
        "expected_records": expected_records,
        "expected_pairs": expected_pairs,
        "profiles_validated": 0,
        "top_arcs_written": 0,
        "standard_arcs": 0,
        "exceptional_arcs": 0,
        "structural_falsifiers": 0,
        "rank_one_profiles": 0,
        "rank_one_positive_full_pins": 0,
        "rank_two_profiles": 0,
        "rank_two_positive_full_pins": 0,
        "full_zero_profiles": 0,
        "green_pairs_classified": 0,
        "same_skeleton_green_pairs": 0,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    strata: dict[tuple[int, ...], Counter[str]] = defaultdict(Counter)
    signatures: Counter[tuple[object, ...]] = Counter()

    with (
        paths.profiles.open("x", newline="", encoding="utf-8") as profile_handle,
        paths.arcs.open("x", newline="", encoding="utf-8") as arc_handle,
        paths.rank12.open("x", newline="", encoding="utf-8") as rank_handle,
        paths.green_pairs.open("x", newline="", encoding="utf-8") as pair_handle,
        paths.strata.open("x", newline="", encoding="utf-8") as stratum_handle,
        paths.signatures.open("x", newline="", encoding="utf-8") as signature_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
        paths.falsifiers.open("x", encoding="utf-8") as falsifier_handle,
        paths.failures.open("x", encoding="utf-8") as failure_handle,
    ):
        profile_writer = csv.DictWriter(profile_handle, fieldnames=PROFILE_FIELDS)
        arc_writer = csv.DictWriter(arc_handle, fieldnames=ARC_FIELDS)
        rank_writer = csv.DictWriter(rank_handle, fieldnames=RANK_FIELDS)
        pair_writer = csv.DictWriter(pair_handle, fieldnames=PAIR_FIELDS)
        stratum_writer = csv.DictWriter(stratum_handle, fieldnames=STRATUM_FIELDS)
        signature_writer = csv.DictWriter(signature_handle, fieldnames=SIGNATURE_FIELDS)
        for writer in (
            profile_writer,
            arc_writer,
            rank_writer,
            pair_writer,
            stratum_writer,
            signature_writer,
        ):
            writer.writeheader()
        streaming_handles = (
            profile_handle,
            arc_handle,
            rank_handle,
            pair_handle,
            falsifier_handle,
            failure_handle,
        )
        _checkpoint(
            metadata=metadata,
            paths=paths,
            handles=streaming_handles,
            event_handle=event_handle,
            event="started",
        )
        try:
            seen_rows: set[tuple[int, int]] = set()
            last_progress = time.time()
            with _open_csv(input_path) as input_handle:
                reader = csv.DictReader(input_handle)
                _check_profile_headers(reader)
                for scanned, raw in enumerate(reader, start=1):
                    row = int(raw["n"]), int(raw["u"])
                    if row not in contexts:
                        raise ValueError(f"unexpected profile row {row}")
                    context = contexts[row]
                    profile = validate_profile(raw, expected_ordinal=scanned, context=context)
                    analysis = analyze_bridge(profile.bridge, context)
                    seen_rows.add(row)
                    profile_writer.writerow(_profile_record(profile, analysis))
                    for arc in analysis.arcs:
                        arc_writer.writerow(_arc_record(profile, analysis, arc))
                    for falsifier in analysis.falsifiers:
                        falsifier_handle.write(
                            _json(
                                {
                                    "schema_version": SCHEMA_VERSION,
                                    "input_ordinal": profile.ordinal,
                                    "n": context.n,
                                    "u": context.u,
                                    "bridge": list(profile.bridge),
                                    **falsifier,
                                }
                            )
                            + "\n"
                        )
                    rank_data: dict[str, object] | None = None
                    if analysis.exceptional_rank in {1, 2}:
                        rank_data = rank_record(profile, analysis, context)
                        rank_writer.writerow(rank_data)

                    standard_count = sum(arc.standard for arc in analysis.arcs)
                    cross_count = sum(arc.reason == "cross_hminus1" for arc in analysis.arcs)
                    same_count = sum(arc.reason == "unused_one" for arc in analysis.arcs)
                    stratum_key = (
                        context.n,
                        context.u,
                        analysis.height,
                        analysis.top_components,
                        analysis.coarea_slack,
                        analysis.exceptional_rank,
                    )
                    counts = strata[stratum_key]
                    counts["profiles"] += 1
                    counts["top_arcs"] += len(analysis.arcs)
                    counts["standard_arcs"] += standard_count
                    counts["exceptional_arcs"] += analysis.exceptional_rank
                    counts["cross_exceptional_arcs"] += cross_count
                    counts["unused_one_exceptional_arcs"] += same_count
                    counts["maximum_standard_run"] = max(
                        counts["maximum_standard_run"],
                        max(analysis.standard_run_lengths, default=0),
                    )
                    counts["full_zero_profiles"] += int(profile.full_zero)
                    signature_key = (*stratum_key, _json(analysis.skeleton_signature))
                    signatures[signature_key] += 1

                    metadata["profiles_validated"] = scanned
                    metadata["top_arcs_written"] = int(metadata["top_arcs_written"]) + len(analysis.arcs)
                    metadata["standard_arcs"] = int(metadata["standard_arcs"]) + standard_count
                    metadata["exceptional_arcs"] = int(metadata["exceptional_arcs"]) + analysis.exceptional_rank
                    metadata["structural_falsifiers"] = int(metadata["structural_falsifiers"]) + len(
                        analysis.falsifiers
                    )
                    metadata["full_zero_profiles"] = int(metadata["full_zero_profiles"]) + int(profile.full_zero)
                    if analysis.exceptional_rank == 1:
                        metadata["rank_one_profiles"] = int(metadata["rank_one_profiles"]) + 1
                        pin = int(rank_data["rank_one_positive_full_pin"]) if rank_data is not None else 0
                        metadata["rank_one_positive_full_pins"] = int(metadata["rank_one_positive_full_pins"]) + pin
                        counts["rank_one_positive_full_pins"] += pin
                    elif analysis.exceptional_rank == 2:
                        metadata["rank_two_profiles"] = int(metadata["rank_two_profiles"]) + 1
                        pin = int(rank_data["rank_two_positive_full_pin"]) if rank_data is not None else 0
                        metadata["rank_two_positive_full_pins"] = int(metadata["rank_two_positive_full_pins"]) + pin
                        counts["rank_two_positive_full_pins"] += pin

                    if deferred_signal is not None and deferred_signal.signal_name:
                        metadata["status"] = f"stopped / partial after {deferred_signal.signal_name}"
                        metadata["stage"] = "profiles:signal_stop"
                        _checkpoint(
                            metadata=metadata,
                            paths=paths,
                            handles=streaming_handles,
                            event_handle=event_handle,
                            event="signal_stop",
                        )
                        return metadata
                    now = time.time()
                    if scanned % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                        _checkpoint(
                            metadata=metadata,
                            paths=paths,
                            handles=streaming_handles,
                            event_handle=event_handle,
                            event="profile_checkpoint",
                        )
                        print(
                            f"[exceptional-skeleton] profiles={scanned} "
                            f"arcs={metadata['top_arcs_written']} "
                            f"exceptional={metadata['exceptional_arcs']} "
                            f"falsifiers={metadata['structural_falsifiers']} "
                            f"elapsed={now - float(metadata['started_unix']):.1f}s",
                            flush=True,
                        )
                        last_progress = now

            if int(metadata["profiles_validated"]) != expected_records:
                raise ValueError(
                    f"profile count mismatch: expected {expected_records}, found {metadata['profiles_validated']}"
                )
            if seen_rows != set(EXPECTED_ROWS):
                raise ValueError(f"profile row set mismatch: found {sorted(seen_rows)}")

            metadata["stage"] = "green_pairs"
            seen_pair_ids: set[str] = set()
            last_progress = time.time()
            with pair_input_path.open("r", newline="", encoding="utf-8") as input_handle:
                reader = csv.DictReader(input_handle)
                _check_pair_headers(reader)
                for pair_number, raw in enumerate(reader, start=1):
                    pair_id = raw["pair_id"]
                    if pair_id in seen_pair_ids:
                        raise ValueError(f"duplicate pair id {pair_id}")
                    seen_pair_ids.add(pair_id)
                    row = int(raw["n"]), int(raw["u"])
                    if row not in contexts:
                        raise ValueError(f"unexpected pair row {row}")
                    if raw["validation_ok"] != "1" or raw["validation_failures"] != "[]":
                        raise ValueError(f"pair {pair_id} failed its authoritative validation")
                    context = contexts[row]
                    left_bridge = _integer_tuple(raw["left_bridge"], field="left_bridge")
                    right_bridge = _integer_tuple(raw["right_bridge"], field="right_bridge")
                    left = analyze_bridge(left_bridge, context)
                    right = analyze_bridge(right_bridge, context)
                    left_height, right_height = int(raw["left_height"]), int(raw["right_height"])
                    if (left.height, right.height) != (left_height, right_height):
                        raise ValueError(f"pair {pair_id} height mismatch")
                    response_pattern = raw["response_sign_pattern"]
                    response_signs = set(response_pattern)
                    if len(response_signs) != 1 or not response_signs <= {"+", "-"}:
                        raise ValueError(f"pair {pair_id} is not one-signed in its authoritative record")
                    response_sign = next(iter(response_signs))
                    equal_height = int(left_height == right_height)
                    stored_equal_height = raw["m3_same_height"]
                    if stored_equal_height not in {"", "0", "1"}:
                        raise ValueError(f"pair {pair_id} has invalid m3_same_height flag")
                    same_signature = int(left.skeleton_signature == right.skeleton_signature)
                    pair_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "pair_id": pair_id,
                            "n": context.n,
                            "u": context.u,
                            "left_height": left.height,
                            "right_height": right.height,
                            "equal_native_height": equal_height,
                            "response_sign": response_sign,
                            "left_coarea_slack": left.coarea_slack,
                            "right_coarea_slack": right.coarea_slack,
                            "left_exceptional_rank": left.exceptional_rank,
                            "right_exceptional_rank": right.exceptional_rank,
                            "left_skeleton_signature": _json(left.skeleton_signature),
                            "right_skeleton_signature": _json(right.skeleton_signature),
                            "same_skeleton_signature": same_signature,
                        }
                    )
                    metadata["green_pairs_classified"] = pair_number
                    metadata["same_skeleton_green_pairs"] = int(metadata["same_skeleton_green_pairs"]) + same_signature

                    if deferred_signal is not None and deferred_signal.signal_name:
                        metadata["status"] = f"stopped / partial after {deferred_signal.signal_name}"
                        metadata["stage"] = "green_pairs:signal_stop"
                        _checkpoint(
                            metadata=metadata,
                            paths=paths,
                            handles=streaming_handles,
                            event_handle=event_handle,
                            event="signal_stop",
                        )
                        return metadata
                    now = time.time()
                    if pair_number % min(checkpoint_every, 500) == 0 or now - last_progress >= progress_seconds:
                        _checkpoint(
                            metadata=metadata,
                            paths=paths,
                            handles=streaming_handles,
                            event_handle=event_handle,
                            event="pair_checkpoint",
                        )
                        print(
                            f"[exceptional-skeleton-pairs] pairs={pair_number} "
                            f"same_signature={metadata['same_skeleton_green_pairs']} "
                            f"elapsed={now - float(metadata['started_unix']):.1f}s",
                            flush=True,
                        )
                        last_progress = now

            if int(metadata["green_pairs_classified"]) != expected_pairs:
                raise ValueError(
                    f"pair count mismatch: expected {expected_pairs}, found {metadata['green_pairs_classified']}"
                )

            metadata["stage"] = "aggregates"
            for key, counts in sorted(strata.items()):
                n, u, height, top_components, slack, rank = key
                stratum_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": n,
                        "u": u,
                        "height": height,
                        "top_components": top_components,
                        "coarea_slack": slack,
                        "exceptional_rank": rank,
                        **{field: counts[field] for field in STRATUM_FIELDS[7:]},
                    }
                )
            for key, count in sorted(signatures.items()):
                n, u, height, top_components, slack, rank, signature = key
                signature_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": n,
                        "u": u,
                        "height": height,
                        "top_components": top_components,
                        "coarea_slack": slack,
                        "exceptional_rank": rank,
                        "skeleton_signature": signature,
                        "profiles": count,
                    }
                )

            metadata["status"] = "complete"
            metadata["stage"] = "complete"
            _checkpoint(
                metadata=metadata,
                paths=paths,
                handles=(
                    *streaming_handles,
                    stratum_handle,
                    signature_handle,
                ),
                event_handle=event_handle,
                event="complete",
            )
            print(
                f"[exceptional-skeleton-complete] profiles={metadata['profiles_validated']} "
                f"arcs={metadata['top_arcs_written']} "
                f"falsifiers={metadata['structural_falsifiers']} "
                f"pairs={metadata['green_pairs_classified']} "
                f"elapsed={metadata['elapsed_seconds']:.1f}s",
                flush=True,
            )
            return metadata
        except Exception as error:
            failure_handle.write(
                _json(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "error_type": type(error).__name__,
                        "error": str(error),
                        "stage": metadata["stage"],
                        "profiles_validated": metadata["profiles_validated"],
                        "green_pairs_classified": metadata["green_pairs_classified"],
                    }
                )
                + "\n"
            )
            metadata["status"] = "failed"
            metadata["stage"] = "failed"
            _checkpoint(
                metadata=metadata,
                paths=paths,
                handles=streaming_handles,
                event_handle=event_handle,
                event="failed",
            )
            raise


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=PINNED_INPUT)
    parser.add_argument("--expected-sha256", default=PINNED_SHA256)
    parser.add_argument("--pair-input", type=Path, default=PINNED_PAIR_INPUT)
    parser.add_argument("--expected-pair-sha256", default=PINNED_PAIR_SHA256)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_exceptional_skeleton_20260730"),
    )
    parser.add_argument("--expected-records", type=int, default=EXPECTED_RECORDS)
    parser.add_argument("--expected-pairs", type=int, default=EXPECTED_PAIRS)
    parser.add_argument("--checkpoint-every", type=int, default=5_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", default="ctf-exc-skel-20260730")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_exceptional_skeleton_20260730.log"),
    )
    parser.add_argument("--command", default="")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    deferred = DeferredSignal()
    signal.signal(signal.SIGINT, deferred.request)
    signal.signal(signal.SIGTERM, deferred.request)
    command = args.command or " ".join((sys.executable, *sys.argv))
    run_probe(
        input_path=args.input,
        expected_sha256=args.expected_sha256,
        pair_input_path=args.pair_input,
        expected_pair_sha256=args.expected_pair_sha256,
        output_prefix=args.output_prefix,
        expected_records=args.expected_records,
        expected_pairs=args.expected_pairs,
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
