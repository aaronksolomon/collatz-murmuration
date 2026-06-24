"""Summarize anchored damage witness phase families for L1B HSE records."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from math import gcd, isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import ratio_to_float


@dataclass(frozen=True)
class PhaseFamilyRecord:
    """One phase family summary row."""

    length: int
    odd_steps: int
    phase: int
    count: int
    count_fraction: float
    ab_height_over_floor: float
    ab_height_rank: int
    is_ab_local_max: int
    region_prefix: int
    region_suffix_j: int
    region_deficit_tail: int
    q50_eta_scaled_n: float
    min_eta_scaled_n: float
    q50_nearest_phase_distance: float
    point_is_k: int
    point_is_ell: int
    point_is_s: int


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    if not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.5f}"


def _quantile(values: list[float], fraction: float) -> float:
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def _cyclic_gap_gcd(phases: list[int], n: int) -> int:
    if len(phases) < 2:
        return 0
    ordered = sorted(set(phases))
    gaps = [b - a for a, b in zip(ordered, ordered[1:])]
    gaps.append(n - ordered[-1] + ordered[0])
    value = 0
    for gap in gaps:
        value = gcd(value, gap)
    return value


def _residue_score(phases: list[int], modulus: int) -> tuple[int, int, list[tuple[int, int]]]:
    counts = Counter(phase % modulus for phase in phases)
    common = counts.most_common()
    top_count = common[0][1] if common else 0
    support = len(counts)
    return top_count, support, common[:8]


def read_records(path: Path) -> list[dict[str, str]]:
    """Read damage witness CSV."""
    with path.open() as handle:
        return list(csv.DictReader(handle))


def phase_records(rows: list[dict[str, str]], *, top: int) -> tuple[PhaseFamilyRecord, ...]:
    """Return phase summaries."""
    summaries: list[PhaseFamilyRecord] = []
    for row_key in sorted({(int(row["length"]), int(row["odd_steps"])) for row in rows}):
        length, odd_steps = row_key
        selected = [row for row in rows if (int(row["length"]), int(row["odd_steps"])) == row_key]
        ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
        ab_floor = ab_profile.floor_coordinate
        ab_heights = [value - ab_floor for value in ab_profile.fixed_points]
        height_ranks = {
            phase: rank
            for rank, phase in enumerate(
                sorted(range(length), key=lambda index: ab_heights[index], reverse=True),
                start=1,
            )
        }
        local_max = {
            phase
            for phase in range(length)
            if ab_heights[phase] >= ab_heights[(phase - 1) % length]
            and ab_heights[phase] >= ab_heights[(phase + 1) % length]
        }
        grouped: dict[int, list[dict[str, str]]] = defaultdict(list)
        for row in selected:
            grouped[int(row["point_witness"])].append(row)
        total = len(selected)
        for phase, phase_rows in sorted(grouped.items(), key=lambda item: len(item[1]), reverse=True)[:top]:
            regions = Counter(row["witness_region"] for row in phase_rows)
            eta_values = [float(row["point_eta_scaled_n"]) for row in phase_rows]
            near_values = [float(row["nearest_phase_distance"]) for row in phase_rows if row["nearest_phase_distance"]]
            summaries.append(
                PhaseFamilyRecord(
                    length=length,
                    odd_steps=odd_steps,
                    phase=phase,
                    count=len(phase_rows),
                    count_fraction=len(phase_rows) / total,
                    ab_height_over_floor=ratio_to_float(ab_heights[phase], ab_floor),
                    ab_height_rank=height_ranks[phase],
                    is_ab_local_max=int(phase in local_max),
                    region_prefix=regions["prefix"],
                    region_suffix_j=regions["suffix_J"],
                    region_deficit_tail=regions["deficit_tail"],
                    q50_eta_scaled_n=median(eta_values),
                    min_eta_scaled_n=min(eta_values),
                    q50_nearest_phase_distance=median(near_values) if near_values else float("nan"),
                    point_is_k=sum(int(row["point_is_k_count"]) for row in phase_rows),
                    point_is_ell=sum(int(row["point_is_ell_count"]) for row in phase_rows),
                    point_is_s=sum(int(row["point_is_s_count"]) for row in phase_rows),
                )
            )
    return tuple(summaries)


def write_records(path: Path, records: tuple[PhaseFamilyRecord, ...]) -> None:
    """Write phase family CSV."""
    fields = list(PhaseFamilyRecord.__dataclass_fields__)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def print_summary(rows: list[dict[str, str]], records: tuple[PhaseFamilyRecord, ...], *, top: int) -> None:
    """Print markdown summary."""
    print("# L1B HSE Anchored Damage Phase Families")
    print()
    for row_key in sorted({(int(row["length"]), int(row["odd_steps"])) for row in rows}):
        length, odd_steps = row_key
        selected = [row for row in rows if (int(row["length"]), int(row["odd_steps"])) == row_key]
        phases = [int(row["point_witness"]) for row in selected]
        counts = Counter(phases)
        ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
        ab_floor = ab_profile.floor_coordinate
        ab_heights = [value - ab_floor for value in ab_profile.fixed_points]
        height_order = sorted(range(length), key=lambda index: ab_heights[index], reverse=True)
        top_phase_set = {phase for phase, _count in counts.most_common(top)}
        top_height_set = set(height_order[:top])
        print(f"## Row ({length},{odd_steps})")
        print()
        print(f"Records: `{len(selected)}`")
        print(f"Distinct witness phases: `{len(counts)}`")
        print(f"Top-{top} witness / top-{top} AB-height overlap: `{len(top_phase_set & top_height_set)}`")
        print(f"Cyclic gap gcd among top-{top} witness phases: `{_cyclic_gap_gcd(list(top_phase_set), length)}`")
        print()
        print("| modulus | top residue count | support | top residues |")
        print("|---:|---:|---:|---:|")
        for modulus in range(2, min(17, length + 1)):
            top_count, support, common = _residue_score(phases, modulus)
            if support <= min(modulus, 8) or top_count / len(phases) >= 0.2:
                print(f"| {modulus} | {top_count} | {support} | `{common}` |")
        print()
        print(
            "| phase | count | frac | hA/mA | h-rank | local max | regions p/J/tail | "
            "eta*n q50/min | near phase q50 | roles k/ell/s |"
        )
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for record in [item for item in records if (item.length, item.odd_steps) == row_key]:
            print(
                f"| {record.phase} | {record.count} | {_fmt(record.count_fraction)} | "
                f"{_fmt(record.ab_height_over_floor)} | {record.ab_height_rank} | "
                f"{record.is_ab_local_max} | "
                f"{record.region_prefix}/{record.region_suffix_j}/{record.region_deficit_tail} | "
                f"{_fmt(record.q50_eta_scaled_n)}/{_fmt(record.min_eta_scaled_n)} | "
                f"{_fmt(record.q50_nearest_phase_distance)} | "
                f"{record.point_is_k}/{record.point_is_ell}/{record.point_is_s} |"
            )
        print()
        print("Top AB-height phases:")
        print(
            ", ".join(
                f"{phase}(h={_fmt(float(ab_heights[phase] / ab_floor))}, count={counts[phase]})"
                for phase in height_order[: min(top, 16)]
            )
        )
        print()


def main() -> None:
    """Run phase family summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--damage-witness-csv", type=Path, required=True)
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--top", type=int, default=16)
    args = parser.parse_args()
    rows = read_records(args.damage_witness_csv)
    records = phase_records(rows, top=args.top)
    print_summary(rows, records, top=args.top)
    if args.record_csv is not None:
        write_records(args.record_csv, records)


if __name__ == "__main__":
    main()
