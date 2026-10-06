"""Render integer-cone certificate geometry."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_integer_cone_certificate import (
    ProbeRecord,
    dedupe,
    parse_row,
    read_classifier_csv,
    read_supplied_csv,
    select_records,
)


def certificate_value(record: ProbeRecord) -> float:
    """Return the simple Green plus delay certificate."""
    return 0.1 * record.green_floor_loss_bits + record.mass_delay - record.floor


def render(
    records: tuple[ProbeRecord, ...],
    *,
    row: tuple[int, int],
    output: Path,
) -> None:
    """Render certificate geometry."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    groups = (
        ("supplied", "supplied", "o", "#2563eb"),
        ("ab_local_top_floor", "AB-local top floor", "^", "#9333ea"),
        ("cyclic_matched", "cyclic matched", "s", "#0f766e"),
    )
    fig, axes = plt.subplots(1, 3, figsize=(15.2, 4.6), dpi=180)
    fig.suptitle(
        f"Row ({row[0]},{row[1]}) integer-frontier certificate geometry",
        fontsize=14,
    )

    for group, label, marker, color in groups:
        selected = [record for record in records if record.group == group]
        if not selected:
            continue
        axes[0].scatter(
            [record.floor for record in selected],
            [record.mass_delay for record in selected],
            c=[record.green_floor_loss_bits for record in selected],
            cmap="viridis",
            s=34,
            marker=marker,
            edgecolor=color,
            linewidth=0.75,
            alpha=0.86,
            label=label,
        )
        axes[1].scatter(
            [record.floor for record in selected],
            [record.green_floor_loss_bits for record in selected],
            c=[record.mass_delay for record in selected],
            cmap="magma",
            s=34,
            marker=marker,
            edgecolor=color,
            linewidth=0.75,
            alpha=0.86,
            label=label,
        )
        axes[2].scatter(
            [record.floor for record in selected],
            [certificate_value(record) for record in selected],
            s=34,
            marker=marker,
            color=color,
            alpha=0.78,
            label=label,
        )

    axes[0].axvline(0.2, color="#334155", linewidth=1.0, linestyle="--", alpha=0.8)
    axes[0].axhline(0.35, color="#334155", linewidth=1.0, linestyle="--", alpha=0.8)
    axes[0].set_xlabel("AB floor ratio")
    axes[0].set_ylabel("mass delay")
    axes[0].set_title("Forbidden corner: high floor / low delay")

    axes[1].axvline(0.2, color="#334155", linewidth=1.0, linestyle="--", alpha=0.8)
    axes[1].axhline(2.5, color="#334155", linewidth=1.0, linestyle="--", alpha=0.8)
    axes[1].set_xlabel("AB floor ratio")
    axes[1].set_ylabel("Green floor loss")
    axes[1].set_title("High floor / low Green loss")

    axes[2].axhline(0.0, color="#334155", linewidth=1.0, linestyle="--", alpha=0.8)
    axes[2].set_xlabel("AB floor ratio")
    axes[2].set_ylabel("0.1 Green + delay - floor")
    axes[2].set_title("Simple certificate value")

    for ax in axes:
        ax.grid(True, alpha=0.25)
    axes[0].legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--supplied-csv", action="append", type=Path, required=True)
    parser.add_argument("--control-csv", action="append", type=Path, required=True)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--min-floor", type=float, default=0.15)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/ab_green_visuals/integer_cone_certificate.png"),
    )
    args = parser.parse_args()

    supplied = tuple(record for path in args.supplied_csv for record in read_supplied_csv(path))
    controls = tuple(
        record
        for path in args.control_csv
        for record in read_classifier_csv(path)
        if record.group in {"ab_local_top_floor", "cyclic_matched"}
    )
    records = select_records(
        dedupe((*supplied, *controls)),
        row=args.row,
        min_floor=args.min_floor,
    )
    render(records, row=args.row, output=args.output)
    print(f"rendered integer-cone certificate display: {args.output}")


if __name__ == "__main__":
    main()
