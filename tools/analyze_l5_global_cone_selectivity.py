"""Probe whether the global-trough positive child cone alone excludes L5 intervals.

The local L5 result says that a hard survivor's global trough is a low-credit
contact and its first mismatch must select the positive dyadic child.  This
diagnostic asks how selective that single child cone is against the existing
fake bad intervals.

Current records do not sample the theorem hard band, so this is not proof
evidence.  It is a formulation test: if bad intervals often intersect the
global-trough child cone, then one contact is probably too weak and the proof
needs multiple independent cones or a reset-density lemma.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import integer_shadow_values, parse_word


@dataclass(frozen=True)
class ConeRecord:
    """Single global-trough cone data for one row."""

    row: tuple[int, int]
    source_csv: str
    start_value: int
    suffix_start: int
    suffix_length: int
    q_b: int
    q_min_arg: int
    first_mismatch_distance: int | None
    first_mismatch_event: str
    cone_bits: int | None
    cone_modulus_gt_bad_last: bool | None
    cone_residue_gt_bad_last: bool | None
    bad_width_lt_cone_modulus: bool | None
    q_b_lt_cone_modulus: bool | None
    q_b_minus_bad_last: int
    bad_width_bits: int | None
    cone_hits_bad_interval: int
    first_cone_hit: int | None
    bad_interval_nonempty: bool
    bad_integer_count: int
    q_b_in_bad_interval: bool
    high_suffix_escape: bool
    scale_gate_pass: bool


def parse_bool(value: str) -> bool:
    """Parse bools emitted by L5 probe CSVs."""
    return value in {"1", "True", "true"}


def event_label(bit: int, ab_bit: int) -> str:
    """Return mismatch label."""
    return f"{bit}{ab_bit}"


def cyclic_distance(start: int, stop: int, length: int) -> int:
    """Return forward cyclic distance from ``start`` to ``stop``."""
    return (stop - start) % length


def first_mismatch(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    *,
    start: int,
) -> tuple[int | None, str]:
    """Return first mismatch distance and event from ``start``."""
    length = len(word)
    for distance in range(length):
        index = (start + distance) % length
        if word[index] != ab_word[index]:
            return distance, event_label(word[index], ab_word[index])
    return None, "none"


def ceil_div(numerator: int, denominator: int) -> int:
    """Return ceil(numerator / denominator)."""
    return -((-numerator) // denominator)


def residue_hits_interval(
    *,
    residue: int,
    modulus: int,
    first: int,
    last: int,
) -> tuple[int, int | None]:
    """Count integers in ``[first,last]`` congruent to ``residue`` modulo ``modulus``."""
    if first > last:
        return 0, None
    residue %= modulus
    first_k = ceil_div(first - residue, modulus)
    last_k = (last - residue) // modulus
    if first_k > last_k:
        return 0, None
    return last_k - first_k + 1, residue + first_k * modulus


def int_profile(values: list[int | None]) -> str:
    """Return min/q50/q90/max profile."""
    finite = sorted(value for value in values if value is not None)
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]}/{median(finite):.1f}/{q90}/{finite[-1]}"


def score_row(row: dict[str, str], *, source_csv: Path) -> ConeRecord:
    """Score one ridge-basin CSV row."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    suffix_start = int(row["suffix_start"])
    suffix_length = int(row["suffix_length"])
    start_value = int(row["start"])
    q_b = int(row["q_b"])
    if len(word) != length or sum(word) != odd_steps:
        raise ValueError("word row does not match length/odd_steps")

    ab_word = tuple(uniform_ab_parity_vector(length, odd_steps))
    shadows = integer_shadow_values(start_value, word)[:-1]
    q_min = min(shadows)
    q_min_arg = shadows.index(q_min)
    first_distance, first_event = first_mismatch(word, ab_word, start=q_min_arg)

    bad_first = int(row["bad_first_x"])
    bad_last = int(row["bad_last_x"])
    bad_interval_nonempty = parse_bool(row["bad_interval_nonempty"])
    bad_integer_count = max(0, bad_last - bad_first + 1)
    q_b_in_bad_interval = bad_first <= q_b <= bad_last

    cone_bits: int | None = None
    cone_modulus_gt_bad_last: bool | None = None
    cone_residue_gt_bad_last: bool | None = None
    bad_width_lt_cone_modulus: bool | None = None
    q_b_lt_cone_modulus: bool | None = None
    cone_hits = 0
    first_hit: int | None = None
    if first_distance is not None and first_event == "10" and bad_interval_nonempty:
        prefix_distance = cyclic_distance(suffix_start, q_min_arg, length)
        cone_bits = prefix_distance + first_distance + 1
        modulus = 1 << cone_bits
        residue = q_b % modulus
        cone_modulus_gt_bad_last = modulus > bad_last
        cone_residue_gt_bad_last = residue > bad_last
        bad_width_lt_cone_modulus = bad_integer_count < modulus
        q_b_lt_cone_modulus = q_b < modulus
        cone_hits, first_hit = residue_hits_interval(
            residue=residue,
            modulus=modulus,
            first=bad_first,
            last=bad_last,
        )

    return ConeRecord(
        row=(length, odd_steps),
        source_csv=str(source_csv),
        start_value=start_value,
        suffix_start=suffix_start,
        suffix_length=suffix_length,
        q_b=q_b,
        q_min_arg=q_min_arg,
        first_mismatch_distance=first_distance,
        first_mismatch_event=first_event,
        cone_bits=cone_bits,
        cone_modulus_gt_bad_last=cone_modulus_gt_bad_last,
        cone_residue_gt_bad_last=cone_residue_gt_bad_last,
        bad_width_lt_cone_modulus=bad_width_lt_cone_modulus,
        q_b_lt_cone_modulus=q_b_lt_cone_modulus,
        q_b_minus_bad_last=q_b - bad_last,
        bad_width_bits=bad_integer_count.bit_length() if bad_interval_nonempty else None,
        cone_hits_bad_interval=cone_hits,
        first_cone_hit=first_hit,
        bad_interval_nonempty=bad_interval_nonempty,
        bad_integer_count=bad_integer_count,
        q_b_in_bad_interval=q_b_in_bad_interval,
        high_suffix_escape=parse_bool(row["high_suffix_escape"]),
        scale_gate_pass=parse_bool(row["scale_gate_pass"]),
    )


