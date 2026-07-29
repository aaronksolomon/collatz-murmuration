#!/usr/bin/env python3
"""Analyze completed CTF-M3 pair records without expanding certified cycles."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path

ROW_FIELDS = (
    "domain",
    "n",
    "u",
    "pair_records",
    "unique_symmetric_exchanges",
    "support_inclusion_minimal_exchanges",
    "minimum_cardinality_exchanges",
    "minimum_support_cardinality",
    "realized_conformally_indecomposable",
    "realized_conformally_decomposable",
    "ambient_conformally_indecomposable",
    "ambient_conformally_decomposable",
    "unique_structural_signatures",
    "height_direction_histogram",
    "source_support_histogram",
    "source_span_histogram",
    "profile_l1_histogram",
    "response_sign_histogram",
    "response_l1_histogram",
    "response_linf_histogram",
    "cap_tree_edit_histogram",
    "return_boundary_edit_histogram",
    "refinement_interval_count_histogram",
    "nonzero_interval_change_histogram",
    "modular_period_histogram",
    "cycle_entry_scale_histogram",
    "common_tail_scale_histogram",
    "one_interval_cases",
    "one_interval_divisibility_failures",
    "rational_closure_applicable_endpoints",
    "rational_closure_failures",
    "rational_contraction_failures",
    "holonomy_failures",
    "extrema",
)

EXCHANGE_FIELDS = (
    "n",
    "u",
    "exchange_id",
    "representative_pair_id",
    "pair_occurrences",
    "delta_v",
    "delta_y",
    "source_support",
    "support_size",
    "support_span",
    "response_l1",
    "response_linf",
    "support_inclusion_minimal",
    "minimum_cardinality",
    "realized_conformally_indecomposable",
    "realized_decomposition_left",
    "realized_decomposition_right",
    "ambient_conformally_indecomposable",
    "ambient_decomposition_left",
    "ambient_decomposition_right",
    "representative_signature_id",
)

SIGNATURE_FIELDS = (
    "domain",
    "n",
    "u",
    "signature_id",
    "pair_records",
    "representative_pair_id",
    "signature",
)


@dataclass(frozen=True)
class PairFact:
    """Lean exact fields retained from one completed M3 pair row."""

    domain: str
    n: int
    u: int
    pair_id: int
    delta_v: tuple[int, ...]
    delta_y: tuple[int, ...]
    support: tuple[int, ...]
    support_size: int
    support_span: int
    profile_l1: int
    response_l1: int
    response_linf: int
    signature_id: str


@dataclass
class ExchangeClass:
    """One neutral exchange modulo simultaneous sign."""

    n: int
    u: int
    delta_v: tuple[int, ...]
    delta_y: tuple[int, ...]
    representative_pair_id: int
    support: tuple[int, ...]
    support_span: int
    response_l1: int
    response_linf: int
    representative_signature_id: str
    occurrences: int = 0
    support_minimal: bool = False
    minimum_cardinality: bool = False
    realized_witness: tuple[tuple[int, ...], tuple[int, ...]] | None = None
    ambient_witness: tuple[tuple[int, ...], tuple[int, ...]] | None = None


@dataclass
class RowAccumulator:
    """Streaming factual distributions for one row and input domain."""

    pair_records: int = 0
    counters: dict[str, Counter[object]] = field(
        default_factory=lambda: defaultdict(Counter)
    )
    one_interval_cases: int = 0
    one_interval_failures: int = 0
    rational_closure_applicable: int = 0
    rational_closure_failures: int = 0
    contraction_failures: int = 0
    holonomy_failures: int = 0
    signature_ids: set[str] = field(default_factory=set)


class ConformalIndex:
    """Orthant-indexed exact lookup for realized conformal decompositions."""

    def __init__(self, vectors: set[tuple[int, ...]]) -> None:
        if not vectors:
            raise ValueError("conformal index requires nonzero realized vectors")
        dimension = len(next(iter(vectors)))
        if any(len(vector) != dimension or not any(vector) for vector in vectors):
            raise ValueError("realized vectors have inconsistent dimension or contain zero")
        signed = vectors | {tuple(-value for value in vector) for vector in vectors}
        self.vectors = tuple(
            sorted(signed, key=lambda vector: (sum(abs(value) for value in vector), vector))
        )
        self.lookup = set(self.vectors)
        all_ids = set(range(len(self.vectors)))
        self.nonnegative: list[set[int]] = []
        self.nonpositive: list[set[int]] = []
        self.zero: list[set[int]] = []
        for phase in range(dimension):
            self.nonnegative.append(
                {index for index in all_ids if self.vectors[index][phase] >= 0}
            )
            self.nonpositive.append(
                {index for index in all_ids if self.vectors[index][phase] <= 0}
            )
            self.zero.append(
                {index for index in all_ids if self.vectors[index][phase] == 0}
            )

    def decomposition(
        self,
        target: tuple[int, ...],
    ) -> tuple[tuple[int, ...], tuple[int, ...]] | None:
        """Return the least exact realized conformal witness, if one exists."""
        allowed: list[set[int]] = []
        for phase, value in enumerate(target):
            if value > 0:
                allowed.append(self.nonnegative[phase])
            elif value < 0:
                allowed.append(self.nonpositive[phase])
            else:
                allowed.append(self.zero[phase])
        candidates = set(min(allowed, key=len))
        for posting in sorted(allowed, key=len):
            candidates.intersection_update(posting)
            if not candidates:
                return None
        half_norm = sum(abs(value) for value in target) // 2
        for index in sorted(
            candidates,
            key=lambda item: (
                sum(abs(value) for value in self.vectors[item]),
                self.vectors[item],
            ),
        ):
            left = self.vectors[index]
            if left == target or sum(abs(value) for value in left) > half_norm:
                continue
            if any(abs(value) > abs(bound) for value, bound in zip(left, target, strict=True)):
                continue
            right = tuple(
                bound - value for value, bound in zip(left, target, strict=True)
            )
            if any(right) and right in self.lookup:
                return left, right
        return None


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _write_json_atomic(path: Path, value: object) -> None:
    _write_text_atomic(path, json.dumps(value, indent=2, sort_keys=True) + "\n")


def _write_csv_atomic(
    path: Path,
    fields: Sequence[str],
    rows: Iterable[dict[str, object]],
) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _parse_vector(value: str) -> tuple[int, ...]:
    result = tuple(int(item) for item in json.loads(value))
    if not result:
        raise ValueError("exchange vector must be nonempty")
    return result


def cyclic_support_span(support: Sequence[int], *, period: int) -> int:
    """Return the shortest cyclic phase interval containing a support."""
    points = tuple(sorted(set(int(point) for point in support)))
    if period < 1 or any(point < 0 or point >= period for point in points):
        raise ValueError("support lies outside its cyclic period")
    if not points:
        return 0
    gaps = tuple(
        (points[(index + 1) % len(points)] - point - 1) % period
        for index, point in enumerate(points)
    )
    return period - max(gaps)


def _truth(value: str) -> bool | None:
    lowered = value.strip().lower()
    if lowered in {"1", "true"}:
        return True
    if lowered in {"0", "false"}:
        return False
    if "not_applicable" in lowered:
        return None
    raise ValueError(f"unrecognized exact predicate value {value!r}")


def canonical_exchange(
    delta_v: tuple[int, ...],
    delta_y: tuple[int, ...],
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Orient one neutral exchange by the first nonzero response coordinate."""
    if len(delta_v) != len(delta_y) or not any(delta_y):
        raise ValueError("neutral exchange vectors are incompatible or zero")
    first = next(value for value in delta_y if value)
    sign = 1 if first > 0 else -1
    return (
        tuple(sign * value for value in delta_v),
        tuple(sign * value for value in delta_y),
    )


