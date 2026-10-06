#!/usr/bin/env python3
"""Measure the proved CTF rooted-edit prefix-extrema block decoder.

The structural stage reads only source rooted geometry and the declared
normalized edit parameters.  It commits and fsyncs a structural digest before
any target M4c or M4d truth is queried.  The resulting content-addressed block
statistics are a hierarchical recomputation baseline, not flat-motif evidence.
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
import time
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import (  # noqa: E402
    mechanical_increments,
)
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402
from tools.probe_ctf_cap_towers import parse_rows  # noqa: E402
from tools.probe_ctf_first_return_refinement import (  # noqa: E402
    ROOTED_NAMESPACE,
    analyze_endpoint,
)
from tools.probe_ctf_first_return_refinement import (  # noqa: E402
    RowSpec as ReturnRowSpec,
)
from tools.probe_ctf_root_phase_transport import canonical_root  # noqa: E402

Vector = tuple[int, ...]
Rows = tuple[tuple[int, int], ...]

SCHEMA_VERSION = "ctf-rooted-edit-blocks-v2"
M4C_SCHEMA = "ctf-m4c-cell-edit-charge-v2"
M4D_SCHEMA = "ctf-m4d-first-return-refinement-v1"
DEFAULT_ROWS: Rows = ((5, 3), (7, 4), (8, 5))
CALIBRATION_ROWS = frozenset(((5, 3), (7, 4)))
REPLAY_ROW = (8, 5)
EXPECTED_ROOTED_COUNTS = {(5, 3): 6, (7, 4): 29, (8, 5): 58}
EXPECTED_ROOTED_TOTAL = sum(EXPECTED_ROOTED_COUNTS.values())
ENCODING_NAME = "u64-length-prefixed-compact-sorted-json-v1"
DECODER_VERSION = "ctf-rooted-prefix-extrema-block-decoder-v1"
COMPRESSED_CODEC_VERSION = "ctf-rooted-edit-block-stream-v1"
RUNTIME_WARNING_SECONDS = 120.0
OUTPUT_WARNING_BYTES = 50 * 1024 * 1024
PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROOF_AUDIT_PATH = PROJECT_ROOT / (
    "docs/research/integer-admissibility/descent-completion/cap-tower-first-return/archive/audits/ctf-rooted-edit-block-proof-audit.md"
)

OPCODE_SPEC: dict[str, object] = {
    "decoder_version": DECODER_VERSION,
    "encoding": ENCODING_NAME,
    "proof_audit": ("docs/research/integer-admissibility/descent-completion/cap-tower-first-return/archive/audits/ctf-rooted-edit-block-proof-audit.md"),
    "input_contract": {
        "row": ("u", "z", "increments"),
        "source": ("rooted_levels", "source_inverse_phase"),
        "parameters": ("edited_phase", "sign"),
    },
    "gap_update": "gamma[j]+=sign;gamma[j-1]-=sign",
    "summary_fields": ("length", "total", "low", "high", "arg_high"),
    "composition": "prefix_extrema_left_earliest_tie",
    "root": "earliest_centered_prefix_maximum",
    "rooted_levels": "fixed_clock_prefixes_after_root_shift",
    "causality": "row_global",
    "evidence_status": "hierarchical_recomputation_baseline",
}

CODEC_SPEC: dict[str, object] = {
    "codec_version": COMPRESSED_CODEC_VERSION,
    "framing": ENCODING_NAME,
    "source_context": (
        "authoritative rooted occurrences in exact DEFAULT_ROWS and "
        "rooted_edge_id order; row/source context is supplied out of band"
    ),
    "records": {
        "codec_header": "one leading record",
        "node": "first target-specific use in full-stream order",
        "operation": ("source_inverse_phase, edited_phase, sign; one per occurrence"),
        "target_root_reference": ("64-character lowercase hexadecimal SHA-256 node digest; one per occurrence"),
        "truth_fallback": "exact raw target payload only after a scored mismatch",
    },
    "dictionary_freeze": (
        "the exact codec header plus sorted unique source-only target-specific node records from rows (5,3) and (7,4)"
    ),
}

TRUTH_POLICY: dict[str, str] = {
    "dictionary_membership": ("source-only prediction before any target or return truth read"),
    "structural_mismatch": (
        "persist comparison and fallback, then terminate as a fatal preregistered decoder falsification"
    ),
    "return_mismatch": ("persist and score as a nonfatal false reconstruction with exact raw fallback bytes"),
}


class ProbeInvariantError(ArithmeticError):
    """Raised when an exact rooted block invariant fails."""


class ProbeSignalInterruption(InterruptedError):
    """Raised at a durable occurrence boundary after a termination signal."""

    def __init__(self, signum: int) -> None:
        self.signum = signum
        self.signal_name = signal.Signals(signum).name
        super().__init__(f"received {self.signal_name}")


@dataclass(frozen=True)
class PrefixSummary:
    """The associative summary from proof-audit equations (B.13)--(B.18)."""

    length: int
    total: int
    low: int
    high: int
    arg_high: int

    def as_tuple(self) -> tuple[int, int, int, int, int]:
        return self.length, self.total, self.low, self.high, self.arg_high


IDENTITY_SUMMARY = PrefixSummary(0, 0, 0, 0, 0)


def summarize(values: Sequence[int]) -> PrefixSummary:
    """Return the exact inclusive-prefix extrema summary of ``values``."""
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
    """Compose two summaries, keeping the earliest maximum on ties."""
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


def canonical_json_bytes(value: object) -> bytes:
    """Return the canonical compact JSON representation used by all hashes."""
    return json.dumps(
        value,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")


def framed_json_bytes(value: object) -> bytes:
    """Return canonical JSON with an unsigned eight-byte length prefix."""
    payload = canonical_json_bytes(value)
    return len(payload).to_bytes(8, "big") + payload


def payload_sha256(value: object) -> str:
    return hashlib.sha256(framed_json_bytes(value)).hexdigest()


def _node_codec_record(
    digest: str,
    payload: Mapping[str, object],
) -> dict[str, object]:
    return {
        "record_type": "node",
        "digest": digest,
        "payload": payload,
    }


def _operation_codec_record(
    operation: Mapping[str, int],
) -> dict[str, object]:
    return {
        "record_type": "operation",
        **operation,
    }


def _root_reference_codec_record(digest: str) -> dict[str, object]:
    if len(digest) != 2 * hashlib.sha256().digest_size or any(
        character not in "0123456789abcdef" for character in digest
    ):
        raise ValueError("target root reference is not a lowercase SHA-256 hex digest")
    return {
        "record_type": "target_root_reference",
        "digest": digest,
    }


def _raw_codec_record(payload: Mapping[str, object]) -> dict[str, object]:
    return {
        "record_type": "raw_target",
        "payload": payload,
    }


def _fallback_codec_record(payload: Mapping[str, object]) -> dict[str, object]:
    return {
        "record_type": "truth_fallback",
        "payload": payload,
    }


def _append_framed(handle, payload: Mapping[str, object]) -> tuple[int, int, str]:
    framed = framed_json_bytes(payload)
    offset = handle.tell()
    handle.write(framed)
    _flush(handle)
    return offset, len(framed), hashlib.sha256(framed).hexdigest()


def _framed_stream(path: Path) -> tuple[tuple[int, int, str, dict[str, object]], ...]:
    records: list[tuple[int, int, str, dict[str, object]]] = []
    with path.open("rb") as handle:
        while True:
            offset = handle.tell()
            prefix = handle.read(8)
            if not prefix:
                break
            if len(prefix) != 8:
                raise ProbeInvariantError(f"incomplete frame prefix in {path}")
            payload_length = int.from_bytes(prefix, "big")
            payload_bytes = handle.read(payload_length)
            if len(payload_bytes) != payload_length:
                raise ProbeInvariantError(f"incomplete frame payload in {path}")
            payload = json.loads(payload_bytes)
            if not isinstance(payload, dict):
                raise ProbeInvariantError(f"non-object frame payload in {path}")
            framed = prefix + payload_bytes
            records.append(
                (
                    offset,
                    len(framed),
                    hashlib.sha256(framed).hexdigest(),
                    payload,
                )
            )
    return tuple(records)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _json_vector(value: Sequence[int]) -> str:
    return json.dumps(tuple(int(item) for item in value), separators=(",", ":"))


def _decode_vector(value: object, *, field: str) -> Vector:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be JSON text")
    decoded = json.loads(value)
    if not isinstance(decoded, list) or any(isinstance(item, bool) or not isinstance(item, int) for item in decoded):
        raise ValueError(f"{field} must be a JSON integer vector")
    return tuple(decoded)


def _decode_optional_vector(value: object, *, field: str) -> Vector | None:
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
    handle.write(canonical_json_bytes(payload).decode("utf-8") + "\n")
    _flush(handle)


def _truncate(handle, offset: int) -> None:
    handle.seek(offset)
    handle.truncate()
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


@dataclass(frozen=True)
class BlockNode:
    """One content-addressed balanced-tree node."""

    digest: str
    kind: str
    summary: PrefixSummary
    value: int | None
    left: str | None
    right: str | None
    payload: dict[str, object]
    byte_count: int


class BlockStore:
    """Content-addressed immutable prefix-summary nodes."""

    def __init__(self) -> None:
        self.nodes: dict[str, BlockNode] = {}

    def _intern(self, payload: dict[str, object]) -> str:
        digest = payload_sha256(payload)
        if digest not in self.nodes:
            summary = PrefixSummary(*tuple(int(v) for v in payload["summary"]))
            stored_record = _node_codec_record(digest, payload)
            self.nodes[digest] = BlockNode(
                digest=digest,
                kind=str(payload["kind"]),
                summary=summary,
                value=(int(payload["value"]) if payload.get("value") is not None else None),
                left=(str(payload["left"]) if payload.get("left") is not None else None),
                right=(str(payload["right"]) if payload.get("right") is not None else None),
                payload=payload,
                byte_count=len(framed_json_bytes(stored_record)),
            )
        return digest

    def leaf(self, value: int) -> str:
        summary = summarize((value,))
        return self._intern(
            {
                "kind": "leaf",
                "value": int(value),
                "summary": summary.as_tuple(),
            }
        )

    def branch(self, left: str, right: str) -> str:
        summary = combine(self.nodes[left].summary, self.nodes[right].summary)
        return self._intern(
            {
                "kind": "branch",
                "left": left,
                "right": right,
                "summary": summary.as_tuple(),
            }
        )

    def build(self, values: Sequence[int]) -> str:
        if not values:
            raise ValueError("a block tree requires at least one value")
        if len(values) == 1:
            return self.leaf(int(values[0]))
        midpoint = len(values) // 2
        return self.branch(
            self.build(values[:midpoint]),
            self.build(values[midpoint:]),
        )

    def update_add(self, digest: str, index: int, delta: int) -> str:
        node = self.nodes[digest]
        if not 0 <= index < node.summary.length:
            raise IndexError(index)
        if node.kind == "leaf":
            if node.value is None:
                raise ProbeInvariantError("leaf node has no value")
            return self.leaf(node.value + delta)
        if node.left is None or node.right is None:
            raise ProbeInvariantError("branch node has missing children")
        left_length = self.nodes[node.left].summary.length
        if index < left_length:
            return self.branch(
                self.update_add(node.left, index, delta),
                node.right,
            )
        return self.branch(
            node.left,
            self.update_add(node.right, index - left_length, delta),
        )

    def _range(
        self,
        digest: str,
        query_start: int,
        query_stop: int,
        node_start: int,
    ) -> PrefixSummary | None:
        node = self.nodes[digest]
        node_stop = node_start + node.summary.length
        if query_stop <= node_start or node_stop <= query_start:
            return None
        if query_start <= node_start and node_stop <= query_stop:
            return node.summary
        if node.left is None or node.right is None:
            raise ProbeInvariantError("partial range reached a leaf")
        left = self._range(node.left, query_start, query_stop, node_start)
        left_length = self.nodes[node.left].summary.length
        right = self._range(
            node.right,
            query_start,
            query_stop,
            node_start + left_length,
        )
        if left is None:
            return right
        if right is None:
            return left
        return combine(left, right)

    def range_summary(self, digest: str, start: int, stop: int) -> PrefixSummary:
        length = self.nodes[digest].summary.length
        if not 0 <= start <= stop <= length:
            raise ValueError("invalid block range")
        if start == stop:
            return IDENTITY_SUMMARY
        result = self._range(digest, start, stop, 0)
        if result is None:
            raise ProbeInvariantError("nonempty block range has no summary")
        return result

    def rotated_summary(self, digest: str, start: int) -> PrefixSummary:
        length = self.nodes[digest].summary.length
        if not 0 <= start < length:
            raise ValueError("invalid cyclic start")
        return combine(
            self.range_summary(digest, start, length),
            self.range_summary(digest, 0, start),
        )

    def values(self, digest: str) -> Vector:
        node = self.nodes[digest]
        if node.kind == "leaf":
            if node.value is None:
                raise ProbeInvariantError("leaf node has no value")
            return (node.value,)
        if node.left is None or node.right is None:
            raise ProbeInvariantError("branch node has missing children")
        return self.values(node.left) + self.values(node.right)

    def reference_counts(self, digest: str) -> Counter[str]:
        counts: Counter[str] = Counter()

        def visit(node_digest: str) -> None:
            counts[node_digest] += 1
            node = self.nodes[node_digest]
            if node.left is not None:
                visit(node.left)
            if node.right is not None:
                visit(node.right)

        visit(digest)
        return counts


@dataclass(frozen=True)
class RowContext:
    row_id: int
    n: int
    u: int
    z: int
    denominator: int
    increments: Vector
    weights: Vector

    @property
    def key(self) -> tuple[int, int]:
        return self.n, self.u


@dataclass(frozen=True)
class SourceOccurrence:
    """Only the fields admitted before the structural barrier."""

    rooted_edge_id: int
    row: RowContext
    source_root_id: int
    source_normalized_vertex_id: int
    source_inverse_phase: int
    source_rooted_levels: Vector
    edited_phase: int
    sign: int


@dataclass(frozen=True)
class StructuralPrediction:
    occurrence: SourceOccurrence
    source_rooted_gap: Vector
    target_normalized_gap: Vector
    target_normalized_levels: Vector
    target_root_shift: int
    target_inverse_phase: int
    target_rooted_gap: Vector
    target_rooted_levels: Vector
    target_height: int
    level_max_indicator: Vector
    return_top_indicator: Vector | None
    structural_payload: dict[str, object]
    structural_digest: str
    operation_payload: dict[str, int]
    operation_record: dict[str, object]
    operation_bytes: int
    operation_sha256: str
    root_reference_record: dict[str, object]
    root_reference_bytes: int
    root_reference_sha256: str
    source_tree_digest: str
    target_tree_digest: str
    source_node_counts: Counter[str]
    target_node_counts: Counter[str]
    source_shared_references: int
    target_specific_references: int
    target_specific_digests: frozenset[str]
    target_cache_bytes: int
    target_cache_reference_bytes: int


def mechanical_gap(increments: Sequence[int], levels: Sequence[int]) -> Vector:
    if len(increments) != len(levels):
        raise ValueError("increments and levels have different widths")
    return tuple(int(increments[t]) + int(levels[t]) - int(levels[(t + 1) % len(levels)]) for t in range(len(levels)))


def rotate(values: Sequence[int], shift: int) -> Vector:
    width = len(values)
    if width == 0:
        return ()
    normalized = shift % width
    return tuple(int(values[(t + normalized) % width]) for t in range(width))


def prefix_values(values: Sequence[int]) -> Vector:
    total = 0
    result = [0]
    for value in values:
        total += int(value)
        result.append(total)
    return tuple(result)


def normalized_levels_from_gap(
    increments: Sequence[int],
    gap: Sequence[int],
) -> Vector:
    prefixes = prefix_values(tuple(int(a) - int(g) for a, g in zip(increments, gap, strict=True)))
    if prefixes[-1] != 0:
        raise ProbeInvariantError("gap reconstruction did not close")
    minimum = min(prefixes[:-1])
    return tuple(value - minimum for value in prefixes[:-1])


def decode_structural(  # noqa: C901
    occurrence: SourceOccurrence,
    store: BlockStore,
) -> StructuralPrediction:
    """Decode one rooted target without reading any target field."""
    row = occurrence.row
    u = row.u
    if (
        len(occurrence.source_rooted_levels) != u
        or min(occurrence.source_rooted_levels) != 0
        or not 0 <= occurrence.source_inverse_phase < u
        or not 0 <= occurrence.edited_phase < u
        or occurrence.sign not in (-1, 1)
    ):
        raise ValueError("invalid source-only rooted occurrence")

    rooted_gap = mechanical_gap(row.increments, occurrence.source_rooted_levels)
    if min(rooted_gap) < 0 or sum(rooted_gap) != row.z:
        raise ProbeInvariantError("source rooted gap is not legal of weight z")

    source_centered = tuple(u * gap - row.z for gap in rooted_gap)
    source_tree = store.build(source_centered)
    if store.nodes[source_tree].summary.total != 0:
        raise ProbeInvariantError("source centered tree does not close")
    if store.nodes[source_tree].summary.arg_high != 0:
        raise ProbeInvariantError("source rooted gap is not canonically rooted")

    plus_index = (occurrence.edited_phase + occurrence.source_inverse_phase) % u
    minus_index = (occurrence.edited_phase - 1 + occurrence.source_inverse_phase) % u
    target_tree = store.update_add(source_tree, plus_index, u * occurrence.sign)
    target_tree = store.update_add(target_tree, minus_index, -u * occurrence.sign)

    normalized_summary = store.rotated_summary(
        target_tree,
        occurrence.source_inverse_phase,
    )
    if normalized_summary.total != 0:
        raise ProbeInvariantError("target centered tree does not close")
    target_root_shift = normalized_summary.arg_high

    target_source_order_centered = store.values(target_tree)
    target_source_order_gap: list[int] = []
    for value in target_source_order_centered:
        numerator = value + row.z
        if numerator % u:
            raise ProbeInvariantError("centered leaf does not decode an integer gap")
        target_source_order_gap.append(numerator // u)
    if min(target_source_order_gap) < 0:
        raise ProbeInvariantError("accepted rooted occurrence produced a negative gap")

    target_normalized_gap = rotate(
        target_source_order_gap,
        occurrence.source_inverse_phase,
    )
    source_normalized_gap = rotate(
        rooted_gap,
        occurrence.source_inverse_phase,
    )
    expected_gap = list(source_normalized_gap)
    expected_gap[occurrence.edited_phase] += occurrence.sign
    expected_gap[(occurrence.edited_phase - 1) % u] -= occurrence.sign
    if target_normalized_gap != tuple(expected_gap):
        raise ProbeInvariantError("two-point gap update has the wrong orientation")

    target_normalized_levels = normalized_levels_from_gap(
        row.increments,
        target_normalized_gap,
    )
    target_rooted_gap = rotate(target_normalized_gap, target_root_shift)
    rooted_increments = tuple(int(a) - int(g) for a, g in zip(row.increments, target_rooted_gap, strict=True))
    rooted_summary = summarize(rooted_increments)
    rooted_prefixes = prefix_values(rooted_increments)
    if rooted_summary.total != 0 or rooted_summary.low != 0 or min(rooted_prefixes[:-1]) != 0:
        raise ProbeInvariantError("target rooted level prefixes are not canonical")
    target_rooted_levels = rooted_prefixes[:-1]
    target_height = rooted_summary.high
    level_max_indicator = tuple(int(level == target_height) for level in target_rooted_levels)
    return_top_indicator = level_max_indicator if target_height > 0 else None
    target_inverse_phase = (-target_root_shift) % u
    imported_root = canonical_root(
        row.increments,
        target_normalized_levels,
    )
    if (
        imported_root.root_shift != target_root_shift
        or imported_root.inverse_phase != target_inverse_phase
        or imported_root.rooted_levels != target_rooted_levels
    ):
        raise ProbeInvariantError("prefix-extrema decoder disagrees with the imported canonical root")

    source_counts = store.reference_counts(source_tree)
    target_counts = store.reference_counts(target_tree)
    source_digests = set(source_counts)
    target_specific = frozenset(set(target_counts) - source_digests)
    source_shared_references = sum(count for digest, count in target_counts.items() if digest in source_digests)
    target_specific_references = sum(count for digest, count in target_counts.items() if digest not in source_digests)
    target_cache_bytes = sum(store.nodes[digest].byte_count for digest in target_specific)
    target_cache_reference_bytes = sum(
        count * store.nodes[digest].byte_count
        for digest, count in target_counts.items()
        if digest not in source_digests
    )

    operation_payload = {
        "source_inverse_phase": occurrence.source_inverse_phase,
        "edited_phase": occurrence.edited_phase,
        "sign": occurrence.sign,
    }
    operation_record = _operation_codec_record(operation_payload)
    operation_framed = framed_json_bytes(operation_record)
    root_reference_record = _root_reference_codec_record(target_tree)
    root_reference_framed = framed_json_bytes(root_reference_record)
    structural_payload: dict[str, object] = {
        "decoder_version": DECODER_VERSION,
        "row": {"n": row.n, "u": row.u},
        "source_context_digest": payload_sha256(
            {
                "rooted_levels": occurrence.source_rooted_levels,
                "rooted_gap": rooted_gap,
            }
        ),
        "operation": operation_payload,
        "target_normalized_gap": target_normalized_gap,
        "target_normalized_levels": target_normalized_levels,
        "target_root_shift": target_root_shift,
        "target_inverse_phase": target_inverse_phase,
        "target_rooted_gap": target_rooted_gap,
        "target_rooted_levels": target_rooted_levels,
        "target_height": target_height,
        "level_max_indicator": level_max_indicator,
        "return_top_indicator": return_top_indicator,
        "source_tree_digest": source_tree,
        "target_tree_digest": target_tree,
        "operation_record_sha256": hashlib.sha256(operation_framed).hexdigest(),
        "root_reference_record_sha256": hashlib.sha256(root_reference_framed).hexdigest(),
        "root_reference_codec": "framed-json-sha256-hex-v1",
        "centered_summary": normalized_summary.as_tuple(),
        "rooted_level_summary": rooted_summary.as_tuple(),
        "causal_width": u,
        "width_to_row_ratio": 1,
        "source_dependence_row_global": True,
    }
    return StructuralPrediction(
        occurrence=occurrence,
        source_rooted_gap=rooted_gap,
        target_normalized_gap=target_normalized_gap,
        target_normalized_levels=target_normalized_levels,
        target_root_shift=target_root_shift,
        target_inverse_phase=target_inverse_phase,
        target_rooted_gap=target_rooted_gap,
        target_rooted_levels=target_rooted_levels,
        target_height=target_height,
        level_max_indicator=level_max_indicator,
        return_top_indicator=return_top_indicator,
        structural_payload=structural_payload,
        structural_digest=payload_sha256(structural_payload),
        operation_payload=operation_payload,
        operation_record=operation_record,
        operation_bytes=len(operation_framed),
        operation_sha256=hashlib.sha256(operation_framed).hexdigest(),
        root_reference_record=root_reference_record,
        root_reference_bytes=len(root_reference_framed),
        root_reference_sha256=hashlib.sha256(root_reference_framed).hexdigest(),
        source_tree_digest=source_tree,
        target_tree_digest=target_tree,
        source_node_counts=source_counts,
        target_node_counts=target_counts,
        source_shared_references=source_shared_references,
        target_specific_references=target_specific_references,
        target_specific_digests=target_specific,
        target_cache_bytes=target_cache_bytes,
        target_cache_reference_bytes=target_cache_reference_bytes,
    )


def _dependency_manifest() -> dict[str, object]:
    """Hash every local source artifact that can affect the scored decoder."""
    dependency_paths = {
        "rooted_edit_block_tool": Path(__file__).resolve(),
        "first_return_analyzer": Path(inspect.getsourcefile(analyze_endpoint) or "").resolve(),
        "root_phase_transport": Path(inspect.getsourcefile(canonical_root) or "").resolve(),
        "mechanical_increments": Path(inspect.getsourcefile(mechanical_increments) or "").resolve(),
        "mechanical_weights": Path(inspect.getsourcefile(mechanical_weights) or "").resolve(),
        "proof_audit": PROOF_AUDIT_PATH.resolve(),
    }
    files = {}
    for name, path in dependency_paths.items():
        if not path.is_file():
            raise FileNotFoundError(f"dependency {name!r} is unavailable at {path}")
        files[name] = {
            "path": str(path),
            "sha256": _sha256(path),
            "bytes": path.stat().st_size,
        }
    functions = {}
    for name, value in (
        ("summarize", summarize),
        ("combine", combine),
        ("BlockStore", BlockStore),
        ("mechanical_gap", mechanical_gap),
        ("normalized_levels_from_gap", normalized_levels_from_gap),
        ("decode_structural", decode_structural),
        ("analyze_endpoint", analyze_endpoint),
        ("canonical_root", canonical_root),
        ("mechanical_increments", mechanical_increments),
        ("mechanical_weights", mechanical_weights),
    ):
        source = inspect.getsource(value).encode("utf-8")
        source_path = Path(inspect.getsourcefile(value) or "").resolve()
        module_name = value.__module__
        if source_path == Path(__file__).resolve():
            module_name = "tools.probe_ctf_rooted_edit_blocks"
        functions[name] = {
            "module": module_name,
            "qualname": value.__qualname__,
            "sha256": hashlib.sha256(source).hexdigest(),
            "bytes": len(source),
        }
    payload: dict[str, object] = {
        "manifest_version": "ctf-rooted-edit-block-dependencies-v1",
        "files": files,
        "functions": functions,
    }
    return {
        **payload,
        "manifest_sha256": payload_sha256(payload),
    }


def _after_structural_barrier() -> None:
    """Test hook called only after the structural digest is durable."""


def _return_payload_from_analysis(analysis: Mapping[str, object]) -> dict[str, object]:
    arcs = []
    for arc in analysis["arcs"]:
        arcs.append(
            {
                "arc_index": int(arc["arc_index"]),
                "start_phase": int(arc["start"]),
                "stop_phase": int(arc["stop"]),
                "length": int(arc["length"]),
                "phases": tuple(int(v) for v in arc["phases"]),
                "dyadic": int(arc["dyadic"]),
                "ternary": int(arc["ternary"]),
                "dense_theta": int(arc["dense_theta"]),
                "dense_start_numerator": int(arc["dense_start_numerator"]),
                "dense_stop_numerator": int(arc["dense_stop_numerator"]),
                "dense_contraction_lhs": int(arc["dense_contraction_lhs"]),
                "dense_contraction_valid": bool(arc["dense_contraction_valid"]),
                "peeled_theta": int(arc["peeled_theta"]),
                "peeled_start_numerator": int(arc["peeled_start_numerator"]),
                "peeled_stop_numerator": int(arc["peeled_stop_numerator"]),
                "peeled_contraction_lhs": int(arc["peeled_contraction_lhs"]),
                "peeled_contraction_valid": bool(arc["peeled_contraction_valid"]),
                "positive_rational_endpoints": bool(arc["positive_rational_endpoints"]),
                "one_ninth_lower_bound_valid": bool(arc["one_ninth_lower_bound_valid"]),
                "factor_numerator": int(arc["factor_numerator"]),
                "factor_denominator": int(arc["factor_denominator"]),
                "integral_adjacent_congruence_scope": str(arc["integral_adjacent_congruence_scope"]),
                "integral_adjacent_start_state": arc["integral_adjacent_start_state"],
                "integral_adjacent_stop_state": arc["integral_adjacent_stop_state"],
                "adjacent_congruence_left_valid": arc["adjacent_congruence_left_valid"],
                "adjacent_congruence_right_valid": arc["adjacent_congruence_right_valid"],
                "all_valid": bool(arc["all_valid"]),
            }
        )
    return {
        "return_scope": str(analysis["return_scope"]),
        "top_indicator": analysis["top_indicator"],
        "top_support": analysis["top_support"],
        "top_entrances": analysis["boundaries"],
        "peeled_source": analysis["peeled_source"],
        "peeled_response_numerators": analysis["peeled_response_numerators"],
        "peel_sign_valid": analysis["peel_sign_valid"],
        "native_arc_count": len(arcs),
        "divided_product_numerator": analysis["divided_product_numerator"],
        "divided_product_denominator": analysis["divided_product_denominator"],
        "divided_closure_valid": analysis["divided_closure_valid"],
        "integral_scope": str(analysis["integral_scope"]),
        "integral_peeled_state": analysis["integral_peeled_state"],
        "integral_peeled_nonnegative": analysis["integral_peeled_nonnegative"],
        "proper_crt_status": str(analysis["proper_crt_status"]),
        "native_arcs": tuple(arcs),
    }


def _nullable_int(value: object) -> int | None:
    return int(value) if value is not None else None


def _nullable_bool(value: object) -> bool | None:
    return bool(value) if value is not None else None


def _stored_return_payload(
    m4d: sqlite3.Connection,
    endpoint: sqlite3.Row,
) -> dict[str, object]:
    arcs = []
    for arc in m4d.execute(
        """
        SELECT * FROM native_return_arcs
        WHERE endpoint_id = ? ORDER BY arc_index
        """,
        (int(endpoint["endpoint_id"]),),
    ):
        arcs.append(
            {
                "arc_index": int(arc["arc_index"]),
                "start_phase": int(arc["start_phase"]),
                "stop_phase": int(arc["stop_phase"]),
                "length": int(arc["length"]),
                "phases": _decode_vector(
                    arc["phases"],
                    field="M4d native_return_arcs.phases",
                ),
                "dyadic": int(arc["dyadic"]),
                "ternary": int(arc["ternary"]),
                "dense_theta": int(arc["dense_theta"]),
                "dense_start_numerator": int(arc["dense_start_numerator"]),
                "dense_stop_numerator": int(arc["dense_stop_numerator"]),
                "dense_contraction_lhs": int(arc["dense_contraction_lhs"]),
                "dense_contraction_valid": bool(arc["dense_contraction_valid"]),
                "peeled_theta": int(arc["peeled_theta"]),
                "peeled_start_numerator": int(arc["peeled_start_numerator"]),
                "peeled_stop_numerator": int(arc["peeled_stop_numerator"]),
                "peeled_contraction_lhs": int(arc["peeled_contraction_lhs"]),
                "peeled_contraction_valid": bool(arc["peeled_contraction_valid"]),
                "positive_rational_endpoints": bool(arc["positive_rational_endpoints"]),
                "one_ninth_lower_bound_valid": bool(arc["one_ninth_lower_bound_valid"]),
                "factor_numerator": int(arc["factor_numerator"]),
                "factor_denominator": int(arc["factor_denominator"]),
                "integral_adjacent_congruence_scope": str(arc["integral_adjacent_congruence_scope"]),
                "integral_adjacent_start_state": _nullable_int(arc["integral_adjacent_start_state"]),
                "integral_adjacent_stop_state": _nullable_int(arc["integral_adjacent_stop_state"]),
                "adjacent_congruence_left_valid": _nullable_bool(arc["adjacent_congruence_left_valid"]),
                "adjacent_congruence_right_valid": _nullable_bool(arc["adjacent_congruence_right_valid"]),
                "all_valid": bool(arc["all_valid"]),
            }
        )
    return {
        "return_scope": str(endpoint["return_scope"]),
        "top_indicator": _decode_optional_vector(
            endpoint["top_indicator"],
            field="M4d endpoints.top_indicator",
        ),
        "top_support": (
            _decode_optional_vector(
                endpoint["top_support"],
                field="M4d endpoints.top_support",
            )
            or ()
        ),
        "top_entrances": (
            _decode_optional_vector(
                endpoint["top_entrances"],
                field="M4d endpoints.top_entrances",
            )
            or ()
        ),
        "peeled_source": _decode_optional_vector(
            endpoint["peeled_source"],
            field="M4d endpoints.peeled_source",
        ),
        "peeled_response_numerators": _decode_optional_vector(
            endpoint["peeled_response_numerators"],
            field="M4d endpoints.peeled_response_numerators",
        ),
        "peel_sign_valid": _nullable_bool(endpoint["peel_sign_valid"]),
        "native_arc_count": int(endpoint["native_arc_count"]),
        "divided_product_numerator": _nullable_int(endpoint["divided_product_numerator"]),
        "divided_product_denominator": _nullable_int(endpoint["divided_product_denominator"]),
        "divided_closure_valid": _nullable_bool(endpoint["divided_closure_valid"]),
        "integral_scope": str(endpoint["integral_scope"]),
        "integral_peeled_state": _decode_optional_vector(
            endpoint["integral_peeled_state"],
            field="M4d endpoints.integral_peeled_state",
        ),
        "integral_peeled_nonnegative": _nullable_bool(endpoint["integral_peeled_nonnegative"]),
        "proper_crt_status": str(endpoint["proper_crt_status"]),
        "native_arcs": tuple(arcs),
    }


def _required_schema(
    connection: sqlite3.Connection,
    required: Mapping[str, set[str]],
    *,
    label: str,
) -> None:
    tables = {str(record[0]) for record in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}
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


def _require_quick_check(
    connection: sqlite3.Connection,
    *,
    label: str,
) -> None:
    result = tuple(str(record[0]) for record in connection.execute("PRAGMA quick_check"))
    if result != ("ok",):
        raise ProbeInvariantError(f"{label} SQLite quick_check failed: {result}")


def _metadata_rows(
    metadata: Mapping[str, object],
    *,
    label: str,
) -> Rows:
    raw_rows = metadata.get("rows")
    try:
        parsed = tuple(
            (int(row[0]), int(row[1]))  # type: ignore[index]
            for row in raw_rows  # type: ignore[union-attr]
        )
    except (IndexError, TypeError, ValueError) as error:
        raise ValueError(f"{label} metadata rows are malformed") from error
    if parsed != DEFAULT_ROWS:
        raise ValueError(f"{label} metadata rows must equal {DEFAULT_ROWS} in exact order")
    return parsed


def _validate_metadata_counts(
    metadata: Mapping[str, object],
    *,
    label: str,
    total_key: str,
) -> None:
    if total_key in metadata and int(metadata[total_key]) != EXPECTED_ROOTED_TOTAL:
        raise ValueError(f"{label} metadata {total_key} must equal {EXPECTED_ROOTED_TOTAL}")
    row_facts = metadata.get("row_facts")
    if row_facts is None:
        return
    if not isinstance(row_facts, list):
        raise ValueError(f"{label} metadata row_facts must be a list")
    observed: dict[tuple[int, int], int] = {}
    for fact in row_facts:
        if not isinstance(fact, dict):
            raise ValueError(f"{label} metadata row fact is not an object")
        key = int(fact["n"]), int(fact["u"])
        if label == "M4c":
            count = int(fact["graphs"]["rooted"]["edges"])
        else:
            count = int(fact["namespaces"][ROOTED_NAMESPACE]["accepted_transitions"])
        if key in observed:
            raise ValueError(f"{label} metadata repeats row fact {key}")
        observed[key] = count
    if observed != EXPECTED_ROOTED_COUNTS:
        raise ValueError(f"{label} metadata rooted row counts disagree: {observed}")


def _validate_rooted_occurrence_sets(
    m4c: sqlite3.Connection,
    m4d: sqlite3.Connection,
) -> dict[str, object]:
    m4c_records = tuple(
        (
            int(record["rooted_edge_id"]),
            int(record["n"]),
            int(record["u"]),
        )
        for record in m4c.execute(
            """
            SELECT re.rooted_edge_id, r.n, r.u
            FROM rooted_edges AS re
            JOIN rows AS r ON r.row_id = re.row_id
            ORDER BY re.rooted_edge_id
            """
        )
    )
    m4d_records = tuple(
        (
            int(record["input_transition_id"]),
            int(record["n"]),
            int(record["u"]),
        )
        for record in m4d.execute(
            """
            SELECT t.input_transition_id, r.n, r.u
            FROM transitions AS t
            JOIN rows AS r ON r.row_id = t.row_id
            WHERE t.namespace = ?
              AND t.input_object_kind = 'accepted_edge'
              AND t.transition_status = 'accepted'
            ORDER BY t.input_transition_id
            """,
            (ROOTED_NAMESPACE,),
        )
    )
    if len(set(m4c_records)) != len(m4c_records):
        raise ProbeInvariantError("M4c rooted occurrence keys are not unique")
    if len(set(m4d_records)) != len(m4d_records):
        raise ProbeInvariantError("M4d rooted occurrence keys are not unique")
    if m4c_records != m4d_records:
        raise ProbeInvariantError("M4c and M4d rooted occurrence sets are not exactly one-to-one")
    counts = Counter((n, u) for _edge_id, n, u in m4c_records)
    if dict(counts) != EXPECTED_ROOTED_COUNTS:
        raise ProbeInvariantError(f"rooted occurrence cardinalities disagree: {dict(counts)}")
    if len(m4c_records) != EXPECTED_ROOTED_TOTAL:
        raise ProbeInvariantError(f"rooted occurrence total is not {EXPECTED_ROOTED_TOTAL}")
    return {
        "m4c_m4d_one_to_one": True,
        "total": len(m4c_records),
        "per_row": {f"{n}:{u}": counts[(n, u)] for n, u in DEFAULT_ROWS},
    }


def _load_inputs(  # noqa: C901
    *,
    m4c_database_path: Path,
    m4c_metadata_path: Path,
    m4d_database_path: Path,
    m4d_metadata_path: Path,
    rows: Rows,
) -> tuple[
    sqlite3.Connection,
    sqlite3.Connection,
    dict[str, object],
    dict[str, object],
    dict[str, object],
]:
    for path in (
        m4c_database_path,
        m4c_metadata_path,
        m4d_database_path,
        m4d_metadata_path,
    ):
        if not path.exists():
            raise FileNotFoundError(path)
    m4c_metadata = json.loads(m4c_metadata_path.read_text(encoding="utf-8"))
    m4d_metadata = json.loads(m4d_metadata_path.read_text(encoding="utf-8"))
    if m4c_metadata.get("status") != "complete" or m4c_metadata.get("schema_version") != M4C_SCHEMA:
        raise ValueError("M4c metadata is not a completed authoritative v2 run")
    if m4d_metadata.get("status") != "complete" or m4d_metadata.get("schema_version") != M4D_SCHEMA:
        raise ValueError("M4d metadata is not a completed authoritative v1 run")
    if int(m4c_metadata.get("validation_failures", 0)) != 0:
        raise ValueError("M4c metadata records validation failures")
    if int(m4d_metadata.get("validation_failures", 0)) != 0:
        raise ValueError("M4d metadata records validation failures")
    if rows != DEFAULT_ROWS:
        raise ValueError(f"rooted block replay rows must equal {DEFAULT_ROWS} in exact order")
    _metadata_rows(m4c_metadata, label="M4c")
    _metadata_rows(m4d_metadata, label="M4d")
    _validate_metadata_counts(
        m4c_metadata,
        label="M4c",
        total_key="rooted_edges",
    )
    _validate_metadata_counts(
        m4d_metadata,
        label="M4d",
        total_key="rooted_transitions",
    )
    for metadata, database_path, metadata_path, label in (
        (m4c_metadata, m4c_database_path, m4c_metadata_path, "M4c"),
        (m4d_metadata, m4d_database_path, m4d_metadata_path, "M4d"),
    ):
        recorded_database = metadata.get("database_path")
        recorded_metadata = metadata.get("metadata_path")
        if not isinstance(recorded_database, str) or Path(recorded_database).resolve() != database_path.resolve():
            raise ValueError(f"{label} database path disagrees with metadata")
        if not isinstance(recorded_metadata, str) or Path(recorded_metadata).resolve() != metadata_path.resolve():
            raise ValueError(f"{label} metadata self-path disagrees")

    hashes = {
        "m4c_database_sha256": _sha256(m4c_database_path),
        "m4c_metadata_sha256": _sha256(m4c_metadata_path),
        "m4d_database_sha256": _sha256(m4d_database_path),
        "m4d_metadata_sha256": _sha256(m4d_metadata_path),
    }
    if (
        m4d_metadata.get("input_m4c_database_sha256") != hashes["m4c_database_sha256"]
        or m4d_metadata.get("input_m4c_metadata_sha256") != hashes["m4c_metadata_sha256"]
    ):
        raise ValueError("M4d provenance does not bind the supplied M4c inputs")
    recorded_m4c_path = m4d_metadata.get("input_m4c_database_path")
    recorded_m4c_metadata_path = m4d_metadata.get("input_m4c_metadata_path")
    if (
        not isinstance(recorded_m4c_path, str)
        or Path(recorded_m4c_path).resolve() != m4c_database_path.resolve()
        or not isinstance(recorded_m4c_metadata_path, str)
        or Path(recorded_m4c_metadata_path).resolve() != m4c_metadata_path.resolve()
    ):
        raise ValueError("M4d M4c path provenance disagrees")

    m4c = _open_readonly(m4c_database_path)
    m4d = _open_readonly(m4d_database_path)
    _required_schema(
        m4c,
        {
            "rows": {
                "row_id",
                "n",
                "u",
                "z",
                "denominator",
                "increments",
                "weights",
            },
            "rooted_edges": {
                "rooted_edge_id",
                "row_id",
                "normalized_edge_id",
                "source_root_id",
                "target_root_id",
                "source_normalized_vertex_id",
                "target_normalized_vertex_id",
                "source_inverse_phase",
                "target_inverse_phase",
                "target_root_shift",
            },
            "normalized_edges": {
                "edge_id",
                "left_vertex_id",
                "right_vertex_id",
                "edited_phase",
                "sign_left_to_right",
            },
            "rooted_vertices": {"root_vertex_id", "levels", "height"},
            "normalized_vertices": {"vertex_id", "levels", "height"},
            "root_origin_maps": {
                "normalized_vertex_id",
                "root_vertex_id",
                "root_shift",
                "inverse_phase",
            },
        },
        label="M4c",
    )
    _required_schema(
        m4d,
        {
            "rows": {"row_id", "n", "u", "m4c_row_id"},
            "transitions": {
                "transition_id",
                "namespace",
                "input_object_kind",
                "input_transition_id",
                "transition_status",
                "source_endpoint_id",
                "target_endpoint_id",
                "return_scope",
                "validation_ok",
            },
            "endpoints": {
                "endpoint_id",
                "namespace",
                "input_vertex_id",
                "levels",
                "height",
                "return_scope",
                "top_indicator",
                "top_support",
                "top_entrances",
            },
            "native_return_arcs": {"endpoint_id", "arc_index", "all_valid"},
        },
        label="M4d",
    )
    _require_quick_check(m4c, label="M4c input")
    _require_quick_check(m4d, label="M4d input")
    input_assertions = _validate_rooted_occurrence_sets(m4c, m4d)
    return (
        m4c,
        m4d,
        m4c_metadata,
        m4d_metadata,
        {
            **hashes,
            "input_sqlite_quick_check": {"m4c": "ok", "m4d": "ok"},
            "input_rooted_occurrences": input_assertions,
        },
    )


def _load_rows(m4c: sqlite3.Connection, rows: Rows) -> dict[int, RowContext]:
    selected = set(rows)
    result: dict[int, RowContext] = {}
    for record in m4c.execute("SELECT * FROM rows ORDER BY n, u"):
        key = int(record["n"]), int(record["u"])
        if key not in selected:
            continue
        row = RowContext(
            row_id=int(record["row_id"]),
            n=key[0],
            u=key[1],
            z=int(record["z"]),
            denominator=int(record["denominator"]),
            increments=_decode_vector(
                record["increments"],
                field="M4c rows.increments",
            ),
            weights=_decode_vector(
                record["weights"],
                field="M4c rows.weights",
            ),
        )
        expected_increments = mechanical_increments(row.u, row.z)
        expected_weights = mechanical_weights(row.u, row.z)
        if (
            row.n != row.u + row.z
            or len(row.increments) != row.u
            or sum(row.increments) != row.z
            or len(row.weights) != row.u
            or row.denominator != (1 << row.n) - 3**row.u
            or row.denominator <= 0
            or math.gcd(row.u, row.z) != 1
            or row.increments != expected_increments
            or row.weights != expected_weights
        ):
            raise ProbeInvariantError(f"M4c row {key} violates the coprime mechanical positive-D scope")
        result[row.row_id] = row
    if {row.key for row in result.values()} != selected:
        raise ValueError("requested rows are absent from M4c")
    return result


def _source_occurrences(
    m4c: sqlite3.Connection,
    row: RowContext,
) -> tuple[SourceOccurrence, ...]:
    """Load only fields admitted before the target-truth barrier."""
    records = m4c.execute(
        """
        SELECT
            re.rooted_edge_id,
            re.source_root_id,
            re.source_normalized_vertex_id,
            re.source_inverse_phase,
            ne.edited_phase,
            ne.sign_left_to_right,
            rv.levels AS source_rooted_levels
        FROM rooted_edges AS re
        JOIN normalized_edges AS ne
          ON ne.edge_id = re.normalized_edge_id
        JOIN rooted_vertices AS rv
          ON rv.root_vertex_id = re.source_root_id
        WHERE re.row_id = ?
        ORDER BY re.rooted_edge_id
        """,
        (row.row_id,),
    )
    result = []
    for record in records:
        result.append(
            SourceOccurrence(
                rooted_edge_id=int(record["rooted_edge_id"]),
                row=row,
                source_root_id=int(record["source_root_id"]),
                source_normalized_vertex_id=int(record["source_normalized_vertex_id"]),
                source_inverse_phase=int(record["source_inverse_phase"]),
                source_rooted_levels=_decode_vector(
                    record["source_rooted_levels"],
                    field="M4c rooted_vertices.levels",
                ),
                edited_phase=int(record["edited_phase"]),
                sign=int(record["sign_left_to_right"]),
            )
        )
    return tuple(result)


def _target_truth(
    *,
    m4c: sqlite3.Connection,
    m4d: sqlite3.Connection,
    prediction: StructuralPrediction,
) -> dict[str, object]:
    """Read target/root/return truth; call only after the digest barrier."""
    occurrence = prediction.occurrence
    edge = m4c.execute(
        """
        SELECT
            re.target_root_id,
            re.target_normalized_vertex_id,
            re.target_root_shift,
            re.target_inverse_phase,
            re.self_loop,
            re.parallel_key,
            re.parallel_multiplicity,
            re.source_normalized_vertex_id,
            ne.left_vertex_id,
            ne.right_vertex_id,
            ne.edited_phase,
            ne.sign_left_to_right,
            nv.levels AS target_normalized_levels,
            rv.levels AS target_rooted_levels,
            rv.height AS target_rooted_height,
            rom.root_shift AS origin_root_shift,
            rom.inverse_phase AS origin_inverse_phase,
            rom.root_vertex_id AS origin_root_id
        FROM rooted_edges AS re
        JOIN normalized_edges AS ne
          ON ne.edge_id = re.normalized_edge_id
        JOIN normalized_vertices AS nv
          ON nv.vertex_id = re.target_normalized_vertex_id
        JOIN rooted_vertices AS rv
          ON rv.root_vertex_id = re.target_root_id
        JOIN root_origin_maps AS rom
          ON rom.normalized_vertex_id = re.target_normalized_vertex_id
        WHERE re.rooted_edge_id = ?
        """,
        (occurrence.rooted_edge_id,),
    ).fetchone()
    if edge is None:
        raise ProbeInvariantError("M4c target truth is missing")
    if (
        int(edge["source_normalized_vertex_id"]) != occurrence.source_normalized_vertex_id
        or int(edge["left_vertex_id"]) != occurrence.source_normalized_vertex_id
        or int(edge["edited_phase"]) != occurrence.edited_phase
        or int(edge["sign_left_to_right"]) != occurrence.sign
        or int(edge["right_vertex_id"]) != int(edge["target_normalized_vertex_id"])
    ):
        raise ProbeInvariantError("M4c target orientation changed after barrier")

    m4d_transition = m4d.execute(
        """
        SELECT
            e.*,
            t.transition_id AS m4d_transition_id,
            t.return_scope AS transition_return_scope,
            t.validation_ok AS transition_validation_ok
        FROM transitions AS t
        JOIN endpoints AS e
          ON e.endpoint_id = t.target_endpoint_id
        JOIN rows AS r
          ON r.row_id = t.row_id
        WHERE t.namespace = ?
          AND t.input_object_kind = 'accepted_edge'
          AND t.transition_status = 'accepted'
          AND t.input_transition_id = ?
          AND r.n = ?
          AND r.u = ?
        """,
        (
            ROOTED_NAMESPACE,
            occurrence.rooted_edge_id,
            occurrence.row.n,
            occurrence.row.u,
        ),
    ).fetchone()
    if m4d_transition is None:
        raise ProbeInvariantError("M4d rooted transition truth is missing")
    if not bool(m4d_transition["transition_validation_ok"]):
        raise ProbeInvariantError("M4d rooted transition is invalid")

    stored_return = _stored_return_payload(m4d, m4d_transition)
    target_normalized_levels = _decode_vector(
        edge["target_normalized_levels"],
        field="M4c normalized target levels",
    )
    target_rooted_levels = _decode_vector(
        edge["target_rooted_levels"],
        field="M4c rooted target levels",
    )
    m4d_levels = _decode_vector(
        m4d_transition["levels"],
        field="M4d target endpoint levels",
    )
    return {
        "target_root_id": int(edge["target_root_id"]),
        "target_normalized_vertex_id": int(edge["target_normalized_vertex_id"]),
        "target_normalized_levels": target_normalized_levels,
        "target_rooted_levels": target_rooted_levels,
        "target_rooted_height": int(edge["target_rooted_height"]),
        "target_root_shift": int(edge["target_root_shift"]),
        "target_inverse_phase": int(edge["target_inverse_phase"]),
        "origin_root_shift": int(edge["origin_root_shift"]),
        "origin_inverse_phase": int(edge["origin_inverse_phase"]),
        "origin_root_id": int(edge["origin_root_id"]),
        "self_loop": bool(edge["self_loop"]),
        "parallel_key": str(edge["parallel_key"]),
        "parallel_multiplicity": int(edge["parallel_multiplicity"]),
        "m4d_transition_id": int(m4d_transition["m4d_transition_id"]),
        "m4d_target_input_vertex_id": int(m4d_transition["input_vertex_id"]),
        "m4d_target_levels": m4d_levels,
        "m4d_return_scope": str(m4d_transition["transition_return_scope"]),
        "m4d_return_payload": stored_return,
    }


def compare_after_barrier(
    *,
    m4c: sqlite3.Connection,
    m4d: sqlite3.Connection,
    prediction: StructuralPrediction,
) -> dict[str, object]:
    truth = _target_truth(m4c=m4c, m4d=m4d, prediction=prediction)
    row = prediction.occurrence.row
    return_row = ReturnRowSpec(
        row_id=row.row_id,
        n=row.n,
        u=row.u,
        denominator=row.denominator,
        increments=row.increments,
        weights=row.weights,
        m4b_row_id=0,
        m4c_row_id=row.row_id,
    )
    predicted_analysis = analyze_endpoint(
        return_row,
        prediction.target_rooted_levels,
    )
    predicted_return = _return_payload_from_analysis(predicted_analysis)
    stored_return = truth["m4d_return_payload"]

    checks = {
        "normalized_levels": (prediction.target_normalized_levels == truth["target_normalized_levels"]),
        "rooted_levels": (prediction.target_rooted_levels == truth["target_rooted_levels"]),
        "rooted_height": (prediction.target_height == truth["target_rooted_height"]),
        "root_shift": (prediction.target_root_shift == truth["target_root_shift"] == truth["origin_root_shift"]),
        "inverse_phase": (
            prediction.target_inverse_phase == truth["target_inverse_phase"] == truth["origin_inverse_phase"]
        ),
        "origin_root": truth["target_root_id"] == truth["origin_root_id"],
        "m4d_target_root": (truth["target_root_id"] == truth["m4d_target_input_vertex_id"]),
        "m4d_levels": (prediction.target_rooted_levels == truth["m4d_target_levels"]),
        "top_indicator": (prediction.return_top_indicator == stored_return["top_indicator"]),
        "m4d_return": (canonical_json_bytes(predicted_return) == canonical_json_bytes(stored_return)),
    }
    structural_exact = all(
        checks[name]
        for name in (
            "normalized_levels",
            "rooted_levels",
            "rooted_height",
            "root_shift",
            "inverse_phase",
            "origin_root",
            "m4d_target_root",
            "m4d_levels",
            "top_indicator",
        )
    )
    return_exact = bool(checks["m4d_return"])
    raw_payload = {
        "target_normalized_levels": truth["target_normalized_levels"],
        "target_rooted_levels": truth["target_rooted_levels"],
        "target_root_shift": truth["target_root_shift"],
        "target_inverse_phase": truth["target_inverse_phase"],
        "return_history": stored_return,
    }
    predicted_payload = {
        "target_normalized_levels": prediction.target_normalized_levels,
        "target_rooted_levels": prediction.target_rooted_levels,
        "target_root_shift": prediction.target_root_shift,
        "target_inverse_phase": prediction.target_inverse_phase,
        "return_history": predicted_return,
    }
    raw_record = _raw_codec_record(raw_payload)
    fallback_record = _fallback_codec_record(raw_payload)
    return {
        "checks": checks,
        "structural_exact": structural_exact,
        "return_exact": return_exact,
        "exact": structural_exact and return_exact,
        "return_scope": truth["m4d_return_scope"],
        "raw_payload": raw_payload,
        "predicted_payload": predicted_payload,
        "raw_bytes": len(framed_json_bytes(raw_record)),
        "raw_sha256": payload_sha256(raw_record),
        "prospective_fallback_bytes": len(framed_json_bytes(fallback_record)),
        "prospective_fallback_sha256": payload_sha256(fallback_record),
        "predicted_sha256": payload_sha256(predicted_payload),
        "target_root_id": truth["target_root_id"],
        "target_normalized_vertex_id": truth["target_normalized_vertex_id"],
        "self_loop": truth["self_loop"],
        "parallel_key": truth["parallel_key"],
        "parallel_multiplicity": truth["parallel_multiplicity"],
        "m4d_transition_id": truth["m4d_transition_id"],
    }


def _initialize_output(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        PRAGMA foreign_keys=ON;
        CREATE TABLE rows (
            row_id INTEGER PRIMARY KEY,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            z INTEGER NOT NULL,
            denominator INTEGER NOT NULL,
            increments TEXT NOT NULL,
            weights TEXT NOT NULL,
            stage TEXT NOT NULL,
            UNIQUE(n, u)
        );
        CREATE TABLE block_nodes (
            digest TEXT PRIMARY KEY,
            kind TEXT NOT NULL,
            length INTEGER NOT NULL,
            total INTEGER NOT NULL,
            low INTEGER NOT NULL,
            high INTEGER NOT NULL,
            arg_high INTEGER NOT NULL,
            payload TEXT NOT NULL,
            byte_count INTEGER NOT NULL
        );
        CREATE TABLE structural_predictions (
            prediction_id INTEGER PRIMARY KEY,
            rooted_edge_id INTEGER NOT NULL UNIQUE,
            row_id INTEGER NOT NULL REFERENCES rows(row_id),
            stage TEXT NOT NULL,
            source_root_id INTEGER NOT NULL,
            source_normalized_vertex_id INTEGER NOT NULL,
            source_inverse_phase INTEGER NOT NULL,
            edited_phase INTEGER NOT NULL,
            sign INTEGER NOT NULL,
            structural_digest TEXT NOT NULL,
            structural_payload TEXT NOT NULL,
            source_tree_digest TEXT NOT NULL,
            target_tree_digest TEXT NOT NULL,
            source_node_references INTEGER NOT NULL,
            target_node_references INTEGER NOT NULL,
            source_shared_references INTEGER NOT NULL,
            target_specific_references INTEGER NOT NULL,
            unique_target_specific_nodes INTEGER NOT NULL,
            target_cache_bytes INTEGER NOT NULL,
            target_cache_reference_bytes INTEGER NOT NULL,
            frozen_covered_references INTEGER NOT NULL,
            residual_node_references INTEGER NOT NULL,
            residual_node_bytes INTEGER NOT NULL,
            operation_bytes INTEGER NOT NULL,
            root_reference_bytes INTEGER NOT NULL,
            causal_width INTEGER NOT NULL,
            width_to_row_ratio REAL NOT NULL,
            source_dependence_row_global INTEGER NOT NULL,
            barrier_status TEXT NOT NULL,
            truth_joined INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE occurrence_nodes (
            rooted_edge_id INTEGER NOT NULL,
            node_digest TEXT NOT NULL REFERENCES block_nodes(digest),
            role TEXT NOT NULL,
            reference_count INTEGER NOT NULL,
            source_shared INTEGER NOT NULL,
            frozen_covered INTEGER,
            PRIMARY KEY(rooted_edge_id, node_digest, role)
        );
        CREATE TABLE compressed_records (
            record_id INTEGER PRIMARY KEY,
            record_kind TEXT NOT NULL,
            row_id INTEGER REFERENCES rows(row_id),
            rooted_edge_id INTEGER,
            node_digest TEXT,
            node_kind TEXT,
            block_length INTEGER,
            stream_offset INTEGER NOT NULL UNIQUE,
            byte_count INTEGER NOT NULL,
            record_sha256 TEXT NOT NULL
        );
        CREATE TABLE truth_comparisons (
            comparison_id INTEGER PRIMARY KEY,
            rooted_edge_id INTEGER NOT NULL UNIQUE,
            row_id INTEGER NOT NULL REFERENCES rows(row_id),
            return_scope TEXT NOT NULL,
            structural_exact INTEGER NOT NULL,
            return_exact INTEGER NOT NULL,
            exact INTEGER NOT NULL,
            checks TEXT NOT NULL,
            raw_bytes INTEGER NOT NULL,
            raw_sha256 TEXT NOT NULL,
            raw_stream_offset INTEGER NOT NULL UNIQUE,
            fallback_bytes INTEGER NOT NULL,
            fallback_sha256 TEXT NOT NULL,
            predicted_sha256 TEXT NOT NULL,
            target_root_id INTEGER NOT NULL,
            target_normalized_vertex_id INTEGER NOT NULL,
            self_loop INTEGER NOT NULL,
            parallel_key TEXT NOT NULL,
            parallel_multiplicity INTEGER NOT NULL,
            m4d_transition_id INTEGER NOT NULL
        );
        CREATE TABLE freeze_events (
            freeze_id INTEGER PRIMARY KEY CHECK(freeze_id = 1),
            after_row TEXT NOT NULL,
            before_row TEXT NOT NULL,
            dictionary_sha256 TEXT NOT NULL,
            codec_header_sha256 TEXT NOT NULL,
            codec_header_bytes INTEGER NOT NULL,
            node_count INTEGER NOT NULL,
            node_bytes INTEGER NOT NULL,
            dictionary_bytes INTEGER NOT NULL,
            payload TEXT NOT NULL
        );
        CREATE TABLE stage_metrics (
            metric_id INTEGER PRIMARY KEY,
            stage_key TEXT NOT NULL UNIQUE,
            payload TEXT NOT NULL
        );
        CREATE TABLE failures (
            failure_id INTEGER PRIMARY KEY,
            kind TEXT NOT NULL,
            rooted_edge_id INTEGER,
            payload TEXT NOT NULL
        );
        CREATE TABLE checkpoints (
            checkpoint_id INTEGER PRIMARY KEY CHECK(checkpoint_id = 1),
            status TEXT NOT NULL,
            label TEXT NOT NULL,
            structural_records INTEGER NOT NULL,
            comparison_records INTEGER NOT NULL,
            failure_records INTEGER NOT NULL,
            pending_truth_records INTEGER NOT NULL,
            frozen_dictionary_sha256 TEXT,
            elapsed_seconds REAL NOT NULL
        );
        """
    )


