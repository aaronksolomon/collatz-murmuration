"""Exact small-row spike for entry-scale fixed-row counting.

This is a deliberately small prototype for the Lemma D entry-scale direction.
It enumerates manageable fixed rows, scores each word by its first visible
one-sided parity-cylinder entry, and reports how entry caps interact with
optional rooted-cylinder and low-loss filters.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
from dataclasses import dataclass
from math import comb, log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import all_words_with_u, parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, rotate
from tools.probe_window_visibility_measure import count_residue_lifts, visibility_lower_bound
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class EntryScaleRecord:
    """One fixed-row word with entry-scale and Haar-loss metrics."""

    word_int: int
    residue: int
    modulus: int
    lower_bound: int
    floor_entry: int
    entry_bits: float
    lower_bound_bits: float
    weighted_loss_bits: float
    floor_ratio: float
    cylinder_incoming: tuple[int, ...]
    cylinder_outgoing: tuple[int, ...]
    matches_cylinder: bool


@dataclass(frozen=True)
class EntryCapSummary:
    """One filter/cap summary row."""

    label: str
    cap_bits: int
    filter_words: int
    entry_words: int
    entry_share_of_filter: float
    entry_share_of_all: float
    starts: int
    start_density: float
    loss: tuple[float, float, float] | None
    floor: tuple[float, float, float] | None


@dataclass(frozen=True)
class DistributionSummary:
    """Entry-scale distribution for one filter."""

    label: str
    count: int
    entry_bits: tuple[float, float, float] | None
    lower_bound_bits: tuple[float, float, float] | None
    loss: tuple[float, float, float] | None
    floor: tuple[float, float, float] | None


@dataclass(frozen=True)
class CylinderKeySummary:
    """Summary for one rooted-cylinder key."""

    incoming: tuple[int, ...]
    outgoing: tuple[int, ...]
    words: int
    share: float
    entry_bits: tuple[float, float, float] | None
    cap_counts: tuple[int, ...]


def parse_bit_string(text: str) -> tuple[int, ...]:
    """Parse a binary string into a bit tuple."""
    if not text or any(character not in {"0", "1"} for character in text):
        raise argparse.ArgumentTypeError("bit strings must be nonempty 0/1 text")
    return tuple(int(character) for character in text)


def first_residue_lift_at_or_above(*, residue: int, modulus: int, lower: int) -> int:
    """Return the first integer ``>= lower`` in a residue class."""
    first_index = -(-(lower - residue) // modulus)
    return residue + first_index * modulus


def start_count_up_to(record: EntryScaleRecord, cap: int) -> int:
    """Count visible starts ``x`` with ``1 <= x <= cap`` realizing a record."""
    return count_residue_lifts(
        residue=record.residue,
        modulus=record.modulus,
        lower=max(1, record.lower_bound),
        upper=cap + 1,
    )


def matches_rooted_cylinder(
    word: tuple[int, ...],
    *,
    minimum_root: int,
    incoming: tuple[int, ...] | None,
    outgoing: tuple[int, ...] | None,
) -> bool:
    """Return whether a word matches the optional rooted two-sided cylinder."""
    if incoming is None and outgoing is None:
        return False
    if incoming is None or outgoing is None:
        raise ValueError("incoming and outgoing must be supplied together")
    rooted = rotate(word, minimum_root)
    return rooted[: len(outgoing)] == outgoing and rooted[-len(incoming) :] == incoming


def rooted_cylinder_key(
    word: tuple[int, ...],
    *,
    minimum_root: int,
    incoming_depth: int,
    outgoing_depth: int,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return the rooted incoming/outgoing cylinder key at chosen depths."""
    rooted = rotate(word, minimum_root)
    return rooted[-incoming_depth:], rooted[:outgoing_depth]


