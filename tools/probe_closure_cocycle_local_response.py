"""Probe local AB-neighborhood response of the closure-cocycle variable ``K_j``.

This is a targeted falsification probe for
``docs/research/step3-closure-cocycle-proof-sequence.md``.  It verifies the
exact closure identities while scoring AB, H2 moves, and optional random
fixed-row controls by:

- AB-normalized lower-envelope floor;
- Green floor loss;
- best base-lift closure precision ``-log2 |K_j|``;
- best low-entry closure precision under a cap ``R_j < 2^B``.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import sys
import time
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite, log2
from pathlib import Path
from statistics import median

import matplotlib.pyplot as plt

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile, h2_moves_from_ab
from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import cycle_denominator, uniform_ab_parity_vector
from tools.probe_supply_green_frontier import green_features
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_weighted_recovery_profiles import random_swaps
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class ClosureRoot:
    """Closure-cocycle observables for one rooted word."""

    root: int
    residue: int
    kappa: int
    k_value: Fraction
    k_bits: float
    phase_bits: float
    return_bits: float

    @property
    def residue_bits(self) -> float:
        """Return log2 residue, with zero mapped to negative infinity."""
        return float("-inf") if self.residue <= 0 else log2(self.residue)


@dataclass(frozen=True)
class ProbeRecord:
    """One scored AB-local or control word."""

    row: tuple[int, int]
    cap_bits: int
    group: str
    source: str
    removed_one: int | None
    inserted_one: int | None
    floor_ratio: float
    green_loss_bits: float
    best_all_k_bits: float
    best_all_root: int
    best_all_residue_bits: float
    best_low_k_bits: float | None
    best_low_root: int | None
    best_low_residue_bits: float | None
    low_entry_root_count: int
    min_entry_bits: float
    min_entry_root: int | None
    best_phase_bits: float
    best_return_bits: float
    max_identity_residual: int
    word: tuple[int, ...]


def rotate(word: tuple[int, ...], root: int) -> tuple[int, ...]:
    """Return cyclic rotation rooted at ``root``."""
    return word[root:] + word[:root]


def log2_fraction(value: Fraction) -> float:
    """Return base-2 logarithm of a positive fraction."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value.numerator) - log2(value.denominator)


def bits_for_abs_fraction(value: Fraction) -> float:
    """Return ``-log2(abs(value))`` with exact zero mapped to infinity."""
    if value == 0:
        return float("inf")
    return -log2_fraction(abs(value))


def phase_bits_from_gap(gap_over_modulus: Fraction) -> float:
    """Return ``-log2(dist(gap_over_modulus, Z))``."""
    distance = abs(gap_over_modulus)
    distance -= distance.numerator // distance.denominator
    if distance > Fraction(1, 2):
        distance = 1 - distance
    return float("inf") if distance == 0 else -log2_fraction(distance)


def return_bits_for_base(start: int, terminal: int) -> float:
    """Return base-lift endpoint return bits."""
    if start <= 0 or terminal <= 0:
        return float("-inf")
    gap = abs(terminal - start)
    if gap == 0:
        return float("inf")
    return log2(min(start, terminal)) - log2(gap)


def branch_residue(residue: int, bit: int) -> int:
    """Return one-step branch image of a residue."""
    return residue // 2 if bit == 0 else (3 * residue + 1) // 2


def validate_kappa_range(*, bit: int, kappa: int) -> None:
    """Assert that a carry/source term lies in the expected branch range."""
    if bit == 0 and kappa not in {0, 1}:
        raise AssertionError("zero-branch kappa range failed")
    if bit == 1 and kappa not in {-2, -1, 0, 1}:
        raise AssertionError("one-branch kappa range failed")