def _insert_block_nodes(
    output: sqlite3.Connection,
    store: BlockStore,
    digests: Iterable[str],
) -> None:
    for digest in sorted(set(digests)):
        node = store.nodes[digest]
        output.execute(
            """
            INSERT OR IGNORE INTO block_nodes (
                digest, kind, length, total, low, high, arg_high,
                payload, byte_count
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                digest,
                node.kind,
                node.summary.length,
                node.summary.total,
                node.summary.low,
                node.summary.high,
                node.summary.arg_high,
                canonical_json_bytes(node.payload).decode("utf-8"),
                node.byte_count,
            ),
        )


def _insert_compressed_record(
    output: sqlite3.Connection,
    *,
    record_kind: str,
    row_id: int | None,
    rooted_edge_id: int | None,
    node_digest: str | None,
    node_kind: str | None,
    block_length: int | None,
    stream_offset: int,
    byte_count: int,
    record_sha256: str,
) -> None:
    output.execute(
        """
        INSERT INTO compressed_records (
            record_kind, row_id, rooted_edge_id, node_digest, node_kind,
            block_length, stream_offset, byte_count, record_sha256
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            record_kind,
            row_id,
            rooted_edge_id,
            node_digest,
            node_kind,
            block_length,
            stream_offset,
            byte_count,
            record_sha256,
        ),
    )


