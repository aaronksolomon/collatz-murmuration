"""Probe two-contact eliminated numerators for the L5 hard-band route.

For a contact ``i`` and entrance ``B``, write the cyclic transport

    q_B = (3^o q_i + c_i) / 2^ell.

In the singleton branch ``q_B = r_2(s)``.  The transported hard-window
numerator is

    Gamma_i = 3^o rho^A_i - D(2^ell r_2(s) - c_i).

If two contacts ``i,j`` are both hard-window small, eliminate the singleton
phase:

    Xi_ij = 2^ell_j Gamma_i - 2^ell_i Gamma_j.

This script is diagnostic only.  Existing CSVs do not populate the theorem
hard band densely, so the output is meant to test formulation and find
candidate patterns rather than certify L5.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import asdict, dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import fraction_to_float, integer_shadow_values, parse_word


@dataclass(frozen=True)
class ContactScore:
    """One transported contact numerator."""

    index: int
    ell_to_entrance: int
    odd_to_entrance: int
    offset_to_entrance: int
    ab_height_over_floor: float
    slack_over_floor: float
    gamma: int
    gamma_positive: bool
    gamma_over_3o_rho_min: float
    gamma_over_width: float | None
    hard_window_contact: bool


@dataclass(frozen=True)
class PairRecord:
    """One eliminated two-contact numerator."""

    source_csv: str
    row_index: int
    row: str
    start: int
    suffix_start: int
    q_b: int
    q_b_pinned_by_suffix: bool
    high_suffix_escape: bool
    scale_gate_pass: bool
    bad_interval_nonempty: bool
    hard_band_pass: bool
    b_over_ab_floor: float
    contact_i: int
    contact_j: int
    ell_i: int
    ell_j: int
    odd_i: int
    odd_j: int
    gamma_i_over_width: float
    gamma_j_over_width: float
    xi_abs_norm: float
    xi_over_width: float | None
    xi_bit_length: int
    contact_gap: int
    ab_height_i: float
    ab_height_j: float
    slack_i: float
    slack_j: float


def parse_bool(value: str | None) -> bool:
    """Parse bools emitted by L5 CSVs."""
    return value in {"1", "True", "true"}


def finite_profile(values: list[float | None]) -> str:
    """Return min/q50/q90/top over finite optional floats."""
    finite = sorted(value for value in values if value is not None and isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.6g}/{median(finite):.6g}/{q90:.6g}/{finite[-1]:.6g}"


def positive_finite_profile(values: list[float | None]) -> str:
    """Return profile over strictly positive finite values."""
    return finite_profile([value for value in values if value is not None and value > 0])


def int_profile(values: list[int]) -> str:
    """Return min/q50/q90/top for ints."""
    if not values:
        return "-"
    ordered = sorted(values)
    q90 = ordered[round(0.9 * (len(ordered) - 1))]
    return f"{ordered[0]}/{int(median(ordered))}/{q90}/{ordered[-1]}"


def cyclic_distance(start: int, stop: int, length: int) -> int:
    """Return forward cyclic distance from ``start`` to ``stop``."""
    return (stop - start) % length


def transport_data_to_entrance(
    word: tuple[int, ...],
    *,
    start: int,
    entrance: int,
) -> tuple[int, int, int]:
    """Return ``(ell,o,c)`` for transport from ``start`` to ``entrance``."""
    length = len(word)
    ell = cyclic_distance(start, entrance, length)
    odd = 0
    offset = 0
    for step in range(ell):
        bit = word[(start + step) % length]
        if bit:
            offset = 3 * offset + (1 << step)
            odd += 1
    return ell, odd, offset


def exact_int(value: Fraction, *, label: str) -> int:
    """Return an integer fraction as ``int``."""
    if value.denominator != 1:
        raise ValueError(f"{label} is not integral: {value}")
    return value.numerator


def score_contacts(
    row: dict[str, str],
    *,
    centered_scaled: Fraction,
    contact_height_threshold: Fraction | None,
) -> tuple[list[ContactScore], dict[str, object]]:
    """Score all eligible contacts in one CSV row."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    if len(word) != length or sum(word) != odd_steps:
        raise ValueError("word row does not match length/odd_steps fields")

    suffix_start = int(row["suffix_start"])
    start = int(row["start"])
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    ab_values = ab_profile.fixed_points
    denominator = (1 << length) - 3**odd_steps
    rho_min = exact_int(ab_floor * denominator, label="rho_min")
    rho_values = tuple(exact_int(value * denominator, label="rho_ab") for value in ab_values)

    shadows = tuple(Fraction(value, 1) for value in integer_shadow_values(start, word)[:-1])
    shadow_q_b = exact_int(shadows[suffix_start], label="q_b")
    q_b = int(row["q_b"]) if "q_b" in row and row["q_b"] else shadow_q_b
    suffix_residue = int(row.get("suffix_residue_r2") or q_b)
    q_b_pinned = parse_bool(row.get("q_b_pinned_by_suffix")) or q_b == suffix_residue
    if q_b != shadow_q_b:
        raise ValueError("q_b field does not match integer shadow at suffix_start")
    q_min = min(shadows)
    epsilon = centered_scaled / length
    width = ab_floor + epsilon * ab_floor - q_min
    b_over = width / ab_floor
    hard_band_pass = bool(width >= 0 and b_over <= 3 * epsilon)
    heights = tuple((value - ab_floor) / ab_floor for value in ab_values)
    slacks = tuple(
        shadow - q_min - (ab_value - ab_floor) + epsilon * ab_floor
        for shadow, ab_value in zip(shadows, ab_values, strict=True)
    )

    contacts: list[ContactScore] = []
    for index in range(length):
        if contact_height_threshold is not None and heights[index] > contact_height_threshold:
            continue
        slack = slacks[index]
        low_credit = width >= 0 and 0 <= slack <= width
        if not low_credit:
            continue
        ell, odd, offset = transport_data_to_entrance(word, start=index, entrance=suffix_start)
        gamma = 3**odd * rho_values[index] - denominator * ((1 << ell) * suffix_residue - offset)
        gamma_positive = gamma > 0
        gamma_norm_exact = Fraction(gamma, (3**odd) * rho_min)
        width_bound = denominator * (3**odd) * width
        hard_window_contact = gamma_positive and gamma <= width_bound
        contacts.append(
            ContactScore(
                index=index,
                ell_to_entrance=ell,
                odd_to_entrance=odd,
                offset_to_entrance=offset,
                ab_height_over_floor=fraction_to_float(heights[index]),
                slack_over_floor=fraction_to_float(slack / ab_floor),
                gamma=gamma,
                gamma_positive=gamma_positive,
                gamma_over_3o_rho_min=fraction_to_float(gamma_norm_exact),
                gamma_over_width=(
                    fraction_to_float(Fraction(gamma, 1) / width_bound) if width_bound > 0 else None
                ),
                hard_window_contact=hard_window_contact,
            )
        )

    metadata: dict[str, object] = {
        "length": length,
        "odd_steps": odd_steps,
        "suffix_start": suffix_start,
        "start": start,
        "q_b": q_b,
        "q_b_pinned_by_suffix": q_b_pinned,
        "high_suffix_escape": parse_bool(row.get("high_suffix_escape")),
        "scale_gate_pass": parse_bool(row.get("scale_gate_pass")),
        "bad_interval_nonempty": parse_bool(row.get("bad_interval_nonempty")),
        "hard_band_pass": hard_band_pass,
        "b_over_ab_floor": fraction_to_float(b_over),
        "rho_min": rho_min,
    }
    return contacts, metadata


