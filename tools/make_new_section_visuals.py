#!/usr/bin/env python3
"""Generate figures for the new sections (§11–§17) of the cycle-bound explainer.

Run with:
    uv run python tools/make_new_section_visuals.py
"""

from __future__ import annotations

import sys
from fractions import Fraction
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

OUT = Path(__file__).parent.parent / "docs" / "explanations" / "integer_admissibility_explainer"
OUT.mkdir(parents=True, exist_ok=True)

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
GOLD = "#e6a817"
TEAL = "#1a9e8f"


# ── helpers ───────────────────────────────────────────────────────────────────


def all_words(n: int, u: int) -> list[tuple[int, ...]]:
    words = []
    for pos in combinations(range(n), u):
        w = [0] * n
        for p in pos:
            w[p] = 1
        words.append(tuple(w))
    return words


def rational_profile(word: tuple[int, ...]) -> list[Fraction]:
    """All cyclic fixed-point coordinates as exact Fractions."""
    D = cycle_denominator(word)
    return [Fraction(cyclic_numerator(rot), D) for rot in cyclic_rotations(word)]


def cylinder_residue(word: tuple[int, ...]) -> int:
    """Compute the least nonneg parity-cylinder residue mod 2^n."""
    x = 0
    r = 0
    for k, b in enumerate(word):
        if x % 2 != b:
            r |= 1 << k
            x += 1 << k
        x = x >> 1 if b == 0 else (3 * x + 1) >> 1
    return r


def shadow_orbit(word: tuple[int, ...], R: int) -> list[int]:
    """Integer shadow q_0=R, q_1=C_{w_0}(R), ..., q_{n-1}."""
    q, x = [R], R
    for b in word[:-1]:
        x = x >> 1 if b == 0 else (3 * x + 1) >> 1
        q.append(x)
    return q


def A_products(word: tuple[int, ...]) -> list[Fraction]:
    """A_t = prod_{m<t} a_{w_m}, returned as Fractions for t=0..n-1."""
    A = [Fraction(1)]
    for b in word[:-1]:
        A.append(A[-1] * (Fraction(1, 2) if b == 0 else Fraction(3, 2)))
    return A


def centered_defect(word: tuple[int, ...], ab_word: tuple[int, ...]) -> float:
    """G_A^-(w) = (1/m_A) * max_t (h_A(t) - h_w(t))_+"""
    D = cycle_denominator(word)
    if D <= 0:
        return float("nan")
    profile_w = [float(cyclic_numerator(r)) / D for r in cyclic_rotations(word)]
    m_w = min(profile_w)
    h_w = [x - m_w for x in profile_w]

    D_A = cycle_denominator(ab_word)
    profile_A = [float(cyclic_numerator(r)) / D_A for r in cyclic_rotations(ab_word)]
    m_A = min(profile_A)
    h_A = [x - m_A for x in profile_A]
    if len(h_A) != len(h_w):
        return float("nan")
    return max((ha - hw for ha, hw in zip(h_A, h_w)), default=0.0) / m_A


# ── Figure S11: Formal Lemma Chain Flowchart (§11) ────────────────────────────


