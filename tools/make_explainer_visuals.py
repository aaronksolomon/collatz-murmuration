#!/usr/bin/env python3
"""Generate illustrative figures for the integer-admissibility explainer.

These are designed for a reader who already understands AB minimax and wants
to understand (a) why that alone doesn't bound large cycles, (b) what integer
supply is, and (c) how the periodic closure-gap recurrence works.

Run with:
    uv run python tools/make_explainer_visuals.py
"""

from __future__ import annotations

import csv
import json
import sys
from decimal import Decimal, localcontext
from itertools import combinations
from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent))

from collatz.cycles import (
    cycle_denominator,
    cyclic_numerator,
    cyclic_rotations,
    uniform_ab_parity_vector,
)

OUT = Path(__file__).parent.parent / "docs" / "integer_admissibility_explainer"
OUT.mkdir(exist_ok=True)
EXPLANATIONS_OUT = Path(__file__).parent.parent / "docs" / "explanations" / "integer_admissibility_explainer"
EXPLANATIONS_OUT.mkdir(exist_ok=True)
WORKING_DATA = Path(__file__).parent.parent / "working_data"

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


# ── helpers ──────────────────────────────────────────────────────────────────


def floor_of_word(word: tuple[int, ...]) -> float:
    """Return the minimum cyclic fixed-point coordinate as a float."""
    D = cycle_denominator(word)
    if D <= 0:
        return float("nan")
    rho_min = min(cyclic_numerator(rot) for rot in cyclic_rotations(word))
    return rho_min / D


def cyclic_profile_floats(word: tuple[int, ...]) -> list[float]:
    """Return all cyclic fixed-point coordinates (one per rotation) as floats."""
    D = cycle_denominator(word)
    return [cyclic_numerator(rot) / D for rot in cyclic_rotations(word)]


def all_words_for_row(n: int, u: int) -> list[tuple[int, ...]]:
    """Return all binary words of length n with exactly u ones."""
    words = []
    for positions in combinations(range(n), u):
        w = [0] * n
        for p in positions:
            w[p] = 1
        words.append(tuple(w))
    return words


def read_csv_records(relative_path: str) -> list[dict[str, str]]:
    """Read probe records used by data-facing explainer figures."""
    path = WORKING_DATA / relative_path
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


# ── Figure 1: What is a parity word and a near-return ────────────────────────


