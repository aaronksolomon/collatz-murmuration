"""Weighted AB-local optimizer for scale/cap frontier witnesses."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from dataclasses import dataclass
from math import ceil, comb, log2
from pathlib import Path
from typing import Callable, Iterable, TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import rooted_reciprocal_prefix_contributions
from collatz.correction_budget import row_min_odd_cap
from collatz.cycles import (
    cyclic_rotations,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)
from tools.probe_scale_cap_ab_witness_audit import (
    AbDistance,
    ScoredWord,
    ab_distance,
    rooted_one_potentials,
    score_exact_row,
)
from tools.probe_scale_cap_exact_frontier import (
    CohortSpec,
    cohort_specs,
    top_floor_cohort_specs,
)
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class PositionSubset:
    """One selected set of positions and its normalized AB-weighted cost."""

    positions: tuple[int, ...]
    cost: float


@dataclass(frozen=True)
class LocalCandidate:
    """One unique AB-local parity word with its best local origin."""

    word: tuple[int, ...]
    distance: AbDistance


@dataclass(frozen=True)
class LocalScoredWord:
    """A locally generated word with scale/cap score and AB distance."""

    word: tuple[int, ...]
    record: ScaleCapRecord
    distance: AbDistance


@dataclass(frozen=True)
class CohortComparison:
    """Compare exact and AB-local optima for one cohort."""

    label: str
    exact_count: int | None
    local_count: int
    exact_best_candidate: ScaleCapRecord | None
    local_best_candidate: LocalScoredWord | None
    exact_best_slack: ScaleCapRecord | None
    local_best_slack: LocalScoredWord | None
    exact_best_cap: ScaleCapRecord | None
    local_best_cap: LocalScoredWord | None


@dataclass(frozen=True)
class LocalRowResult:
    """Weighted AB-local optimizer result for one row."""

    row: tuple[int, int]
    word_count: int
    ab_word_int: int
    max_swaps: int
    max_weighted_cost: float
    unique_local_words: int
    gap_bits: tuple[float, ...]
    exact_compared: bool
    cohorts: tuple[CohortComparison, ...]


class LocalCohortAccumulator:
    """Streaming local optimum accumulator for one cohort."""

    def __init__(
        self,
        *,
        spec: CohortSpec,
        ab_word: tuple[int, ...],
        gap_index: int | None,
    ) -> None:
        self.spec = spec
        self.ab_word = ab_word
        self.gap_index = gap_index
        self.count = 0
        self.best_candidate: LocalScoredWord | None = None
        self.best_slack: LocalScoredWord | None = None
        self.best_cap: LocalScoredWord | None = None

    def update(self, word: tuple[int, ...], record: ScaleCapRecord) -> None:
        """Update local optima with one scored candidate."""
        if not self.spec.predicate(record):
            return
        self.count += 1
        if self.best_candidate is None or _record_key_candidate(record) > _record_key_candidate(
            self.best_candidate.record
        ):
            self.best_candidate = self._local_scored(word, record)
        if self.best_slack is None or _record_key_slack(record) > _record_key_slack(
            self.best_slack.record
        ):
            self.best_slack = self._local_scored(word, record)
        if self.gap_index is not None:
            cap_key = _record_key_cap(self.gap_index)
            if self.best_cap is None or cap_key(record) > cap_key(self.best_cap.record):
                self.best_cap = self._local_scored(word, record)

    def _local_scored(
        self,
        word: tuple[int, ...],
        record: ScaleCapRecord,
    ) -> LocalScoredWord:
        """Build a local scored witness with exact cyclic AB distance."""
        return LocalScoredWord(
            word=word,
            record=record,
            distance=ab_distance(word, self.ab_word),
        )


def bounded_position_subsets(
    position_costs: tuple[tuple[int, float], ...],
    *,
    max_size: int,
    max_cost: float,
) -> tuple[tuple[PositionSubset, ...], ...]:
    """Return position subsets grouped by size, pruning by weighted cost."""
    if max_size < 0:
        raise ValueError("max_size must be nonnegative")
    if max_cost < 0:
        raise ValueError("max_cost must be nonnegative")
    ordered = tuple(sorted(position_costs, key=lambda item: (item[1], item[0])))
    groups: list[list[PositionSubset]] = [[PositionSubset((), 0.0)]]
    groups.extend([] for _ in range(max_size))

    def search(
        *,
        start: int,
        target_size: int,
        chosen: tuple[int, ...],
        cost: float,
    ) -> None:
        if len(chosen) == target_size:
            groups[target_size].append(PositionSubset(tuple(sorted(chosen)), cost))
            return
        needed = target_size - len(chosen)
        stop = len(ordered) - needed + 1
        for index in range(start, stop):
            position, position_cost = ordered[index]
            new_cost = cost + position_cost
            if new_cost > max_cost:
                break
            search(
                start=index + 1,
                target_size=target_size,
                chosen=chosen + (position,),
                cost=new_cost,
            )

    for size in range(1, max_size + 1):
        search(start=0, target_size=size, chosen=(), cost=0.0)
    return tuple(tuple(group) for group in groups)


def _position_costs(target: tuple[int, ...]) -> tuple[tuple[int, float], ...]:
    target_weight = sum(rooted_reciprocal_prefix_contributions(target))
    if target_weight <= 0:
        raise ValueError("target must contain at least one one bit")
    potentials = rooted_one_potentials(target)
    return tuple(
        (position, potential / target_weight)
        for position, potential in enumerate(potentials)
    )


def _candidate_for_move(
    *,
    target: tuple[int, ...],
    from_subset: PositionSubset,
    to_subset: PositionSubset,
    shift: int,
) -> LocalCandidate:
    """Build one local candidate from one weighted AB move."""
    bits = list(target)
    for position in from_subset.positions:
        bits[position] = 0
    for position in to_subset.positions:
        bits[position] = 1
    word = tuple(bits)
    swap_count = len(from_subset.positions)
    return LocalCandidate(
        word=word,
        distance=AbDistance(
            hamming=2 * swap_count,
            hamming_shift=shift,
            weighted_cost=from_subset.cost + to_subset.cost,
            weighted_shift=shift,
            hamming_at_weighted=2 * swap_count,
        ),
    )


def _local_candidates_for_target(
    target: tuple[int, ...],
    *,
    shift: int,
    max_swaps: int,
    max_weighted_cost: float,
) -> Iterable[LocalCandidate]:
    """Yield weighted AB-local candidates around one rooted AB target."""
    costs_by_position = dict(_position_costs(target))
    one_costs = tuple(
        (position, costs_by_position[position])
        for position, bit in enumerate(target)
        if bit
    )
    zero_costs = tuple(
        (position, costs_by_position[position])
        for position, bit in enumerate(target)
        if not bit
    )
    usable_swaps = min(max_swaps, len(one_costs), len(zero_costs))
    from_groups = bounded_position_subsets(
        one_costs,
        max_size=usable_swaps,
        max_cost=max_weighted_cost,
    )
    to_groups = bounded_position_subsets(
        zero_costs,
        max_size=usable_swaps,
        max_cost=max_weighted_cost,
    )
    for swap_count in range(usable_swaps + 1):
        for from_subset in from_groups[swap_count]:
            remaining_cost = max_weighted_cost - from_subset.cost
            for to_subset in to_groups[swap_count]:
                if to_subset.cost > remaining_cost:
                    continue
                yield _candidate_for_move(
                    target=target,
                    from_subset=from_subset,
                    to_subset=to_subset,
                    shift=shift,
                )


def iter_unique_local_candidates(
    row: tuple[int, int],
    *,
    max_swaps: int,
    max_weighted_cost: float,
) -> Iterable[LocalCandidate]:
    """Yield each unique weighted AB-local word once."""
    if max_swaps < 0:
        raise ValueError("max_swaps must be nonnegative")
    if max_weighted_cost < 0:
        raise ValueError("max_weighted_cost must be nonnegative")
    ab_word = uniform_ab_parity_vector(*row)
    seen: set[int] = set()
    for shift, target in enumerate(cyclic_rotations(ab_word)):
        for candidate in _local_candidates_for_target(
            target,
            shift=shift,
            max_swaps=max_swaps,
            max_weighted_cost=max_weighted_cost,
        ):
            word_int = parity_vector_to_int(candidate.word)
            if word_int in seen:
                continue
            seen.add(word_int)
            yield candidate


def generate_local_candidates(
    row: tuple[int, int],
    *,
    max_swaps: int,
    max_weighted_cost: float,
) -> tuple[LocalCandidate, ...]:
    """Enumerate the weighted AB-local ball for one row."""
    if max_swaps < 0:
        raise ValueError("max_swaps must be nonnegative")
    if max_weighted_cost < 0:
        raise ValueError("max_weighted_cost must be nonnegative")
    ab_word = uniform_ab_parity_vector(*row)
    best_by_word: dict[int, LocalCandidate] = {}
    for shift, target in enumerate(cyclic_rotations(ab_word)):
        for candidate in _local_candidates_for_target(
            target,
            shift=shift,
            max_swaps=max_swaps,
            max_weighted_cost=max_weighted_cost,
        ):
            word_int = parity_vector_to_int(candidate.word)
            previous = best_by_word.get(word_int)
            if previous is None or (
                candidate.distance.weighted_cost,
                candidate.distance.hamming,
                candidate.distance.weighted_shift,
            ) < (
                previous.distance.weighted_cost,
                previous.distance.hamming,
                previous.distance.weighted_shift,
            ):
                best_by_word[word_int] = candidate
    return tuple(
        sorted(
            best_by_word.values(),
            key=lambda candidate: (
                candidate.distance.weighted_cost,
                candidate.distance.hamming,
                parity_vector_to_int(candidate.word),
            ),
        )
    )


def score_local_candidates(
    row: tuple[int, int],
    candidates: tuple[LocalCandidate, ...],
    *,
    gap_bits: tuple[float, ...],
) -> tuple[LocalScoredWord, ...]:
    """Score locally generated words using the scale/cap frontier scorer."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    return tuple(
        LocalScoredWord(
            word=candidate.word,
            record=score_word(
                candidate.word,
                row=row,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                row_cap_bits=row_cap_bits,
                gap_bits=gap_bits,
                profile_cap_cache=profile_cap_cache,
            ),
            distance=ab_distance(candidate.word, ab_word),
        )
        for candidate in candidates
    )