def support_minimality(
    masks: set[int],
    *,
    dimension: int,
) -> dict[int, bool]:
    """Classify support inclusion by a subset-zeta transform."""
    if dimension < 1:
        raise ValueError("support dimension must be positive")
    size = 1 << dimension
    presence = [0] * size
    for mask in masks:
        if mask <= 0 or mask >= size:
            raise ValueError("support mask lies outside the row")
        presence[mask] = 1
    subset_counts = presence.copy()
    for bit in range(dimension):
        step = 1 << bit
        for mask in range(size):
            if mask & step:
                subset_counts[mask] += subset_counts[mask ^ step]
    return {
        mask: subset_counts[mask] == presence[mask]
        for mask in masks
    }


def ambient_decomposition(
    vector: tuple[int, ...],
) -> tuple[tuple[int, ...], tuple[int, ...]] | None:
    """Return the canonical ambient-lattice conformal split, when possible."""
    if not any(vector):
        raise ValueError("ambient classification excludes zero")
    if sum(abs(value) for value in vector) == 1:
        return None
    phase = next(index for index, value in enumerate(vector) if value)
    unit = [0] * len(vector)
    unit[phase] = 1 if vector[phase] > 0 else -1
    left = tuple(unit)
    right = tuple(value - split for value, split in zip(vector, left, strict=True))
    if not any(right):
        raise ArithmeticError("ambient decomposition unexpectedly produced zero")
    return left, right


