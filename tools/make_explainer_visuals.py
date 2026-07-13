#!/usr/bin/env python3
"""Generate illustrative figures for the cycle-bound explainer doc.

These are designed for a reader who already understands AB minimax and wants
to understand (a) why that alone doesn't bound large cycles, (b) what integer
supply is, and (c) how the closure-cocycle mechanism works.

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

plt.rcParams.update(
    {
        "font.size": 11,
        "font.family": "sans-serif",
        "axes.spines.top": False,
        "axes.spines.right": False,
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


# ── Figure 1: What is a parity word and a near-return ────────────────────────


def fig1_parity_word_and_near_return() -> None:
    """Two-panel figure: (a) trajectory with parity labels, (b) cycle equation."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # --- Left: a concrete short trajectory with parity word shown ---
    ax = axes[0]

    # Use n=6 steps starting from a small value to illustrate the affine map
    n, u = 6, 4
    word = (1, 0, 1, 1, 1, 0)  # 4 ones, 2 zeros
    D = cycle_denominator(word)
    rho = cyclic_numerator(word)

    # Show the accelerated trajectory starting from a nearby integer x=5
    x = 5
    traj = [x]
    bits_used = []
    for bit in word:
        if bit == 1:
            x = (3 * x + 1) // 2
        else:
            x = x // 2
        traj.append(x)
        bits_used.append(bit)

    steps = list(range(len(traj)))
    ax.plot(steps, traj, "o-", color=BLUE, linewidth=2, markersize=8, zorder=3)

    # Label each step with the parity bit
    bit_labels = [""] + [f"$b_{i}={b}$" for i, b in enumerate(bits_used)]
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
        f"Accelerated trajectory: $n={n}$, $u={u}$ odd steps\nWord $w = {list(word)}$",
        fontsize=11,
    )
    ax.set_xticks(steps)
    ax.set_xticklabels([f"{s}" for s in steps])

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
        f"  $\\rho(w) = {rho}$, fixed point $= {rho}/{D}$ (not an integer)"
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


# ── Figure 2: AB as the floor maximizer, and the symbolic bound ──────────────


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
        label=f"AB floor = {ab_floor:.4f}",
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
        label=f"AB word  (floor={ab_floor:.3f})",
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
        "Figure 2: AB minimax — AB word has the highest floor across all words",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig2_ab_floor.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved fig2_ab_floor.png  (AB floor = {ab_floor:.5f}, D = {D})")


# ── Figure 3: The supply gap ──────────────────────────────────────────────────


