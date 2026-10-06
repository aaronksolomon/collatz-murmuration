#!/usr/bin/env python3
"""Generate Figure 6 for the integer-admissibility explainer."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).parent.parent
DATA = ROOT / "data"
OUTPUT = ROOT / "docs" / "explanations" / "integer_admissibility_explainer" / "fig3_supply_gap.png"

plt.rcParams.update(
    {
        "font.size": 11,
        "font.family": "sans-serif",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.transparent": False,
    }
)

BLUE = "#2171b5"
ORANGE = "#e6550d"
GREEN = "#31a354"
GRAY = "#aaaaaa"
RED = "#cb181d"
PURPLE = "#6a51a3"


def _read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    supplied_rows = _read_rows(DATA / "ia_supplied_floor_quantiles_20260613.csv")
    baseline_rows = _read_rows(DATA / "ia_random_word_floor_baseline_20260716.csv")
    large_rows = _read_rows(DATA / "ia_uniform_large_row_log_floor_20260716.csv")
    band_rows = _read_rows(DATA / "ia_uniform_median_constant_20260716.csv")

    supplied_n = np.array([float(r["n"]) for r in supplied_rows])
    supplied_median = np.array([float(r["floor_q50"]) for r in supplied_rows])
    supplied_q90 = np.array([float(r["floor_q90"]) for r in supplied_rows])
    supplied_max = np.array([float(r["floor_top"]) for r in supplied_rows])
    positive = np.array([r["evidence_class"] == "positive_return" for r in supplied_rows])

    baseline_n = np.array([float(r["n"]) for r in baseline_rows])
    baseline_median = np.array([float(r["n_floor_q50"]) for r in baseline_rows])
    baseline_q90 = np.array([float(r["n_floor_q90"]) for r in baseline_rows])

    large_n = np.array([float(r["row_n"]) for r in large_rows])
    large_median = np.array([float(r["scaled_p50"]) for r in large_rows])
    large_q90 = np.array([float(r["scaled_p90"]) for r in large_rows])

    band_n = np.array([float(r["row_n"]) for r in band_rows])
    band_center = np.array([float(r["scaled_median"]) for r in band_rows])
    band_low = np.array([float(r["median_band_low"]) for r in band_rows])
    band_high = np.array([float(r["median_band_high"]) for r in band_rows])

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # --- Left: raw floor-ratio quantiles vs 1/n (linearity of C/n law) ---
    ax = axes[0]
    inv_n = 1.0 / supplied_n
    inv_baseline = 1.0 / baseline_n

    ax.scatter(inv_n, supplied_median, color=GREEN, marker="o", s=55, label="supplied median", zorder=3)
    ax.scatter(inv_n, supplied_q90, color=ORANGE, marker="s", s=55, label="supplied 90th percentile", zorder=3)
    ax.scatter(inv_n, supplied_max, color=RED, marker="^", s=65, label="supplied sample maximum", zorder=3)
    ax.scatter(inv_baseline, baseline_median / baseline_n, color=BLUE, marker="o", s=45,
               label="uniform median", zorder=3)
    ax.scatter(inv_baseline, baseline_q90 / baseline_n, color=PURPLE, marker="s", s=45,
               label="uniform 90th percentile", zorder=3)
    ax.scatter(
        inv_n[~positive], supplied_median[~positive],
        facecolors="none", edgecolors="black", s=90, linewidths=1.2,
        label="weak/negative return quality", zorder=4,
    )

    max_x = max(inv_n.max(), inv_baseline.max())
    ref_x = np.array([0.0, max_x * 1.05])
    ax.plot(ref_x, 25.04 * ref_x, color=GRAY, linewidth=2, label="r = 25/n reference")
    ax.fill_between(ref_x, 24.87 * ref_x, 25.21 * ref_x, color=BLUE, alpha=0.10,
                    label="C in [24.87, 25.21]")

    ax.set_xlim(0, max_x * 1.08)
    ax.set_ylim(0, 0.78)
    ax.set_xlabel(r"inverse row length  $1/n$   (a $C/n$ law is linear)", fontsize=11)
    ax.set_ylabel(r"AB-normalized floor ratio  $r = m(w) / m_A$", fontsize=11)
    ax.set_title("Raw floor quantiles versus 1/n", fontsize=11)
    ax.legend(fontsize=8.5, loc="upper left")

    # --- Right: row-scaled quantiles (log scale) ---
    ax = axes[1]
    all_n = np.concatenate([baseline_n, large_n])
    all_median = np.concatenate([baseline_median, large_median])
    all_q90 = np.concatenate([baseline_q90, large_q90])
    sort_idx = np.argsort(all_n)
    all_n = all_n[sort_idx]
    all_median = all_median[sort_idx]
    all_q90 = all_q90[sort_idx]

    ax.scatter(supplied_n, supplied_n * supplied_median, color=GREEN, marker="o", s=55,
               label="supplied median", zorder=3)
    ax.scatter(supplied_n, supplied_n * supplied_q90, color=ORANGE, marker="s", s=55,
               label="supplied 90th percentile", zorder=3)
    ax.plot(all_n, all_median, color=BLUE, linestyle="--", linewidth=1.8,
            label="uniform median", zorder=2)
    ax.scatter(all_n, all_median, color=BLUE, marker="o", s=35, zorder=3)
    ax.plot(all_n, all_q90, color=PURPLE, linestyle="-.", linewidth=1.8,
            label="uniform 90th percentile", zorder=2)
    ax.scatter(all_n, all_q90, color=PURPLE, marker="s", s=35, zorder=3)

    ax.errorbar(
        band_n, band_center,
        yerr=[band_center - band_low, band_high - band_center],
        fmt="D", color=BLUE, ecolor=GRAY, elinewidth=2, capsize=0,
        markersize=7, markeredgecolor="black", markeredgewidth=0.8,
        label="simultaneous 99% median intervals", zorder=4,
    )
    ax.axhspan(24.87, 25.21, color=BLUE, alpha=0.10, label="common median C in [24.87, 25.21]")
    ax.axhline(25.04, color=GRAY, linestyle=":", linewidth=1.8)

    ax.set_xscale("log")
    supplied_scaled_q90 = supplied_n * supplied_q90
    y_top = np.nanpercentile(np.concatenate([all_q90, supplied_scaled_q90]), 97) * 1.35
    ax.set_ylim(0, y_top)
    ax.set_xlabel("row length  $n$", fontsize=11)
    ax.set_ylabel("row-scaled floor ratio  $nr$", fontsize=11)
    ax.set_title("Row-scaled quantiles across six orders of magnitude", fontsize=11)
    ax.legend(fontsize=8.5, loc="upper left")

    fig.suptitle(
        "Figure 6: Raw bulk floor signal by population",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, dpi=130, bbox_inches="tight")
    plt.close(fig)
    print(OUTPUT, flush=True)


if __name__ == "__main__":
    main()
