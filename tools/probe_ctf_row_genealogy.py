#!/usr/bin/env python3
"""Probe exact continued-fraction row genealogy and bounded CTF carry transport.

The probe is deliberately row-local and family-bounded.  It verifies a frozen
Christoffel parent concatenation, rebases prefix-extrema blocks in child
coordinates, enumerates only the height-zero and legal height-one singleton
profiles, and compares parent/child debt states through a fixed finite depth.
It does not enumerate the legal-profile population or close modular cycles.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import shlex
import signal
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.christoffel import ordered_christoffel_grammar_trace  # noqa: E402
from collatz.explainers.rotation import cf_parent  # noqa: E402
from tools.probe_adversarial_admissibility_deficit import (  # noqa: E402
    mechanical_increments,
)
from tools.probe_ctf_root_phase_transport import (  # noqa: E402
    canonical_root,
    character,
    gap_word,
    physical_reroot_transport,
    profile_source,
)
from tools.probe_ctf_scale_orbits import (  # noqa: E402
    class_order,
    debt_step,
    reconstruct_source,
)

Vector = tuple[int, ...]
Rows = tuple[tuple[int, int], ...]

SCHEMA_VERSION = "ctf-row-genealogy-first-pass-v2"
DEFAULT_CHILDREN: Rows = ((65, 41), (100, 63))
DEFAULT_DEBT_DEPTH = 8
PROJECT_ROOT = Path(__file__).resolve().parents[1]
LEDGER_PATH = PROJECT_ROOT / (
    "docs/research/integer-admissibility/descent-completion/cap-tower-first-return/work/cap-tower-first-return-work-03.md"
)
TEST_PATH = PROJECT_ROOT / "tests/test_probe_ctf_row_genealogy.py"
RUNTIME_WARNING_SECONDS = 120.0
OUTPUT_WARNING_BYTES = 50 * 1024 * 1024
PROTOCOL_SPEC: dict[str, object] = {
    "children": DEFAULT_CHILDREN,
    "debt_depth": DEFAULT_DEBT_DEPTH,
    "word_prediction": "literal lower-parent then upper-parent at phase zero",
    "determinant_composition": "2^n_upper * D_lower + 3^u_lower * D_upper",
    "centered_leaf_rebase": "u_child * gamma_t - z_child",
    "expected_baseline_block_totals": (-1, 1),
    "profile_family": "height zero plus every legal height-one singleton",
    "lift": "zero-pad parent indexed levels at the declared child block offset",
    "carry_comparison": "standalone parent versus child block restriction through depth 8",
    "carry_falsification": "mismatch outside the last B parent phases at depth B",
    "excluded": (
        "profile-population enumeration",
        "modular cycle closure",
        "cross-cokernel residue identification",
        "fitted grammar",
        "universal M7 claim",
    ),
}


class ProbeInvariantError(ArithmeticError):
    """Raised when a preregistered exact genealogy check fails."""


class ProbeSignalInterruption(InterruptedError):
    """Raised at a durable record boundary after a termination signal."""

    def __init__(self, signum: int) -> None:
        self.signum = signum
        self.signal_name = signal.Signals(signum).name
        super().__init__(f"received {self.signal_name}")


@dataclass(frozen=True)
class PrefixSummary:
    """Constant-dimensional inclusive-prefix extrema summary."""

    length: int
    total: int
    low: int
    high: int
    arg_high: int

    def as_dict(self) -> dict[str, int]:
        return {
            "length": self.length,
            "total": self.total,
            "low": self.low,
            "high": self.high,
            "arg_high": self.arg_high,
        }


IDENTITY_SUMMARY = PrefixSummary(0, 0, 0, 0, 0)


@dataclass(frozen=True)
class RowSpec:
    """One coprime binary-strip row with its lower-mechanical clock."""

    n: int
    u: int
    z: int
    determinant: int
    increments: Vector

    @property
    def key(self) -> tuple[int, int]:
        return self.n, self.u


@dataclass(frozen=True)
class Genealogy:
    """One child and its ordered determinant-one Farey parents."""

    child: RowSpec
    lower: RowSpec
    upper: RowSpec


def canonical_json_bytes(value: object) -> bytes:
    return json.dumps(value, separators=(",", ":"), sort_keys=True).encode("utf-8")


def payload_sha256(value: object) -> str:
    return hashlib.sha256(canonical_json_bytes(value)).hexdigest()


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def summarize(values: Sequence[int]) -> PrefixSummary:
    """Return the earliest-maximum prefix-extrema summary."""
    total = 0
    low = 0
    high = 0
    arg_high = 0
    for index, value in enumerate(values, start=1):
        total += int(value)
        low = min(low, total)
        if total > high:
            high = total
            arg_high = index
    return PrefixSummary(len(values), total, low, high, arg_high)


def combine(left: PrefixSummary, right: PrefixSummary) -> PrefixSummary:
    """Compose summaries, retaining the earliest maximum on a tie."""
    right_high = left.total + right.high
    if left.high >= right_high:
        high = left.high
        arg_high = left.arg_high
    else:
        high = right_high
        arg_high = left.length + right.arg_high
    return PrefixSummary(
        length=left.length + right.length,
        total=left.total + right.total,
        low=min(left.low, left.total + right.low),
        high=high,
        arg_high=arg_high,
    )


def parse_rows(value: str) -> Rows:
    """Parse a comma-separated ``n:u`` row list."""
    rows: list[tuple[int, int]] = []
    for raw_item in value.split(","):
        item = raw_item.strip()
        if not item:
            continue
        pieces = item.split(":")
        if len(pieces) != 2:
            raise argparse.ArgumentTypeError(f"invalid row {item!r}; expected n:u")
        try:
            n, u = (int(piece) for piece in pieces)
        except ValueError as error:
            raise argparse.ArgumentTypeError(f"invalid row {item!r}; expected integers") from error
        rows.append((n, u))
    if not rows:
        raise argparse.ArgumentTypeError("at least one child row is required")
    if len(set(rows)) != len(rows):
        raise argparse.ArgumentTypeError("child rows must be distinct")
    return tuple(rows)


def make_row(n: int, u: int) -> RowSpec:
    """Construct and validate one coprime row in the binary increment strip."""
    if not (u >= 2 and u < n < 2 * u):
        raise ValueError("row must satisfy u >= 2 and u < n < 2u")
    if math.gcd(n, u) != 1:
        raise ValueError("row must be coprime")
    z = n - u
    increments = tuple(mechanical_increments(u, z))
    if len(increments) != u or sum(increments) != z or any(value not in (0, 1) for value in increments):
        raise ProbeInvariantError("lower-mechanical increment construction failed")
    determinant = 2**n - 3**u
    if determinant == 0 or determinant % 2 == 0:
        raise ProbeInvariantError("row determinant must be nonzero and odd")
    return RowSpec(
        n=n,
        u=u,
        z=z,
        determinant=determinant,
        increments=increments,
    )


def farey_genealogy(n: int, u: int) -> Genealogy:
    """Return the child and its lower/upper determinant-one parents."""
    child = make_row(n, u)
    parent_n, parent_u = cf_parent(n, u)
    candidates = (
        make_row(parent_n, parent_u),
        make_row(n - parent_n, u - parent_u),
    )
    lower, upper = sorted(candidates, key=lambda row: Fraction(row.n, row.u))
    if (lower.n + upper.n, lower.u + upper.u) != child.key:
        raise ProbeInvariantError("Farey parents do not sum to the child")
    farey_determinant = upper.n * lower.u - lower.n * upper.u
    if farey_determinant != 1:
        raise ProbeInvariantError("ordered Farey determinant is not one")
    return Genealogy(child=child, lower=lower, upper=upper)


def relative_defect(row: RowSpec) -> Fraction:
    return Fraction(row.determinant, 2**row.n)


def fraction_payload(value: Fraction) -> dict[str, str]:
    return {
        "numerator": str(value.numerator),
        "denominator": str(value.denominator),
    }


def row_payload(row: RowSpec) -> dict[str, object]:
    modulus = abs(row.determinant)
    return {
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "gcd_n_u": math.gcd(row.n, row.u),
        "determinant": str(row.determinant),
        "determinant_sign": 1 if row.determinant > 0 else -1,
        "determinant_bit_length": modulus.bit_length(),
        "relative_defect": fraction_payload(relative_defect(row)),
        "relative_defect_float": f"{float(relative_defect(row)):.17g}",
        "increments": list(row.increments),
        "increment_sha256": payload_sha256(list(row.increments)),
    }


def centered_leaves(gap: Sequence[int], *, u: int, z: int) -> Vector:
    return tuple(u * int(value) - z for value in gap)


def genealogy_record(genealogy: Genealogy) -> dict[str, object]:
    """Build and validate one frozen row-level genealogy record."""
    child = genealogy.child
    lower = genealogy.lower
    upper = genealogy.upper
    concatenated = lower.increments + upper.increments
    word_exact = concatenated == child.increments

    determinant_left_term = 2**upper.n * lower.determinant
    determinant_right_term = 3**lower.u * upper.determinant
    determinant_composed = determinant_left_term + determinant_right_term
    determinant_exact = determinant_composed == child.determinant

    lower_defect = relative_defect(lower)
    upper_defect = relative_defect(upper)
    composed_defect = lower_defect + upper_defect - lower_defect * upper_defect
    defect_exact = composed_defect == relative_defect(child)

    baseline_leaves = centered_leaves(child.increments, u=child.u, z=child.z)
    lower_leaves = baseline_leaves[: lower.u]
    upper_leaves = baseline_leaves[lower.u :]
    lower_summary = summarize(lower_leaves)
    upper_summary = summarize(upper_leaves)
    direct_summary = summarize(baseline_leaves)
    composed_summary = combine(lower_summary, upper_summary)
    summary_exact = direct_summary == composed_summary
    unit_seam_exact = lower_summary.total == -1 and upper_summary.total == 1

    trace = ordered_christoffel_grammar_trace(child.u, child.z)
    terminal = trace[-1]
    terminal_pairs = (
        (terminal.left_length, terminal.left_ones),
        (terminal.right_length, terminal.right_ones),
    )
    expected_pairs = (lower.key, upper.key)
    trace_exact = terminal_pairs == expected_pairs

    absolute_terms = abs(determinant_left_term) + abs(determinant_right_term)
    cancellation_condition = Fraction(absolute_terms, abs(child.determinant))

    checks = {
        "parent_sum_exact": (lower.n + upper.n, lower.u + upper.u) == child.key,
        "farey_determinant_exact": upper.n * lower.u - lower.n * upper.u == 1,
        "literal_word_concatenation_exact": word_exact,
        "ordered_grammar_terminal_exact": trace_exact,
        "determinant_composition_exact": determinant_exact,
        "relative_defect_composition_exact": defect_exact,
        "rebased_summary_composition_exact": summary_exact,
        "unit_seam_totals_exact": unit_seam_exact,
    }
    failed = tuple(name for name, passed in checks.items() if not passed)
    if failed:
        raise ProbeInvariantError(f"row genealogy checks failed for {child.key}: {failed}")

    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "row_genealogy",
        "child": row_payload(child),
        "lower_parent": row_payload(lower),
        "upper_parent": row_payload(upper),
        "ordered_farey_determinant": 1,
        "word_prediction": {
            "rule": "literal_lower_then_upper_at_phase_zero",
            "concatenated_increment_sha256": payload_sha256(list(concatenated)),
            "rotation": 0,
        },
        "ordered_grammar": {
            "unit_steps": len(trace),
            "terminal_left": list(terminal_pairs[0]),
            "terminal_right": list(terminal_pairs[1]),
        },
        "determinant_composition": {
            "left_term": str(determinant_left_term),
            "right_term": str(determinant_right_term),
            "sum": str(determinant_composed),
            "cancellation_condition": fraction_payload(cancellation_condition),
            "cancellation_condition_float": f"{float(cancellation_condition):.17g}",
        },
        "relative_defect_composition": {
            "lower": fraction_payload(lower_defect),
            "upper": fraction_payload(upper_defect),
            "composed": fraction_payload(composed_defect),
        },
        "child_rebased_baseline_blocks": {
            "leaf_rule": "u_child * gamma_t - z_child",
            "lower": lower_summary.as_dict(),
            "upper": upper_summary.as_dict(),
            "composed": composed_summary.as_dict(),
            "direct": direct_summary.as_dict(),
        },
        "checks": checks,
    }


def first_legality_failure(increments: Sequence[int], levels: Sequence[int]) -> int | None:
    """Return the first cyclic bridge-legality failure, if any."""
    if len(increments) != len(levels) or not levels or min(levels) < 0 or min(levels) != 0:
        return -1
    size = len(levels)
    for phase, increment in enumerate(increments):
        if int(levels[(phase + 1) % size]) > int(levels[phase]) + int(increment):
            return phase
    return None


def singleton_phases(row: RowSpec) -> tuple[int, ...]:
    """Return every legal height-one singleton phase."""
    phases = tuple(phase for phase in range(row.u) if row.increments[(phase - 1) % row.u] == 1)
    if len(phases) != row.z:
        raise ProbeInvariantError(f"singleton count does not equal z on {row.key}")
    for phase in phases:
        levels = tuple(int(index == phase) for index in range(row.u))
        if first_legality_failure(row.increments, levels) is not None:
            raise ProbeInvariantError(f"declared singleton is not legal on {row.key} at {phase}")
    return phases


def debt_trace(row: RowSpec, source: Sequence[int], *, depth: int) -> dict[str, object]:
    """Return an exact bounded modular-debt trace with validation flags."""
    if depth < 0:
        raise ValueError("debt depth must be nonnegative")
    modulus = abs(row.determinant)
    initial = tuple(int(value) for value in source)
    initial_residue = character(row.increments, initial) % modulus
    states = [initial]
    bits: list[Vector] = []
    state = initial
    class_shadow_exact = True
    for scale in range(depth):
        emitted, state = debt_step(row.increments, state)
        bits.append(emitted)
        states.append(state)
        observed_residue = character(row.increments, state) % modulus
        expected_residue = pow(2, -(scale + 1), modulus) * initial_residue % modulus
        class_shadow_exact &= observed_residue == expected_residue
    reconstruction_exact = reconstruct_source(row.increments, bits, states[-1]) == initial
    if not class_shadow_exact or not reconstruction_exact:
        raise ProbeInvariantError(f"bounded debt validation failed on {row.key}")
    return {
        "depth": depth,
        "states": [list(item) for item in states],
        "bits": [list(item) for item in bits],
        "initial_residue": str(initial_residue),
        "class_shadow_exact": class_shadow_exact,
        "source_reconstruction_exact": reconstruction_exact,
    }


def _post_height_bounds_exact(
    row: RowSpec,
    trace: Mapping[str, object],
    *,
    height: int,
) -> tuple[bool, int | None]:
    raw_states = trace["states"]
    if not isinstance(raw_states, list):
        raise TypeError("debt trace states are malformed")
    first_bounded: int | None = None
    all_required = True
    for depth, raw_state in enumerate(raw_states):
        if depth <= height:
            continue
        state = tuple(int(value) for value in raw_state)
        bounded = all(-3 <= value <= 3 for value in state) and all(
            value >= -1 for value, increment in zip(state, row.increments, strict=True) if increment == 0
        )
        all_required &= bounded
        if bounded and first_bounded is None:
            first_bounded = depth
    return all_required, first_bounded


def profile_record(
    row: RowSpec,
    *,
    phase: int | None,
    debt_depth: int,
    roles: Sequence[str],
    block_split: int | None = None,
) -> tuple[dict[str, object], dict[str, object]]:
    """Return one exact profile record and its reusable internal data."""
    levels = tuple(0 if phase is None else int(index == phase) for index in range(row.u))
    indexed_height = max(levels)
    gap = gap_word(row.increments, levels)
    root = canonical_root(row.increments, levels)
    if root.inverse_levels != levels:
        raise ProbeInvariantError(f"CTF-R8a inverse failed on {row.key} phase={phase}")
    leaves = centered_leaves(gap, u=row.u, z=row.z)
    summary = summarize(leaves)
    if summary.arg_high != root.root_shift:
        raise ProbeInvariantError(f"prefix root disagrees on {row.key} phase={phase}")
    block_payload: dict[str, object] | None = None
    if block_split is not None:
        if not 0 < block_split < row.u:
            raise ValueError("child block split must be internal to the row")
        lower_summary = summarize(leaves[:block_split])
        upper_summary = summarize(leaves[block_split:])
        composed_summary = combine(lower_summary, upper_summary)
        if composed_summary != summary:
            raise ProbeInvariantError(f"child block summary disagrees on {row.key} phase={phase}")
        block_payload = {
            "split": block_split,
            "lower": lower_summary.as_dict(),
            "upper": upper_summary.as_dict(),
            "composed": composed_summary.as_dict(),
            "direct": summary.as_dict(),
            "exact": True,
        }

    indexed_source = profile_source(levels)
    rooted_source = profile_source(root.rooted_levels)
    modulus = abs(row.determinant)
    indexed_character = character(row.increments, indexed_source)
    rooted_character = character(row.increments, rooted_source)
    indexed_residue = indexed_character % modulus
    rooted_residue = rooted_character % modulus
    indexed_unit, scale_exponent, scale_unit, physical_unit = physical_reroot_transport(
        row.increments,
        levels,
        root,
        modulus,
    )
    physical_transport_exact = rooted_residue == physical_unit * indexed_residue % modulus
    if not physical_transport_exact:
        raise ProbeInvariantError(f"physical class transport failed on {row.key} phase={phase}")

    trace = debt_trace(row, indexed_source, depth=debt_depth)
    post_height_bounds_exact, first_bounded_depth = _post_height_bounds_exact(
        row,
        trace,
        height=indexed_height,
    )
    if not post_height_bounds_exact:
        raise ProbeInvariantError(f"post-height debt bounds failed on {row.key} phase={phase}")

    rooted_height = max(root.rooted_levels)
    record = {
        "schema_version": SCHEMA_VERSION,
        "record_type": "profile",
        "row": [row.n, row.u],
        "row_roles": sorted(set(roles)),
        "profile_family": "height_zero" if phase is None else "height_one_singleton",
        "singleton_phase": phase,
        "indexed_levels": list(levels),
        "indexed_height": indexed_height,
        "gap": list(gap),
        "centered_summary": summary.as_dict(),
        "child_rebased_blocks": block_payload,
        "root_shift": root.root_shift,
        "inverse_phase": root.inverse_phase,
        "rooted_gap": list(root.rooted_gap),
        "rooted_levels": list(root.rooted_levels),
        "rooted_height": rooted_height,
        "rooted_top_mask": [int(level == rooted_height) for level in root.rooted_levels],
        "indexed_source": list(indexed_source),
        "rooted_source": list(rooted_source),
        "arithmetic_scope": (
            "positive-D child/parent row"
            if row.determinant > 0
            else "odd-determinant recurrence only; no positive-Green claims"
        ),
        "indexed_character": str(indexed_character),
        "indexed_residue": str(indexed_residue),
        "indexed_class_order": str(class_order(modulus, indexed_residue)),
        "rooted_character": str(rooted_character),
        "rooted_residue": str(rooted_residue),
        "physical_transport": {
            "indexed_unit": str(indexed_unit),
            "scale_exponent": scale_exponent,
            "scale_unit": str(scale_unit),
            "physical_unit": str(physical_unit),
            "exact": physical_transport_exact,
        },
        "indexed_debt": trace,
        "post_height_bounds_exact": post_height_bounds_exact,
        "first_bounded_depth": first_bounded_depth,
    }
    internal = {
        "levels": levels,
        "source": indexed_source,
        "root_shift": root.root_shift,
        "rooted_height": rooted_height,
        "trace": trace,
        "indexed_residue": indexed_residue,
        "class_order": class_order(modulus, indexed_residue),
    }
    return record, internal


def mismatch_support(left: Sequence[int], right: Sequence[int]) -> tuple[int, ...]:
    if len(left) != len(right):
        raise ValueError("mismatch vectors have different lengths")
    return tuple(index for index, (a, b) in enumerate(zip(left, right, strict=True)) if int(a) != int(b))


def _trace_vectors(trace: Mapping[str, object], field: str) -> tuple[Vector, ...]:
    raw = trace[field]
    if not isinstance(raw, list):
        raise TypeError(f"trace field {field} is malformed")
    return tuple(tuple(int(value) for value in item) for item in raw)


def lift_record(
    genealogy: Genealogy,
    *,
    parent_name: str,
    phase: int | None,
    parent_internal: Mapping[str, object],
    debt_depth: int,
) -> dict[str, object]:
    """Compare one parent profile with its zero-padded child lift."""
    parent = genealogy.lower if parent_name == "lower" else genealogy.upper
    offset = 0 if parent_name == "lower" else genealogy.lower.u
    child = genealogy.child
    child_phase = None if phase is None else offset + phase
    embedded_levels = tuple(0 if child_phase is None else int(index == child_phase) for index in range(child.u))
    failure_phase = first_legality_failure(child.increments, embedded_levels)
    accepted = failure_phase is None
    seam_edges = ((genealogy.lower.u - 1) % child.u, child.u - 1)
    failure_at_seam = failure_phase in seam_edges if failure_phase is not None else False
    child_trace = debt_trace(
        child,
        profile_source(embedded_levels),
        depth=debt_depth,
    )

    parent_states = _trace_vectors(parent_internal["trace"], "states")
    child_states = _trace_vectors(child_trace, "states")
    parent_bits = _trace_vectors(parent_internal["trace"], "bits")
    child_bits = _trace_vectors(child_trace, "bits")

    state_comparisons: list[dict[str, object]] = []
    bit_comparisons: list[dict[str, object]] = []
    cone_exact = True
    for depth in range(debt_depth + 1):
        restricted = child_states[depth][offset : offset + parent.u]
        support = mismatch_support(parent_states[depth], restricted)
        cone_start = max(0, parent.u - depth)
        outside = tuple(index for index in support if index < cone_start)
        cone_exact &= not outside
        state_comparisons.append(
            {
                "depth": depth,
                "mismatch_support": list(support),
                "mismatch_count": len(support),
                "allowed_cone_start": cone_start,
                "outside_cone": list(outside),
                "maximum_seam_distance": (None if not support else max(parent.u - 1 - index for index in support)),
            }
        )
        if depth < debt_depth:
            restricted_bits = child_bits[depth][offset : offset + parent.u]
            bit_support = mismatch_support(parent_bits[depth], restricted_bits)
            bit_outside = tuple(index for index in bit_support if index < cone_start)
            cone_exact &= not bit_outside
            bit_comparisons.append(
                {
                    "depth": depth,
                    "mismatch_support": list(bit_support),
                    "mismatch_count": len(bit_support),
                    "allowed_cone_start": cone_start,
                    "outside_cone": list(bit_outside),
                    "maximum_seam_distance": (
                        None if not bit_support else max(parent.u - 1 - index for index in bit_support)
                    ),
                }
            )
    if not cone_exact:
        raise ProbeInvariantError(
            f"debt mismatch escaped seam cone for child={child.key} parent={parent.key} phase={phase}"
        )

    return {
        "schema_version": SCHEMA_VERSION,
        "record_type": "profile_lift",
        "child": [child.n, child.u],
        "parent": [parent.n, parent.u],
        "parent_name": parent_name,
        "profile_family": "height_zero" if phase is None else "height_one_singleton",
        "parent_phase": phase,
        "child_phase": child_phase,
        "child_block_offset": offset,
        "child_legal": accepted,
        "first_legality_failure_phase": failure_phase,
        "failure_at_parent_seam": failure_at_seam,
        "indexed_debt_comparison": {
            "depth": debt_depth,
            "orientation": "recurrence reads t and t+1; seam influence moves toward decreasing phase",
            "state_comparisons": state_comparisons,
            "bit_comparisons": bit_comparisons,
            "seam_cone_exact": cone_exact,
        },
    }


def dependency_manifest() -> dict[str, object]:
    """Return exact hashes for the probe's local dependency contract."""
    paths = (
        Path(__file__).resolve(),
        PROJECT_ROOT / "tools/probe_adversarial_admissibility_deficit.py",
        PROJECT_ROOT / "tools/probe_ctf_root_phase_transport.py",
        PROJECT_ROOT / "tools/probe_ctf_scale_orbits.py",
        PROJECT_ROOT / "collatz/christoffel.py",
        PROJECT_ROOT / "collatz/explainers/rotation.py",
        TEST_PATH,
    )
    files = {str(path.relative_to(PROJECT_ROOT)): file_sha256(path) for path in paths if path.exists()}
    payload = {
        "schema_version": SCHEMA_VERSION,
        "files": files,
        "protocol_sha256": payload_sha256(PROTOCOL_SPEC),
    }
    return {
        **payload,
        "manifest_sha256": payload_sha256(payload),
    }


