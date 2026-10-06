"""Summarize exact L5 active-cell diagnostics from ridge-basin CSVs."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path
from statistics import median


def profile_int(values: list[int]) -> str:
    """Return min/q50/top for integer values."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{ordered[0]}/{int(median(ordered))}/{ordered[-1]}"


def profile_float(values: list[float]) -> str:
    """Return min/q50/top for float values."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{ordered[0]:.6g}/{median(ordered):.6g}/{ordered[-1]:.6g}"


def side_and_distance(index: int, start: int, stop: int) -> tuple[str, int]:
    """Classify an active index relative to suffix window ``[start, stop)``."""
    if start <= index < stop:
        left = index - start
        right = stop - 1 - index
        if left <= right:
            return "J-left", left
        return "J-right", right
    if index < start:
        return "pre", start - 1 - index
    return "post", index - stop


def common(counter: Counter[object], limit: int) -> str:
    """Format common values compactly."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`:{count}" for key, count in counter.most_common(limit))


def summarize(path: Path, *, top: int) -> None:
    """Print one Markdown summary for ``path``."""
    with path.open() as handle:
        records = list(csv.DictReader(handle))
    bad = [record for record in records if int(record["bad_integer_count"]) > 0]
    q_minus_beta = [int(record["q_b"]) - int(record["bad_last_x"]) for record in bad]
    q_p_minus_beta = [
        int(record.get("q_p_minus_bad_last_x", int(record["prefix_base_q_p"]) - int(record["bad_last_x"])))
        for record in bad
    ]
    height_margins = [
        float(record["s_out_contact_height_margin"]) for record in bad if "s_out_contact_height_margin" in record
    ]
    alpha_sources: Counter[str] = Counter()
    side_combos: Counter[tuple[str, str, str]] = Counter()
    active_triples: Counter[tuple[int, int, int]] = Counter()
    s_j_distances: Counter[int] = Counter()
    s_out_distances: Counter[int] = Counter()
    lambda_distances: Counter[int] = Counter()
    spans_to_s_out: Counter[int] = Counter()
    spans_to_lambda: Counter[int] = Counter()
    rows: Counter[tuple[int, int]] = Counter()

    for record in bad:
        length = int(record["length"])
        start = int(record["suffix_start"])
        stop = int(record["suffix_stop"])
        s_j = int(record["s_j_u_arg"])
        s_out = int(record["s_out_u_arg"])
        lambda_out = int(record["lambda_out_arg"])
        s_j_side, s_j_distance = side_and_distance(s_j, start, stop)
        s_out_side, s_out_distance = side_and_distance(s_out, start, stop)
        lambda_side, lambda_distance = side_and_distance(lambda_out, start, stop)
        if "bad_alpha_source" in record:
            alpha_sources[record["bad_alpha_source"]] += 1
        side_combos[(s_j_side, s_out_side, lambda_side)] += 1
        active_triples[(s_j, s_out, lambda_out)] += 1
        s_j_distances[s_j_distance] += 1
        s_out_distances[s_out_distance] += 1
        lambda_distances[lambda_distance] += 1
        spans_to_s_out[(s_out - s_j) % length] += 1
        spans_to_lambda[(lambda_out - s_j) % length] += 1
        rows[(length, int(record["odd_steps"]))] += 1

    print(f"## `{path}`")
    print()
    print(f"- records: `{len(records)}`")
    print(f"- nonempty bad intervals: `{len(bad)}`")
    print(f"- total bad integer width: `{sum(int(record['bad_integer_count']) for record in bad)}`")
    q_p_hits = sum(
        int(record["bad_first_x"]) <= int(record["prefix_base_q_p"]) <= int(record["bad_last_x"]) for record in bad
    )
    suffix_hits = sum(
        int(record["bad_first_x"]) <= int(record["suffix_residue_r2"]) <= int(record["bad_last_x"]) for record in bad
    )
    print(f"- singleton `Q_p` hits: `{q_p_hits}`")
    print(f"- suffix residue hits: `{suffix_hits}`")
    print(f"- low-prefix hits: `{sum(int(record['bad_low_prefix_lift_count']) > 0 for record in bad)}`")
    print(f"- suffix-prefix hits: `{sum(int(record['bad_suffix_prefix_lift_count']) > 0 for record in bad)}`")
    print(f"- beta below `2^L`: `{sum(int(record['bad_last_x']) < int(record['suffix_modulus']) for record in bad)}`")
    print(f"- `q_B-beta` min/q50/top: `{profile_int(q_minus_beta)}`")
    print(f"- `Q_p-beta` min/q50/top: `{profile_int(q_p_minus_beta)}`")
    print(f"- `S_out` contact height margin min/q50/top: `{profile_float(height_margins)}`")
    print(f"- alpha source: {common(alpha_sources, top)}")
    print(f"- rows: {common(rows, top)}")
    print(f"- side combos `(S_J,S_out,Lambda)`: {common(side_combos, top)}")
    print(f"- active triples `(S_J,S_out,Lambda)`: {common(active_triples, top)}")
    print(f"- `S_J` edge distances: {common(s_j_distances, top)}")
    print(f"- `S_out` edge distances: {common(s_out_distances, top)}")
    print(f"- `Lambda` edge distances: {common(lambda_distances, top)}")
    print(f"- forward span `S_J -> S_out`: {common(spans_to_s_out, top)}")
    print(f"- forward span `S_J -> Lambda`: {common(spans_to_lambda, top)}")
    print()


def main() -> None:
    """Run the active-cell analyzer."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--top", type=int, default=8)
    args = parser.parse_args()

    print("# L5 Active-Cell Diagnostics")
    print()
    for path in args.csv:
        summarize(path, top=args.top)


if __name__ == "__main__":
    main()
