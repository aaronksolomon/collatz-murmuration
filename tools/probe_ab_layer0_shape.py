"""Probe the Layer 0 AB floor-collapse shape in positive-D rows.

This tool scans positive-denominator rows and records the AB-layer quantity

    Q(n, u) = m_A(n, u) * epsilon(n, u) / (n - u),

where ``m_A`` is the exact AB cocycle floor coordinate and
``epsilon = n - u * log_2(3)``.  The AB model is only defined on rows that can
be written in A/B blocks, so unsupported positive-D rows are marked but not
forced through a fake AB profile.
"""

from __future__ import annotations

import argparse
import csv
import math
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from statistics import mean
from typing import Iterable

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import max_one_count_positive_denom, uniform_ab_parity_vector

LOG2_3 = math.log2(3.0)


@dataclass(frozen=True)
class Layer0Row:
    """One positive-D row sample for the Layer 0 AB-shape scan."""

    n: int
    u: int
    z: int
    positive_d_u_max: int
    u_offset_from_positive_edge: int
    epsilon: float
    ab_supported: bool
    status: str
    m_a: Fraction | None
    q_value: float | None


def is_ab_supported_row(n: int, u: int) -> bool:
    """Return whether ``(n, u)`` admits the AB block model."""
    z = n - u
    return z >= 1 and u >= z


def compute_layer0_row(n: int, u: int) -> Layer0Row:
    """Return the Layer 0 probe data for one positive-D row."""
    if n <= 0:
        raise ValueError("n must be positive")
    positive_d_u_max = max_one_count_positive_denom(n)
    if u <= 0 or u > positive_d_u_max:
        raise ValueError("u must lie in the positive-D regime for the given n")

    z = n - u
    epsilon = n - u * LOG2_3
    ab_supported = is_ab_supported_row(n, u)
    if not ab_supported:
        return Layer0Row(
            n=n,
            u=u,
            z=z,
            positive_d_u_max=positive_d_u_max,
            u_offset_from_positive_edge=positive_d_u_max - u,
            epsilon=epsilon,
            ab_supported=False,
            status="outside_ab_strip",
            m_a=None,
            q_value=None,
        )

    word = uniform_ab_parity_vector(n, u)
    profile = cyclic_cocycle_profile(word)
    m_a = profile.floor_coordinate
    q_value = float(m_a) * epsilon / z
    return Layer0Row(
        n=n,
        u=u,
        z=z,
        positive_d_u_max=positive_d_u_max,
        u_offset_from_positive_edge=positive_d_u_max - u,
        epsilon=epsilon,
        ab_supported=True,
        status="ab_supported",
        m_a=m_a,
        q_value=q_value,
    )


def scan_layer0_rows(*, min_n: int, max_n: int) -> list[Layer0Row]:
    """Scan every positive-D row in the requested length range."""
    if min_n <= 0:
        raise ValueError("min_n must be positive")
    if max_n < min_n:
        raise ValueError("max_n must be at least min_n")

    rows: list[Layer0Row] = []
    for n in range(min_n, max_n + 1):
        for u in range(1, max_one_count_positive_denom(n) + 1):
            rows.append(compute_layer0_row(n, u))
    return rows


def _fraction_text(value: Fraction | None) -> str:
    if value is None:
        return ""
    return f"{value.numerator}/{value.denominator}"