def score_word(
    word: tuple[int, ...],
    *,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    floor_value: int,
    incoming_depth: int = 2,
    outgoing_depth: int = 3,
    incoming: tuple[int, ...] | None = None,
    outgoing: tuple[int, ...] | None = None,
) -> EntryScaleRecord:
    """Score one fixed-row word for the entry-scale counter."""
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    residue = parity_cylinder_residue(word)
    modulus = 1 << len(word)
    lower_bound = visibility_lower_bound(word, floor_value=floor_value)
    cylinder_incoming, cylinder_outgoing = rooted_cylinder_key(
        word,
        minimum_root=profile.minimum_root,
        incoming_depth=incoming_depth,
        outgoing_depth=outgoing_depth,
    )
    floor_entry = first_residue_lift_at_or_above(
        residue=residue,
        modulus=modulus,
        lower=lower_bound,
    )
    return EntryScaleRecord(
        word_int=parity_vector_to_int(word),
        residue=residue,
        modulus=modulus,
        lower_bound=lower_bound,
        floor_entry=floor_entry,
        entry_bits=log2(floor_entry),
        lower_bound_bits=log2(lower_bound),
        weighted_loss_bits=profile.weighted_loss_bits,
        floor_ratio=2 ** (-profile.weighted_loss_bits),
        cylinder_incoming=cylinder_incoming,
        cylinder_outgoing=cylinder_outgoing,
        matches_cylinder=matches_rooted_cylinder(
            word,
            minimum_root=profile.minimum_root,
            incoming=incoming,
            outgoing=outgoing,
        ),
    )


