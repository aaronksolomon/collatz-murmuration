"""Render AB/Green row visuals from retained frontier records."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class FrontierWord:
    """One retained supplied frontier/top record."""

    source: str
    set_name: str
    rank: int
    word: tuple[int, ...]
    floor: float
    mass_delay: float

    @property
    def word_id(self) -> str:
        """Return a compact stable word label."""
        return f"{self.source}:{self.set_name}:{self.rank}"


def fraction_log2(value: Fraction) -> float:
    """Return approximate log2 for a positive fraction."""
    if value <= 0:
        raise ValueError("fraction_log2 requires a positive value")
    return log2(value.numerator) - log2(value.denominator)


def read_records(path: Path, *, row: tuple[int, int]) -> tuple[FrontierWord, ...]:
    """Read word-preserving frontier CSV records for one row."""
    records = []
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        for line in reader:
            if (int(line["length"]), int(line["odd_steps"])) != row:
                continue
            records.append(
                FrontierWord(
                    source=path.stem,
                    set_name=line["set"],
                    rank=int(line["rank"]),
                    word=tuple(int(char) for char in line["word"].strip()),
                    floor=float(line["floor"]),
                    mass_delay=float(line["mass_delay"]),
                )
            )
    return tuple(records)


def unique_records(records: tuple[FrontierWord, ...]) -> tuple[FrontierWord, ...]:
    """Keep first record for each exact word."""
    seen = set()
    kept = []
    for record in records:
        word_int = parity_vector_to_int(record.word)
        if word_int in seen:
            continue
        seen.add(word_int)
        kept.append(record)
    return tuple(kept)


def floor_profile(word: tuple[int, ...]) -> tuple[float, ...]:
    """Return exact log2 cyclic floor profile."""
    return tuple(fraction_log2(value) for value in cyclic_cocycle_profile(word).fixed_points)


def render_floor_delay_scatter(
    records: tuple[FrontierWord, ...],
    *,
    output: Path,
) -> None:
    """Render retained supplied floor/delay scatter."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8.5, 5.5), dpi=180)
    groups = {}
    for record in records:
        groups.setdefault(record.source, []).append(record)
    colors = ("#2563eb", "#dc2626", "#16a34a", "#9333ea")
    for color, (source, group) in zip(colors, groups.items(), strict=False):
        ax.scatter(
            [record.mass_delay for record in group],
            [record.floor for record in group],
            s=28,
            alpha=0.75,
            label=source.replace("step3_mass_delay_frontier_", ""),
            color=color,
            edgecolor="white",
            linewidth=0.4,
        )
    ax.axhline(0.2, color="#111827", linewidth=1.0, linestyle="--", alpha=0.6)
    ax.axvline(0.35, color="#111827", linewidth=1.0, linestyle="--", alpha=0.6)
    ax.set_xlabel("mass delay")
    ax.set_ylabel("AB floor ratio")
    ax.set_title("Row (317,200): supplied floor-delay frontier")
    ax.grid(True, alpha=0.25)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def render_profile_overlay(
    records: tuple[FrontierWord, ...],
    *,
    row: tuple[int, int],
    output: Path,
    top: int,
) -> None:
    """Render AB and selected exact floor profiles."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    ab_word = uniform_ab_parity_vector(*row)
    selected = sorted(records, key=lambda item: item.floor, reverse=True)[:top]
    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=180)
    ax.plot(floor_profile(ab_word), label="AB", color="#111827", linewidth=2.0)
    colors = ("#2563eb", "#dc2626", "#16a34a", "#9333ea", "#ea580c")
    for color, record in zip(colors, selected, strict=False):
        ax.plot(
            floor_profile(record.word),
            label=f"{record.set_name} {record.rank}: floor={record.floor:.3f}",
            color=color,
            linewidth=1.1,
            alpha=0.85,
        )
    active_wells = cyclic_cocycle_profile(ab_word).active_wells
    ab_profile = floor_profile(ab_word)
    ax.scatter(
        list(active_wells),
        [ab_profile[index] for index in active_wells],
        color="#111827",
        s=34,
        zorder=3,
        label="AB active well",
    )
    ax.set_xlabel("cyclic coordinate")
    ax.set_ylabel("log2(rho / D)")
    ax.set_title("Row (317,200): exact cyclic floor profiles")
    ax.grid(True, alpha=0.25)
    ax.legend(fontsize=7, loc="best")
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def render_defect_overlay(
    records: tuple[FrontierWord, ...],
    *,
    row: tuple[int, int],
    output: Path,
    top: int,
) -> None:
    """Render selected exact defects relative to AB."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    ab_word = uniform_ab_parity_vector(*row)
    ab_values = floor_profile(ab_word)
    selected = sorted(records, key=lambda item: item.floor, reverse=True)[:top]
    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=180)
    colors = ("#2563eb", "#dc2626", "#16a34a", "#9333ea", "#ea580c")
    for color, record in zip(colors, selected, strict=False):
        values = floor_profile(record.word)
        ax.plot(
            [value - ab for value, ab in zip(values, ab_values, strict=True)],
            label=f"{record.set_name} {record.rank}: floor={record.floor:.3f}",
            color=color,
            linewidth=1.15,
            alpha=0.9,
        )
    ax.axhline(0.0, color="#111827", linewidth=1.0, linestyle="--", alpha=0.7)
    for well in cyclic_cocycle_profile(ab_word).active_wells:
        ax.axvline(well, color="#111827", linewidth=1.0, linestyle=":", alpha=0.75)
    ax.set_xlabel("cyclic coordinate")
    ax.set_ylabel("log2 profile difference from AB")
    ax.set_title("Row (317,200): supplied exact profile defects")
    ax.grid(True, alpha=0.25)
    ax.legend(fontsize=7, loc="best")
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--frontier-csv", action="append", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("working_data/ab_green_visuals"))
    parser.add_argument("--top", type=int, default=5)
    args = parser.parse_args()
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    records = unique_records(
        tuple(
            record
            for path in args.frontier_csv
            for record in read_records(path, row=args.row)
        )
    )
    render_floor_delay_scatter(
        records,
        output=args.output_dir / f"row_{args.row[0]}_{args.row[1]}_floor_delay.png",
    )
    render_profile_overlay(
        records,
        row=args.row,
        output=args.output_dir / f"row_{args.row[0]}_{args.row[1]}_profiles.png",
        top=args.top,
    )
    render_defect_overlay(
        records,
        row=args.row,
        output=args.output_dir / f"row_{args.row[0]}_{args.row[1]}_defects.png",
        top=args.top,
    )
    print(f"rendered {len(records)} records to {args.output_dir}")


if __name__ == "__main__":
    main()
