"""Audit residual exact-H2 words after certified local cleanup."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import row_min_odd_cap
from collatz.cycles import (
    ab_block_pattern,
    boundary_run_pairs,
    min_boundary_indices,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)
from tools.probe_scale_cap_ab_h2_ladder_dominance import _is_adjacent_covered
from tools.probe_scale_cap_ab_local_optimizer import iter_unique_local_candidates
from tools.probe_scale_cap_ab_witness_audit import ab_distance
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context

DEFAULT_ROWS: tuple[tuple[int, int], ...] = (
    (12, 7),
    (16, 10),
    (20, 12),
    (23, 14),
    (27, 17),
)


@dataclass(frozen=True)
class ClassifiedRecord:
    """A scored exact-H2 word with its cleanup classification."""

    word: tuple[int, ...]
    record: ScaleCapRecord
    kind: str
    witness: tuple[int, ...] | None


@dataclass
class ScoringContext:
    """Cached row context for ``score_word``."""

    row: tuple[int, int]
    ab_weight: float
    ab_prefixes: tuple[float, ...]
    row_cap_bits: float
    gap_bits: tuple[float, ...]
    profile_cap_cache: dict[tuple[int, ...], float]
    record_cache: dict[int, ScaleCapRecord]

    def score(self, word: tuple[int, ...]) -> ScaleCapRecord:
        word_int = parity_vector_to_int(word)
        cached = self.record_cache.get(word_int)
        if cached is not None:
            return cached
        record = score_word(
            word,
            row=self.row,
            ab_weight=self.ab_weight,
            ab_prefixes=self.ab_prefixes,
            row_cap_bits=self.row_cap_bits,
            gap_bits=self.gap_bits,
            profile_cap_cache=self.profile_cap_cache,
        )
        self.record_cache[word_int] = record
        return record


@dataclass(frozen=True)
class ClassStats:
    """Aggregate statistics for one cleanup class in one row."""

    count: int
    max_floor_ratio: float | None
    best_lead_times_n: float | None
    best_word: tuple[int, ...] | None
    best_witness: tuple[int, ...] | None
    best_run_pairs: tuple[tuple[int, int], ...] | None


@dataclass(frozen=True)
class RowAudit:
    """Separated-defect audit for one row."""

    n: int
    u: int
    ab_word: tuple[int, ...]
    ab_record: ScaleCapRecord
    by_kind: dict[str, ClassStats]


def _rotate(word: Sequence[int], shift: int) -> tuple[int, ...]:
    n = len(word)
    shift %= n
    return tuple(word[shift:]) + tuple(word[:shift])


def _canonical_rotation(word: Sequence[int]) -> tuple[int, ...]:
    w = tuple(word)
    return min(_rotate(w, shift) for shift in range(len(w)))


def _replace_two_bits(
    word: Sequence[int],
    first_index: int,
    first_value: int,
    second_index: int,
    second_value: int,
) -> tuple[int, ...]:
    out = list(word)
    out[first_index % len(out)] = first_value
    out[second_index % len(out)] = second_value
    return tuple(out)


def _run_starts(word: Sequence[int]) -> Iterable[tuple[int, int, int]]:
    """Yield cyclic ``(start, ones, zeros)`` runs, canonicalized by start."""

    w = tuple(word)
    for start in min_boundary_indices(w):
        ones = 0
        while ones < len(w) and w[(start + ones) % len(w)] == 1:
            ones += 1
        zeros = 0
        while ones + zeros < len(w) and w[(start + ones + zeros) % len(w)] == 0:
            zeros += 1
        yield start, ones, zeros


def _is_ab_endpoint(word: Sequence[int]) -> bool:
    try:
        ab_block_pattern(tuple(word))
    except ValueError:
        return False
    return True


def _is_ab_or_exact_h2(candidate: Sequence[int], ab_word: Sequence[int]) -> bool:
    """Return whether a comparator lands in the A/B endpoint ladder."""

    return ab_distance(tuple(candidate), tuple(ab_word)).hamming in {0, 2}


def _local_cleanup_witness(
    word: Sequence[int],
    ab_word: Sequence[int],
    *,
    source_record: ScaleCapRecord,
    context: ScoringContext,
) -> tuple[int, ...] | None:
    """Return a certified local comparator if one improves the H2 score.

    The comparator shapes are exactly the ones whose affine gains are certified
    in ``probe_scale_cap_ab_h2_affine_cleanup``.  This function is only an audit:
    it requires the generated comparator to land either on the A/B necklace or
    in the exact-H2 endpoint ladder, and to improve the measured global score.
    """

    w = tuple(word)
    seen: set[tuple[int, ...]] = set()

    for start, ones, zeros in _run_starts(w):
        candidates: list[tuple[int, ...]] = []

        # Mixed-block split: (r,s) -> (r-1,1),(1,s-1).
        if ones >= 2 and zeros >= 2:
            candidates.append(_replace_two_bits(w, start + ones - 1, 0, start + ones, 1))

        # Singleton-tail transfer: (r,s) -> (r-1,s-1),(1,1).
        if ones >= 3 and zeros >= 2:
            candidates.append(
                _replace_two_bits(
                    w,
                    start + ones - 1,
                    0,
                    start + ones + zeros - 2,
                    1,
                )
            )

        # B-first mixed split: (r,s),(1,1) -> (r-1,s),(2,1).
        if ones >= 2 and zeros >= 1:
            follow_one = (start + ones + zeros) % len(w)
            follow_zero = (start + ones + zeros + 1) % len(w)
            if w[follow_one] == 1 and w[follow_zero] == 0:
                candidates.append(_replace_two_bits(w, start + ones - 1, 0, follow_zero, 1))

        for candidate in candidates:
            canonical = _canonical_rotation(candidate)
            if canonical in seen:
                continue
            seen.add(canonical)
            if not _is_ab_or_exact_h2(candidate, ab_word):
                continue
            candidate_record = context.score(candidate)
            if candidate_record.candidate_min_bits > source_record.candidate_min_bits:
                return tuple(candidate)

    return None


def classify_record(
    word: tuple[int, ...],
    record: ScaleCapRecord,
    ab_word: Sequence[int],
    *,
    context: ScoringContext,
) -> ClassifiedRecord:
    """Classify one exact-H2 record against the A/B row word."""

    if _is_adjacent_covered(word, tuple(ab_word)):
        return ClassifiedRecord(
            word=word,
            record=record,
            kind="adjacent-covered",
            witness=None,
        )

    if _is_ab_endpoint(word):
        return ClassifiedRecord(
            word=word,
            record=record,
            kind="ab-endpoint",
            witness=None,
        )

    witness = _local_cleanup_witness(
        word,
        ab_word,
        source_record=record,
        context=context,
    )
    if witness is not None:
        return ClassifiedRecord(
            word=word,
            record=record,
            kind="local-corridor",
            witness=witness,
        )

    return ClassifiedRecord(word=word, record=record, kind="residual-defect", witness=None)


def _class_stats(
    records: Sequence[ClassifiedRecord],
    *,
    ab_record: ScaleCapRecord,
    n: int,
) -> ClassStats:
    if not records:
        return ClassStats(
            count=0,
            max_floor_ratio=None,
            best_lead_times_n=None,
            best_word=None,
            best_witness=None,
            best_run_pairs=None,
        )

    best_floor = max(records, key=lambda item: item.record.floor_ratio)
    best_score = max(records, key=lambda item: item.record.candidate_min_bits)
    lead_times_n = (ab_record.candidate_min_bits - best_score.record.candidate_min_bits) * n
    return ClassStats(
        count=len(records),
        max_floor_ratio=best_floor.record.floor_ratio,
        best_lead_times_n=lead_times_n,
        best_word=best_score.word,
        best_witness=best_score.witness,
        best_run_pairs=boundary_run_pairs(best_score.word),
    )


def audit_row(
    n: int,
    u: int,
    *,
    max_swaps: int = 1,
    max_weighted_cost: float = 10.0,
    gap_bits: tuple[float, ...] = (8.0,),
) -> RowAudit:
    """Audit exact-H2 local candidates around the A/B word for one row."""

    ab_word = uniform_ab_parity_vector(n, u)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    context = ScoringContext(
        row=(n, u),
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=log2(row_min_odd_cap(n, u)),
        gap_bits=gap_bits,
        profile_cap_cache={},
        record_cache={},
    )
    ab_record = context.score(ab_word)

    classified: dict[str, list[ClassifiedRecord]] = {
        "adjacent-covered": [],
        "ab-endpoint": [],
        "local-corridor": [],
        "residual-defect": [],
    }
    for candidate in iter_unique_local_candidates(
        (n, u),
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
    ):
        if ab_distance(candidate.word, ab_word).hamming != 2:
            continue
        word = tuple(candidate.word)
        record = context.score(word)
        item = classify_record(word, record, ab_word, context=context)
        classified[item.kind].append(item)

    by_kind = {
        kind: _class_stats(items, ab_record=ab_record, n=n) for kind, items in classified.items()
    }
    return RowAudit(n=n, u=u, ab_word=ab_word, ab_record=ab_record, by_kind=by_kind)


def audit_rows(
    rows: Iterable[tuple[int, int]] = DEFAULT_ROWS,
    *,
    max_swaps: int = 1,
    max_weighted_cost: float = 10.0,
    gap_bits: tuple[float, ...] = (8.0,),
) -> list[RowAudit]:
    return [
        audit_row(
            n,
            u,
            max_swaps=max_swaps,
            max_weighted_cost=max_weighted_cost,
            gap_bits=gap_bits,
        )
        for n, u in rows
    ]


def _fmt(value: float | None, *, digits: int = 6) -> str:
    if value is None:
        return "-"
    return f"{value:.{digits}f}"


def render_markdown(audits: Sequence[RowAudit]) -> str:
    lines = [
        "# Scale-Cap A/B H2 Residual-Defect Audit",
        "",
        "This audit classifies exact-H2 local candidates around the A/B row word.",
        "",
        "- `adjacent-covered`: has a proof-adjacent AB alignment.",
        "- `ab-endpoint`: already in the A/B block class.",
        "- `local-corridor`: has a measured improving comparator of one",
        "  certified affine-cleanup shape, landing on AB or exact H2.",
        "- `residual-defect`: no such local comparator was found. These are the",
        "  remaining candidates for a profile-score exclusion lemma.",
        "",
        "The `lead*n` column is",
        "`n * (M(AB) - max_class M)`, so positive values mean the whole class is",
        "below the A/B row word by that scaled score margin.",
        "",
        "| row | class | count | max floor | lead*n | best run pairs |",
        "| --- | --- | ---: | ---: | ---: | --- |",
    ]
    for audit in audits:
        for kind in (
            "adjacent-covered",
            "ab-endpoint",
            "local-corridor",
            "residual-defect",
        ):
            stats = audit.by_kind[kind]
            lines.append(
                "| "
                f"({audit.n},{audit.u}) | {kind} | {stats.count} | "
                f"{_fmt(stats.max_floor_ratio)} | {_fmt(stats.best_lead_times_n)} | "
                f"`{stats.best_run_pairs}` |"
            )
    return "\n".join(lines) + "\n"


def _parse_row(text: str) -> tuple[int, int]:
    try:
        n_text, u_text = text.split(",", maxsplit=1)
        return int(n_text), int(u_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form n,u") from exc


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--row",
        action="append",
        type=_parse_row,
        help="Row to audit, as n,u. May be repeated.",
    )
    parser.add_argument("--max-weighted-cost", type=float, default=10.0)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_residual_defect_audit_20260610.md"),
    )
    args = parser.parse_args()

    rows = tuple(args.row) if args.row else DEFAULT_ROWS
    audits = audit_rows(rows, max_weighted_cost=args.max_weighted_cost)
    report = render_markdown(audits)
    output = args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report)
    print(report)
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