def _persist_codec_header(
    *,
    output: sqlite3.Connection,
    compressed_handle,
    header_record: Mapping[str, object],
) -> None:
    offset, byte_count, record_sha256 = _append_framed(
        compressed_handle,
        header_record,
    )
    _insert_compressed_record(
        output,
        record_kind="codec_header",
        row_id=None,
        rooted_edge_id=None,
        node_digest=None,
        node_kind=None,
        block_length=None,
        stream_offset=offset,
        byte_count=byte_count,
        record_sha256=record_sha256,
    )
    output.commit()


def _persist_structural_barrier(
    *,
    output: sqlite3.Connection,
    structural_handle,
    compressed_handle,
    emitted_node_digests: set[str],
    store: BlockStore,
    prediction: StructuralPrediction,
    stage: str,
    frozen_digests: frozenset[str] | None,
) -> dict[str, int]:
    target_specific_counts = {
        digest: count
        for digest, count in prediction.target_node_counts.items()
        if digest not in prediction.source_node_counts
    }
    if frozen_digests is None:
        covered_references = 0
        residual_references = 0
        residual_bytes = 0
    else:
        covered_references = sum(count for digest, count in target_specific_counts.items() if digest in frozen_digests)
        residual_references = sum(
            count for digest, count in target_specific_counts.items() if digest not in frozen_digests
        )
        residual_bytes = sum(
            store.nodes[digest].byte_count for digest in target_specific_counts if digest not in frozen_digests
        )
    new_target_nodes = tuple(
        sorted(digest for digest in prediction.target_specific_digests if digest not in emitted_node_digests)
    )
    record = {
        "record_type": "structural_barrier",
        "rooted_edge_id": prediction.occurrence.rooted_edge_id,
        "n": prediction.occurrence.row.n,
        "u": prediction.occurrence.row.u,
        "stage": stage,
        "structural_digest": prediction.structural_digest,
        "structural_payload": prediction.structural_payload,
        "source_node_references": sum(prediction.source_node_counts.values()),
        "target_node_references": sum(prediction.target_node_counts.values()),
        "source_shared_references": prediction.source_shared_references,
        "target_specific_references": prediction.target_specific_references,
        "unique_target_specific_nodes": len(prediction.target_specific_digests),
        "target_cache_bytes": prediction.target_cache_bytes,
        "target_cache_reference_bytes": (prediction.target_cache_reference_bytes),
        "frozen_covered_references": covered_references,
        "residual_node_references": residual_references,
        "residual_node_bytes": residual_bytes,
        "operation_bytes": prediction.operation_bytes,
        "operation_sha256": prediction.operation_sha256,
        "root_reference_bytes": prediction.root_reference_bytes,
        "root_reference_sha256": prediction.root_reference_sha256,
        "new_stream_node_digests": new_target_nodes,
        "target_fields_read": False,
        "barrier_status": "durable_before_truth_join",
    }
    offset = structural_handle.tell()
    compressed_offset = compressed_handle.tell()
    output.execute("SAVEPOINT structural_barrier")
    try:
        all_digests = set(prediction.source_node_counts) | set(prediction.target_node_counts)
        _insert_block_nodes(output, store, all_digests)
        for digest in new_target_nodes:
            node = store.nodes[digest]
            node_offset, node_bytes, node_sha256 = _append_framed(
                compressed_handle,
                _node_codec_record(digest, node.payload),
            )
            if node_bytes != node.byte_count:
                raise ProbeInvariantError("materialized node frame disagrees with charged bytes")
            _insert_compressed_record(
                output,
                record_kind="node",
                row_id=prediction.occurrence.row.row_id,
                rooted_edge_id=prediction.occurrence.rooted_edge_id,
                node_digest=digest,
                node_kind=node.kind,
                block_length=node.summary.length,
                stream_offset=node_offset,
                byte_count=node_bytes,
                record_sha256=node_sha256,
            )
        operation_offset, operation_bytes, operation_sha256 = _append_framed(
            compressed_handle,
            prediction.operation_record,
        )
        if operation_bytes != prediction.operation_bytes or operation_sha256 != prediction.operation_sha256:
            raise ProbeInvariantError("materialized operation frame disagrees with prediction")
        _insert_compressed_record(
            output,
            record_kind="operation",
            row_id=prediction.occurrence.row.row_id,
            rooted_edge_id=prediction.occurrence.rooted_edge_id,
            node_digest=None,
            node_kind=None,
            block_length=None,
            stream_offset=operation_offset,
            byte_count=operation_bytes,
            record_sha256=operation_sha256,
        )
        reference_offset, reference_bytes, reference_sha256 = _append_framed(
            compressed_handle,
            prediction.root_reference_record,
        )
        if reference_bytes != prediction.root_reference_bytes or reference_sha256 != prediction.root_reference_sha256:
            raise ProbeInvariantError("materialized root-reference frame disagrees with prediction")
        _insert_compressed_record(
            output,
            record_kind="target_root_reference",
            row_id=prediction.occurrence.row.row_id,
            rooted_edge_id=prediction.occurrence.rooted_edge_id,
            node_digest=prediction.target_tree_digest,
            node_kind=None,
            block_length=prediction.occurrence.row.u,
            stream_offset=reference_offset,
            byte_count=reference_bytes,
            record_sha256=reference_sha256,
        )
        output.execute(
            """
            INSERT INTO structural_predictions (
                rooted_edge_id, row_id, stage, source_root_id,
                source_normalized_vertex_id, source_inverse_phase,
                edited_phase, sign, structural_digest, structural_payload,
                source_tree_digest, target_tree_digest,
                source_node_references, target_node_references,
                source_shared_references, target_specific_references,
                unique_target_specific_nodes, target_cache_bytes,
                target_cache_reference_bytes, frozen_covered_references,
                residual_node_references, residual_node_bytes,
                operation_bytes, root_reference_bytes, causal_width,
                width_to_row_ratio, source_dependence_row_global,
                barrier_status
            ) VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            """,
            (
                prediction.occurrence.rooted_edge_id,
                prediction.occurrence.row.row_id,
                stage,
                prediction.occurrence.source_root_id,
                prediction.occurrence.source_normalized_vertex_id,
                prediction.occurrence.source_inverse_phase,
                prediction.occurrence.edited_phase,
                prediction.occurrence.sign,
                prediction.structural_digest,
                canonical_json_bytes(prediction.structural_payload).decode("utf-8"),
                prediction.source_tree_digest,
                prediction.target_tree_digest,
                sum(prediction.source_node_counts.values()),
                sum(prediction.target_node_counts.values()),
                prediction.source_shared_references,
                prediction.target_specific_references,
                len(prediction.target_specific_digests),
                prediction.target_cache_bytes,
                prediction.target_cache_reference_bytes,
                covered_references,
                residual_references,
                residual_bytes,
                prediction.operation_bytes,
                prediction.root_reference_bytes,
                prediction.occurrence.row.u,
                1.0,
                1,
                "durable_before_truth_join",
            ),
        )
        for role, counts in (
            ("source", prediction.source_node_counts),
            ("target", prediction.target_node_counts),
        ):
            for digest, count in sorted(counts.items()):
                source_shared = digest in prediction.source_node_counts
                covered: int | None
                if role == "source" or frozen_digests is None:
                    covered = None
                else:
                    covered = int(digest in frozen_digests)
                output.execute(
                    """
                    INSERT INTO occurrence_nodes (
                        rooted_edge_id, node_digest, role, reference_count,
                        source_shared, frozen_covered
                    ) VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        prediction.occurrence.rooted_edge_id,
                        digest,
                        role,
                        count,
                        int(source_shared),
                        covered,
                    ),
                )
        _append_jsonl(structural_handle, record)
        output.execute("RELEASE structural_barrier")
        output.commit()
        emitted_node_digests.update(new_target_nodes)
    except Exception:
        output.execute("ROLLBACK TO structural_barrier")
        output.execute("RELEASE structural_barrier")
        output.rollback()
        _truncate(structural_handle, offset)
        _truncate(compressed_handle, compressed_offset)
        raise
    return {
        "covered_references": covered_references,
        "residual_references": residual_references,
        "residual_bytes": residual_bytes,
    }


def _persist_comparison(
    *,
    output: sqlite3.Connection,
    comparison_handle,
    failure_handle,
    raw_handle,
    compressed_handle,
    prediction: StructuralPrediction,
    comparison: Mapping[str, object],
) -> None:
    edge_id = prediction.occurrence.rooted_edge_id
    record = {
        "record_type": "truth_comparison",
        "rooted_edge_id": edge_id,
        "n": prediction.occurrence.row.n,
        "u": prediction.occurrence.row.u,
        **comparison,
        "raw_payload": None,
        "predicted_payload": None,
    }
    comparison_offset = comparison_handle.tell()
    failure_offset = failure_handle.tell()
    raw_offset = raw_handle.tell()
    compressed_offset = compressed_handle.tell()
    output.execute("SAVEPOINT truth_comparison")
    try:
        raw_record_offset, raw_bytes, raw_sha256 = _append_framed(
            raw_handle,
            _raw_codec_record(comparison["raw_payload"]),
        )
        if raw_bytes != int(comparison["raw_bytes"]) or raw_sha256 != comparison["raw_sha256"]:
            raise ProbeInvariantError("materialized raw frame disagrees with comparison accounting")
        fallback_bytes = 0
        fallback_sha256 = ""
        if not bool(comparison["exact"]):
            (
                fallback_offset,
                fallback_bytes,
                fallback_sha256,
            ) = _append_framed(
                compressed_handle,
                _fallback_codec_record(comparison["raw_payload"]),
            )
            if (
                fallback_bytes != int(comparison["prospective_fallback_bytes"])
                or fallback_sha256 != comparison["prospective_fallback_sha256"]
            ):
                raise ProbeInvariantError("materialized fallback frame disagrees with scoring")
            _insert_compressed_record(
                output,
                record_kind="truth_fallback",
                row_id=prediction.occurrence.row.row_id,
                rooted_edge_id=edge_id,
                node_digest=None,
                node_kind=None,
                block_length=None,
                stream_offset=fallback_offset,
                byte_count=fallback_bytes,
                record_sha256=fallback_sha256,
            )
        record["fallback_bytes"] = fallback_bytes
        record["fallback_sha256"] = fallback_sha256
        output.execute(
            """
            INSERT INTO truth_comparisons (
                rooted_edge_id, row_id, return_scope, structural_exact,
                return_exact, exact, checks, raw_bytes, raw_sha256,
                raw_stream_offset, fallback_bytes, fallback_sha256,
                predicted_sha256, target_root_id,
                target_normalized_vertex_id, self_loop, parallel_key,
                parallel_multiplicity, m4d_transition_id
            ) VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            """,
            (
                edge_id,
                prediction.occurrence.row.row_id,
                comparison["return_scope"],
                int(bool(comparison["structural_exact"])),
                int(bool(comparison["return_exact"])),
                int(bool(comparison["exact"])),
                canonical_json_bytes(comparison["checks"]).decode("utf-8"),
                raw_bytes,
                raw_sha256,
                raw_record_offset,
                fallback_bytes,
                fallback_sha256,
                comparison["predicted_sha256"],
                int(comparison["target_root_id"]),
                int(comparison["target_normalized_vertex_id"]),
                int(bool(comparison["self_loop"])),
                comparison["parallel_key"],
                int(comparison["parallel_multiplicity"]),
                int(comparison["m4d_transition_id"]),
            ),
        )
        output.execute(
            """
            UPDATE structural_predictions SET truth_joined = 1
            WHERE rooted_edge_id = ?
            """,
            (edge_id,),
        )
        _append_jsonl(comparison_handle, record)
        if not bool(comparison["exact"]):
            failure_kind = "structural_falsification" if not bool(comparison["structural_exact"]) else "return_mismatch"
            failure = {
                "kind": failure_kind,
                "rooted_edge_id": edge_id,
                "checks": comparison["checks"],
                "fallback_bytes": fallback_bytes,
                "fallback_sha256": fallback_sha256,
            }
            output.execute(
                """
                INSERT INTO failures (kind, rooted_edge_id, payload)
                VALUES (?, ?, ?)
                """,
                (
                    failure_kind,
                    edge_id,
                    canonical_json_bytes(failure).decode("utf-8"),
                ),
            )
            _append_jsonl(failure_handle, failure)
        output.execute("RELEASE truth_comparison")
        output.commit()
    except Exception:
        output.execute("ROLLBACK TO truth_comparison")
        output.execute("RELEASE truth_comparison")
        output.rollback()
        _truncate(comparison_handle, comparison_offset)
        _truncate(failure_handle, failure_offset)
        _truncate(raw_handle, raw_offset)
        _truncate(compressed_handle, compressed_offset)
        raise


def _freeze_dictionary(
    *,
    output: sqlite3.Connection,
    structural_handle,
    store: BlockStore,
    calibration_digests: frozenset[str],
    codec_header_record: Mapping[str, object],
    dictionary_path: Path,
) -> tuple[str, int]:
    codec_header_hash = payload_sha256(codec_header_record)
    codec_header_bytes = len(framed_json_bytes(codec_header_record))
    node_records = tuple(
        _node_codec_record(digest, store.nodes[digest].payload) for digest in sorted(calibration_digests)
    )
    node_bytes = sum(store.nodes[digest].byte_count for digest in calibration_digests)
    with dictionary_path.open("xb") as dictionary_handle:
        dictionary_handle.write(framed_json_bytes(codec_header_record))
        for node_record in node_records:
            dictionary_handle.write(framed_json_bytes(node_record))
        _flush(dictionary_handle)
    dictionary_hash = _sha256(dictionary_path)
    dictionary_bytes = dictionary_path.stat().st_size
    if dictionary_bytes != codec_header_bytes + node_bytes:
        raise ProbeInvariantError("materialized frozen dictionary disagrees with charged bytes")
    freeze_payload = {
        "record_type": "dictionary_freeze",
        "after_rows": ((5, 3), (7, 4)),
        "before_row": (8, 5),
        "codec_header_sha256": codec_header_hash,
        "node_digests": tuple(sorted(calibration_digests)),
        "dictionary_path": str(dictionary_path),
        "dictionary_codec": COMPRESSED_CODEC_VERSION,
        "membership_policy": TRUTH_POLICY["dictionary_membership"],
        "evidence_status": "hierarchical_recomputation_baseline",
    }
    record = {
        **freeze_payload,
        "dictionary_sha256": dictionary_hash,
        "codec_header_bytes": codec_header_bytes,
        "node_count": len(calibration_digests),
        "node_bytes": node_bytes,
        "dictionary_bytes": dictionary_bytes,
    }
    offset = structural_handle.tell()
    output.execute("SAVEPOINT dictionary_freeze")
    try:
        output.execute(
            """
            INSERT INTO freeze_events (
                freeze_id, after_row, before_row, dictionary_sha256,
                codec_header_sha256, codec_header_bytes, node_count, node_bytes,
                dictionary_bytes, payload
            ) VALUES (1, '7:4', '8:5', ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                dictionary_hash,
                codec_header_hash,
                codec_header_bytes,
                len(calibration_digests),
                node_bytes,
                dictionary_bytes,
                canonical_json_bytes(freeze_payload).decode("utf-8"),
            ),
        )
        _append_jsonl(structural_handle, record)
        output.execute("RELEASE dictionary_freeze")
        output.commit()
    except Exception:
        output.execute("ROLLBACK TO dictionary_freeze")
        output.execute("RELEASE dictionary_freeze")
        output.rollback()
        _truncate(structural_handle, offset)
        raise
    return dictionary_hash, dictionary_bytes