def iter_unique_local_scored(
    row: tuple[int, int],
    *,
    gap_bits: tuple[float, ...],
    max_swaps: int,
    max_weighted_cost: float,
    progress_every: int = 0,
    output: TextIO | None = None,
) -> Iterable[tuple[tuple[int, ...], ScaleCapRecord]]:
    """Yield scored unique local candidates without retaining the local ball."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    n, u = row
    for index, candidate in enumerate(
        iter_unique_local_candidates(
            row,
            max_swaps=max_swaps,
            max_weighted_cost=max_weighted_cost,
        ),
        start=1,
    ):
        yield (
            candidate.word,
            score_word(
                candidate.word,
                row=row,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                row_cap_bits=row_cap_bits,
                gap_bits=gap_bits,
                profile_cap_cache=profile_cap_cache,
            ),
        )
        if output is not None and progress_every > 0 and index % progress_every == 0:
            print(
                f"PROGRESS row={n},{u} local {index} "
                f"profiles={len(profile_cap_cache)}",
                file=output,
                flush=True,
            )


def _best_scored(
    scored,
    key: Callable[[ScaleCapRecord], tuple[float, ...]],
):
    if not scored:
        return None
    return max(scored, key=lambda item: key(item.record))


def _record_key_candidate(record: ScaleCapRecord) -> tuple[float, ...]:
    return (
        record.candidate_min_bits,
        record.profile_slack_bits,
        record.floor_ratio,
        -record.weighted_loss_bits,
    )


def _record_key_slack(record: ScaleCapRecord) -> tuple[float, ...]:
    return (
        record.profile_slack_bits,
        record.candidate_min_bits,
        record.floor_ratio,
        -record.weighted_loss_bits,
    )


def _record_key_cap(gap_index: int) -> Callable[[ScaleCapRecord], tuple[float, ...]]:
    def key(record: ScaleCapRecord) -> tuple[float, ...]:
        return (
            record.profile_bound_by_gap[gap_index],
            record.profile_slack_bits,
            record.candidate_min_bits,
        )

    return key


def compare_cohort(
    *,
    spec: CohortSpec,
    exact_scored: tuple[ScoredWord, ...] | None,
    local_scored: tuple[LocalScoredWord, ...],
    gap_bits: tuple[float, ...],
) -> CohortComparison:
    """Compare local and exact optima for one cohort."""
    exact_selected = (
        None
        if exact_scored is None
        else tuple(item for item in exact_scored if spec.predicate(item.record))
    )
    local_selected = tuple(item for item in local_scored if spec.predicate(item.record))
    gap_index = len(gap_bits) - 1 if gap_bits else None
    return CohortComparison(
        label=spec.label,
        exact_count=None if exact_selected is None else len(exact_selected),
        local_count=len(local_selected),
        exact_best_candidate=(
            None
            if exact_selected is None
            else (
                best.record
                if (best := _best_scored(exact_selected, _record_key_candidate))
                else None
            )
        ),
        local_best_candidate=(
            _best_scored(local_selected, _record_key_candidate)
            if local_selected
            else None
        ),
        exact_best_slack=(
            None
            if exact_selected is None
            else (
                best.record
                if (best := _best_scored(exact_selected, _record_key_slack))
                else None
            )
        ),
        local_best_slack=(
            _best_scored(local_selected, _record_key_slack)
            if local_selected
            else None
        ),
        exact_best_cap=(
            None
            if exact_selected is None or gap_index is None
            else (
                best.record
                if (best := _best_scored(exact_selected, _record_key_cap(gap_index)))
                else None
            )
        ),
        local_best_cap=(
            _best_scored(local_selected, _record_key_cap(gap_index))
            if local_selected and gap_index is not None
            else None
        ),
    )


def top_floor_specs_from_floors(
    floors: tuple[float, ...],
    fractions: tuple[float, ...],
) -> tuple[CohortSpec, ...]:
    """Return row-relative top-floor specs from floor values only."""
    if not floors:
        return ()
    ordered = sorted(floors, reverse=True)
    specs: list[CohortSpec] = []
    for fraction in fractions:
        if not 0 < fraction <= 1:
            raise ValueError("top-floor fractions must be in (0, 1]")
        index = min(len(ordered) - 1, max(0, ceil(fraction * len(floors)) - 1))
        cutoff = ordered[index]
        specs.append(
            CohortSpec(
                f"top floor {fraction:g}",
                lambda record, cutoff=cutoff: record.floor_ratio >= cutoff,
            )
        )
    return tuple(specs)


def local_floor_ratios(
    row: tuple[int, int],
    *,
    gap_bits: tuple[float, ...],
    max_swaps: int,
    max_weighted_cost: float,
    progress_every: int = 0,
    output: TextIO | None = None,
) -> tuple[float, ...]:
    """Return local floor ratios for row-relative local top-floor cohorts."""
    return tuple(
        record.floor_ratio
        for _word, record in iter_unique_local_scored(
            row,
            gap_bits=gap_bits,
            max_swaps=max_swaps,
            max_weighted_cost=max_weighted_cost,
            progress_every=progress_every,
            output=output,
        )
    )


def exact_cohort_comparison(
    *,
    spec: CohortSpec,
    exact_scored: tuple[ScoredWord, ...] | None,
    local_accumulator: LocalCohortAccumulator,
) -> CohortComparison:
    """Build one comparison from exact records and a streaming local accumulator."""
    exact_selected = (
        None
        if exact_scored is None
        else tuple(item for item in exact_scored if spec.predicate(item.record))
    )
    gap_index = local_accumulator.gap_index
    return CohortComparison(
        label=spec.label,
        exact_count=None if exact_selected is None else len(exact_selected),
        local_count=local_accumulator.count,
        exact_best_candidate=(
            None
            if exact_selected is None
            else (
                best.record
                if (best := _best_scored(exact_selected, _record_key_candidate))
                else None
            )
        ),
        local_best_candidate=local_accumulator.best_candidate,
        exact_best_slack=(
            None
            if exact_selected is None
            else (
                best.record
                if (best := _best_scored(exact_selected, _record_key_slack))
                else None
            )
        ),
        local_best_slack=local_accumulator.best_slack,
        exact_best_cap=(
            None
            if exact_selected is None or gap_index is None
            else (
                best.record
                if (best := _best_scored(exact_selected, _record_key_cap(gap_index)))
                else None
            )
        ),
        local_best_cap=local_accumulator.best_cap,
    )


def stream_local_comparisons(
    *,
    row: tuple[int, int],
    specs: tuple[CohortSpec, ...],
    exact_scored: tuple[ScoredWord, ...] | None,
    gap_bits: tuple[float, ...],
    max_swaps: int,
    max_weighted_cost: float,
    progress_every: int = 0,
    output: TextIO | None = None,
) -> tuple[tuple[CohortComparison, ...], int]:
    """Stream local candidates into cohort comparisons."""
    ab_word = uniform_ab_parity_vector(*row)
    gap_index = len(gap_bits) - 1 if gap_bits else None
    accumulators = tuple(
        LocalCohortAccumulator(spec=spec, ab_word=ab_word, gap_index=gap_index)
        for spec in specs
    )
    unique_count = 0
    for word, record in iter_unique_local_scored(
        row,
        gap_bits=gap_bits,
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
        progress_every=progress_every,
        output=output,
    ):
        unique_count += 1
        for accumulator in accumulators:
            accumulator.update(word, record)
    return (
        tuple(
            exact_cohort_comparison(
                spec=accumulator.spec,
                exact_scored=exact_scored,
                local_accumulator=accumulator,
            )
            for accumulator in accumulators
        ),
        unique_count,
    )


def run_local_optimizer(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    top_floor_fractions: tuple[float, ...],
    gap_bits: tuple[float, ...],
    max_swaps: int,
    max_weighted_cost: float,
    compare_exact: bool,
    progress_every: int = 0,
    output: TextIO | None = None,
) -> LocalRowResult:
    """Run the weighted AB-local optimizer for one row."""
    exact_scored = (
        score_exact_row(
            row,
            gap_bits=gap_bits,
            progress_every=progress_every,
            output=output,
        )
        if compare_exact
        else None
    )
    base_specs = cohort_specs(
        floor_thresholds=floor_thresholds,
        max_losses=max_losses,
    )
    top_floor_specs = (
        top_floor_cohort_specs(tuple(item.record for item in exact_scored), top_floor_fractions)
        if exact_scored is not None
        else top_floor_specs_from_floors(
            local_floor_ratios(
                row,
                gap_bits=gap_bits,
                max_swaps=max_swaps,
                max_weighted_cost=max_weighted_cost,
                progress_every=progress_every,
                output=output,
            ),
            top_floor_fractions,
        )
    )
    cohorts, unique_count = stream_local_comparisons(
        row=row,
        specs=base_specs + top_floor_specs,
        exact_scored=exact_scored,
        gap_bits=gap_bits,
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
        progress_every=progress_every,
        output=output,
    )
    return LocalRowResult(
        row=row,
        word_count=comb(*row),
        ab_word_int=parity_vector_to_int(uniform_ab_parity_vector(*row)),
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
        unique_local_words=unique_count,
        gap_bits=gap_bits,
        exact_compared=exact_scored is not None,
        cohorts=cohorts,
    )


def _record_metric(
    record: ScaleCapRecord | None,
    metric: str,
    gap_index: int | None,
) -> float | None:
    if record is None:
        return None
    if metric == "candidate":
        return record.candidate_min_bits
    if metric == "slack":
        return record.profile_slack_bits
    if metric == "cap":
        return None if gap_index is None else record.profile_bound_by_gap[gap_index]
    raise ValueError(f"unknown metric: {metric}")


def _fmt(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value:.5g}"


def _gap_text(exact: float | None, local: float | None) -> str:
    if exact is None or local is None:
        return "-"
    return _fmt(exact - local)


def _origin_text(local: LocalScoredWord | None) -> str:
    if local is None:
        return "-"
    return f"{local.distance.hamming}/{local.distance.weighted_cost:.4g}"


def _hit_text(exact: float | None, local: float | None) -> str:
    if exact is None or local is None:
        return "-"
    return "Y" if abs(exact - local) <= 1e-9 else "N"


def print_report(results: tuple[LocalRowResult, ...], output: TextIO) -> None:
    """Print a markdown AB-local optimizer report."""
    print("# Weighted AB-Local Scale/Cap Optimizer", file=output)
    print(file=output)
    print(
        "This report enumerates a weighted AB-local move ball and compares its "
        "scale/cap optima against exact fixed-row optima when available.",
        file=output,
    )
    for result in results:
        print(file=output)
        print(f"## Row ({result.row[0]},{result.row[1]})", file=output)
        print(f"words: {result.word_count:,}", file=output)
        print(f"AB word: {result.ab_word_int}", file=output)
        print(
            f"local ball: swaps <= {result.max_swaps}, "
            f"weighted cost <= {result.max_weighted_cost:g}",
            file=output,
        )
        print(f"local unique words: {result.unique_local_words:,}", file=output)
        print(f"exact compared: {'yes' if result.exact_compared else 'no'}", file=output)
        print(f"gap bits: {', '.join(f'{gap:g}' for gap in result.gap_bits)}", file=output)
        print(file=output)
        print(
            "| cohort | exact n | local n | cand exact/local/gap | cand ok | "
            "slack exact/local/gap | slack ok | cap exact/local/gap | cap ok | "
            "local cand H/w | local slack H/w |",
            file=output,
        )
        print(
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
            file=output,
        )
        gap_index = len(result.gap_bits) - 1 if result.gap_bits else None
        for cohort in result.cohorts:
            exact_candidate = _record_metric(
                cohort.exact_best_candidate,
                "candidate",
                gap_index,
            )
            local_candidate = _record_metric(
                None if cohort.local_best_candidate is None else cohort.local_best_candidate.record,
                "candidate",
                gap_index,
            )
            exact_slack = _record_metric(cohort.exact_best_slack, "slack", gap_index)
            local_slack = _record_metric(
                None if cohort.local_best_slack is None else cohort.local_best_slack.record,
                "slack",
                gap_index,
            )
            exact_cap = _record_metric(cohort.exact_best_cap, "cap", gap_index)
            local_cap = _record_metric(
                None if cohort.local_best_cap is None else cohort.local_best_cap.record,
                "cap",
                gap_index,
            )
            exact_count = "-" if cohort.exact_count is None else f"{cohort.exact_count}"
            print(
                f"| {cohort.label} | {exact_count} | {cohort.local_count} | "
                f"{_fmt(exact_candidate)}/{_fmt(local_candidate)}/"
                f"{_gap_text(exact_candidate, local_candidate)} | "
                f"{_hit_text(exact_candidate, local_candidate)} | "
                f"{_fmt(exact_slack)}/{_fmt(local_slack)}/"
                f"{_gap_text(exact_slack, local_slack)} | "
                f"{_hit_text(exact_slack, local_slack)} | "
                f"{_fmt(exact_cap)}/{_fmt(local_cap)}/"
                f"{_gap_text(exact_cap, local_cap)} | "
                f"{_hit_text(exact_cap, local_cap)} | "
                f"{_origin_text(cohort.local_best_candidate)} | "
                f"{_origin_text(cohort.local_best_slack)} |",
                file=output,
            )


def _default_rows(max_exact_combinations: int) -> tuple[tuple[int, int], ...]:
    candidates = (
        (8, 5),
        (11, 6),
        (13, 8),
        (16, 9),
        (16, 10),
        (20, 12),
        (23, 14),
        (24, 15),
    )
    return tuple(row for row in candidates if comb(*row) <= max_exact_combinations)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", default=None)
    parser.add_argument("--max-exact-combinations", type=int, default=250_000)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--max-loss", type=float, action="append", default=None)
    parser.add_argument("--top-floor-frac", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--max-swaps", type=int, default=4)
    parser.add_argument("--max-weighted-cost", type=float, default=0.6)
    parser.add_argument("--no-compare-exact", action="store_true")
    parser.add_argument("--progress-every", type=int, default=50_000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.max_exact_combinations <= 0:
        raise SystemExit("--max-exact-combinations must be positive")
    if args.max_swaps < 0:
        raise SystemExit("--max-swaps must be nonnegative")
    if args.max_weighted_cost < 0:
        raise SystemExit("--max-weighted-cost must be nonnegative")
    rows = (
        tuple(parse_row(row) for row in args.rows)
        if args.rows
        else _default_rows(args.max_exact_combinations)
    )
    too_large = [
        row
        for row in rows
        if comb(*row) > args.max_exact_combinations and not args.no_compare_exact
    ]
    if too_large:
        raise SystemExit(
            "rows exceed --max-exact-combinations for exact comparison: "
            + ", ".join(f"{n},{u}" for n, u in too_large)
        )

    output = args.output
    handle_context = output.open("w", encoding="utf-8") if output else contextlib.nullcontext()
    with handle_context as handle:
        results = []
        for row in rows:
            results.append(
                run_local_optimizer(
                    row,
                    floor_thresholds=tuple(args.threshold or (0.8, 0.9, 0.95)),
                    max_losses=tuple(args.max_loss or (0.5, 1.0)),
                    top_floor_fractions=tuple(args.top_floor_frac or (0.01, 0.05, 0.10)),
                    gap_bits=tuple(args.gap_bit or (0.0, 4.0, 8.0)),
                    max_swaps=args.max_swaps,
                    max_weighted_cost=args.max_weighted_cost,
                    compare_exact=not args.no_compare_exact,
                    progress_every=args.progress_every,
                    output=sys.stdout,
                )
            )
        print_report(tuple(results), output=handle or sys.stdout)
    if output is not None:
        print(f"wrote report: {output}")


if __name__ == "__main__":
    main()
