"""Probe exponential-bridge metrics on high-rho fixed-row frontiers."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from itertools import combinations
from math import log2, log10, sqrt
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    boundary_run_pairs,
    canonical_parity_vector,
    cycle_denominator,
    cyclic_rotations,
    min_rho,
    rho_vector,
    uniform_ab_parity_vector,
)
from collatz.hercher_analysis import run_pair_offset_terms
from collatz.rho_cascade import (
    max_normalized_offset_term,
    max_prefix_excess,
    normalized_offset,
)
from tools.probe_floor_cokernel import exact_necklaces, parse_row


@dataclass(frozen=True)
class BridgeFrontierRecord:
    """One fixed-row necklace with cyclic rho and bridge metrics."""

    word: tuple[int, ...]
    min_rho: int
    min_rho_ratio: float
    active_h_min: float
    active_h_median: float
    active_max_excess: float
    active_max_weight: float
    local_minima: int
    max_one_run: int
    max_zero_run: int
    largest_block_term_share: float
    top_two_block_term_share: float
    effective_block_terms: float
    block_term_shares: tuple[float, ...]


def as_word(word: tuple[int, ...]) -> str:
    """Return compact word text."""
    return "".join(str(bit) for bit in word)


def max_run(word: tuple[int, ...], bit: int) -> int:
    """Return max cyclic run length for one bit."""
    if not word:
        return 0
    if all(value == bit for value in word):
        return len(word)
    best = 0
    current = 0
    for value in word + word:
        if value == bit:
            current += 1
            best = max(best, min(current, len(word)))
        else:
            current = 0
    return best


def largest_term_share(word: tuple[int, ...]) -> float:
    """Return largest Hercher run-block contribution share."""
    shares = block_term_shares(word)
    if not shares:
        return 0.0
    return shares[0]


def block_term_shares(word: tuple[int, ...]) -> tuple[float, ...]:
    """Return sorted Hercher run-block contribution shares."""
    terms = run_pair_offset_terms(boundary_run_pairs(word))
    total = sum(terms)
    if total == 0:
        return ()
    return tuple(sorted((term / total for term in terms), reverse=True))


def top_share(word: tuple[int, ...], count: int) -> float:
    """Return contribution share of the largest `count` block terms."""
    shares = block_term_shares(word)
    return sum(shares[:count])


def effective_block_terms(word: tuple[int, ...]) -> float:
    """Return inverse Simpson effective number of block contributions."""
    shares = block_term_shares(word)
    if not shares:
        return 0.0
    return 1 / sum(share * share for share in shares)


def address_for_leading_one_rotation(rotation: tuple[int, ...]) -> tuple[int, ...]:
    """Return dyadic address for a rooted rotation that starts with one."""
    if rotation[0] != 1:
        raise ValueError("rotation must start with one")
    return tuple(reversed(rotation[1:]))


def active_bridge_metrics(word: tuple[int, ...]) -> tuple[float, float, float, float]:
    """Return bridge metrics over rotations attaining cyclic min rho."""
    rhos = rho_vector(word)
    minimum = min(rhos)
    h_values = []
    max_excess_values = []
    max_weight_values = []
    for rotation, rho in zip(cyclic_rotations(word), rhos, strict=True):
        if rho != minimum or rotation[0] != 1:
            continue
        address = address_for_leading_one_rotation(rotation)
        h_values.append(float(normalized_offset(address)))
        max_excess_values.append(max_prefix_excess(address))
        max_weight_values.append(float(max_normalized_offset_term(address)))
    if not h_values:
        raise ValueError("no active leading-one min-rho root found")
    ordered_h = sorted(h_values)
    return (
        ordered_h[0],
        float(median(ordered_h)),
        max(max_excess_values),
        max(max_weight_values),
    )


def record_for_word(word: tuple[int, ...], *, ab_min_rho: int) -> BridgeFrontierRecord:
    """Return bridge-frontier record for one word."""
    h_min, h_median, max_excess, max_weight = active_bridge_metrics(word)
    run_pairs = boundary_run_pairs(word)
    return BridgeFrontierRecord(
        word=word,
        min_rho=min_rho(word),
        min_rho_ratio=min_rho(word) / ab_min_rho,
        active_h_min=h_min,
        active_h_median=h_median,
        active_max_excess=max_excess,
        active_max_weight=max_weight,
        local_minima=len(run_pairs),
        max_one_run=max_run(word, 1),
        max_zero_run=max_run(word, 0),
        largest_block_term_share=largest_term_share(word),
        top_two_block_term_share=top_share(word, 2),
        effective_block_terms=effective_block_terms(word),
        block_term_shares=block_term_shares(word),
    )


def sampled_necklaces(
    length: int,
    odd_steps: int,
    *,
    samples: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return sampled canonical necklaces."""
    seen: set[tuple[int, ...]] = set()
    words = []
    while len(words) < samples:
        one_positions = set(rng.sample(range(length), odd_steps))
        word = canonical_parity_vector(
            tuple(int(position in one_positions) for position in range(length))
        )
        if word in seen:
            continue
        seen.add(word)
        words.append(word)
    return tuple(words)