def _verify_compressed_stream(
    output: sqlite3.Connection,
    path: Path,
) -> dict[str, object]:
    materialized = _framed_stream(path)
    indexed = tuple(
        output.execute(
            """
            SELECT record_kind, stream_offset, byte_count, record_sha256
            FROM compressed_records
            ORDER BY stream_offset
            """
        )
    )
    if len(materialized) != len(indexed):
        raise ProbeInvariantError("compressed stream and record index counts diverged")
    kinds: Counter[str] = Counter()
    for (offset, byte_count, sha256, payload), record in zip(
        materialized,
        indexed,
        strict=True,
    ):
        kind = str(payload.get("record_type"))
        kinds[kind] += 1
        if (
            kind != str(record["record_kind"])
            or offset != int(record["stream_offset"])
            or byte_count != int(record["byte_count"])
            or sha256 != str(record["record_sha256"])
        ):
            raise ProbeInvariantError("compressed stream frame disagrees with its database index")
    if sum(int(record["byte_count"]) for record in indexed) != path.stat().st_size:
        raise ProbeInvariantError("compressed stream indexed bytes disagree with file size")
    return {
        "records": len(materialized),
        "bytes": path.stat().st_size,
        "sha256": _sha256(path),
        "record_kinds": dict(sorted(kinds.items())),
    }