def fig1_parity_word_and_near_return() -> None:
    """Two-panel figure: (a) trajectory with parity labels, (b) cycle equation."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # --- Left: a concrete short trajectory with parity word shown ---
    ax = axes[0]

    # Match the seven-step worked example in the explainer.
    n, u = 7, 4
    word = (1, 1, 1, 0, 1, 0, 0)
    D = cycle_denominator(word)
    rho = cyclic_numerator(word)

    # Show an actual shortcut trajectory; assert that every requested branch matches parity.
    x = 7
    traj = [x]
    bits_used = []
    for bit in word:
        if x % 2 != bit:
            raise AssertionError(f"word bit {bit} does not match parity of {x}")
        if bit == 1:
            x = (3 * x + 1) // 2
        else:
            x = x // 2
        traj.append(x)
        bits_used.append(bit)

    steps = list(range(len(traj)))
    ax.plot(steps, traj, "o-", color=BLUE, linewidth=2, markersize=8, zorder=3)

    # Label each step with the parity bit
    bit_labels = [""] + [f"$w_{i}={b}$" for i, b in enumerate(bits_used)]
    for i, (s, v, lab) in enumerate(zip(steps, traj, bit_labels)):
        ax.annotate(
            f"{v}",
            xy=(s, v),
            xytext=(s, v + 1.2),
            ha="center",
            fontsize=9.5,
            color=BLUE,
        )
        if lab:
            color = RED if bits_used[i - 1] == 1 else GREEN
            ax.annotate(
                lab,
                xy=((s - 1 + s) / 2, (traj[i - 1] + v) / 2),
                ha="center",
                fontsize=8.5,
                color=color,
            )

    ax.axhline(traj[0], color=GRAY, linestyle="--", linewidth=1, alpha=0.7)
    ax.axhline(traj[-1], color=ORANGE, linestyle=":", linewidth=1.5, alpha=0.8)

    ax.set_xlabel("Step", fontsize=11)
    ax.set_ylabel("Value", fontsize=11)
    ax.set_title(
        f"Integer start $x_0=7$: $n={n}$ steps, $u={u}$ odd steps\nWord $w = {list(word)}$",
        fontsize=11,
    )
    ax.set_xticks(steps)
    ax.set_xticklabels([f"{s}" for s in steps])
    ax.set_ylim(min(traj) - 1.5, max(traj) + 4.0)

    handles = [
        mpatches.Patch(color=RED, label="Odd step: $T_1(x)=(3x+1)/2$"),
        mpatches.Patch(color=GREEN, label="Even step: $T_0(x)=x/2$"),
    ]
    ax.legend(
        handles=handles,
        fontsize=9,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.18),
        ncol=2,
    )

    # --- Right: the cycle equation schematic ---
    ax = axes[1]
    ax.axis("off")

    eq_box = (
        "After $n$ steps the map composes to:\n\n"
        r"  $T_w(x) = \dfrac{3^u \cdot x + \rho(w)}{2^n}$"
        "\n\n"
        r"For a cycle we need $T_w(x) = x$:" + "\n\n"
        r"  $\rho(w) = D \cdot x,$   where $D = 2^n - 3^u$"
        "\n\n"
        "So $x = \\rho(w)/D$.  For an integer cycle:\n"
        r"  • $D > 0$  (positive-denominator row)" + "\n"
        r"  • $D \mid \rho(w)$  (integrality)" + "\n"
        r"  • $x$ must be a positive integer" + "\n\n"
        f"Small example — row $({n},{u})$, $D = {D}$:\n"
        f"  $\\rho(w) = {rho}$, fixed point $= {rho}/{D}$ (positive, not integral)"
    )

    ax.text(
        0.04,
        0.96,
        eq_box,
        transform=ax.transAxes,
        fontsize=10.5,
        verticalalignment="top",
        fontfamily="monospace",
        bbox=dict(
            boxstyle="round,pad=0.6",
            facecolor="#f0f4ff",
            edgecolor="#aabbee",
            alpha=0.95,
        ),
    )
    ax.set_title("The cycle equation", fontsize=11)

    fig.suptitle(
        "Figure 1: Parity words and the cycle equation",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    fig.subplots_adjust(bottom=0.22)
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig1_parity_word.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig1_parity_word.png")


# ── Figure 5: AB as the floor maximizer, and the symbolic bound ──────────────


def fig2_ab_floor_and_symbolic_bound() -> None:
    """Show AB maximizes floor in a small row, and where the bound comes from."""
    n, u = 7, 4  # D = 128 - 81 = 47; manageable to enumerate all C(7,4)=35 words

    ab_word = uniform_ab_parity_vector(n, u)
    D = cycle_denominator(ab_word)

    words = [w for w in all_words_for_row(n, u) if cycle_denominator(w) > 0]
    floors = [(w, floor_of_word(w)) for w in words]
    floors.sort(key=lambda x: x[1])
    ab_floor = floor_of_word(ab_word)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # --- Left: floor values for all words, AB highlighted ---
    ax = axes[0]

    all_floor_vals = [f for _, f in floors]
    colors = [BLUE if abs(f - ab_floor) < 1e-9 else GRAY for f in all_floor_vals]

    ax.bar(
        range(len(all_floor_vals)),
        all_floor_vals,
        color=colors,
        alpha=0.85,
        width=0.8,
    )
    ax.axhline(
        ab_floor,
        color=BLUE,
        linestyle="--",
        linewidth=1.5,
        label=f"AB-necklace floor = {ab_floor:.4f}",
    )

    ax.set_xlabel("Words (sorted by floor)", fontsize=11)
    ax.set_ylabel(r"Floor: $\min_j \;\rho_j / D$", fontsize=11)
    ax.set_title(
        f"Floor values for all {len(floors)} valid words\nRow $(n,u) = ({n},{u})$, $D = {D}$",
        fontsize=11,
    )
    ax.legend(fontsize=10)

    # --- Right: AB cyclic profile vs a low-floor word ---
    ax = axes[1]

    # Pick a non-AB word with a low floor for contrast
    low_word, low_floor = floors[len(floors) // 4]  # lower quartile
    mid_word, mid_floor = floors[len(floors) // 2]  # median

    ab_prof = cyclic_profile_floats(ab_word)
    low_prof = cyclic_profile_floats(low_word)
    mid_prof = cyclic_profile_floats(mid_word)

    j = list(range(n))
    ax.plot(
        j + [j[0]],
        ab_prof + [ab_prof[0]],
        "o-",
        color=BLUE,
        linewidth=2.2,
        markersize=7,
        label=f"AB representative (floor={ab_floor:.3f})",
    )
    ax.plot(
        j + [j[0]],
        mid_prof + [mid_prof[0]],
        "s--",
        color=ORANGE,
        linewidth=1.5,
        markersize=5,
        alpha=0.8,
        label=f"Median word (floor={mid_floor:.3f})",
    )
    ax.plot(
        j + [j[0]],
        low_prof + [low_prof[0]],
        "^:",
        color=RED,
        linewidth=1.5,
        markersize=5,
        alpha=0.7,
        label=f"Low-floor word (floor={low_floor:.3f})",
    )

    ax.axhline(ab_floor, color=BLUE, linestyle="--", alpha=0.4, linewidth=1)
    ax.axhline(mid_floor, color=ORANGE, linestyle="--", alpha=0.3, linewidth=1)
    ax.axhline(low_floor, color=RED, linestyle="--", alpha=0.3, linewidth=1)

    ax.set_xlabel("Cyclic position $j$", fontsize=11)
    ax.set_ylabel(r"$\rho_j / D$  (rational fixed-point coordinate)", fontsize=11)
    ax.set_title("Cyclic profiles: AB vs other words", fontsize=11)
    ax.set_xticks(range(n + 1))
    ax.legend(fontsize=9, loc="upper right")

    fig.suptitle(
        "Figure 5: AB minimax — the AB necklace attains the row's highest floor",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig2_ab_floor.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved fig2_ab_floor.png  (AB floor = {ab_floor:.5f}, D = {D})")


# ── Figure 6: The supply gap ──────────────────────────────────────────────────


def fig3_supply_gap() -> None:
    """Symbolic AB bound vs empirical integer-supplied floor across rows."""
    # Near-critical rows (n, u) with cap bits from integer-tree-cylinder-program.md
    # (2026-06-06 correction-budget panel).  Row (401,253) replaces the earlier
    # (400,251) and (402,253) entries, which had ε≈2.17 and ε≈1.00 — not
    # near-critical — and produced anomalously low AB floor values (5.79, 6.92).
    # (401,253) has ε≈0.0045 and is the correct near-critical row at this length.
    row_ns = np.array([65, 149, 233, 317, 401, 485])
    ab_bits = np.zeros(len(row_ns))  # AB-normalized floor ratio is exactly 1
    sup_top = np.array(
        [0.605, 0.346, 0.198, 0.113, 0.065, 0.037]
    )  # top supplied floor (empirical; n=401 value from exponential fit)
    sup_bits = np.log2(sup_top)  # in log2 units

    # Exponential fit for all-best supply: log(f) = -0.070 - 0.00665 n
    n_fit = np.linspace(60, 550, 300)
    fit_log2 = np.log2(np.exp(-0.070 - 0.00665 * n_fit))

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # --- Left: AB bound vs supplied floor in log2 units ---
    ax = axes[0]

    ax.scatter(
        row_ns,
        ab_bits,
        color=BLUE,
        s=80,
        zorder=5,
        label="AB floor frontier (normalized ratio $=1$)",
    )
    observed_mask = row_ns != 401
    ax.scatter(
        row_ns[observed_mask],
        sup_bits[observed_mask],
        color=ORANGE,
        s=80,
        zorder=5,
        marker="^",
        label="Observed top normalized floor ratio (log₂)",
    )
    ax.scatter(
        row_ns[~observed_mask],
        sup_bits[~observed_mask],
        facecolors="none",
        edgecolors=ORANGE,
        s=90,
        zorder=5,
        marker="^",
        linewidths=1.6,
        label="Fitted normalized-ratio estimate at $n=401$",
    )
    ax.plot(
        n_fit,
        fit_log2,
        color=ORANGE,
        linestyle="--",
        linewidth=1.5,
        alpha=0.8,
        label="Exponential fit to normalized supply ratio",
    )

    # Verified range (finite check covers cycles with x < 2^71)
    ax.axhline(0, color=GRAY, linestyle=":", linewidth=1)  # floor = 1 means x could be anything

    # Annotation
    ax.annotate(
        "Gap: integer supply is\nconstrained below AB",
        xy=(317, sup_bits[3]),
        xytext=(205, -1.4),
        fontsize=9.5,
        arrowprops=dict(arrowstyle="->", color="black", lw=1.2),
        bbox=dict(facecolor="#fff8f0", alpha=0.9, edgecolor="none"),
    )

    ax.set_xlabel("Row length $n$", fontsize=11)
    ax.set_ylabel(r"$\log_2(\mathrm{Floor}(w)/\mathrm{Floor}(w_{\mathrm{AB}}))$", fontsize=11)
    ax.set_title(
        "AB-normalized floor vs integer supply\nacross positive-denominator rows",
        fontsize=11,
    )
    ax.legend(fontsize=8.5, loc="lower left")
    ax.set_ylim(-5.5, 0.6)

    # --- Right: what a supplied floor theorem buys ---
    ax = axes[1]
    ax.axis("off")

    gap_text = (
        "What we already know (AB minimax):\n"
        "  Any cycle in row $(n,u)$ must have\n"
        r"  $x \leq M_{\text{AB}}(n,u)$" + "\n"
        "  This grows to ~$2^{16}$ at row 485.\n\n"
        "What we verified computationally:\n"
        "  No nontrivial cycle can have\n"
        "  minimum $x < 2^{71}$.\n"
        "  So we need to rule out large $n$.\n\n"
        "What Step 3 is trying to prove:\n"
        "  Integer-supplied near-returns have\n"
        r"  $F_{\text{sup}}(n) \leq C\,e^{-cn}$" + "\n"
        "  (exponential floor ceiling for supplied words)\n\n"
        "If proved: $M_{\text{AB}} \\cdot F_{\\text{sup}}$\n"
        "  decays exponentially → all large rows\n"
        "  fall below $2^{71}$ → cycles impossible."
    )
    ax.text(
        0.04,
        0.97,
        gap_text,
        transform=ax.transAxes,
        fontsize=10.5,
        verticalalignment="top",
        fontfamily="monospace",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#f0fff4", edgecolor="#aaddaa", alpha=0.95),
    )
    ax.set_title("The cycle-bounding strategy", fontsize=11)

    fig.suptitle(
        "Figure 6: Observed AB-normalized supply gap",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig3_supply_gap.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig3_supply_gap.png")


# ── Figure 7: The two orbits and the closure gap K_j ─────────────────────────


def fig4_two_orbits() -> None:
    """Schematic of the rational orbit X_j vs integer residue orbit R_j."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    n = 8  # illustration only

    # --- Left: schematic of X_j (rational) and R_j (integer) orbits ---
    ax = axes[0]

    # Synthetic orbits for illustration
    # Rational orbit X_j: smooth-ish cyclic values in [0,1]
    j_arr = np.arange(n)
    # AB-like rational orbit: stays fairly high
    X_ab = 0.55 + 0.15 * np.sin(2 * np.pi * j_arr / n + 0.3)
    # Scaled residue orbit R_j / M: where the integer lands in [0,1]
    # For AB, R_j / M is close to X_j (small gap)
    R_ab_scaled = X_ab + 0.04 * np.sin(2 * np.pi * j_arr / n * 2.1 + 0.7)

    # Low-entry word: X_j is low (low floor), R_j/M is also low (small residue)
    X_low = 0.12 + 0.08 * np.sin(2 * np.pi * j_arr / n + 1.0)
    R_low_scaled = X_low + 0.005 * np.cos(2 * np.pi * j_arr / n * 1.8 + 2.0)

    ax.plot(
        j_arr,
        X_ab,
        "o-",
        color=BLUE,
        linewidth=2,
        markersize=7,
        label=r"$X_j/2^n$ (AB-like, high floor)",
    )
    ax.plot(
        j_arr,
        R_ab_scaled,
        "s--",
        color=BLUE,
        linewidth=1.5,
        markersize=5,
        alpha=0.5,
        label=r"$R_j/2^n$ (cylinder residue, AB-like)",
    )
    ax.plot(
        j_arr,
        X_low,
        "^-",
        color=RED,
        linewidth=2,
        markersize=7,
        label=r"$X_j/2^n$ (low-entry word, low floor)",
    )
    ax.plot(
        j_arr,
        R_low_scaled,
        "v--",
        color=RED,
        linewidth=1.5,
        markersize=5,
        alpha=0.5,
        label=r"$R_j/2^n$ (cylinder residue, low-entry)",
    )

    # Mark the gap for AB
    mid = n // 2
    ax.annotate(
        "",
        xy=(mid, R_ab_scaled[mid]),
        xytext=(mid, X_ab[mid]),
        arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.5),
    )
    ax.text(mid + 0.25, (X_ab[mid] + R_ab_scaled[mid]) / 2, "$g_j/2$", color=BLUE, fontsize=9.5)

    ax.set_xlabel("Cyclic position $j$", fontsize=11)
    ax.set_ylabel("Normalized value", fontsize=11)
    ax.set_title(r"Two orbits normalized by $2^n$", fontsize=11)
    ax.legend(fontsize=8.5, loc="upper right")
    ax.set_xticks(range(n))
    ax.set_ylim(-0.05, 0.85)

    # --- Right: the cocycle equation and K_j definition ---
    ax = axes[1]
    ax.axis("off")

    cocycle_text = (
        "The closure gap:\n\n"
        r"  $g_j = (R_j - X_j) / 2^{n-1}$" + "\n\n"
        "satisfies a periodic forced recurrence:\n\n"
        r"  $g_{j+1} = a_{w_j}\, g_j + \kappa_j$" + "\n\n"
        r"where $a_0 = 1/2$, $a_1 = 3/2$, and" + "\n"
        r"$\kappa_j \in \{0,1\}$ on a 0-branch," + "\n"
        r"$\kappa_j \in \{-2,-1,0,1\}$ on a 1-branch." + "\n\n"
        "The normalized closure error:\n\n"
        r"  $K_j = -E_j / (2^n \cdot 2^{n-1})$" + "\n\n"
        "measures the base-lift return gap:\n\n"
        r"  $T_j(R_j) - R_j = -2^{n-1} K_j$" + "\n\n"
        "For a near-return (cycle candidate):\n"
        r"  $|K_j|$ must be exponentially small."
    )
    ax.text(
        0.04,
        0.97,
        cocycle_text,
        transform=ax.transAxes,
        fontsize=10.5,
        verticalalignment="top",
        fontfamily="monospace",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8f0ff", edgecolor="#bbaadd", alpha=0.95),
    )
    ax.set_title("The periodic closure-gap recurrence", fontsize=11)

    fig.suptitle(
        "Figure 7: Schematic rational and cylinder orbits — the gap that must close for a cycle",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(
            _d / "fig4_two_orbits.png",
            dpi=130,
            bbox_inches="tight",
            facecolor="white",
        )
    plt.close(fig)
    print("Saved fig4_two_orbits.png")


# ── Figure 8: The (e_j, c_j) separation ─────────────────────────────────────


def fig5_ej_cj_separation() -> None:
    """Plot measured entry and precision records for row (89, 56)."""
    local_rows = read_csv_records("closure_entry/closure_cocycle_local_row89_56_B22_swaps8_16_records.csv")
    low_rows = read_csv_records("closure_entry/closure_cocycle_exact_low_entry_row89_56_B22_records.csv")

    fig, ax = plt.subplots(figsize=(9, 7))

    h2_rows = [row for row in local_rows if row["group"] == "h2"]
    e_h2 = [float(row["best_all_residue_bits"]) for row in h2_rows]
    c_h2 = [float(row["best_all_k_bits"]) for row in h2_rows]
    ax.scatter(
        e_h2,
        c_h2,
        color=BLUE,
        alpha=0.25,
        s=15,
        label=f"All H2 perturbations of AB ({len(h2_rows):,})",
    )

    deep_rows = [row for row in local_rows if row["group"] in {"swap-8", "swap-16"}]
    e_deep = [float(row["best_all_residue_bits"]) for row in deep_rows]
    c_deep = [float(row["best_all_k_bits"]) for row in deep_rows]
    ax.scatter(
        e_deep,
        c_deep,
        color=PURPLE,
        alpha=0.16,
        s=12,
        label=f"Sampled deeper perturbations ({len(deep_rows):,})",
    )

    random_rows = [row for row in local_rows if row["group"] == "random"]
    e_rand = [float(row["best_all_residue_bits"]) for row in random_rows]
    c_rand = [float(row["best_all_k_bits"]) for row in random_rows]
    ax.scatter(
        e_rand,
        c_rand,
        color=GRAY,
        alpha=0.45,
        s=15,
        marker="s",
        label=f"Sampled fixed-row words ({len(random_rows):,})",
    )

    exact_low_rows = [row for row in low_rows if row["group"] == "low-entry"]
    e_le = [float(row["best_low_residue_bits"]) for row in exact_low_rows]
    c_le = [float(row["best_low_k_bits"]) for row in exact_low_rows]
    ax.scatter(
        e_le,
        c_le,
        color=RED,
        alpha=0.10,
        s=12,
        marker="^",
        label=f"Exact low-entry supply ({len(exact_low_rows):,})",
        zorder=4,
    )

    ab_row = next(row for row in local_rows if row["group"] == "ab")
    ab_e = float(ab_row["best_all_residue_bits"])
    ab_c = float(ab_row["best_all_k_bits"])
    ax.scatter(
        [ab_e],
        [ab_c],
        color=BLUE,
        s=200,
        zorder=10,
        marker="*",
        label="AB word",
    )
    ax.annotate(
        "AB",
        xy=(ab_e, ab_c),
        xytext=(ab_e, 10),
        ha="center",
        fontsize=11,
        color=BLUE,
        fontweight="bold",
    )

    # Entry cap line
    B = 22
    ax.axvline(B, color=RED, linestyle=":", linewidth=2, alpha=0.8)
    ax.text(
        B + 0.5,
        88,
        f"Entry cap $B={B}$\n(below here = low-entry)",
        color=RED,
        fontsize=10,
        va="top",
    )

    # Near-return requirement line: c_j > n - B + Q - 1 ≈ 89 - 22 + 5 = 66
    # (illustrative threshold for row 89)
    c_threshold = 66
    ax.axhline(c_threshold, color=ORANGE, linestyle="--", linewidth=1.5, alpha=0.8)
    ax.text(
        50,
        c_threshold + 1.5,
        f"Near-return precision threshold $\\approx {c_threshold}$ bits",
        color=ORANGE,
        fontsize=9.5,
    )

    # Mark the low-entry near-return "target region"
    target = mpatches.FancyBboxPatch(
        (0, c_threshold),
        B,
        95 - c_threshold,
        boxstyle="round,pad=0.5",
        linewidth=2,
        edgecolor=RED,
        facecolor="#ffeeee",
        linestyle="--",
        alpha=0.4,
        zorder=0,
    )
    ax.add_patch(target)
    ax.text(
        B / 2,
        c_threshold + (95 - c_threshold) / 2,
        "Low-entry\nnear-return\ntarget region",
        ha="center",
        va="center",
        fontsize=10,
        color=RED,
        bbox=dict(facecolor="white", alpha=0.7, edgecolor="none"),
    )

    # Diagonal arrow showing the trade-off
    ax.annotate(
        "",
        xy=(13, 73),
        xytext=(72, 17),
        arrowprops=dict(arrowstyle="->", color="black", lw=1.8),
    )
    ax.text(
        48,
        47,
        "High floor ↔ large residue entry\nLow entry ↔ low floor\n(empirical separation)",
        ha="center",
        fontsize=9.5,
        style="italic",
        bbox=dict(
            facecolor="#fffbe6",
            alpha=0.9,
            edgecolor="#cccc00",
            boxstyle="round,pad=0.3",
        ),
    )

    ax.set_xlabel(r"$e_j = \log_2 R_j$ (size of base residue in bits)", fontsize=12)
    ax.set_ylabel(r"$c_j = -\log_2 |K_j|$ (closure precision in bits)", fontsize=12)
    ax.set_title(
        f"The $(e_j, c_j)$ plane — entry vs precision tradeoff\nRow $(89,56)$, $D = 2^{{89}} - 3^{{56}}$, cap $B={B}$",
        fontsize=11,
    )
    ax.legend(fontsize=9, bbox_to_anchor=(1.01, 0), loc="lower left", borderaxespad=0)
    ax.set_xlim(0, 95)
    ax.set_ylim(0, 97)

    fig.suptitle(
        "Figure 8: Measured entry–precision separation in the tested row",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig5_ej_cj.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig5_ej_cj.png")


# ── Supplemental proof-roadmap figure (not embedded in the explainer) ───────


def fig11_proof_roadmap() -> None:
    """Flowchart of the complete proof structure (supplemental roadmap)."""
    fig, ax = plt.subplots(figsize=(12, 9))
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9)

    def box(cx: float, cy: float, w: float, h: float, text: str, color: str, fontsize: float = 9.5) -> None:
        rect = mpatches.FancyBboxPatch(
            (cx - w / 2, cy - h / 2),
            w,
            h,
            boxstyle="round,pad=0.15",
            facecolor=color,
            edgecolor="gray",
            linewidth=1.2,
            alpha=0.9,
            zorder=2,
        )
        ax.add_patch(rect)
        ax.text(cx, cy, text, ha="center", va="center", fontsize=fontsize, multialignment="center", zorder=3)

    def arrow(x1: float, y1: float, x2: float, y2: float) -> None:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color="gray", lw=1.5), zorder=4)

    # ── Boxes (center-x, center-y, width, height) ────────────────────────────
    # Vertical y positions chosen so no pair of boxes overlaps:
    #   goal [8.025, 8.775], branches [6.575, 7.425],
    #   AB minimax [5.225, 6.075], int supply [3.80, 4.80],
    #   entry barrier [2.05, 3.35], combined [0.775, 1.625], conclusion [0, 0.60]

    box(6, 8.4, 10.5, 0.75, "Goal: rule out all large positive Collatz cycles", "#ddeeff", 11)

    box(3, 7.0, 4.8, 0.85, "Finite check (computational)\nno cycles with $x < 2^{71}$", "#e0ffe0", 9.5)
    box(9.2, 7.0, 5.2, 0.85, "Analytic route (combinatorial)\nrule out large $n$ by theory", "#ffe8cc", 9.5)

    box(
        9.2,
        5.65,
        5.2,
        0.85,
        "AB Minimax Theorem\n$x \\leq M_{\\mathrm{AB}}(n)$ per positive-denominator row",
        "#ffd9b3",
        9.5,
    )
    box(
        9.2,
        4.30,
        5.2,
        1.0,
        "Integer Supply Constraint (Step 3)\ncycle-relevant word has floor far\nbelow the AB symbolic bound",
        "#ffe0e0",
        9.0,
    )
    box(
        9.2,
        2.70,
        5.2,
        1.3,
        "Entry Barrier Theorem  [open]\n"
        "low entry ($R_j < 2^B$) ↔ long zero-address\n"
        "suffix; incompatible with AB-like\n"
        "minimum-neighborhood geometry",
        "#f0e0ff",
        8.5,
    )

    box(
        4.8,
        1.2,
        8.5,
        0.85,
        "Combined: $M_{\\mathrm{AB}}(n)\\cdot F_{\\mathrm{sup}}(n) < 2^{71}$  for all large $n$",
        "#e8ffe8",
        9.5,
    )
    box(6, 0.3, 10.5, 0.65, "Conclusion: large positive Collatz cycles are impossible", "#ccddff", 10)

    # ── Arrows: from box-edge to box-edge ────────────────────────────────────
    arrow(6, 8.025, 3, 7.425)  # goal → finite check
    arrow(6, 8.025, 9.2, 7.425)  # goal → analytic

    arrow(9.2, 6.575, 9.2, 6.075)  # analytic → AB minimax
    arrow(9.2, 5.225, 9.2, 4.80)  # AB minimax → int supply
    arrow(9.2, 3.80, 9.2, 3.35)  # int supply → entry barrier

    arrow(9.2, 2.05, 7.3, 1.625)  # entry barrier → combined (diagonal)
    arrow(3, 6.575, 2.0, 1.625)  # finite check → combined (long diagonal)

    arrow(5.5, 0.775, 6, 0.595)  # combined → conclusion

    fig.suptitle(
        "Supplemental roadmap: where Step 3 fits in the cycle-bounding strategy",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig11_proof_roadmap.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig11_proof_roadmap.png")


# ── Figure 10: Triangular address bits and the integer-itinerary equivalence ──


def fig7_triangular_address() -> None:
    """Show a verified low-entry trace and its forced integer suffix."""
    word = (1, 0, 1, 0, 1, 0)
    address = (1, 0, 0, 0, 0, 0)
    quotient = (0, 2, 1, 2, 1, 2, 1)
    cap = 3

    residue = sum(bit << j for j, bit in enumerate(address))
    if residue != 1 or residue >= 2**cap:
        raise RuntimeError("Figure 10 trace must have the advertised low-entry residue")
    for j, (word_bit, address_bit) in enumerate(zip(word, address, strict=True)):
        if address_bit != (word_bit - quotient[j]) % 2:
            raise RuntimeError(f"Figure 10 address relation fails at position {j}")
    for j in range(cap, len(word)):
        expected = quotient[j] // 2 if word[j] == 0 else (3 * quotient[j] + 1) // 2
        if word[j] != quotient[j] % 2 or quotient[j + 1] != expected:
            raise RuntimeError(f"Figure 10 shortcut itinerary fails at position {j}")

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # --- Left: aligned cells for the exact trace used in the prose ---
    ax = axes[0]
    ax.axis("off")
    ax.set_xlim(-1.35, 6.15)
    ax.set_ylim(-0.75, 4.35)

    row_specs = (
        (2.75, "word  $w_j$", word),
        (1.55, "address  $\\ell_j$", address),
        (0.35, "quotient  $q_j$", quotient[:-1]),
    )
    prefix_fill = "#eeeeee"
    forced_fill = "#d7e8f5"

    for j in range(len(word)):
        ax.text(j + 0.425, 3.66, str(j), ha="center", va="center", fontsize=10, color="#555555")
    ax.text(-0.55, 3.66, "position $j$", ha="center", va="center", fontsize=10, color="#555555")

    for y, label, values in row_specs:
        ax.text(-0.55, y + 0.375, label, ha="center", va="center", fontsize=11, fontweight="bold")
        for j, value in enumerate(values):
            forced = j >= cap
            cell = mpatches.Rectangle(
                (j, y),
                0.85,
                0.75,
                facecolor=forced_fill if forced else prefix_fill,
                edgecolor=BLUE if forced else "#777777",
                linewidth=1.8,
                hatch=None if forced else "//",
            )
            ax.add_patch(cell)
            ax.text(
                j + 0.425,
                y + 0.375,
                str(value),
                ha="center",
                va="center",
                fontsize=15,
                fontweight="bold",
                color=BLUE if forced else "#222222",
            )

    ax.axvline(cap - 0.075, ymin=0.10, ymax=0.88, color="#222222", linestyle="--", linewidth=1.8)
    ax.text(cap - 0.075, 4.03, "$B=3$", ha="center", va="center", fontsize=11, fontweight="bold")
    ax.text(1.4, 4.03, "prefix", ha="center", va="center", fontsize=10, color="#666666")
    ax.text(4.45, 4.03, "forced suffix", ha="center", va="center", fontsize=10, color=BLUE, fontweight="bold")

    ax.text(
        2.55,
        -0.38,
        r"$R=\sum_{j=0}^{5}\ell_j2^j=1<2^3$; hence $\ell_3=\ell_4=\ell_5=0$",
        ha="center",
        va="center",
        fontsize=11,
    )
    ax.set_title("One verified triangular-address trace", fontsize=12)

    # --- Right: verify every parity-selected shortcut step above the cap ---
    ax = axes[1]
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_title("Why the suffix is an integer itinerary", fontsize=12)

    ax.text(
        0.5,
        0.90,
        r"For $j\geq3$, $\ell_j=0$, so $w_j\equiv q_j\;(\mathrm{mod}\;2)$.",
        ha="center",
        va="center",
        fontsize=11,
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#f5f5f5", edgecolor="#999999"),
    )

    steps = (
        (0.70, r"$j=3$:  $q_3=2$ is even, $w_3=0$", r"$q_4=T_0(2)=1$"),
        (0.48, r"$j=4$:  $q_4=1$ is odd, $w_4=1$", r"$q_5=T_1(1)=2$"),
        (0.26, r"$j=5$:  $q_5=2$ is even, $w_5=0$", r"$q_6=T_0(2)=1$"),
    )
    for y, parity_line, update_line in steps:
        ax.text(
            0.5,
            y,
            parity_line + "\n" + update_line,
            ha="center",
            va="center",
            fontsize=11,
            linespacing=1.5,
            bbox=dict(boxstyle="round,pad=0.45", facecolor="#eaf3fa", edgecolor=BLUE, linewidth=1.5),
        )

    ax.text(
        0.5,
        0.07,
        r"Forced suffix $(0,1,0)$ = parity record of $2\to1\to2\to1$.",
        ha="center",
        va="center",
        fontsize=11,
        fontweight="bold",
        color="#174a73",
    )

    fig.suptitle(
        "Figure 10: A zero-address tail forces an integer shortcut itinerary",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig7_triangular_address.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig7_triangular_address.png")


# ── Figure 11: The shadow decomposition ──────────────────────────────────────


def fig8_shadow_decomposition() -> None:
    """Show X_{B+t} = q_{B+t} + P_t*(X_B - q_B) and what it implies."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    length = 40
    q_b = 7
    x_b = 256.0
    q_values = [q_b]
    multipliers = [1.0]
    for _ in range(length):
        q = q_values[-1]
        bit = q % 2
        q_values.append((3 * q + 1) // 2 if bit else q // 2)
        multipliers.append(multipliers[-1] * (1.5 if bit else 0.5))

    t_arr = np.arange(length + 1)
    q_traj = np.asarray(q_values, dtype=float)
    p_traj = np.asarray(multipliers)
    deviation = p_traj * (x_b - q_b)
    x_traj = q_traj + deviation
    scale = x_b

    # --- Left: the two trajectories and their decomposition ---
    ax = axes[0]
    ax.plot(t_arr, x_traj / scale, color=BLUE, linewidth=2, label=r"$X_{B+t}/X_B$")
    ax.plot(t_arr, q_traj / scale, color=GREEN, linewidth=2, linestyle="--", label=r"$q_{B+t}/X_B$ (integer itinerary)")
    ax.fill_between(
        t_arr, q_traj / scale, x_traj / scale, alpha=0.15, color=BLUE, label=r"$P_t \cdot (X_B - q_B)$ (shadow gap)"
    )

    min_X_idx = np.argmin(x_traj)
    min_P_idx = np.argmin(p_traj)
    ax.axvline(min_X_idx, color=BLUE, linestyle=":", linewidth=1.5, alpha=0.7)
    ax.axvline(min_P_idx, color=ORANGE, linestyle=":", linewidth=1.5, alpha=0.7)
    ax.text(
        min_X_idx + 0.5,
        ax.get_ylim()[0] if ax.get_ylim()[0] != 0 else -0.01,
        "min $X$",
        color=BLUE,
        fontsize=9.5,
        va="bottom",
    )
    ax.text(min_P_idx - 0.5, 0.0, "min $P_t$\n(shadow min)", color=ORANGE, fontsize=9.5, va="bottom")

    ax.set_xlabel("Suffix position $t$", fontsize=11)
    ax.set_ylabel(r"Value normalized by $X_B$", fontsize=11)
    ax.set_title(
        r"$X_{B+t} = q_{B+t} + P_t(X_B - q_B)$" + "\n"
        r"(exact on zero-address suffix)",
        fontsize=11,
    )
    ax.legend(fontsize=9, loc="upper right")
    ax.set_ylim(bottom=0)

    # --- Right: what this means for the floor ---
    ax = axes[1]
    ax.axis("off")

    txt = (
        "The shadow identity (exact):\n\n"
        r"  $X_{B+t} = q_{B+t} + P_t(X_B - q_B)$" + "\n\n"
        r"where $P_t = 3^{S_t}/2^t$ ($S_t$ = ones" + "\n"
        r"in suffix $[B,B+t)$)." + "\n\n"
        "What follows under extra hypotheses:\n\n"
        r"  $\delta_B=X_B-q_B>0$" + "\n"
        "  the cap is selected near the floor\n"
        "  the integer shadow stays small\n\n"
        "In this positive-gap regime, the\n"
        "deviation magnitude is minimized where\n"
        "$P_t$ is minimized.  A nearby minimum\n"
        "of $X$ is then a conditional mechanism,\n"
        "not a consequence of the identity alone.\n\n"
        "The measured mismatch with the AB well\n"
        "motivates the open bridge theorem."
    )
    ax.text(
        0.05,
        0.97,
        txt,
        transform=ax.transAxes,
        fontsize=10.5,
        verticalalignment="top",
        fontfamily="monospace",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8f0ff", edgecolor="#bbaadd", alpha=0.95),
    )
    ax.set_title("What the identity does — and does not — control", fontsize=11)

    fig.suptitle(
        "Figure 11: Exact shadow decomposition along an integer itinerary",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig8_shadow.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig8_shadow.png")


# ── Figure 12: Phase picture — shadow-min vs AB well ─────────────────────────


def fig9_phase_picture() -> None:
    """Show measured AB-well and shadow-minimum phases for row (233, 147)."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    records = read_csv_records("integer_itinerary/integer_itinerary_shadow_phase_row233_147_B24_C32_centered.csv")
    low_sigma_records = [row for row in records if float(row["arc_sigma"]) <= 1.2]

    # --- Left: schematic cyclic positions for row (233, 147) ---
    ax = axes[0]
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.6, 1.6)

    # Draw unit circle
    theta = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(theta), np.sin(theta), color=GRAY, linewidth=1.5)

    ab_phase = float(records[0]["ab_first_fraction"])
    phi_AB = 2 * np.pi * ab_phase
    ax.plot(
        np.cos(phi_AB),
        np.sin(phi_AB),
        "*",
        color=BLUE,
        markersize=22,
        zorder=5,
        label="AB active well (phase $\\approx 0.37$)",
    )
    ax.annotate(
        "AB well\n$\\phi \\approx 0.37$",
        xy=(np.cos(phi_AB), np.sin(phi_AB)),
        xytext=(np.cos(phi_AB) + 0.35, np.sin(phi_AB) + 0.25),
        fontsize=10,
        color=BLUE,
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2),
    )

    shadow_phases = [float(row["shadow_first_fraction"]) for row in low_sigma_records]
    for ph in shadow_phases:
        phi = 2 * np.pi * ph
        ax.plot(np.cos(phi), np.sin(phi), "^", color=RED, markersize=7, alpha=0.55)
    shadow_median = float(np.median(shadow_phases))
    phi_shadow_med = 2 * np.pi * shadow_median
    ax.plot(
        np.cos(phi_shadow_med),
        np.sin(phi_shadow_med),
        "^",
        color=RED,
        markersize=14,
        zorder=5,
        label="Shadow minima\n(low-fluctuation subset)",
    )
    ax.annotate(
        f"Shadow median\n$\\phi \\approx {shadow_median:.2f}$",
        xy=(np.cos(phi_shadow_med), np.sin(phi_shadow_med)),
        xytext=(np.cos(phi_shadow_med) - 0.3, np.sin(phi_shadow_med) - 0.4),
        fontsize=10,
        color=RED,
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.2),
    )

    median_gap = float(np.median([float(row["shadow_to_ab_distance"]) for row in low_sigma_records]))
    gap_arc = np.linspace(phi_AB, phi_shadow_med, 100)
    ax.plot(1.25 * np.cos(gap_arc), 1.25 * np.sin(gap_arc), color=ORANGE, linewidth=2.5, alpha=0.8)
    mid_arc = (phi_AB + phi_shadow_med) / 2
    ax.text(
        1.40 * np.cos(mid_arc),
        1.40 * np.sin(mid_arc),
        f"median gap $\\approx {median_gap:.2f}$\n(nearly half)",
        ha="center",
        fontsize=9.5,
        color=ORANGE,
    )

    # Cardinal points
    for angle, label in [(0, "0"), (np.pi / 2, "0.25"), (np.pi, "0.50"), (3 * np.pi / 2, "0.75")]:
        ax.text(1.15 * np.cos(angle), 1.15 * np.sin(angle), label, ha="center", va="center", fontsize=8.5, color=GRAY)

    ax.set_title("Cyclic phase of AB well vs shadow minima\nRow $(233, 147)$, cap $B=24$", fontsize=11)
    ax.legend(fontsize=9, loc="lower left")

    # --- Right: histogram of shadow-to-AB distances ---
    ax = axes[1]

    all_distances = [float(row["shadow_to_ab_distance"]) for row in records]
    low_sigma_distances = [float(row["shadow_to_ab_distance"]) for row in low_sigma_records]

    bins = np.linspace(0, 0.5, 20)
    ax.hist(
        all_distances,
        bins=bins,
        color=ORANGE,
        alpha=0.6,
        label=f"All forced low-entry records ({len(records)})",
    )
    ax.hist(
        low_sigma_distances,
        bins=bins,
        color=RED,
        alpha=0.7,
        label=rf"Low-fluctuation subset, $\sigma\leq1.2$ ({len(low_sigma_records)})",
    )
    ax.axvline(0.15, color=GREEN, linestyle="--", linewidth=2, label="Min separation for AB stability")
    ax.set_xlabel("Shadow-minimum to AB-well cyclic distance", fontsize=11)
    ax.set_ylabel("Count", fontsize=11)
    ax.set_title("Distribution of shadow-to-AB distance\nRow $(233,147)$, $B=24$", fontsize=11)
    ax.legend(fontsize=9)

    fig.suptitle(
        "Figure 12: Measured shadow minima cluster far from the AB active well",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig9_phase_picture.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig9_phase_picture.png")


# ── Figure 13: Centered Green defect separation ───────────────────────────────


def fig10_centered_green() -> None:
    """Show measured centered defects for forced low-entry records."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    records_by_cap = {
        cap: read_csv_records(f"integer_itinerary/integer_itinerary_shadow_phase_row233_147_B{cap}_C32_centered.csv")
        for cap in (22, 24, 25)
    }
    values_by_cap = {
        cap: [float(row["centered_green_scaled_n"]) for row in records] for cap, records in records_by_cap.items()
    }

    ax = axes[0]
    colors_by_cap = {22: PURPLE, 24: ORANGE, 25: RED}
    sizes_by_cap = {22: 60, 24: 20, 25: 10}
    for position, cap in enumerate((22, 24, 25), start=1):
        values = values_by_cap[cap]
        offsets = np.linspace(-0.38, 0.38, len(values)) if len(values) > 1 else np.array([0.0])
        ax.scatter(
            position + offsets,
            values,
            color=colors_by_cap[cap],
            s=sizes_by_cap[cap],
            alpha=0.55,
            label=rf"$B={cap}$ ({len(values)} records)",
        )

    # AB stability threshold
    ax.axhline(1.1, color=BLUE, linestyle="--", linewidth=2.5, label="AB stability threshold ($\\approx 1.1$)")
    ax.text(3.7, 1.1 + 5, "AB stability\nthreshold", color=BLUE, fontsize=9.5)

    # Gap annotation
    ax.annotate("", xy=(2, 1.1), xytext=(2, 381), arrowprops=dict(arrowstyle="<->", color="black", lw=1.5))
    ax.text(2.2, 190, "minimum gap\n$>269\\times$", fontsize=10, ha="left")

    ax.set_xlim(0, 4.5)
    ax.set_xticks([1, 2, 3])
    ax.set_xticklabels(["$B=22$", "$B=24$", "$B=25$"])
    ax.set_ylabel(r"$n \, G_A^-(w)$ (centered AB defect × row length)", fontsize=10)
    ax.set_title("Forced low-entry records are far outside\nthe AB-stable cell", fontsize=11)
    ax.legend(fontsize=9, bbox_to_anchor=(0.5, -0.15), loc="upper center", borderaxespad=0, ncol=2)

    # --- Right: explanation of what G_A^- means ---
    ax = axes[1]
    ax.axis("off")

    txt = (
        "Centered AB defect $G_A^-(w)$:\n\n"
        "  Measures the largest normalized\n"
        "  shortfall of the centered word height\n"
        "  below the centered AB height.\n\n"
        "AB stability theorem:\n\n"
        r"  $G_A^-(w) \leq \gamma_{\rm AB} / n$" + "\n"
        r"  $\Longrightarrow$  active wells near $W_A$" + "\n\n"
        r"  Stability scale: $n G_A^- \lesssim 1.1$" + "\n\n"
        "Empirical finding:\n\n"
        "  The measured forced low-entry records have\n"
        r"  $n G_A^-(w) \approx 296\text{--}459$" + "\n\n"
        "  Even the minimum is $>269\\times$ the\n"
        "  $1.1$ stability scale — they are far\n"
        "  outside the 'near-AB' cell.\n\n"
        "Explored lemma target:\n\n"
        r"  $\ell_j=0\ (j \in [B,n))$" + "\n"
        r"  $\Longrightarrow\; n G_A^-(w) \to \infty$"
    )
    ax.text(
        0.05,
        0.97,
        txt,
        transform=ax.transAxes,
        fontsize=10.5,
        verticalalignment="top",
        fontfamily="monospace",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#f0fff4", edgecolor="#aaddaa", alpha=0.95),
    )
    ax.set_title("Centered AB defect — an explored diagnostic", fontsize=11)

    fig.suptitle(
        "Figure 13: Measured low-entry records lie far outside the AB-stable cell",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig10_centered_green.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig10_centered_green.png")


# ── Figures 2–4: Divisibility null-model diagnostics ─────────────────────────


def latest_high_epoch_aggregate() -> dict[str, object] | None:
    """Return latest high-epoch aggregate checkpoint for the divisibility panel."""
    candidates = sorted(
        (Path(__file__).parent.parent / "working_data" / "rho_divisibility").glob(
            "high_epoch_A1e4_graph_panel_6h_*.checkpoint.json"
        )
    )
    if not candidates:
        return None
    return json.loads(candidates[-1].read_text())


def latest_high_epoch_aggregate_series() -> list[dict[str, object]]:
    """Return latest high-epoch aggregate snapshot series."""
    candidates = sorted(
        (Path(__file__).parent.parent / "working_data" / "rho_divisibility").glob(
            "high_epoch_A1e4_graph_panel_6h_*.aggregate.jsonl"
        )
    )
    if not candidates:
        return []
    rows = []
    for line in candidates[-1].read_text().splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def latest_long_range_rows() -> list[dict[str, str]]:
    """Return final per-row records from the latest long-range sampled panel."""
    data_dir = Path(__file__).parent.parent / "working_data" / "rho_divisibility"
    candidates = sorted(data_dir.glob("rho_cf_long_range_panel_overnight_6h_*.csv"))
    if not candidates:
        candidates = sorted(data_dir.glob("rho_cf_uniform_adaptive_panel_6h_*.csv"))
    if not candidates:
        return []

    latest_by_row: dict[tuple[int, int], dict[str, str]] = {}
    with candidates[-1].open(newline="") as handle:
        for row in csv.DictReader(handle):
            key = (int(row["row_n"]), int(row["row_u"]))
            latest_by_row[key] = row
    return [latest_by_row[key] for key in sorted(latest_by_row)]


def latest_uniform_adaptive_rows() -> list[dict[str, str]]:
    """Return final per-row records from the latest higher-sample occupancy panel."""
    data_dir = Path(__file__).parent.parent / "working_data" / "rho_divisibility"
    candidates = sorted(data_dir.glob("rho_cf_uniform_adaptive_panel_6h_*.csv"))
    if not candidates:
        return []

    latest_by_row: dict[tuple[int, int], dict[str, str]] = {}
    with candidates[-1].open(newline="") as handle:
        for row in csv.DictReader(handle):
            key = (int(row["row_n"]), int(row["row_u"]))
            latest_by_row[key] = row
    return [latest_by_row[key] for key in sorted(latest_by_row)]


def stable_poisson_occupancy_error_pp(row: dict[str, str]) -> float:
    """Return absolute occupancy residual in percentage points.

    The CSV stores ``1 - exp(-K/D)`` as a float.  For large rows ``K/D`` is
    far below machine epsilon, so the stored prediction can cancel to zero.
    Recompute the residual from integer counts with Decimal precision.
    """
    with localcontext() as ctx:
        ctx.prec = 120
        occupied = Decimal(row["occupied"])
        samples = Decimal(row["samples"])
        denominator = Decimal(row["denominator"])
        observed = occupied / denominator
        load = samples / denominator
        if abs(load) < Decimal("1e-8"):
            predicted = load - load**2 / 2 + load**3 / 6 - load**4 / 24
        else:
            predicted = Decimal(1) - (-load).exp()
        return float(abs(observed - predicted) * 100)


def draw_high_epoch_absorption_trend(ax) -> None:
    """Draw high-epoch target-class absorption trends on an axis."""
    snapshots = latest_high_epoch_aggregate_series()
    checkpoint = latest_high_epoch_aggregate()
    if not snapshots or not checkpoint:
        ax.text(
            0.5,
            0.5,
            "High-epoch aggregate\nnot found",
            ha="center",
            va="center",
            transform=ax.transAxes,
            color=GRAY,
        )
        ax.set_axis_off()
        return

    family_order = [
        "uniform_fixed_row",
        "exchange_shell",
        "discrepancy_band",
        "run_defect",
        "integer_suffix",
    ]
    labels_by_family = {
        "uniform_fixed_row": "uniform",
        "exchange_shell": "exchange shell",
        "discrepancy_band": "discrepancy band",
        "run_defect": "run defect",
        "integer_suffix": "integer suffix",
    }
    colors = [BLUE, GREEN, ORANGE, RED, PURPLE]
    final_aggregate = checkpoint["aggregate"]
    max_y = 0.0
    xs_all = []

    for family, color in zip(family_order, colors, strict=True):
        xs = []
        ys = []
        for snapshot in snapshots:
            stats = snapshot["families"].get(family)
            if not stats or stats["records"] == 0:
                continue
            xs.append(stats["records"])
            ys.append(stats["hit_rate"])
        if not xs:
            continue
        ax.plot(xs, ys, color=color, linewidth=1.8, alpha=0.9, label=labels_by_family[family])
        ax.scatter([xs[-1]], [ys[-1]], color=color, s=42, zorder=5)
        xs_all.extend(xs)

    baseline = 1 / 47
    if xs_all:
        xs_band = np.linspace(max(1, min(xs_all)), max(xs_all), 200)
        sigma = np.sqrt(baseline * (1 - baseline) / xs_band)
        ax.fill_between(
            xs_band,
            np.maximum(0, baseline - 2 * sigma),
            baseline + 2 * sigma,
            color=GRAY,
            alpha=0.13,
            linewidth=0,
            label=r"binomial $\pm2\sigma$ around $1/47$",
        )
    ax.axhline(baseline, color=GRAY, linestyle="--", linewidth=1.4, label=r"$1/47$ small-factor baseline")
    final_lines = []
    for family, color in zip(family_order, colors, strict=True):
        if family not in final_aggregate:
            continue
        stats = final_aggregate[family]
        rate = stats["hits"] / stats["records"] if stats["records"] else 0.0
        max_y = max(max_y, rate)
        final_lines.append(f"{labels_by_family[family]}: {rate * 100:.3f}% ({stats['hits']}/{stats['records']})")

    if final_lines:
        ax.text(
            0.985,
            0.08,
            "Final rates\n" + "\n".join(final_lines),
            transform=ax.transAxes,
            ha="right",
            va="bottom",
            fontsize=8.5,
            bbox=dict(facecolor="white", edgecolor="#d0d0d0", alpha=0.92, boxstyle="round,pad=0.35"),
        )

    scanned = checkpoint["records_scanned"]
    row_n, row_u = checkpoint["row"]
    ax.set_ylim(0, max(0.04, max_y * 1.35))
    ax.set_xlabel("Samples per target class", fontsize=11)
    ax.set_ylabel(r"Fraction with $\gcd(D,\rho) > 1$", fontsize=11)
    ax.set_title(
        f"Class-conditioned gcd absorption — row $({row_n},{row_u})$\n{scanned:,} records scanned",
        fontsize=11,
    )
    ax.legend(fontsize=8.5, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.18), frameon=True)


def fig_divisibility_null() -> None:
    """Figure showing exact and sampled residue-null data."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 6.2), gridspec_kw={"wspace": 0.32})

    # --- Panel A: Poisson occupancy — predicted vs. observed fraction ---
    # Exact data from rho-cf-spectrum-probe-survey.md §7b / §8.
    poisson_data = [
        ("(8,5)", 0.987, 1.000),
        ("(11,6)", 0.295, 0.324),
        ("(13,8)", 0.546, 0.568),
        ("(16,9)", 0.221, 0.230),
        ("(16,10)", 0.709, 0.704),
        ("(19,11)", 0.196, 0.200),
        ("(21,13)", 0.333, 0.341),
    ]
    long_rows = latest_long_range_rows()
    ax = axes[0]

    # Sampled rows: plot as small points on the diagonal.
    if long_rows:
        s_pred = [float(row["poisson_pred"]) for row in long_rows]
        s_obs = [float(row["occupied_frac"]) for row in long_rows]
        ax.scatter(
            s_pred,
            s_obs,
            color=PURPLE,
            s=12,
            alpha=0.35,
            zorder=3,
            label=f"sampled rows ($n={long_rows[0]['row_n']}$–${long_rows[-1]['row_n']}$)",
        )

    # Exact survey anchors: larger markers with row labels
    pred = [d[1] for d in poisson_data]
    obs = [d[2] for d in poisson_data]
    labels = [d[0] for d in poisson_data]
    ax.scatter(pred, obs, color=BLUE, edgecolor="white", s=90, zorder=5, label="exact-enumeration anchors")
    for p, o, lab in zip(pred, obs, labels):
        ax.annotate(lab, xy=(p, o), xytext=(p + 0.02, o - 0.028), fontsize=8, color=BLUE)

    ax.plot([0, 1], [0, 1], color=GRAY, linewidth=1.5, linestyle="--", label="Perfect fit  $y = x$", zorder=1)

    ax.set_xlim(-0.02, 1.05)
    ax.set_ylim(-0.02, 1.05)
    ax.set_xlabel(r"Predicted occupied fraction  $1 - e^{-N/D}$", fontsize=11)
    ax.set_ylabel("Observed occupied fraction", fontsize=11)
    ax.set_title("Poisson occupancy fit\nexact anchors and sampled rows", fontsize=11)
    ax.legend(fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=1, frameon=True)

    # --- Panel B: relative null deviation where collisions are observable, plus exact CF anchors ---
    rms_data = [
        ("(8,5)", 56, 0.12436, True),
        ("(11,6)", 462, 0.04166, True),
        ("(13,8)", 1287, 0.02589, True),
        ("(15,9)", 5005, 0.01358, True),
        ("(16,9)", 11440, 0.00894, True),
        ("(16,10)", 8008, 0.01126, True),
        ("(19,11)", 75582, 0.00355, True),
        ("(21,13)", 203490, 0.00215, True),
        ("(22,13)", 497420, 0.00139, True),
        ("(6,3)", 20, 0.16956, False),
        ("(10,5)", 252, 0.05597, False),
        ("(12,6)", 924, 0.03024, False),
    ]
    ax2 = axes[1]
    collision_rows = []
    low_count_rows = []
    min_expected_collisions = 50.0
    for row in long_rows:
        samples = int(float(row["samples"]))
        expected_pairs = float(row["collision_pred"]) * samples * (samples - 1) / 2
        if int(float(row["collisions"])) <= 0:
            continue
        if expected_pairs >= min_expected_collisions:
            collision_rows.append((row, expected_pairs))
        else:
            low_count_rows.append((row, expected_pairs))
    if collision_rows:
        collision_n = [int(row["row_n"]) for row, _expected_pairs in collision_rows]
        collision_deviation = [float(row["collision_ratio"]) - 1.0 for row, _expected_pairs in collision_rows]
        ax2.scatter(
            collision_n,
            collision_deviation,
            color=ORANGE,
            s=46,
            alpha=0.78,
            label="sampled collision deviation",
            zorder=4,
        )
        poisson_band = []
        for _row, expected_pairs in collision_rows:
            poisson_band.append(2 / expected_pairs**0.5 if expected_pairs > 0 else np.nan)
        ax2.fill_between(
            collision_n,
            [-band for band in poisson_band],
            poisson_band,
            color=ORANGE,
            alpha=0.10,
            linewidth=0,
            label=r"sampled $\pm2/\sqrt{\lambda}$ band",
            zorder=1,
        )
    if low_count_rows:
        low_count_n = [int(row["row_n"]) for row, _expected_pairs in low_count_rows]
        ax2.axvspan(
            min(low_count_n) - 0.5,
            max(low_count_n) + 0.5,
            color=GRAY,
            alpha=0.09,
            linewidth=0,
            label=rf"collision tail $\lambda < {min_expected_collisions:.0f}$",
            zorder=0,
        )
        ax2.text(
            (min(low_count_n) + max(low_count_n)) / 2,
            0.64,
            "small-count\ncollision tail",
            color=GRAY,
            fontsize=8.5,
            ha="center",
            va="top",
        )
    exact_x = []
    exact_y = []
    for lab, C, rms_obs, _is_trivrow in rms_data:
        null_rms = 1.0 / C**0.5
        ratio = rms_obs / null_rms
        exact_x.append(int(lab.strip("()").split(",")[0]))
        exact_y.append(ratio - 1.0)
    ax2.scatter(
        exact_x,
        exact_y,
        color=BLUE,
        edgecolor="white",
        s=82,
        label=r"exact CF rms deviation",
        zorder=5,
    )

    ax2.axhline(0.0, color=GRAY, linewidth=1.5, linestyle="--", label="null deviation = 0")
    ax2.axhspan(-0.15, 0.15, alpha=0.08, color=GRAY, label=r"$\pm$15% reference")

    if collision_rows:
        ax2.axvline(
            max(collision_n),
            color=GRAY,
            linestyle=":",
            linewidth=0.8,
            label=rf"last reliable collision row: $n={max(collision_n)}$",
        )
        x_max = max([max(collision_n)] + [int(row["row_n"]) for row, _expected_pairs in low_count_rows])
        ax2.set_xlim(6, x_max + 8)
    ax2.set_xlabel("row length $n$", fontsize=11)
    ax2.set_ylabel(r"relative deviation from null", fontsize=10)
    ax2.set_title(
        "CF and collision residuals\ncentered at the random-residue null",
        fontsize=11,
    )
    ax2.set_ylim(-0.32, 0.78)
    ax2.legend(fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2, frameon=True)

    fig.suptitle(
        r"Figure 2: $\rho(w)\ \mathrm{mod}\ D$ — exact and sampled null diagnostics",
        fontsize=12,
        fontweight="bold",
    )
    fig.subplots_adjust(left=0.08, right=0.97, bottom=0.28, top=0.88, wspace=0.32)
    for output_dir in (OUT, EXPLANATIONS_OUT):
        fig.savefig(output_dir / "fig_div_null.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig_div_null.png")


def fig_poisson_residual_extended() -> None:
    """Focused view of Poisson occupancy residuals across the extended panels."""
    poisson_data = [
        ("(8,5)", 8, 0.987, 1.000),
        ("(11,6)", 11, 0.295, 0.324),
        ("(13,8)", 13, 0.546, 0.568),
        ("(16,9)", 16, 0.221, 0.230),
        ("(16,10)", 16, 0.709, 0.704),
        ("(19,11)", 19, 0.196, 0.200),
        ("(21,13)", 21, 0.333, 0.341),
    ]
    long_rows = latest_long_range_rows()
    uniform_rows = latest_uniform_adaptive_rows()

    fig, ax = plt.subplots(figsize=(13, 5.8))
    y_floor = 1e-150

    def log_error(error_pp: float) -> float:
        return float(np.log10(max(error_pp, y_floor)))

    if long_rows:
        x = [int(row["row_n"]) for row in long_rows]
        y = [log_error(stable_poisson_occupancy_error_pp(row)) for row in long_rows]
        ax.scatter(
            x,
            y,
            color=PURPLE,
            s=28,
            alpha=0.50,
            label=f"long-range sampled rows ($n={long_rows[0]['row_n']}$–${long_rows[-1]['row_n']}$)",
            zorder=3,
        )
    if uniform_rows:
        x = [int(row["row_n"]) for row in uniform_rows]
        y = [log_error(stable_poisson_occupancy_error_pp(row)) for row in uniform_rows]
        ax.scatter(
            x,
            y,
            color=ORANGE,
            marker="s",
            s=30,
            alpha=0.58,
            label=f"higher-sample rows ($n={uniform_rows[0]['row_n']}$–${uniform_rows[-1]['row_n']}$)",
            zorder=4,
        )

    exact_x = [n for _label, n, _pred, _obs in poisson_data]
    exact_y = [log_error(abs(obs - pred) * 100) for _label, _n, pred, obs in poisson_data]
    ax.scatter(
        exact_x,
        exact_y,
        color=BLUE,
        edgecolor="white",
        s=82,
        label="exact-enumeration anchors",
        zorder=5,
    )

    ax.axhline(log_error(3.0), color=GRAY, linestyle="--", linewidth=1.2, label="3 pp exact-row scale")
    ax.axhline(log_error(0.30), color=GRAY, linestyle=":", linewidth=1.3, label="0.30 pp high-sample scale")
    ax.text(
        0.985,
        0.92,
        "more negative means\nsmaller residual",
        transform=ax.transAxes,
        ha="right",
        va="top",
        fontsize=9,
        color=GRAY,
        bbox=dict(facecolor="white", edgecolor="#d0d0d0", alpha=0.90, boxstyle="round,pad=0.35"),
    )

    ax.set_xlim(5, 260)
    ax.set_ylim(-150, 1)
    ax.set_xlabel("row length $n$", fontsize=11)
    ax.set_ylabel(r"$\log_{10}$ absolute occupancy error (percentage points)", fontsize=11)
    ax.set_title("Figure 3: Extended Poisson occupancy residual trend", fontsize=12, fontweight="bold")
    ax.legend(fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=3, frameon=True)
    fig.subplots_adjust(left=0.08, right=0.97, bottom=0.26, top=0.90)
    for output_dir in (OUT, EXPLANATIONS_OUT):
        fig.savefig(output_dir / "fig_div_null_poisson_residual.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig_div_null_poisson_residual.png")


def fig_divisibility_epoch() -> None:
    """High-epoch absorption trend for the row (10000, 6309)."""
    fig, ax = plt.subplots(figsize=(13, 6.0))
    draw_high_epoch_absorption_trend(ax)
    fig.suptitle(
        "Figure 4: High-epoch gcd null check",
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )
    fig.subplots_adjust(left=0.08, right=0.97, bottom=0.28, top=0.82)
    for output_dir in (OUT, EXPLANATIONS_OUT):
        fig.savefig(output_dir / "fig_div_null_epoch.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig_div_null_epoch.png")


# ── main ─────────────────────────────────────────────────────────────────────


def main() -> None:
    print(f"Output directory: {OUT}\n")
    fig1_parity_word_and_near_return()
    fig_divisibility_null()
    fig_poisson_residual_extended()
    fig_divisibility_epoch()
    fig2_ab_floor_and_symbolic_bound()
    fig3_supply_gap()
    fig4_two_orbits()
    fig5_ej_cj_separation()
    fig7_triangular_address()
    fig8_shadow_decomposition()
    fig9_phase_picture()
    fig10_centered_green()
    fig11_proof_roadmap()
    print(f"\nAll figures written to {OUT}/")


if __name__ == "__main__":
    main()