def pair_contacts(
    contacts: list[ContactScore],
    *,
    metadata: dict[str, object],
    source_csv: Path,
    row_index: int,
) -> list[PairRecord]:
    """Return pair records for all hard-window contact pairs."""
    hard = [contact for contact in contacts if contact.hard_window_contact]
    pairs: list[PairRecord] = []
    rho_min = int(metadata["rho_min"])
    length = int(metadata["length"])
    b_over = float(metadata["b_over_ab_floor"])
    for left_index, contact_i in enumerate(hard):
        for contact_j in hard[left_index + 1 :]:
            xi = (1 << contact_j.ell_to_entrance) * contact_i.gamma - (
                1 << contact_i.ell_to_entrance
            ) * contact_j.gamma
            scale = rho_min * (
                (1 << contact_j.ell_to_entrance) * 3**contact_i.odd_to_entrance
                + (1 << contact_i.ell_to_entrance) * 3**contact_j.odd_to_entrance
            )
            xi_abs_norm = fraction_to_float(Fraction(abs(xi), scale))
            pairs.append(
                PairRecord(
                    source_csv=str(source_csv),
                    row_index=row_index,
                    row=f"({metadata['length']},{metadata['odd_steps']})",
                    start=int(metadata["start"]),
                    suffix_start=int(metadata["suffix_start"]),
                    q_b=int(metadata["q_b"]),
                    q_b_pinned_by_suffix=bool(metadata["q_b_pinned_by_suffix"]),
                    high_suffix_escape=bool(metadata["high_suffix_escape"]),
                    scale_gate_pass=bool(metadata["scale_gate_pass"]),
                    bad_interval_nonempty=bool(metadata["bad_interval_nonempty"]),
                    hard_band_pass=bool(metadata["hard_band_pass"]),
                    b_over_ab_floor=b_over,
                    contact_i=contact_i.index,
                    contact_j=contact_j.index,
                    ell_i=contact_i.ell_to_entrance,
                    ell_j=contact_j.ell_to_entrance,
                    odd_i=contact_i.odd_to_entrance,
                    odd_j=contact_j.odd_to_entrance,
                    gamma_i_over_width=contact_i.gamma_over_width or float("nan"),
                    gamma_j_over_width=contact_j.gamma_over_width or float("nan"),
                    xi_abs_norm=xi_abs_norm,
                    xi_over_width=xi_abs_norm / b_over if b_over > 0 else None,
                    xi_bit_length=abs(xi).bit_length(),
                    contact_gap=cyclic_distance(contact_i.index, contact_j.index, length),
                    ab_height_i=contact_i.ab_height_over_floor,
                    ab_height_j=contact_j.ab_height_over_floor,
                    slack_i=contact_i.slack_over_floor,
                    slack_j=contact_j.slack_over_floor,
                )
            )
    return pairs