def _verify_raw_stream(
    output: sqlite3.Connection,
    path: Path,
) -> dict[str, object]:
    materialized = _framed_stream(path)
    indexed = tuple(
        output.execute(
            """
            SELECT raw_stream_offset, raw_bytes, raw_sha256
            FROM truth_comparisons
            ORDER BY raw_stream_offset
            """
        )
    )
    if len(materialized) != len(indexed):
        raise ProbeInvariantError("raw stream and truth counts diverged")
    for (offset, byte_count, sha256, payload), record in zip(
        materialized,
        indexed,
        strict=True,
    ):
        if (
            payload.get("record_type") != "raw_target"
            or offset != int(record["raw_stream_offset"])
            or byte_count != int(record["raw_bytes"])
            or sha256 != str(record["raw_sha256"])
        ):
            raise ProbeInvariantError("raw stream frame disagrees with its database index")
    if sum(int(record["raw_bytes"]) for record in indexed) != path.stat().st_size:
        raise ProbeInvariantError("raw stream indexed bytes disagree with file size")
    return {
        "records": len(materialized),
        "bytes": path.stat().st_size,
        "sha256": _sha256(path),
    }


def _target_specific_cross_occurrence_reuse(
    output: sqlite3.Connection,
    *,
    row_ids: Sequence[int],
) -> dict[str, object]:
    placeholders = ",".join("?" for _ in row_ids)
    records = tuple(
        output.execute(
            f"""
            WITH node_uses AS (
                SELECT
                    nodes.node_digest,
                    blocks.kind,
                    blocks.length,
                    blocks.byte_count,
                    COUNT(DISTINCT nodes.rooted_edge_id) AS occurrence_uses
                FROM occurrence_nodes AS nodes
                JOIN structural_predictions AS predictions
                  USING(rooted_edge_id)
                JOIN block_nodes AS blocks
                  ON blocks.digest = nodes.node_digest
                WHERE nodes.role = 'target'
                  AND nodes.source_shared = 0
                  AND predictions.row_id IN ({placeholders})
                GROUP BY
                    nodes.node_digest,
                    blocks.kind,
                    blocks.length,
                    blocks.byte_count
            )
            SELECT
                kind,
                length,
                COUNT(*) AS unique_nodes,
                SUM(occurrence_uses) AS occurrence_uses,
                SUM(CASE WHEN occurrence_uses > 1 THEN 1 ELSE 0 END)
                    AS reused_nodes,
                SUM(occurrence_uses - 1) AS reuse_excess,
                SUM((occurrence_uses - 1) * byte_count) AS reuse_bytes
            FROM node_uses
            GROUP BY kind, length
            ORDER BY kind, length
            """,
            tuple(row_ids),
        )
    )
    by_shape = tuple(
        {
            "kind": str(record["kind"]),
            "block_length": int(record["length"]),
            "unique_nodes": int(record["unique_nodes"]),
            "cross_occurrence_uses": int(record["occurrence_uses"]),
            "cross_occurrence_reused_nodes": int(record["reused_nodes"]),
            "cross_occurrence_reuse_excess": int(record["reuse_excess"]),
            "cross_occurrence_reuse_bytes": int(record["reuse_bytes"]),
        }
        for record in records
    )
    nontrivial = tuple(record for record in by_shape if record["kind"] == "branch" and int(record["block_length"]) > 1)
    return {
        "definition": (
            "distinct target occurrences per target-specific digest; "
            "source-shared nodes and within-tree repeated references excluded"
        ),
        "by_kind_and_block_length": by_shape,
        "nontrivial_branch_length_gt_1": {
            "unique_nodes": sum(int(record["unique_nodes"]) for record in nontrivial),
            "cross_occurrence_uses": sum(int(record["cross_occurrence_uses"]) for record in nontrivial),
            "cross_occurrence_reused_nodes": sum(int(record["cross_occurrence_reused_nodes"]) for record in nontrivial),
            "cross_occurrence_reuse_excess": sum(int(record["cross_occurrence_reuse_excess"]) for record in nontrivial),
            "cross_occurrence_reuse_bytes": sum(int(record["cross_occurrence_reuse_bytes"]) for record in nontrivial),
        },
    }


