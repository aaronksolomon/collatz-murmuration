"""Scan primitive AB slope classes for the Layer 0 quantity."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from math import gcd
from pathlib import Path
from statistics import mean

from tools.probe_ab_layer0_shape import Layer0Row, _fraction_text, scan_layer0_rows


@dataclass(frozen=True)
class PrimitiveSlopeClass:
    """One primitive AB slope class observed in a Layer 0 scan."""

    primitive_n: int
    primitive_u: int
    sample_count: int
    max_multiple: int
    epsilon_at_primitive: float
    z_at_primitive: int
    m_a: Fraction
    q_value: float
    first_row_n: int
    first_row_u: int


def primitive_slope_key(row: Layer0Row) -> tuple[int, int, int]:
    """Return primitive row coordinates and scaling factor."""
    divisor = gcd(row.n, row.u)
    return row.n // divisor, row.u // divisor, divisor


def is_primitive_ab_row(row: Layer0Row) -> bool:
    """Return whether the AB-supported row is primitive in slope coordinates."""
    primitive_n, primitive_u, multiple = primitive_slope_key(row)
    return row.ab_supported and multiple == 1 and primitive_n == row.n and primitive_u == row.u


def collapse_primitive_slope_classes(rows: list[Layer0Row]) -> list[PrimitiveSlopeClass]:
    """Group AB-supported rows by primitive slope class."""
    groups: dict[tuple[int, int], list[tuple[Layer0Row, int]]] = {}
    for row in rows:
        if not row.ab_supported or row.m_a is None or row.q_value is None:
            continue
        primitive_n, primitive_u, multiple = primitive_slope_key(row)
        groups.setdefault((primitive_n, primitive_u), []).append((row, multiple))

    classes: list[PrimitiveSlopeClass] = []
    for (primitive_n, primitive_u), entries in groups.items():
        entries.sort(key=lambda item: item[1])
        base_row, base_multiple = entries[0]
        assert base_row.m_a is not None
        assert base_row.q_value is not None
        classes.append(
            PrimitiveSlopeClass(
                primitive_n=primitive_n,
                primitive_u=primitive_u,
                sample_count=len(entries),
                max_multiple=max(multiple for _, multiple in entries),
                epsilon_at_primitive=base_row.epsilon / base_multiple,
                z_at_primitive=base_row.z // base_multiple,
                m_a=base_row.m_a,
                q_value=base_row.q_value,
                first_row_n=base_row.n,
                first_row_u=base_row.u,
            )
        )
    classes.sort(key=lambda item: item.q_value, reverse=True)
    return classes


def primitive_ab_rows(rows: list[Layer0Row]) -> list[Layer0Row]:
    """Return only primitive AB-supported rows from a Layer 0 scan."""
    return [row for row in rows if is_primitive_ab_row(row)]


def write_csv(classes: list[PrimitiveSlopeClass], output_path: Path) -> None:
    """Write primitive slope classes to CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=(
                "primitive_n",
                "primitive_u",
                "primitive_z",
                "sample_count",
                "max_multiple",
                "epsilon_at_primitive",
                "m_a_fraction",
                "m_a_float",
                "q_value",
                "first_row_n",
                "first_row_u",
            ),
        )
        writer.writeheader()
        for item in classes:
            writer.writerow(
                {
                    "primitive_n": item.primitive_n,
                    "primitive_u": item.primitive_u,
                    "primitive_z": item.z_at_primitive,
                    "sample_count": item.sample_count,
                    "max_multiple": item.max_multiple,
                    "epsilon_at_primitive": f"{item.epsilon_at_primitive:.12f}",
                    "m_a_fraction": _fraction_text(item.m_a),
                    "m_a_float": f"{float(item.m_a):.12f}",
                    "q_value": f"{item.q_value:.12f}",
                    "first_row_n": item.first_row_n,
                    "first_row_u": item.first_row_u,
                }
            )


def render_summary(classes: list[PrimitiveSlopeClass], *, min_n: int, max_n: int) -> str:
    """Return a compact markdown summary of primitive slope classes."""
    lines = [
        "# AB Layer 0 Primitive Slope Classes",
        "",
        f"- Source scan range: `n = {min_n}..{max_n}`",
        f"- Primitive AB words/classes: `{len(classes)}`",
    ]
    if classes:
        lines.extend(
            [
                f"- Max class `Q`: `{classes[0].q_value:.6f}`",
                f"- Mean class `Q`: `{mean(item.q_value for item in classes):.6f}`",
                "",
                "## Top primitive classes by `Q`",
                "",
                "| primitive (n,u) | z | eps_prim | samples | max mult | m_A | Q |",
                "| --- | --- | --- | --- | --- | --- | --- |",
            ]
        )
        for item in classes[:15]:
            lines.append(
                f"| ({item.primitive_n}, {item.primitive_u}) | {item.z_at_primitive} | "
                f"{item.epsilon_at_primitive:.6f} | {item.sample_count} | {item.max_multiple} | "
                f"{_fraction_text(item.m_a)} | {item.q_value:.6f} |"
            )
    return "\n".join(lines) + "\n"


def write_summary(classes: list[PrimitiveSlopeClass], output_path: Path, *, min_n: int, max_n: int) -> None:
    """Write the markdown summary."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_summary(classes, min_n=min_n, max_n=max_n), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=1, help="minimum row length to scan")
    parser.add_argument("--max-n", type=int, default=200, help="maximum row length to scan")
    parser.add_argument(
        "--csv",
        type=Path,
        default=None,
        help="output CSV path (default: working_data/ab_layer0_primitive_slopes_nMIN_MAX.csv)",
    )
    parser.add_argument(
        "--summary-md",
        type=Path,
        default=None,
        help="output markdown path (default: working_data/ab_layer0_primitive_slopes_nMIN_MAX.md)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = scan_layer0_rows(min_n=args.min_n, max_n=args.max_n)
    classes = collapse_primitive_slope_classes(rows)

    stem = f"ab_layer0_primitive_slopes_n{args.min_n}_{args.max_n}"
    csv_path = args.csv or Path("working_data") / f"{stem}.csv"
    summary_path = args.summary_md or Path("working_data") / f"{stem}.md"

    write_csv(classes, csv_path)
    write_summary(classes, summary_path, min_n=args.min_n, max_n=args.max_n)

    print(f"wrote {csv_path}")
    print(f"wrote {summary_path}")
    print(f"collapsed to {len(classes)} primitive AB slope classes")


if __name__ == "__main__":
    main()
