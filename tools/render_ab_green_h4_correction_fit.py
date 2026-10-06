"""Render H4 correction-fit diagnostics."""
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
    """Read correction-fit prediction rows."""
    with path.open(newline="") as handle:
        return tuple(csv.DictReader(handle))


def parse_float(row: dict[str, str], key: str) -> float:
    """Parse a float field."""
    return float(row[key])


def render(rows: tuple[dict[str, str], ...], *, output: Path) -> None:
    """Render correction diagnostics."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    test_rows = [row for row in rows if row["split"] != "train"]
    train_rows = [row for row in rows if row["split"] == "train"]
    colors = {
        "ordinary": "#64748b",
        "high_error": "#f97316",
        "well_miss": "#2563eb",
    }

    fig, axes = plt.subplots(2, 2, figsize=(12.5, 8.5), dpi=180)
    fig.suptitle("Row (317,200): H4 barrier/overlap correction fit", fontsize=14)

    ax = axes[0][0]
    for label, selected, color in (
        ("baseline test", test_rows, "#dc2626"),
        ("fitted test", test_rows, "#0f766e"),
        ("oracle test", test_rows, "#2563eb"),
    ):
        key = {
            "baseline test": "baseline_error_bits",
            "fitted test": "corrected_error_bits",
            "oracle test": "oracle_error_bits",
        }[label]
        values = sorted(abs(parse_float(row, key)) for row in selected)
        y_values = [(index + 1) / len(values) for index in range(len(values))]
        ax.plot(values, y_values, label=label, color=color, linewidth=2)
    ax.set_xlabel("absolute error (bits)")
    ax.set_ylabel("cumulative share")
    ax.set_title("Test error distribution")
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False, fontsize=8)

    ax = axes[0][1]
    ax.scatter(
        [parse_float(row, "exact_loss_bits") for row in train_rows],
        [parse_float(row, "corrected_loss_bits") for row in train_rows],
        s=12,
        alpha=0.35,
        color="#94a3b8",
        label="train",
        edgecolors="none",
    )
    ax.scatter(
        [parse_float(row, "exact_loss_bits") for row in test_rows],
        [parse_float(row, "corrected_loss_bits") for row in test_rows],
        s=18,
        alpha=0.75,
        color="#0f766e",
        label="test",
        edgecolors="none",
    )
    max_loss = max(
        parse_float(row, "exact_loss_bits")
        for row in rows
    )
    ax.plot([0, max_loss], [0, max_loss], color="#111827", linewidth=1)
    ax.set_xlabel("exact loss (bits)")
    ax.set_ylabel("corrected predicted loss (bits)")
    ax.set_title("Corrected loss calibration")
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False, fontsize=8)

    ax = axes[1][0]
    for status, color in colors.items():
        selected = [row for row in test_rows if row["status"] == status]
        ax.scatter(
            [parse_float(row, "predicted_floor_margin_bits") for row in selected],
            [abs(parse_float(row, "corrected_error_bits")) for row in selected],
            s=18,
            alpha=0.75,
            color=color,
            label=status,
            edgecolors="none",
        )
    ax.set_xlabel("predicted floor margin (bits)")
    ax.set_ylabel("corrected absolute error (bits)")
    ax.set_title("Residual by floor fragility")
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False, fontsize=8)

    ax = axes[1][1]
    for status, color in colors.items():
        selected = [row for row in test_rows if row["status"] == status]
        ax.scatter(
            [parse_float(row, "lowering_overlap_near_predicted_well") for row in selected],
            [abs(parse_float(row, "corrected_error_bits")) for row in selected],
            s=18,
            alpha=0.75,
            color=color,
            label=status,
            edgecolors="none",
        )
    ax.set_xlabel("lowering overlap near predicted well")
    ax.set_ylabel("corrected absolute error (bits)")
    ax.set_title("Residual by overlap")
    ax.grid(True, alpha=0.25)

    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/ab_green_visuals/row_317_200_h4_correction_fit.png"),
    )
    args = parser.parse_args()
    render(read_rows(args.csv), output=args.output)
    print(f"rendered H4 correction-fit display: {args.output}")


if __name__ == "__main__":
    main()