def _metric_for_rows(
    output: sqlite3.Connection,
    *,
    stage_key: str,
    row_ids: Sequence[int],
    dictionary_node_count: int,
    dictionary_bytes: int,
    codec_header_bytes: int,
    dictionary_mode: str,
) -> dict[str, object]:
    if dictionary_mode not in {
        "row_local",
        "calibration",
        "frozen_replay",
    }:
        raise ValueError(f"unknown dictionary mode {dictionary_mode!r}")
    placeholders = ",".join("?" for _ in row_ids)
    params = tuple(row_ids)
    aggregate = output.execute(
        f"""
        SELECT
            COUNT(*) AS transitions,
            COALESCE(SUM(sp.source_node_references), 0) AS source_refs,
            COALESCE(SUM(sp.target_node_references), 0) AS target_refs,
            COALESCE(SUM(sp.source_shared_references), 0) AS shared_refs,
            COALESCE(SUM(sp.target_specific_references), 0) AS specific_refs,
            COALESCE(SUM(sp.target_cache_bytes), 0) AS per_use_cache_bytes,
            COALESCE(SUM(sp.target_cache_reference_bytes), 0)
                AS per_reference_cache_bytes,
            COALESCE(SUM(sp.frozen_covered_references), 0) AS covered_refs,
            COALESCE(SUM(sp.residual_node_references), 0) AS residual_refs,
            COALESCE(SUM(sp.residual_node_bytes), 0) AS residual_node_bytes,
            COALESCE(SUM(sp.operation_bytes), 0) AS operation_bytes,
            COALESCE(SUM(sp.root_reference_bytes), 0) AS root_reference_bytes,
            COALESCE(SUM(tc.raw_bytes), 0) AS raw_bytes,
            COALESCE(SUM(tc.exact), 0) AS exact_count,
            COALESCE(SUM(tc.structural_exact), 0) AS structural_exact_count,
            COALESCE(SUM(tc.return_exact), 0) AS return_exact_count,
            COALESCE(SUM(
                CASE WHEN tc.return_scope='applicable_positive_endpoints'
                     THEN 1 ELSE 0 END
            ), 0) AS positive_count,
            COALESCE(SUM(
                CASE WHEN sp.residual_node_references > 0 OR tc.exact = 0
                     THEN 1 ELSE 0 END
            ), 0) AS residual_transitions,
            COALESCE(SUM(
                tc.fallback_bytes
            ), 0) AS mismatch_residual_bytes
        FROM structural_predictions AS sp
        JOIN truth_comparisons AS tc USING(rooted_edge_id)
        WHERE sp.row_id IN ({placeholders})
        """,
        params,
    ).fetchone()
    unique_target_nodes = int(
        output.execute(
            f"""
            SELECT COUNT(DISTINCT node_digest)
            FROM occurrence_nodes AS nodes
            JOIN structural_predictions AS sp USING(rooted_edge_id)
            WHERE nodes.role='target' AND sp.row_id IN ({placeholders})
            """,
            params,
        ).fetchone()[0]
    )
    unique_specific_nodes = int(
        output.execute(
            f"""
            SELECT COUNT(DISTINCT node_digest)
            FROM occurrence_nodes AS nodes
            JOIN structural_predictions AS sp USING(rooted_edge_id)
            WHERE nodes.role='target' AND nodes.source_shared=0
              AND sp.row_id IN ({placeholders})
            """,
            params,
        ).fetchone()[0]
    )
    unique_cache_bytes = int(
        output.execute(
            f"""
            SELECT COALESCE(SUM(byte_count), 0)
            FROM block_nodes
            WHERE digest IN (
                SELECT DISTINCT node_digest
                FROM occurrence_nodes AS nodes
                JOIN structural_predictions AS sp USING(rooted_edge_id)
                WHERE nodes.role='target' AND nodes.source_shared=0
                  AND sp.row_id IN ({placeholders})
            )
            """,
            params,
        ).fetchone()[0]
    )
    stream_components = output.execute(
        f"""
        SELECT
            COALESCE(SUM(
                CASE WHEN record_kind='node' THEN byte_count ELSE 0 END
            ), 0) AS node_bytes,
            COALESCE(SUM(
                CASE WHEN record_kind='operation' THEN byte_count ELSE 0 END
            ), 0) AS operation_bytes,
            COALESCE(SUM(
                CASE WHEN record_kind='target_root_reference'
                     THEN byte_count ELSE 0 END
            ), 0) AS root_reference_bytes,
            COALESCE(SUM(
                CASE WHEN record_kind='truth_fallback'
                     THEN byte_count ELSE 0 END
            ), 0) AS fallback_bytes,
            COALESCE(SUM(byte_count), 0) AS attributed_bytes
        FROM compressed_records
        WHERE row_id IN ({placeholders})
        """,
        params,
    ).fetchone()
    failure_records = int(
        output.execute(
            f"""
            SELECT COUNT(*)
            FROM failures AS failures
            JOIN structural_predictions AS predictions
              USING(rooted_edge_id)
            WHERE predictions.row_id IN ({placeholders})
            """,
            params,
        ).fetchone()[0]
    )
    transitions = int(aggregate["transitions"])
    target_refs = int(aggregate["target_refs"])
    raw_bytes = int(aggregate["raw_bytes"])
    fallback_bytes = int(stream_components["fallback_bytes"])
    if fallback_bytes != int(aggregate["mismatch_residual_bytes"]):
        raise ProbeInvariantError("fallback stream bytes disagree with comparison accounting")
    if int(stream_components["operation_bytes"]) != int(aggregate["operation_bytes"]) or int(
        stream_components["root_reference_bytes"]
    ) != int(aggregate["root_reference_bytes"]):
        raise ProbeInvariantError("materialized operation/reference bytes disagree with predictions")
    if dictionary_mode == "frozen_replay":
        charged_dictionary_bytes = dictionary_bytes
        charged_node_bytes = int(stream_components["node_bytes"])
        dictionary_byte_scope = (
            "exact frozen calibration dictionary plus exact first-emission row-8 residual node frames"
        )
    elif dictionary_mode == "calibration":
        charged_dictionary_bytes = dictionary_bytes
        charged_node_bytes = 0
        dictionary_byte_scope = (
            "exact combined row-5/7 frozen dictionary; shared once across the combined calibration score"
        )
    else:
        charged_dictionary_bytes = codec_header_bytes + unique_cache_bytes
        charged_node_bytes = 0
        dictionary_byte_scope = (
            "hypothetical self-contained row-local dictionary; not additive with other row-local scores"
        )
    dictionary_nodes_charged = unique_specific_nodes if dictionary_mode == "row_local" else dictionary_node_count
    charged_bytes = (
        charged_dictionary_bytes
        + charged_node_bytes
        + int(stream_components["operation_bytes"])
        + int(stream_components["root_reference_bytes"])
        + fallback_bytes
    )
    residual_transitions = int(aggregate["residual_transitions"])
    reuse = _target_specific_cross_occurrence_reuse(
        output,
        row_ids=row_ids,
    )
    return {
        "stage_key": stage_key,
        "evidence_status": "hierarchical_recomputation_baseline",
        "empirical_grammar_eligible": False,
        "empirical_grammar_obstruction": (
            "the exact decoder is the generic unit-edit plus CTF-R8a "
            "recomputation; content-addressed reuse is measured but cannot "
            "be credited as a motif without an independent compression law"
        ),
        "transitions": transitions,
        "positive_return_transitions": int(aggregate["positive_count"]),
        "exact_reconstructions": int(aggregate["exact_count"]),
        "structural_exact": int(aggregate["structural_exact_count"]),
        "return_exact": int(aggregate["return_exact_count"]),
        "false_reconstructions": transitions - int(aggregate["exact_count"]),
        "failure_records": failure_records,
        "reconstruction_fraction": (int(aggregate["exact_count"]) / transitions if transitions else 0.0),
        "source_node_references": int(aggregate["source_refs"]),
        "target_node_references": target_refs,
        "source_shared_target_references": int(aggregate["shared_refs"]),
        "target_specific_references": int(aggregate["specific_refs"]),
        "unique_target_nodes": unique_target_nodes,
        "unique_target_specific_nodes": unique_specific_nodes,
        "all_target_reference_dedup_fraction_including_source_and_within_tree": (
            1.0 - unique_target_nodes / target_refs if target_refs else 0.0
        ),
        "target_specific_cross_occurrence_reuse": reuse,
        "per_use_target_cache_bytes": int(aggregate["per_use_cache_bytes"]),
        "per_reference_target_cache_bytes": int(aggregate["per_reference_cache_bytes"]),
        "unique_target_cache_bytes": unique_cache_bytes,
        "dictionary_nodes_charged": dictionary_nodes_charged,
        "frozen_calibration_dictionary_nodes": dictionary_node_count,
        "dictionary_to_transition_ratio": (dictionary_nodes_charged / transitions if transitions else 0.0),
        "frozen_covered_references": int(aggregate["covered_refs"]),
        "residual_node_references": int(aggregate["residual_refs"]),
        "residual_transitions": residual_transitions,
        "residual_fraction": (residual_transitions / transitions if transitions else 0.0),
        "codec_header_bytes": codec_header_bytes,
        "dictionary_bytes": charged_dictionary_bytes,
        "dictionary_byte_scope": dictionary_byte_scope,
        "row_local_dictionary_bytes": (codec_header_bytes + unique_cache_bytes),
        "operation_bytes": int(stream_components["operation_bytes"]),
        "root_reference_bytes": int(stream_components["root_reference_bytes"]),
        "residual_node_bytes": charged_node_bytes,
        "fallback_bytes": fallback_bytes,
        "full_stream_attributed_bytes": int(stream_components["attributed_bytes"]),
        "raw_bytes": raw_bytes,
        "total_charged_bytes": charged_bytes,
        "compression_ratio": charged_bytes / raw_bytes if raw_bytes else None,
        "free_integer_parameters": 3,
        "parameter_names": (
            "source_inverse_phase",
            "edited_phase",
            "sign",
        ),
        "causal_width": "u",
        "width_to_row_ratio": 1.0,
        "source_dependence_row_global": True,
        "static_decoder_time": "O(u)",
        "shared_root_query_time": "O(log u)",
        "explicit_top_output_time": "Omega(u)",
        "source_context_excluded_from_both_baselines": True,
        "row_context_excluded_from_both_baselines": True,
        "target_specific_cache_charged": True,
        "exact_codec_materialized": True,
        "root_reference_codec": "framed-json-sha256-hex-v1",
    }