def fig_s11_lemma_chain() -> None:
    fig, ax = plt.subplots(figsize=(13, 10))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 10)
    ax.axis("off")

    STATUS_EXACT = "#d4edda"       # green
    STATUS_ASYMP = "#d1ecf1"       # blue-ish
    STATUS_NEAR  = "#fff3cd"       # gold
    STATUS_OPEN  = "#f8d7da"       # red
    STATUS_DEFN  = "#e2e3e5"       # gray

    def box(cx, cy, w, h, text, color, fs=9.0, bold=False):
        rect = mpatches.FancyBboxPatch(
            (cx - w / 2, cy - h / 2), w, h,
            boxstyle="round,pad=0.12",
            facecolor=color, edgecolor="#555", linewidth=1.1, alpha=0.95, zorder=2,
        )
        ax.add_patch(rect)
        ax.text(cx, cy, text, ha="center", va="center", fontsize=fs,
                multialignment="center", zorder=3,
                fontweight="bold" if bold else "normal")

    def arr(x1, y1, x2, y2, label="", color="#555"):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.4), zorder=4)
        if label:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            ax.text(mx + 0.08, my, label, fontsize=8, color=color, zorder=5)

    # ── Legend ────────────────────────────────────────────────────────────────
    leg_items = [
        (STATUS_EXACT, "Exact / proved"),
        (STATUS_ASYMP, "Asymptotically closed"),
        (STATUS_NEAR,  "Near-closed (proof candidate)"),
        (STATUS_OPEN,  "Open (hard debt)"),
        (STATUS_DEFN,  "Definition"),
    ]
    for i, (col, lab) in enumerate(leg_items):
        bx = 0.45 + i * 2.5
        rect = mpatches.FancyBboxPatch((bx, 9.45), 0.25, 0.3,
            boxstyle="round,pad=0.05", facecolor=col, edgecolor="#555", lw=0.8, zorder=2)
        ax.add_patch(rect)
        ax.text(bx + 0.32, 9.59, lab, fontsize=8, va="center")

    # ── Row y positions ───────────────────────────────────────────────────────
    Y = dict(
        top=9.0, l1a=8.2, l1b=7.3, l2=6.3, l3=5.3, l4=4.35, l5_fence=3.4,
        split=2.55, l6=1.7, l7=0.8,
    )

    # Top: assumption
    box(6.5, Y["top"], 9.5, 0.65,
        "Assume: large positive integer cycle in row (n, u) with D = 2ⁿ – 3ᵘ > 0",
        STATUS_OPEN, fs=10, bold=True)

    # L1A / L1B
    box(3.0, Y["l1a"], 4.8, 0.75,
        "L1A  (Definition)\nCentered AB stability cell\nD_AB(f, C_AB)",
        STATUS_DEFN, fs=8.5)
    box(9.8, Y["l1a"], 5.5, 0.75,
        "L1B  [OPEN — Debt A]\nCycle word lies in D_AB:\nm(w) ≥ f·m_A  and  G_A⁻(w) ≤ C_AB/n",
        STATUS_OPEN, fs=8.5)

    # L2A / L2B
    box(3.0, Y["l2"], 4.8, 0.82,
        "L2A  (Exact)\nR < 2^B  ⟺  ℓ_t = 0 for t ≥ B\n(triangular address equivalence)",
        STATUS_EXACT, fs=8.5)
    box(9.8, Y["l2"], 5.5, 0.82,
        "L2B  (Asymptotically closed)\nAB minimax + cap → low-entry root:\nR_j < 2^B at some cyclic root j",
        STATUS_ASYMP, fs=8.5)

    # L3
    box(6.5, Y["l3"], 9.8, 0.72,
        "L3  (Exact)   Long zero-address suffix pins the entrance quotient:  q_B = r₂(s)  (one-bit lifting)",
        STATUS_EXACT, fs=8.8)

    # L4A / L4B
    box(3.0, Y["l4"], 4.8, 0.75,
        "L4A  (Exact)\nSuffix affine identity\nX_{B+t} – q_{B+t} = P_t·(X_B – q_B)",
        STATUS_EXACT, fs=8.5)
    box(9.8, Y["l4"], 5.5, 0.75,
        "L4B  (Exact)\nWhole-cycle shadow identity\nX_t = q_t + A_t·E   for all t",
        STATUS_EXACT, fs=8.5)

    # L5 fence / cycle-lift
    box(3.0, Y["l5_fence"], 4.8, 0.72,
        "Cycle-lift corollary\nE = 2ⁿ·k  (k ≥ 0)\nLow entry → k = 0 → E = 0",
        STATUS_EXACT, fs=8.5)
    box(9.8, Y["l5_fence"], 5.5, 0.75,
        "L5 pullback fence  (Exact)\nE ≥ Θ_all(f, C_AB/n)\n= max_t [(fence_t – q_t) / A_t]",
        STATUS_EXACT, fs=8.5)

    # L5-main / L5B
    box(3.0, Y["split"], 4.8, 0.72,
        "L5-main  [OPEN — Debt B]\nProve Θ_all(f, C_AB/n) > 0\nin lift-zero, low-entry branch",
        STATUS_OPEN, fs=8.5)
    box(9.8, Y["split"], 5.5, 0.72,
        "L5B  (Near-closed)\nUpper-contact branch (Step 4)\nHigh-endpoint ✓ · Low-endpoint ~✓",
        STATUS_NEAR, fs=8.5)

    # L6
    box(6.5, Y["l6"], 9.8, 0.68,
        "L6  (Exact)   Witness → centered damage:   G_A⁻(w) ≥ η   when any coord violates fence by η",
        STATUS_EXACT, fs=8.8)

    # L7
    box(6.5, Y["l7"], 9.8, 0.65,
        "L7  contradiction:  G_A⁻(w) ≥ δ* > C_AB/n  contradicts cycle membership in D_AB",
        "#c8e6c9", fs=9.0, bold=True)

    # ── Arrows ────────────────────────────────────────────────────────────────
    arr(6.5, Y["top"] - 0.32, 3.0, Y["l1a"] + 0.37)
    arr(6.5, Y["top"] - 0.32, 9.8, Y["l1a"] + 0.37)

    arr(9.8, Y["l1a"] - 0.37, 9.8, Y["l2"] + 0.41)   # L1B → L2B
    arr(3.0, Y["l1a"] - 0.37, 3.0, Y["l2"] + 0.41)   # L1A → L2A

    arr(6.5, Y["l2"] - 0.41, 6.5, Y["l3"] + 0.36)    # L2 → L3

    arr(6.5, Y["l3"] - 0.36, 3.0, Y["l4"] + 0.37)    # L3 → L4A
    arr(6.5, Y["l3"] - 0.36, 9.8, Y["l4"] + 0.37)    # L3 → L4B

    arr(3.0, Y["l4"] - 0.37, 3.0, Y["l5_fence"] + 0.36)   # L4A → cycle-lift
    arr(9.8, Y["l4"] - 0.37, 9.8, Y["l5_fence"] + 0.37)   # L4B → L5

    arr(3.0, Y["l5_fence"] - 0.36, 3.0, Y["split"] + 0.36)   # cycle-lift → L5-main
    arr(9.8, Y["l5_fence"] - 0.37, 9.8, Y["split"] + 0.36)   # L5 → L5B

    arr(3.0, Y["split"] - 0.36, 5.0, Y["l6"] + 0.34)    # L5-main → L6
    arr(9.8, Y["split"] - 0.36, 8.0, Y["l6"] + 0.34)    # L5B → L6

    arr(6.5, Y["l6"] - 0.34, 6.5, Y["l7"] + 0.32)    # L6 → L7

    fig.suptitle(
        "Figure S11: The formal lemma chain — status and structure of the proof",
        fontsize=12, fontweight="bold", y=1.0,
    )
    fig.savefig(OUT / "fig_s11_lemma_chain.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig_s11_lemma_chain.png")


# ── Figure 12: Whole-cycle shadow identity (§12) ──────────────────────────────


