#!/usr/bin/env python3
"""Generate illustrative figures for the Step 3 explainer doc.

These are designed for a reader who already understands AB minimax and wants
to understand (a) why that alone doesn't bound large cycles, (b) what integer
supply is, and (c) how the closure-cocycle mechanism works.

Run with:
    uv run python tools/make_step3_explainer_visuals.py
"""

from __future__ import annotations

import sys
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

OUT = Path(__file__).parent.parent / "docs" / "step3_explainer"
OUT.mkdir(exist_ok=True)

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
    ax.legend(handles=handles, fontsize=9, loc="upper right")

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
    fig.savefig(OUT / "fig1_parity_word.png", dpi=130, bbox_inches="tight")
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
    fig.savefig(OUT / "fig2_ab_floor.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved fig2_ab_floor.png  (AB floor = {ab_floor:.5f}, D = {D})")


# ── Figure 3: The supply gap ──────────────────────────────────────────────────


def fig3_supply_gap() -> None:
    """Symbolic AB bound vs empirical integer-supplied floor across rows."""
    # Row lengths (n values) at which both AB bound and supply data exist
    # From supplied-floor-bound-scenarios.md (2026-06-13 refreshed fits)
    row_ns = np.array([65, 149, 233, 317, 400, 402, 485])
    ab_bits = np.array(
        [10.22, 11.71, 12.72, 13.65, 5.79, 6.92, 16.61]
    )  # log2 of AB floor (symbolic)
    sup_top = np.array(
        [0.605, 0.346, 0.198, 0.113, 0.065, 0.064, 0.037]
    )  # top supplied floor (empirical)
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
    fig.savefig(OUT / "fig3_supply_gap.png", dpi=130, bbox_inches="tight")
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
    fig.savefig(OUT / "fig4_two_orbits.png", dpi=130, bbox_inches="tight")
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
    ax.legend(fontsize=9, loc="lower right")
    ax.set_xlim(0, 95)
    ax.set_ylim(0, 97)

    fig.suptitle(
        "Figure 5: AB-like high-floor words never enter the low-entry target region",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    plt.tight_layout()
    fig.savefig(OUT / "fig5_ej_cj.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig5_ej_cj.png")


# ── Figure 6: Proof path summary ─────────────────────────────────────────────


def fig6_proof_roadmap() -> None:
    """Simple flowchart of the proof structure."""
    fig, ax = plt.subplots(figsize=(11, 7))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 9)

    def box(ax, x, y, w, h, text, color, fontsize=9.5):
        rect = mpatches.FancyBboxPatch(
            (x - w / 2, y - h / 2),
            w,
            h,
            boxstyle="round,pad=0.2",
            facecolor=color,
            edgecolor="gray",
            linewidth=1.2,
            alpha=0.9,
        )
        ax.add_patch(rect)
        ax.text(
            x,
            y,
            text,
            ha="center",
            va="center",
            fontsize=fontsize,
            wrap=True,
            multialignment="center",
        )

    def arrow(ax, x1, y1, x2, y2):
        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops=dict(arrowstyle="-|>", color="gray", lw=1.5),
        )

    # Goal
    box(ax, 5, 8.3, 7, 0.8, "Goal: rule out large positive Collatz cycles", "#ddeeff", 10)

    # Two branches
    box(
        ax,
        2.5,
        6.8,
        4.2,
        0.85,
        "Finite check (computational)\nno cycles with $x < 2^{71}$",
        "#e0ffe0",
        9.5,
    )
    box(
        ax,
        7.5,
        6.8,
        4.2,
        0.85,
        "Analytic/combinatorial bound\nlarge $n$ ruled out by theory",
        "#ffe8cc",
        9.5,
    )

    arrow(ax, 5, 7.9, 2.5, 7.25)
    arrow(ax, 5, 7.9, 7.5, 7.25)

    # AB minimax feeds analytic branch
    box(
        ax,
        7.5,
        5.5,
        4.2,
        0.85,
        "AB Minimax Theorem\nmax floor $\\Rightarrow$ bound on $x$ in each row",
        "#ffd9b3",
        9.5,
    )
    arrow(ax, 7.5, 6.35, 7.5, 5.95)

    # Supply gap
    box(
        ax,
        7.5,
        4.15,
        4.2,
        0.85,
        "Integer Supply Constraint (Step 3)\nactual cycle-relevant $x$ must realize\n"
        "an integer near-return → lower floor",
        "#ffe0e0",
        9.0,
    )
    arrow(ax, 7.5, 5.05, 7.5, 4.6)

    # Closure-cocycle mechanism
    box(
        ax,
        7.5,
        2.7,
        4.2,
        0.9,
        "Closure-Cocycle Mechanism\n$e_j < B$ (low entry) requires large $|K_j|$\n"
        "but AB-like floor prevents $e_j < B$\n→ Entry Barrier Theorem",
        "#f0e0ff",
        9.0,
    )
    arrow(ax, 7.5, 3.7, 7.5, 3.15)

    # Current status
    box(
        ax,
        7.5,
        1.4,
        4.2,
        0.85,
        "Status: entry barrier holds empirically\n(zero low-entry roots in AB + H2 + swap-16)\n"
        "Proof: carry cancellation under AB-floor\nconstraint — open",
        "#f5f5f5",
        8.5,
    )
    arrow(ax, 7.5, 2.25, 7.5, 1.85)

    # Left branch: also feeds into completion
    box(
        ax,
        2.5,
        3.5,
        4.0,
        0.85,
        "Combined bound: $M_{AB}(n) \\cdot F_{sup}(n) < 2^{71}$\nfor all rows with large $n$",
        "#e8ffe8",
        9.5,
    )
    arrow(ax, 7.5, 1.0, 5.2, 3.5)
    arrow(ax, 2.5, 6.35, 2.5, 3.95)

    box(ax, 5, 2.0, 6.5, 0.75, "Conclusion: large positive cycles impossible", "#ccddff", 10)
    arrow(ax, 5, 3.1, 5, 2.38)

    fig.suptitle(
        "Figure 6: Proof roadmap — where Step 3 fits in the cycle-bounding strategy",
        fontsize=13,
        fontweight="bold",
        y=1.01,
    )
    fig.savefig(OUT / "fig6_proof_roadmap.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig6_proof_roadmap.png")


# ── main ─────────────────────────────────────────────────────────────────────


def main() -> None:
    print(f"Output directory: {OUT}\n")
    fig1_parity_word_and_near_return()
    fig2_ab_floor_and_symbolic_bound()
    fig3_supply_gap()
    fig4_two_orbits()
    fig5_ej_cj_separation()
    fig6_proof_roadmap()
    print(f"\nAll figures written to {OUT}/")


if __name__ == "__main__":
    main()