def _persist_metrics(
    output: sqlite3.Connection,
    *,
    rows_by_id: Mapping[int, RowContext],
    dictionary_node_count: int,
    dictionary_bytes: int,
    codec_header_bytes: int,
) -> dict[str, object]:
    by_key = {row.key: row.row_id for row in rows_by_id.values()}
    metrics: dict[str, object] = {
        "rows": [],
    }
    for key in DEFAULT_ROWS:
        metric = _metric_for_rows(
            output,
            stage_key=f"row-{key[0]}-{key[1]}",
            row_ids=(by_key[key],),
            dictionary_node_count=dictionary_node_count,
            dictionary_bytes=dictionary_bytes,
            codec_header_bytes=codec_header_bytes,
            dictionary_mode=("frozen_replay" if key == REPLAY_ROW else "row_local"),
        )
        output.execute(
            "INSERT INTO stage_metrics (stage_key, payload) VALUES (?, ?)",
            (
                metric["stage_key"],
                canonical_json_bytes(metric).decode("utf-8"),
            ),
        )
        metrics["rows"].append(metric)
    calibration_metric = _metric_for_rows(
        output,
        stage_key="calibration-5-3__7-4",
        row_ids=tuple(by_key[key] for key in sorted(CALIBRATION_ROWS)),
        dictionary_node_count=dictionary_node_count,
        dictionary_bytes=dictionary_bytes,
        codec_header_bytes=codec_header_bytes,
        dictionary_mode="calibration",
    )
    output.execute(
        "INSERT INTO stage_metrics (stage_key, payload) VALUES (?, ?)",
        (
            calibration_metric["stage_key"],
            canonical_json_bytes(calibration_metric).decode("utf-8"),
        ),
    )
    metrics["calibration"] = calibration_metric
    metrics["frozen_replay"] = next(row for row in metrics["rows"] if row["stage_key"] == "row-8-5")
    output.commit()
    return metrics


def _summary_markdown(metadata: Mapping[str, object]) -> str:
    metrics = metadata["metrics"]
    rows = (
        *metrics["rows"],
        metrics["calibration"],
    )
    table_rows = "\n".join(
        "| "
        + " | ".join(
            (
                f"{row['stage_key']}",
                str(row["transitions"]),
                str(row["positive_return_transitions"]),
                str(row["exact_reconstructions"]),
                str(row["false_reconstructions"]),
                str(row["failure_records"]),
                str(row["dictionary_bytes"]),
                str(row["operation_bytes"]),
                str(row["root_reference_bytes"]),
                str(row["residual_node_bytes"]),
                str(row["fallback_bytes"]),
                str(row["raw_bytes"]),
                (f"{row['compression_ratio']:.6f}" if row["compression_ratio"] is not None else "N/A"),
            )
        )
        + " |"
        for row in rows
    )
    reuse_rows = "\n".join(
        "| "
        + " | ".join(
            (
                metric["stage_key"],
                str(metric["target_specific_cross_occurrence_reuse"]["nontrivial_branch_length_gt_1"]["unique_nodes"]),
                str(
                    metric["target_specific_cross_occurrence_reuse"]["nontrivial_branch_length_gt_1"][
                        "cross_occurrence_reused_nodes"
                    ]
                ),
                str(
                    metric["target_specific_cross_occurrence_reuse"]["nontrivial_branch_length_gt_1"][
                        "cross_occurrence_reuse_excess"
                    ]
                ),
                str(
                    metric["target_specific_cross_occurrence_reuse"]["nontrivial_branch_length_gt_1"][
                        "cross_occurrence_reuse_bytes"
                    ]
                ),
            )
        )
        + " |"
        for metric in (
            metrics["calibration"],
            metrics["frozen_replay"],
        )
    )
    return f"""# CTF Rooted Edit Block Replay

Status: `{metadata["status"]}`

This run measures the proved source-only prefix-extrema decoder as a
hierarchical recomputation baseline. It is not flat-motif or empirical-grammar
evidence. Rows $(5,3)$ and $(7,4)$ calibrate the content-addressed node
dictionary; its hash is frozen before the retrospective row-$(8,5)$ replay.
Calibration membership is source-only and is never conditioned on target or
return truth. A structural mismatch is a fatal preregistered decoder
falsification; a return-only mismatch is scored with an exact raw fallback.

| stage | n | pos | exact | false | fail | dict | op | ref | residual | fallback | raw | ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
{table_rows}

## Frozen dictionary

- SHA-256: `{metadata["dictionary_sha256"]}`
- bytes: `{metadata["dictionary_bytes"]}`
- nodes: `{metadata["dictionary_node_count"]}`
- path: `{metadata["dictionary_path"]}`
- codec-header SHA-256: `{metadata["codec_header_sha256"]}`

Row-local dictionary byte totals are hypothetical self-contained scores and
are not additive across rows. The combined calibration score shares one exact
row-5/7 dictionary. The row-8 score charges that frozen dictionary once, then
charges exact first-emission residual node frames.

## Target-specific cross-occurrence reuse

These counts use distinct occurrences per digest. Source-shared nodes and
within-tree repeated references are excluded.

| stage | nontrivial branch nodes | reused nodes | reuse excess | reused bytes |
|---|---:|---:|---:|---:|
{reuse_rows}

## Exact byte streams

Source and row context are excluded identically from raw and compressed
baselines. Every operation, hexadecimal target-root reference, first-emission
node payload, and mismatch fallback is an exact framed JSON record. Causal
width is the whole row even when the dynamic root query is logarithmic.

- compressed stream: `{metadata["compressed_stream_path"]}`
- compressed bytes: `{metadata["compressed_stream_bytes"]}`
- compressed SHA-256: `{metadata["compressed_stream_sha256"]}`
- raw stream: `{metadata["raw_stream_path"]}`
- raw bytes: `{metadata["raw_stream_bytes"]}`
- raw SHA-256: `{metadata["raw_stream_sha256"]}`

## Inputs and dependency lock

- M4c database: `{metadata["input_m4c_database_path"]}`
- M4c database SHA-256: `{metadata["m4c_database_sha256"]}`
- M4c metadata: `{metadata["input_m4c_metadata_path"]}`
- M4c metadata SHA-256: `{metadata["m4c_metadata_sha256"]}`
- M4d database: `{metadata["input_m4d_database_path"]}`
- M4d database SHA-256: `{metadata["m4d_database_sha256"]}`
- M4d metadata: `{metadata["input_m4d_metadata_path"]}`
- M4d metadata SHA-256: `{metadata["m4d_metadata_sha256"]}`
- dependency-manifest SHA-256: `{metadata["dependency_manifest_sha256"]}`

## Durable artifacts

- database: `{metadata["database_path"]}`
- structural barriers: `{metadata["structural_jsonl_path"]}`
- comparisons: `{metadata["comparison_jsonl_path"]}`
- failures: `{metadata["failure_jsonl_path"]}`
- raw byte stream: `{metadata["raw_stream_path"]}`
- frozen dictionary: `{metadata["dictionary_path"]}`
- compressed byte stream: `{metadata["compressed_stream_path"]}`
- metadata/checkpoint: `{metadata["metadata_path"]}`
- SQLite checkpoint table: `{metadata["database_path"]}#checkpoints`
- run log: `{metadata["log_path"]}`

## Reproduction and monitoring

- executable: `{metadata["executable_command"]}`
- detached launch: `{metadata["screen_launch_command"]}`
- session status: `{metadata["screen_status_command"]}`
- log tail: `{metadata["log_tail_command"]}`

The M4c and M4d inputs were opened immutable/read-only and are bound by the
hashes above. Both inputs and the final output passed SQLite `quick_check`;
the exact rooted occurrence sets matched one-to-one with counts
6/29/58 (93 total).
"""


