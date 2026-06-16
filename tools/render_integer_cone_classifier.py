"""Render integer-cone classifier diagnostics."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


def read_rows(path: Path) -> tuple[dict[str, str], ...]:
    """Read classifier rows."""
    with path.open(newline="") as handle:
        return tuple(csv.DictReader(handle))


def parse_float(row: dict[str, str], key: str) -> float:
    """Parse a float field."""
    return float(row[key])


def source_group(source: str) -> str:
    """Collapse detailed source labels for plotting."""
    if source.startswith("supplied:"):
        return "supplied"
    if source == "control_cyclic_hamming_matched":
        return "cyclic matched"
    if source == "control_hamming_matched":
        return "fixed matched"
    if source.startswith("control_top_floor"):
        return "top-floor control"
    if source.startswith("control_random"):
        return "random control"
    return source.replace("control:", "")


def render(rows: tuple[dict[str, str], ...], *, output: Path) -> None:
    """Render classifier scatter diagnostics."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    colors = {
        "supplied": "#dc2626",
        "cyclic matched": "#0f766e",
        "fixed matched": "#2563eb",
        "top-floor control": "#9333ea",
        "random control": "#64748b",
        "AB": "#111827",
    }
    groups = sorted({source_group(row["source"]) for row in rows})

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6), dpi=180)
    fig.suptitle("Integer-cone classifier: supplied words vs symbolic controls", fontsize=14)
    panels = (
        ("ab_hamming_fraction", "floor_ratio", "AB-necklace distance", "AB floor ratio"),
        ("mass_delay", "floor_ratio", "mass delay", "AB floor ratio"),
        (
            "green_floor_loss_bits",
            "green_well_distance_fraction",
            "Green floor loss (bits)",
            "moving-well distance",
        ),
    )
    for ax, (x_key, y_key, x_label, y_label) in zip(axes, panels, strict=True):
        for group in groups:
            selected = [row for row in rows if source_group(row["source"]) == group]
            ax.scatter(
                [parse_float(row, x_key) for row in selected],
                [parse_float(row, y_key) for row in selected],
                s=18 if group == "supplied" else 12,
                alpha=0.8 if group == "supplied" else 0.45,
                color=colors.get(group, "#334155"),
                label=group,
                edgecolors="none",
            )
        ax.set_xlabel(x_label)
        ax.set_ylabel(y_label)
        ax.grid(True, alpha=0.25)
    axes[0].legend(frameon=False, fontsize=8, loc="best")
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/ab_green_visuals/integer_cone_classifier.png"),
    )
    args = parser.parse_args()
    render(read_rows(args.csv), output=args.output)
    print(f"rendered integer-cone classifier display: {args.output}")


if __name__ == "__main__":
    main()