def score_row(
    *,
    row: tuple[int, int],
    floor_value: int,
    incoming_depth: int = 2,
    outgoing_depth: int = 3,
    incoming: tuple[int, ...] | None = None,
    outgoing: tuple[int, ...] | None = None,
) -> tuple[EntryScaleRecord, ...]:
    """Score every word in an exactly enumerable row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    return tuple(
        score_word(
            word,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            floor_value=floor_value,
            incoming_depth=incoming_depth,
            outgoing_depth=outgoing_depth,
            incoming=incoming,
            outgoing=outgoing,
        )
        for word in all_words_with_u(*row)
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def triple(values: tuple[float, ...]) -> tuple[float, float, float] | None:
    """Return q50/q90/top for nonempty values."""
    if not values:
        return None
    return quantile(values, 0.5), quantile(values, 0.9), quantile(values, 1.0)


def record_filters(
    records: tuple[EntryScaleRecord, ...],
    *,
    max_losses: tuple[float, ...],
    include_cylinder: bool,
) -> tuple[tuple[str, tuple[EntryScaleRecord, ...]], ...]:
    """Return standard filter cohorts."""
    filters: list[tuple[str, tuple[EntryScaleRecord, ...]]] = [("all", records)]
    if include_cylinder:
        cylinder = tuple(record for record in records if record.matches_cylinder)
        filters.append(("cylinder", cylinder))
    for max_loss in max_losses:
        loss_records = tuple(record for record in records if record.weighted_loss_bits <= max_loss)
        filters.append((f"loss<={max_loss:g}", loss_records))
        if include_cylinder:
            filters.append(
                (
                    f"cylinder & loss<={max_loss:g}",
                    tuple(record for record in loss_records if record.matches_cylinder),
                )
            )
    return tuple(filters)


def distribution_summary(
    label: str,
    records: tuple[EntryScaleRecord, ...],
) -> DistributionSummary:
    """Return entry/loss/floor distribution for one filter."""
    return DistributionSummary(
        label=label,
        count=len(records),
        entry_bits=triple(tuple(record.entry_bits for record in records)),
        lower_bound_bits=triple(tuple(record.lower_bound_bits for record in records)),
        loss=triple(tuple(record.weighted_loss_bits for record in records)),
        floor=triple(tuple(record.floor_ratio for record in records)),
    )


def cap_summary(
    label: str,
    records: tuple[EntryScaleRecord, ...],
    *,
    cap_bits: int,
    total_words: int,
) -> EntryCapSummary:
    """Return one entry-cap summary for one filter."""
    cap = 1 << cap_bits
    selected = tuple(record for record in records if record.floor_entry <= cap)
    starts = sum(start_count_up_to(record, cap) for record in selected)
    return EntryCapSummary(
        label=label,
        cap_bits=cap_bits,
        filter_words=len(records),
        entry_words=len(selected),
        entry_share_of_filter=len(selected) / len(records) if records else 0.0,
        entry_share_of_all=len(selected) / total_words if total_words else 0.0,
        starts=starts,
        start_density=starts / cap if cap else 0.0,
        loss=triple(tuple(record.weighted_loss_bits for record in selected)),
        floor=triple(tuple(record.floor_ratio for record in selected)),
    )


def build_distribution_summaries(
    filters: tuple[tuple[str, tuple[EntryScaleRecord, ...]], ...],
) -> tuple[DistributionSummary, ...]:
    """Build entry-distribution summaries for all filters."""
    return tuple(distribution_summary(label, records) for label, records in filters)


def build_cap_summaries(
    filters: tuple[tuple[str, tuple[EntryScaleRecord, ...]], ...],
    *,
    entry_bits: tuple[int, ...],
    total_words: int,
) -> tuple[EntryCapSummary, ...]:
    """Build cap summaries for all filters and entry caps."""
    return tuple(
        cap_summary(label, records, cap_bits=cap_bits, total_words=total_words)
        for label, records in filters
        for cap_bits in entry_bits
    )


def build_cylinder_summaries(
    records: tuple[EntryScaleRecord, ...],
    *,
    entry_bits: tuple[int, ...],
    limit: int,
) -> tuple[CylinderKeySummary, ...]:
    """Return most common rooted-cylinder keys."""
    grouped: dict[tuple[tuple[int, ...], tuple[int, ...]], list[EntryScaleRecord]] = {}
    for record in records:
        grouped.setdefault((record.cylinder_incoming, record.cylinder_outgoing), []).append(record)
    summaries = []
    for (incoming, outgoing), group in grouped.items():
        group_records = tuple(group)
        summaries.append(
            CylinderKeySummary(
                incoming=incoming,
                outgoing=outgoing,
                words=len(group_records),
                share=len(group_records) / len(records) if records else 0.0,
                entry_bits=triple(tuple(record.entry_bits for record in group_records)),
                cap_counts=tuple(
                    sum(1 for record in group_records if record.floor_entry <= (1 << cap_bits))
                    for cap_bits in entry_bits
                ),
            )
        )
    return tuple(sorted(summaries, key=lambda summary: summary.words, reverse=True)[:limit])


def format_triple(values: tuple[float, float, float] | None, *, digits: int = 3) -> str:
    """Format an optional q50/q90/top triple."""
    if values is None:
        return "-"
    return f"{values[0]:.{digits}f}/{values[1]:.{digits}f}/{values[2]:.{digits}f}"


def print_report(
    *,
    row: tuple[int, int],
    floor_bits: int,
    exact_words: int,
    incoming: tuple[int, ...] | None,
    outgoing: tuple[int, ...] | None,
    incoming_depth: int,
    outgoing_depth: int,
    distributions: tuple[DistributionSummary, ...],
    cylinder_summaries: tuple[CylinderKeySummary, ...],
    entry_bits: tuple[int, ...],
    caps: tuple[EntryCapSummary, ...],
) -> None:
    """Print a markdown entry-scale counter report."""
    print("# Entry-Scale Counter Spike")
    print()
    print(f"row: `{row}`")
    print(f"exact fixed-row words: `{exact_words}`")
    print(f"visibility floor: `2^{floor_bits}`")
    print(f"rooted-cylinder depths: incoming `{incoming_depth}`, outgoing `{outgoing_depth}`")
    if incoming is not None and outgoing is not None:
        incoming_text = "".join(map(str, incoming))
        outgoing_text = "".join(map(str, outgoing))
        print(f"rooted cylinder: incoming `{incoming_text}`, outgoing `{outgoing_text}`")
    print()
    print("## Entry Distribution")
    print()
    print(
        "| filter | words | entry bits q50/q90/top | lower-bound bits q50/q90/top | "
        "loss q50/q90/top | floor q50/q90/top |"
    )
    print("|---|---:|---:|---:|---:|---:|")
    for summary in distributions:
        print(
            f"| {summary.label} | {summary.count} | "
            f"{format_triple(summary.entry_bits)} | "
            f"{format_triple(summary.lower_bound_bits)} | "
            f"{format_triple(summary.loss)} | "
            f"{format_triple(summary.floor)} |"
        )
    print()
    print("## Top Rooted Cylinders")
    print()
    cap_header = " | ".join(f"entry<={cap_bits}" for cap_bits in entry_bits)
    print(
        "| incoming | outgoing | words | share | entry bits q50/q90/top | "
        f"{cap_header} |"
    )
    print("|---|---|---:|---:|---:|" + "---:|" * len(entry_bits))
    for summary in cylinder_summaries:
        incoming_text = "".join(map(str, summary.incoming))
        outgoing_text = "".join(map(str, summary.outgoing))
        cap_text = " | ".join(str(count) for count in summary.cap_counts)
        print(
            f"| `{incoming_text}` | `{outgoing_text}` | {summary.words} | "
            f"{summary.share:.6g} | {format_triple(summary.entry_bits)} | {cap_text} |"
        )
    print()
    print("## Entry Cap Counts")
    print()
    print(
        "| filter | cap bits | filter words | entry words | entry/filter | "
        "entry/all | starts <= cap | start density | loss q50/q90/top | floor q50/q90/top |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in caps:
        print(
            f"| {summary.label} | {summary.cap_bits} | {summary.filter_words} | "
            f"{summary.entry_words} | {summary.entry_share_of_filter:.6g} | "
            f"{summary.entry_share_of_all:.6g} | {summary.starts} | "
            f"{summary.start_density:.6g} | {format_triple(summary.loss)} | "
            f"{format_triple(summary.floor)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(20, 12))
    parser.add_argument("--floor-bits", type=int, default=0)
    parser.add_argument("--entry-bits", type=int, action="append")
    parser.add_argument("--max-loss", type=float, action="append")
    parser.add_argument("--incoming", type=parse_bit_string)
    parser.add_argument("--outgoing", type=parse_bit_string)
    parser.add_argument("--incoming-depth", type=int, default=2)
    parser.add_argument("--outgoing-depth", type=int, default=3)
    parser.add_argument("--top-cylinders", type=int, default=8)
    parser.add_argument("--exact-limit", type=int, default=200_000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.floor_bits < 0:
        raise SystemExit("--floor-bits must be nonnegative")
    if (args.incoming is None) != (args.outgoing is None):
        raise SystemExit("--incoming and --outgoing must be supplied together")
    if args.incoming_depth <= 0 or args.outgoing_depth <= 0:
        raise SystemExit("--incoming-depth and --outgoing-depth must be positive")
    if args.top_cylinders < 0:
        raise SystemExit("--top-cylinders must be nonnegative")
    incoming_depth = len(args.incoming) if args.incoming is not None else args.incoming_depth
    outgoing_depth = len(args.outgoing) if args.outgoing is not None else args.outgoing_depth
    exact_words = comb(*args.row)
    if exact_words > args.exact_limit:
        raise SystemExit(
            f"row has {exact_words} words; raise --exact-limit only for intentional exact spikes"
        )

    default_entry_bits = [args.row[0] // 2, args.row[0], args.row[0] + 2]
    entry_bits = tuple(sorted(set(args.entry_bits or default_entry_bits)))
    max_losses = tuple(sorted(set(args.max_loss or [2.0, 3.0])))
    records = score_row(
        row=args.row,
        floor_value=1 << args.floor_bits,
        incoming_depth=incoming_depth,
        outgoing_depth=outgoing_depth,
        incoming=args.incoming,
        outgoing=args.outgoing,
    )
    filters = record_filters(
        records,
        max_losses=max_losses,
        include_cylinder=args.incoming is not None,
    )
    distributions = build_distribution_summaries(filters)
    cylinder_summaries = build_cylinder_summaries(
        records,
        entry_bits=entry_bits,
        limit=args.top_cylinders,
    )
    caps = build_cap_summaries(filters, entry_bits=entry_bits, total_words=len(records))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(
                row=args.row,
                floor_bits=args.floor_bits,
                exact_words=exact_words,
                incoming=args.incoming,
                outgoing=args.outgoing,
                incoming_depth=incoming_depth,
                outgoing_depth=outgoing_depth,
                distributions=distributions,
                cylinder_summaries=cylinder_summaries,
                entry_bits=entry_bits,
                caps=caps,
            )
        print(f"wrote report: {args.output}")
    else:
        print_report(
            row=args.row,
            floor_bits=args.floor_bits,
            exact_words=exact_words,
            incoming=args.incoming,
            outgoing=args.outgoing,
            incoming_depth=incoming_depth,
            outgoing_depth=outgoing_depth,
            distributions=distributions,
            cylinder_summaries=cylinder_summaries,
            entry_bits=entry_bits,
            caps=caps,
        )


if __name__ == "__main__":
    main()