def run_probe(  # noqa: C901
    *,
    input_m4c_database: Path,
    input_m4c_metadata: Path,
    input_m4d_database: Path,
    input_m4d_metadata: Path,
    rows: Rows,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
) -> dict[str, object]:
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint and progress intervals must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    database_path = output_prefix.with_name(output_prefix.name + "_blocks.sqlite")
    structural_path = output_prefix.with_name(output_prefix.name + "_structural.jsonl")
    comparison_path = output_prefix.with_name(output_prefix.name + "_comparisons.jsonl")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    compressed_path = output_prefix.with_name(output_prefix.name + "_compressed.bin")
    raw_path = output_prefix.with_name(output_prefix.name + "_raw.bin")
    dictionary_path = output_prefix.with_name(output_prefix.name + "_dictionary.bin")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    output_paths = (
        database_path,
        structural_path,
        comparison_path,
        failure_path,
        compressed_path,
        raw_path,
        dictionary_path,
        metadata_path,
        summary_path,
    )
    for path in output_paths:
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    dependency_manifest = _dependency_manifest()
    codec_header_record: dict[str, object] = {
        "record_type": "codec_header",
        "codec": CODEC_SPEC,
        "opcode": OPCODE_SPEC,
        "dependency_manifest_sha256": dependency_manifest["manifest_sha256"],
        "truth_policy": TRUTH_POLICY,
    }
    codec_header_bytes = len(framed_json_bytes(codec_header_record))
    codec_header_sha256 = payload_sha256(codec_header_record)

    (
        m4c,
        m4d,
        m4c_metadata,
        m4d_metadata,
        input_hashes,
    ) = _load_inputs(
        m4c_database_path=input_m4c_database,
        m4c_metadata_path=input_m4c_metadata,
        m4d_database_path=input_m4d_database,
        m4d_metadata_path=input_m4d_metadata,
        rows=rows,
    )
    rows_by_id = _load_rows(m4c, rows)
    rows_in_order = sorted(rows_by_id.values(), key=lambda row: rows.index(row.key))

    command_arguments = (
        "--input-m4c-database",
        str(input_m4c_database),
        "--input-m4c-metadata",
        str(input_m4c_metadata),
        "--input-m4d-database",
        str(input_m4d_database),
        "--input-m4d-metadata",
        str(input_m4d_metadata),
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
    executable_command = " ".join(shlex.quote(value) for value in ("uv", "run", "python", __file__, *command_arguments))
    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "started_unix": started,
        "rows": rows,
        "calibration_rows": tuple(sorted(CALIBRATION_ROWS)),
        "replay_row": REPLAY_ROW,
        "database_path": str(database_path),
        "structural_jsonl_path": str(structural_path),
        "comparison_jsonl_path": str(comparison_path),
        "failure_jsonl_path": str(failure_path),
        "compressed_stream_path": str(compressed_path),
        "raw_stream_path": str(raw_path),
        "dictionary_path": str(dictionary_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "input_m4c_database_path": str(input_m4c_database),
        "input_m4c_metadata_path": str(input_m4c_metadata),
        "input_m4d_database_path": str(input_m4d_database),
        "input_m4d_metadata_path": str(input_m4d_metadata),
        **input_hashes,
        "input_m4c_schema": m4c_metadata["schema_version"],
        "input_m4d_schema": m4d_metadata["schema_version"],
        "opcode_sha256": payload_sha256(OPCODE_SPEC),
        "opcode_bytes": len(framed_json_bytes(OPCODE_SPEC)),
        "codec_spec": CODEC_SPEC,
        "codec_header_sha256": codec_header_sha256,
        "codec_header_bytes": codec_header_bytes,
        "dependency_manifest": dependency_manifest,
        "dependency_manifest_sha256": dependency_manifest["manifest_sha256"],
        "truth_policy": TRUTH_POLICY,
        "decoder_version": DECODER_VERSION,
        "encoding": ENCODING_NAME,
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "session_name": session_name,
        "log_path": str(log_path),
        "executable_command": executable_command,
        "screen_launch_command": (
            f"screen -dmS {shlex.quote(session_name)} /bin/zsh -lc "
            + shlex.quote(f"{executable_command} > {log_path} 2>&1")
        ),
        "screen_status_command": f"screen -ls {shlex.quote(session_name)}",
        "log_tail_command": f"tail -n 40 {shlex.quote(str(log_path))}",
        "evidence_status": "hierarchical_recomputation_baseline",
    }
    _write_json_atomic(metadata_path, metadata)

    output = sqlite3.connect(database_path)
    output.row_factory = sqlite3.Row
    output.execute("PRAGMA journal_mode=WAL")
    output.execute("PRAGMA synchronous=FULL")
    _initialize_output(output)
    for row in rows_in_order:
        output.execute(
            """
            INSERT INTO rows (
                row_id, n, u, z, denominator, increments, weights, stage
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                row.row_id,
                row.n,
                row.u,
                row.z,
                row.denominator,
                _json_vector(row.increments),
                _json_vector(row.weights),
                "calibration" if row.key in CALIBRATION_ROWS else "frozen_replay",
            ),
        )
    output.commit()

    structural_handle = structural_path.open("x", encoding="utf-8")
    comparison_handle = comparison_path.open("x", encoding="utf-8")
    failure_handle = failure_path.open("x", encoding="utf-8")
    compressed_handle = compressed_path.open("xb")
    raw_handle = raw_path.open("xb")
    store = BlockStore()
    emitted_node_digests: set[str] = set()
    calibration_digests: set[str] = set()
    frozen_digests: frozenset[str] | None = None
    dictionary_hash: str | None = None
    dictionary_bytes = 0
    requested_signal: int | None = None
    previous_handlers: dict[int, object] = {}
    operations_since_checkpoint = 0
    last_progress = started
    resources_closed = False

    def remember_signal(signum: int, _frame: object) -> None:
        nonlocal requested_signal
        if requested_signal is None:
            requested_signal = signum

    def raise_if_signal_requested() -> None:
        if requested_signal is not None:
            raise ProbeSignalInterruption(requested_signal)

    def counts() -> dict[str, int]:
        return {
            "structural": int(output.execute("SELECT COUNT(*) FROM structural_predictions").fetchone()[0]),
            "comparisons": int(output.execute("SELECT COUNT(*) FROM truth_comparisons").fetchone()[0]),
            "failures": int(output.execute("SELECT COUNT(*) FROM failures").fetchone()[0]),
            "compressed": int(output.execute("SELECT COUNT(*) FROM compressed_records").fetchone()[0]),
            "pending": int(
                output.execute(
                    """
                    SELECT COUNT(*) FROM structural_predictions
                    WHERE truth_joined = 0
                    """
                ).fetchone()[0]
            ),
        }

    def checkpoint(
        *,
        label: str,
        status: str = "running",
        force_print: bool = False,
    ) -> None:
        nonlocal operations_since_checkpoint, last_progress
        _flush(structural_handle)
        _flush(comparison_handle)
        _flush(failure_handle)
        _flush(compressed_handle)
        _flush(raw_handle)
        current = counts()
        output.execute(
            """
            INSERT INTO checkpoints (
                checkpoint_id, status, label, structural_records,
                comparison_records, failure_records, pending_truth_records,
                frozen_dictionary_sha256, elapsed_seconds
            ) VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(checkpoint_id) DO UPDATE SET
                status=excluded.status,
                label=excluded.label,
                structural_records=excluded.structural_records,
                comparison_records=excluded.comparison_records,
                failure_records=excluded.failure_records,
                pending_truth_records=excluded.pending_truth_records,
                frozen_dictionary_sha256=excluded.frozen_dictionary_sha256,
                elapsed_seconds=excluded.elapsed_seconds
            """,
            (
                status,
                label,
                current["structural"],
                current["comparisons"],
                current["failures"],
                current["pending"],
                dictionary_hash,
                time.time() - started,
            ),
        )
        output.commit()
        metadata.update(
            {
                "status": status,
                "checkpoint_label": label,
                "structural_records": current["structural"],
                "comparison_records": current["comparisons"],
                "failure_records": current["failures"],
                "pending_truth_records": current["pending"],
                "compressed_stream_records_so_far": current["compressed"],
                "compressed_stream_bytes_so_far": compressed_handle.tell(),
                "raw_stream_records_so_far": current["comparisons"],
                "raw_stream_bytes_so_far": raw_handle.tell(),
                "dictionary_sha256": dictionary_hash,
                "elapsed_seconds": time.time() - started,
            }
        )
        _write_json_atomic(metadata_path, metadata)
        now = time.time()
        if force_print or now - last_progress >= progress_seconds:
            print(
                f"[heartbeat] stage={label} structural={current['structural']} "
                f"comparisons={current['comparisons']} "
                f"pending={current['pending']} failures={current['failures']} "
                f"elapsed={now - started:.1f}s",
                flush=True,
            )
            last_progress = now
        operations_since_checkpoint = 0

    def maybe_checkpoint(label: str) -> None:
        if operations_since_checkpoint >= checkpoint_every or time.time() - last_progress >= progress_seconds:
            checkpoint(label=label)

    def close_resources() -> None:
        nonlocal resources_closed
        if resources_closed:
            return
        for handle in (
            structural_handle,
            comparison_handle,
            failure_handle,
            compressed_handle,
            raw_handle,
        ):
            if not handle.closed:
                handle.close()
        for connection in (output, m4c, m4d):
            try:
                connection.close()
            except sqlite3.Error:
                pass
        resources_closed = True

    for handled_signal in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        previous_handlers[handled_signal] = signal.getsignal(handled_signal)
        signal.signal(handled_signal, remember_signal)

    try:
        _persist_codec_header(
            output=output,
            compressed_handle=compressed_handle,
            header_record=codec_header_record,
        )
        checkpoint(label="start", force_print=True)
        for row in rows_in_order:
            if row.key == REPLAY_ROW:
                if frozen_digests is not None:
                    raise ProbeInvariantError("dictionary was frozen twice")
                frozen_digests = frozenset(calibration_digests)
                dictionary_hash, dictionary_bytes = _freeze_dictionary(
                    output=output,
                    structural_handle=structural_handle,
                    store=store,
                    calibration_digests=frozen_digests,
                    codec_header_record=codec_header_record,
                    dictionary_path=dictionary_path,
                )
                checkpoint(label="dictionary-frozen-before-8-5", force_print=True)
            stage = "calibration" if row.key in CALIBRATION_ROWS else "frozen_replay"
            occurrences = _source_occurrences(m4c, row)
            if len(occurrences) != EXPECTED_ROOTED_COUNTS[row.key]:
                raise ProbeInvariantError(
                    f"row {row.key} has {len(occurrences)} rooted edges; expected {EXPECTED_ROOTED_COUNTS[row.key]}"
                )
            for occurrence in occurrences:
                raise_if_signal_requested()
                prediction = decode_structural(occurrence, store)
                _persist_structural_barrier(
                    output=output,
                    structural_handle=structural_handle,
                    compressed_handle=compressed_handle,
                    emitted_node_digests=emitted_node_digests,
                    store=store,
                    prediction=prediction,
                    stage=stage,
                    frozen_digests=frozen_digests,
                )
                if stage == "calibration":
                    calibration_digests.update(prediction.target_specific_digests)
                _after_structural_barrier()
                raise_if_signal_requested()
                comparison = compare_after_barrier(
                    m4c=m4c,
                    m4d=m4d,
                    prediction=prediction,
                )
                _persist_comparison(
                    output=output,
                    comparison_handle=comparison_handle,
                    failure_handle=failure_handle,
                    raw_handle=raw_handle,
                    compressed_handle=compressed_handle,
                    prediction=prediction,
                    comparison=comparison,
                )
                if not bool(comparison["structural_exact"]):
                    raise ProbeInvariantError(
                        "fatal preregistered structural decoder falsification "
                        f"at rooted edge {occurrence.rooted_edge_id}"
                    )
                operations_since_checkpoint += 1
                maybe_checkpoint(f"row-{row.n}-{row.u}")
            checkpoint(label=f"row-{row.n}-{row.u}", force_print=True)

        if frozen_digests is None or dictionary_hash is None:
            raise ProbeInvariantError("row-8 replay began without a frozen dictionary")
        metrics = _persist_metrics(
            output,
            rows_by_id=rows_by_id,
            dictionary_node_count=len(frozen_digests),
            dictionary_bytes=dictionary_bytes,
            codec_header_bytes=codec_header_bytes,
        )
        checkpoint(
            label="finalizing",
            status="finalizing",
            force_print=True,
        )
        freeze_records = int(output.execute("SELECT COUNT(*) FROM freeze_events").fetchone()[0])
        database_counts = counts()
        final_counts = {
            "structural_prediction_records": _jsonl_count(structural_path) - freeze_records,
            "structural_stream_records": _jsonl_count(structural_path),
            "comparison_records": _jsonl_count(comparison_path),
            "failure_records": _jsonl_count(failure_path),
        }
        if (
            final_counts["structural_prediction_records"] != database_counts["structural"]
            or final_counts["structural_stream_records"] != database_counts["structural"] + freeze_records
            or final_counts["comparison_records"] != database_counts["comparisons"]
            or final_counts["failure_records"] != database_counts["failures"]
        ):
            raise ProbeInvariantError("JSONL streams and database counts diverged")
        if (
            database_counts["structural"] != EXPECTED_ROOTED_TOTAL
            or database_counts["comparisons"] != EXPECTED_ROOTED_TOTAL
            or database_counts["pending"] != 0
            or freeze_records != 1
        ):
            raise ProbeInvariantError("final rooted occurrence/checkpoint counts are incomplete")
        compressed_audit = _verify_compressed_stream(
            output,
            compressed_path,
        )
        raw_audit = _verify_raw_stream(output, raw_path)
        false_reconstructions = int(
            output.execute("SELECT COUNT(*) FROM truth_comparisons WHERE exact = 0").fetchone()[0]
        )
        compressed_kinds = compressed_audit["record_kinds"]
        if (
            compressed_kinds.get("codec_header") != 1
            or compressed_kinds.get("operation") != EXPECTED_ROOTED_TOTAL
            or compressed_kinds.get("target_root_reference") != EXPECTED_ROOTED_TOTAL
            or compressed_kinds.get("truth_fallback", 0) != false_reconstructions
        ):
            raise ProbeInvariantError("compressed stream codec record counts disagree")
        if raw_audit["records"] != EXPECTED_ROOTED_TOTAL:
            raise ProbeInvariantError("raw stream does not contain one frame per rooted occurrence")
        dictionary_frames = _framed_stream(dictionary_path)
        if (
            len(dictionary_frames) != 1 + len(frozen_digests)
            or canonical_json_bytes(dictionary_frames[0][3]) != canonical_json_bytes(codec_header_record)
            or tuple(str(frame[3].get("digest")) for frame in dictionary_frames[1:]) != tuple(sorted(frozen_digests))
            or any(frame[3].get("record_type") != "node" for frame in dictionary_frames[1:])
            or _sha256(dictionary_path) != dictionary_hash
            or dictionary_path.stat().st_size != dictionary_bytes
        ):
            raise ProbeInvariantError("frozen dictionary stream failed exact reconciliation")
        _require_quick_check(output, label="output")
        wal = output.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
        if int(wal[0]) != 0:
            raise ProbeInvariantError("output WAL checkpoint remained busy during finalization")
        metadata["sqlite_wal_checkpoint"] = {
            "busy": int(wal[0]),
            "log_frames": int(wal[1]),
            "checkpointed_frames": int(wal[2]),
        }
        metadata.update(
            {
                "status": "finalizing",
                "structural_records": final_counts["structural_prediction_records"],
                **final_counts,
                "dictionary_sha256": dictionary_hash,
                "dictionary_bytes": dictionary_bytes,
                "dictionary_node_count": len(frozen_digests),
                "metrics": metrics,
                "compressed_stream_records": compressed_audit["records"],
                "compressed_stream_bytes": compressed_audit["bytes"],
                "compressed_stream_sha256": compressed_audit["sha256"],
                "compressed_stream_record_kinds": compressed_audit["record_kinds"],
                "raw_stream_records": raw_audit["records"],
                "raw_stream_bytes": raw_audit["bytes"],
                "raw_stream_sha256": raw_audit["sha256"],
                "output_sqlite_quick_check": "ok",
                "elapsed_seconds": time.time() - started,
            }
        )
        _write_json_atomic(metadata_path, metadata)
        close_resources()

        published_metadata = {
            **metadata,
            "status": "complete",
            "checkpoint_label": "finalized",
            "database_sha256": _sha256(database_path),
            "structural_jsonl_sha256": _sha256(structural_path),
            "comparison_jsonl_sha256": _sha256(comparison_path),
            "failure_jsonl_sha256": _sha256(failure_path),
            "runtime_warning": (time.time() - started > RUNTIME_WARNING_SECONDS),
            "elapsed_seconds": time.time() - started,
        }
        _write_text_atomic(
            summary_path,
            _summary_markdown(published_metadata),
        )
        published_metadata["summary_sha256"] = _sha256(summary_path)
        output_bytes = sum(
            path.stat().st_size
            for path in (
                database_path,
                structural_path,
                comparison_path,
                failure_path,
                compressed_path,
                raw_path,
                dictionary_path,
                summary_path,
            )
        )
        published_metadata.update(
            {
                "output_bytes": output_bytes,
                "output_warning": output_bytes > OUTPUT_WARNING_BYTES,
                "output_bytes_scope": {
                    "included": tuple(
                        str(path)
                        for path in (
                            database_path,
                            structural_path,
                            comparison_path,
                            failure_path,
                            compressed_path,
                            raw_path,
                            dictionary_path,
                            summary_path,
                        )
                    ),
                    "excluded": ("metadata", "log", "sqlite_wal", "sqlite_shm"),
                },
            }
        )
        _write_json_atomic(metadata_path, published_metadata)
        return published_metadata
    except BaseException as error:
        try:
            if resources_closed:
                metadata.update(
                    {
                        "status": "failed_finalization",
                        "checkpoint_label": "failed-finalization",
                        "error_type": type(error).__name__,
                        "error_message": str(error),
                        "elapsed_seconds": time.time() - started,
                    }
                )
                _write_json_atomic(metadata_path, metadata)
            else:
                status = "interrupted" if isinstance(error, ProbeSignalInterruption) else "failed"
                checkpoint(
                    label=status,
                    status=status,
                    force_print=True,
                )
        finally:
            close_resources()
        raise
    finally:
        for handled_signal, previous in previous_handlers.items():
            signal.signal(handled_signal, previous)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-m4c-database",
        type=Path,
        required=True,
    )
    parser.add_argument(
        "--input-m4c-metadata",
        type=Path,
        required=True,
    )
    parser.add_argument(
        "--input-m4d-database",
        type=Path,
        required=True,
    )
    parser.add_argument(
        "--input-m4d-metadata",
        type=Path,
        required=True,
    )
    parser.add_argument(
        "--rows",
        type=parse_rows,
        default=DEFAULT_ROWS,
    )
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=25)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    run_probe(
        input_m4c_database=args.input_m4c_database,
        input_m4c_metadata=args.input_m4c_metadata,
        input_m4d_database=args.input_m4d_database,
        input_m4d_metadata=args.input_m4d_metadata,
        rows=args.rows,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
    )


if __name__ == "__main__":
    main()