def closure_root_record(
    *,
    root: int,
    bit: int,
    profile,
    residues: tuple[int, ...],
    modulus: int,
    half_modulus: int,
    denominator: int,
    odd_steps: int,
) -> ClosureRoot:
    """Return one exact rooted closure record, asserting all identities."""
    next_root = (root + 1) % len(residues)
    fixed = profile.fixed_points[root]
    next_fixed = profile.fixed_points[next_root]
    fixed_numerator = fixed * denominator
    if fixed_numerator.denominator != 1:
        raise AssertionError("fixed coordinate numerator is not integral")
    rho = fixed_numerator.numerator
    error = rho - denominator * residues[root]
    k_value = Fraction(-2 * error, modulus * modulus)
    g_value = Fraction(residues[root], half_modulus) - fixed / half_modulus
    if k_value != Fraction(denominator, modulus) * g_value:
        raise AssertionError("K_j identity failed")

    branch_fixed = Fraction(1 + 2 * bit, 2) * fixed + Fraction(bit, 2)
    if branch_fixed != next_fixed:
        raise AssertionError("fixed-coordinate recurrence failed")

    next_branch_residue = branch_residue(residues[root], bit)
    if (residues[next_root] - next_branch_residue) % half_modulus:
        raise AssertionError("residue transition failed")
    kappa = (residues[next_root] - next_branch_residue) // half_modulus
    validate_kappa_range(bit=bit, kappa=kappa)

    next_g = Fraction(residues[next_root], half_modulus) - next_fixed / half_modulus
    if next_g != Fraction(1 + 2 * bit, 2) * g_value + kappa:
        raise AssertionError("closure-gap recurrence failed")

    terminal = (3**odd_steps * residues[root] + rho) // modulus
    if Fraction(terminal - residues[root]) != Fraction(error, modulus):
        raise AssertionError("base-lift return-error identity failed")
    if Fraction(terminal - residues[root]) != -half_modulus * k_value:
        raise AssertionError("K_j endpoint identity failed")

    phase_bits = phase_bits_from_gap((fixed - residues[root]) / modulus)
    if phase_bits != phase_bits_from_gap(g_value / 2):
        raise AssertionError("phase projection identity failed")

    return ClosureRoot(
        root=root,
        residue=residues[root],
        kappa=kappa,
        k_value=k_value,
        k_bits=bits_for_abs_fraction(k_value),
        phase_bits=phase_bits,
        return_bits=return_bits_for_base(residues[root], terminal),
    )


def closure_roots(word: tuple[int, ...]) -> tuple[ClosureRoot, ...]:
    """Return exact closure-cocycle observables over all roots.

    The function asserts the identities that define the new proof sequence.
    Any failure indicates an indexing or normalization bug.
    """
    profile = cyclic_cocycle_profile(word)
    length, odd_steps = profile.row
    modulus = 1 << length
    half_modulus = 1 << (length - 1)
    denominator = modulus - 3**odd_steps
    residues = tuple(parity_cylinder_residue(rotate(word, root)) for root in range(length))
    return tuple(
        closure_root_record(
            root=root,
            bit=bit,
            profile=profile,
            residues=residues,
            modulus=modulus,
            half_modulus=half_modulus,
            denominator=denominator,
            odd_steps=odd_steps,
        )
        for root, bit in enumerate(word)
    )


def best_root(roots: tuple[ClosureRoot, ...]) -> ClosureRoot:
    """Return root with smallest base-lift closure error."""
    return max(roots, key=lambda item: (item.k_bits, -item.residue_bits, -item.root))


def best_low_entry_root(
    roots: tuple[ClosureRoot, ...],
    *,
    cap_bits: int,
) -> ClosureRoot | None:
    """Return best closure root with ``0 < R_j < 2^B``."""
    cap = 1 << cap_bits
    candidates = tuple(root for root in roots if 0 < root.residue < cap)
    if not candidates:
        return None
    return best_root(candidates)


def min_positive_entry_root(roots: tuple[ClosureRoot, ...]) -> ClosureRoot | None:
    """Return root with smallest positive cylinder residue."""
    candidates = tuple(root for root in roots if root.residue > 0)
    if not candidates:
        return None
    return min(candidates, key=lambda item: (item.residue_bits, item.root))


