#!/usr/bin/env python3
"""Run the frozen CTF Step 5 return-patch nested replay.

The evidence-bearing decoder is deliberately split in two.  First it predicts
and hashes a target top indicator using only a row, a source endpoint, and the
declared occurrence parameters.  Only after that digest has been persisted may
the separately decoded target endpoint core enter the universal CTF-R10
common-refinement kernels.

The physical-root family is retained as an exact hierarchical endpoint-codec
baseline.  In accordance with work-ledger Entry 15, it has no flat
``return_history`` candidate and can never be activated by this probe.
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import json
import math
import os
import shlex
import signal
import sqlite3
import sys
import time
import tracemalloc
from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ctf_cap_deletions import delete_cap  # noqa: E402
from tools.probe_ctf_cap_towers import parse_rows  # noqa: E402
from tools.probe_ctf_cell_edit_charge import classify_edit  # noqa: E402
from tools.probe_ctf_digit_excursions import interval_phases  # noqa: E402
from tools.probe_ctf_first_return_refinement import (  # noqa: E402
    CAP_NAMESPACE,
    NORMALIZED_NAMESPACE,
    ROOTED_NAMESPACE,
    Endpoint,
    RowSpec,
    _annotate_native_weights,
    _locate_native_arc,
    _partition_edit_type,
    analyze_endpoint,
    interval_coefficients,
)
from tools.probe_ctf_root_phase_transport import (  # noqa: E402
    canonical_root,
    gap_word,
    reconstruct_fixed_clock,
)
from tools.probe_ctf_scale_orbits import apply_bridge  # noqa: E402

Vector = tuple[int, ...]
Rows = tuple[tuple[int, int], ...]

SCHEMA_VERSION = "ctf-step5-return-patch-motifs-v1"
INPUT_SCHEMA = "ctf-m4d-first-return-refinement-v1"
DEFAULT_ROWS: Rows = ((5, 3), (7, 4), (8, 5))
ALLOWED_ROWS = frozenset(DEFAULT_ROWS)

CAP_FAMILY = "cap_delete.indexed"
NORMALIZED_FAMILY = "cell_edit.normalized"
ROOTED_FAMILY = "cell_edit.rooted_occurrence"
FAMILIES = (CAP_FAMILY, NORMALIZED_FAMILY, ROOTED_FAMILY)
FAMILY_NAMESPACE = {
    CAP_FAMILY: CAP_NAMESPACE,
    NORMALIZED_FAMILY: NORMALIZED_NAMESPACE,
    ROOTED_FAMILY: ROOTED_NAMESPACE,
}
NAMESPACE_FAMILY = {value: key for key, value in FAMILY_NAMESPACE.items()}

ENDPOINT_LAYER = "endpoint_core"
RETURN_LAYER = "return_history"
ROOTED_BASELINE_LAYER = "rooted_hierarchical_codec"

ENCODING_NAME = "ascii-decimal-length-colon-compact-json-v1"
DECODER_VERSION = "ctf-return-patch-decoder-v1"
RETURN_TIMING_SCOPE = (
    "end_to_end_decoder_nanoseconds is prediction_nanoseconds plus "
    "kernel_nanoseconds only; it excludes fsync persistence, the separately "
    "scored endpoint codec executed between those stages, checkpointing, and "
    "all other wall time; both compute stages are timed with tracemalloc "
    "enabled, whose instrumentation perturbs nanosecond timing"
)
ENDPOINT_TIMING_SCOPE = (
    "decoder_nanoseconds measures endpoint/control codec compute only; it "
    "excludes fsync persistence and checkpointing and is measured with "
    "tracemalloc enabled, whose instrumentation perturbs nanosecond timing"
)
PYTHON_ALLOCATION_TRACE_SCOPE = (
    "scoped tracemalloc peak increment above the pre-call traced baseline; "
    "includes Python allocations for the produced stage object/output, "
    "excludes pre-existing immutable inputs, and is neither RSS nor native "
    "allocation peak; allocator reuse and untraced extension allocations are "
    "tracemalloc limitations"
)
RETURN_AUXILIARY_GROWTH_LAW = (
    "excluding materialized final output: O(u) live Python objects and "
    "O(u log M) payload bits, where M bounds scalar magnitude; row vectors "
    "have length u, boundary/native-arc/common-refinement collections have "
    "cardinality at most u, and their stored phase partitions total O(u)"
)
INACTIVE_RETURN_AUXILIARY_GROWTH_LAW = (
    "O(1): no return candidate is executed; endpoint baseline work is reported separately"
)
ENDPOINT_AUXILIARY_GROWTH_LAW = (
    "excluding materialized codec output: O(u) live Python objects and "
    "O(u log M) payload bits, where M bounds scalar magnitude; operation and "
    "endpoint-analysis vectors have row length u"
)
RUNTIME_WARNING_SECONDS = 120.0
OUTPUT_WARNING_BYTES = 50 * 1024 * 1024

MOTIF_SPECS: dict[str, dict[str, object]] = {
    CAP_FAMILY: {
        "motif_id": "cap-delete-indexed-return-patch-v1",
        "parameters": ("height_threshold",),
        "free_integer_parameters": 1,
        "branches": ("below_top_preserves", "top_delete_expands"),
        "candidate_status": "predeclared_flat_candidate",
    },
    NORMALIZED_FAMILY: {
        "motif_id": "normalized-cell-return-patch-v1",
        "parameters": ("edited_phase", "sign"),
        "free_integer_parameters": 2,
        "branches": ("fixed_height", "height_up", "height_down"),
        "candidate_status": "predeclared_flat_candidate",
    },
    ROOTED_FAMILY: {
        "motif_id": None,
        "parameters": ("source_lift_phase", "edited_phase", "sign"),
        "free_integer_parameters": 3,
        "branches": (),
        "candidate_status": "disabled_by_entry_15_hierarchical_only",
    },
}


class ProbeInvariantError(ArithmeticError):
    """Raised when an exact Step 5 validation fails."""


class ProbeSignalInterruption(InterruptedError):
    """Raised at a durable occurrence boundary after a termination signal."""

    def __init__(self, signum: int) -> None:
        self.signum = signum
        self.signal_name = signal.Signals(signum).name
        super().__init__(f"received {self.signal_name}")


@dataclass(frozen=True)
class TargetCore:
    """Target arithmetic admitted only after the indicator digest barrier."""

    height: int
    source: Vector
    response: Vector
    character: int
    residue: int
    integral_response: bool
    return_scope: str
    integral_scope: str


@dataclass(frozen=True)
class IndicatorPrediction:
    """Source-only result of one frozen symbolic rewrite."""

    family: str
    branch: str
    indicator: Vector
    sha256: str
    pointwise_formula_width: int
    guard_provenance_width: int
    end_to_end_width: int

    @property
    def required_causal_width(self) -> int:
        return max(self.guard_provenance_width, self.end_to_end_width)


@dataclass(frozen=True)
class EndpointCodecResult:
    """One exact operation-codec result, separate from motif evidence."""

    analysis: dict[str, object]
    payload: dict[str, object]
    auxiliary: dict[str, object]

    @property
    def core(self) -> TargetCore:
        return target_core_from_analysis(self.analysis)


@dataclass(frozen=True)
class Occurrence:
    """One accepted M4d transition with independently mapped parameters."""

    transition_id: int
    input_transition_id: int
    row: RowSpec
    family: str
    source: Endpoint
    target: Endpoint
    parameters: dict[str, int]
    return_scope: str
    endpoint_truth: dict[str, object]
    return_truth: dict[str, object] | None
    mapping_truth: dict[str, object]

    @property
    def positive(self) -> bool:
        return self.return_scope == "applicable_positive_endpoints"


@dataclass(frozen=True)
class RejectedControl:
    """One rejected directed normalized cell attempt."""

    transition_id: int
    input_transition_id: int
    row: RowSpec
    source: Endpoint
    parameters: dict[str, int]
    truth: dict[str, object]


@dataclass
class CandidateEvaluation:
    """In-memory index of already-durable candidate output."""

    occurrence: Occurrence
    prediction: IndicatorPrediction | None
    candidate_attempted: bool
    candidate_payload: dict[str, object] | None
    candidate_exact: bool | None
    candidate_failure_stage: str | None
    prediction_nanoseconds: int
    kernel_nanoseconds: int
    end_to_end_decoder_nanoseconds: int
    prediction_python_tracemalloc_peak_bytes: int
    kernel_python_tracemalloc_peak_bytes: int
    declared_auxiliary_growth_law: str
    materialized_output_deep_size_bytes_proxy: int
    selected_sequence_slot_proxy: dict[str, object]


def canonical_json_bytes(value: object) -> bytes:
    """Return canonical compact JSON bytes used by every byte metric."""
    return json.dumps(
        value,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")


def length_delimited_json_bytes(value: object) -> bytes:
    """Return the frozen ASCII-decimal length-delimited JSON encoding."""
    payload = canonical_json_bytes(value)
    return str(len(payload)).encode("ascii") + b":" + payload


def canonical_byte_count(value: object) -> int:
    """Return the exact charged length-delimited byte count."""
    return len(length_delimited_json_bytes(value))


def _sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _validated_expected_sha256(
    path: Path,
    *,
    expected_sha256: str,
    label: str,
) -> str:
    """Require a well-formed external digest and bind one exact input file."""
    if not path.exists():
        raise FileNotFoundError(path)
    normalized = expected_sha256.lower()
    if len(normalized) != 64 or any(character not in "0123456789abcdef" for character in normalized):
        raise ValueError(f"{label} expected SHA-256 must be 64 hexadecimal characters")
    actual = _sha256(path)
    if actual != normalized:
        raise ValueError(f"{label} SHA-256 mismatch: expected={normalized} actual={actual}")
    return actual


def validate_m4d_input_hashes(
    *,
    database_path: Path,
    metadata_path: Path,
    expected_database_sha256: str,
    expected_metadata_sha256: str,
) -> tuple[str, str]:
    """Bind both authoritative M4d inputs before parsing or SQLite opening."""
    database_sha256 = _validated_expected_sha256(
        database_path,
        expected_sha256=expected_database_sha256,
        label="M4d database",
    )
    metadata_sha256 = _validated_expected_sha256(
        metadata_path,
        expected_sha256=expected_metadata_sha256,
        label="M4d metadata",
    )
    return database_sha256, metadata_sha256


def _decode_vector(value: object, *, field: str) -> Vector:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be encoded JSON")
    decoded = json.loads(value)
    if not isinstance(decoded, list) or any(isinstance(item, bool) or not isinstance(item, int) for item in decoded):
        raise ValueError(f"{field} must be a JSON integer vector")
    return tuple(decoded)


def _optional_vector(value: object, *, field: str) -> Vector | None:
    if value is None:
        return None
    return _decode_vector(value, field=field)


def _write_json_atomic(path: Path, payload: Mapping[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    temporary.replace(path)


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _flush(handle) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _append_jsonl(handle, payload: Mapping[str, object]) -> None:
    handle.write(canonical_json_bytes(dict(payload)).decode("utf-8") + "\n")
    _flush(handle)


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


def _deep_size(value: object, seen: set[int] | None = None) -> int:
    """Return a deterministic lower-bound estimate of live Python payload size."""
    visited = set() if seen is None else seen
    identity = id(value)
    if identity in visited:
        return 0
    visited.add(identity)
    total = sys.getsizeof(value)
    if isinstance(value, dict):
        total += sum(_deep_size(key, visited) + _deep_size(item, visited) for key, item in value.items())
    elif isinstance(value, (tuple, list, set, frozenset)):
        total += sum(_deep_size(item, visited) for item in value)
    return total


class _ScopedPythonAllocationPeak:
    """Measure one call's incremental Python-traced allocation peak."""

    def __init__(self) -> None:
        self.peak_increment_bytes = 0
        self._baseline_bytes = 0
        self._owns_trace = False

    def __enter__(self) -> _ScopedPythonAllocationPeak:
        self._owns_trace = not tracemalloc.is_tracing()
        if self._owns_trace:
            tracemalloc.start()
        self._baseline_bytes = tracemalloc.get_traced_memory()[0]
        tracemalloc.reset_peak()
        return self

    def __exit__(
        self,
        _error_type: type[BaseException] | None,
        _error: BaseException | None,
        _traceback: object,
    ) -> None:
        _current, peak = tracemalloc.get_traced_memory()
        self.peak_increment_bytes = max(
            0,
            peak - self._baseline_bytes,
        )
        if self._owns_trace:
            tracemalloc.stop()


def _selected_sequence_slot_proxy(
    *,
    row_width: int,
    component_slot_counts: Mapping[str, int],
    scope: str,
) -> dict[str, object]:
    """Count only explicitly selected sequence slots for a growth diagnostic."""
    components = {str(name): int(value) for name, value in component_slot_counts.items()}
    if row_width < 1 or any(value < 0 for value in components.values()):
        raise ValueError("selected sequence-slot counts must be nonnegative")
    return {
        "model": "selected-row-sequence-scalar-slot-count-v1",
        "scope": scope,
        "component_selected_sequence_scalar_slot_counts": components,
        "selected_sequence_scalar_slot_count": sum(components.values()),
        "row_width": row_width,
        "declared_growth_law": "O(u)",
        "growth_basis": "a fixed number of explicitly selected row-width sequences",
        "counting_rule": ("exact sum of slots in the named row-width sequences only"),
        "interpretation_boundary": (
            "neither an auxiliary-memory measurement nor a bound on working "
            "memory; omits dictionaries, record scalar fields, call "
            "temporaries, generic analyzer work, Python object overhead, and "
            "allocator/stack behavior"
        ),
    }


def _return_selected_sequence_slot_proxy(row_width: int) -> dict[str, object]:
    """Count selected row-width sequences for one flat return attempt."""
    return _selected_sequence_slot_proxy(
        row_width=row_width,
        component_slot_counts={
            "prediction_transient_indicator": row_width,
            "target_top_image": row_width,
            "target_response_twice": row_width,
            "target_peeled_source": row_width,
            "target_peeled_response": row_width,
            "delta_response": row_width,
            "delta_top_indicator": row_width,
            "delta_peeled_response": row_width,
        },
        scope=(
            "selected row-width sequences from source-only prediction and the "
            "CTF-R10 return kernel; this intentionally omits other live data"
        ),
    )


def _inactive_return_selected_sequence_slot_proxy(
    row_width: int,
    *,
    scope: str,
) -> dict[str, object]:
    """Describe a return layer for which no candidate was executed."""
    return {
        "model": "no-return-candidate-executed-v1",
        "scope": scope,
        "component_selected_sequence_scalar_slot_counts": {},
        "selected_sequence_scalar_slot_count": 0,
        "row_width": row_width,
        "declared_growth_law": "O(1)",
        "growth_basis": "no return candidate was executed",
        "counting_rule": "exactly zero selected return-candidate sequence slots",
        "interpretation_boundary": (
            "neither an auxiliary-memory measurement nor a bound on working "
            "memory; endpoint baseline work is reported separately"
        ),
    }


def _endpoint_selected_sequence_slot_proxy(
    family: str,
    row_width: int,
) -> dict[str, object]:
    """Count selected operation-layer sequences for an endpoint baseline."""
    if family in (CAP_FAMILY, NORMALIZED_FAMILY):
        components = {"operation_target_levels": row_width}
    elif family == ROOTED_FAMILY:
        components = {
            "source_rooted_gap": row_width,
            "source_normalized_levels": row_width,
            "target_normalized_levels": row_width,
            "target_rooted_gap": row_width,
            "target_rooted_levels": row_width,
        }
    else:
        raise ValueError(f"unknown transition family {family!r}")
    return _selected_sequence_slot_proxy(
        row_width=row_width,
        component_slot_counts=components,
        scope=(
            "selected endpoint operation-layer row sequences only; generic "
            "endpoint analysis and materialized codec output are excluded"
        ),
    )


def _indicator_digest(family: str, branch: str, indicator: Vector) -> str:
    return _sha256_bytes(
        length_delimited_json_bytes(
            {
                "decoder_version": DECODER_VERSION,
                "family": family,
                "branch": branch,
                "top_indicator": indicator,
            }
        )
    )


def _validate_source_history(source: Endpoint) -> None:
    if (
        source.height <= 0
        or source.top_indicator is None
        or source.peeled_source is None
        or source.peeled_response is None
        or not source.boundaries
        or not source.arcs
    ):
        raise ValueError("a positive source endpoint with native history is required")


def rewrite_cap_top_indicator(
    source: Endpoint,
    *,
    height_threshold: int,
) -> IndicatorPrediction:
    """Apply Entry 16's source-only cap-deletion indicator formula."""
    _validate_source_history(source)
    height = source.height
    if not 1 <= height_threshold <= height:
        raise ValueError("height threshold is outside the source tower")
    if height - 1 <= 0:
        raise ValueError("height-zero targets are outside return-history scope")
    if height_threshold < height:
        branch = "below_top_preserves"
        indicator = tuple(source.top_indicator or ())
        pointwise_width = 1
    else:
        branch = "top_delete_expands"
        indicator = tuple(int(level in (height, height - 1)) for level in source.levels)
        pointwise_width = 1
    if not any(indicator) or all(indicator):
        raise ProbeInvariantError("cap rewrite did not produce a positive normalized top")
    return IndicatorPrediction(
        family=CAP_FAMILY,
        branch=branch,
        indicator=indicator,
        sha256=_indicator_digest(CAP_FAMILY, branch, indicator),
        pointwise_formula_width=pointwise_width,
        guard_provenance_width=source.row.u,
        end_to_end_width=source.row.u,
    )