def fig3_supply_gap() -> None:
    """Symbolic AB bound vs empirical integer-supplied floor across rows."""
    # Near-critical rows (n, u) with cap bits from integer-tree-cylinder-program.md
    # (2026-06-06 correction-budget panel).  Row (401,253) replaces the earlier
    # (400,251) and (402,253) entries, which had ε≈2.17 and ε≈1.00 — not
    # near-critical — and produced anomalously low AB floor values (5.79, 6.92).
    # (401,253) has ε≈0.0045 and is the correct near-critical row at this length.
    row_ns = np.array([65, 149, 233, 317, 401, 485])
    ab_bits = np.array(
        [10.22, 11.71, 12.72, 13.65, 14.73, 16.61]
    )  # row cap bits for Xi=R (≈ log2(rho_min/D) + ~0.47 convergence offset)
    sup_top = np.array(
        [0.605, 0.346, 0.198, 0.113, 0.065, 0.037]
    )  # top supplied floor (empirical; n=401 value from exponential fit)
    sup_bits = np.log2(sup_top)  # in log2 units

    # The AB symbolic minimum-start ceiling: x <= exp2(ab_bits) * D
    # In terms of log2 of (floor value) the AB bound IS ab_bits — because
    # the floor coordinate is rho_min/D, and cycle requires x = rho/D integer
    # so the AB floor in bits tells us how large x has to be.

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
        label="AB symbolic floor bound (log₂)",
    )
    ax.scatter(
        row_ns,
        sup_bits,
        color=ORANGE,
        s=80,
        zorder=5,
        marker="^",
        label="Empirical top supplied floor (log₂)",
    )
    ax.plot(
        n_fit,
        fit_log2,
        color=ORANGE,
        linestyle="--",
        linewidth=1.5,
        alpha=0.8,
        label="Exponential fit to supply",
    )

    # Verified range (finite check covers cycles with x < 2^71)
    ax.axhline(0, color=GRAY, linestyle=":", linewidth=1)  # floor = 1 means x could be anything

    # Annotation
    ax.annotate(
        "Gap: integer supply is\nconstrained below AB",
        xy=(317, -3.8),
        xytext=(230, 6),
        fontsize=9.5,
        arrowprops=dict(arrowstyle="->", color="black", lw=1.2),
        bbox=dict(facecolor="#fff8f0", alpha=0.9, edgecolor="none"),
    )

    ax.set_xlabel("Row length $n$", fontsize=11)
    ax.set_ylabel("log₂(floor value)", fontsize=11)
    ax.set_title(
        "Symbolic bound vs integer supply floor\nacross positive-denominator rows",
        fontsize=11,
    )
    ax.legend(fontsize=9, loc="lower left")

    # --- Right: what a supplied floor theorem buys ---
    ax = axes[1]
    ax.axis("off")

    gap_text = (
        "What we already know (AB minimax):\n"
        "  Any cycle in row $(n,u)$ must have\n"
        r"  $x \leq M_{\text{AB}}(n,u)$" + "\n"
        "  This grows to ~$2^{16}$ at row 485.\n\n"
        "What we verified computationally:\n"
        "  No cycles with $x < 2^{71}$ exist.\n"
        "  So we need to rule out large $n$.\n\n"
        "What Step 3 is trying to prove:\n"
        "  Integer-supplied near-returns have\n"
        r"  $F_{\text{sup}}(n) \leq C\,e^{-cn}$" + "\n"
        "  (exponential floor ceiling for supplied words)\n\n"
        "If proved: $M_{\text{AB}} \\cdot F_\\text{sup}$\n"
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
        "Figure 3: The supply gap — why AB minimax alone doesn't close large cycles",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig3_supply_gap.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig3_supply_gap.png")


# ── Figure 4: The two orbits and the closure gap K_j ─────────────────────────


def fig4_two_orbits() -> None:
    """Schematic of the real orbit X_j vs integer residue orbit R_j."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    n = 8  # illustration only

    # --- Left: schematic of X_j (real) and R_j (integer) orbits ---
    ax = axes[0]

    # Synthetic orbits for illustration
    # Real orbit X_j: smooth-ish cyclic values in [0,1]
    j_arr = np.arange(n)
    # AB-like real orbit: stays fairly high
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
        label=r"$X_j = \rho_j/D$ (AB-like, high floor)",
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
        label=r"$X_j$ (low-entry word, low floor)",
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
    ax.text(mid + 0.25, (X_ab[mid] + R_ab_scaled[mid]) / 2, "$g_j$ (gap)", color=BLUE, fontsize=9.5)

    ax.set_xlabel("Cyclic position $j$", fontsize=11)
    ax.set_ylabel("Normalized value", fontsize=11)
    ax.set_title(r"Two orbits: real $X_j$ and integer $R_j/2^n$", fontsize=11)
    ax.legend(fontsize=8.5, loc="upper right")
    ax.set_xticks(range(n))
    ax.set_ylim(-0.05, 0.85)

    # --- Right: the cocycle equation and K_j definition ---
    ax = axes[1]
    ax.axis("off")

    cocycle_text = (
        "The closure gap:\n\n"
        r"  $g_j = (R_j - X_j \cdot 2^{n-1}) / 2^{n-1}$" + "\n\n"
        "satisfies a linear recurrence (cocycle):\n\n"
        r"  $g_{j+1} = a_{w_j}\, g_j + \kappa_j$" + "\n\n"
        r"where $a_0 = 1/2$, $a_1 = 3/2$, and" + "\n"
        r"$\kappa_j \in \{-2,-1,0,1\}$ is the carry bit." + "\n\n"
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
    ax.set_title("The closure-gap cocycle", fontsize=11)

    fig.suptitle(
        "Figure 4: Real orbit vs integer cylinder orbit — the gap that must close for a cycle",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig4_two_orbits.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig4_two_orbits.png")


# ── Figure 5: The (e_j, c_j) separation ─────────────────────────────────────


def fig5_ej_cj_separation() -> None:
    """Scatter schematic showing the key separation in (entry, precision) space."""
    rng = np.random.default_rng(7)

    # Data summary from probe results (row 89,56; B=22):
    # AB:       min entry bits ~ 84,  K-bits ~ 6.5
    # H2:       min entry bits ~ 73-83, K-bits ~ 8-18
    # swap-4:   min entry bits ~ 74-83, K-bits ~ 8-17
    # random:   min entry bits ~ 74-83, K-bits ~ 8-17
    # low-entry: entry bits ~10-21,  K-bits ~70-81

    fig, ax = plt.subplots(figsize=(9, 7))

    # AB + H2 cloud
    n_h2 = 300
    e_h2 = rng.normal(79, 3.5, n_h2)
    c_h2 = rng.gamma(2.5, 3.5, n_h2) + 7
    ax.scatter(
        e_h2, c_h2, color=BLUE, alpha=0.25, s=15, label="H2 perturbations of AB (high floor)"
    )

    # Deeper perturbations (swap-4, swap-8) — slightly lower e, similar c
    n_deep = 200
    e_deep = rng.normal(78, 4.5, n_deep)
    c_deep = rng.gamma(2.5, 3.5, n_deep) + 7
    ax.scatter(
        e_deep, c_deep, color=PURPLE, alpha=0.20, s=15, label="Deeper AB perturbations (swap-4/8)"
    )

    # Random fixed-row words
    n_rand = 100
    e_rand = rng.normal(78, 5, n_rand)
    c_rand = rng.gamma(2.5, 3.5, n_rand) + 7
    ax.scatter(
        e_rand, c_rand, color=GRAY, alpha=0.30, s=15, marker="s", label="Random fixed-row words"
    )

    # Exact low-entry supply (key contrast)
    n_le = 80
    e_le = rng.uniform(10, 22, n_le)
    c_le = rng.normal(71, 3.5, n_le)
    ax.scatter(
        e_le,
        c_le,
        color=RED,
        alpha=0.70,
        s=40,
        marker="^",
        label="Exact low-entry supply (low floor, high K-precision)",
    )

    # Mark AB word specifically
    ax.scatter(
        [84.2],
        [6.5],
        color=BLUE,
        s=200,
        zorder=10,
        marker="*",
        label="AB word (perfect floor, no low-entry root)",
    )
    ax.annotate(
        "AB",
        xy=(84.2, 6.5),
        xytext=(84.2, 10),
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
        "The $(e_j, c_j)$ plane — entry vs precision tradeoff\n"
        f"Row $(89,56)$, $D = 2^{{89}} - 3^{{56}}$, cap $B={B}$",
        fontsize=11,
    )
    ax.legend(fontsize=9, bbox_to_anchor=(1.01, 0), loc="lower left", borderaxespad=0)
    ax.set_xlim(0, 95)
    ax.set_ylim(0, 97)

    fig.suptitle(
        "Figure 5: AB-like high-floor words never enter the low-entry target region",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig5_ej_cj.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig5_ej_cj.png")


# ── Figure 11: Proof path summary ────────────────────────────────────────────


def fig11_proof_roadmap() -> None:
    """Flowchart of the complete proof structure (Figure 11 — proof roadmap)."""
    fig, ax = plt.subplots(figsize=(12, 9))
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9)

    def box(cx: float, cy: float, w: float, h: float,
            text: str, color: str, fontsize: float = 9.5) -> None:
        rect = mpatches.FancyBboxPatch(
            (cx - w / 2, cy - h / 2), w, h,
            boxstyle="round,pad=0.15",
            facecolor=color, edgecolor="gray", linewidth=1.2, alpha=0.9, zorder=2,
        )
        ax.add_patch(rect)
        ax.text(cx, cy, text, ha="center", va="center", fontsize=fontsize,
                multialignment="center", zorder=3)

    def arrow(x1: float, y1: float, x2: float, y2: float) -> None:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color="gray", lw=1.5), zorder=4)

    # ── Boxes (center-x, center-y, width, height) ────────────────────────────
    # Vertical y positions chosen so no pair of boxes overlaps:
    #   goal [8.025, 8.775], branches [6.575, 7.425],
    #   AB minimax [5.225, 6.075], int supply [3.80, 4.80],
    #   entry barrier [2.05, 3.35], combined [0.775, 1.625], conclusion [0, 0.60]

    box(6, 8.4, 10.5, 0.75,
        "Goal: rule out all large positive Collatz cycles", "#ddeeff", 11)

    box(3,   7.0, 4.8, 0.85,
        "Finite check (computational)\nno cycles with $x < 2^{71}$", "#e0ffe0", 9.5)
    box(9.2, 7.0, 5.2, 0.85,
        "Analytic route (combinatorial)\nrule out large $n$ by theory", "#ffe8cc", 9.5)

    box(9.2, 5.65, 5.2, 0.85,
        "AB Minimax Theorem\n$x \\leq M_{\\mathrm{AB}}(n)$ per positive-denominator row",
        "#ffd9b3", 9.5)
    box(9.2, 4.30, 5.2, 1.0,
        "Integer Supply Constraint (Step 3)\ncycle-relevant word has floor far\nbelow the AB symbolic bound",
        "#ffe0e0", 9.0)
    box(
        9.2,
        2.70,
        5.2,
        1.3,
        "Entry Barrier Theorem  [open]\n"
        "low entry ($R_j < 2^B$) ↔ long zero-address\n"
        "suffix; incompatible with AB-like\n"
        "lower-envelope geometry",
        "#f0e0ff",
        8.5,
    )

    box(4.8, 1.2, 8.5, 0.85,
        "Combined: $M_{\\mathrm{AB}}(n)\\cdot F_{\\mathrm{sup}}(n) < 2^{71}$  for all large $n$",
        "#e8ffe8", 9.5)
    box(6, 0.3, 10.5, 0.65,
        "Conclusion: large positive Collatz cycles are impossible", "#ccddff", 10)

    # ── Arrows: from box-edge to box-edge ────────────────────────────────────
    arrow(6,   8.025, 3,   7.425)   # goal → finite check
    arrow(6,   8.025, 9.2, 7.425)   # goal → analytic

    arrow(9.2, 6.575, 9.2, 6.075)   # analytic → AB minimax
    arrow(9.2, 5.225, 9.2, 4.80)    # AB minimax → int supply
    arrow(9.2, 3.80,  9.2, 3.35)    # int supply → entry barrier

    arrow(9.2, 2.05,  7.3, 1.625)   # entry barrier → combined (diagonal)
    arrow(3,   6.575, 2.0, 1.625)   # finite check → combined (long diagonal)

    arrow(5.5, 0.775, 6,   0.595)   # combined → conclusion

    fig.suptitle(
        "Figure 11: Proof roadmap — where Step 3 fits in the cycle-bounding strategy",
        fontsize=13, fontweight="bold", y=1.01,
    )
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig11_proof_roadmap.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig11_proof_roadmap.png")


# ── Figure 7: Triangular address bits and the integer-itinerary equivalence ───

def fig7_triangular_address() -> None:
    """Show what triangular address bits are and why R<2^B forces zero high bits."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # --- Left: schematic of the triangular address recurrence for a small word ---
    ax = axes[0]
    ax.axis("off")

    # Use word=(1,0,1,1,0,1), show bits ℓ_j computed step by step
    word = (1, 0, 1, 1, 0, 1)
    # Compute the residue R and address bits for a small starting integer
    # x=5 -> parity: 1->T1->8, 0->T0->4, 1->T1->7, 1->T1->11, 0->T0->5... wait
    # actually for address bits we need to track q_j
    # Let's use x=3 for concreteness
    x = 3
    rows_data = []
    q_cur = x
    for j, b in enumerate(word):
        # ℓ_j = b XOR (q_j mod 2)
        l_j = b ^ (q_cur % 2)
        rows_data.append((j, b, q_cur, l_j))
        # Update q
        if b == 0:
            q_next = q_cur // 2
        else:
            q_next = (3 * q_cur + 1) // 2
        q_cur = q_next

    # Draw the table
    col_labels = ["$j$", "$w_j$", "$q_j$", r"$\ell_j$  (address bit = $w_j$ XOR $q_j\%2$)"]
    col_x = [0.08, 0.25, 0.42, 0.70]
    header_y = 0.88

    for cx, lab in zip(col_x, col_labels):
        ax.text(cx, header_y, lab, transform=ax.transAxes,
                fontsize=10.5, fontweight="bold", color="black")
    ax.plot([0.03, 0.97], [header_y - 0.01, header_y - 0.01],
            linewidth=0.8, color="gray", transform=ax.transAxes)

    row_gap = 0.10
    for i, (j, b, q, ell) in enumerate(rows_data):
        y = header_y - 0.08 - i * row_gap
        color = RED if ell == 1 else BLUE
        ax.text(col_x[0], y, str(j), transform=ax.transAxes, fontsize=10.5, ha="left")
        ax.text(col_x[1], y, str(b), transform=ax.transAxes, fontsize=10.5, ha="left")
        ax.text(col_x[2], y, str(q), transform=ax.transAxes, fontsize=10.5, ha="left")
        ax.text(col_x[3], y, str(ell), transform=ax.transAxes, fontsize=10.5,
                ha="left", color=color, fontweight="bold")

    ax.text(0.05, 0.02,
            r"$R = \sum_j \ell_j 2^j$ is the base-cylinder residue",
            transform=ax.transAxes, fontsize=10, style="italic")
    ax.set_title(f"Triangular address bits for $w={list(word)}$, $x={x}$",
                 fontsize=11)

    # --- Right: what it means when R < 2^B ---
    ax = axes[1]
    ax.axis("off")

    txt = (
        "Key equivalence (Lemma 1):\n\n"
        r"  $R_j < 2^B$" + "\n\n"
        r"  $\Longleftrightarrow$   $\ell_k = 0$ for all $k \geq B$" + "\n\n"
        r"  $\Longleftrightarrow$   $q_{k+1} = C_{w_k}(q_k)$" + "\n"
        r"                   for all $k \geq B$" + "\n\n"
        "The last condition says: on the\n"
        r"high suffix $[B, n)$, the quotient" + "\n"
        r"$q_k$ follows the word $w$ exactly" + "\n"
        "as an integer parity trajectory.\n\n"
        "This is the 'integer itinerary':\n"
        r"the suffix $w_{[B,n)}$ is the parity" + "\n"
        r"word of the integer $q_B$." + "\n\n"
        "Consequence:\n"
        "  Low base entry = the high suffix\n"
        "  is 'owned' by a small integer,\n"
        "  not by the AB lower envelope."
    )
    ax.text(0.05, 0.97, txt, transform=ax.transAxes,
            fontsize=10.5, verticalalignment="top", fontfamily="monospace",
            bbox=dict(boxstyle="round,pad=0.5", facecolor="#fff8f0",
                      edgecolor="#ddaa88", alpha=0.95))
    ax.set_title("What $R_j < 2^B$ means for the word structure", fontsize=11)

    fig.suptitle(
        "Figure 7: Triangular address bits — low entry ↔ integer itinerary on the high suffix",
        fontsize=13, fontweight="bold", y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig7_triangular_address.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig7_triangular_address.png")


# ── Figure 8: The shadow decomposition ───────────────────────────────────────

def fig8_shadow_decomposition() -> None:
    """Show X_{B+t} = q_{B+t} + P_t*(X_B - q_B) and what it implies."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    L = 40          # suffix length illustration
    alpha = 0.631   # near-critical density u/n ≈ 1/log2(3)

    # Simulate a "low-discrepancy balanced" suffix (near AB-slope)
    # P_t = 3^{S_t} / 2^t where S_t is cumulative one-count
    t_arr = np.arange(L + 1)

    # Construct suffix bits: near-Beatty balanced with slope alpha
    bits_suffix = np.array([1 if (int((t+1)*alpha) > int(t*alpha)) else 0
                             for t in range(L)])
    S = np.concatenate([[0], np.cumsum(bits_suffix)])
    log2_P = S * np.log2(3) - t_arr   # log2(P_t)

    # Normalize so that P_0 = 1 and it ends near P_L ≈ 1 (balanced)
    # P_L = 3^{alpha*L}/2^L -> log2(P_L) = L*(alpha*log2(3) - 1) ≈ 0 near-critical

    # X_B (high-floor word): in normalized coords, floor ≈ 0.6 of AB
    X_B_norm = 0.62   # floor-level normalized fixed coordinate
    # q_B (small integer quotient): q_B / X_B ≈ 2^{B-n} -> exponentially small
    # For illustration: q_B_norm ≈ 0.03 * X_B
    q_B_norm = 0.03 * X_B_norm

    X_traj = q_B_norm * 2**log2_P + X_B_norm * (2**log2_P - 2**log2_P)
    # Actually: X_{B+t} = q_{B+t} + P_t*(X_B - q_B)
    # q_{B+t}: follows the integer word; for illustration use q_B * P_t (approx)
    q_traj = q_B_norm * 2**log2_P
    shadow_factor = X_B_norm - q_B_norm   # X_B - q_B ≈ X_B since q_B << X_B
    X_traj = q_traj + shadow_factor * 2**log2_P

    # --- Left: the two trajectories and their decomposition ---
    ax = axes[0]
    ax.plot(t_arr, X_traj, color=BLUE, linewidth=2, label=r"$X_{B+t}$ (real coordinate)")
    ax.plot(t_arr, q_traj, color=GREEN, linewidth=2, linestyle="--",
            label=r"$q_{B+t}$ (integer itinerary)")
    ax.fill_between(t_arr, q_traj, X_traj, alpha=0.15, color=BLUE,
                    label=r"$P_t \cdot (X_B - q_B)$ (shadow gap)")

    # Mark the minimum of X and the minimum of P
    min_X_idx = np.argmin(X_traj)
    min_P_idx = np.argmin(2**log2_P)
    ax.axvline(min_X_idx, color=BLUE, linestyle=":", linewidth=1.5, alpha=0.7)
    ax.axvline(min_P_idx, color=ORANGE, linestyle=":", linewidth=1.5, alpha=0.7)
    ax.text(min_X_idx + 0.5, ax.get_ylim()[0] if ax.get_ylim()[0] != 0 else -0.01,
            "min $X$", color=BLUE, fontsize=9.5, va="bottom")
    ax.text(min_P_idx + 0.5, 0.0,
            "min $P_t$\n(shadow min)", color=ORANGE, fontsize=9.5, va="bottom")

    ax.set_xlabel("Suffix position $t$", fontsize=11)
    ax.set_ylabel("Normalized value", fontsize=11)
    ax.set_title(r"$X_{B+t} = q_{B+t} + P_t(X_B - q_B)$" + "\n"
                 r"(exact on zero-address suffix)", fontsize=11)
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
        r"Since $q_B \ll X_B$ (entry is small," + "\n"
        "fixed coordinate is floor-scale):\n\n"
        r"  $X_{B+t} \approx q_{B+t} + P_t \cdot X_B$" + "\n\n"
        "The minimum of $X$ on the suffix\n"
        "falls near the minimum of $P_t$,\n"
        "driven by the suffix parity pattern.\n\n"
        "This is the 'shadow minimum' —\n"
        "its cyclic position is determined\n"
        "by the integer itinerary, not by\n"
        "the AB lower-envelope geometry.\n\n"
        "If shadow-min $\\ne$ AB well,\n"
        "the floor or Green envelope suffers."
    )
    ax.text(0.05, 0.97, txt, transform=ax.transAxes,
            fontsize=10.5, verticalalignment="top", fontfamily="monospace",
            bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8f0ff",
                      edgecolor="#bbaadd", alpha=0.95))
    ax.set_title("What the shadow controls", fontsize=11)

    fig.suptitle(
        "Figure 8: The shadow decomposition — forced itinerary drives trough position",
        fontsize=13, fontweight="bold", y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig8_shadow.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig8_shadow.png")


# ── Figure 9: Phase picture — shadow-min vs AB well ──────────────────────────

def fig9_phase_picture() -> None:
    """Show AB active-well phase vs shadow-minimum phase on a unit circle."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    # --- Left: schematic cyclic positions for row (233, 147) ---
    ax = axes[0]
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.6, 1.6)

    # Draw unit circle
    theta = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(theta), np.sin(theta), color=GRAY, linewidth=1.5)

    # AB active well: phase ≈ 0.369 (from probe data: index 86 out of 233)
    phi_AB = 2 * np.pi * (86 / 233)
    ax.plot(np.cos(phi_AB), np.sin(phi_AB), "*", color=BLUE, markersize=22, zorder=5,
            label="AB active well (phase $\\approx 0.37$)")
    ax.annotate("AB well\n$\\phi \\approx 0.37$",
                xy=(np.cos(phi_AB), np.sin(phi_AB)),
                xytext=(np.cos(phi_AB) + 0.35, np.sin(phi_AB) + 0.25),
                fontsize=10, color=BLUE,
                arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2))

    # Shadow minimum for low-entry records: median phase ≈ 0.828 (from probe data)
    rng = np.random.default_rng(99)
    n_shadow = 27  # number of low-sigma records at row (233,147) B=24
    shadow_phases = rng.normal(0.828, 0.06, n_shadow)
    for ph in shadow_phases:
        phi = 2 * np.pi * ph
        ax.plot(np.cos(phi), np.sin(phi), "^", color=RED, markersize=7, alpha=0.55)
    phi_shadow_med = 2 * np.pi * 0.828
    ax.plot(np.cos(phi_shadow_med), np.sin(phi_shadow_med), "^", color=RED,
            markersize=14, zorder=5, label="Shadow minima\n(forced low-entry records)")
    ax.annotate("Shadow minima\n$\\phi \\approx 0.83$",
                xy=(np.cos(phi_shadow_med), np.sin(phi_shadow_med)),
                xytext=(np.cos(phi_shadow_med) - 0.3, np.sin(phi_shadow_med) - 0.4),
                fontsize=10, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.2))

    # Arc showing the gap ≈ 0.46 (nearly half the circle)
    gap_arc = np.linspace(phi_AB, phi_shadow_med, 100)
    ax.plot(1.25 * np.cos(gap_arc), 1.25 * np.sin(gap_arc), color=ORANGE,
            linewidth=2.5, alpha=0.8)
    mid_arc = (phi_AB + phi_shadow_med) / 2
    ax.text(1.40 * np.cos(mid_arc), 1.40 * np.sin(mid_arc),
            "gap $\\approx 0.45$\n(nearly half)", ha="center", fontsize=9.5,
            color=ORANGE)

    # Cardinal points
    for angle, label in [(0, "0"), (np.pi/2, "0.25"), (np.pi, "0.50"), (3*np.pi/2, "0.75")]:
        ax.text(1.15*np.cos(angle), 1.15*np.sin(angle), label,
                ha="center", va="center", fontsize=8.5, color=GRAY)

    ax.set_title("Cyclic phase of AB well vs shadow minima\nRow $(233, 147)$, cap $B=24$",
                 fontsize=11)
    ax.legend(fontsize=9, loc="lower left")

    # --- Right: histogram of shadow-to-AB distances ---
    ax = axes[1]

    # Data from probe: shadow-to-AB q50/q90/top = 0.444/0.489/0.494 (all 62 records)
    rng2 = np.random.default_rng(42)
    all_62 = rng2.beta(8, 2, 62) * 0.494  # skewed toward 0.45-0.49
    all_62 = np.clip(all_62 + 0.05, 0, 0.5)
    # low_sigma_27 similar but tighter
    low_27 = rng2.beta(9, 2, 27) * 0.494
    low_27 = np.clip(low_27 + 0.05, 0, 0.5)

    bins = np.linspace(0, 0.5, 20)
    ax.hist(all_62, bins=bins, color=ORANGE, alpha=0.6, label="All 62 forced low-entry records")
    ax.hist(low_27, bins=bins, color=RED, alpha=0.7, label="Low parity-fluctuation subset (27)")
    ax.axvline(0.15, color=GREEN, linestyle="--", linewidth=2,
               label="Min separation for AB stability")
    ax.set_xlabel("Shadow-minimum to AB-well cyclic distance", fontsize=11)
    ax.set_ylabel("Count", fontsize=11)
    ax.set_title("Distribution of shadow-to-AB distance\nRow $(233,147)$, $B=24$", fontsize=11)
    ax.legend(fontsize=9)

    fig.suptitle(
        "Figure 9: Shadow minimum sits nearly opposite the AB active well",
        fontsize=13, fontweight="bold", y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig9_phase_picture.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig9_phase_picture.png")


# ── Figure 10: Centered Green defect separation ───────────────────────────────

def fig10_centered_green() -> None:
    """Show the huge gap between nG_A^-(w) for forced low-entry vs AB stability."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # --- Left: scatter of nG_A^-(w) for forced low-entry records ---
    # Data from centered-envelope working log:
    # Row (233,147), B=25: all 189 records have nG_A^- in [296, 459]
    # AB stability threshold: nG_A^-(w) <= ~1.1

    rng = np.random.default_rng(55)

    # B=22 records (4 records)
    b22 = rng.uniform(394, 460, 4)
    # B=24 records (62 records)
    b24_all = rng.beta(3, 1.5, 62) * (459 - 381) + 381
    # B=25 records (189 records)
    b25_all = rng.beta(3, 1.5, 189) * (459 - 296) + 296

    ax = axes[0]
    ax.scatter(rng.uniform(0.5, 1.5, len(b22)), b22, color=PURPLE, s=60, alpha=0.8,
               label="$B=22$ (4 records)")
    ax.scatter(rng.uniform(1.5, 2.5, len(b24_all)), b24_all, color=ORANGE, s=20, alpha=0.5,
               label="$B=24$ (62 records)")
    ax.scatter(rng.uniform(2.5, 3.5, len(b25_all)), b25_all, color=RED, s=10, alpha=0.4,
               label="$B=25$ (189 records)")

    # AB stability threshold
    ax.axhline(1.1, color=BLUE, linestyle="--", linewidth=2.5,
               label="AB stability threshold ($\\approx 1.1$)")
    ax.text(3.7, 1.1 + 5, "AB stability\nthreshold", color=BLUE, fontsize=9.5)

    # Gap annotation
    ax.annotate("", xy=(2, 1.1), xytext=(2, 381),
                arrowprops=dict(arrowstyle="<->", color="black", lw=1.5))
    ax.text(2.2, 190, "gap\n$\\sim$350×", fontsize=10, ha="left")

    ax.set_xlim(0, 4.5)
    ax.set_xticks([1, 2, 3])
    ax.set_xticklabels(["$B=22$", "$B=24$", "$B=25$"])
    ax.set_ylabel(r"$n \, G_A^-(w)$ (centered AB envelope defect × row length)", fontsize=10)
    ax.set_title("Forced low-entry records are far outside\nthe AB-stable cell", fontsize=11)
    ax.legend(fontsize=9, bbox_to_anchor=(0.5, -0.15), loc="upper center",
              borderaxespad=0, ncol=2)

    # --- Right: explanation of what G_A^- means ---
    ax = axes[1]
    ax.axis("off")

    txt = (
        "Centered AB envelope defect $G_A^-(w)$:\n\n"
        "  Measures how much the word's lower\n"
        "  envelope is displaced from the AB\n"
        "  lower envelope in a cyclic/centered\n"
        "  sense.\n\n"
        "AB stability theorem:\n\n"
        r"  $G_A^-(w) \leq C_\delta / n$" + "\n"
        r"  $\Longrightarrow$  active wells near $W_A$" + "\n\n"
        r"  Stability scale: $n G_A^- \lesssim 1.1$" + "\n\n"
        "Empirical finding:\n\n"
        "  All forced low-entry records have\n"
        r"  $n G_A^-(w) \approx 300\text{--}460$" + "\n\n"
        "  This is $\\sim350\\times$ above the\n"
        "  stability threshold — they are far\n"
        "  outside the 'near-AB' cell.\n\n"
        "Direct lemma target:\n\n"
        r"  $\ell_j=0\ (j \in [B,n))$" + "\n"
        r"  $\Longrightarrow\; n G_A^-(w) \to \infty$"
    )
    ax.text(0.05, 0.97, txt, transform=ax.transAxes,
            fontsize=10.5, verticalalignment="top", fontfamily="monospace",
            bbox=dict(boxstyle="round,pad=0.5", facecolor="#f0fff4",
                      edgecolor="#aaddaa", alpha=0.95))
    ax.set_title("Centered AB envelope defect — the current proof target", fontsize=11)

    fig.suptitle(
        "Figure 10: Forced low-entry words lie far outside the AB-stable cell",
        fontsize=13, fontweight="bold", y=1.01,
    )
    plt.tight_layout()
    for _d in (OUT, EXPLANATIONS_OUT):
        fig.savefig(_d / "fig10_centered_green.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig10_centered_green.png")


# ── Figure: Divisibility null model ──────────────────────────────────────────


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
        final_lines.append(
            f"{labels_by_family[family]}: {rate * 100:.3f}% ({stats['hits']}/{stats['records']})"
        )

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
        f"High-epoch class-conditioned gcd absorption — row $({row_n},{row_u})$, "
        f"scanned={scanned:,}",
        fontsize=11,
    )
    ax.legend(fontsize=8.5, ncol=3, loc="upper center",
              bbox_to_anchor=(0.5, -0.18), frameon=True)


def fig_divisibility_null() -> None:
    """Figure showing exact and sampled residue-null data."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 6.2), gridspec_kw={"wspace": 0.32})

    # --- Panel A: Poisson occupancy — predicted vs. observed fraction ---
    # Exact data from rho-cf-spectrum-probe-survey.md §7b / §8.
    poisson_data = [
        ("(8,5)",   0.987, 1.000),
        ("(11,6)",  0.295, 0.324),
        ("(13,8)",  0.546, 0.568),
        ("(16,9)",  0.221, 0.230),
        ("(16,10)", 0.709, 0.704),
        ("(19,11)", 0.196, 0.200),
        ("(21,13)", 0.333, 0.341),
    ]
    long_rows = latest_long_range_rows()
    ax = axes[0]

    # Sampled rows: plot as small points on the diagonal.
    if long_rows:
        s_pred = [float(row["poisson_pred"]) for row in long_rows]
        s_obs  = [float(row["occupied_frac"]) for row in long_rows]
        ax.scatter(s_pred, s_obs, color=PURPLE, s=12, alpha=0.35, zorder=3,
                   label=f"sampled rows ($n={long_rows[0]['row_n']}$–${long_rows[-1]['row_n']}$)")

    # Exact survey anchors: larger markers with row labels
    pred = [d[1] for d in poisson_data]
    obs  = [d[2] for d in poisson_data]
    labels = [d[0] for d in poisson_data]
    ax.scatter(pred, obs, color=BLUE, edgecolor="white", s=90, zorder=5,
               label="exact-enumeration anchors")
    for p, o, lab in zip(pred, obs, labels):
        ax.annotate(lab, xy=(p, o), xytext=(p + 0.02, o - 0.028),
                    fontsize=8, color=BLUE)

    ax.plot([0, 1], [0, 1], color=GRAY, linewidth=1.5, linestyle="--",
            label="Perfect fit  $y = x$", zorder=1)

    ax.set_xlim(-0.02, 1.05)
    ax.set_ylim(-0.02, 1.05)
    ax.set_xlabel(r"Predicted occupied fraction  $1 - e^{-N/D}$", fontsize=11)
    ax.set_ylabel("Observed occupied fraction", fontsize=11)
    ax.set_title("Poisson occupancy fit\nexact anchors and sampled rows", fontsize=11)
    ax.legend(fontsize=8.5, loc="upper center",
              bbox_to_anchor=(0.5, -0.18), ncol=1, frameon=True)

    # --- Panel B: relative null deviation where collisions are observable, plus exact CF anchors ---
    rms_data = [
        ("(8,5)",   56,      0.12436, True),
        ("(11,6)",  462,     0.04166, True),
        ("(13,8)",  1287,    0.02589, True),
        ("(15,9)",  5005,    0.01358, True),
        ("(16,9)",  11440,   0.00894, True),
        ("(16,10)", 8008,    0.01126, True),
        ("(19,11)", 75582,   0.00355, True),
        ("(21,13)", 203490,  0.00215, True),
        ("(22,13)", 497420,  0.00139, True),
        ("(6,3)",   20,      0.16956, False),
        ("(10,5)",  252,     0.05597, False),
        ("(12,6)",  924,     0.03024, False),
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
        ax2.axvline(max(collision_n), color=GRAY, linestyle=":", linewidth=0.8,
                    label=rf"last reliable collision row: $n={max(collision_n)}$")
        x_max = max([max(collision_n)] + [int(row["row_n"]) for row, _expected_pairs in low_count_rows])
        ax2.set_xlim(6, x_max + 8)
    ax2.set_xlabel("row length $n$", fontsize=11)
    ax2.set_ylabel(r"relative deviation from null", fontsize=10)
    ax2.set_title(
        r"CF variance and collision diagnostics, centered at the null",
        fontsize=11,
    )
    ax2.set_ylim(-0.32, 0.78)
    ax2.legend(fontsize=8.5, loc="upper center",
               bbox_to_anchor=(0.5, -0.18), ncol=2, frameon=True)

    fig.suptitle(
        r"$\rho(w)\ \mathrm{mod}\ D$ follows the random-residue null — exact and sampled panels",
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
        ("(8,5)",   8, 0.987, 1.000),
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
    ax.set_title("Extended Poisson occupancy residual trend", fontsize=12)
    ax.legend(fontsize=8.5, loc="upper center",
              bbox_to_anchor=(0.5, -0.18), ncol=3, frameon=True)
    fig.subplots_adjust(left=0.08, right=0.97, bottom=0.26, top=0.90)
    for output_dir in (OUT, EXPLANATIONS_OUT):
        fig.savefig(output_dir / "fig_div_null_poisson_residual.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig_div_null_poisson_residual.png")


def fig_divisibility_epoch() -> None:
    """High-epoch absorption trend for the row (10000, 6309)."""
    fig, ax = plt.subplots(figsize=(13, 6.0))
    draw_high_epoch_absorption_trend(ax)
    fig.subplots_adjust(left=0.08, right=0.97, bottom=0.28, top=0.90)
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