def score_word(
    *,
    row: tuple[int, int],
    cap_bits: int,
    group: str,
    source: str,
    word: tuple[int, ...],
    ab_weight: float,
    ab_profile,
    removed_one: int | None = None,
    inserted_one: int | None = None,
) -> ProbeRecord:
    """Score one word for local closure-response analysis."""
    roots = closure_roots(word)
    all_best = best_root(roots)
    low_best = best_low_entry_root(roots, cap_bits=cap_bits)
    min_entry = min_positive_entry_root(roots)
    green_loss, _active_loss, _min_defect, _well_distance, _well_fraction = green_features(
        word,
        ab_profile=ab_profile,
    )
    floor_ratio = minimum_reciprocal_prefix_weight(word) / ab_weight
    return ProbeRecord(
        row=row,
        cap_bits=cap_bits,
        group=group,
        source=source,
        removed_one=removed_one,
        inserted_one=inserted_one,
        floor_ratio=floor_ratio,
        green_loss_bits=green_loss,
        best_all_k_bits=all_best.k_bits,
        best_all_root=all_best.root,
        best_all_residue_bits=all_best.residue_bits,
        best_low_k_bits=None if low_best is None else low_best.k_bits,
        best_low_root=None if low_best is None else low_best.root,
        best_low_residue_bits=None if low_best is None else low_best.residue_bits,
        low_entry_root_count=sum(1 for root in roots if 0 < root.residue < (1 << cap_bits)),
        min_entry_bits=float("nan") if min_entry is None else min_entry.residue_bits,
        min_entry_root=None if min_entry is None else min_entry.root,
        best_phase_bits=max(root.phase_bits for root in roots),
        best_return_bits=max(root.return_bits for root in roots),
        max_identity_residual=0,
        word=word,
    )


def finite_profile(values: tuple[float, ...]) -> tuple[float, float, float]:
    """Return q50/q90/top over finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"))
    ordered = sorted(finite)
    return (
        median(ordered),
        ordered[round(0.9 * (len(ordered) - 1))],
        ordered[-1],
    )


def lower_profile(values: tuple[float, ...]) -> tuple[float, float, float]:
    """Return min/q10/q50 over finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"))
    ordered = sorted(finite)
    return (
        ordered[0],
        ordered[round(0.1 * (len(ordered) - 1))],
        median(ordered),
    )


def optional_float(value: float | None) -> str:
    """Format optional float for CSV."""
    if value is None:
        return ""
    return f"{value:.17g}"


def write_records(path: Path, records: tuple[ProbeRecord, ...]) -> None:
    """Write record CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "group",
        "source",
        "removed_one",
        "inserted_one",
        "floor_ratio",
        "green_loss_bits",
        "best_all_k_bits",
        "best_all_root",
        "best_all_residue_bits",
        "best_low_k_bits",
        "best_low_root",
        "best_low_residue_bits",
        "low_entry_root_count",
        "min_entry_bits",
        "min_entry_root",
        "best_phase_bits",
        "best_return_bits",
        "max_identity_residual",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(
                (
                    record.row[0],
                    record.row[1],
                    record.cap_bits,
                    record.group,
                    record.source,
                    "" if record.removed_one is None else record.removed_one,
                    "" if record.inserted_one is None else record.inserted_one,
                    f"{record.floor_ratio:.17g}",
                    f"{record.green_loss_bits:.17g}",
                    f"{record.best_all_k_bits:.17g}",
                    record.best_all_root,
                    f"{record.best_all_residue_bits:.17g}",
                    optional_float(record.best_low_k_bits),
                    "" if record.best_low_root is None else record.best_low_root,
                    optional_float(record.best_low_residue_bits),
                    record.low_entry_root_count,
                    f"{record.min_entry_bits:.17g}",
                    "" if record.min_entry_root is None else record.min_entry_root,
                    f"{record.best_phase_bits:.17g}",
                    f"{record.best_return_bits:.17g}",
                    record.max_identity_residual,
                )
            )


def word_from_text(text: str) -> tuple[int, ...]:
    """Parse a compact bit-string word."""
    if not text or any(character not in {"0", "1"} for character in text):
        raise ValueError("word must be a nonempty string of 0/1 bits")
    return tuple(int(character) for character in text)


def read_word_csvs(
    paths: tuple[Path, ...],
    *,
    group: str,
) -> tuple[tuple[tuple[int, int], str, str, tuple[int, ...]], ...]:
    """Read imported word sources from CSVs with length/odd_steps/word columns."""
    imported = []
    for path in paths:
        with path.open(newline="") as handle:
            for index, row in enumerate(csv.DictReader(handle)):
                text = row.get("word", "").strip()
                if not text:
                    continue
                word = word_from_text(text)
                target = (int(row["length"]), int(row["odd_steps"]))
                if len(word) != target[0] or sum(word) != target[1]:
                    continue
                source = row.get("source") or row.get("start") or str(index)
                imported.append((target, group, f"{path.stem}:{source}", word))
    return tuple(imported)


def write_summary(path: Path, records: tuple[ProbeRecord, ...]) -> None:
    """Write group summary CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "group",
        "count",
        "floor_q50",
        "floor_q90",
        "floor_top",
        "green_q50",
        "green_q90",
        "green_top",
        "all_k_q50",
        "all_k_q90",
        "all_k_top",
        "low_k_q50",
        "low_k_q90",
        "low_k_top",
        "min_entry_min",
        "min_entry_q10",
        "min_entry_q50",
        "low_entry_records",
    ]
    rows = sorted({(record.row, record.cap_bits, record.group) for record in records})
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for row, cap_bits, group in rows:
            selected = tuple(
                record
                for record in records
                if record.row == row and record.cap_bits == cap_bits and record.group == group
            )
            low_values = tuple(
                record.best_low_k_bits for record in selected if record.best_low_k_bits is not None
            )
            writer.writerow(
                (
                    row[0],
                    row[1],
                    cap_bits,
                    group,
                    len(selected),
                    *[
                        f"{value:.17g}"
                        for value in finite_profile(tuple(r.floor_ratio for r in selected))
                    ],
                    *[
                        f"{value:.17g}"
                        for value in finite_profile(tuple(r.green_loss_bits for r in selected))
                    ],
                    *[
                        f"{value:.17g}"
                        for value in finite_profile(tuple(r.best_all_k_bits for r in selected))
                    ],
                    *[f"{value:.17g}" for value in finite_profile(low_values)],
                    *[
                        f"{value:.17g}"
                        for value in lower_profile(tuple(r.min_entry_bits for r in selected))
                    ],
                    sum(1 for record in selected if record.best_low_k_bits is not None),
                )
            )