def read_records(paths: tuple[Path, ...]) -> list[ConeRecord]:
    """Read all records."""
    records: list[ConeRecord] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                records.append(score_row(row, source_csv=path))
    return records


def groups(records: list[ConeRecord]) -> dict[str, list[ConeRecord]]:
    """Return standard groups."""
    return {
        "all": records,
        "bad_interval": [record for record in records if record.bad_interval_nonempty],
        "bad_positive_child": [
            record for record in records if record.bad_interval_nonempty and record.first_mismatch_event == "10"
        ],
        "bad_cone_hits": [
            record for record in records if record.bad_interval_nonempty and record.cone_hits_bad_interval > 0
        ],
        "high_suffix_bad": [record for record in records if record.high_suffix_escape and record.bad_interval_nonempty],
        "scale_bad": [record for record in records if record.scale_gate_pass and record.bad_interval_nonempty],
    }


def summarize(paths: tuple[Path, ...], records: list[ConeRecord]) -> str:
    """Return Markdown summary."""
    standard_groups = groups(records)
    lines = [
        "# L5 Global-Trough Cone Selectivity Probe",
        "",
        "This asks whether the single positive child cone from the global trough",
        "already excludes the fake bad entrance intervals.",
        "",
        "Input files:",
        *[f"- `{path}`" for path in paths],
        "",
        "| group | records | first events | cone bits | bad interval hits | "
        "hit count | width bits | width<mod | q_b-beta | mod>beta | "
        "residue>beta | q_b<mod | q_b in bad |",
        "|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for name, group in standard_groups.items():
        counts = Counter(record.first_mismatch_event for record in group)
        events = ", ".join(f"`{key}`={value}" for key, value in counts.most_common()) or "-"
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    events,
                    int_profile([record.cone_bits for record in group]),
                    str(sum(record.cone_hits_bad_interval > 0 for record in group)),
                    int_profile([record.cone_hits_bad_interval for record in group]),
                    int_profile([record.bad_width_bits for record in group]),
                    str(sum(record.bad_width_lt_cone_modulus is True for record in group)),
                    int_profile([record.q_b_minus_bad_last for record in group if record.bad_interval_nonempty]),
                    str(sum(record.cone_modulus_gt_bad_last is True for record in group)),
                    str(sum(record.cone_residue_gt_bad_last is True for record in group)),
                    str(sum(record.q_b_lt_cone_modulus is True for record in group)),
                    str(sum(record.q_b_in_bad_interval for record in group)),
                ]
            )
            + " |"
        )

    lines.extend(["", "## Reading", ""])
    hit_records = standard_groups["bad_cone_hits"]
    if hit_records:
        lines.append(
            "The global-trough positive child cone still intersects many fake bad "
            "intervals in these records.  Therefore the single cone is not a strong "
            "standalone separator at this level of data; the proof likely needs "
            "additional Archimedean interval structure, multiple independent cones, "
            "or a reset-density argument."
        )
    else:
        lines.append(
            "No fake bad interval intersects the global-trough positive child cone "
            "in these records.  In the current data this appears to be the same "
            "one-sided order certificate seen earlier: the actual singleton "
            "representative lies above the fake interval, and the child modulus is "
            "usually deeper than the interval endpoint."
        )
    lines.append("")
    lines.append(
        "Caveat: current records do not sample the theorem hard band, so this probe "
        "only measures selectivity of the candidate certificate."
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    args = parser.parse_args()
    paths = tuple(args.csv)
    print(summarize(paths, read_records(paths)))


if __name__ == "__main__":
    main()