def _exchange_output(exchange: ExchangeClass) -> dict[str, object]:
    exchange_id = hashlib.sha256(
        f"{exchange.n}:{exchange.u}:{_json(exchange.delta_y)}".encode()
    ).hexdigest()[:20]
    realized_left, realized_right = exchange.realized_witness or ((), ())
    ambient_left, ambient_right = exchange.ambient_witness or ((), ())
    return {
        "n": exchange.n,
        "u": exchange.u,
        "exchange_id": exchange_id,
        "representative_pair_id": exchange.representative_pair_id,
        "pair_occurrences": exchange.occurrences,
        "delta_v": _json(exchange.delta_v),
        "delta_y": _json(exchange.delta_y),
        "source_support": _json(exchange.support),
        "support_size": len(exchange.support),
        "support_span": exchange.support_span,
        "response_l1": exchange.response_l1,
        "response_linf": exchange.response_linf,
        "support_inclusion_minimal": int(exchange.support_minimal),
        "minimum_cardinality": int(exchange.minimum_cardinality),
        "realized_conformally_indecomposable": int(
            exchange.realized_witness is None
        ),
        "realized_decomposition_left": _json(realized_left),
        "realized_decomposition_right": _json(realized_right),
        "ambient_conformally_indecomposable": int(
            exchange.ambient_witness is None
        ),
        "ambient_decomposition_left": _json(ambient_left),
        "ambient_decomposition_right": _json(ambient_right),
        "representative_signature_id": exchange.representative_signature_id,
    }


def _signature(raw: dict[str, str], delta_y: tuple[int, ...]) -> tuple[str, dict[str, object]]:
    intervals = json.loads(raw["common_refinement_intervals"])
    history = json.loads(raw["signed_digit_debt_history"])
    signature: dict[str, object] = {
        "source_support": json.loads(raw["source_support"]),
        "delta_height": int(raw["delta_height"]),
        "height_direction": raw["height_direction"],
        "profile_l1": int(raw["profile_l1"]),
        "cap_tree_edit_count": int(raw["cap_tree_symmetric_difference"]),
        "return_boundary_edit_count": int(raw["return_boundary_edit_count"]),
        "refinement_lengths": [int(interval["length"]) for interval in intervals],
        "nonzero_interval_signs": [
            (int(interval["delta_theta"]) > 0) - (int(interval["delta_theta"]) < 0)
            for interval in intervals
        ],
        "response_sign_pattern": "".join(
            "+" if value > 0 else "-" if value < 0 else "0" for value in delta_y
        ),
        "signed_history_length": len(history["records"]),
        "common_tail_scale": int(history["common_tail_scale"]),
        "delta_debt_support_shape": [
            sum(value != 0 for value in record["delta_debt"])
            for record in history["records"]
        ],
        "delta_bit_support_shape": [
            sum(value != 0 for value in record["delta_bits"])
            for record in history["records"]
        ],
    }
    encoded = _json(signature)
    return hashlib.sha256(encoded.encode()).hexdigest()[:20], signature