def _write_json_atomic(path: Path, payload: Mapping[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(dict(payload), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _append_jsonl(handle, payload: Mapping[str, object]) -> str:
    encoded = canonical_json_bytes(dict(payload))
    handle.write(encoded.decode("utf-8") + "\n")
    handle.flush()
    os.fsync(handle.fileno())
    return hashlib.sha256(encoded).hexdigest()


def _jsonl_count(path: Path) -> int:
    count = 0
    with path.open("rb") as handle:
        for line in handle:
            if not line.endswith(b"\n") or not line.strip():
                raise ProbeInvariantError(f"incomplete JSONL record in {path}")
            payload = json.loads(line)
            if not isinstance(payload, dict):
                raise ProbeInvariantError(f"non-object JSONL record in {path}")
            count += 1
    return count


class DurableRunStore:
    """Fsyncing JSONL streams plus atomic checkpoint, metadata, and summary."""

    def __init__(
        self,
        *,
        record_path: Path,
        failure_path: Path,
        checkpoint_path: Path,
        metadata_path: Path,
        summary_path: Path,
        metadata: dict[str, object],
    ) -> None:
        for path in (record_path, failure_path, checkpoint_path, metadata_path, summary_path):
            if path.exists() or path.with_suffix(path.suffix + ".tmp").exists():
                raise FileExistsError(f"refusing to overwrite {path}")
        self.record_path = record_path
        self.failure_path = failure_path
        self.checkpoint_path = checkpoint_path
        self.metadata_path = metadata_path
        self.summary_path = summary_path
        self.metadata = metadata
        self.record_count = 0
        self.failure_count = 0
        self.last_record_sha256: str | None = None
        self.records = record_path.open("x", encoding="utf-8")
        self.failures = failure_path.open("x", encoding="utf-8")

    def append_record(self, payload: Mapping[str, object]) -> None:
        self.last_record_sha256 = _append_jsonl(self.records, payload)
        self.record_count += 1

    def append_failure(self, payload: Mapping[str, object]) -> None:
        _append_jsonl(self.failures, payload)
        self.failure_count += 1

    def reconcile(self) -> None:
        if _jsonl_count(self.record_path) != self.record_count:
            raise ProbeInvariantError("record stream count diverged")
        if _jsonl_count(self.failure_path) != self.failure_count:
            raise ProbeInvariantError("failure stream count diverged")

    def checkpoint(self, *, stage: str, summary_text: str) -> None:
        self.metadata.update(
            {
                "stage": stage,
                "record_stream_records": self.record_count,
                "failure_stream_records": self.failure_count,
                "last_record_sha256": self.last_record_sha256,
            }
        )
        checkpoint = {
            "schema_version": SCHEMA_VERSION,
            "status": self.metadata["status"],
            "stage": stage,
            "record_stream_records": self.record_count,
            "failure_stream_records": self.failure_count,
            "operations_processed": self.metadata.get("operations_processed", 0),
            "last_record_sha256": self.last_record_sha256,
            "elapsed_seconds": self.metadata.get("elapsed_seconds", 0.0),
            "random_seed": None,
        }
        _write_json_atomic(self.checkpoint_path, checkpoint)
        _write_json_atomic(self.metadata_path, self.metadata)
        _write_text_atomic(self.summary_path, summary_text)

    def close(self) -> None:
        self.records.close()
        self.failures.close()


def _summary(metadata: Mapping[str, object]) -> str:
    metrics = metadata.get("metrics")
    lines = [
        "# CTF Larger-Row Genealogy First Pass",
        "",
        f"Status: `{metadata.get('status', 'running')}`",
        "",
        "## Scope",
        "",
        (
            "Exact row-word, determinant-defect, child-rebased prefix-extrema, "
            "height-zero/singleton, and bounded indexed-debt transport checks."
        ),
        (
            "No legal-population enumeration, modular cycle closure, residue "
            "identification across rows, fitted grammar, or universal M7 claim."
        ),
        "",
    ]
    if isinstance(metrics, dict):
        lines.extend(
            [
                "## Row genealogy",
                "",
                ("| child | parents | parent signs | word | seam totals | cancellation condition |"),
                "|---|---|---|---|---|---:|",
            ]
        )
        for row in metrics.get("genealogies", []):
            lines.append(
                "| "
                f"`({row['child'][0]},{row['child'][1]})` | "
                f"`({row['lower'][0]},{row['lower'][1]})+({row['upper'][0]},{row['upper'][1]})` | "
                f"`{row['parent_signs'][0]},{row['parent_signs'][1]}` | "
                f"`{'exact' if row['word_exact'] else 'FAIL'}` | "
                f"`{row['seam_totals'][0]},{row['seam_totals'][1]}` | "
                f"{row['cancellation_condition_float']} |"
            )
        lines.extend(
            [
                "",
                "## Controlled profile and carry census",
                "",
                (
                    "| child | child singletons | rooted-height-zero singletons | "
                    "parent lifts | rejected lifts | seam-cone violations | zero classes |"
                ),
                "|---|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for row in metrics.get("children", []):
            lines.append(
                "| "
                f"`({row['child'][0]},{row['child'][1]})` | "
                f"{row['child_singletons']} | "
                f"{row['rooted_height_zero_singletons']} | "
                f"{row['parent_lifts']} | "
                f"{row['rejected_parent_lifts']} | "
                f"{row['seam_cone_violations']} | "
                f"{row['zero_class_singletons']} |"
            )
        lines.extend(
            [
                "",
                f"- profile records: `{metrics.get('profile_records', 0)}`",
                f"- lift records: `{metrics.get('lift_records', 0)}`",
                f"- exact validations: `{metrics.get('validation_checks', 0)}`",
                f"- validation failures: `{metadata.get('failure_stream_records', 0)}`",
                "",
            ]
        )
    output_hashes = metadata.get("output_hashes")
    if isinstance(output_hashes, dict):
        lines.extend(["## Integrity", ""])
        for path, digest in sorted(output_hashes.items()):
            lines.append(f"- `{path}`: `{digest}`")
        lines.append("")
    lines.extend(
        [
            "## Reproduction",
            "",
            "```text",
            str(metadata.get("command", "")),
            "```",
            "",
            "Detached launch:",
            "",
            "```text",
            (
                f"screen -dmS {metadata.get('session_name', '<session>')} "
                f"/bin/zsh {metadata.get('launcher_path', '<launcher>')}"
            ),
            "```",
            "",
            "Status check:",
            "",
            "```text",
            f"screen -ls | grep {metadata.get('session_name', '<session>')}",
            f"tail -n 40 {metadata.get('log_path', '<log>')}",
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def _row_role_map(genealogies: Sequence[Genealogy]) -> dict[tuple[int, int], set[str]]:
    roles: dict[tuple[int, int], set[str]] = defaultdict(set)
    for genealogy in genealogies:
        child_key = f"child:{genealogy.child.n}:{genealogy.child.u}"
        roles[genealogy.child.key].add(child_key)
        roles[genealogy.lower.key].add(f"lower_parent_of:{genealogy.child.n}:{genealogy.child.u}")
        roles[genealogy.upper.key].add(f"upper_parent_of:{genealogy.child.n}:{genealogy.child.u}")
    return roles


def run_probe(  # noqa: C901, PLR0915
    *,
    children: Rows,
    debt_depth: int,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    launcher_path: Path,
) -> dict[str, object]:
    """Run the durable bounded genealogy probe."""
    if debt_depth < 0 or checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("depth and checkpoint/progress intervals must be valid")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    record_path = output_prefix.with_name(output_prefix.name + "_records.jsonl")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "stage": "initializing",
        "children": [list(row) for row in children],
        "debt_depth": debt_depth,
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "random_seed": None,
        "sampling": "none; complete declared height-zero/singleton families",
        "command": shlex.join(sys.argv),
        "session_name": session_name,
        "log_path": str(log_path),
        "launcher_path": str(launcher_path),
        "output_prefix": str(output_prefix),
        "dependency_manifest": dependency_manifest(),
        "governing_ledger": {
            "path": str(LEDGER_PATH.relative_to(PROJECT_ROOT)),
            "sha256_at_execution": file_sha256(LEDGER_PATH),
        },
        "operations_processed": 0,
        "elapsed_seconds": 0.0,
    }
    store = DurableRunStore(
        record_path=record_path,
        failure_path=failure_path,
        checkpoint_path=checkpoint_path,
        metadata_path=metadata_path,
        summary_path=summary_path,
        metadata=metadata,
    )
    requested_signal: int | None = None
    previous_handlers: dict[int, object] = {}
    operations = 0
    last_progress = started

    def remember_signal(signum: int, _frame: object) -> None:
        nonlocal requested_signal
        if requested_signal is None:
            requested_signal = signum

    def raise_if_signal() -> None:
        if requested_signal is not None:
            raise ProbeSignalInterruption(requested_signal)

    def checkpoint(stage: str, *, force_print: bool = False) -> None:
        nonlocal last_progress
        metadata["elapsed_seconds"] = time.time() - started
        metadata["operations_processed"] = operations
        store.reconcile()
        store.checkpoint(stage=stage, summary_text=_summary(metadata))
        now = time.time()
        if force_print or now - last_progress >= progress_seconds:
            print(
                f"[{stage}] records={store.record_count} failures={store.failure_count} "
                f"operations={operations} elapsed={now - started:.2f}s",
                flush=True,
            )
            last_progress = now

    def persist(record: Mapping[str, object], *, stage: str) -> None:
        nonlocal operations
        store.append_record(record)
        operations += 1
        if operations % checkpoint_every == 0 or time.time() - last_progress >= progress_seconds:
            checkpoint(stage)

    for handled in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        previous_handlers[handled] = signal.getsignal(handled)
        signal.signal(handled, remember_signal)

    genealogies: list[Genealogy] = []
    genealogy_records: list[dict[str, object]] = []
    profile_data: dict[tuple[tuple[int, int], int | None], dict[str, object]] = {}
    profile_records: list[dict[str, object]] = []
    lift_records: list[dict[str, object]] = []
    try:
        checkpoint("start", force_print=True)
        for child in children:
            raise_if_signal()
            genealogy = farey_genealogy(*child)
            record = genealogy_record(genealogy)
            genealogies.append(genealogy)
            genealogy_records.append(record)
            persist(record, stage=f"row:{child[0]}:{child[1]}")

        roles = _row_role_map(genealogies)
        child_splits = {genealogy.child.key: genealogy.lower.u for genealogy in genealogies}
        rows_by_key = {
            row.key: row for genealogy in genealogies for row in (genealogy.lower, genealogy.upper, genealogy.child)
        }
        for key in sorted(rows_by_key):
            row = rows_by_key[key]
            phases: tuple[int | None, ...] = (None, *singleton_phases(row))
            for phase in phases:
                raise_if_signal()
                record, internal = profile_record(
                    row,
                    phase=phase,
                    debt_depth=debt_depth,
                    roles=tuple(roles[key]),
                    block_split=child_splits.get(key),
                )
                profile_records.append(record)
                profile_data[(key, phase)] = internal
                persist(record, stage=f"profile:{row.n}:{row.u}")

        for genealogy in genealogies:
            for parent_name, parent in (
                ("lower", genealogy.lower),
                ("upper", genealogy.upper),
            ):
                phases: tuple[int | None, ...] = (None, *singleton_phases(parent))
                for phase in phases:
                    raise_if_signal()
                    record = lift_record(
                        genealogy,
                        parent_name=parent_name,
                        phase=phase,
                        parent_internal=profile_data[(parent.key, phase)],
                        debt_depth=debt_depth,
                    )
                    lift_records.append(record)
                    persist(record, stage=f"lift:{genealogy.child.n}:{genealogy.child.u}")

        child_metrics: list[dict[str, object]] = []
        validation_checks = 0
        for genealogy, row_record in zip(genealogies, genealogy_records, strict=True):
            child_profiles = [
                item
                for item in profile_records
                if tuple(item["row"]) == genealogy.child.key and item["profile_family"] == "height_one_singleton"
            ]
            child_lifts = [item for item in lift_records if tuple(item["child"]) == genealogy.child.key]
            validation_checks += sum(bool(value) for value in row_record["checks"].values())
            validation_checks += 8 * len(child_profiles)
            validation_checks += sum(int(item["indexed_debt_comparison"]["seam_cone_exact"]) for item in child_lifts)
            child_metrics.append(
                {
                    "child": list(genealogy.child.key),
                    "child_singletons": len(child_profiles),
                    "rooted_height_zero_singletons": sum(int(item["rooted_height"] == 0) for item in child_profiles),
                    "parent_lifts": len(child_lifts),
                    "rejected_parent_lifts": sum(int(not item["child_legal"]) for item in child_lifts),
                    "seam_cone_violations": sum(
                        int(not item["indexed_debt_comparison"]["seam_cone_exact"]) for item in child_lifts
                    ),
                    "zero_class_singletons": sum(int(item["indexed_residue"] == "0") for item in child_profiles),
                    "unique_root_shifts": sorted({int(item["root_shift"]) for item in child_profiles}),
                    "class_order_min": str(min(int(item["indexed_class_order"]) for item in child_profiles)),
                    "class_order_max": str(max(int(item["indexed_class_order"]) for item in child_profiles)),
                }
            )

        genealogy_metrics = []
        for genealogy, record in zip(genealogies, genealogy_records, strict=True):
            blocks = record["child_rebased_baseline_blocks"]
            determinant = record["determinant_composition"]
            genealogy_metrics.append(
                {
                    "child": list(genealogy.child.key),
                    "lower": list(genealogy.lower.key),
                    "upper": list(genealogy.upper.key),
                    "parent_signs": [
                        1 if genealogy.lower.determinant > 0 else -1,
                        1 if genealogy.upper.determinant > 0 else -1,
                    ],
                    "word_exact": record["checks"]["literal_word_concatenation_exact"],
                    "seam_totals": [blocks["lower"]["total"], blocks["upper"]["total"]],
                    "cancellation_condition": determinant["cancellation_condition"],
                    "cancellation_condition_float": determinant["cancellation_condition_float"],
                }
            )

        metrics = {
            "genealogies": genealogy_metrics,
            "children": child_metrics,
            "row_records": len(genealogy_records),
            "profile_records": len(profile_records),
            "lift_records": len(lift_records),
            "validation_checks": validation_checks,
            "profile_family_counts": dict(Counter(item["profile_family"] for item in profile_records)),
            "lift_family_counts": dict(Counter(item["profile_family"] for item in lift_records)),
        }
        metadata["metrics"] = metrics
        metadata["status"] = "complete"
        metadata["elapsed_seconds"] = time.time() - started
        checkpoint("complete", force_print=True)
        store.close()
        output_paths = (record_path, failure_path, checkpoint_path)
        metadata["output_bytes"] = sum(path.stat().st_size for path in output_paths)
        metadata["output_hashes"] = {str(path): file_sha256(path) for path in output_paths}
        metadata["runtime_warning"] = float(metadata["elapsed_seconds"]) > RUNTIME_WARNING_SECONDS
        metadata["output_warning"] = int(metadata["output_bytes"]) > OUTPUT_WARNING_BYTES
        _write_json_atomic(metadata_path, metadata)
        _write_text_atomic(summary_path, _summary(metadata))
    except BaseException as error:
        metadata["status"] = (
            "interrupted / partial" if isinstance(error, ProbeSignalInterruption) else "failed / partial"
        )
        metadata["failure"] = f"{type(error).__name__}: {error}"
        metadata["elapsed_seconds"] = time.time() - started
        metadata["operations_processed"] = operations
        try:
            store.append_failure(
                {
                    "schema_version": SCHEMA_VERSION,
                    "record_type": "failure",
                    "error_type": type(error).__name__,
                    "detail": str(error),
                    "stage": metadata.get("stage"),
                    "operations_processed": operations,
                    "record_stream_records": store.record_count,
                }
            )
            store.checkpoint(
                stage="interrupted" if isinstance(error, ProbeSignalInterruption) else "failed",
                summary_text=_summary(metadata),
            )
        finally:
            for handled, previous in previous_handlers.items():
                signal.signal(handled, previous)
            store.close()
        raise
    for handled, previous in previous_handlers.items():
        signal.signal(handled, previous)
    return metadata


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--children",
        type=parse_rows,
        default=DEFAULT_CHILDREN,
        help="comma-separated n:u child rows",
    )
    parser.add_argument("--debt-depth", type=int, default=DEFAULT_DEBT_DEPTH)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_20260729"),
    )
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument(
        "--session-name",
        default="ctf_row_genealogy_first_pass_20260729",
    )
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_20260729.log"),
    )
    parser.add_argument(
        "--launcher-path",
        type=Path,
        default=Path("working_data/cap_tower_first_return/run_ctf_row_genealogy_first_pass_20260729.zsh"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        run_probe(
            children=args.children,
            debt_depth=args.debt_depth,
            output_prefix=args.output_prefix,
            checkpoint_every=args.checkpoint_every,
            progress_seconds=args.progress_seconds,
            session_name=args.session_name,
            log_path=args.log_path,
            launcher_path=args.launcher_path,
        )
    except ProbeSignalInterruption as error:
        print(f"[interrupted] {error}", file=sys.stderr, flush=True)
        return 128 + error.signum
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