def read_inputs(
    paths: tuple[Path, ...],
    *,
    centered_scaled: Fraction,
    contact_height_threshold: Fraction | None,
) -> tuple[list[PairRecord], list[tuple[dict[str, object], list[ContactScore]]]]:
    """Read inputs and compute contact/pair records."""
    pairs: list[PairRecord] = []
    row_scores: list[tuple[dict[str, object], list[ContactScore]]] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row_index, row in enumerate(csv.DictReader(handle)):
                contacts, metadata = score_contacts(
                    row,
                    centered_scaled=centered_scaled,
                    contact_height_threshold=contact_height_threshold,
                )
                row_scores.append((metadata, contacts))
                pairs.extend(pair_contacts(contacts, metadata=metadata, source_csv=path, row_index=row_index))
    return pairs, row_scores


def summarize(  # noqa: C901
    paths: tuple[Path, ...],
    pairs: list[PairRecord],
    row_scores: list[tuple[dict[str, object], list[ContactScore]]],
) -> str:
    """Return Markdown summary."""
    hard_contact_counts = [sum(contact.hard_window_contact for contact in contacts) for _, contacts in row_scores]
    low_credit_counts = [len(contacts) for _, contacts in row_scores]
    gamma_positive_counts = [sum(contact.gamma_positive for contact in contacts) for _, contacts in row_scores]
    rows_with_two = sum(count >= 2 for count in hard_contact_counts)
    groups = {
        "all_pairs": pairs,
        "pinned": [pair for pair in pairs if pair.q_b_pinned_by_suffix],
        "bad_interval": [pair for pair in pairs if pair.bad_interval_nonempty],
        "scale_gate": [pair for pair in pairs if pair.scale_gate_pass],
        "hard_band": [pair for pair in pairs if pair.hard_band_pass],
        "high_suffix": [pair for pair in pairs if pair.high_suffix_escape],
    }

    lines = [
        "# L5 Two-Contact Xi Probe",
        "",
        "This computes transported contact numerators and the two-contact",
        "eliminated invariant `Xi_ij` on existing L5 records.",
        "",
        "Input files:",
        *[f"- `{path}`" for path in paths],
        "",
        "## Contact Inventory",
        "",
        f"- rows scored: `{len(row_scores)}`",
        f"- rows with at least two hard-window contacts: `{rows_with_two}`",
        f"- low-credit contacts per row: `{int_profile(low_credit_counts)}`",
        f"- positive-Gamma contacts per row: `{int_profile(gamma_positive_counts)}`",
        f"- hard-window contacts per row: `{int_profile(hard_contact_counts)}`",
        "",
        "## Pair Summary",
        "",
        "| group | pairs | rows | `B/m_A` | `Xi` norm | `Xi/B` | contact gap | gamma_i/B | gamma_j/B |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for name, group in groups.items():
        row_keys = {(pair.source_csv, pair.row_index) for pair in group}
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    str(len(row_keys)),
                    finite_profile([pair.b_over_ab_floor for pair in group]),
                    finite_profile([pair.xi_abs_norm for pair in group])
                    + f" (`0`={sum(pair.xi_abs_norm == 0 for pair in group)})",
                    finite_profile([pair.xi_over_width for pair in group])
                    + f" (`>0` {positive_finite_profile([pair.xi_over_width for pair in group])})",
                    int_profile([pair.contact_gap for pair in group]),
                    finite_profile([pair.gamma_i_over_width for pair in group]),
                    finite_profile([pair.gamma_j_over_width for pair in group]),
                ]
            )
            + " |"
        )

    lines.extend(["", "## Best Pairs", ""])
    best = sorted(pairs, key=lambda pair: pair.xi_abs_norm)[:20]
    best_nonzero = sorted((pair for pair in pairs if pair.xi_abs_norm > 0), key=lambda pair: pair.xi_abs_norm)[:20]
    if not best:
        lines.append("No two-contact hard-window pairs were found in these inputs.")
    else:
        lines.extend(
            [
                "| rank | row | start | contacts | `B/m_A` | `Xi` norm | `Xi/B` | gamma/B | flags |",
                "|---:|---|---:|---|---:|---:|---:|---|---|",
            ]
        )
        for rank, pair in enumerate(best, start=1):
            flags = []
            if pair.q_b_pinned_by_suffix:
                flags.append("pinned")
            if pair.bad_interval_nonempty:
                flags.append("bad")
            if pair.scale_gate_pass:
                flags.append("scale")
            if pair.hard_band_pass:
                flags.append("hard")
            if pair.high_suffix_escape:
                flags.append("high_suffix")
            lines.append(
                "| "
                + " | ".join(
                    [
                        str(rank),
                        pair.row,
                        str(pair.start),
                        f"{pair.contact_i},{pair.contact_j}",
                        f"{pair.b_over_ab_floor:.6g}",
                        f"{pair.xi_abs_norm:.6g}",
                        f"{pair.xi_over_width:.6g}" if pair.xi_over_width is not None else "-",
                        f"{pair.gamma_i_over_width:.3g}/{pair.gamma_j_over_width:.3g}",
                        ", ".join(flags) or "-",
                    ]
                )
                + " |"
            )

    lines.extend(["", "## Best Nonzero Pairs", ""])
    if not best_nonzero:
        lines.append("No nonzero two-contact hard-window pairs were found.")
    else:
        lines.extend(
            [
                "| rank | row | start | contacts | `B/m_A` | `Xi` norm | `Xi/B` | gamma/B | flags |",
                "|---:|---|---:|---|---:|---:|---:|---|---|",
            ]
        )
        for rank, pair in enumerate(best_nonzero, start=1):
            flags = []
            if pair.q_b_pinned_by_suffix:
                flags.append("pinned")
            if pair.bad_interval_nonempty:
                flags.append("bad")
            if pair.scale_gate_pass:
                flags.append("scale")
            if pair.hard_band_pass:
                flags.append("hard")
            if pair.high_suffix_escape:
                flags.append("high_suffix")
            lines.append(
                "| "
                + " | ".join(
                    [
                        str(rank),
                        pair.row,
                        str(pair.start),
                        f"{pair.contact_i},{pair.contact_j}",
                        f"{pair.b_over_ab_floor:.6g}",
                        f"{pair.xi_abs_norm:.6g}",
                        f"{pair.xi_over_width:.6g}" if pair.xi_over_width is not None else "-",
                        f"{pair.gamma_i_over_width:.3g}/{pair.gamma_j_over_width:.3g}",
                        ", ".join(flags) or "-",
                    ]
                )
                + " |"
            )

    event_counts = Counter(
        (
            bool(metadata["q_b_pinned_by_suffix"]),
            bool(metadata["scale_gate_pass"]),
            bool(metadata["hard_band_pass"]),
            sum(contact.hard_window_contact for contact in contacts) >= 2,
        )
        for metadata, contacts in row_scores
    )
    lines.extend(["", "## Row Flags", ""])
    for key, count in event_counts.most_common(12):
        pinned, scale, hard_band, two_contacts = key
        lines.append(
            f"- pinned=`{pinned}`, scale=`{scale}`, hard_band=`{hard_band}`, "
            f"two_contacts=`{two_contacts}`: `{count}`"
        )

    lines.extend(
        [
            "",
            "## Reading",
            "",
            "The theorem-compatible two-contact route needs rows with at least two",
            "hard-window contacts and `Xi/B` bounded away from zero.  If the best",
            "pairs have tiny `Xi/B`, the pair invariant is not yet stronger than",
            "the one-contact window; if no pairs appear, the next target is contact",
            "generation rather than phase elimination.",
        ]
    )
    return "\n".join(lines) + "\n"


def write_pairs(path: Path, pairs: list[PairRecord]) -> None:
    """Write pair records to CSV."""
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(PairRecord.__dataclass_fields__))
        writer.writeheader()
        for pair in pairs:
            writer.writerow(asdict(pair))


def main() -> None:
    """Run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--centered-scaled-gate", type=str, default="10")
    parser.add_argument(
        "--contact-height-threshold",
        type=str,
        default=None,
        help="Optional AB-height threshold for eligible contacts, in units of m_A.",
    )
    parser.add_argument("--record-csv", type=Path, default=None)
    args = parser.parse_args()

    threshold = Fraction(args.contact_height_threshold) if args.contact_height_threshold is not None else None
    pairs, row_scores = read_inputs(
        tuple(args.csv),
        centered_scaled=Fraction(args.centered_scaled_gate),
        contact_height_threshold=threshold,
    )
    if args.record_csv is not None:
        write_pairs(args.record_csv, pairs)
    print(summarize(tuple(args.csv), pairs, row_scores))


if __name__ == "__main__":
    main()