def _record_fact(
    raw: dict[str, str],
    accumulator: RowAccumulator,
) -> tuple[PairFact, dict[str, object]]:
    delta_v = _parse_vector(raw["delta_v"])
    delta_y = _parse_vector(raw["delta_y"])
    delta_l = _parse_vector(raw["delta_l"])
    if len(delta_v) != len(delta_y) or not any(delta_v) or not any(delta_y):
        raise ValueError("M3 pair contains zero or dimension-mismatched differences")
    if len(delta_l) != len(delta_v):
        raise ValueError("M3 profile difference has incompatible dimension")
    support = tuple(int(value) for value in json.loads(raw["source_support"]))
    actual_support = tuple(index for index, value in enumerate(delta_v) if value)
    if support != actual_support or int(raw["source_support_size"]) != len(support):
        raise ArithmeticError("stored source support does not reconstruct delta_v")
    support_span = cyclic_support_span(support, period=int(raw["u"]))
    profile_l1 = sum(abs(value) for value in delta_l)
    response_l1 = sum(abs(value) for value in delta_y)
    response_linf = max(abs(value) for value in delta_y)
    response_sign = "".join(
        "+" if value > 0 else "-" if value < 0 else "0" for value in delta_y
    )
    stored_scalars = (
        int(raw["source_support_span"]) == support_span,
        int(raw["profile_l1"]) == profile_l1,
        int(raw["response_l1"]) == response_l1,
        int(raw["response_linf"]) == response_linf,
        raw["response_sign_pattern"] == response_sign,
    )
    if not all(stored_scalars):
        raise ArithmeticError("stored M3 scalar anatomy failed independent reconstruction")
    first_modular = json.loads(raw["endpoint1_modular_certificate"])
    second_modular = json.loads(raw["endpoint2_modular_certificate"])
    history = json.loads(raw["signed_digit_debt_history"])
    intervals = json.loads(raw["common_refinement_intervals"])
    signature_id, signature = _signature(raw, delta_y)

    accumulator.pair_records += 1
    accumulator.signature_ids.add(signature_id)
    counter_values = {
        "height_direction": raw["height_direction"],
        "source_support": len(support),
        "source_span": support_span,
        "profile_l1": profile_l1,
        "response_sign": response_sign,
        "response_l1": response_l1,
        "response_linf": response_linf,
        "cap_tree_edit": int(raw["cap_tree_symmetric_difference"]),
        "return_boundary_edit": int(raw["return_boundary_edit_count"]),
        "refinement_interval_count": len(intervals),
        "nonzero_interval_change": int(raw["nonzero_interval_changes"]),
        "modular_period": int(first_modular["cycle_period"]),
        "cycle_entry_scale": max(
            int(first_modular["cycle_entry_scale"]),
            int(second_modular["cycle_entry_scale"]),
        ),
        "common_tail_scale": int(history["common_tail_scale"]),
    }
    if int(first_modular["cycle_period"]) != int(second_modular["cycle_period"]):
        raise ArithmeticError("same-class endpoints have unequal certified modular periods")
    for name, value in counter_values.items():
        accumulator.counters[name][value] += 1
    if int(raw["nonzero_interval_changes"]) == 1:
        accumulator.one_interval_cases += 1
        accumulator.one_interval_failures += int(_truth(raw["one_interval_divisibility"]) is not True)
    for field_name in (
        "endpoint1_rational_divided_closure_valid",
        "endpoint2_rational_divided_closure_valid",
    ):
        closure = _truth(raw[field_name])
        if closure is not None:
            accumulator.rational_closure_applicable += 1
            accumulator.rational_closure_failures += int(not closure)
    accumulator.contraction_failures += int(
        _truth(raw["rational_contraction_valid"]) is not True
    )
    accumulator.holonomy_failures += int(
        _truth(raw["full_lap_holonomy_valid"]) is not True
    )
    return (
        PairFact(
            domain=raw["domain"],
            n=int(raw["n"]),
            u=int(raw["u"]),
            pair_id=int(raw["pair_id"]),
            delta_v=delta_v,
            delta_y=delta_y,
            support=support,
            support_size=len(support),
            support_span=support_span,
            profile_l1=profile_l1,
            response_l1=response_l1,
            response_linf=response_linf,
            signature_id=signature_id,
        ),
        signature,
    )


