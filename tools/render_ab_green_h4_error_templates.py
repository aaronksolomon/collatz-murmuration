"""Render H4 error-template classification summaries."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


def bucket(value: int, width: int) -> str:
    """Return integer bucket label."""
    start = width * (value // width)
    return f"{start}-{start + width - 1}"


def read_rows(path: Path) -> tuple[dict[str, str], ...]:
    """Read classified H4 rows."""
    with path.open(newline="") as handle:
        return tuple(csv.DictReader(handle))


def render(rows: tuple[dict[str, str], ...], *, output: Path) -> None:
    """Render status and separation summaries."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.parent.mkdir(parents=True, exist_ok=True)
    status_counts = Counter(row["status"] for row in rows)
    bad_rows = [row for row in rows if row["status"] in {"invalid", "high_error"}]
    bucket_counts = Counter((row["status"], bucket(int(row["cross_sep"]), 8)) for row in bad_rows)
    template_counts = Counter((row["status"], row["template"]) for row in bad_rows)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), dpi=180)
    fig.suptitle("Row (317,200): H4 interaction/error templates", fontsize=14)

    ax = axes[0]
    labels, values = zip(*status_counts.most_common(), strict=True)
    ax.bar(labels, values, color=["#64748b", "#f97316", "#dc2626", "#2563eb"][: len(labels)])
    ax.set_ylabel("count")
    ax.set_title("Prediction status")
    ax.tick_params(axis="x", rotation=25)
    ax.grid(True, axis="y", alpha=0.25)

    ax = axes[1]
    bucket_items = bucket_counts.most_common(14)
    bucket_labels = [f"{status}\n{label}" for (status, label), _count in bucket_items]
    bucket_values = [count for _key, count in bucket_items]
    ax.bar(bucket_labels, bucket_values, color="#9333ea")
    ax.set_ylabel("count")
    ax.set_title("Cross-separation buckets")
    ax.tick_params(axis="x", rotation=55)
    ax.grid(True, axis="y", alpha=0.25)

    ax = axes[2]
    template_items = template_counts.most_common(10)
    template_labels = [
        f"{status} #{index + 1}"
        for index, ((status, _template), _count) in enumerate(template_items)
    ]
    template_values = [count for _key, count in template_items]
    ax.bar(template_labels, template_values, color="#0f766e")
    ax.set_ylabel("count")
    ax.set_title("Top local-context templates")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/ab_green_visuals/row_317_200_h4_error_templates.png"),
    )
    args = parser.parse_args()
    render(read_rows(args.csv), output=args.output)
    print(f"rendered H4 error-template display: {args.output}")


if __name__ == "__main__":
    main()
