"""Diagnose whether L5 near-bad records show literal AB word agreement.

This is a falsification probe for the proposed automatic-vs-mechanical bridge.
If pinned centered-cell survival is going to force a common-factor statement,
the first cheap question is whether current near-bad records show any literal
bit-level agreement with the AB mechanical word.  A negative result does not
hurt L5; it says the agreement object must be an active-cell/sign itinerary
rather than raw parity bits.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector


def parse_bool(value: str) -> bool:
    """Parse the CSV bool encoding emitted by L5 probes."""
    return value in {"1", "True", "true"}


def parse_word(value: str) -> tuple[int, ...]:
    """Parse a parity-word string."""
    bits = tuple(int(char) for char in value.strip())
    if any(bit not in {0, 1} for bit in bits):
        raise ValueError(f"invalid parity word: {value!r}")
    return bits


def profile(values: list[float]) -> str:
    """Return compact min/q50/q90/max profile."""
    if not values:
        return "-"
    ordered = sorted(values)
    q90 = ordered[round(0.9 * (len(ordered) - 1))]
    return f"{ordered[0]:.3f}/{median(ordered):.3f}/{q90:.3f}/{ordered[-1]:.3f}"


def int_profile(values: list[int]) -> str:
    """Return compact min/q50/q90/max profile for integers."""
    if not values:
        return "-"
    ordered = sorted(values)
    q90 = ordered[round(0.9 * (len(ordered) - 1))]
    return f"{ordered[0]}/{median(ordered):.1f}/{q90}/{ordered[-1]}"


def hamming_fraction(left: tuple[int, ...], right: tuple[int, ...]) -> float:
    """Return normalized Hamming distance."""
    if len(left) != len(right):
        raise ValueError("words must have equal length")
    if not left:
        return 0.0
    return sum(a != b for a, b in zip(left, right, strict=True)) / len(left)


def longest_aligned_equal_run(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    """Return longest cyclic aligned run where two words agree."""
    if len(left) != len(right):
        raise ValueError("words must have equal length")
    n = len(left)
    if n == 0:
        return 0
    doubled = [left[index % n] == right[index % n] for index in range(2 * n)]
    best = 0
    current = 0
    for equal in doubled:
        if equal:
            current = min(current + 1, n)
            best = max(best, current)
        else:
            current = 0
    return best


def longest_common_factor(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    """Return longest common contiguous factor between two finite words."""
    if not left or not right:
        return 0
    previous = [0] * (len(right) + 1)
    best = 0
    for left_bit in left:
        current = [0]
        for index, right_bit in enumerate(right):
            value = previous[index] + 1 if left_bit == right_bit else 0
            current.append(value)
            best = max(best, value)
        previous = current
    return best


def window(word: tuple[int, ...], center: int, radius: int) -> tuple[int, ...]:
    """Return a cyclic window around ``center``."""
    n = len(word)
    return tuple(word[(center + offset) % n] for offset in range(-radius, radius + 1))


def group_name(row: dict[str, str]) -> str:
    """Return the strongest simple L5 group label for a row."""
    high = parse_bool(row["high_suffix_escape"])
    scale = parse_bool(row["scale_gate_pass"])
    bad = parse_bool(row["bad_interval_nonempty"])
    if high and scale:
        return "high_suffix_and_scale"
    if bad:
        return "bad_interval_nonempty"
    if scale:
        return "scale_pass"
    if high:
        return "high_suffix"
    return "all_other"


def summarize_records(paths: list[Path], *, radius: int, top: int) -> str:  # noqa: C901
    """Return a Markdown summary for agreement diagnostics."""
    rows: list[dict[str, str]] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                row["_input_csv"] = str(path)
                rows.append(row)

    groups: dict[str, list[dict[str, str]]] = {
        "all": rows,
        "bad_interval_nonempty": [row for row in rows if parse_bool(row["bad_interval_nonempty"])],
        "high_suffix": [row for row in rows if parse_bool(row["high_suffix_escape"])],
        "scale_pass": [row for row in rows if parse_bool(row["scale_gate_pass"])],
        "high_suffix_and_scale": [
            row for row in rows if parse_bool(row["high_suffix_escape"]) and parse_bool(row["scale_gate_pass"])
        ],
    }

    metrics: dict[str, dict[str, list[float] | list[int]]] = {
        name: {
            "hamming": [],
            "suffix_hamming": [],
            "contact_hamming": [],
            "aligned_run": [],
            "suffix_aligned_run": [],
            "common_factor": [],
        }
        for name in groups
    }
    top_bad: list[tuple[int, float, int, dict[str, str]]] = []

    for group, group_rows in groups.items():
        for row in group_rows:
            length = int(row["length"])
            odd_steps = int(row["odd_steps"])
            suffix_start = int(row["suffix_start"])
            suffix_stop = int(row["suffix_stop"])
            word = parse_word(row["word"])
            ab_word = tuple(uniform_ab_parity_vector(length, odd_steps))
            suffix = word[suffix_start:suffix_stop]
            ab_suffix = ab_word[suffix_start:suffix_stop]
            contacts = [
                int(row["s_j_u_arg"]),
                int(row["s_out_u_arg"]),
                int(row["lambda_out_arg"]),
            ]
            contact_bits: list[int] = []
            contact_ab_bits: list[int] = []
            for contact in contacts:
                contact_bits.extend(window(word, contact, radius))
                contact_ab_bits.extend(window(ab_word, contact, radius))

            common = longest_common_factor(word, ab_word) if group == "bad_interval_nonempty" else 0
            metrics[group]["hamming"].append(hamming_fraction(word, ab_word))
            metrics[group]["suffix_hamming"].append(hamming_fraction(suffix, ab_suffix))
            metrics[group]["contact_hamming"].append(hamming_fraction(tuple(contact_bits), tuple(contact_ab_bits)))
            metrics[group]["aligned_run"].append(longest_aligned_equal_run(word, ab_word))
            metrics[group]["suffix_aligned_run"].append(longest_aligned_equal_run(suffix, ab_suffix))
            if group == "bad_interval_nonempty":
                metrics[group]["common_factor"].append(common)
                top_bad.append((common, hamming_fraction(word, ab_word), length, row))

    lines = [
        "# L5 Agreement-Reduction Probe",
        "",
        "This checks only literal bit agreement with the AB word.  If this is weak,",
        "the automatic/mechanical bridge must use active-cell or sign itineraries,",
        "not raw parity-word common factors.",
        "",
        f"Input files: `{len(paths)}`",
        f"Contact window radius: `{radius}`",
        "",
        "| group | count | Hamming all min/q50/q90/max | Hamming suffix | "
        "Hamming contact windows | aligned run | suffix aligned run | common factor |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for group in groups:
        group_metrics = metrics[group]
        lines.append(
            "| "
            + " | ".join(
                [
                    group,
                    str(len(groups[group])),
                    profile(group_metrics["hamming"]),  # type: ignore[arg-type]
                    profile(group_metrics["suffix_hamming"]),  # type: ignore[arg-type]
                    profile(group_metrics["contact_hamming"]),  # type: ignore[arg-type]
                    int_profile(group_metrics["aligned_run"]),  # type: ignore[arg-type]
                    int_profile(group_metrics["suffix_aligned_run"]),  # type: ignore[arg-type]
                    int_profile(group_metrics["common_factor"]),  # type: ignore[arg-type]
                ]
            )
            + " |"
        )

    group_counts = Counter(group_name(row) for row in rows)
    lines.extend(["", "## Strongest Simple Group Counts", ""])
    for name, count in group_counts.most_common():
        lines.append(f"- `{name}`: `{count}`")

    lines.extend(["", f"## Top Bad-Interval Common Factors (Top {top})", ""])
    if not top_bad:
        lines.append("No bad-interval records.")
    else:
        lines.append("| common factor | hamming | row | cap | suffix | contacts | q_p_minus_bad_last | source |")
        lines.append("|---:|---:|---|---:|---|---|---:|---|")
        top_rows = sorted(top_bad, key=lambda item: (item[0], item[1], item[2]), reverse=True)
        for common, hamming, length, row in top_rows[:top]:
            contacts = ",".join([row["s_j_u_arg"], row["s_out_u_arg"], row["lambda_out_arg"]])
            suffix = f"{row['suffix_start']}:{row['suffix_stop']}"
            row_name = f"({length},{row['odd_steps']})"
            lines.append(
                f"| {common} | {hamming:.3f} | `{row_name}` | {row['cap_bits']} | "
                f"`{suffix}` | `{contacts}` | {row['q_p_minus_bad_last_x']} | "
                f"`{Path(row['_input_csv']).name}` |"
            )

    lines.extend(
        [
            "",
            "## Reading",
            "",
            "Literal parity agreement is a necessary target only for the simplest",
            "common-factor bridge.  Weak values here redirect the proof attempt",
            "toward a derived itinerary: active-cell labels, sign of lower-envelope",
            "guards, or Ostrowski/phase coordinates.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--radius", type=int, default=4)
    parser.add_argument("--top", type=int, default=12)
    args = parser.parse_args()

    print(summarize_records(args.csv, radius=args.radius, top=args.top))


if __name__ == "__main__":
    main()