def print_summary(records: tuple[ProbeRecord, ...]) -> None:
    """Print compact markdown summary."""
    print("# Closure-Cocycle Local Response")
    print()
    print(
        "| row | cap | group | count | floor q50/q90/top | Green q50/q90/top | "
        "all Kbits q50/q90/top | low-entry Kbits q50/q90/top | "
        "min entry bits min/q10/q50 | low-entry records |"
    )
    print("|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|")
    rows = sorted({(record.row, record.cap_bits, record.group) for record in records})
    for row, cap_bits, group in rows:
        selected = tuple(
            record
            for record in records
            if record.row == row and record.cap_bits == cap_bits and record.group == group
        )
        low_values = tuple(
            record.best_low_k_bits for record in selected if record.best_low_k_bits is not None
        )
        print(
            f"| ({row[0]},{row[1]}) | {cap_bits} | `{group}` | {len(selected)} | "
            f"{format_profile(finite_profile(tuple(r.floor_ratio for r in selected)))} | "
            f"{format_profile(finite_profile(tuple(r.green_loss_bits for r in selected)))} | "
            f"{format_profile(finite_profile(tuple(r.best_all_k_bits for r in selected)))} | "
            f"{format_profile(finite_profile(low_values))} | "
            f"{format_profile(lower_profile(tuple(r.min_entry_bits for r in selected)))} | "
            f"{sum(1 for record in selected if record.best_low_k_bits is not None)} |"
        )

    ranked = sorted(
        records,
        key=lambda record: (
            record.best_low_k_bits
            if record.best_low_k_bits is not None
            else record.best_all_k_bits,
            record.low_entry_root_count,
            record.floor_ratio,
            -record.green_loss_bits,
        ),
        reverse=True,
    )[:12]
    print()
    print("## Top Closure Candidates")
    print()
    print(
        "| rank | row | group | source | floor | Green | low Kbits | low root/bits | "
        "all Kbits | all root bits | min entry bits |"
    )
    print("|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(ranked, start=1):
        low_bits = "-" if record.best_low_k_bits is None else f"{record.best_low_k_bits:.3f}"
        low_root = (
            "-"
            if record.best_low_root is None
            else f"{record.best_low_root}/{record.best_low_residue_bits:.1f}"
        )
        print(
            f"| {rank} | ({record.row[0]},{record.row[1]}) | `{record.group}` | "
            f"`{record.source}` | {record.floor_ratio:.3f} | {record.green_loss_bits:.3f} | "
            f"{low_bits} | {low_root} | {record.best_all_k_bits:.3f} | "
            f"{record.best_all_residue_bits:.1f} | {record.min_entry_bits:.1f} |"
        )


def format_profile(values: tuple[float, float, float]) -> str:
    """Format q50/q90/top tuple."""
    return "/".join("-" if not isfinite(value) else f"{value:.3f}" for value in values)


def render_plot(records: tuple[ProbeRecord, ...], *, output: Path) -> None:
    """Render compact scatter panels for closure response."""
    output.parent.mkdir(parents=True, exist_ok=True)
    rows = tuple(sorted({record.row for record in records}))
    colors = {"ab": "#000000", "h2": "#D55E00", "random": "#009E73"}
    markers = {"ab": "X", "h2": "o", "random": "s"}
    extra_groups = tuple(
        group
        for group in sorted({record.group for record in records})
        if group not in {"ab", "h2", "random"}
    )
    ordered_groups = (*extra_groups, "h2", "random", "ab")
    fallback_colors = plt.get_cmap("tab10").colors
    fig, axes = plt.subplots(len(rows), 3, figsize=(15, 4.2 * len(rows)), squeeze=False)
    fig.suptitle("Closure-Cocycle Local Response", fontsize=14)
    for row_index, row in enumerate(rows):
        selected_row = tuple(record for record in records if record.row == row)
        panels = (
            ("min entry bits", "AB floor ratio", "min_entry_bits", "floor_ratio"),
            ("best K bits", "AB floor ratio", "best_all_k_bits", "floor_ratio"),
            ("best K bits", "Green loss bits", "best_all_k_bits", "green_loss_bits"),
        )
        for ax, (xlabel, ylabel, x_attr, y_attr) in zip(axes[row_index], panels, strict=True):
            for group_index, group in enumerate(ordered_groups):
                selected = tuple(record for record in selected_row if record.group == group)
                xs = [getattr(record, x_attr) for record in selected]
                ys = [getattr(record, y_attr) for record in selected]
                pairs = [
                    (x, y) for x, y in zip(xs, ys, strict=True) if x is not None and y is not None
                ]
                if not pairs:
                    continue
                ax.scatter(
                    [x for x, _y in pairs],
                    [y for _x, y in pairs],
                    color=colors.get(group, fallback_colors[group_index % len(fallback_colors)]),
                    marker=markers.get(group, "o"),
                    s=80 if group == "ab" else 24,
                    alpha=0.85 if group == "ab" else 0.45,
                    edgecolors="#222222" if group == "ab" else "none",
                    label=group,
                )
            ax.set_title(f"row ({row[0]},{row[1]})")
            ax.set_xlabel(xlabel)
            ax.set_ylabel(ylabel)
            if x_attr == "min_entry_bits":
                cap_bits = selected_row[0].cap_bits
                ax.axvline(cap_bits, color="#666666", linestyle="--", linewidth=1)
            ax.grid(alpha=0.25)
        axes[row_index][0].legend(fontsize=8, loc="best")
    fig.tight_layout()
    fig.savefig(output, dpi=180)
    print(f"wrote plot: {output}")


def generated_records(
    row: tuple[int, int],
    *,
    cap_bits: int,
    max_h2: int | None,
    skip_h2: bool,
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    imported_sources: tuple[tuple[tuple[int, int], str, str, tuple[int, ...]], ...],
    seed: int,
    progress_every: int,
) -> tuple[ProbeRecord, ...]:
    """Generate and score AB-local and random controls for one row."""
    if cycle_denominator(uniform_ab_parity_vector(*row)) <= 0:
        raise SystemExit(f"row {row} must have positive denominator")
    rng = random.Random(seed)
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    sources = build_sources(
        row,
        ab_word=ab_word,
        imported_sources=imported_sources,
        skip_h2=skip_h2,
        max_h2=max_h2,
        swap_depths=swap_depths,
        samples_per_depth=samples_per_depth,
        random_samples=random_samples,
        rng=rng,
    )

    records = []
    started = time.monotonic()
    for seen, (group, source, word, removed, inserted) in enumerate(sources, start=1):
        records.append(
            score_word(
                row=row,
                cap_bits=cap_bits,
                group=group,
                source=source,
                word=word,
                ab_weight=ab_weight,
                ab_profile=ab_profile,
                removed_one=removed,
                inserted_one=inserted,
            )
        )
        if progress_every and seen % progress_every == 0:
            elapsed = max(time.monotonic() - started, 1e-9)
            rate = seen / elapsed
            eta = (len(sources) - seen) / rate if rate else float("inf")
            best_low = max(
                (
                    record.best_low_k_bits
                    for record in records
                    if record.best_low_k_bits is not None
                ),
                default=float("nan"),
            )
            print(
                f"[progress row=({row[0]},{row[1]})] seen={seen}/{len(sources)} "
                f"best_low_kbits={best_low:.3f} rate={rate:.1f}/s eta={eta:.1f}s",
                file=sys.stderr,
                flush=True,
            )
    return tuple(records)


def build_sources(
    row: tuple[int, int],
    *,
    ab_word: tuple[int, ...],
    imported_sources: tuple[tuple[tuple[int, int], str, str, tuple[int, ...]], ...],
    skip_h2: bool,
    max_h2: int | None,
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    rng: random.Random,
) -> list[tuple[str, str, tuple[int, ...], int | None, int | None]]:
    """Build word sources for one row."""
    sources: list[tuple[str, str, tuple[int, ...], int | None, int | None]] = [
        ("ab", "ab", ab_word, None, None)
    ]
    for target_row, group, source, word in imported_sources:
        if target_row == row:
            sources.append((group, source, word, None, None))
    h2_moves = [] if skip_h2 else list(h2_moves_from_ab(*row))
    if max_h2 is not None and len(h2_moves) > max_h2:
        h2_moves = rng.sample(h2_moves, max_h2)
    for move in h2_moves:
        sources.append(
            (
                "h2",
                f"h2:{move.removed_one}->{move.inserted_one}",
                move.word,
                move.removed_one,
                move.inserted_one,
            )
        )
    for depth in swap_depths:
        for index, word in enumerate(
            random_swaps(ab_word, depth=depth, samples=samples_per_depth, rng=rng)
        ):
            sources.append(
                (
                    f"swap-{depth}",
                    f"swap-{depth}:{index}",
                    word,
                    None,
                    None,
                )
            )
    for index in range(random_samples):
        sources.append(
            (
                "random",
                f"random:{index}",
                random_fixed_row_word(row, rng),
                None,
                None,
            )
        )

    return sources


def main() -> None:
    """Run the local response probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--cap-bits", type=int, required=True)
    parser.add_argument("--max-h2", type=int)
    parser.add_argument("--skip-h2", action="store_true")
    parser.add_argument("--swap-depth", action="append", type=int)
    parser.add_argument("--samples-per-depth", type=int, default=0)
    parser.add_argument("--random-samples", type=int, default=0)
    parser.add_argument("--word-csv", action="append", type=Path)
    parser.add_argument("--word-group", default="csv")
    parser.add_argument("--seed", type=int, default=20260616)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--summary-csv", type=Path)
    parser.add_argument("--plot", type=Path)
    args = parser.parse_args()
    if args.cap_bits <= 0:
        raise SystemExit("--cap-bits must be positive")
    if args.max_h2 is not None and args.max_h2 <= 0:
        raise SystemExit("--max-h2 must be positive")
    if args.swap_depth and any(depth <= 0 for depth in args.swap_depth):
        raise SystemExit("--swap-depth values must be positive")
    if args.samples_per_depth < 0:
        raise SystemExit("--samples-per-depth must be nonnegative")
    if args.random_samples < 0:
        raise SystemExit("--random-samples must be nonnegative")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")

    records = tuple(
        record
        for row in args.row
        for record in generated_records(
            row,
            cap_bits=args.cap_bits,
            max_h2=args.max_h2,
            skip_h2=args.skip_h2,
            swap_depths=tuple(dict.fromkeys(args.swap_depth or ())),
            samples_per_depth=args.samples_per_depth,
            random_samples=args.random_samples,
            imported_sources=read_word_csvs(tuple(args.word_csv or ()), group=args.word_group),
            seed=args.seed,
            progress_every=args.progress_every,
        )
    )
    print_summary(records)
    if args.record_csv is not None:
        write_records(args.record_csv, records)
        print(f"wrote records: {args.record_csv}")
    if args.summary_csv is not None:
        write_summary(args.summary_csv, records)
        print(f"wrote summary: {args.summary_csv}")
    if args.plot is not None:
        render_plot(records, output=args.plot)


if __name__ == "__main__":
    main()