def fig12_whole_cycle_shadow() -> None:
    # Use row (13,8) D=1631, AB word
    n, u = 13, 8
    w = uniform_ab_parity_vector(n, u)
    D = cycle_denominator(w)
    M = 2**n

    # Rational profile
    rots = list(cyclic_rotations(w))
    Xf = [Fraction(cyclic_numerator(r), D) for r in rots]
    X = [float(x) for x in Xf]
    m_A = min(X)

    # Cylinder residue (of the first rooted word = w itself)
    R = cylinder_residue(w)
    q = shadow_orbit(w, R)
    A = [float(a) for a in A_products(w)]

    # E = X_0 - R  (exact)
    E_f = Xf[0] - R
    E = float(E_f)

    # Verify: X_t ≈ q_t + A_t * E
    X_reconstructed = [q[t] + A[t] * E for t in range(n)]

    # Suffix starts at B = 5
    B = 5
    # Suffix multiplier P_t for t = 0..n-B  (length = n-B+1)
    suffix_bits = w[B:]   # length n-B = 8
    L_suf = len(suffix_bits)
    S_t = np.cumsum([0] + list(suffix_bits))   # length L_suf+1
    P_t = 3**S_t / 2**np.arange(L_suf + 1)    # same length

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
    t_arr = np.arange(n)

    # --- Left: suffix view (old story from §7) ---
    ax = axes[0]
    t_suf = np.arange(L_suf + 1)   # 0..L_suf inclusive

    # normalize everything to units of m_A
    X_norm = np.array(X) / m_A
    q_norm = np.array(q) / m_A
    X_suf_n = np.array([X[min(B + t, n - 1)] for t in t_suf]) / m_A
    q_suf_n = np.array([q[min(B + t, n - 1)] for t in t_suf]) / m_A
    # gap = P_t * (X_B - q_B) / m_A
    delta_B = (X[B] - q[B]) / m_A
    gap_suf = P_t * delta_B

    ax.plot(t_suf + B, X_suf_n, "o-", color=BLUE, lw=2, ms=7,
            label=r"$X_{B+t}$ (rational profile)")
    ax.plot(t_suf + B, q_suf_n, "s--", color=GREEN, lw=2, ms=6,
            label=r"$q_{B+t}$ (integer shadow)")
    ax.fill_between(t_suf + B, q_suf_n, X_suf_n, alpha=0.18, color=BLUE,
                    label=r"$P_t \cdot (X_B - q_B)$  suffix gap")
    ax.axvline(B, color=GRAY, lw=1.5, linestyle=":", alpha=0.8)
    ax.text(B + 0.15, ax.get_ylim()[0] if ax.get_ylim() != (0,1) else 0.1,
            f"$B={B}$", color=GRAY, fontsize=9)
    ax.set_xlabel("Step $t$", fontsize=11)
    ax.set_ylabel("Coordinate / $m_A$", fontsize=11)
    ax.set_title(
        "Suffix view (§7)\n"
        r"$X_{B+t} - q_{B+t} = P_t \cdot (X_B - q_B)$",
        fontsize=10,
    )
    ax.legend(fontsize=8, bbox_to_anchor=(0.5, -0.15), loc="upper center",
              borderaxespad=0, ncol=2)
    ax.set_xticks(range(n))

    # --- Right: whole-cycle view (§11) ---
    ax = axes[1]
    A_norm = np.array(A)
    gap_full = A_norm * E / m_A   # A_t * E / m_A

    ax.plot(t_arr, X_norm, "o-", color=BLUE, lw=2, ms=7,
            label=r"$X_t = \rho_t / D$ (rational profile)")
    ax.plot(t_arr, q_norm, "s--", color=GREEN, lw=2, ms=6,
            label=r"$q_t$ (integer shadow from $R$)")
    ax.fill_between(t_arr, q_norm, X_norm, alpha=0.18, color=BLUE,
                    label=r"$A_t \cdot E$  (single-constant gap)")

    # annotate a few gap values
    for t in [0, 4, 8, 12]:
        ax.annotate(
            "", xy=(t, q_norm[t]), xytext=(t, X_norm[t]),
            arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=1.3),
        )
    ax.text(1.0, (q_norm[1] + X_norm[1]) / 2, r"$A_t \cdot E$",
            color=ORANGE, fontsize=9, ha="left")

    ax.set_xlabel("Step $t$  (all n = 13 steps)", fontsize=11)
    ax.set_ylabel("Coordinate / $m_A$", fontsize=11)
    ax.set_title(
        "Whole-cycle view (§11 — Lemma 4B)\n"
        r"$X_t = q_t + A_t \cdot E$   for all $t$  (same $E$ everywhere)",
        fontsize=10,
    )
    ax.legend(fontsize=8, bbox_to_anchor=(0.5, -0.15), loc="upper center",
              borderaxespad=0, ncol=2)
    ax.set_xticks(range(n))

    # Note box — placed top-right to keep origin clear
    ax.text(0.98, 0.97,
        f"Row $(13,8)$, $D={D}$\n$E = X_0 - R = {float(E_f):.1f}$\n$R = {R}$",
        transform=ax.transAxes, fontsize=9, va="top", ha="right",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#f0f4ff", edgecolor="#aabbee", alpha=0.9))

    fig.suptitle(
        "Figure 12: Whole-cycle shadow identity — E is a single constant at every step",
        fontsize=12, fontweight="bold", y=1.01,
    )
    plt.tight_layout()
    fig.savefig(OUT / "fig12_whole_cycle_shadow.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved fig12_whole_cycle_shadow.png  (D={D}, E={float(E_f):.2f}, R={R})")


# ── Figure 13: Lift-zero branch (§12) ────────────────────────────────────────


def fig13_lift_zero() -> None:
    """Show E = 2^n * k structure for all words in two rows.

    Left panel: scatter of R vs X_0 for all words in row (13,8), colored
    by lift index k.  Diagonal lines y = x + k*2^n are shown.  Low-entry
    words (R < 2^B) cluster on the k=0 diagonal.

    Right panel: bar chart of k distribution, split between low-entry
    (R < 2^B) and non-low-entry words.
    """
    n, u = 13, 8
    B = 6   # entry cap
    M = 2**n

    all_w = [ww for ww in all_words(n, u) if cycle_denominator(ww) > 0]

    R_vals, X0_vals, k_vals = [], [], []
    for ww in all_w:
        R = cylinder_residue(ww)
        D_w = cycle_denominator(ww)
        X0 = float(cyclic_numerator(ww)) / D_w
        if X0 > 0:
            k = int(round((X0 - R) / M))
            R_vals.append(R)
            X0_vals.append(X0)
            k_vals.append(k)

    R_vals = np.array(R_vals)
    X0_vals = np.array(X0_vals)
    k_vals = np.array(k_vals)

    low_mask = R_vals < 2**B

    # Color by k value
    k_unique = sorted(set(k_vals))
    palette = [BLUE, GREEN, ORANGE, PURPLE, RED, TEAL, GOLD]
    k_color = {k: palette[i % len(palette)] for i, k in enumerate(k_unique)}

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # --- Left: R vs X_0 scatter, colored by k ---
    ax = axes[0]

    for kk in sorted(set(k_vals)):
        mask = k_vals == kk
        label = f"$k = {kk}$  ($E = {kk} \\cdot 2^n$)"
        ax.scatter(R_vals[mask], X0_vals[mask],
                   color=k_color[kk], alpha=0.55, s=15, zorder=3,
                   label=label)

    # Diagonal reference lines y = x + k*M
    x_lin = np.linspace(0, M, 300)
    for kk in sorted(set(k_vals)):
        ax.plot(x_lin, x_lin + kk * M, "--", color=k_color[kk],
                lw=1.2, alpha=0.5)

    # Mark the entry cap
    ax.axvline(2**B, color=RED, lw=2, linestyle=":", alpha=0.9,
               label=f"Entry cap $R < 2^{{B}} = {2**B}$")
    ax.text(2**B + M * 0.01, X0_vals.max() * 0.95,
            f"$2^B = {2**B}$", color=RED, fontsize=9)

    # Highlight low-entry region
    ax.fill_betweenx([0, X0_vals.max() * 1.05], 0, 2**B,
                     alpha=0.06, color=RED)
    ax.text(2**(B-1), X0_vals.max() * 0.5, "low-entry\nregion",
            ha="center", fontsize=8.5, color=RED, alpha=0.7, style="italic")

    ax.set_xlabel(r"Cylinder residue $R$", fontsize=11)
    ax.set_ylabel(r"Fixed-point coordinate $X_0 = \rho(w)/D$", fontsize=11)
    ax.set_title(
        f"$R$ vs $X_0$ for all {len(R_vals)} valid words\n"
        f"Row $(n={n}, u={u})$,  $2^n = {M}$,  cap $B={B}$",
        fontsize=10,
    )
    ax.legend(fontsize=8, bbox_to_anchor=(0.5, -0.18), loc="upper center",
              borderaxespad=0, ncol=3)
    ax.set_xlim(-M * 0.02, M * 1.02)

    # --- Right: k distribution for low vs non-low-entry words ---
    ax = axes[1]

    k_lo_counts = {kk: int(np.sum((k_vals == kk) & low_mask)) for kk in k_unique}
    k_hi_counts = {kk: int(np.sum((k_vals == kk) & ~low_mask)) for kk in k_unique}

    x_ticks = np.arange(len(k_unique))
    width = 0.38
    bars_lo = ax.bar(x_ticks - width / 2,
                     [k_lo_counts[kk] for kk in k_unique],
                     width=width, color=RED, alpha=0.75,
                     label=f"Low-entry ($R < 2^{{{B}}}$)")
    bars_hi = ax.bar(x_ticks + width / 2,
                     [k_hi_counts[kk] for kk in k_unique],
                     width=width, color=BLUE, alpha=0.75,
                     label=f"Non-low-entry ($R \\geq 2^{{{B}}}$)")

    ax.set_xticks(x_ticks)
    ax.set_xticklabels([f"$k={kk}$\n$E={kk}\\cdot 2^n$" for kk in k_unique], fontsize=9)
    ax.set_ylabel("Number of words", fontsize=11)
    ax.set_title(
        "Lift index $k$ distribution\n"
        "Low-entry words are confined to $k=0$ (lift-zero)",
        fontsize=10,
    )
    ax.legend(fontsize=9, bbox_to_anchor=(0.5, -0.15), loc="upper center",
              borderaxespad=0, ncol=2)

    # Annotate the key point
    lo_k0 = k_lo_counts.get(0, 0)
    lo_total = sum(k_lo_counts.values())
    if lo_total > 0:
        ax.text(x_ticks[k_unique.index(0)] - width / 2, lo_k0 + 0.5,
                f"all {lo_k0} low-entry\nwords: k=0",
                ha="center", fontsize=8.5, color=RED, fontweight="bold")

    fig.suptitle(
        r"Figure 13: Low-entry words lie on the $k=0$ diagonal — the lift-zero branch",
        fontsize=12, fontweight="bold", y=1.01,
    )
    plt.tight_layout()
    fig.savefig(OUT / "fig13_lift_zero.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    n_lo = int(low_mask.sum())
    print(f"Saved fig13_lift_zero.png  (row ({n},{u}), {n_lo} low-entry words, k unique={k_unique})")


# ── Figure 14: Pullback threshold Θ_all (§14) ─────────────────────────────────


def fig14_pullback_threshold() -> None:
    # Use row (13,8) D=1631, AB word
    n, u = 13, 8
    w_ab = uniform_ab_parity_vector(n, u)
    D = cycle_denominator(w_ab)

    rots_ab = list(cyclic_rotations(w_ab))
    X_ab = [float(cyclic_numerator(r)) / D for r in rots_ab]
    m_A = min(X_ab)
    h_A = [x - m_A for x in X_ab]

    # Find a low-entry word in row (13,8): enumerate and pick one with R < 2^5
    B_cap = 5
    all_w = [ww for ww in all_words(n, u) if cycle_denominator(ww) > 0]
    low_words = []
    for ww in all_w:
        R_ww = cylinder_residue(ww)
        if R_ww < 2**B_cap:
            low_words.append((ww, R_ww))
    if not low_words:
        B_cap = 8
        for ww in all_w:
            R_ww = cylinder_residue(ww)
            if R_ww < 2**B_cap:
                low_words.append((ww, R_ww))

    # Pick the first low-entry word
    w_le, R_le = low_words[0]
    q_le = shadow_orbit(w_le, R_le)
    A_le = [float(a) for a in A_products(w_le)]

    # D for the low-entry word may differ — use the same row so same D
    D_le = cycle_denominator(w_le)
    X_le = [float(cyclic_numerator(r)) / D_le for r in cyclic_rotations(w_le)]
    m_le = min(X_le)

    # Normalize by m_A (AB floor)
    f_gate = 0.15
    eps = 8.0 / n   # C_AB/n ~ 0.6 for n=13

    # AB lower fence: f*m_A + h_A(t) - eps*m_A
    fence = [f_gate * m_A + h_A[t] - eps * m_A for t in range(n)]

    # E=0 means X_t = q_t, so "predicted" X from shadow is just q_t
    # pullback threshold at each t: (fence[t] - q_t[t]) / A_t
    t_arr = np.arange(n)
    fence_arr = np.array(fence)
    q_arr = np.array(q_le, dtype=float)
    A_arr = np.array(A_le)

    pullback_per_t = (fence_arr - q_arr) / A_arr

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

    # --- Left: fence vs shadow ---
    ax = axes[0]

    # Normalize by m_A
    fence_n = fence_arr / m_A
    q_n = q_arr / m_A
    X_le_n = np.array(X_le) / m_A
    X_ab_n = np.array(X_ab) / m_A

    ax.plot(t_arr, X_ab_n, "-", color=GRAY, lw=1.5, alpha=0.6, label="AB profile $X_A(t)/m_A$")
    ax.plot(t_arr, fence_n, "--", color=BLUE, lw=2.2,
            label=rf"AB lower fence: $f + h_A(t)/m_A - \varepsilon$  ($f={f_gate}$, $\varepsilon={eps:.2f}$)")
    ax.plot(t_arr, q_n, "s-", color=GREEN, lw=2, ms=7,
            label=r"Integer shadow $q_t/m_A$  (E=0 hypothesis)")
    ax.plot(t_arr, X_le_n, "^:", color=ORANGE, lw=1.5, ms=5, alpha=0.7,
            label=r"True cycle profile $X_t(w)/m_A$")

    # shade where q is below fence
    below = q_n < fence_n
    ax.fill_between(t_arr, q_n, fence_n, where=below, alpha=0.22, color=RED,
                    label=r"$q_t < $ fence  →  $E > 0$ forced")

    # mark Θ_all
    idx_max = int(np.argmax(pullback_per_t))
    ax.annotate(
        f"$\\Theta_{{\\mathrm{{all}}}}$ here\n$t={idx_max}$",
        xy=(idx_max, fence_n[idx_max]),
        xytext=(idx_max + 1.5, fence_n[idx_max] + 1.2),
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.3),
        fontsize=9, color=RED,
    )

    ax.set_xlabel("Step $t$", fontsize=11)
    ax.set_ylabel("Coordinate / $m_A$", fontsize=11)
    ax.set_title(
        "AB lower fence vs integer shadow ($E=0$)\n"
        f"Row $(13,8)$, cap $B={B_cap}$, $R={R_le}$",
        fontsize=10,
    )
    ax.legend(fontsize=8, bbox_to_anchor=(0.5, -0.15), loc="upper center",
              borderaxespad=0, ncol=2)
    ax.set_xticks(range(n))

    # --- Right: pullback threshold per step ---
    ax = axes[1]
    colors_pb = [RED if v > 0 else GREEN for v in pullback_per_t]
    ax.bar(t_arr, pullback_per_t / m_A, color=colors_pb, alpha=0.8, width=0.7)
    ax.axhline(0, color="black", lw=1)

    max_val = float(np.max(pullback_per_t)) / m_A
    ax.axhline(max_val, color=RED, lw=2, linestyle="--",
               label=rf"$\Theta_{{\mathrm{{all}}}} / m_A = {max_val:.3f}$")

    ax.set_xlabel("Step $t$", fontsize=11)
    ax.set_ylabel(r"$(fence_t - q_t) / (A_t \cdot m_A)$", fontsize=10)
    ax.set_title(
        r"Pullback threshold per step: $(fence_t - q_t)/A_t$" + "\n"
        r"Red bars force $E > 0$;  $\Theta_{\mathrm{all}} = \max_t$",
        fontsize=10,
    )
    ax.set_xticks(range(n))
    ax.legend(fontsize=9, bbox_to_anchor=(0.5, -0.15), loc="upper center",
              borderaxespad=0)

    txt2 = (
        "CONTRADICTION in lift-zero branch:\n"
        r"  $E = 0$  (cycle-lift + low entry)" + "\n"
        r"  $E \geq \Theta_\mathrm{all} > 0$  (fence)" + "\n\n"
        "Open debt: prove $\\Theta_{\\mathrm{all}} > 0$\n"
        "for ALL large rows, not just this one."
    )
    ax.text(0.98, 0.97, txt2, transform=ax.transAxes,
            fontsize=9, va="top", ha="right",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#fff3cd",
                      edgecolor=GOLD, alpha=0.95))

    fig.suptitle(
        r"Figure 14: The pullback threshold $\Theta_{\mathrm{all}}$ — shadow forced below the AB fence",
        fontsize=12, fontweight="bold", y=1.01,
    )
    plt.tight_layout()
    fig.savefig(OUT / "fig14_pullback_threshold.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved fig14_pullback_threshold.png  (low-entry word R={R_le})")