def rewrite_cell_top_indicator(
    source: Endpoint,
    *,
    edited_phase: int,
    sign: int,
) -> IndicatorPrediction:
    """Apply Entry 16's source-only accepted-cell indicator formula."""
    _validate_source_history(source)
    if edited_phase < 0 or edited_phase >= source.row.u or sign not in (-1, 1):
        raise ValueError("invalid normalized cell parameters")
    source_top = tuple(source.top_indicator or ())
    height = source.height
    edited_level = source.levels[edited_phase]
    unique_top_lowering = sign == -1 and source_top[edited_phase] == 1 and sum(source_top) == 1
    if sign == 1 and edited_level == height:
        target_height = height + 1
    elif unique_top_lowering:
        target_height = height - 1
    else:
        target_height = height
    if target_height <= 0:
        raise ValueError("height-zero targets are outside return-history scope")

    if target_height == height:
        branch = "fixed_height"
        indicator_list = list(source_top)
        indicator_list[edited_phase] = int(edited_level + sign == height)
        indicator = tuple(indicator_list)
    elif target_height == height + 1:
        branch = "height_up"
        indicator = tuple(int(phase == edited_phase) for phase in range(source.row.u))
    elif target_height == height - 1:
        branch = "height_down"
        indicator = tuple(
            int(level == height - 1 or phase == edited_phase) for phase, level in enumerate(source.levels)
        )
    else:
        raise ProbeInvariantError("cell rewrite selected an impossible height branch")
    if not any(indicator) or all(indicator):
        raise ProbeInvariantError("cell rewrite did not produce a positive normalized top")
    return IndicatorPrediction(
        family=NORMALIZED_FAMILY,
        branch=branch,
        indicator=indicator,
        sha256=_indicator_digest(NORMALIZED_FAMILY, branch, indicator),
        pointwise_formula_width=1,
        guard_provenance_width=source.row.u,
        end_to_end_width=source.row.u,
    )


def predict_top_indicator(
    family: str,
    source: Endpoint,
    parameters: Mapping[str, int],
) -> IndicatorPrediction | None:
    """Dispatch the frozen flat library without accepting a target object."""
    if family == CAP_FAMILY:
        return rewrite_cap_top_indicator(
            source,
            height_threshold=int(parameters["height_threshold"]),
        )
    if family == NORMALIZED_FAMILY:
        return rewrite_cell_top_indicator(
            source,
            edited_phase=int(parameters["edited_phase"]),
            sign=int(parameters["sign"]),
        )
    if family == ROOTED_FAMILY:
        return None
    raise ValueError(f"unknown transition family {family!r}")


def target_core_from_analysis(analysis: Mapping[str, object]) -> TargetCore:
    """Drop target levels, boundaries, and top data at the decoder barrier."""
    return TargetCore(
        height=int(analysis["height"]),
        source=tuple(int(value) for value in analysis["source"]),
        response=tuple(int(value) for value in analysis["response_numerators"]),
        character=int(analysis["character"]),
        residue=int(analysis["residue"]),
        integral_response=bool(analysis["integral_response"]),
        return_scope=str(analysis["return_scope"]),
        integral_scope=str(analysis["integral_scope"]),
    )


def endpoint_core_payload(analysis: Mapping[str, object]) -> dict[str, object]:
    """Return the separately scored canonical endpoint-codec layer."""
    return {
        "levels": tuple(int(value) for value in analysis["levels"]),
        "height": int(analysis["height"]),
        "source": tuple(int(value) for value in analysis["source"]),
        "gaps": tuple(int(value) for value in analysis["gaps"]),
        "response_numerators": tuple(int(value) for value in analysis["response_numerators"]),
        "character": int(analysis["character"]),
        "residue": int(analysis["residue"]),
        "integral_response": bool(analysis["integral_response"]),
        "return_scope": str(analysis["return_scope"]),
        "integral_scope": str(analysis["integral_scope"]),
        "proper_crt_status": str(analysis["proper_crt_status"]),
    }


def endpoint_core_truth(record: sqlite3.Row) -> dict[str, object]:
    """Read the endpoint baseline truth without exposing it to a rewrite."""
    return {
        "levels": _decode_vector(record["levels"], field="endpoint.levels"),
        "height": int(record["height"]),
        "source": _decode_vector(record["source"], field="endpoint.source"),
        "gaps": _decode_vector(record["gaps"], field="endpoint.gaps"),
        "response_numerators": _decode_vector(
            record["response_numerators"],
            field="endpoint.response_numerators",
        ),
        "character": int(record["character"]),
        "residue": int(record["residue"]),
        "integral_response": bool(record["integral_response"]),
        "return_scope": str(record["return_scope"]),
        "integral_scope": str(record["integral_scope"]),
        "proper_crt_status": str(record["proper_crt_status"]),
    }


def _root_signature(
    row: RowSpec,
    rooted_gap: Sequence[int],
) -> str:
    """Return a row-scoped, identifier-free signature of one physical root."""
    return _sha256_bytes(
        length_delimited_json_bytes(
            {
                "n": row.n,
                "u": row.u,
                "increments": row.increments,
                "rooted_gap": tuple(rooted_gap),
            }
        )
    )


def endpoint_codec(
    family: str,
    source: Endpoint,
    parameters: Mapping[str, int],
) -> EndpointCodecResult:
    """Decode a target endpoint through the exact operation baseline."""
    row = source.row
    if family == CAP_FAMILY:
        target_levels = delete_cap(
            source.levels,
            int(parameters["height_threshold"]),
        )
        analysis = analyze_endpoint(row, target_levels)
        return EndpointCodecResult(
            analysis=analysis,
            payload=endpoint_core_payload(analysis),
            auxiliary={"codec": "exact_cap_operation"},
        )
    if family == NORMALIZED_FAMILY:
        classification = classify_edit(
            source.levels,
            row.increments,
            int(parameters["edited_phase"]),
            int(parameters["sign"]),
        )
        if not bool(classification["mathematically_accepted"]):
            raise ProbeInvariantError("accepted normalized edge codec rejected its edit")
        analysis = analyze_endpoint(row, classification["target"])
        return EndpointCodecResult(
            analysis=analysis,
            payload=endpoint_core_payload(analysis),
            auxiliary={
                "codec": "exact_normalized_cell_operation",
                "first_failure": classification["first_failure"],
            },
        )
    if family != ROOTED_FAMILY:
        raise ValueError(f"unknown transition family {family!r}")

    inverse_phase = int(parameters["source_lift_phase"])
    edited_phase = int(parameters["edited_phase"])
    sign = int(parameters["sign"])
    rooted_gap = gap_word(row.increments, source.levels)
    normalized_source = reconstruct_fixed_clock(
        rooted_gap,
        inverse_phase,
        row.increments,
    )
    source_root = canonical_root(row.increments, normalized_source)
    if (
        source_root.rooted_gap != rooted_gap
        or source_root.rooted_levels != source.levels
        or source_root.inverse_phase != inverse_phase
    ):
        raise ProbeInvariantError("rooted source inverse lift failed reconstruction")
    classification = classify_edit(
        normalized_source,
        row.increments,
        edited_phase,
        sign,
    )
    if not bool(classification["mathematically_accepted"]):
        raise ProbeInvariantError("rooted occurrence lift produced a rejected edit")
    target_root = canonical_root(row.increments, classification["target"])
    analysis = analyze_endpoint(row, target_root.rooted_levels)
    source_signature = _root_signature(row, rooted_gap)
    target_signature = _root_signature(row, target_root.rooted_gap)
    parallel_class = tuple(sorted((source_signature, target_signature)))
    occurrence_key = _sha256_bytes(
        length_delimited_json_bytes(
            {
                "n": row.n,
                "u": row.u,
                "family": ROOTED_FAMILY,
                "source_root_signature": source_signature,
                "source_lift_phase": inverse_phase,
                "edited_phase": edited_phase,
                "sign": sign,
            }
        )
    )
    return EndpointCodecResult(
        analysis=analysis,
        payload=endpoint_core_payload(analysis),
        auxiliary={
            "codec": "entry_15_hierarchical_rooted_baseline",
            "source_lift_phase": inverse_phase,
            "source_normalized_levels": normalized_source,
            "target_normalized_levels": tuple(classification["target"]),
            "source_root_shift": source_root.root_shift,
            "target_root_shift": target_root.root_shift,
            "target_inverse_phase": target_root.inverse_phase,
            "derived_source_root_signature": source_signature,
            "derived_target_root_signature": target_signature,
            "derived_self_loop": source_signature == target_signature,
            "derived_parallel_class": parallel_class,
            "derived_occurrence_key": occurrence_key,
            "required_causal_width": row.u,
            "flat_motif_eligible": False,
        },
    )


def _boundaries_from_indicator(indicator: Vector) -> Vector:
    if not indicator or not any(indicator) or all(indicator):
        raise ValueError("positive normalized indicator must be nonconstant")
    return tuple(phase for phase, bit in enumerate(indicator) if not bit and indicator[(phase + 1) % len(indicator)])