def _counter_json(counter: Counter[object]) -> str:
    return _json({str(key): value for key, value in sorted(counter.items(), key=lambda item: str(item[0]))})


def _extrema(accumulator: RowAccumulator) -> str:
    result: dict[str, dict[str, int] | None] = {}
    for name in (
        "source_support",
        "source_span",
        "profile_l1",
        "response_l1",
        "response_linf",
        "cap_tree_edit",
        "return_boundary_edit",
        "refinement_interval_count",
        "nonzero_interval_change",
        "modular_period",
        "cycle_entry_scale",
        "common_tail_scale",
    ):
        values = accumulator.counters[name]
        result[name] = (
            {"minimum": int(min(values)), "maximum": int(max(values))}
            if values
            else None
        )
    return _json(result)


def _summary(metadata: dict[str, object]) -> str:
    row_name = Path(str(metadata["row_path"])).name
    exchange_name = Path(str(metadata["exchange_path"])).name
    signature_name = Path(str(metadata["signature_path"])).name
    signature_json_name = Path(str(metadata["signature_json_path"])).name
    metadata_name = Path(str(metadata["metadata_path"])).name
    return f"""# CTF-M3 Pair Analysis

Date: 2026-07-28
Status: {metadata["status"]}

- positive pair records: `{metadata["positive_pair_records"]}`
- control records: `{metadata["control_records"]}`
- unique symmetric positive exchanges: `{metadata["unique_symmetric_exchanges"]}`
- support-inclusion-minimal exchanges: `{metadata["support_inclusion_minimal_exchanges"]}`
- minimum-cardinality exchanges: `{metadata["minimum_cardinality_exchanges"]}`
- realized conformally indecomposable exchanges: `{metadata["realized_conformally_indecomposable"]}`
- ambient-lattice conformally indecomposable exchanges: `{metadata["ambient_conformally_indecomposable"]}`
- validation failures: `{metadata["validation_failures"]}`
- row aggregates: [`{row_name}`]({row_name})
- exchange classifications: [`{exchange_name}`]({exchange_name})
- structural-signature aggregates: [`{signature_name}`]({signature_name})
- structural-signature JSON: [`{signature_json_name}`]({signature_json_name})
- metadata: [`{metadata_name}`]({metadata_name})
- command: `{metadata["command"]}`

Every support-minimality and conformal count above is a count of unique
sign-quotiented exchanges, not raw pair records. The exchange table
deduplicates simultaneous sign, so each row represents
the symmetric pair `{{Delta y,-Delta y}}` and its uniquely corresponding
source pair. Support-inclusion minimality is exact in the realized positive
M3 pair set on each indexed row. Realized conformal decompositions use only
the signed realized response set; ambient decompositions use all of
`Z^u`. Every decomposable classification carries an explicit exact witness.

Structural signatures are factual row-local aggregate keys built from source
support, height, cap and return edits, response signs, refinement lengths,
and signed-history shape. They are not a frozen motif dictionary or grammar.
Controls contribute separate distributions and are excluded from the
positive realized neutral set.

The modular-period and cycle-entry histograms are pair-level: the common
same-class period is counted once, and cycle entry is the maximum of the two
endpoint certificate entry scales.
"""