# ── Figure 15: L1B four branches in (floor ratio, nG_A^-) space (§15) ─────────


def fig15_l1b_branches() -> None:
    n, u = 13, 8
    w_ab = uniform_ab_parity_vector(n, u)
    D_A = cycle_denominator(w_ab)
    X_ab = [float(cyclic_numerator(r)) / D_A for r in cyclic_rotations(w_ab)]
    m_A = min(X_ab)
    h_A = [x - m_A for x in X_ab]

    all_w = [ww for ww in all_words(n, u) if cycle_denominator(ww) > 0]

    floor_ratios = []
    defects = []
    for ww in all_w:
        D_w = cycle_denominator(ww)
        X_w = [float(cyclic_numerator(r)) / D_w for r in cyclic_rotations(ww)]
        m_w = min(X_w)
        h_w = [x - m_w for x in X_w]
        fr = m_w / m_A
        if len(h_w) == len(h_A):
            raw_defect = max((ha - hw for ha, hw in zip(h_A, h_w)), default=0.0)
            gdef = raw_defect / m_A
        else:
            gdef = 0.0
        floor_ratios.append(fr)
        defects.append(n * gdef)

    floor_ratios = np.array(floor_ratios)
    defects = np.array(defects)

    # Branch boundaries
    f_thresh = 0.15
    C_thresh = 5.0   # nG_A^- <= C_AB (for small n, use a modest value)

    fig, ax = plt.subplots(figsize=(9, 5.5))

    # Color by branch
    branch_colors = []
    for fr, d in zip(floor_ratios, defects):
        if fr < f_thresh:
            branch_colors.append(ORANGE)
        elif d <= C_thresh:
            branch_colors.append(GREEN)
        else:
            branch_colors.append(PURPLE)

    ax.scatter(floor_ratios, defects, c=branch_colors, alpha=0.55, s=18, zorder=3)

    # Mark AB word
    ab_fr = 1.0
    ab_def = 0.0
    ax.scatter([ab_fr], [ab_def], color=BLUE, s=200, zorder=5, marker="*",
               label="AB word")
    ax.text(ab_fr - 0.04, ab_def + 0.5, "AB", color=BLUE, fontsize=10, fontweight="bold")

    # Branch region boundaries
    ax.axvline(f_thresh, color=ORANGE, lw=2, linestyle="--", alpha=0.8)
    ax.axhline(C_thresh, color=GREEN, lw=2, linestyle="--", alpha=0.8)

    ax.text(f_thresh / 2, defects.max() * 0.92, "LOW FLOOR\nbranch",
            ha="center", fontsize=9.5, color=ORANGE,
            bbox=dict(facecolor="#fff3e0", alpha=0.8, edgecolor="none"))
    ax.text((f_thresh + 1.05) / 2, C_thresh / 2, "STABLE\nbranch\n(L5 closes this)",
            ha="center", fontsize=9.5, color=GREEN,
            bbox=dict(facecolor="#e8f5e9", alpha=0.8, edgecolor="none"))
    ax.text((f_thresh + 1.05) / 2, defects.max() * 0.65, "UNSTABLE\nbranch\n(large defect)",
            ha="center", fontsize=9.5, color=PURPLE,
            bbox=dict(facecolor="#f3e5f5", alpha=0.8, edgecolor="none"))

    # Legend patches
    handles = [
        mpatches.Patch(color=ORANGE, alpha=0.7, label=f"Low floor ($m(w)/m_A < {f_thresh}$)"),
        mpatches.Patch(color=GREEN,  alpha=0.7, label=f"Stable cell ($nG_A^- \\leq {C_thresh}$)"),
        mpatches.Patch(color=PURPLE, alpha=0.7, label=f"Unstable ($nG_A^- > {C_thresh}$)"),
        mpatches.Patch(color=BLUE,   alpha=0.9, label="AB word"),
    ]
    ax.legend(handles=handles, fontsize=8.5, bbox_to_anchor=(0.5, -0.14),
              loc="upper center", borderaxespad=0, ncol=2)
    ax.set_xlabel(r"Floor ratio $m(w)/m_A$", fontsize=11)
    ax.set_ylabel(r"Normalized centered defect $n \cdot G_A^-(w)$", fontsize=11)
    ax.set_title(
        f"All {len(all_w)} valid words in row $(13,8)$, partitioned into L1B branches\n"
        "Branch decision tree shown in the Mermaid chart below this figure",
        fontsize=10,
    )
    ax.set_xlim(-0.05, 1.15)

    fig.suptitle(
        "Figure 15: L1B branch decomposition in $(m(w)/m_A,\\; nG_A^-)$ space",
        fontsize=12, fontweight="bold", y=1.01,
    )
    plt.tight_layout()
    fig.savefig(OUT / "fig15_l1b_branches.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved fig15_l1b_branches.png  ({len(all_w)} words in row (13,8))")