def _native_history(
    row: RowSpec,
    core: TargetCore,
    indicator: Vector,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    """Expand a predicted indicator using only universal return kernels."""
    if core.height <= 0 or core.return_scope != "applicable_positive_height":
        raise ValueError("positive target core required for return expansion")
    if len(indicator) != row.u:
        raise ValueError("predicted indicator has the wrong row width")
    boundaries = _boundaries_from_indicator(indicator)
    top_image = apply_bridge(row.increments, indicator)
    peel_twice = tuple(
        source_value - image_value
        for source_value, image_value in zip(
            core.source,
            top_image,
            strict=True,
        )
    )
    if any(value % 2 for value in peel_twice):
        raise ProbeInvariantError("predicted top indicator failed peeled-source parity")
    peeled_source = tuple(value // 2 for value in peel_twice)
    response_twice = tuple(
        numerator - row.denominator * bit for numerator, bit in zip(core.response, indicator, strict=True)
    )
    if any(value % 2 for value in response_twice):
        raise ProbeInvariantError("predicted top indicator failed peeled-response parity")
    peeled_response = tuple(value // 2 for value in response_twice)
    if apply_bridge(row.increments, peeled_response) != tuple(row.denominator * value for value in peeled_source):
        raise ProbeInvariantError("predicted peeled state failed bridge reconstruction")

    arcs: list[dict[str, object]] = []
    factor_numerators: list[int] = []
    factor_denominators: list[int] = []
    boundary_set = set(boundaries)
    if not all(
        (peeled_source[phase] == -1) if phase in boundary_set else (peeled_source[phase] >= 0) for phase in range(row.u)
    ):
        raise ProbeInvariantError("predicted peel sign localization failed")
    for arc_index, start in enumerate(boundaries):
        stop = boundaries[(arc_index + 1) % len(boundaries)]
        phases = interval_phases(start=start, stop=stop, period=row.u)
        dyadic, ternary, dense_theta = interval_coefficients(
            phases,
            row.increments,
            core.source,
        )
        _, _, peeled_theta = interval_coefficients(
            phases,
            row.increments,
            peeled_source,
        )
        dense_valid = dyadic * core.response[stop] - ternary * core.response[start] == row.denominator * dense_theta
        peeled_valid = (
            dyadic * peeled_response[stop] - ternary * peeled_response[start] == row.denominator * peeled_theta
        )
        if (
            not dense_valid
            or not peeled_valid
            or peeled_response[start] <= 0
            or peeled_response[stop] <= 0
            or peeled_theta <= 0
            or 9 * peeled_theta < ternary
        ):
            raise ProbeInvariantError("predicted native return arc failed CTF-R10")
        factor_numerator = ternary * peeled_response[start] + row.denominator * peeled_theta
        factor_denominator = ternary * peeled_response[start]
        factor_numerators.append(factor_numerator)
        factor_denominators.append(factor_denominator)
        arcs.append(
            {
                "arc_index": arc_index,
                "start": start,
                "stop": stop,
                "phases": phases,
                "length": len(phases),
                "dyadic": dyadic,
                "ternary": ternary,
                "dense_theta": dense_theta,
                "peeled_theta": peeled_theta,
                "factor_numerator": factor_numerator,
                "factor_denominator": factor_denominator,
            }
        )
    product_numerator = math.prod(factor_numerators)
    product_denominator = math.prod(factor_denominators)
    divided_valid = product_numerator * 3**row.u == product_denominator * (1 << row.n)
    if not divided_valid:
        raise ProbeInvariantError("predicted rational divided closure failed")
    history = {
        "top_indicator": indicator,
        "boundaries": boundaries,
        "peeled_source": peeled_source,
        "peeled_response_numerators": peeled_response,
        "native_arcs": tuple(
            {
                "start": arc["start"],
                "length": arc["length"],
                "dense_theta": arc["dense_theta"],
                "peeled_theta": arc["peeled_theta"],
                "factor_numerator": arc["factor_numerator"],
                "factor_denominator": arc["factor_denominator"],
            }
            for arc in arcs
        ),
        "divided_product_numerator": product_numerator,
        "divided_product_denominator": product_denominator,
        "divided_closure_valid": divided_valid,
        "integral_scope": core.integral_scope,
    }
    return history, arcs


def decode_return_history(
    source: Endpoint,
    target_core: TargetCore,
    prediction: IndicatorPrediction,
) -> dict[str, object]:
    """Expand a durable source-only prediction through CTF-R10.

    This signature intentionally has no target endpoint, target levels,
    target boundary set, target identifier, target shift, or target lookup.
    """
    if prediction.family not in (CAP_FAMILY, NORMALIZED_FAMILY):
        raise ValueError("only indexed flat candidates have return decoders")
    if prediction.required_causal_width != source.row.u:
        raise ProbeInvariantError("Entry 16 requires whole-row causal accounting")
    target_history, target_arcs = _native_history(
        source.row,
        target_core,
        prediction.indicator,
    )
    if source.top_indicator is None or source.peeled_source is None or source.peeled_response is None:
        raise ProbeInvariantError("source history is incomplete")
    target = Endpoint(
        endpoint_id=-1,
        namespace=source.namespace,
        input_vertex_id=-1,
        row=source.row,
        levels=(),
        height=target_core.height,
        source=target_core.source,
        response=target_core.response,
        character=target_core.character,
        residue=target_core.residue,
        integral_response=target_core.integral_response,
        return_scope=target_core.return_scope,
        top_indicator=prediction.indicator,
        peeled_source=tuple(target_history["peeled_source"]),
        peeled_response=tuple(target_history["peeled_response_numerators"]),
        boundaries=tuple(target_history["boundaries"]),
        arcs=target_arcs,
        integral_scope=target_core.integral_scope,
    )
    partition_type, removed, added = _partition_edit_type(
        source.boundaries,
        target.boundaries,
    )
    common_boundaries = tuple(sorted(set(source.boundaries) | set(target.boundaries)))
    delta_response = tuple(right - left for left, right in zip(source.response, target.response, strict=True))
    delta_top = tuple(
        right - left
        for left, right in zip(
            source.top_indicator,
            target.top_indicator,
            strict=True,
        )
    )
    delta_peeled_response = tuple(
        right - left
        for left, right in zip(
            source.peeled_response,
            target.peeled_response,
            strict=True,
        )
    )
    if tuple(
        dense - source.row.denominator * top for dense, top in zip(delta_response, delta_top, strict=True)
    ) != tuple(2 * value for value in delta_peeled_response):
        raise ProbeInvariantError("predicted endpoint top correction failed")

    intervals: list[dict[str, object]] = []
    for interval_index, start in enumerate(common_boundaries):
        stop = common_boundaries[(interval_index + 1) % len(common_boundaries)]
        phases = interval_phases(
            start=start,
            stop=stop,
            period=source.row.u,
        )
        dyadic, ternary, source_dense_theta = interval_coefficients(
            phases,
            source.row.increments,
            source.source,
        )
        _, _, target_dense_theta = interval_coefficients(
            phases,
            source.row.increments,
            target.source,
        )
        _, _, source_peeled_theta = interval_coefficients(
            phases,
            source.row.increments,
            source.peeled_source,
        )
        _, _, target_peeled_theta = interval_coefficients(
            phases,
            source.row.increments,
            target.peeled_source,
        )
        delta_dense_theta = target_dense_theta - source_dense_theta
        delta_peeled_theta = target_peeled_theta - source_peeled_theta
        dense_lhs = dyadic * delta_response[stop] - ternary * delta_response[start]
        peeled_lhs = dyadic * delta_peeled_response[stop] - ternary * delta_peeled_response[start]
        top_term = dyadic * delta_top[stop] - ternary * delta_top[start]
        dense_valid = dense_lhs == source.row.denominator * delta_dense_theta
        peeled_valid = peeled_lhs == source.row.denominator * delta_peeled_theta
        correction_valid = (
            dense_lhs - source.row.denominator * top_term == 2 * peeled_lhs
            and delta_dense_theta - top_term == 2 * delta_peeled_theta
        )
        if not dense_valid or not peeled_valid or not correction_valid:
            raise ProbeInvariantError("predicted refinement interval failed CTF-R10")
        intervals.append(
            {
                "interval_index": interval_index,
                "start": start,
                "stop": stop,
                "phases": phases,
                "length": len(phases),
                "dyadic": dyadic,
                "ternary": ternary,
                "source_native_arc_index": _locate_native_arc(source, phases),
                "target_native_arc_index": _locate_native_arc(target, phases),
                "source_dense_theta": source_dense_theta,
                "target_dense_theta": target_dense_theta,
                "delta_dense_theta": delta_dense_theta,
                "source_peeled_theta": source_peeled_theta,
                "target_peeled_theta": target_peeled_theta,
                "delta_peeled_theta": delta_peeled_theta,
                "dense_contraction_valid": dense_valid,
                "peeled_contraction_valid": peeled_valid,
                "top_indicator_correction_valid": correction_valid,
            }
        )
    source_checks = _annotate_native_weights(
        intervals=intervals,
        endpoint=source,
        side="source",
    )
    target_checks = _annotate_native_weights(
        intervals=intervals,
        endpoint=target,
        side="target",
    )
    weights = [
        math.prod(int(item["dyadic"]) for item in intervals[:index])
        * math.prod(int(item["ternary"]) for item in intervals[index + 1 :])
        for index in range(len(intervals))
    ]
    dense_holonomy_lhs = delta_response[common_boundaries[0]]
    dense_holonomy_rhs = sum(
        weight * int(interval["delta_dense_theta"]) for weight, interval in zip(weights, intervals, strict=True)
    )
    peeled_holonomy_lhs = delta_peeled_response[common_boundaries[0]]
    peeled_holonomy_rhs = sum(
        weight * int(interval["delta_peeled_theta"]) for weight, interval in zip(weights, intervals, strict=True)
    )
    weighted_valid = all(bool(check["reconstruction_valid"]) for check in (*source_checks, *target_checks))
    if dense_holonomy_lhs != dense_holonomy_rhs or peeled_holonomy_lhs != peeled_holonomy_rhs or not weighted_valid:
        raise ProbeInvariantError("predicted full-lap refinement failed CTF-R10")
    return {
        "target": target_history,
        "refinement": {
            "partition_edit_type": partition_type,
            "boundaries_removed": removed,
            "boundaries_added": added,
            "common_boundaries": common_boundaries,
            "intervals": tuple(
                {
                    "start": interval["start"],
                    "length": interval["length"],
                    "delta_dense_theta": interval["delta_dense_theta"],
                    "delta_peeled_theta": interval["delta_peeled_theta"],
                }
                for interval in intervals
            ),
            "dense_holonomy_lhs": dense_holonomy_lhs,
            "dense_holonomy_rhs": dense_holonomy_rhs,
            "peeled_holonomy_lhs": peeled_holonomy_lhs,
            "peeled_holonomy_rhs": peeled_holonomy_rhs,
            "top_indicator_correction_valid": all(
                bool(interval["top_indicator_correction_valid"]) for interval in intervals
            ),
            "weighted_native_refinement_valid": weighted_valid,
        },
    }


def _truth_return_payload(
    connection: sqlite3.Connection,
    *,
    transition: sqlite3.Row,
    target: sqlite3.Row,
) -> dict[str, object]:
    """Read the compact declared truth layer from the completed M4d atlas."""
    target_id = int(target["endpoint_id"])
    transition_id = int(transition["transition_id"])
    native_arcs = tuple(
        {
            "start": int(record["start_phase"]),
            "length": int(record["length"]),
            "dense_theta": int(record["dense_theta"]),
            "peeled_theta": int(record["peeled_theta"]),
            "factor_numerator": int(record["factor_numerator"]),
            "factor_denominator": int(record["factor_denominator"]),
        }
        for record in connection.execute(
            """
            SELECT * FROM native_return_arcs
            WHERE endpoint_id = ? ORDER BY arc_index
            """,
            (target_id,),
        )
    )
    intervals = tuple(
        {
            "start": int(record["start_phase"]),
            "length": int(record["length"]),
            "delta_dense_theta": int(record["delta_dense_theta"]),
            "delta_peeled_theta": int(record["delta_peeled_theta"]),
        }
        for record in connection.execute(
            """
            SELECT * FROM refinement_intervals
            WHERE transition_id = ? ORDER BY interval_index
            """,
            (transition_id,),
        )
    )
    return {
        "target": {
            "top_indicator": _decode_vector(
                target["top_indicator"],
                field="target.top_indicator",
            ),
            "boundaries": _decode_vector(
                target["top_entrances"],
                field="target.top_entrances",
            ),
            "peeled_source": _decode_vector(
                target["peeled_source"],
                field="target.peeled_source",
            ),
            "peeled_response_numerators": _decode_vector(
                target["peeled_response_numerators"],
                field="target.peeled_response_numerators",
            ),
            "native_arcs": native_arcs,
            "divided_product_numerator": int(target["divided_product_numerator"]),
            "divided_product_denominator": int(target["divided_product_denominator"]),
            "divided_closure_valid": bool(target["divided_closure_valid"]),
            "integral_scope": str(target["integral_scope"]),
        },
        "refinement": {
            "partition_edit_type": str(transition["partition_edit_type"]),
            "boundaries_removed": _decode_vector(
                transition["boundaries_removed"],
                field="transition.boundaries_removed",
            ),
            "boundaries_added": _decode_vector(
                transition["boundaries_added"],
                field="transition.boundaries_added",
            ),
            "common_boundaries": _decode_vector(
                transition["common_boundaries"],
                field="transition.common_boundaries",
            ),
            "intervals": intervals,
            "dense_holonomy_lhs": int(transition["dense_holonomy_lhs"]),
            "dense_holonomy_rhs": int(transition["dense_holonomy_rhs"]),
            "peeled_holonomy_lhs": int(transition["peeled_holonomy_lhs"]),
            "peeled_holonomy_rhs": int(transition["peeled_holonomy_rhs"]),
            "top_indicator_correction_valid": bool(transition["top_indicator_correction_valid"]),
            "weighted_native_refinement_valid": bool(transition["weighted_native_refinement_valid"]),
        },
    }


def _required_columns(
    connection: sqlite3.Connection,
    required: Mapping[str, set[str]],
    *,
    label: str,
) -> None:
    tables = {str(record[0]) for record in connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    for table, columns in required.items():
        if table not in tables:
            raise ValueError(f"{label} database lacks table {table!r}")
        actual = {str(record[1]) for record in connection.execute(f"PRAGMA table_info({table})")}
        missing = columns - actual
        if missing:
            raise ValueError(f"{label} table {table!r} lacks columns {sorted(missing)}")


def _open_readonly(path: Path) -> sqlite3.Connection:
    connection = sqlite3.connect(
        path.resolve().as_uri() + "?mode=ro&immutable=1",
        uri=True,
    )
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA query_only=ON")
    return connection


def _load_input_metadata(  # noqa: C901
    *,
    database_path: Path,
    metadata_path: Path,
    rows: Rows,
) -> tuple[dict[str, object], Path, Path]:
    for path in (database_path, metadata_path):
        if not path.exists():
            raise FileNotFoundError(path)
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    if metadata.get("status") != "complete":
        raise ValueError("Step 5 requires completed M4d metadata")
    if metadata.get("schema_version") != INPUT_SCHEMA:
        raise ValueError("Step 5 received an unsupported M4d schema")
    recorded_database = metadata.get("database_path")
    if not isinstance(recorded_database, str):
        raise ValueError("M4d metadata lacks database_path")
    if Path(recorded_database).resolve() != database_path.resolve():
        raise ValueError("M4d database path does not match its metadata")
    recorded_metadata = metadata.get("metadata_path")
    if not isinstance(recorded_metadata, str):
        raise ValueError("M4d metadata lacks metadata_path")
    if Path(recorded_metadata).resolve() != metadata_path.resolve():
        raise ValueError("M4d metadata self-provenance does not match")
    available = {tuple(int(value) for value in item) for item in metadata.get("rows", [])}
    if not set(rows) <= available:
        raise ValueError("requested Step 5 rows are absent from M4d metadata")
    m4b_value = metadata.get("input_m4b_database_path")
    m4c_value = metadata.get("input_m4c_database_path")
    if not isinstance(m4b_value, str) or not isinstance(m4c_value, str):
        raise ValueError("M4d metadata lacks upstream database paths")
    return metadata, Path(m4b_value), Path(m4c_value)


def _validate_input_hash(
    path: Path,
    metadata: Mapping[str, object],
    field: str,
) -> None:
    if not path.exists():
        raise FileNotFoundError(path)
    expected = metadata.get(field)
    if not isinstance(expected, str) or _sha256(path) != expected:
        raise ValueError(f"upstream dependency failed hash field {field!r}")


def _load_rows(
    connection: sqlite3.Connection,
    rows: Rows,
) -> dict[int, RowSpec]:
    selected: dict[int, RowSpec] = {}
    for key in rows:
        record = connection.execute(
            "SELECT * FROM rows WHERE n = ? AND u = ?",
            key,
        ).fetchone()
        if record is None:
            raise ValueError(f"M4d database lacks row {key}")
        row_id = int(record["row_id"])
        selected[row_id] = RowSpec(
            row_id=row_id,
            n=int(record["n"]),
            u=int(record["u"]),
            denominator=int(record["denominator"]),
            increments=_decode_vector(
                record["increments"],
                field="rows.increments",
            ),
            weights=_decode_vector(record["weights"], field="rows.weights"),
            m4b_row_id=int(record["m4b_row_id"]),
            m4c_row_id=int(record["m4c_row_id"]),
        )
    return selected


def _load_endpoint(
    connection: sqlite3.Connection,
    *,
    endpoint_id: int,
    row: RowSpec,
) -> tuple[Endpoint, sqlite3.Row]:
    record = connection.execute(
        "SELECT * FROM endpoints WHERE endpoint_id = ?",
        (endpoint_id,),
    ).fetchone()
    if record is None:
        raise ValueError(f"M4d endpoint {endpoint_id} is absent")
    if int(record["row_id"]) != row.row_id:
        raise ProbeInvariantError("endpoint row does not match its transition")
    arcs = [
        {
            "arc_index": int(arc["arc_index"]),
            "start": int(arc["start_phase"]),
            "stop": int(arc["stop_phase"]),
            "phases": _decode_vector(
                arc["phases"],
                field="native_return_arcs.phases",
            ),
            "length": int(arc["length"]),
            "dyadic": int(arc["dyadic"]),
            "ternary": int(arc["ternary"]),
            "dense_theta": int(arc["dense_theta"]),
            "peeled_theta": int(arc["peeled_theta"]),
            "factor_numerator": int(arc["factor_numerator"]),
            "factor_denominator": int(arc["factor_denominator"]),
        }
        for arc in connection.execute(
            """
            SELECT * FROM native_return_arcs
            WHERE endpoint_id = ? ORDER BY arc_index
            """,
            (endpoint_id,),
        )
    ]
    endpoint = Endpoint(
        endpoint_id=endpoint_id,
        namespace=str(record["namespace"]),
        input_vertex_id=int(record["input_vertex_id"]),
        row=row,
        levels=_decode_vector(record["levels"], field="endpoint.levels"),
        height=int(record["height"]),
        source=_decode_vector(record["source"], field="endpoint.source"),
        response=_decode_vector(
            record["response_numerators"],
            field="endpoint.response_numerators",
        ),
        character=int(record["character"]),
        residue=int(record["residue"]),
        integral_response=bool(record["integral_response"]),
        return_scope=str(record["return_scope"]),
        top_indicator=_optional_vector(
            record["top_indicator"],
            field="endpoint.top_indicator",
        ),
        peeled_source=_optional_vector(
            record["peeled_source"],
            field="endpoint.peeled_source",
        ),
        peeled_response=_optional_vector(
            record["peeled_response_numerators"],
            field="endpoint.peeled_response_numerators",
        ),
        boundaries=(
            _optional_vector(
                record["top_entrances"],
                field="endpoint.top_entrances",
            )
            or ()
        ),
        arcs=arcs,
        integral_scope=str(record["integral_scope"]),
    )
    if len(arcs) != int(record["native_arc_count"]):
        raise ProbeInvariantError("stored endpoint/native-arc count mismatch")
    return endpoint, record


def _accepted_parameters(
    *,
    transition: sqlite3.Row,
    family: str,
    m4b: sqlite3.Connection,
    m4c: sqlite3.Connection,
) -> tuple[dict[str, int], dict[str, object]]:
    """Map parameters only through authoritative upstream relational fields."""
    input_id = int(transition["input_transition_id"])
    source_id = int(transition["source_input_vertex_id"])
    target_id = int(transition["target_input_vertex_id"])
    if family == CAP_FAMILY:
        edge = m4b.execute(
            """
            SELECT edge_id, source_node_id, target_node_id, height_threshold
            FROM edges WHERE edge_id = ?
            """,
            (input_id,),
        ).fetchone()
        if edge is None or int(edge["source_node_id"]) != source_id or int(edge["target_node_id"]) != target_id:
            raise ProbeInvariantError("cap parameter mapping failed")
        return (
            {"height_threshold": int(edge["height_threshold"])},
            {"mapping": "m4b.edges.source_node_id_height_threshold"},
        )
    if family == NORMALIZED_FAMILY:
        edge = m4c.execute(
            """
            SELECT edge_id, left_vertex_id, right_vertex_id,
                   edited_phase, sign_left_to_right
            FROM normalized_edges WHERE edge_id = ?
            """,
            (input_id,),
        ).fetchone()
        if edge is None or int(edge["left_vertex_id"]) != source_id or int(edge["right_vertex_id"]) != target_id:
            raise ProbeInvariantError("normalized parameter mapping failed")
        return (
            {
                "edited_phase": int(edge["edited_phase"]),
                "sign": int(edge["sign_left_to_right"]),
            },
            {"mapping": "m4c.normalized_edges.left_vertex_phase_sign"},
        )
    if family != ROOTED_FAMILY:
        raise ValueError(f"unknown family {family!r}")
    edge = m4c.execute(
        """
        SELECT re.rooted_edge_id, re.source_root_id, re.target_root_id,
               re.source_normalized_vertex_id,
               re.target_normalized_vertex_id,
               re.source_root_shift, re.target_root_shift,
               re.source_inverse_phase, re.target_inverse_phase,
               re.self_loop, re.parallel_key, re.parallel_multiplicity,
               ne.left_vertex_id, ne.right_vertex_id,
               ne.edited_phase, ne.sign_left_to_right
        FROM rooted_edges re
        JOIN normalized_edges ne
          ON ne.edge_id = re.normalized_edge_id
        WHERE re.rooted_edge_id = ?
        """,
        (input_id,),
    ).fetchone()
    if (
        edge is None
        or int(edge["source_root_id"]) != source_id
        or int(edge["target_root_id"]) != target_id
        or int(edge["source_normalized_vertex_id"]) != int(edge["left_vertex_id"])
        or int(edge["target_normalized_vertex_id"]) != int(edge["right_vertex_id"])
    ):
        raise ProbeInvariantError("rooted occurrence parameter mapping failed")
    return (
        {
            "source_lift_phase": int(edge["source_inverse_phase"]),
            "edited_phase": int(edge["edited_phase"]),
            "sign": int(edge["sign_left_to_right"]),
        },
        {
            "mapping": "m4c.rooted_edges_join_normalized_edges_source_side",
            "source_root_shift": int(edge["source_root_shift"]),
            "target_root_shift": int(edge["target_root_shift"]),
            "target_inverse_phase": int(edge["target_inverse_phase"]),
            "self_loop": bool(edge["self_loop"]),
            "parallel_key": str(edge["parallel_key"]),
            "parallel_multiplicity": int(edge["parallel_multiplicity"]),
        },
    )


def _load_occurrences(  # noqa: C901
    *,
    m4d: sqlite3.Connection,
    m4b: sqlite3.Connection,
    m4c: sqlite3.Connection,
    rows: Mapping[int, RowSpec],
) -> tuple[dict[int, list[Occurrence]], dict[int, list[RejectedControl]]]:
    accepted: dict[int, list[Occurrence]] = defaultdict(list)
    rejected: dict[int, list[RejectedControl]] = defaultdict(list)
    endpoint_cache: dict[tuple[int, int], tuple[Endpoint, sqlite3.Row]] = {}

    def endpoint(row: RowSpec, endpoint_id: int) -> tuple[Endpoint, sqlite3.Row]:
        key = row.row_id, endpoint_id
        if key not in endpoint_cache:
            endpoint_cache[key] = _load_endpoint(
                m4d,
                endpoint_id=endpoint_id,
                row=row,
            )
        return endpoint_cache[key]

    records = tuple(
        m4d.execute(
            """
            SELECT * FROM transitions
            WHERE row_id IN ({})
            ORDER BY row_id, transition_id
            """.format(",".join("?" for _ in rows)),
            tuple(rows),
        )
    )
    for record in records:
        row = rows[int(record["row_id"])]
        namespace = str(record["namespace"])
        family = NAMESPACE_FAMILY.get(namespace)
        if family is None:
            raise ProbeInvariantError(f"unknown M4d namespace {namespace!r}")
        source, _source_record = endpoint(
            row,
            int(record["source_endpoint_id"]),
        )
        if str(record["transition_status"]) == "rejected":
            if family != NORMALIZED_FAMILY:
                raise ProbeInvariantError("only normalized controls may be rejected")
            attempt = m4c.execute(
                "SELECT * FROM edit_attempts WHERE attempt_id = ?",
                (int(record["input_transition_id"]),),
            ).fetchone()
            if (
                attempt is None
                or int(attempt["accepted"]) != 0
                or int(attempt["source_vertex_id"]) != source.input_vertex_id
            ):
                raise ProbeInvariantError("rejected-control mapping failed")
            truth = {
                "target_levels": _decode_vector(
                    attempt["target_levels"],
                    field="edit_attempt.target_levels",
                ),
                "outside_box_lower": int(attempt["outside_box_lower"]),
                "outside_box_upper": int(attempt["outside_box_upper"]),
                "normalization_lost": int(attempt["normalization_lost"]),
                "incoming_legality_failed": int(attempt["incoming_legality_failed"]),
                "outgoing_legality_failed": int(attempt["outgoing_legality_failed"]),
                "first_failure": attempt["first_failure"],
                "mathematically_accepted": 0,
            }
            rejected[row.row_id].append(
                RejectedControl(
                    transition_id=int(record["transition_id"]),
                    input_transition_id=int(record["input_transition_id"]),
                    row=row,
                    source=source,
                    parameters={
                        "edited_phase": int(attempt["phase"]),
                        "sign": int(attempt["sign"]),
                    },
                    truth=truth,
                )
            )
            continue
        if str(record["transition_status"]) != "accepted":
            raise ProbeInvariantError("transition status is not typed")
        if record["target_endpoint_id"] is None:
            raise ProbeInvariantError("accepted transition lacks target endpoint")
        target, target_record = endpoint(
            row,
            int(record["target_endpoint_id"]),
        )
        parameters, mapping_truth = _accepted_parameters(
            transition=record,
            family=family,
            m4b=m4b,
            m4c=m4c,
        )
        return_scope = str(record["return_scope"])
        return_truth = (
            _truth_return_payload(
                m4d,
                transition=record,
                target=target_record,
            )
            if return_scope == "applicable_positive_endpoints"
            else None
        )
        accepted[row.row_id].append(
            Occurrence(
                transition_id=int(record["transition_id"]),
                input_transition_id=int(record["input_transition_id"]),
                row=row,
                family=family,
                source=source,
                target=target,
                parameters=parameters,
                return_scope=return_scope,
                endpoint_truth=endpoint_core_truth(target_record),
                return_truth=return_truth,
                mapping_truth=mapping_truth,
            )
        )
    occurrence_keys: set[bytes] = set()
    for row_occurrences in accepted.values():
        for occurrence in row_occurrences:
            key = canonical_json_bytes(
                {
                    "n": occurrence.row.n,
                    "u": occurrence.row.u,
                    "family": occurrence.family,
                    "source_input_vertex_id": occurrence.source.input_vertex_id,
                    "parameters": occurrence.parameters,
                }
            )
            if key in occurrence_keys:
                raise ProbeInvariantError("source-only accepted occurrence key is not unique")
            occurrence_keys.add(key)
    rejected_keys: set[bytes] = set()
    for row_controls in rejected.values():
        for control in row_controls:
            key = canonical_json_bytes(
                {
                    "n": control.row.n,
                    "u": control.row.u,
                    "family": NORMALIZED_FAMILY,
                    "source_input_vertex_id": control.source.input_vertex_id,
                    "parameters": control.parameters,
                }
            )
            if key in rejected_keys:
                raise ProbeInvariantError("source-only rejected-control key is not unique")
            rejected_keys.add(key)
    return accepted, rejected


def _dependency_manifest() -> dict[str, object]:
    """Hash every code dependency that can affect fitted or decoded bytes."""
    source_paths = (
        Path(__file__),
        Path(inspect.getsourcefile(delete_cap) or ""),
        Path(inspect.getsourcefile(classify_edit) or ""),
        Path(inspect.getsourcefile(interval_coefficients) or ""),
        Path(inspect.getsourcefile(canonical_root) or ""),
        Path(inspect.getsourcefile(apply_bridge) or ""),
    )
    files: dict[str, str] = {}
    for path in source_paths:
        resolved = path.resolve()
        if not resolved.is_file():
            raise FileNotFoundError(resolved)
        files[str(resolved)] = _sha256(resolved)
    decoder_sources = {
        function.__name__: inspect.getsource(function)
        for function in (
            rewrite_cap_top_indicator,
            rewrite_cell_top_indicator,
            predict_top_indicator,
            _native_history,
            decode_return_history,
        )
    }
    decoder_source_sha256 = _sha256_bytes(length_delimited_json_bytes(decoder_sources))
    payload = {
        "decoder_version": DECODER_VERSION,
        "encoding": ENCODING_NAME,
        "files": files,
        "decoder_source_sha256": decoder_source_sha256,
    }
    return {
        **payload,
        "manifest_sha256": _sha256_bytes(length_delimited_json_bytes(payload)),
    }


def dictionary_document(
    active_families: Iterable[str],
    *,
    dependency_manifest_sha256: str,
) -> dict[str, object]:
    """Return the frozen dictionary document for one nested prefix."""
    active = tuple(sorted(set(active_families)))
    if set(active) - {CAP_FAMILY, NORMALIZED_FAMILY}:
        raise ValueError("rooted or unknown families cannot enter the flat dictionary")
    motifs = []
    for family in active:
        spec = MOTIF_SPECS[family]
        motifs.append(
            {
                "family": family,
                "layer": RETURN_LAYER,
                "motif_id": spec["motif_id"],
                "parameters": spec["parameters"],
                "free_integer_parameters": spec["free_integer_parameters"],
                "branches": spec["branches"],
                "decoder_version": DECODER_VERSION,
                "dependency_manifest_sha256": dependency_manifest_sha256,
                "pointwise_formula_width": 1,
                "guard_provenance_width": "u",
                "end_to_end_width": "u",
                "required_causal_width": "u",
                "cyclic_causal_radius": "u//2",
            }
        )
    return {
        "schema_version": SCHEMA_VERSION,
        "encoding": ENCODING_NAME,
        "decoder_version": DECODER_VERSION,
        "dependency_manifest_sha256": dependency_manifest_sha256,
        "motifs": motifs,
    }


def endpoint_codec_dictionary(
    *,
    dependency_manifest_sha256: str,
) -> dict[str, object]:
    """Return the separately charged exact operation-codec declaration."""
    codecs = (
        {
            "family": CAP_FAMILY,
            "opcode": "delete_cap",
            "parameters": MOTIF_SPECS[CAP_FAMILY]["parameters"],
        },
        {
            "family": NORMALIZED_FAMILY,
            "opcode": "signed_unit_cell_edit",
            "parameters": MOTIF_SPECS[NORMALIZED_FAMILY]["parameters"],
        },
        {
            "family": ROOTED_FAMILY,
            "opcode": "inverse_lift_edit_canonical_reroot",
            "parameters": MOTIF_SPECS[ROOTED_FAMILY]["parameters"],
            "flat_motif_evidence": False,
        },
    )
    document = {
        "schema_version": SCHEMA_VERSION,
        "layer": ENDPOINT_LAYER,
        "encoding": ENCODING_NAME,
        "dependency_manifest_sha256": dependency_manifest_sha256,
        "codecs": codecs,
    }
    encoded = length_delimited_json_bytes(document)
    family_bytes = {
        family: canonical_byte_count(
            {
                **document,
                "codecs": tuple(codec for codec in codecs if codec["family"] == family),
            }
        )
        for family in FAMILIES
    }
    return {
        "document": document,
        "sha256": _sha256_bytes(encoded),
        "bytes": len(encoded),
        "family_bytes": family_bytes,
    }


def dictionary_snapshot(
    active_families: Iterable[str],
    *,
    dependency_manifest_sha256: str,
) -> dict[str, object]:
    document = dictionary_document(
        active_families,
        dependency_manifest_sha256=dependency_manifest_sha256,
    )
    encoded = length_delimited_json_bytes(document)
    family_bytes = {}
    for family in FAMILIES:
        family_motifs = [motif for motif in document["motifs"] if motif["family"] == family]
        if not family_motifs:
            family_bytes[family] = 0
            continue
        family_document = {
            **document,
            "motifs": family_motifs,
        }
        family_bytes[family] = canonical_byte_count(family_document)
    return {
        "document": document,
        "sha256": _sha256_bytes(encoded),
        "bytes": len(encoded),
        "family_bytes": family_bytes,
        "motif_count": len(document["motifs"]),
        "active_families": tuple(motif["family"] for motif in document["motifs"]),
    }


def activate_row5_dictionary(
    evaluations: Sequence[CandidateEvaluation],
) -> frozenset[str]:
    """Apply the frozen first-prefix activation rule."""
    active: set[str] = set()
    for family in (CAP_FAMILY, NORMALIZED_FAMILY):
        family_evaluations = [
            item for item in evaluations if item.occurrence.family == family and item.occurrence.positive
        ]
        if family_evaluations and all(item.candidate_exact is True for item in family_evaluations):
            active.add(family)
    return frozenset(active)


def augment_after_row7(
    active_families: Iterable[str],
    evaluations: Sequence[CandidateEvaluation],
) -> frozenset[str]:
    """Apply only activation of an inactive predeclared indexed rule."""
    active = set(active_families)
    for family in (CAP_FAMILY, NORMALIZED_FAMILY):
        if family in active:
            continue
        residuals = [item for item in evaluations if item.occurrence.family == family and item.occurrence.positive]
        if residuals and all(item.candidate_exact is True for item in residuals):
            active.add(family)
    return frozenset(active)


class DurableRunStore:
    """Minimal fsyncing JSONL store with atomic checkpoint and metadata."""

    def __init__(
        self,
        *,
        record_path: Path,
        dictionary_path: Path,
        failure_path: Path,
        checkpoint_path: Path,
        metadata_path: Path,
        summary_path: Path,
        metadata: dict[str, object],
    ) -> None:
        self.record_path = record_path
        self.dictionary_path = dictionary_path
        self.failure_path = failure_path
        self.checkpoint_path = checkpoint_path
        self.metadata_path = metadata_path
        self.summary_path = summary_path
        self.metadata = metadata
        self.record_count = 0
        self.dictionary_count = 0
        self.failure_count = 0
        self.records = record_path.open("x", encoding="utf-8")
        self.dictionaries = dictionary_path.open("x", encoding="utf-8")
        self.failures = failure_path.open("x", encoding="utf-8")

    def append_record(self, payload: Mapping[str, object]) -> None:
        _append_jsonl(self.records, payload)
        self.record_count += 1

    def append_dictionary(self, payload: Mapping[str, object]) -> None:
        _append_jsonl(self.dictionaries, payload)
        self.dictionary_count += 1

    def append_failure(self, payload: Mapping[str, object]) -> None:
        _append_jsonl(self.failures, payload)
        self.failure_count += 1

    def checkpoint(
        self,
        *,
        stage: str,
        summary_text: str,
        extra: Mapping[str, object] | None = None,
    ) -> None:
        self.metadata["record_stream_records"] = self.record_count
        self.metadata["dictionary_stream_records"] = self.dictionary_count
        self.metadata["failure_stream_records"] = self.failure_count
        self.metadata["stage"] = stage
        if extra:
            self.metadata.update(extra)
        checkpoint = {
            "schema_version": SCHEMA_VERSION,
            "status": self.metadata["status"],
            "stage": stage,
            "record_stream_records": self.record_count,
            "dictionary_stream_records": self.dictionary_count,
            "failure_stream_records": self.failure_count,
            "active_families": self.metadata.get("active_families", ()),
            "dictionary_sha256": self.metadata.get("dictionary_sha256"),
            "elapsed_seconds": self.metadata.get("elapsed_seconds", 0.0),
            "operations_processed": self.metadata.get(
                "operations_processed",
                0,
            ),
            "sampling": self.metadata.get("sampling"),
            "random_seed": self.metadata.get("random_seed"),
        }
        _write_json_atomic(self.checkpoint_path, checkpoint)
        _write_json_atomic(self.metadata_path, self.metadata)
        _write_text_atomic(self.summary_path, summary_text)

    def reconcile(self) -> None:
        counts = (
            (_jsonl_count(self.record_path), self.record_count, "record"),
            (
                _jsonl_count(self.dictionary_path),
                self.dictionary_count,
                "dictionary",
            ),
            (_jsonl_count(self.failure_path), self.failure_count, "failure"),
        )
        for on_disk, durable, label in counts:
            if on_disk != durable:
                raise ProbeInvariantError(f"{label} stream count diverged: disk={on_disk} counter={durable}")

    def close(self) -> None:
        self.records.close()
        self.dictionaries.close()
        self.failures.close()


def _control_payload(
    source: Endpoint,
    parameters: Mapping[str, int],
) -> dict[str, object]:
    classification = classify_edit(
        source.levels,
        source.row.increments,
        int(parameters["edited_phase"]),
        int(parameters["sign"]),
    )
    return {
        "target_levels": tuple(classification["target"]),
        "outside_box_lower": int(classification["outside_box_lower"]),
        "outside_box_upper": int(classification["outside_box_upper"]),
        "normalization_lost": int(classification["normalization_lost"]),
        "incoming_legality_failed": int(classification["incoming_legality_failed"]),
        "outgoing_legality_failed": int(classification["outgoing_legality_failed"]),
        "first_failure": classification["first_failure"],
        "mathematically_accepted": int(classification["mathematically_accepted"]),
    }


def _evaluate_occurrence(  # noqa: C901
    occurrence: Occurrence,
    *,
    persist_prediction,
    persist_endpoint,
    persist_candidate,
) -> CandidateEvaluation:
    prediction: IndicatorPrediction | None = None
    prediction_nanoseconds = 0
    prediction_python_tracemalloc_peak_bytes = 0
    prediction_failure: dict[str, str] | None = None
    if occurrence.positive and occurrence.family != ROOTED_FAMILY:
        prediction_trace = _ScopedPythonAllocationPeak()
        with prediction_trace:
            prediction_started = time.perf_counter_ns()
            try:
                prediction = predict_top_indicator(
                    occurrence.family,
                    occurrence.source,
                    occurrence.parameters,
                )
                if prediction is None:
                    raise ProbeInvariantError("indexed candidate did not return a prediction")
            except (ValueError, ArithmeticError) as error:
                prediction_failure = {
                    "exception_type": type(error).__name__,
                    "exception_message": str(error),
                }
            finally:
                prediction_nanoseconds = time.perf_counter_ns() - prediction_started
        prediction_python_tracemalloc_peak_bytes = prediction_trace.peak_increment_bytes
        if prediction_failure is not None:
            persist_prediction(
                {
                    "record_type": "indicator_prediction_failure",
                    "transition_id": occurrence.transition_id,
                    "n": occurrence.row.n,
                    "u": occurrence.row.u,
                    "family": occurrence.family,
                    "parameters": occurrence.parameters,
                    "candidate_attempted": True,
                    "candidate_exact": False,
                    "failure_stage": "source_only_prediction",
                    **prediction_failure,
                    "target_fields_exposed": (),
                    "barrier_status": "durable_before_target_core",
                    "prediction_nanoseconds": prediction_nanoseconds,
                    "prediction_python_tracemalloc_peak_bytes": (prediction_python_tracemalloc_peak_bytes),
                    "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
                    "required_causal_width": occurrence.row.u,
                    "cyclic_causal_radius": occurrence.row.u // 2,
                }
            )
        else:
            if prediction is None:
                raise ProbeInvariantError("prediction state disappeared")
            persist_prediction(
                {
                    "record_type": "indicator_prediction",
                    "transition_id": occurrence.transition_id,
                    "n": occurrence.row.n,
                    "u": occurrence.row.u,
                    "family": occurrence.family,
                    "parameters": occurrence.parameters,
                    "branch": prediction.branch,
                    "predicted_indicator_sha256": prediction.sha256,
                    "predicted_indicator": prediction.indicator,
                    "target_fields_exposed": (),
                    "barrier_status": "durable_before_target_core",
                    "prediction_nanoseconds": prediction_nanoseconds,
                    "prediction_python_tracemalloc_peak_bytes": (prediction_python_tracemalloc_peak_bytes),
                    "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
                    "pointwise_formula_width": prediction.pointwise_formula_width,
                    "guard_provenance_width": prediction.guard_provenance_width,
                    "end_to_end_width": prediction.end_to_end_width,
                    "required_causal_width": prediction.required_causal_width,
                    "cyclic_causal_radius": occurrence.row.u // 2,
                }
            )

    endpoint_trace = _ScopedPythonAllocationPeak()
    with endpoint_trace:
        endpoint_started = time.perf_counter_ns()
        codec = endpoint_codec(
            occurrence.family,
            occurrence.source,
            occurrence.parameters,
        )
        endpoint_elapsed = time.perf_counter_ns() - endpoint_started
    endpoint_python_tracemalloc_peak_bytes = endpoint_trace.peak_increment_bytes
    endpoint_exact = canonical_json_bytes(codec.payload) == canonical_json_bytes(occurrence.endpoint_truth)
    if not endpoint_exact:
        raise ProbeInvariantError(f"endpoint codec mismatch on transition {occurrence.transition_id}")
    rooted_mapping_exact: bool | None = None
    if occurrence.family == ROOTED_FAMILY:
        rooted_mapping_exact = (
            int(codec.auxiliary["source_root_shift"]) == int(occurrence.mapping_truth["source_root_shift"])
            and int(codec.auxiliary["target_root_shift"]) == int(occurrence.mapping_truth["target_root_shift"])
            and int(codec.auxiliary["target_inverse_phase"]) == int(occurrence.mapping_truth["target_inverse_phase"])
            and bool(codec.auxiliary["derived_self_loop"]) == bool(occurrence.mapping_truth["self_loop"])
        )
        if not rooted_mapping_exact:
            raise ProbeInvariantError(f"rooted lift mismatch on transition {occurrence.transition_id}")
    endpoint_sequence_slots = _endpoint_selected_sequence_slot_proxy(
        occurrence.family,
        occurrence.row.u,
    )
    persist_endpoint(
        {
            "record_type": "layer_score",
            "transition_id": occurrence.transition_id,
            "n": occurrence.row.n,
            "u": occurrence.row.u,
            "family": occurrence.family,
            "layer": (ROOTED_BASELINE_LAYER if occurrence.family == ROOTED_FAMILY else ENDPOINT_LAYER),
            "stratum": ("positive_accepted" if occurrence.positive else "height_zero_control"),
            "parameters": occurrence.parameters,
            "free_integer_parameters": MOTIF_SPECS[occurrence.family]["free_integer_parameters"],
            "exact": endpoint_exact,
            "rooted_mapping_exact": rooted_mapping_exact,
            "raw_bytes": canonical_byte_count(occurrence.endpoint_truth),
            "opcode_bytes": canonical_byte_count(
                {
                    "family": occurrence.family,
                    "parameters": occurrence.parameters,
                }
            ),
            "encoded_bytes": canonical_byte_count(
                {
                    "family": occurrence.family,
                    "parameters": occurrence.parameters,
                }
            ),
            "materialized_codec_output_canonical_bytes_not_charged": canonical_byte_count(codec.payload),
            "materialized_payload_deep_size_bytes_proxy": _deep_size(codec.auxiliary),
            "materialized_payload_role": "codec_working_payload_not_peak_auxiliary_memory",
            "codec_dictionary_charged_separately": True,
            "decoder_nanoseconds": endpoint_elapsed,
            "timing_scope": ENDPOINT_TIMING_SCOPE,
            "decoder_python_tracemalloc_peak_bytes": (endpoint_python_tracemalloc_peak_bytes),
            "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
            "declared_auxiliary_growth_law": ENDPOINT_AUXILIARY_GROWTH_LAW,
            "selected_sequence_slot_proxy": endpoint_sequence_slots,
            "selected_sequence_scalar_slot_count": endpoint_sequence_slots["selected_sequence_scalar_slot_count"],
            "declared_selected_sequence_growth_law": endpoint_sequence_slots["declared_growth_law"],
            "codec_output_sha256": _sha256_bytes(length_delimited_json_bytes(codec.payload)),
            "target_sha256": _sha256_bytes(length_delimited_json_bytes(occurrence.endpoint_truth)),
            "pointwise_formula_width": occurrence.row.u,
            "guard_provenance_width": occurrence.row.u,
            "end_to_end_width": occurrence.row.u,
            "required_causal_width": occurrence.row.u,
            "cyclic_causal_radius": occurrence.row.u // 2,
            "width_to_row_ratio": 1.0,
            "source_dependence_row_global": True,
            "flat_motif_evidence": False,
            "rooted_shift_audit": (
                {
                    "derived_source_root_signature": codec.auxiliary["derived_source_root_signature"],
                    "derived_target_root_signature": codec.auxiliary["derived_target_root_signature"],
                    "derived_parallel_class": codec.auxiliary["derived_parallel_class"],
                    "derived_occurrence_key": codec.auxiliary["derived_occurrence_key"],
                    "derived_source_root_shift": codec.auxiliary["source_root_shift"],
                    "derived_target_root_shift": codec.auxiliary["target_root_shift"],
                    "derived_target_inverse_phase": codec.auxiliary["target_inverse_phase"],
                    "derived_self_loop": codec.auxiliary["derived_self_loop"],
                    "stored_source_root_shift": occurrence.mapping_truth["source_root_shift"],
                    "stored_target_root_shift": occurrence.mapping_truth["target_root_shift"],
                    "stored_target_inverse_phase": occurrence.mapping_truth["target_inverse_phase"],
                    "stored_self_loop": occurrence.mapping_truth["self_loop"],
                    "stored_parallel_key": occurrence.mapping_truth["parallel_key"],
                    "stored_parallel_multiplicity": occurrence.mapping_truth["parallel_multiplicity"],
                    "derived_mapping_exact": rooted_mapping_exact,
                    "derived_mapping_role": (
                        "identifier_free_reconstruction_from_row_source_and_occurrence_parameters"
                    ),
                    "parallel_annotation_role": "global_graph_baseline_audit_not_motif_input",
                }
                if occurrence.family == ROOTED_FAMILY
                else None
            ),
        }
    )
    if not occurrence.positive:
        return CandidateEvaluation(
            occurrence=occurrence,
            prediction=None,
            candidate_attempted=False,
            candidate_payload=None,
            candidate_exact=None,
            candidate_failure_stage=None,
            prediction_nanoseconds=0,
            kernel_nanoseconds=0,
            end_to_end_decoder_nanoseconds=0,
            prediction_python_tracemalloc_peak_bytes=0,
            kernel_python_tracemalloc_peak_bytes=0,
            declared_auxiliary_growth_law=(INACTIVE_RETURN_AUXILIARY_GROWTH_LAW),
            materialized_output_deep_size_bytes_proxy=0,
            selected_sequence_slot_proxy=_inactive_return_selected_sequence_slot_proxy(
                occurrence.row.u,
                scope="height-zero endpoint outside return-history scope",
            ),
        )
    if occurrence.return_truth is None:
        raise ProbeInvariantError("positive occurrence lacks return truth")
    if occurrence.family == ROOTED_FAMILY:
        persist_candidate(
            {
                "record_type": "candidate_audit",
                "transition_id": occurrence.transition_id,
                "n": occurrence.row.n,
                "u": occurrence.row.u,
                "family": occurrence.family,
                "layer": RETURN_LAYER,
                "candidate_attempted": False,
                "candidate_available": False,
                "candidate_exact": None,
                "reason": "disabled_by_entry_15_hierarchical_only",
                "raw_target_sha256": _sha256_bytes(length_delimited_json_bytes(occurrence.return_truth)),
            }
        )
        return CandidateEvaluation(
            occurrence=occurrence,
            prediction=None,
            candidate_attempted=False,
            candidate_payload=None,
            candidate_exact=None,
            candidate_failure_stage=None,
            prediction_nanoseconds=0,
            kernel_nanoseconds=0,
            end_to_end_decoder_nanoseconds=0,
            prediction_python_tracemalloc_peak_bytes=0,
            kernel_python_tracemalloc_peak_bytes=0,
            declared_auxiliary_growth_law=(INACTIVE_RETURN_AUXILIARY_GROWTH_LAW),
            materialized_output_deep_size_bytes_proxy=0,
            selected_sequence_slot_proxy=_inactive_return_selected_sequence_slot_proxy(
                occurrence.row.u,
                scope="rooted return candidate disabled by Entry 15",
            ),
        )
    return_sequence_slots = _return_selected_sequence_slot_proxy(occurrence.row.u)
    if prediction_failure is not None:
        persist_candidate(
            {
                "record_type": "candidate_audit",
                "transition_id": occurrence.transition_id,
                "n": occurrence.row.n,
                "u": occurrence.row.u,
                "family": occurrence.family,
                "layer": RETURN_LAYER,
                "candidate_attempted": True,
                "candidate_available": False,
                "candidate_exact": False,
                "failure_stage": "source_only_prediction",
                **prediction_failure,
                "raw_target_sha256": _sha256_bytes(length_delimited_json_bytes(occurrence.return_truth)),
                "prediction_nanoseconds": prediction_nanoseconds,
                "kernel_nanoseconds": 0,
                "end_to_end_decoder_nanoseconds": prediction_nanoseconds,
                "timing_scope": RETURN_TIMING_SCOPE,
                "prediction_python_tracemalloc_peak_bytes": (prediction_python_tracemalloc_peak_bytes),
                "kernel_python_tracemalloc_peak_bytes": 0,
                "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
                "declared_auxiliary_growth_law": (RETURN_AUXILIARY_GROWTH_LAW),
                "materialized_output_deep_size_bytes_proxy": 0,
                "selected_sequence_slot_proxy": return_sequence_slots,
            }
        )
        return CandidateEvaluation(
            occurrence=occurrence,
            prediction=None,
            candidate_attempted=True,
            candidate_payload=None,
            candidate_exact=False,
            candidate_failure_stage="source_only_prediction",
            prediction_nanoseconds=prediction_nanoseconds,
            kernel_nanoseconds=0,
            end_to_end_decoder_nanoseconds=prediction_nanoseconds,
            prediction_python_tracemalloc_peak_bytes=(prediction_python_tracemalloc_peak_bytes),
            kernel_python_tracemalloc_peak_bytes=0,
            declared_auxiliary_growth_law=RETURN_AUXILIARY_GROWTH_LAW,
            materialized_output_deep_size_bytes_proxy=0,
            selected_sequence_slot_proxy=return_sequence_slots,
        )
    if prediction is None:
        raise ProbeInvariantError("indexed positive occurrence lacks prediction")
    candidate_failure: dict[str, str] | None = None
    candidate: dict[str, object] | None = None
    kernel_trace = _ScopedPythonAllocationPeak()
    with kernel_trace:
        decode_started = time.perf_counter_ns()
        try:
            candidate = decode_return_history(
                occurrence.source,
                codec.core,
                prediction,
            )
        except (ValueError, ArithmeticError) as error:
            candidate_failure = {
                "exception_type": type(error).__name__,
                "exception_message": str(error),
            }
        finally:
            kernel_nanoseconds = time.perf_counter_ns() - decode_started
    kernel_python_tracemalloc_peak_bytes = kernel_trace.peak_increment_bytes
    end_to_end_nanoseconds = prediction_nanoseconds + kernel_nanoseconds
    if candidate_failure is not None:
        persist_candidate(
            {
                "record_type": "candidate_audit",
                "transition_id": occurrence.transition_id,
                "n": occurrence.row.n,
                "u": occurrence.row.u,
                "family": occurrence.family,
                "layer": RETURN_LAYER,
                "candidate_attempted": True,
                "candidate_available": False,
                "candidate_exact": False,
                "failure_stage": "post_barrier_return_kernel",
                **candidate_failure,
                "branch": prediction.branch,
                "predicted_indicator_sha256": prediction.sha256,
                "raw_target_sha256": _sha256_bytes(length_delimited_json_bytes(occurrence.return_truth)),
                "prediction_nanoseconds": prediction_nanoseconds,
                "kernel_nanoseconds": kernel_nanoseconds,
                "end_to_end_decoder_nanoseconds": end_to_end_nanoseconds,
                "timing_scope": RETURN_TIMING_SCOPE,
                "prediction_python_tracemalloc_peak_bytes": (prediction_python_tracemalloc_peak_bytes),
                "kernel_python_tracemalloc_peak_bytes": (kernel_python_tracemalloc_peak_bytes),
                "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
                "declared_auxiliary_growth_law": (RETURN_AUXILIARY_GROWTH_LAW),
                "materialized_output_deep_size_bytes_proxy": 0,
                "selected_sequence_slot_proxy": return_sequence_slots,
            }
        )
        return CandidateEvaluation(
            occurrence=occurrence,
            prediction=prediction,
            candidate_attempted=True,
            candidate_payload=None,
            candidate_exact=False,
            candidate_failure_stage="post_barrier_return_kernel",
            prediction_nanoseconds=prediction_nanoseconds,
            kernel_nanoseconds=kernel_nanoseconds,
            end_to_end_decoder_nanoseconds=end_to_end_nanoseconds,
            prediction_python_tracemalloc_peak_bytes=(prediction_python_tracemalloc_peak_bytes),
            kernel_python_tracemalloc_peak_bytes=(kernel_python_tracemalloc_peak_bytes),
            declared_auxiliary_growth_law=RETURN_AUXILIARY_GROWTH_LAW,
            materialized_output_deep_size_bytes_proxy=0,
            selected_sequence_slot_proxy=return_sequence_slots,
        )
    if candidate is None:
        raise ProbeInvariantError("return-kernel candidate state disappeared")
    candidate_exact = canonical_json_bytes(candidate) == canonical_json_bytes(occurrence.return_truth)
    materialized_output_bytes = _deep_size(candidate)
    persist_candidate(
        {
            "record_type": "candidate_audit",
            "transition_id": occurrence.transition_id,
            "n": occurrence.row.n,
            "u": occurrence.row.u,
            "family": occurrence.family,
            "layer": RETURN_LAYER,
            "candidate_attempted": True,
            "candidate_available": True,
            "candidate_exact": candidate_exact,
            "branch": prediction.branch,
            "predicted_indicator_sha256": prediction.sha256,
            "candidate_sha256": _sha256_bytes(length_delimited_json_bytes(candidate)),
            "raw_target_sha256": _sha256_bytes(length_delimited_json_bytes(occurrence.return_truth)),
            "prediction_nanoseconds": prediction_nanoseconds,
            "kernel_nanoseconds": kernel_nanoseconds,
            "end_to_end_decoder_nanoseconds": end_to_end_nanoseconds,
            "timing_scope": RETURN_TIMING_SCOPE,
            "prediction_python_tracemalloc_peak_bytes": (prediction_python_tracemalloc_peak_bytes),
            "kernel_python_tracemalloc_peak_bytes": (kernel_python_tracemalloc_peak_bytes),
            "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
            "declared_auxiliary_growth_law": RETURN_AUXILIARY_GROWTH_LAW,
            "materialized_output_deep_size_bytes_proxy": materialized_output_bytes,
            "selected_sequence_slot_proxy": return_sequence_slots,
        }
    )
    return CandidateEvaluation(
        occurrence=occurrence,
        prediction=prediction,
        candidate_attempted=True,
        candidate_payload=candidate,
        candidate_exact=candidate_exact,
        candidate_failure_stage=None,
        prediction_nanoseconds=prediction_nanoseconds,
        kernel_nanoseconds=kernel_nanoseconds,
        end_to_end_decoder_nanoseconds=end_to_end_nanoseconds,
        prediction_python_tracemalloc_peak_bytes=(prediction_python_tracemalloc_peak_bytes),
        kernel_python_tracemalloc_peak_bytes=(kernel_python_tracemalloc_peak_bytes),
        declared_auxiliary_growth_law=RETURN_AUXILIARY_GROWTH_LAW,
        materialized_output_deep_size_bytes_proxy=materialized_output_bytes,
        selected_sequence_slot_proxy=return_sequence_slots,
    )


def _score_evaluation(
    evaluation: CandidateEvaluation,
    *,
    active_families: frozenset[str],
    dictionary_sha256: str,
    nested_stage: str,
) -> dict[str, object]:
    occurrence = evaluation.occurrence
    if occurrence.return_truth is None:
        raise ValueError("only positive return evaluations can be scored")
    active = occurrence.family in active_families
    motif_spec = MOTIF_SPECS[occurrence.family]
    candidate_attempted = evaluation.candidate_attempted
    candidate_available = evaluation.candidate_payload is not None
    exact = evaluation.candidate_exact is True
    motif_use = active and candidate_attempted and exact
    false_reconstruction = active and candidate_attempted and not exact
    residual = not motif_use
    raw_bytes = canonical_byte_count(occurrence.return_truth)
    motif_reference_bytes = canonical_byte_count({"motif": motif_spec["motif_id"]}) if motif_use else 0
    parameter_bytes = canonical_byte_count(occurrence.parameters) if motif_use else 0
    residual_bytes = raw_bytes if residual else 0
    return {
        "record_type": "nested_score",
        "transition_id": occurrence.transition_id,
        "n": occurrence.row.n,
        "u": occurrence.row.u,
        "nested_stage": nested_stage,
        "family": occurrence.family,
        "layer": RETURN_LAYER,
        "stratum": "positive_accepted",
        "dictionary_sha256": dictionary_sha256,
        "motif_active": active,
        "motif_id": motif_spec["motif_id"] if active else None,
        "parameters": occurrence.parameters,
        "candidate_attempted": candidate_attempted,
        "candidate_available": candidate_available,
        "candidate_exact": evaluation.candidate_exact,
        "candidate_failure_stage": evaluation.candidate_failure_stage,
        "encoded_exact": motif_use,
        "false_reconstruction": false_reconstruction,
        "residual": residual,
        "residual_reason": (
            None
            if motif_use
            else (
                "inactive_no_flat_candidate"
                if not candidate_attempted
                else (
                    f"candidate_failure_{evaluation.candidate_failure_stage}"
                    if evaluation.candidate_failure_stage is not None
                    else ("inactive_cold_start" if not active else "active_candidate_mismatch")
                )
            )
        ),
        "branch": (evaluation.prediction.branch if evaluation.prediction is not None else None),
        "raw_bytes": raw_bytes,
        "motif_reference_bytes": motif_reference_bytes,
        "parameter_bytes": parameter_bytes,
        "per_use_bytes": motif_reference_bytes + parameter_bytes,
        "residual_bytes": residual_bytes,
        "charged_bytes_excluding_dictionary": (motif_reference_bytes + parameter_bytes + residual_bytes),
        "free_integer_parameters": (motif_spec["free_integer_parameters"] if active else 0),
        "pointwise_formula_width": (
            evaluation.prediction.pointwise_formula_width if evaluation.prediction is not None else occurrence.row.u
        ),
        "guard_provenance_width": occurrence.row.u,
        "end_to_end_width": occurrence.row.u,
        "required_causal_width": occurrence.row.u,
        "cyclic_causal_radius": occurrence.row.u // 2,
        "width_to_row_ratio": 1.0,
        "source_dependence_row_global": True,
        "prediction_nanoseconds": evaluation.prediction_nanoseconds,
        "kernel_nanoseconds": evaluation.kernel_nanoseconds,
        "end_to_end_decoder_nanoseconds": evaluation.end_to_end_decoder_nanoseconds,
        "timing_scope": RETURN_TIMING_SCOPE,
        "prediction_python_tracemalloc_peak_bytes": (evaluation.prediction_python_tracemalloc_peak_bytes),
        "kernel_python_tracemalloc_peak_bytes": (evaluation.kernel_python_tracemalloc_peak_bytes),
        "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
        "declared_auxiliary_growth_law": (evaluation.declared_auxiliary_growth_law),
        "materialized_output_deep_size_bytes_proxy": (evaluation.materialized_output_deep_size_bytes_proxy),
        "selected_sequence_scalar_slot_count": evaluation.selected_sequence_slot_proxy[
            "selected_sequence_scalar_slot_count"
        ],
        "declared_selected_sequence_growth_law": evaluation.selected_sequence_slot_proxy["declared_growth_law"],
        "raw_target_sha256": _sha256_bytes(length_delimited_json_bytes(occurrence.return_truth)),
        "residual_payload": occurrence.return_truth if residual else None,
    }


def _aggregate_metrics(
    score_records: Sequence[dict[str, object]],
    *,
    snapshots_by_row: Mapping[tuple[int, int], Mapping[str, object]],
) -> dict[str, object]:
    """Aggregate the frozen Entry 11 metrics without pooling families."""
    by_row_family: dict[tuple[int, int, str], list[dict[str, object]]] = defaultdict(list)
    for record in score_records:
        by_row_family[(int(record["n"]), int(record["u"]), str(record["family"]))].append(record)
    family_rows: list[dict[str, object]] = []
    for (n, u, family), records in sorted(by_row_family.items()):
        residuals = [record for record in records if bool(record["residual"])]
        active = any(bool(record["motif_active"]) for record in records)
        family_dictionary_bytes = int(snapshots_by_row[(n, u)]["family_bytes"][family])
        raw_bytes = sum(int(record["raw_bytes"]) for record in records)
        use_bytes = sum(int(record["per_use_bytes"]) for record in records)
        residual_bytes = sum(int(record["residual_bytes"]) for record in records)
        charged = family_dictionary_bytes + use_bytes + residual_bytes
        branches = Counter(str(record["branch"]) for record in records)
        family_rows.append(
            {
                "n": n,
                "u": u,
                "family": family,
                "layer": RETURN_LAYER,
                "positive_transitions": len(records),
                "candidate_exact": sum(record["candidate_exact"] is True for record in records),
                "encoded_exact": sum(bool(record["encoded_exact"]) for record in records),
                "reconstruction_fraction": (sum(bool(record["encoded_exact"]) for record in records) / len(records)),
                "false_reconstructions": sum(bool(record["false_reconstruction"]) for record in records),
                "ambiguity_count": 0,
                "residual_count": len(residuals),
                "residual_fraction": len(residuals) / len(records),
                "dictionary_active": active,
                "dictionary_motifs": int(active),
                "dictionary_to_transition_ratio": (int(active) / len(records)),
                "dictionary_bytes": family_dictionary_bytes,
                "motif_use_bytes": use_bytes,
                "residual_bytes": residual_bytes,
                "raw_bytes": raw_bytes,
                "total_charged_bytes": charged,
                "compression_ratio": charged / raw_bytes,
                "free_integer_parameters": (int(MOTIF_SPECS[family]["free_integer_parameters"]) if active else 0),
                "parameter_ranges": {
                    parameter: (
                        min(int(record["parameters"][parameter]) for record in records),
                        max(int(record["parameters"][parameter]) for record in records),
                    )
                    for parameter in MOTIF_SPECS[family]["parameters"]
                },
                "branch_counts": dict(sorted(branches.items())),
                "residual_family_count": int(bool(residuals)),
                "singleton_residual_fraction": (1.0 if len(residuals) == 1 else 0.0),
                "pointwise_formula_width": max(int(record["pointwise_formula_width"]) for record in records),
                "guard_provenance_width": u,
                "end_to_end_width": u,
                "required_causal_width": u,
                "cyclic_causal_radius": u // 2,
                "width_to_row_ratio": 1.0,
                "source_dependence_row_global": True,
                "prediction_nanoseconds_total": sum(int(record["prediction_nanoseconds"]) for record in records),
                "prediction_nanoseconds_max": max(int(record["prediction_nanoseconds"]) for record in records),
                "kernel_nanoseconds_total": sum(int(record["kernel_nanoseconds"]) for record in records),
                "kernel_nanoseconds_max": max(int(record["kernel_nanoseconds"]) for record in records),
                "end_to_end_decoder_nanoseconds_total": sum(
                    int(record["end_to_end_decoder_nanoseconds"]) for record in records
                ),
                "end_to_end_decoder_nanoseconds_max": max(
                    int(record["end_to_end_decoder_nanoseconds"]) for record in records
                ),
                "timing_scope": RETURN_TIMING_SCOPE,
                "prediction_python_tracemalloc_peak_bytes_max": max(
                    int(record["prediction_python_tracemalloc_peak_bytes"]) for record in records
                ),
                "kernel_python_tracemalloc_peak_bytes_max": max(
                    int(record["kernel_python_tracemalloc_peak_bytes"]) for record in records
                ),
                "decoder_stage_python_tracemalloc_peak_bytes_max": max(
                    max(
                        int(record["prediction_python_tracemalloc_peak_bytes"]),
                        int(record["kernel_python_tracemalloc_peak_bytes"]),
                    )
                    for record in records
                ),
                "python_allocation_trace_scope": (PYTHON_ALLOCATION_TRACE_SCOPE),
                "declared_auxiliary_growth_laws": tuple(
                    sorted({str(record["declared_auxiliary_growth_law"]) for record in records})
                ),
                "materialized_output_deep_size_bytes_proxy_max": max(
                    int(record["materialized_output_deep_size_bytes_proxy"]) for record in records
                ),
                "selected_sequence_scalar_slot_count_max": max(
                    int(record["selected_sequence_scalar_slot_count"]) for record in records
                ),
                "declared_selected_sequence_growth_laws": tuple(
                    sorted({str(record["declared_selected_sequence_growth_law"]) for record in records})
                ),
            }
        )

    row_totals: list[dict[str, object]] = []
    for key in DEFAULT_ROWS:
        records = [record for record in score_records if (int(record["n"]), int(record["u"])) == key]
        snapshot = snapshots_by_row[key]
        raw_bytes = sum(int(record["raw_bytes"]) for record in records)
        use_bytes = sum(int(record["per_use_bytes"]) for record in records)
        residual_bytes = sum(int(record["residual_bytes"]) for record in records)
        dictionary_bytes = int(snapshot["bytes"])
        charged = dictionary_bytes + use_bytes + residual_bytes
        row_totals.append(
            {
                "n": key[0],
                "u": key[1],
                "positive_transitions": len(records),
                "motif_count": int(snapshot["motif_count"]),
                "dictionary_sha256": snapshot["sha256"],
                "dictionary_bytes": dictionary_bytes,
                "motif_use_bytes": use_bytes,
                "residual_bytes": residual_bytes,
                "raw_bytes": raw_bytes,
                "total_charged_bytes": charged,
                "compression_ratio": charged / raw_bytes,
                "residual_count": sum(bool(record["residual"]) for record in records),
                "false_reconstructions": sum(bool(record["false_reconstruction"]) for record in records),
            }
        )
    residual_counts = Counter(str(record["family"]) for record in score_records if bool(record["residual"]))
    return {
        "timing_scope": RETURN_TIMING_SCOPE,
        "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
        "family_rows": family_rows,
        "row_totals": row_totals,
        "family_sizes": {
            family: sum(str(record["family"]) == family for record in score_records) for family in FAMILIES
        },
        "residual_family_sizes": dict(sorted(residual_counts.items())),
        "residual_family_count": len(residual_counts),
        "singleton_residual_fraction": (
            sum(count == 1 for count in residual_counts.values()) / len(residual_counts) if residual_counts else 0.0
        ),
        "selected_sequence_slot_growth": [
            {
                "n": n,
                "u": u,
                "maximum_selected_sequence_scalar_slot_count": max(
                    (
                        int(record["selected_sequence_scalar_slot_count"])
                        for record in score_records
                        if (int(record["n"]), int(record["u"])) == (n, u)
                    ),
                    default=0,
                ),
                "declared_growth_laws": tuple(
                    sorted(
                        {
                            str(record["declared_selected_sequence_growth_law"])
                            for record in score_records
                            if (int(record["n"]), int(record["u"])) == (n, u)
                        }
                    )
                ),
                "measurement_role": (
                    "selected_sequence_count_not_auxiliary_memory_measurement_or_working_memory_bound"
                ),
            }
            for n, u in DEFAULT_ROWS
        ],
    }


def _aggregate_baseline_metrics(
    records: Sequence[dict[str, object]],
    *,
    family_codec_bytes: Mapping[str, object],
) -> dict[str, object]:
    """Aggregate unpooled endpoint/control codec diagnostics.

    Each standalone family codec document is charged exactly once, to that
    family's lexicographically first ``(n,u,layer,stratum)`` cell.  Every cell
    also reports the reusable family codec reference size, so the allocation
    is auditable without duplicating dictionary bytes in panel totals.
    """
    grouped: dict[
        tuple[int, int, str, str, str],
        list[dict[str, object]],
    ] = defaultdict(list)
    for record in records:
        key = (
            int(record["n"]),
            int(record["u"]),
            str(record["family"]),
            str(record["layer"]),
            str(record["stratum"]),
        )
        grouped[key].append(record)
    first_key_by_family = {
        family: min(key for key in grouped if key[2] == family)
        for family in FAMILIES
        if any(key[2] == family for key in grouped)
    }
    cells: list[dict[str, object]] = []
    for key, cell_records in sorted(grouped.items()):
        n, u, family, layer, stratum = key
        reference_bytes = int(family_codec_bytes[family])
        allocated_bytes = reference_bytes if first_key_by_family[family] == key else 0
        raw_bytes = sum(int(record["raw_bytes"]) for record in cell_records)
        opcode_bytes = sum(int(record["opcode_bytes"]) for record in cell_records)
        charged_bytes = allocated_bytes + opcode_bytes
        parameters = tuple(MOTIF_SPECS[family]["parameters"])
        cells.append(
            {
                "n": n,
                "u": u,
                "family": family,
                "layer": layer,
                "stratum": stratum,
                "records": len(cell_records),
                "exact": sum(bool(record["exact"]) for record in cell_records),
                "exact_fraction": (sum(bool(record["exact"]) for record in cell_records) / len(cell_records)),
                "false_reconstructions": sum(not bool(record["exact"]) for record in cell_records),
                "ambiguity_count": 0,
                "residual_count": 0,
                "residual_fraction": 0.0,
                "residual_family_count": 0,
                "singleton_residual_fraction": 0.0,
                "codec_declarations": 1,
                "codec_to_record_ratio": 1 / len(cell_records),
                "codec_ratio_role": "baseline_not_motif",
                "raw_bytes": raw_bytes,
                "opcode_per_use_bytes": opcode_bytes,
                "codec_dictionary_reference_bytes": reference_bytes,
                "codec_dictionary_allocated_bytes": allocated_bytes,
                "total_charged_bytes": charged_bytes,
                "compression_ratio": charged_bytes / raw_bytes,
                "strict_compression_diagnostic": charged_bytes < raw_bytes,
                "free_integer_parameters": int(MOTIF_SPECS[family]["free_integer_parameters"]),
                "parameter_ranges": {
                    parameter: (
                        min(int(record["parameters"][parameter]) for record in cell_records),
                        max(int(record["parameters"][parameter]) for record in cell_records),
                    )
                    for parameter in parameters
                },
                "decoder_nanoseconds_total": sum(int(record["decoder_nanoseconds"]) for record in cell_records),
                "decoder_nanoseconds_max": max(int(record["decoder_nanoseconds"]) for record in cell_records),
                "timing_scope": ENDPOINT_TIMING_SCOPE,
                "decoder_python_tracemalloc_peak_bytes_max": max(
                    int(record["decoder_python_tracemalloc_peak_bytes"]) for record in cell_records
                ),
                "python_allocation_trace_scope": (PYTHON_ALLOCATION_TRACE_SCOPE),
                "declared_auxiliary_growth_laws": tuple(
                    sorted({str(record["declared_auxiliary_growth_law"]) for record in cell_records})
                ),
                "materialized_payload_deep_size_bytes_proxy_max": max(
                    int(record["materialized_payload_deep_size_bytes_proxy"]) for record in cell_records
                ),
                "materialized_payload_roles": tuple(
                    sorted({str(record["materialized_payload_role"]) for record in cell_records})
                ),
                "selected_sequence_scalar_slot_count_max": max(
                    int(record["selected_sequence_scalar_slot_count"]) for record in cell_records
                ),
                "declared_selected_sequence_growth_laws": tuple(
                    sorted({str(record["declared_selected_sequence_growth_law"]) for record in cell_records})
                ),
                "memory_measurement_role": (
                    "selected_sequence_count_not_auxiliary_memory_measurement_or_working_memory_bound"
                ),
                "pointwise_formula_width": max(int(record["pointwise_formula_width"]) for record in cell_records),
                "guard_provenance_width": u,
                "end_to_end_width": u,
                "required_causal_width": u,
                "cyclic_causal_radius": u // 2,
                "width_to_row_ratio": 1.0,
                "source_dependence_row_global": True,
                "flat_motif_gate_role": "diagnostic_only_excluded",
            }
        )
    total_raw = sum(int(cell["raw_bytes"]) for cell in cells)
    total_opcode = sum(int(cell["opcode_per_use_bytes"]) for cell in cells)
    total_dictionary = sum(int(cell["codec_dictionary_allocated_bytes"]) for cell in cells)
    return {
        "allocation_method": (
            "standalone family codec document charged once to that family's "
            "lexicographically first (n,u,layer,stratum) cell"
        ),
        "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
        "timing_scope": ENDPOINT_TIMING_SCOPE,
        "declared_auxiliary_growth_law": (ENDPOINT_AUXILIARY_GROWTH_LAW),
        "cells": cells,
        "total_records": len(records),
        "total_exact": sum(bool(record["exact"]) for record in records),
        "total_false_reconstructions": sum(not bool(record["exact"]) for record in records),
        "total_raw_bytes": total_raw,
        "total_opcode_per_use_bytes": total_opcode,
        "total_allocated_codec_dictionary_bytes": total_dictionary,
        "total_charged_bytes": total_opcode + total_dictionary,
        "compression_ratio": ((total_opcode + total_dictionary) / total_raw),
        "flat_motif_gate_role": "diagnostic_only_excluded",
    }


def _validate_rooted_parallel_audit(  # noqa: C901
    records: Sequence[Mapping[str, object]],
) -> dict[str, object]:
    """Validate the identifier-free rooted classes against stored annotations."""
    rooted_records = [
        record
        for record in records
        if str(record["family"]) == ROOTED_FAMILY and str(record["layer"]) == ROOTED_BASELINE_LAYER
    ]
    if not rooted_records:
        raise ProbeInvariantError("rooted baseline audit has no records")

    class_to_stored: dict[tuple[int, int, tuple[str, str]], set[str]] = defaultdict(set)
    stored_to_class: dict[tuple[int, int, str], set[tuple[str, str]]] = defaultdict(set)
    class_counts: Counter[tuple[int, int, tuple[str, str]]] = Counter()
    class_multiplicities: dict[
        tuple[int, int, tuple[str, str]],
        set[int],
    ] = defaultdict(set)
    occurrence_keys: set[str] = set()

    for record in rooted_records:
        audit = record.get("rooted_shift_audit")
        if not isinstance(audit, Mapping):
            raise ProbeInvariantError("rooted baseline record lacks its mapping audit")
        n = int(record["n"])
        u = int(record["u"])
        source_signature = str(audit["derived_source_root_signature"])
        target_signature = str(audit["derived_target_root_signature"])
        raw_parallel_class = audit["derived_parallel_class"]
        if not isinstance(raw_parallel_class, Sequence) or isinstance(
            raw_parallel_class,
            (str, bytes),
        ):
            raise ProbeInvariantError("derived rooted parallel class is not a pair")
        parallel_class = tuple(str(value) for value in raw_parallel_class)
        if len(parallel_class) != 2:
            raise ProbeInvariantError("derived rooted parallel class is not a pair")
        expected_class = tuple(sorted((source_signature, target_signature)))
        if parallel_class != expected_class:
            raise ProbeInvariantError("derived rooted parallel class is inconsistent")
        if bool(audit["derived_self_loop"]) != (source_signature == target_signature):
            raise ProbeInvariantError("derived rooted self-loop annotation is inconsistent")
        if not bool(audit["derived_mapping_exact"]):
            raise ProbeInvariantError("rooted per-occurrence derived mapping did not validate")

        occurrence_key = str(audit["derived_occurrence_key"])
        if occurrence_key in occurrence_keys:
            raise ProbeInvariantError("derived rooted occurrence key is not unique")
        occurrence_keys.add(occurrence_key)

        class_key = (n, u, expected_class)
        stored_key = str(audit["stored_parallel_key"])
        stored_scoped_key = (n, u, stored_key)
        multiplicity = int(audit["stored_parallel_multiplicity"])
        if multiplicity < 1:
            raise ProbeInvariantError("stored rooted parallel multiplicity is not positive")
        class_to_stored[class_key].add(stored_key)
        stored_to_class[stored_scoped_key].add(expected_class)
        class_counts[class_key] += 1
        class_multiplicities[class_key].add(multiplicity)

    if any(len(values) != 1 for values in class_to_stored.values()):
        raise ProbeInvariantError("one derived rooted class maps to multiple stored parallel keys")
    if any(len(values) != 1 for values in stored_to_class.values()):
        raise ProbeInvariantError("one stored rooted parallel key maps to multiple derived classes")

    mappings: list[dict[str, object]] = []
    for class_key in sorted(class_counts):
        n, u, parallel_class = class_key
        multiplicities = class_multiplicities[class_key]
        if len(multiplicities) != 1:
            raise ProbeInvariantError("stored rooted parallel multiplicity varies within a derived class")
        stored_multiplicity = next(iter(multiplicities))
        observed_count = class_counts[class_key]
        if observed_count != stored_multiplicity:
            raise ProbeInvariantError("derived rooted class count does not equal stored parallel multiplicity")
        mappings.append(
            {
                "n": n,
                "u": u,
                "derived_parallel_class": parallel_class,
                "stored_parallel_key": next(iter(class_to_stored[class_key])),
                "observed_class_count": observed_count,
                "stored_parallel_multiplicity": stored_multiplicity,
            }
        )

    return {
        "status": "passed",
        "rooted_baseline_records": len(rooted_records),
        "derived_occurrence_keys_unique": True,
        "derived_parallel_classes": len(class_to_stored),
        "stored_parallel_keys": len(stored_to_class),
        "derived_class_to_stored_key_bijection": True,
        "observed_counts_equal_stored_multiplicities": True,
        "mappings": mappings,
        "stored_numeric_identifiers_role": "truth_only_not_derived_mapping_input",
    }


def _hard_gates(
    score_records: Sequence[dict[str, object]],
    metrics: Mapping[str, object],
    *,
    snapshots_by_row: Mapping[tuple[int, int], Mapping[str, object]],
) -> dict[str, object]:
    nested_records = [record for record in score_records if (int(record["n"]), int(record["u"])) in ((7, 4), (8, 5))]
    false_count = sum(bool(record["false_reconstruction"]) for record in nested_records)
    residual_count = sum(bool(record["residual"]) for record in nested_records)
    residual_fraction = residual_count / len(nested_records)
    maximum_parameters = max(
        (
            int(MOTIF_SPECS[family]["free_integer_parameters"])
            for snapshot in snapshots_by_row.values()
            for family in snapshot["active_families"]
        ),
        default=0,
    )
    compression_rows = tuple(row["total_charged_bytes"] < row["raw_bytes"] for row in metrics["row_totals"])
    subglobal = any(
        bool(record["motif_active"]) and int(record["required_causal_width"]) < int(record["u"])
        for record in nested_records
    )
    family_metrics = {(int(row["n"]), int(row["u"]), str(row["family"])): row for row in metrics["family_rows"]}
    gate_cells: list[dict[str, object]] = []
    for n, u in ((7, 4), (8, 5)):
        for family in FAMILIES:
            row = family_metrics.get((n, u, family))
            if row is None:
                continue
            cell = {
                "n": n,
                "u": u,
                "family": family,
                "layer": RETURN_LAYER,
                "positive_transitions": int(row["positive_transitions"]),
                "zero_false_reconstructions": (int(row["false_reconstructions"]) == 0),
                "false_reconstructions": int(row["false_reconstructions"]),
                "residual_fraction_at_most_one_tenth": (float(row["residual_fraction"]) <= 0.1),
                "residual_fraction": float(row["residual_fraction"]),
                "dictionary_ratio_at_most_one_quarter": (float(row["dictionary_to_transition_ratio"]) <= 0.25),
                "dictionary_to_transition_ratio": float(row["dictionary_to_transition_ratio"]),
                "at_most_four_free_integer_parameters": (int(row["free_integer_parameters"]) <= 4),
                "free_integer_parameters": int(row["free_integer_parameters"]),
                "strict_compression": (int(row["total_charged_bytes"]) < int(row["raw_bytes"])),
                "raw_bytes": int(row["raw_bytes"]),
                "total_charged_bytes": int(row["total_charged_bytes"]),
                "required_causal_width": int(row["required_causal_width"]),
                "cyclic_causal_radius": int(row["cyclic_causal_radius"]),
                "subglobal_causal_width": (int(row["required_causal_width"]) < u),
            }
            cell["cell_pass"] = all(
                bool(cell[key])
                for key in (
                    "zero_false_reconstructions",
                    "residual_fraction_at_most_one_tenth",
                    "dictionary_ratio_at_most_one_quarter",
                    "at_most_four_free_integer_parameters",
                    "strict_compression",
                )
            )
            gate_cells.append(cell)
    failed_cells = [f"{cell['n']}:{cell['u']}:{cell['family']}" for cell in gate_cells if not bool(cell["cell_pass"])]
    gates = {
        "zero_false_reconstructions": false_count == 0,
        "false_reconstruction_count": false_count,
        "residual_count": residual_count,
        "pooled_residual_fraction_diagnostic_only": residual_fraction,
        "at_most_four_free_integer_parameters": maximum_parameters <= 4,
        "maximum_free_integer_parameters": maximum_parameters,
        "pooled_compression_increment_passes_diagnostic_only": (compression_rows),
        "has_subglobal_surviving_motif": subglobal,
        "rooted_flat_candidate_disabled": True,
        "gate_cells": gate_cells,
        "failed_cells": failed_cells,
        "all_family_increment_cells_pass": not failed_cells,
    }
    gates["flat_candidate_pass"] = bool(gates["all_family_increment_cells_pass"]) and bool(
        gates["has_subglobal_surviving_motif"]
    )
    return gates


def _summary(metadata: Mapping[str, object]) -> str:
    gates = metadata.get("hard_gates", {})
    metrics = metadata.get("metrics", {})
    baseline_metrics = metadata.get("endpoint_baseline_metrics", {})
    expected_m4d_database = metadata.get("expected_input_m4d_database_sha256")
    actual_m4d_database = metadata.get("actual_input_m4d_database_sha256")
    expected_m4d_metadata = metadata.get("expected_input_m4d_metadata_sha256")
    actual_m4d_metadata = metadata.get("actual_input_m4d_metadata_sha256")
    row_lines = []
    for row in metrics.get("row_totals", []):
        row_lines.append(
            "| "
            f"$({row['n']},{row['u']})$ | {row['positive_transitions']} | "
            f"{row['motif_count']} | {row['residual_count']} | "
            f"{row['raw_bytes']} | {row['total_charged_bytes']} | "
            f"{row['compression_ratio']:.6f} |"
        )
    table = "\n".join(row_lines) or "| — | — | — | — | — | — | — |"
    family_lines = []
    for cell in gates.get("gate_cells", []):
        family_lines.append(
            "| "
            f"$({cell['n']},{cell['u']})$ | `{cell['family']}` | "
            f"{cell['positive_transitions']} | "
            f"{cell['residual_fraction']:.6f} | "
            f"{cell['dictionary_to_transition_ratio']:.6f} | "
            f"{cell['raw_bytes']} | {cell['total_charged_bytes']} | "
            f"{cell['required_causal_width']} | "
            f"{cell['cyclic_causal_radius']} | "
            f"{cell['cell_pass']} |"
        )
    family_table = "\n".join(family_lines) or "| — | — | — | — | — | — | — | — | — | — |"
    baseline_lines = []
    for cell in baseline_metrics.get("cells", []):
        baseline_lines.append(
            "| "
            f"$({cell['n']},{cell['u']})$ | `{cell['family']}` | "
            f"`{cell['layer']}` | `{cell['stratum']}` | "
            f"{cell['records']} | {cell['exact']} | "
            f"{cell['raw_bytes']} | {cell['opcode_per_use_bytes']} | "
            f"{cell['codec_dictionary_allocated_bytes']} | "
            f"{cell['compression_ratio']:.6f} | "
            f"{cell['required_causal_width']} | "
            f"{cell['cyclic_causal_radius']} |"
        )
    baseline_table = "\n".join(baseline_lines) or "| — | — | — | — | — | — | — | — | — | — | — | — |"
    family_header = (
        "| scored increment | family | transitions | residual fraction | "
        "motif ratio | raw bytes | charged bytes | required width | "
        "cyclic radius | pass |"
    )
    baseline_header = (
        "| row | family | baseline layer | stratum | records | exact | raw "
        "bytes | opcode bytes | allocated codec bytes | ratio | required "
        "width | cyclic radius |"
    )
    return f"""# CTF Step 5 Return-Patch Nested Replay

Date: {metadata.get("date")}
Status: {metadata.get("status")}

This is the frozen retrospective row-$(5,3)$ fit, row-$(7,4)$ score and
activation-only augmentation, and row-$(8,5)$ score.  It is not prospective
validation.  The physical-root return family is a hierarchical codec baseline
and is never a flat motif.

| row | positive transitions | motifs | residuals | raw bytes | charged bytes | ratio |
|---|---:|---:|---:|---:|---:|---:|
{table}

{family_header}
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
{family_table}

{baseline_header}
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
{baseline_table}

- flat candidate pass: `{gates.get("flat_candidate_pass")}`
- false reconstructions: `{gates.get("false_reconstruction_count")}`
- pooled nested residual fraction (diagnostic only): `{gates.get("pooled_residual_fraction_diagnostic_only")}`
- failed family/increment cells: `{json.dumps(gates.get("failed_cells", []))}`
- subglobal surviving motif: `{gates.get("has_subglobal_surviving_motif")}`
- return timing scope: `{metadata.get("return_timing_scope", metrics.get("timing_scope"))}`
- endpoint timing scope: `{metadata.get("endpoint_timing_scope")}`
- Python allocation trace scope: `{metadata.get("python_allocation_trace_scope")}`
- return auxiliary growth law: `{metadata.get("return_auxiliary_growth_law")}`
- endpoint auxiliary growth law: `{metadata.get("endpoint_auxiliary_growth_law")}`
- operations processed: `{metadata.get("operations_processed")}`
- sampling: `{metadata.get("sampling")}`
- random seed: `{metadata.get("random_seed")}`
- endpoint codec dictionary bytes: `{metadata.get("endpoint_codec_dictionary_bytes")}`
- endpoint codec allocation: `{baseline_metrics.get("allocation_method")}`
- row-$(5,3)$ dictionary: `{metadata.get("row5_dictionary_sha256")}`
- row-$(7,4)$ augmented dictionary: `{metadata.get("row7_dictionary_sha256")}`
- records: `{metadata.get("record_path")}`
- dictionaries: `{metadata.get("dictionary_path")}`
- failures: `{metadata.get("failure_path")}`
- checkpoint: `{metadata.get("checkpoint_path")}`
- input M4d database: `{metadata.get("input_m4d_database_path")}`
- expected/actual M4d database SHA-256: `{expected_m4d_database}` / `{actual_m4d_database}`
- expected/actual M4d metadata SHA-256: `{expected_m4d_metadata}` / `{actual_m4d_metadata}`
- executable command: `{metadata.get("executable_command")}`
- detached session: `{metadata.get("session_name")}`
- status command: `{metadata.get("screen_status_command")}`
- log tail: `{metadata.get("log_tail_command")}`

Canonical byte counts use `{ENCODING_NAME}`.  Source and row context are
excluded from both compressed and raw target encodings.  Residual rows retain
their canonical target payload in the record stream.  No claim extends beyond
the three completed pilot rows.
"""


def _validate_rows(rows: Rows) -> None:
    if rows != DEFAULT_ROWS:
        raise ValueError("Step 5 nested replay is frozen to ordered rows 5:3,7:4,8:5")


def run_probe(  # noqa: C901, PLR0915
    *,
    input_m4d_database_path: Path,
    input_m4d_metadata_path: Path,
    expected_m4d_database_sha256: str,
    expected_m4d_metadata_sha256: str,
    input_m4b_database_path: Path | None,
    input_m4c_database_path: Path | None,
    rows: Rows,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Execute the frozen three-row nested replay with durable boundaries."""
    _validate_rows(rows)
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint and progress intervals must be positive")
    (
        actual_m4d_database_sha256,
        actual_m4d_metadata_sha256,
    ) = validate_m4d_input_hashes(
        database_path=input_m4d_database_path,
        metadata_path=input_m4d_metadata_path,
        expected_database_sha256=expected_m4d_database_sha256,
        expected_metadata_sha256=expected_m4d_metadata_sha256,
    )
    input_metadata, bound_m4b, bound_m4c = _load_input_metadata(
        database_path=input_m4d_database_path,
        metadata_path=input_m4d_metadata_path,
        rows=rows,
    )
    m4b_path = input_m4b_database_path if input_m4b_database_path is not None else bound_m4b
    m4c_path = input_m4c_database_path if input_m4c_database_path is not None else bound_m4c
    if m4b_path.resolve() != bound_m4b.resolve():
        raise ValueError("explicit M4b path does not match M4d provenance")
    if m4c_path.resolve() != bound_m4c.resolve():
        raise ValueError("explicit M4c path does not match M4d provenance")
    _validate_input_hash(
        m4b_path,
        input_metadata,
        "input_m4b_database_sha256",
    )
    _validate_input_hash(
        m4c_path,
        input_metadata,
        "input_m4c_database_sha256",
    )
    dependency_manifest = _dependency_manifest()
    codec_dictionary = endpoint_codec_dictionary(dependency_manifest_sha256=str(dependency_manifest["manifest_sha256"]))

    m4d = _open_readonly(input_m4d_database_path)
    m4b = _open_readonly(m4b_path)
    m4c = _open_readonly(m4c_path)
    try:
        _required_columns(
            m4d,
            {
                "rows": {
                    "row_id",
                    "n",
                    "u",
                    "denominator",
                    "increments",
                    "weights",
                    "m4b_row_id",
                    "m4c_row_id",
                },
                "endpoints": {
                    "endpoint_id",
                    "namespace",
                    "input_vertex_id",
                    "row_id",
                    "levels",
                    "height",
                    "source",
                    "gaps",
                    "response_numerators",
                    "character",
                    "residue",
                    "integral_response",
                    "return_scope",
                    "top_indicator",
                    "top_entrances",
                    "peeled_source",
                    "peeled_response_numerators",
                    "native_arc_count",
                    "divided_product_numerator",
                    "divided_product_denominator",
                    "divided_closure_valid",
                    "integral_scope",
                    "proper_crt_status",
                },
                "native_return_arcs": {
                    "endpoint_id",
                    "arc_index",
                    "start_phase",
                    "stop_phase",
                    "length",
                    "phases",
                    "dyadic",
                    "ternary",
                    "dense_theta",
                    "peeled_theta",
                    "factor_numerator",
                    "factor_denominator",
                },
                "transitions": {
                    "transition_id",
                    "namespace",
                    "input_transition_id",
                    "row_id",
                    "transition_status",
                    "source_endpoint_id",
                    "target_endpoint_id",
                    "source_input_vertex_id",
                    "target_input_vertex_id",
                    "return_scope",
                    "partition_edit_type",
                    "boundaries_removed",
                    "boundaries_added",
                    "common_boundaries",
                    "dense_holonomy_lhs",
                    "dense_holonomy_rhs",
                    "peeled_holonomy_lhs",
                    "peeled_holonomy_rhs",
                    "top_indicator_correction_valid",
                    "weighted_native_refinement_valid",
                    "validation_ok",
                },
                "refinement_intervals": {
                    "transition_id",
                    "interval_index",
                    "start_phase",
                    "length",
                    "delta_dense_theta",
                    "delta_peeled_theta",
                },
                "failures": {"failure_id"},
            },
            label="M4d",
        )
        _required_columns(
            m4b,
            {
                "edges": {
                    "edge_id",
                    "source_node_id",
                    "target_node_id",
                    "height_threshold",
                }
            },
            label="M4b",
        )
        _required_columns(
            m4c,
            {
                "normalized_edges": {
                    "edge_id",
                    "left_vertex_id",
                    "right_vertex_id",
                    "edited_phase",
                    "sign_left_to_right",
                },
                "rooted_edges": {
                    "rooted_edge_id",
                    "normalized_edge_id",
                    "source_root_id",
                    "target_root_id",
                    "source_normalized_vertex_id",
                    "target_normalized_vertex_id",
                    "source_root_shift",
                    "target_root_shift",
                    "source_inverse_phase",
                    "target_inverse_phase",
                    "self_loop",
                    "parallel_key",
                    "parallel_multiplicity",
                },
                "edit_attempts": {
                    "attempt_id",
                    "source_vertex_id",
                    "phase",
                    "sign",
                    "accepted",
                    "target_levels",
                    "outside_box_lower",
                    "outside_box_upper",
                    "normalization_lost",
                    "incoming_legality_failed",
                    "outgoing_legality_failed",
                    "first_failure",
                },
            },
            label="M4c",
        )
        if int(m4d.execute("SELECT COUNT(*) FROM failures").fetchone()[0]):
            raise ValueError("Step 5 refuses an M4d database with failures")
        invalid = int(m4d.execute("SELECT COUNT(*) FROM transitions WHERE validation_ok != 1").fetchone()[0])
        if invalid:
            raise ValueError("Step 5 refuses invalid M4d transitions")
        row_specs = _load_rows(m4d, rows)
        accepted, rejected = _load_occurrences(
            m4d=m4d,
            m4b=m4b,
            m4c=m4c,
            rows=row_specs,
        )
    except BaseException:
        m4d.close()
        m4b.close()
        m4c.close()
        raise

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    record_path = output_prefix.with_name(output_prefix.name + "_records.jsonl")
    dictionary_path = output_prefix.with_name(output_prefix.name + "_dictionaries.jsonl")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    launcher_path = output_prefix.with_name("run_" + output_prefix.name + ".zsh")
    artifacts = (
        record_path,
        dictionary_path,
        failure_path,
        checkpoint_path,
        metadata_path,
        summary_path,
    )
    for path in artifacts:
        if path.exists() or path.with_suffix(path.suffix + ".tmp").exists():
            m4d.close()
            m4b.close()
            m4c.close()
            raise FileExistsError(f"refusing to overwrite {path}")

    executable_command = shlex.join(
        (
            "uv",
            "run",
            "python",
            "tools/probe_ctf_return_patch_motifs.py",
            "--input-m4d-database",
            str(input_m4d_database_path),
            "--input-m4d-metadata",
            str(input_m4d_metadata_path),
            "--expected-m4d-database-sha256",
            expected_m4d_database_sha256.lower(),
            "--expected-m4d-metadata-sha256",
            expected_m4d_metadata_sha256.lower(),
            "--input-m4b-database",
            str(m4b_path),
            "--input-m4c-database",
            str(m4c_path),
            "--rows",
            ",".join(f"{n}:{u}" for n, u in rows),
            "--output-prefix",
            str(output_prefix),
            "--checkpoint-every",
            str(checkpoint_every),
            "--progress-seconds",
            str(progress_seconds),
            "--session-name",
            session_name,
            "--log-path",
            str(log_path),
        )
    )
    screen_launch_command = shlex.join(("screen", "-dmS", session_name, "/bin/zsh", str(launcher_path)))
    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "date": time.strftime("%Y-%m-%d", time.localtime(started)),
        "rows": [list(row) for row in rows],
        "nested_order": [list(row) for row in DEFAULT_ROWS],
        "input_m4d_database_path": str(input_m4d_database_path),
        "expected_input_m4d_database_sha256": (expected_m4d_database_sha256.lower()),
        "actual_input_m4d_database_sha256": actual_m4d_database_sha256,
        "input_m4d_database_sha256": actual_m4d_database_sha256,
        "input_m4d_metadata_path": str(input_m4d_metadata_path),
        "expected_input_m4d_metadata_sha256": (expected_m4d_metadata_sha256.lower()),
        "actual_input_m4d_metadata_sha256": actual_m4d_metadata_sha256,
        "input_m4d_metadata_sha256": actual_m4d_metadata_sha256,
        "m4d_external_hash_binding_valid": True,
        "input_m4b_database_path": str(m4b_path),
        "input_m4b_database_sha256": _sha256(m4b_path),
        "input_m4c_database_path": str(m4c_path),
        "input_m4c_database_sha256": _sha256(m4c_path),
        "dependency_manifest": dependency_manifest,
        "endpoint_codec_dictionary_sha256": codec_dictionary["sha256"],
        "endpoint_codec_dictionary_bytes": codec_dictionary["bytes"],
        "endpoint_codec_family_bytes": codec_dictionary["family_bytes"],
        "decoder_version": DECODER_VERSION,
        "return_timing_scope": RETURN_TIMING_SCOPE,
        "endpoint_timing_scope": ENDPOINT_TIMING_SCOPE,
        "python_allocation_trace_scope": PYTHON_ALLOCATION_TRACE_SCOPE,
        "return_auxiliary_growth_law": RETURN_AUXILIARY_GROWTH_LAW,
        "endpoint_auxiliary_growth_law": ENDPOINT_AUXILIARY_GROWTH_LAW,
        "encoding": ENCODING_NAME,
        "sampling": "none_exhaustive_m4d_panel",
        "random_seed": None,
        "operations_processed": 0,
        "record_path": str(record_path),
        "dictionary_path": str(dictionary_path),
        "failure_path": str(failure_path),
        "checkpoint_path": str(checkpoint_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "launcher_path": str(launcher_path),
        "session_name": session_name,
        "log_path": str(log_path),
        "executable_command": executable_command,
        "screen_launch_command": screen_launch_command,
        "screen_status_command": shlex.join(("screen", "-ls", session_name)),
        "log_tail_command": shlex.join(("tail", "-n", "40", str(log_path))),
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "command": command,
        "active_families": (),
        "dictionary_sha256": None,
        "rooted_return_candidate": "disabled_by_entry_15",
    }
    store = DurableRunStore(
        record_path=record_path,
        dictionary_path=dictionary_path,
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
    score_records: list[dict[str, object]] = []
    baseline_records: list[dict[str, object]] = []
    snapshots_by_row: dict[tuple[int, int], dict[str, object]] = {}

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
        store.checkpoint(
            stage=stage,
            summary_text=_summary(metadata),
        )
        now = time.time()
        if force_print or now - last_progress >= progress_seconds:
            print(
                f"[{stage}] records={store.record_count} "
                f"dictionaries={store.dictionary_count} "
                f"failures={store.failure_count} "
                f"elapsed={now - started:.1f}s",
                flush=True,
            )
            last_progress = now

    def maybe_checkpoint(stage: str) -> None:
        if operations % checkpoint_every == 0 or time.time() - last_progress >= progress_seconds:
            checkpoint(stage)

    def persist_baseline(record: Mapping[str, object]) -> None:
        payload = dict(record)
        store.append_record(payload)
        baseline_records.append(payload)

    for handled in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        previous_handlers[handled] = signal.getsignal(handled)
        signal.signal(handled, remember_signal)
    try:
        store.append_dictionary(
            {
                "record_type": "endpoint_codec_dictionary",
                **codec_dictionary,
            }
        )
        checkpoint("start", force_print=True)
        active_families = frozenset()
        current_snapshot: dict[str, object] | None = None
        for row_key in DEFAULT_ROWS:
            row = next(value for value in row_specs.values() if value.key == row_key)
            row_evaluations: list[CandidateEvaluation] = []
            for control in rejected[row.row_id]:
                raise_if_signal()
                control_trace = _ScopedPythonAllocationPeak()
                with control_trace:
                    started_control = time.perf_counter_ns()
                    decoded = _control_payload(
                        control.source,
                        control.parameters,
                    )
                    elapsed_control = time.perf_counter_ns() - started_control
                control_python_tracemalloc_peak_bytes = control_trace.peak_increment_bytes
                exact = canonical_json_bytes(decoded) == canonical_json_bytes(control.truth)
                if not exact:
                    raise ProbeInvariantError(f"rejected control {control.transition_id} mismatched")
                control_sequence_slots = _endpoint_selected_sequence_slot_proxy(
                    NORMALIZED_FAMILY,
                    row.u,
                )
                persist_baseline(
                    {
                        "record_type": "layer_score",
                        "transition_id": control.transition_id,
                        "n": row.n,
                        "u": row.u,
                        "family": NORMALIZED_FAMILY,
                        "layer": ENDPOINT_LAYER,
                        "stratum": "rejected_control",
                        "parameters": control.parameters,
                        "free_integer_parameters": MOTIF_SPECS[NORMALIZED_FAMILY]["free_integer_parameters"],
                        "exact": exact,
                        "raw_bytes": canonical_byte_count(control.truth),
                        "opcode_bytes": canonical_byte_count(
                            {
                                "family": NORMALIZED_FAMILY,
                                "parameters": control.parameters,
                            }
                        ),
                        "encoded_bytes": canonical_byte_count(
                            {
                                "family": NORMALIZED_FAMILY,
                                "parameters": control.parameters,
                            }
                        ),
                        "materialized_codec_output_canonical_bytes_not_charged": (canonical_byte_count(decoded)),
                        "materialized_payload_deep_size_bytes_proxy": _deep_size(decoded),
                        "materialized_payload_role": ("decoded_control_output_not_peak_auxiliary_memory"),
                        "codec_dictionary_charged_separately": True,
                        "decoder_nanoseconds": elapsed_control,
                        "timing_scope": ENDPOINT_TIMING_SCOPE,
                        "decoder_python_tracemalloc_peak_bytes": (control_python_tracemalloc_peak_bytes),
                        "python_allocation_trace_scope": (PYTHON_ALLOCATION_TRACE_SCOPE),
                        "declared_auxiliary_growth_law": (ENDPOINT_AUXILIARY_GROWTH_LAW),
                        "selected_sequence_slot_proxy": control_sequence_slots,
                        "selected_sequence_scalar_slot_count": (
                            control_sequence_slots["selected_sequence_scalar_slot_count"]
                        ),
                        "declared_selected_sequence_growth_law": (control_sequence_slots["declared_growth_law"]),
                        "pointwise_formula_width": row.u,
                        "guard_provenance_width": row.u,
                        "end_to_end_width": row.u,
                        "required_causal_width": row.u,
                        "cyclic_causal_radius": row.u // 2,
                        "width_to_row_ratio": 1.0,
                        "source_dependence_row_global": True,
                        "flat_motif_evidence": False,
                    }
                )
                operations += 1
                maybe_checkpoint(f"row-{row.n}-{row.u}-controls")
            for occurrence in accepted[row.row_id]:
                raise_if_signal()
                evaluation = _evaluate_occurrence(
                    occurrence,
                    persist_prediction=store.append_record,
                    persist_endpoint=persist_baseline,
                    persist_candidate=store.append_record,
                )
                row_evaluations.append(evaluation)
                operations += 1
                maybe_checkpoint(f"row-{row.n}-{row.u}-candidate-audit")
                raise_if_signal()

            positive_evaluations = [item for item in row_evaluations if item.occurrence.positive]
            if row_key == (5, 3):
                active_families = activate_row5_dictionary(positive_evaluations)
                current_snapshot = dictionary_snapshot(
                    active_families,
                    dependency_manifest_sha256=str(dependency_manifest["manifest_sha256"]),
                )
                metadata["row5_dictionary_sha256"] = current_snapshot["sha256"]
                metadata["active_families"] = tuple(sorted(active_families))
                metadata["dictionary_sha256"] = current_snapshot["sha256"]
                store.append_dictionary(
                    {
                        "record_type": "dictionary_snapshot",
                        "nested_stage": "row5_fit_activation",
                        **current_snapshot,
                    }
                )
                nested_stage = "row5_fit_activation"
            elif row_key == (7, 4):
                if current_snapshot is None:
                    raise ProbeInvariantError("row 7 lacks row-5 dictionary")
                nested_stage = "row7_score_before_augmentation"
            else:
                if current_snapshot is None:
                    raise ProbeInvariantError("row 8 lacks augmented dictionary")
                nested_stage = "row8_score_fixed_augmented_dictionary"

            snapshots_by_row[row_key] = dict(current_snapshot)
            for evaluation in positive_evaluations:
                score = _score_evaluation(
                    evaluation,
                    active_families=active_families,
                    dictionary_sha256=str(current_snapshot["sha256"]),
                    nested_stage=nested_stage,
                )
                store.append_record(score)
                score_records.append(score)
            operations += len(positive_evaluations)
            checkpoint(f"row-{row.n}-{row.u}-scored", force_print=True)

            if row_key == (7, 4):
                active_families = augment_after_row7(
                    active_families,
                    positive_evaluations,
                )
                current_snapshot = dictionary_snapshot(
                    active_families,
                    dependency_manifest_sha256=str(dependency_manifest["manifest_sha256"]),
                )
                metadata["row7_dictionary_sha256"] = current_snapshot["sha256"]
                metadata["active_families"] = tuple(sorted(active_families))
                metadata["dictionary_sha256"] = current_snapshot["sha256"]
                store.append_dictionary(
                    {
                        "record_type": "dictionary_snapshot",
                        "nested_stage": "row7_activation_only_augmentation",
                        **current_snapshot,
                    }
                )
                checkpoint("row-7-4-augmentation", force_print=True)

        rooted_parallel_audit = _validate_rooted_parallel_audit(
            baseline_records,
        )
        metrics = _aggregate_metrics(
            score_records,
            snapshots_by_row=snapshots_by_row,
        )
        baseline_metrics = _aggregate_baseline_metrics(
            baseline_records,
            family_codec_bytes=codec_dictionary["family_bytes"],
        )
        gates = _hard_gates(
            score_records,
            metrics,
            snapshots_by_row=snapshots_by_row,
        )
        metadata["metrics"] = metrics
        metadata["endpoint_baseline_metrics"] = baseline_metrics
        metadata["rooted_parallel_audit"] = rooted_parallel_audit
        metadata["hard_gates"] = gates
        metadata["positive_transition_records"] = len(score_records)
        metadata["status"] = "complete"
        metadata["elapsed_seconds"] = time.time() - started
        checkpoint("complete", force_print=True)
        store.reconcile()
        output_paths = (
            record_path,
            dictionary_path,
            failure_path,
            checkpoint_path,
        )
        metadata["output_bytes"] = sum(path.stat().st_size for path in output_paths)
        metadata["output_hashes"] = {str(path): _sha256(path) for path in output_paths}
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
                    "record_type": "failure",
                    "error_type": type(error).__name__,
                    "detail": str(error),
                    "stage": metadata.get("stage"),
                    "record_stream_records": store.record_count,
                    "operations_processed": operations,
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
            m4d.close()
            m4b.close()
            m4c.close()
        raise
    for handled, previous in previous_handlers.items():
        signal.signal(handled, previous)
    store.close()
    m4d.close()
    m4b.close()
    m4c.close()
    return metadata


M4D_PREFIX = Path("working_data/cap_tower_first_return/ctf_m4d_first_return_refinement_pilot_20260728")


def build_parser() -> argparse.ArgumentParser:
    """Return the Step 5 command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-m4d-database",
        type=Path,
        default=M4D_PREFIX.with_name(M4D_PREFIX.name + "_refinement.sqlite"),
    )
    parser.add_argument(
        "--input-m4d-metadata",
        type=Path,
        default=M4D_PREFIX.with_name(M4D_PREFIX.name + "_metadata.json"),
    )
    parser.add_argument(
        "--expected-m4d-database-sha256",
        required=True,
        help="externally audited SHA-256 of the exact M4d SQLite input",
    )
    parser.add_argument(
        "--expected-m4d-metadata-sha256",
        required=True,
        help="externally audited SHA-256 of the exact M4d metadata input",
    )
    parser.add_argument("--input-m4b-database", type=Path)
    parser.add_argument("--input-m4c-database", type=Path)
    parser.add_argument("--rows", type=parse_rows, default=DEFAULT_ROWS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the frozen nested replay from the command line."""
    parser = build_parser()
    args = parser.parse_args(argv)
    command = shlex.join(sys.argv if argv is None else (parser.prog, *argv))
    try:
        run_probe(
            input_m4d_database_path=args.input_m4d_database,
            input_m4d_metadata_path=args.input_m4d_metadata,
            expected_m4d_database_sha256=(args.expected_m4d_database_sha256),
            expected_m4d_metadata_sha256=(args.expected_m4d_metadata_sha256),
            input_m4b_database_path=args.input_m4b_database,
            input_m4c_database_path=args.input_m4c_database,
            rows=args.rows,
            output_prefix=args.output_prefix,
            checkpoint_every=args.checkpoint_every,
            progress_seconds=args.progress_seconds,
            session_name=args.session_name,
            log_path=args.log_path,
            command=command,
        )
    except ProbeSignalInterruption as error:
        print(f"[interrupted] {error}", file=sys.stderr, flush=True)
        return 128 + error.signum
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