def ab_swap_shell_necklaces(
    length: int,
    odd_steps: int,
    *,
    radius: int,
    samples: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return canonical necklaces in a swap shell around the AB word."""
    if radius < 0:
        raise ValueError("radius must be nonnegative")
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    one_positions = tuple(index for index, bit in enumerate(ab_word) if bit == 1)
    zero_positions = tuple(index for index, bit in enumerate(ab_word) if bit == 0)

    if samples > 0:
        return sampled_ab_swap_shell(
            ab_word,
            one_positions=one_positions,
            zero_positions=zero_positions,
            radius=radius,
            samples=samples,
            rng=rng,
        )
    return exact_ab_swap_shell(
        ab_word,
        one_positions=one_positions,
        zero_positions=zero_positions,
        radius=radius,
    )


def apply_swaps(
    word: tuple[int, ...],
    ones_to_zero: Iterable[int],
    zeros_to_one: Iterable[int],
) -> tuple[int, ...]:
    """Return canonical word after balanced one/zero swaps."""
    values = list(word)
    for index in ones_to_zero:
        values[index] = 0
    for index in zeros_to_one:
        values[index] = 1
    return canonical_parity_vector(tuple(values))


def sampled_ab_swap_shell(
    ab_word: tuple[int, ...],
    *,
    one_positions: tuple[int, ...],
    zero_positions: tuple[int, ...],
    radius: int,
    samples: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return sampled canonical words from an AB swap shell."""
    seen: set[tuple[int, ...]] = set()
    words = []
    while len(words) < samples:
        distance = rng.randint(0, radius)
        candidate = apply_swaps(
            ab_word,
            rng.sample(one_positions, distance),
            rng.sample(zero_positions, distance),
        )
        if candidate in seen:
            continue
        seen.add(candidate)
        words.append(candidate)
    return tuple(words)


def exact_ab_swap_shell(
    ab_word: tuple[int, ...],
    *,
    one_positions: tuple[int, ...],
    zero_positions: tuple[int, ...],
    radius: int,
) -> tuple[tuple[int, ...], ...]:
    """Return all canonical words in an AB swap shell."""
    seen: set[tuple[int, ...]] = set()
    words = []
    for distance in range(radius + 1):
        for ones_to_zero in combinations(one_positions, distance):
            for zeros_to_one in combinations(zero_positions, distance):
                candidate = apply_swaps(ab_word, ones_to_zero, zeros_to_one)
                if candidate in seen:
                    continue
                seen.add(candidate)
                words.append(candidate)
    return tuple(words)


def adjacent_swap_neighbors(word: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Return canonical fixed-row neighbors from cyclic adjacent unequal swaps."""
    neighbors = set()
    length = len(word)
    for index, bit in enumerate(word):
        next_index = (index + 1) % length
        if bit == word[next_index]:
            continue
        moved = list(word)
        moved[index], moved[next_index] = moved[next_index], moved[index]
        neighbors.add(canonical_parity_vector(tuple(moved)))
    neighbors.discard(word)
    return tuple(sorted(neighbors))


def range_summary(values: Iterable[float | int]) -> tuple[float, float, float]:
    """Return min/median/max."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def format_range(values: tuple[float, float, float], digits: int = 3) -> str:
    """Format min/median/max."""
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def summarize(label: str, records: tuple[BridgeFrontierRecord, ...]) -> str:
    """Return one cohort summary row."""
    if not records:
        return f"| {label} | 0 | - | - | - | - | - | - | - | - |"
    return (
        f"| {label} | {len(records)} | "
        f"{format_range(range_summary(record.min_rho_ratio for record in records))} | "
        f"{format_range(range_summary(record.active_h_min for record in records), 2)} | "
        f"{format_range(range_summary(record.active_max_excess for record in records), 2)} | "
        f"{format_range(range_summary(log2(record.active_max_weight) for record in records), 2)} | "
        f"{format_range(range_summary(record.local_minima for record in records), 1)} | "
        f"{format_range(range_summary(record.max_one_run for record in records), 1)} | "
        f"{format_range(range_summary(record.max_zero_run for record in records), 1)} | "
        f"{format_range(range_summary(record.largest_block_term_share for record in records))} | "
        f"{format_range(range_summary(record.top_two_block_term_share for record in records))} | "
        f"{format_range(range_summary(record.effective_block_terms for record in records), 1)} |"
    )


def print_report(
    records: tuple[BridgeFrontierRecord, ...],
    *,
    row: tuple[int, int],
    top: int,
) -> None:
    """Print cohort and top-word report."""
    ranked = tuple(sorted(records, key=lambda record: record.min_rho_ratio, reverse=True))
    top_records = ranked[:top]
    bottom_records = ranked[-top:]
    print(f"# Rho Bridge Frontier Probe: row={row}")
    print()
    print(
        "| cohort | count | rho_min/AB | H active min | max excess | log2 max wt | "
        "m | max 1-run | max 0-run | top share | top2 share | eff terms |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    print(summarize("all", ranked))
    print(summarize(f"top {len(top_records)} rho-min", top_records))
    print(summarize(f"bottom {len(bottom_records)} rho-min", bottom_records))
    print()
    print("## Top Words")
    print()
    print(
        "| rank | rho_min/AB | H | max excess | log2 max wt | m | "
        "top share | top2 share | eff terms | word |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for index, record in enumerate(top_records, start=1):
        print(
            f"| {index} | {record.min_rho_ratio:.6f} | {record.active_h_min:.3f} | "
            f"{record.active_max_excess:.3f} | {log2(record.active_max_weight):.3f} | "
            f"{record.local_minima} | {record.largest_block_term_share:.3f} | "
            f"{record.top_two_block_term_share:.3f} | {record.effective_block_terms:.1f} | "
            f"`{as_word(record.word)}` |"
        )


def print_anomaly_report(
    records: tuple[BridgeFrontierRecord, ...],
    *,
    top_fraction: float,
) -> None:
    """Print compact anomaly diagnostics for sampled higher-row scans."""
    if not 0 < top_fraction <= 1:
        raise ValueError("top_fraction must be in (0, 1]")
    ranked = tuple(sorted(records, key=lambda record: record.min_rho_ratio, reverse=True))
    top_count = max(1, round(len(ranked) * top_fraction))
    top_records = ranked[:top_count]

    rho_median = median(record.min_rho_ratio for record in ranked)
    share_median = median(record.largest_block_term_share for record in ranked)
    local_minima_median = median(record.local_minima for record in ranked)
    active_h_cut = max(record.active_h_min for record in top_records)

    high_share_anomalies = tuple(
        record
        for record in top_records
        if record.largest_block_term_share > share_median
    )
    low_local_minima_anomalies = tuple(
        record for record in top_records if record.local_minima < local_minima_median
    )
    bridge_mimics = tuple(
        record
        for record in ranked
        if record.active_h_min <= active_h_cut and record.min_rho_ratio < rho_median
    )

    def med(values: Iterable[float | int]) -> float:
        return float(median(values))

    print()
    print("## Anomaly Scan")
    print()
    print(f"top fraction: {top_fraction:.3%} ({top_count} records)")
    print(
        "all medians: "
        f"rho={rho_median:.3f}, "
        f"H={med(record.active_h_min for record in ranked):.2f}, "
        f"top share={share_median:.3f}, "
        f"m={local_minima_median:.1f}"
    )
    print(
        "top medians: "
        f"rho={med(record.min_rho_ratio for record in top_records):.3f}, "
        f"H={med(record.active_h_min for record in top_records):.2f}, "
        f"top share={med(record.largest_block_term_share for record in top_records):.3f}, "
        f"m={med(record.local_minima for record in top_records):.1f}"
    )
    print(f"top high-share anomalies: {len(high_share_anomalies)}")
    print(f"top low-m anomalies: {len(low_local_minima_anomalies)}")
    print(f"below-median-rho bridge mimics: {len(bridge_mimics)}")


def print_threshold_report(
    records: tuple[BridgeFrontierRecord, ...],
    *,
    threshold: float,
) -> None:
    """Print direct high-frontier threshold checks."""
    if not 0 <= threshold <= 1:
        raise ValueError("threshold must be in [0, 1]")
    frontier = tuple(record for record in records if record.min_rho_ratio >= threshold)
    print()
    print("## Threshold Scan")
    print()
    print(f"threshold: rho_min/AB >= {threshold:.3f}")
    print(f"frontier records: {len(frontier)}")
    if not frontier:
        return
    worst_share = max(frontier, key=lambda record: record.largest_block_term_share)
    worst_top_two = max(frontier, key=lambda record: record.top_two_block_term_share)
    worst_effective = min(frontier, key=lambda record: record.effective_block_terms)
    weakest_h = max(frontier, key=lambda record: record.active_h_min)
    weakest_m = min(frontier, key=lambda record: record.local_minima)
    top_share_range = format_range(
        range_summary(record.largest_block_term_share for record in frontier)
    )
    top_two_range = format_range(
        range_summary(record.top_two_block_term_share for record in frontier)
    )
    effective_range = format_range(
        range_summary(record.effective_block_terms for record in frontier), 1
    )
    concentration_range = format_range(
        range_summary(
            record.local_minima * record.largest_block_term_share
            for record in frontier
        ),
        2,
    )
    effective_ratio_range = format_range(
        range_summary(
            record.effective_block_terms / record.local_minima
            for record in frontier
        ),
        2,
    )
    active_h_range = format_range(
        range_summary(record.active_h_min for record in frontier), 2
    )
    local_minima_range = format_range(
        range_summary(record.local_minima for record in frontier), 1
    )
    print(
        "frontier ranges: "
        f"top share={top_share_range}, "
        f"top2={top_two_range}, "
        f"eff={effective_range}, "
        f"m*share={concentration_range}, "
        f"eff/m={effective_ratio_range}, "
        f"H={active_h_range}, "
        f"m={local_minima_range}"
    )
    print()
    print(
        "| extremum | rho_min/AB | H | m | top share | m*share | "
        "top2 share | eff/m | eff terms | word |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for label, record in (
        ("max top share", worst_share),
        ("max top2 share", worst_top_two),
        ("min eff terms", worst_effective),
        ("weakest H", weakest_h),
        ("min m", weakest_m),
    ):
        print(
            f"| {label} | {record.min_rho_ratio:.6f} | {record.active_h_min:.3f} | "
            f"{record.local_minima} | {record.largest_block_term_share:.3f} | "
            f"{record.local_minima * record.largest_block_term_share:.2f} | "
            f"{record.top_two_block_term_share:.3f} | "
            f"{record.effective_block_terms / record.local_minima:.2f} | "
            f"{record.effective_block_terms:.1f} | "
            f"`{as_word(record.word)}` |"
        )


def concentration(record: BridgeFrontierRecord) -> float:
    """Return scale-normalized largest-block concentration."""
    return record.local_minima * record.largest_block_term_share


def top_two_concentration(record: BridgeFrontierRecord) -> float:
    """Return scale-normalized top-two block concentration."""
    return record.local_minima * record.top_two_block_term_share


def effective_ratio(record: BridgeFrontierRecord) -> float:
    """Return effective block term count per local minimum."""
    return record.effective_block_terms / record.local_minima


def normalized_bridge_score(record: BridgeFrontierRecord, *, ab_h: float) -> float:
    """Return active bridge coordinate normalized so AB has score one."""
    return record.active_h_min / ab_h


def log_defect(record: BridgeFrontierRecord) -> float:
    """Return logarithmic closeness to the AB frontier."""
    return -log10(max(1e-300, 1 - record.min_rho_ratio))


def majorizes(left: tuple[float, ...], right: tuple[float, ...]) -> bool:
    """Return whether `left` majorizes `right` after zero-padding."""
    length = max(len(left), len(right))
    left_total = 0.0
    right_total = 0.0
    for index in range(length):
        left_total += left[index] if index < len(left) else 0.0
        right_total += right[index] if index < len(right) else 0.0
        if left_total + 1e-12 < right_total:
            return False
    return True


def print_adversarial_report(
    records: tuple[BridgeFrontierRecord, ...],
    *,
    threshold: float,
    near_threshold: float,
    top: int,
) -> None:
    """Print worst cases for the scale-invariant diffuseness conjecture."""
    if not 0 <= near_threshold <= threshold <= 1:
        raise ValueError("expected 0 <= near_threshold <= threshold <= 1")

    frontier = tuple(record for record in records if record.min_rho_ratio >= threshold)
    near = tuple(
        record
        for record in records
        if near_threshold <= record.min_rho_ratio < threshold
    )
    print()
    print("## Adversarial Diffuseness Scan")
    print()
    print(f"frontier threshold: R >= {threshold:.3f}")
    print(f"near-miss band: {near_threshold:.3f} <= R < {threshold:.3f}")
    print_adversarial_cohort("frontier", frontier, top=top)
    print_adversarial_cohort("near miss", near, top=top)


def print_adversarial_cohort(
    label: str,
    records: tuple[BridgeFrontierRecord, ...],
    *,
    top: int,
) -> None:
    """Print concentration extremizers in one cohort."""
    print()
    print(f"### {label}")
    print()
    if not records:
        print("no records")
        return
    print(
        "ranges: "
        f"R={format_range(range_summary(record.min_rho_ratio for record in records))}, "
        f"m*share={format_range(range_summary(concentration(record) for record in records), 2)}, "
        f"eff/m={format_range(range_summary(effective_ratio(record) for record in records), 2)}, "
        f"H={format_range(range_summary(record.active_h_min for record in records), 2)}"
    )
    extremizers = tuple(
        sorted(records, key=concentration, reverse=True)[:top]
        + sorted(records, key=effective_ratio)[:top]
    )
    seen: set[tuple[int, ...]] = set()
    rows = []
    for record in extremizers:
        if record.word in seen:
            continue
        seen.add(record.word)
        rows.append(record)

    print()
    print("| rank | R | H | m | top share | m*share | top2 | eff/m | eff | word |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for index, record in enumerate(rows, start=1):
        print(
            f"| {index} | {record.min_rho_ratio:.6f} | {record.active_h_min:.3f} | "
            f"{record.local_minima} | {record.largest_block_term_share:.3f} | "
            f"{concentration(record):.2f} | {record.top_two_block_term_share:.3f} | "
            f"{effective_ratio(record):.2f} | {record.effective_block_terms:.1f} | "
            f"`{as_word(record.word)}` |"
        )


def print_majorization_report(
    records: tuple[BridgeFrontierRecord, ...],
    *,
    near_threshold: float,
    pair_samples: int,
    rng: random.Random,
) -> None:
    """Print whether block-share majorization orders high-rho records."""
    cohort = tuple(record for record in records if record.min_rho_ratio >= near_threshold)
    print()
    print("## Block-Majorization Scan")
    print()
    print(f"cohort threshold: R >= {near_threshold:.3f}")
    print(f"cohort records: {len(cohort)}")
    if len(cohort) < 2:
        return

    pairs = pair_indices(len(cohort), pair_samples=pair_samples, rng=rng)
    comparable = 0
    concentration_agrees = 0
    concentration_violations = []
    for left_index, right_index in pairs:
        left = cohort[left_index]
        right = cohort[right_index]
        left_majorizes = majorizes(left.block_term_shares, right.block_term_shares)
        right_majorizes = majorizes(right.block_term_shares, left.block_term_shares)
        if left_majorizes == right_majorizes:
            continue
        comparable += 1
        concentrated, diffuse = (left, right) if left_majorizes else (right, left)
        if concentrated.min_rho_ratio <= diffuse.min_rho_ratio:
            concentration_agrees += 1
        else:
            concentration_violations.append((concentrated, diffuse))

    print(f"pairs checked: {len(pairs)}")
    print(f"strict comparable pairs: {comparable}")
    if comparable == 0:
        return
    rate = concentration_agrees / comparable
    print(f"majorization agrees with lower/equal R: {concentration_agrees} ({rate:.1%})")
    print(f"violations: {len(concentration_violations)}")
    if not concentration_violations:
        return

    strongest = max(
        concentration_violations,
        key=lambda pair: pair[0].min_rho_ratio - pair[1].min_rho_ratio,
    )
    concentrated, diffuse = strongest
    print()
    print("| role | R | H | m | m*share | eff/m | word |")
    print("|---|---:|---:|---:|---:|---:|---|")
    for label, record in (("more concentrated", concentrated), ("more diffuse", diffuse)):
        print(
            f"| {label} | {record.min_rho_ratio:.6f} | {record.active_h_min:.3f} | "
            f"{record.local_minima} | {concentration(record):.2f} | "
            f"{effective_ratio(record):.2f} | `{as_word(record.word)}` |"
        )


def print_score_report(
    records: tuple[BridgeFrontierRecord, ...],
    *,
    ab_h: float,
) -> None:
    """Print correlations for candidate replacements/refinements of R."""
    print()
    print("## Score Comparison")
    print()
    score_specs = (
        ("R", lambda record: record.min_rho_ratio),
        ("-log10(1-R)", log_defect),
        ("H*/H*_AB", lambda record: normalized_bridge_score(record, ab_h=ab_h)),
    )
    feature_specs = (
        ("m*share", concentration),
        ("m*top2", top_two_concentration),
        ("eff/m", effective_ratio),
    )
    print("| score | feature | Pearson | Spearman |")
    print("|---|---|---:|---:|")
    for score_label, score_fn in score_specs:
        for feature_label, feature_fn in feature_specs:
            score_values = [score_fn(record) for record in records]
            feature_values = [feature_fn(record) for record in records]
            print(
                f"| {score_label} | {feature_label} | "
                f"{pearson(score_values, feature_values):.3f} | "
                f"{spearman(score_values, feature_values):.3f} |"
            )


def print_local_move_report(records: tuple[BridgeFrontierRecord, ...]) -> None:
    """Print local adjacent-swap relation between R and block diffuseness."""
    by_word = {record.word: record for record in records}
    increasing_edges = []
    decreasing_edges = []
    for record in records:
        for neighbor_word in adjacent_swap_neighbors(record.word):
            neighbor = by_word.get(neighbor_word)
            if neighbor is None or as_word(neighbor.word) <= as_word(record.word):
                continue
            if neighbor.min_rho_ratio == record.min_rho_ratio:
                continue
            lower, higher = (
                (record, neighbor)
                if record.min_rho_ratio < neighbor.min_rho_ratio
                else (neighbor, record)
            )
            delta_concentration = concentration(higher) - concentration(lower)
            delta_effective = effective_ratio(higher) - effective_ratio(lower)
            increasing_edges.append((lower, higher, delta_concentration, delta_effective))
            if delta_concentration < 0 and delta_effective > 0:
                decreasing_edges.append((lower, higher, delta_concentration, delta_effective))

    print()
    print("## Local Move Scan")
    print()
    print(f"strict R-increasing adjacent edges: {len(increasing_edges)}")
    if not increasing_edges:
        return
    print(
        "moves improving both diffuseness metrics: "
        f"{len(decreasing_edges)} ({len(decreasing_edges) / len(increasing_edges):.1%})"
    )
    print(
        "delta m*share range: "
        f"{format_range(range_summary(edge[2] for edge in increasing_edges), 3)}"
    )
    print(
        "delta eff/m range: "
        f"{format_range(range_summary(edge[3] for edge in increasing_edges), 3)}"
    )
    worst = max(increasing_edges, key=lambda edge: edge[2])
    best = min(increasing_edges, key=lambda edge: edge[2])
    print()
    print("| case | low R | high R | delta m*share | delta eff/m | low word | high word |")
    print("|---|---:|---:|---:|---:|---|---|")
    for label, edge in (("worst concentration increase", worst), ("best concentration drop", best)):
        lower, higher, delta_concentration, delta_effective = edge
        print(
            f"| {label} | {lower.min_rho_ratio:.6f} | {higher.min_rho_ratio:.6f} | "
            f"{delta_concentration:.3f} | {delta_effective:.3f} | "
            f"`{as_word(lower.word)}` | `{as_word(higher.word)}` |"
        )


def pearson(left: list[float], right: list[float]) -> float:
    """Return Pearson correlation."""
    left_mean = sum(left) / len(left)
    right_mean = sum(right) / len(right)
    numerator = sum(
        (left_value - left_mean) * (right_value - right_mean)
        for left_value, right_value in zip(left, right, strict=True)
    )
    left_norm = sqrt(sum((value - left_mean) ** 2 for value in left))
    right_norm = sqrt(sum((value - right_mean) ** 2 for value in right))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


def spearman(left: list[float], right: list[float]) -> float:
    """Return Spearman rank correlation with average ranks for ties."""
    return pearson(ranks(left), ranks(right))


def ranks(values: list[float]) -> list[float]:
    """Return average ranks."""
    ordered = sorted(enumerate(values), key=lambda item: item[1])
    result = [0.0] * len(values)
    index = 0
    while index < len(ordered):
        end = index + 1
        while end < len(ordered) and ordered[end][1] == ordered[index][1]:
            end += 1
        rank = (index + end - 1) / 2
        for original_index, _ in ordered[index:end]:
            result[original_index] = rank
        index = end
    return result


def pair_indices(
    count: int,
    *,
    pair_samples: int,
    rng: random.Random,
) -> tuple[tuple[int, int], ...]:
    """Return all or sampled unordered pair indices."""
    total_pairs = count * (count - 1) // 2
    if pair_samples <= 0 or pair_samples >= total_pairs:
        return tuple((left, right) for left in range(count) for right in range(left + 1, count))
    pairs: set[tuple[int, int]] = set()
    while len(pairs) < pair_samples:
        left, right = rng.sample(range(count), 2)
        if left > right:
            left, right = right, left
        pairs.add((left, right))
    return tuple(pairs)


def print_selected_reports(
    records: tuple[BridgeFrontierRecord, ...],
    *,
    args: argparse.Namespace,
    ab_h: float,
) -> None:
    """Print optional reports selected by CLI flags."""
    if args.anomaly_report:
        print_anomaly_report(records, top_fraction=args.top_fraction)
    if args.threshold is not None:
        print_threshold_report(records, threshold=args.threshold)
    if args.adversarial_report:
        if args.threshold is None:
            raise SystemExit("--adversarial-report requires --threshold")
        print_adversarial_report(
            records,
            threshold=args.threshold,
            near_threshold=args.near_threshold,
            top=args.top,
        )
    if args.majorization_report:
        print_majorization_report(
            records,
            near_threshold=args.near_threshold,
            pair_samples=args.pair_samples,
            rng=random.Random(args.seed),
        )
    if args.score_report:
        print_score_report(records, ab_h=ab_h)
    if args.local_move_report:
        print_local_move_report(records)


def main() -> None:
    """Run bridge-frontier probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(20, 13))
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260531)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--anomaly-report", action="store_true")
    parser.add_argument("--top-fraction", type=float, default=0.01)
    parser.add_argument(
        "--ab-shell-radius",
        type=int,
        default=-1,
        help="Use canonical swap shell around the AB word instead of random/exact necklaces.",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=None,
        help="Print direct high-frontier threshold diagnostics.",
    )
    parser.add_argument(
        "--adversarial-report",
        action="store_true",
        help="Print worst high-frontier cases for block-diffuseness metrics.",
    )
    parser.add_argument(
        "--majorization-report",
        action="store_true",
        help="Compare sorted Hercher block-share majorization against R.",
    )
    parser.add_argument(
        "--score-report",
        action="store_true",
        help="Compare R, log-defect, and normalized H scores against block metrics.",
    )
    parser.add_argument(
        "--local-move-report",
        action="store_true",
        help="Compare R-increasing adjacent swaps against block-diffuseness changes.",
    )
    parser.add_argument(
        "--pair-samples",
        type=int,
        default=0,
        help="Sample this many pairs for majorization; 0 checks all pairs.",
    )
    parser.add_argument("--near-threshold", type=float, default=0.8)
    parser.add_argument("--primitive-only", action="store_true")
    args = parser.parse_args()

    length, odd_steps = args.row
    if cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps)) <= 0:
        raise SystemExit("row must have positive denominator")
    if args.ab_shell_radius >= 0:
        words = ab_swap_shell_necklaces(
            length,
            odd_steps,
            radius=args.ab_shell_radius,
            samples=args.samples,
            rng=random.Random(args.seed),
        )
    elif args.samples > 0:
        words = sampled_necklaces(
            length,
            odd_steps,
            samples=args.samples,
            rng=random.Random(args.seed),
        )
    else:
        words = exact_necklaces(length, odd_steps, primitive_only=args.primitive_only)
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_min_rho = min_rho(ab_word)
    ab_h = active_bridge_metrics(ab_word)[0]
    records = tuple(record_for_word(word, ab_min_rho=ab_min_rho) for word in words)
    print_report(records, row=args.row, top=args.top)
    print_selected_reports(records, args=args, ab_h=ab_h)


if __name__ == "__main__":
    main()