# ── Figure 16: Shifted hull / suffix band (§16) ───────────────────────────────


def fig16_shifted_hull() -> None:
    # Synthetic but numerically grounded illustration
    # Use a short suffix of length L=12 with Beatty-balanced bits
    # to show the band, AB fence, and shifted margin
    rng = np.random.default_rng(77)

    n, u = 13, 8
    w_ab = uniform_ab_parity_vector(n, u)
    D_A = cycle_denominator(w_ab)
    X_ab = [float(cyclic_numerator(r)) / D_A for r in cyclic_rotations(w_ab)]
    m_A = min(X_ab)
    h_A = np.array([x - m_A for x in X_ab])

    B = 4
    # Use the suffix bits from the AB word
    suffix = w_ab[B:]
    L = len(suffix)

    # Compute suffix multipliers P_t = 3^{S_t}/2^t
    S = np.cumsum([0] + list(suffix))
    P = 3.0**S / 2.0**np.arange(L + 1)

    # Affine: X_{B+t} = P_t * X_B + H_t
    # H_t from composition — compute via recurrence
    H = np.zeros(L + 1)
    for t, b in enumerate(suffix):
        if b == 0:
            H[t + 1] = H[t] / 2
        else:
            H[t + 1] = (3 * H[t] + 1) / 2

    # admissible band
    f_gate = 0.15
    M_gate = 0.85

    # For a given X_B, the suffix trajectory is P[t]*X_B + H[t]
    # normalize by m_A
    P_n = P / m_A
    H_n = H / m_A

    # Admissible range of X_B/m_A: [L_f, Omega_M]
    # min_t (P_n[t]*x + H_n[t]) = f_gate  -> x = (f_gate - min H_n/P_n) but approximate:
    # we sweep X_B values
    x_range = np.linspace(0.1, 3.0, 500)
    suffix_mins = np.array([np.min(P_n * x + H_n) for x in x_range])
    suffix_maxs = np.array([np.max(P_n * x + H_n) for x in x_range])

    # Find admissible band entrance
    in_band = (suffix_mins >= f_gate) & (suffix_mins <= M_gate)
    if np.any(in_band):
        x_lo = x_range[np.argmax(in_band)]
        x_hi_idx = len(in_band) - 1 - np.argmax(in_band[::-1])
        x_hi = x_range[x_hi_idx]
    else:
        x_lo, x_hi = 0.5, 1.2

    # Pick two example X_B values: one inside the admissible band
    x_B_inside = (x_lo + x_hi) / 2
    x_B_high = x_hi * 1.05  # upper contact

    t_suf = np.arange(L + 1)

    fig, ax = plt.subplots(figsize=(9, 5.5))

    # AB lower fence on the suffix: f + h_A(B+t)/m_A
    ab_fence_suf = np.array([f_gate + h_A[min(B + t, n - 1)] / m_A for t in range(L + 1)])

    traj_inside = P_n * x_B_inside + H_n
    traj_upper  = P_n * x_B_high + H_n

    ax.fill_between(t_suf, f_gate, M_gate, alpha=0.10, color=GREEN,
                    label=f"Admissible band $[f, M] = [{f_gate}, {M_gate}]$")
    ax.axhline(f_gate, color=GREEN, lw=1.5, linestyle="--", alpha=0.8)
    ax.axhline(M_gate, color=TEAL, lw=1.5, linestyle="--", alpha=0.8)
    ax.text(-0.4, f_gate, f"$f={f_gate}$", color=GREEN, fontsize=9, va="center")
    ax.text(-0.4, M_gate, f"$M={M_gate}$", color=TEAL, fontsize=9, va="center")

    ax.plot(t_suf, ab_fence_suf, "-", color=BLUE, lw=2.2,
            label=r"AB lower fence: $f + h_A(B+t)/m_A$")
    ax.plot(t_suf, traj_inside, "o-", color=ORANGE, lw=2, ms=6,
            label=f"Inside band ($X_B/m_A = {x_B_inside:.2f}$)")
    ax.plot(t_suf, traj_upper, "s--", color=RED, lw=1.8, ms=6,
            label=f"Upper-contact ($X_B/m_A = {x_B_high:.2f}$)")

    # Mark upper contact point for the upper trajectory
    i_star = int(np.argmax(traj_upper))
    ax.plot(i_star, traj_upper[i_star], "D", color=RED, ms=12, zorder=5,
            label=f"Contact point $i_* = {i_star}$")
    ax.annotate(
        f"$i_* = {i_star}$\n"
        f"$h_A(i_*)/m_A = {ab_fence_suf[i_star]-f_gate:.2f}$",
        xy=(i_star, traj_upper[i_star]),
        xytext=(i_star + 1.2, traj_upper[i_star] + 0.15),
        fontsize=8.5, color=RED,
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.0),
    )

    # Shifted margin: gap below AB fence at worst point for inside traj
    mu_t = ab_fence_suf - traj_inside
    worst_t = int(np.argmax(mu_t))
    mu_val = mu_t[worst_t]
    if mu_val > 0:
        ax.annotate(
            "", xy=(worst_t, traj_inside[worst_t]),
            xytext=(worst_t, ab_fence_suf[worst_t]),
            arrowprops=dict(arrowstyle="<->", color=PURPLE, lw=1.5),
        )
        ax.text(worst_t + 0.2, (traj_inside[worst_t] + ab_fence_suf[worst_t]) / 2,
                rf"$\mu_s = {mu_val:.2f}$", color=PURPLE, fontsize=9)

    ax.set_xlabel(f"Suffix step $t$  (suffix from $B={B}$)", fontsize=11)
    ax.set_ylabel("Coordinate / $m_A$", fontsize=11)
    ax.set_title(
        "Suffix band and shifted margin — row $(13,8)$, suffix from $B=4$\n"
        "Endpoint split logic shown in the Mermaid chart below the figure",
        fontsize=10,
    )
    ax.legend(fontsize=8.5, bbox_to_anchor=(1.01, 1), loc="upper left", borderaxespad=0)

    fig.suptitle(
        "Figure 16: Step 4 — suffix band and shifted margin (Lemma 5B)",
        fontsize=12, fontweight="bold", y=1.01,
    )
    plt.tight_layout()
    fig.savefig(OUT / "fig16_shifted_hull.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig16_shifted_hull.png")