def write_csv(rows: Iterable[Layer0Row], output_path: Path) -> None:
    """Write the row scan to CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=(
                "n",
                "u",
                "z",
                "positive_d_u_max",
                "u_offset_from_positive_edge",
                "epsilon",
                "ab_supported",
                "status",
                "m_a_fraction",
                "m_a_float",
                "q_value",
            ),
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "n": row.n,
                    "u": row.u,
                    "z": row.z,
                    "positive_d_u_max": row.positive_d_u_max,
                    "u_offset_from_positive_edge": row.u_offset_from_positive_edge,
                    "epsilon": f"{row.epsilon:.12f}",
                    "ab_supported": int(row.ab_supported),
                    "status": row.status,
                    "m_a_fraction": _fraction_text(row.m_a),
                    "m_a_float": "" if row.m_a is None else f"{float(row.m_a):.12f}",
                    "q_value": "" if row.q_value is None else f"{row.q_value:.12f}",
                }
            )


def render_summary(rows: list[Layer0Row], *, min_n: int, max_n: int) -> str:
    """Return a compact markdown summary for the Layer 0 row scan."""
    total_rows = len(rows)
    supported = [row for row in rows if row.ab_supported]
    unsupported = [row for row in rows if not row.ab_supported]
    q_rows = [row for row in supported if row.q_value is not None]
    q_rows.sort(key=lambda row: row.q_value if row.q_value is not None else -math.inf, reverse=True)

    lines = [
        "# AB Layer 0 Shape Probe",
        "",
        f"- Scan range: `n = {min_n}..{max_n}`",
        f"- Positive-D rows scanned: `{total_rows}`",
        f"- AB-supported rows: `{len(supported)}`",
        f"- Positive-D rows outside AB strip: `{len(unsupported)}`",
    ]
    if q_rows:
        max_q = q_rows[0].q_value
        mean_q = mean(row.q_value for row in q_rows if row.q_value is not None)
        lines.extend(
            [
                f"- `Q` max on AB-supported rows: `{max_q:.6f}`",
                f"- `Q` mean on AB-supported rows: `{mean_q:.6f}`",
                "",
                "## Top `Q` rows",
                "",
                "| n | u | z | offset | epsilon | m_A | Q |",
                "| --- | --- | --- | --- | --- | --- | --- |",
            ]
        )
        for row in q_rows[:12]:
            assert row.m_a is not None
            assert row.q_value is not None
            lines.append(
                "| "
                + " | ".join(
                    (
                        str(row.n),
                        str(row.u),
                        str(row.z),
                        str(row.u_offset_from_positive_edge),
                        f"{row.epsilon:.6f}",
                        _fraction_text(row.m_a),
                        f"{row.q_value:.6f}",
                    )
                )
                + " |"
            )

        grouped: dict[int, list[float]] = {}
        for row in q_rows:
            assert row.q_value is not None
            grouped.setdefault(row.u_offset_from_positive_edge, []).append(row.q_value)
        lines.extend(
            [
                "",
                "## `Q` by positive-edge offset",
                "",
                "| offset | AB rows | mean Q | max Q |",
                "| --- | --- | --- | --- |",
            ]
        )
        for offset in sorted(grouped):
            values = grouped[offset]
            lines.append(
                f"| {offset} | {len(values)} | {mean(values):.6f} | {max(values):.6f} |"
            )

    if unsupported:
        unsupported_ns = sorted({row.n for row in unsupported})
        lines.extend(
            [
                "",
                "## Domain note",
                "",
                "Rows marked `outside_ab_strip` still satisfy positive `D`, but the A/B block model is not defined there because `u < n-u`.",
                f"The unsupported rows in this scan occur for lengths `{unsupported_ns[0]}..{unsupported_ns[-1]}`.",
            ]
        )
    return "\n".join(lines) + "\n"


def write_summary(rows: list[Layer0Row], output_path: Path, *, min_n: int, max_n: int) -> None:
    """Write the markdown summary."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        render_summary(rows, min_n=min_n, max_n=max_n),
        encoding="utf-8",
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=1, help="minimum row length to scan")
    parser.add_argument("--max-n", type=int, default=200, help="maximum row length to scan")
    parser.add_argument(
        "--csv",
        type=Path,
        default=None,
        help="output CSV path (default: working_data/ab_layer0_shape_nMIN_MAX.csv)",
    )
    parser.add_argument(
        "--summary-md",
        type=Path,
        default=None,
        help="output markdown path (default: working_data/ab_layer0_shape_nMIN_MAX.md)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = scan_layer0_rows(min_n=args.min_n, max_n=args.max_n)

    stem = f"ab_layer0_shape_n{args.min_n}_{args.max_n}"
    csv_path = args.csv or Path("working_data") / f"{stem}.csv"
    summary_path = args.summary_md or Path("working_data") / f"{stem}.md"

    write_csv(rows, csv_path)
    write_summary(rows, summary_path, min_n=args.min_n, max_n=args.max_n)

    supported = sum(1 for row in rows if row.ab_supported)
    print(f"wrote {csv_path}")
    print(f"wrote {summary_path}")
    print(f"scanned {len(rows)} positive-D rows; {supported} AB-supported")


if __name__ == "__main__":
    main()