def analyze(  # noqa: C901, PLR0915
    *,
    pair_path: Path,
    control_path: Path,
    probe_metadata_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    command: str,
) -> dict[str, object]:
    """Analyze one completed M3 pair census."""
    if checkpoint_every < 1 or not 0 < progress_seconds <= 3:
        raise ValueError("checkpoint_every must be positive and progress_seconds must lie in (0,3]")
    probe_metadata = json.loads(probe_metadata_path.read_text(encoding="utf-8"))
    if probe_metadata.get("status") != "complete":
        raise ValueError("M3 probe metadata is not complete")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    exchange_path = output_prefix.with_name(output_prefix.name + "_minimal_exchanges.csv")
    signature_path = output_prefix.with_name(output_prefix.name + "_signatures.csv")
    signature_json_path = output_prefix.with_name(output_prefix.name + "_signatures.json")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (
        row_path,
        exchange_path,
        signature_path,
        signature_json_path,
        metadata_path,
        summary_path,
    ):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "stage": "streaming pair records",
        "pair_path": str(pair_path),
        "pair_sha256": _sha256(pair_path),
        "control_path": str(control_path),
        "control_sha256": _sha256(control_path),
        "probe_metadata_path": str(probe_metadata_path),
        "probe_metadata_sha256": _sha256(probe_metadata_path),
        "positive_pair_records": 0,
        "control_records": 0,
        "unique_symmetric_exchanges": 0,
        "support_inclusion_minimal_exchanges": 0,
        "minimum_cardinality_exchanges": 0,
        "realized_conformally_indecomposable": 0,
        "ambient_conformally_indecomposable": 0,
        "validation_failures": 0,
        "row_path": str(row_path),
        "exchange_path": str(exchange_path),
        "signature_path": str(signature_path),
        "signature_json_path": str(signature_json_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "command": command,
        "started_unix": started,
    }
    accumulators: dict[tuple[str, int, int], RowAccumulator] = defaultdict(RowAccumulator)
    facts: list[PairFact] = []
    signature_counts: dict[tuple[str, int, int, str], dict[str, object]] = {}
    classifications: dict[tuple[str, int, int], dict[str, object]] = {}
    classified_exchange_rows: list[dict[str, object]] = []

    def row_output() -> list[dict[str, object]]:
        rows: list[dict[str, object]] = []
        for (domain, n, u), accumulator in sorted(accumulators.items()):
            row = {
                    "domain": domain,
                    "n": n,
                    "u": u,
                    "pair_records": accumulator.pair_records,
                    "unique_symmetric_exchanges": 0,
                    "support_inclusion_minimal_exchanges": 0,
                    "minimum_cardinality_exchanges": 0,
                    "minimum_support_cardinality": "",
                    "realized_conformally_indecomposable": 0,
                    "realized_conformally_decomposable": 0,
                    "ambient_conformally_indecomposable": 0,
                    "ambient_conformally_decomposable": 0,
                    "unique_structural_signatures": len(accumulator.signature_ids),
                    "height_direction_histogram": _counter_json(accumulator.counters["height_direction"]),
                    "source_support_histogram": _counter_json(accumulator.counters["source_support"]),
                    "source_span_histogram": _counter_json(accumulator.counters["source_span"]),
                    "profile_l1_histogram": _counter_json(accumulator.counters["profile_l1"]),
                    "response_sign_histogram": _counter_json(accumulator.counters["response_sign"]),
                    "response_l1_histogram": _counter_json(accumulator.counters["response_l1"]),
                    "response_linf_histogram": _counter_json(accumulator.counters["response_linf"]),
                    "cap_tree_edit_histogram": _counter_json(accumulator.counters["cap_tree_edit"]),
                    "return_boundary_edit_histogram": _counter_json(accumulator.counters["return_boundary_edit"]),
                    "refinement_interval_count_histogram": _counter_json(
                        accumulator.counters["refinement_interval_count"]
                    ),
                    "nonzero_interval_change_histogram": _counter_json(
                        accumulator.counters["nonzero_interval_change"]
                    ),
                    "modular_period_histogram": _counter_json(accumulator.counters["modular_period"]),
                    "cycle_entry_scale_histogram": _counter_json(
                        accumulator.counters["cycle_entry_scale"]
                    ),
                    "common_tail_scale_histogram": _counter_json(
                        accumulator.counters["common_tail_scale"]
                    ),
                    "one_interval_cases": accumulator.one_interval_cases,
                    "one_interval_divisibility_failures": accumulator.one_interval_failures,
                    "rational_closure_applicable_endpoints": accumulator.rational_closure_applicable,
                    "rational_closure_failures": accumulator.rational_closure_failures,
                    "rational_contraction_failures": accumulator.contraction_failures,
                    "holonomy_failures": accumulator.holonomy_failures,
                    "extrema": _extrema(accumulator),
                }
            row.update(classifications.get((domain, n, u), {}))
            rows.append(row)
        return rows

    def signature_output() -> tuple[list[dict[str, object]], list[dict[str, object]]]:
        csv_rows: list[dict[str, object]] = []
        json_rows: list[dict[str, object]] = []
        for (domain, n, u, signature_id), aggregate in sorted(signature_counts.items()):
            raw = {
                "domain": domain,
                "n": n,
                "u": u,
                "signature_id": signature_id,
                **aggregate,
            }
            json_rows.append(raw)
            csv_rows.append({**raw, "signature": _json(aggregate["signature"])})
        return csv_rows, json_rows

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        signature_csv, signature_json = signature_output()
        _write_csv_atomic(row_path, ROW_FIELDS, row_output())
        _write_csv_atomic(exchange_path, EXCHANGE_FIELDS, classified_exchange_rows)
        _write_csv_atomic(signature_path, SIGNATURE_FIELDS, signature_csv)
        _write_json_atomic(signature_json_path, signature_json)
        _write_json_atomic(metadata_path, metadata)
        _write_text_atomic(summary_path, _summary(metadata))

    checkpoint()
    last_progress = time.time()
    for path, expected_domain, metadata_key in (
        (pair_path, "positive", "positive_pair_records"),
        (control_path, "height_zero_control", "control_records"),
    ):
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            for raw in reader:
                if raw["domain"] != expected_domain:
                    raise ValueError(f"{path} contains an unexpected pair domain")
                key = raw["domain"], int(raw["n"]), int(raw["u"])
                fact, signature = _record_fact(raw, accumulators[key])
                if expected_domain == "positive":
                    facts.append(fact)
                metadata[metadata_key] = int(metadata[metadata_key]) + 1
                signature_key = (*key, fact.signature_id)
                aggregate = signature_counts.setdefault(
                    signature_key,
                    {
                        "pair_records": 0,
                        "representative_pair_id": fact.pair_id,
                        "signature": signature,
                    },
                )
                aggregate["pair_records"] = int(aggregate["pair_records"]) + 1
                total = int(metadata["positive_pair_records"]) + int(metadata["control_records"])
                now = time.time()
                if total % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                    checkpoint()
                    print(
                        f"[m3-analyze] positive={metadata['positive_pair_records']} "
                        f"controls={metadata['control_records']} elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_progress = now
    if int(metadata["positive_pair_records"]) != int(probe_metadata["written_positive_pairs"]):
        raise ArithmeticError("positive pair count disagrees with completed M3 metadata")
    if int(metadata["control_records"]) != int(probe_metadata["control_incidences"]):
        raise ArithmeticError("control count disagrees with completed M3 metadata")

    metadata["stage"] = "rowwise minimality and conformal classification"
    exchanges: dict[tuple[int, int, tuple[int, ...]], ExchangeClass] = {}
    for fact in facts:
        delta_v, delta_y = canonical_exchange(fact.delta_v, fact.delta_y)
        key = fact.n, fact.u, delta_y
        if key not in exchanges:
            exchanges[key] = ExchangeClass(
                n=fact.n,
                u=fact.u,
                delta_v=delta_v,
                delta_y=delta_y,
                representative_pair_id=fact.pair_id,
                support=tuple(index for index, value in enumerate(delta_v) if value),
                support_span=fact.support_span,
                response_l1=sum(abs(value) for value in delta_y),
                response_linf=max(abs(value) for value in delta_y),
                representative_signature_id=fact.signature_id,
            )
        elif exchanges[key].delta_v != delta_v:
            raise ArithmeticError("one response exchange maps to two source differences")
        exchanges[key].occurrences += 1

    by_row: dict[tuple[int, int], list[ExchangeClass]] = defaultdict(list)
    for exchange in exchanges.values():
        by_row[(exchange.n, exchange.u)].append(exchange)
    for (n, u), row_exchanges in sorted(by_row.items()):
        masks = {
            sum(1 << phase for phase in exchange.support)
            for exchange in row_exchanges
        }
        minimal = support_minimality(masks, dimension=u)
        minimum_cardinality = min(mask.bit_count() for mask in masks)
        response_set = {exchange.delta_y for exchange in row_exchanges}
        conformal = ConformalIndex(response_set)
        for exchange_index, exchange in enumerate(row_exchanges, start=1):
            mask = sum(1 << phase for phase in exchange.support)
            exchange.support_minimal = minimal[mask]
            exchange.minimum_cardinality = len(exchange.support) == minimum_cardinality
            exchange.realized_witness = conformal.decomposition(exchange.delta_y)
            exchange.ambient_witness = ambient_decomposition(exchange.delta_y)
            now = time.time()
            if now - last_progress >= progress_seconds:
                print(
                    f"[m3-conformal] row={n}:{u} processed={exchange_index}/"
                    f"{len(row_exchanges)} elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now
        accumulator = accumulators[("positive", n, u)]
        classification = {
                "unique_symmetric_exchanges": len(row_exchanges),
                "support_inclusion_minimal_exchanges": sum(
                    exchange.support_minimal for exchange in row_exchanges
                ),
                "minimum_cardinality_exchanges": sum(
                    exchange.minimum_cardinality for exchange in row_exchanges
                ),
                "minimum_support_cardinality": minimum_cardinality,
                "realized_conformally_indecomposable": sum(
                    exchange.realized_witness is None for exchange in row_exchanges
                ),
                "realized_conformally_decomposable": sum(
                    exchange.realized_witness is not None for exchange in row_exchanges
                ),
                "ambient_conformally_indecomposable": sum(
                    exchange.ambient_witness is None for exchange in row_exchanges
                ),
                "ambient_conformally_decomposable": sum(
                    exchange.ambient_witness is not None for exchange in row_exchanges
                ),
                "unique_structural_signatures": len(accumulator.signature_ids),
            }
        classifications[("positive", n, u)] = classification
        classified_exchange_rows.extend(
            _exchange_output(exchange)
            for exchange in sorted(row_exchanges, key=lambda item: item.delta_y)
        )
        metadata["classified_rows"] = int(metadata.get("classified_rows", 0)) + 1
        metadata["classified_exchanges"] = len(classified_exchange_rows)
        checkpoint()
        print(
            f"[m3-classify] row={n}:{u} unique={len(row_exchanges)} "
            f"support_minimal={classification['support_inclusion_minimal_exchanges']} "
            f"elapsed={time.time() - started:.1f}s",
            flush=True,
        )

    final_rows = row_output()

    exchange_rows = sorted(
        classified_exchange_rows,
        key=lambda row: (int(row["n"]), int(row["u"]), str(row["delta_y"])),
    )

    metadata.update(
        {
            "unique_symmetric_exchanges": len(exchange_rows),
            "support_inclusion_minimal_exchanges": sum(
                int(row["support_inclusion_minimal"]) for row in exchange_rows
            ),
            "minimum_cardinality_exchanges": sum(
                int(row["minimum_cardinality"]) for row in exchange_rows
            ),
            "realized_conformally_indecomposable": sum(
                int(row["realized_conformally_indecomposable"]) for row in exchange_rows
            ),
            "ambient_conformally_indecomposable": sum(
                int(row["ambient_conformally_indecomposable"]) for row in exchange_rows
            ),
        }
    )
    metadata["validation_failures"] = sum(
        accumulator.one_interval_failures
        + accumulator.rational_closure_failures
        + accumulator.contraction_failures
        + accumulator.holonomy_failures
        for accumulator in accumulators.values()
    )
    metadata["status"] = "complete"
    metadata["stage"] = "complete"
    metadata["elapsed_seconds"] = time.time() - started
    signature_csv, signature_json = signature_output()
    _write_csv_atomic(row_path, ROW_FIELDS, final_rows)
    _write_csv_atomic(exchange_path, EXCHANGE_FIELDS, exchange_rows)
    _write_csv_atomic(signature_path, SIGNATURE_FIELDS, signature_csv)
    _write_json_atomic(signature_json_path, signature_json)
    _write_json_atomic(metadata_path, metadata)
    _write_text_atomic(summary_path, _summary(metadata))
    print(
        f"[complete] pairs={metadata['positive_pair_records']} "
        f"unique={metadata['unique_symmetric_exchanges']} "
        f"failures={metadata['validation_failures']} elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=Path, required=True)
    parser.add_argument("--controls", type=Path, required=True)
    parser.add_argument("--probe-metadata", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=1_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    analyze(
        pair_path=args.pairs,
        control_path=args.controls,
        probe_metadata_path=args.probe_metadata,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