# ── Figure 17: Proof status overview (§17) ───────────────────────────────────


def fig17_proof_status() -> None:
    fig, ax = plt.subplots(figsize=(13, 7))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 7)
    ax.axis("off")

    STATUS = {
        "exact":  ("#f0f0f0", "#111111", "Exact / proved"),
        "asymp":  ("#d4d4d4", "#222222", "Asymptotically closed"),
        "near":   ("#b0b0b0", "#111111", "Near-closed (proof candidate)"),
        "open":   ("#808080", "#ffffff", "Open (hard debt)"),
        "formal": ("#f0f0f0", "#111111", "Formal once L5/L5B close"),
    }

    rows = [
        # (lemma, status, informal counterpart, section)
        ("L1A — Stability cell (definition)",    "exact",  "Definition of D_AB(f, C_AB)",               "§11"),
        ("L1B — Cycle-to-cell import",           "open",   "Debt A: cycle word lies in D_AB",            "§15"),
        ("L2A — Zero-tail ↔ low-entry",          "exact",  "R < 2^B ↔ ℓ_t = 0 for t ≥ B",              "§6"),
        ("L2B — Low-entry supply",               "asymp",  "AB minimax + cap → R_j < 2^B",              "§5"),
        ("L3  — Suffix pins q_B",                "exact",  "q_B = r₂(s)  (one-bit lifting)",            "§6"),
        ("L4A — Affine suffix identity",         "exact",  "X_{B+t} – q_{B+t} = P_t·(X_B – q_B)",      "§7"),
        ("L4B — Whole-cycle shadow identity",    "exact",  "X_t = q_t + A_t·E  for all t",              "§12"),
        ("L5  — Pullback fence",                 "exact",  "E ≥ Θ_all(f, ε)  (exact inequality)",       "§14"),
        ("L5-main — Θ_all > 0",                 "open",   "Debt B: prove Θ_all > 0 asymptotically",    "§14"),
        ("L5B — Shifted-hull branch (Step 4)",  "near",   "Upper-contact: high-endpoint ✓, low ~✓",    "§16"),
        ("L6  — Witness → centered damage",     "exact",  "G_A⁻(w) ≥ η when coord violates fence",     "§9"),
        ("L7  — Contradiction to stability",    "formal", "δ* > C_AB/n contradicts cycle in D_AB",     "§11"),
    ]

    # Column headers
    col_x = [0.25, 4.0, 8.5, 12.3]
    ax.text(col_x[0], 6.75, "Lemma", fontsize=10, fontweight="bold")
    ax.text(col_x[1], 6.75, "Informal content / result",  fontsize=10, fontweight="bold")
    ax.text(col_x[2], 6.75, "Status",  fontsize=10, fontweight="bold")
    ax.text(col_x[3], 6.75, "§",  fontsize=10, fontweight="bold")
    ax.axhline(6.6, color=GRAY, lw=0.8)

    row_h = 6.45 / len(rows)
    for i, (lemma, status, content, sec) in enumerate(rows):
        y = 6.45 - i * row_h
        sc, tc, sl = STATUS[status]
        # status pill
        pill = mpatches.FancyBboxPatch(
            (col_x[2] - 0.1, y - row_h * 0.38), 3.6, row_h * 0.76,
            boxstyle="round,pad=0.08", facecolor=sc, edgecolor=tc,
            lw=0.9, alpha=0.95, zorder=2,
        )
        ax.add_patch(pill)
        ax.text(col_x[2] + 1.7, y, sl, ha="center", va="center",
                fontsize=8.5, color=tc, zorder=3)

        ax.text(col_x[0], y, lemma, va="center", fontsize=9.0)
        ax.text(col_x[1], y, content, va="center", fontsize=8.5, color="#333")
        ax.text(col_x[3], y, sec, va="center", fontsize=9.0, color=BLUE)

        # separator
        if i < len(rows) - 1:
            ax.axhline(y - row_h * 0.5, color="#ddd", lw=0.5)

    # Legend
    legend_y = 0.22
    for i, (key, (sc, tc, sl)) in enumerate(STATUS.items()):
        if key == "formal":
            continue
        lx = 0.4 + i * 3.2
        pill2 = mpatches.FancyBboxPatch(
            (lx, legend_y - 0.16), 2.9, 0.32,
            boxstyle="round,pad=0.06", facecolor=sc, edgecolor=tc, lw=0.8, zorder=2,
        )
        ax.add_patch(pill2)
        ax.text(lx + 1.45, legend_y, sl, ha="center", va="center", fontsize=8.5, color=tc, zorder=3)

    fig.suptitle(
        "Figure 17: Proof status — what is settled, near-closed, and still open",
        fontsize=12, fontweight="bold", y=1.01,
    )
    fig.savefig(OUT / "fig17_proof_status.png", dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig17_proof_status.png")


# ── main ─────────────────────────────────────────────────────────────────────


def main() -> None:
    print(f"Output directory: {OUT}\n")
    # fig_s11 is now a Mermaid diagram in the explainer — skip PNG generation
    fig12_whole_cycle_shadow()
    fig13_lift_zero()
    fig14_pullback_threshold()
    fig15_l1b_branches()
    fig16_shifted_hull()
    fig17_proof_status()
    print(f"\nAll figures written to {OUT}/")


if __name__ == "__main__":
    main()
