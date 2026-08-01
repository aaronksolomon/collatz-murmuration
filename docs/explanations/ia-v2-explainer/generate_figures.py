#!/usr/bin/env python3
"""
IA V2 Explainer — active figure generator (revised 2026-07-28).

The default target set contains every figure used by the explainer plus the
two RT mechanism figures prepared for the V2 revision.  Older PNG assets are
left in place for provenance; this script never removes generated files.

Usage:
  python generate_figures.py
  python generate_figures.py fig04
  python generate_figures.py fig08 fig_rt_two_boundary
"""

import subprocess
import sys
from math import floor, log, sqrt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

# ── Output directory ──────────────────────────────────────────────────────────
OUTDIR = Path(__file__).parent / "figures"
OUTDIR.mkdir(exist_ok=True)

# ── Dark theme constants ──────────────────────────────────────────────────────
BG = "#070707"
AX = "white"
GRID = "#2a2a2a"
BLUE = "#7ec8e3"
GREEN = "#98c379"
RED = "#e06c75"
GOLD = "#e5c07b"
PURP = "#c678dd"
TEAL = "#56b6c2"
ORNG = "#d19a66"
# Neutral annotation text must remain legible when the 150 dpi source is
# reduced to the explainer's reading width.
GREY = "#a7b0c0"
DPI = 150


# ── Theme helpers ─────────────────────────────────────────────────────────────


def _dark(fig, ax):
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    for sp in ax.spines.values():
        sp.set_color(AX)
    ax.tick_params(colors=AX, which="both", labelsize=9)
    ax.xaxis.label.set_color(AX)
    ax.yaxis.label.set_color(AX)


def fig_ax(w=8, h=5):
    f, a = plt.subplots(figsize=(w, h), facecolor=BG)
    _dark(f, a)
    return f, a


def fig_axes(r, c, w=12, h=5, squeeze=True, **kw):
    f, axs = plt.subplots(r, c, figsize=(w, h), facecolor=BG, squeeze=squeeze, **kw)
    for a in axs.flat if hasattr(axs, "flat") else [axs]:
        _dark(f, a)
    return f, axs


def blank(fig, ax):
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.axis("off")


def save(fig, name):
    p = OUTDIR / f"{name}.png"
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor=BG)
    plt.close(fig)
    print(f"  saved {p.name}")


def fig_mechanical_bridge():
    """Generate the Bokeh bridge-reference figure through its companion tool."""
    script = Path(__file__).parents[3] / "tools" / "generate_ia_v2_mechanical_bridge.py"
    subprocess.run([sys.executable, script], check=True)


# ── Diagram drawing helpers ───────────────────────────────────────────────────


def draw_box(ax, cx, cy, w, h, label, sublabel="", ec=BLUE, fs=9, lw=1.3, dashed=False):
    ls = (0, (4, 2)) if dashed else "solid"
    r = FancyBboxPatch(
        (cx - w / 2, cy - h / 2),
        w,
        h,
        boxstyle="round,pad=0.05",
        linewidth=lw,
        edgecolor=ec,
        facecolor=BG,
        linestyle=ls,
    )
    ax.add_patch(r)
    dy = 0.17 * h if sublabel else 0
    ax.text(
        cx, cy + dy, label, ha="center", va="center", color=ec, fontsize=fs, fontweight="bold", multialignment="center"
    )
    if sublabel:
        ax.text(
            cx,
            cy - 0.20 * h,
            sublabel,
            ha="center",
            va="center",
            color=GREY,
            fontsize=max(fs - 1, 7.5),
            style="italic",
            multialignment="center",
        )


def draw_arr(ax, x0, y0, x1, y1, c=AX, lw=1.1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=11))


def draw_equiv(ax, x0, y0, x1, y1, c=AX, lw=1.1):
    """Draw a bidirectional connector for equivalent coordinate views."""
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<->", color=c, lw=lw, mutation_scale=10))


# ── Mathematical helpers ──────────────────────────────────────────────────────


def mech_inc(n, u):
    z = n - u
    return [floor((t + 1) * z / u) - floor(t * z / u) for t in range(u)]


def res_perm(n, u):
    z = n - u
    rt = [t * z % u for t in range(u)]
    pi_ = [0] * u
    for t in range(u):
        pi_[rt[t]] = t
    return rt, pi_


def bdata(n, u, L):
    """Return H, M, d, Q (list by power 0..u-1), K for bridge L[0..u-1]."""
    rt, pi_ = res_perm(n, u)
    H = [L[pi_[r]] for r in range(u)]
    M = max(H)
    d = [2 ** (M - h) for h in H]
    Q = [0] * u
    Q[0] = 2 * d[0] - d[u - 1]
    for r in range(1, u):
        Q[u - r] = d[r] - d[r - 1]
    K = sum(1 for q in Q if q != 0)
    return H, M, d, Q, K


def q_temporal(Q, rt):
    return [Q[r] for r in rt]


# ── Row data ─────────────────────────────────────────────────────────────────

N8, U8, Z8, D8, GAM8 = 8, 5, 3, 13, 6  # (8,5,3): γ=6, 6^5≡2, 6^8≡3 (mod 13)
L_ex = (0, 0, 1, 0, 1)  # Example 3.6 bridge, t=0..4

N5, U5, Z5, D5 = 5, 3, 2, 5  # (5,3)
N6, U6, Z6, D6 = 6, 2, 4, 55  # (6,2): d=2, D0=5, S2=11


# ─────────────────────────────────────────────────────────────────────────────
# fig01 — Arc overview
# ─────────────────────────────────────────────────────────────────────────────


def fig01():
    fig, ax = plt.subplots(figsize=(15, 8.6), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 9)

    ax.text(
        7.5,
        8.62,
        "IA V2 — one obstruction, two realization programs",
        ha="center",
        color=AX,
        fontsize=13,
        fontweight="bold",
    )

    # V1 supplies several coordinate constructions, not a sequence of
    # independent obstructions.
    ax.text(
        1.9, 7.88, "V1 context and representative programs", ha="center", color=GREY, fontsize=10, fontweight="bold"
    )
    v1_panel = FancyBboxPatch(
        (0.45, 2.08), 2.9, 5.35, boxstyle="round,pad=0.10", linewidth=1.2, edgecolor=GREY, facecolor=BG
    )
    ax.add_patch(v1_panel)
    v1_items = [
        "AB mechanical necklace",
        "carry / corridor",
        "triangular addresses",
        "shadow decomposition",
        "selector phase",
    ]
    for y, txt in zip(np.linspace(6.65, 2.85, len(v1_items)), v1_items):
        ax.scatter(0.82, y, marker="D", s=28, color=GREY, zorder=4)
        ax.text(1.08, y, txt, ha="left", va="center", color=AX, fontsize=9.5)
    ax.text(
        1.9, 2.40, "distinct representatives and diagnostics", ha="center", color=GREY, fontsize=8.5, style="italic"
    )

    # The shared determinant-D obstruction.
    draw_arr(ax, 3.42, 4.72, 4.20, 4.72, c=GOLD, lw=1.5)
    ax.text(
        3.18,
        5.16,
        "selected\nclass-level handoff",
        ha="right",
        va="center",
        color=GOLD,
        fontsize=7.1,
        style="italic",
        multialignment="center",
    )
    draw_box(
        ax,
        5.45,
        4.72,
        2.45,
        1.15,
        r"$\mathfrak{o}(w)$",
        r"one class in $\mathrm{coker}\,A_w\cong\mathbb{Z}/D\mathbb{Z}$",
        ec=GOLD,
        fs=12,
        lw=2.0,
    )
    ax.text(5.45, 7.88, "Resonant Extension", ha="center", color=GOLD, fontsize=10, fontweight="bold")

    # Six coordinate realizations are peers.  Lines are deliberately
    # undirected: this is not a serial dependency graph.
    coordinates = [
        (4.35, 6.75, "cokernel", r"$[\mathbf{w}]$"),
        (6.55, 6.75, "carry", r"$-2^n[\kappa]$"),
        (4.35, 2.70, "odd phase", r"$[\mathbf{1}]_{\mathcal{B}_\gamma}$"),
        (6.55, 2.70, "bridge gauge", r"$[2^{-L}]$"),
        (3.90, 5.73, "monodromy", r"$[\rho(w)]_D$"),
        (7.00, 5.73, "Laurent", r"$\mathcal{P}_L(\gamma)$"),
    ]
    for cx, cy, label, formula in coordinates:
        draw_box(ax, cx, cy, 1.95, 0.72, label, formula, ec=GOLD, fs=8.5, lw=1.0)
        # Connect the nearest side of the coordinate tile to the hub.
        vx, vy = 5.45 - cx, 4.72 - cy
        norm = max(np.hypot(vx, vy), 1e-9)
        sx = cx + 0.62 * vx / norm
        sy = cy + 0.34 * vy / norm
        ex = 5.45 - 1.12 * vx / norm
        ey = 4.72 - 0.52 * vy / norm
        ax.plot([sx, ex], [sy, ey], color=GOLD, lw=0.9, alpha=0.85)
    ax.text(5.45, 1.92, "six equivalent integral realizations", ha="center", color=GOLD, fontsize=8.8, style="italic")

    # Two downstream programs use the same class in different algebras.
    ax.text(11.35, 7.88, "V2 realization programs", ha="center", color=AX, fontsize=10, fontweight="bold")
    draw_arr(ax, 6.72, 4.94, 8.25, 6.28, c=GREEN, lw=1.5)
    draw_arr(ax, 6.72, 4.48, 8.25, 2.92, c=PURP, lw=1.5)

    p2 = FancyBboxPatch(
        (8.35, 4.85), 5.95, 2.20, boxstyle="round,pad=0.11", linewidth=1.5, edgecolor=GREEN, facecolor=BG
    )
    ax.add_patch(p2)
    ax.text(
        11.32,
        6.68,
        "Part II — coprime boundary realization",
        ha="center",
        color=GREEN,
        fontsize=10.5,
        fontweight="bold",
    )
    ax.text(8.78, 6.12, r"$Q_L^\partial$", color=GREEN, fontsize=12, fontweight="bold", ha="left")
    ax.text(
        10.13,
        6.12,
        r"$\mathfrak{r} B_Q=Q_L^\partial$"
        "\n"
        r"$\mathfrak{r} B_V=\mathcal{V}_L$",
        color=AX,
        fontsize=9.5,
        ha="left",
        va="center",
    )
    ax.text(13.82, 6.12, "support / gaps\npositive orbit recovery", color=GREY, fontsize=9, ha="right", va="center")
    ax.text(
        11.32,
        5.30,
        "boundary geometry, integral quotients, low-rank exclusions",
        ha="center",
        color=GREY,
        fontsize=8.8,
        style="italic",
    )

    p3 = FancyBboxPatch(
        (8.35, 1.25), 5.95, 2.35, boxstyle="round,pad=0.11", linewidth=1.5, edgecolor=PURP, facecolor=BG
    )
    ax.add_patch(p3)
    ax.text(
        11.32, 3.20, "Part III — all-row resonant transfer", ha="center", color=PURP, fontsize=10.5, fontweight="bold"
    )
    ax.text(8.78, 2.58, r"$\mathcal{K}_d$", color=PURP, fontsize=12, fontweight="bold", ha="left")
    ax.text(
        10.05,
        2.58,
        r"$hW_{\mathrm{in}}=\mathsf{U}S-\mathsf{V}$"
        "\n"
        r"$(\mathsf{U}S-\mathsf{V})W_{\mathrm{out}}=D$",
        color=AX,
        fontsize=9.2,
        ha="left",
        va="center",
    )
    ax.text(13.82, 2.58, "twisted sheets\ntwo boundaries", color=GREY, fontsize=9, ha="right", va="center")
    ax.text(
        11.32,
        1.72,
        "formal transfer → legal lifted-cylinder rigidity problem",
        ha="center",
        color=GREY,
        fontsize=8.8,
        style="italic",
    )

    ax.text(
        7.5,
        0.38,
        "The branches share the obstruction class; neither panel asserts "
        "a serial implication among the six RE coordinates.",
        ha="center",
        color=GREY,
        fontsize=9.2,
    )

    save(fig, "fig01_arc_overview")


# ─────────────────────────────────────────────────────────────────────────────
# fig02 — Cokernel matrix for (5,3) mechanical word  w=(1,1,0,1,0)
# ─────────────────────────────────────────────────────────────────────────────


def fig02():  # noqa: C901 - matrix annotations are clearer kept in one figure recipe
    w = [1, 1, 0, 1, 0]  # mechanical word for (5,3)
    n = 5
    # A_w: row j has -3^{w_j} at col j and +2 at col (j+1)%n
    A = [[0] * n for _ in range(n)]
    for j in range(n):
        A[j][j] = -(3 if w[j] else 1)
        A[j][(j + 1) % n] = 2

    fig, ax = fig_ax(9.5, 5.8)
    ax.axis("off")
    ax.set_xlim(-0.5, 9.5)
    ax.set_ylim(-0.8, 5.8)

    ax.set_title(
        r"Cyclic branch operator $A_w$ for row $(5,3)$,"
        r"  mechanical word $w=(1,1,0,1,0)$",
        color=AX,
        fontsize=10,
        pad=8,
    )

    cw, ch = 0.85, 0.72
    x0, y0 = 0.6, 0.5

    col_labels = [r"$v_0$", r"$v_1$", r"$v_2$", r"$v_3$", r"$v_4$"]
    row_labels = [r"$j=0$", r"$j=1$", r"$j=2$", r"$j=3$", r"$j=4$"]

    for j in range(n):
        for k in range(n):
            val = A[j][k]
            cx = x0 + k * cw + cw / 2
            cy = y0 + (n - 1 - j) * ch + ch / 2
            if j == k:
                col = RED if w[j] else TEAL
            elif val == 2:
                col = GREEN
            else:
                col = None
            if val != 0:
                rect = FancyBboxPatch(
                    (cx - cw / 2 + 0.04, cy - ch / 2 + 0.04),
                    cw - 0.08,
                    ch - 0.08,
                    boxstyle="round,pad=0.03",
                    lw=0.9,
                    edgecolor=col,
                    facecolor=BG,
                )
                ax.add_patch(rect)
                ax.text(cx, cy, str(val), ha="center", va="center", color=col, fontsize=11.5, fontweight="bold")
            else:
                ax.text(cx, cy, "0", ha="center", va="center", color=GREY, fontsize=10.5, alpha=0.35)

    for k, lbl in enumerate(col_labels):
        ax.text(x0 + k * cw + cw / 2, y0 + n * ch + 0.08, lbl, ha="center", va="bottom", color=AX, fontsize=10.5)
    for j, lbl in enumerate(row_labels):
        cy = y0 + (n - 1 - j) * ch + ch / 2
        ax.text(x0 - 0.15, cy, lbl, ha="right", va="center", color=AX, fontsize=10)

    # Source vector  w = (1,1,0,1,0)
    bx = x0 + n * cw + 0.7
    ax.text(bx, y0 + n * ch + 0.08, r"$\mathbf{w}$", ha="center", va="bottom", color=GOLD, fontsize=10.5)
    for j in range(n):
        cy = y0 + (n - 1 - j) * ch + ch / 2
        ax.text(bx, cy, str(w[j]), ha="center", va="center", color=GOLD, fontsize=11.5, fontweight="bold")
    ax.add_patch(
        FancyBboxPatch(
            (bx - 0.28, y0 - 0.02), 0.56, n * ch + 0.04, boxstyle="round,pad=0.03", lw=1.1, edgecolor=GOLD, facecolor=BG
        )
    )

    # Bottom annotations
    ax.text(
        x0 + n * cw / 2,
        -0.12,
        r"$\det A_w = (-1)^{n-1}(2^n-3^u)=D=5$,  "
        r"$\mathrm{SNF}=\mathrm{diag}(1,1,1,1,5)$,  "
        r"$\mathrm{coker}\,A_w\cong\mathbb{Z}/5\mathbb{Z}$",
        ha="center",
        color=AX,
        fontsize=9.5,
    )
    ax.text(
        x0 + n * cw / 2,
        -0.42,
        r"Class $\mathfrak{o}(w)=[\mathbf{w}]$ is nonzero: "
        r"$\rho(w)=23$,  $23\,\mathrm{mod}\,5=3\neq0$",
        ha="center",
        color=GREY,
        fontsize=9,
    )

    # Color legend (compact, upper left of right panel)
    for xleg, lbl, col in [(6.2, r"$-3$: odd", RED), (7.1, r"$-1$: even", TEAL), (8.0, r"$+2$: shift", GREEN)]:
        ax.add_patch(
            FancyBboxPatch(
                (xleg - 0.42, 5.18), 0.84, 0.40, boxstyle="round,pad=0.03", lw=0.8, edgecolor=col, facecolor=BG
            )
        )
        ax.text(xleg, 5.38, lbl, ha="center", va="center", color=col, fontsize=8)

    # ── Coset strip: the 5 cosets of coker A_w ──────────────────────
    cx_c, bw_c, bh_c = 7.5, 3.2, 0.52
    ax.text(
        cx_c,
        4.70,
        r"$\mathrm{coker}\,A_w \cong \mathbb{Z}/5\mathbb{Z}$",
        ha="center",
        color=AX,
        fontsize=9.5,
        fontweight="bold",
    )
    ax.text(cx_c, 4.37, r"five cosets  —  $[0]$ = admissible", ha="center", color=GREY, fontsize=8.5, style="italic")

    coset_ys = [3.80, 3.10, 2.40, 1.70, 1.00]
    coset_lbls = [r"$[0]$", r"$[1]$", r"$[2]$", r"$[3]$", r"$[4]$"]
    coset_cols = [GREEN, GREY, GREY, RED, GREY]
    coset_notes = [
        r"$\equiv0\;\Rightarrow$ admissible",
        r"$\equiv1$",
        r"$\equiv2$",
        r"$\equiv3$  $\leftarrow[\mathbf{w}]$",
        r"$\equiv4$",
    ]
    for k, (cy, lbl, col, note) in enumerate(zip(coset_ys, coset_lbls, coset_cols, coset_notes)):
        lw_c = 2.0 if k == 3 else (1.5 if k == 0 else 0.8)
        ax.add_patch(
            FancyBboxPatch(
                (cx_c - bw_c / 2, cy - bh_c / 2),
                bw_c,
                bh_c,
                boxstyle="round,pad=0.04",
                lw=lw_c,
                edgecolor=col,
                facecolor=BG,
            )
        )
        ax.text(cx_c - 1.2, cy, lbl, ha="center", va="center", color=col, fontsize=12, fontweight="bold")
        ax.text(cx_c - 0.55, cy, note, ha="left", va="center", color=col, fontsize=8.5)

    # Thin vertical separator between matrix and coset strip
    ax.plot([6.0, 6.0], [0.3, 4.55], color=GRID, lw=0.9, alpha=0.55)
    # Map the whole source vector—not one row—to its cokernel coordinate.
    ax.annotate(
        "",
        xy=(cx_c - bw_c / 2 - 0.08, 1.70),
        xytext=(bx + 0.32, y0 + n * ch / 2),
        arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.4, mutation_scale=11),
    )
    ax.text(5.94, 2.08, r"$\bar\lambda_w$", ha="right", va="bottom", color=RED, fontsize=8.5)

    save(fig, "fig02_cokernel_matrix")


# ─────────────────────────────────────────────────────────────────────────────
# fig03 — Integral monodromy splitting as an arithmetic residue action
# ─────────────────────────────────────────────────────────────────────────────


def fig03():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 6.2), facecolor=BG)
    for ax in (ax1, ax2):
        blank(fig, ax)
        ax.set_xlim(-10.5, 16.5)
        ax.set_ylim(-1.35, 3.35)

    def residue_line(ax, rho, x_values, title, split_x=None):
        values = [rho - 5 * x for x in x_values]
        ax.axhline(0, color=GREY, lw=1.1, zorder=1)
        ax.scatter(
            values, [0] * len(values), marker="D", s=92, facecolors=BG, edgecolors=BLUE, linewidths=1.7, zorder=3
        )
        for x, value in zip(x_values, values):
            ax.plot([value, value], [-0.10, 0.10], color=BLUE, lw=1.2, zorder=2)
            ax.text(value, 0.30, rf"$x={x}$", ha="center", color=GREY, fontsize=8.5)
            ax.text(value, -0.34, rf"${value}$", ha="center", color=AX, fontsize=9.5, fontweight="bold")
        ax.scatter([0], [0], marker="|", s=280, color=AX, linewidths=2.0, zorder=4)
        ax.text(0, -0.76, "zero off-diagonal", ha="center", color=AX, fontsize=8.5)
        if split_x is None:
            ax.scatter([rho % 5], [0], marker="X", s=150, color=RED, linewidths=2.3, zorder=5)
            ax.text(
                0.50,
                1.20,
                rf"$\rho-5x\equiv {rho % 5}\;(\mathrm{{mod}}\;5)$"
                "\nzero is never reached",
                ha="left",
                va="center",
                color=RED,
                fontsize=10,
                fontweight="bold",
            )
        else:
            ax.scatter([0], [0], marker="*", s=330, color=GREEN, edgecolors=AX, linewidths=0.8, zorder=6)
            ax.text(
                0.45,
                1.20,
                rf"$x=\rho/D={split_x}\in\mathbb{{Z}}$"
                "\noff-diagonal vanishes",
                ha="left",
                va="center",
                color=GREEN,
                fontsize=10,
                fontweight="bold",
            )
        ax.text(3.0, 2.72, title, ha="center", color=AX, fontsize=10.5, fontweight="bold")
        ax.text(3.0, 2.22, rf"$D=5,\ \rho={rho}$", ha="center", color=GOLD, fontsize=10.5)

    residue_line(
        ax1,
        rho=23,
        x_values=[2, 3, 4, 5, 6],
        title=r"Non-split integral extension: $D\nmid\rho$",
    )
    residue_line(
        ax2,
        rho=25,
        x_values=[3, 4, 5, 6, 7],
        title=r"Split integral extension: $D\mid\rho$",
        split_x=5,
    )

    for ax, verdict, col in [
        (ax1, r"$[\rho]=[3]\ne0$ in $\mathbb{Z}/5\mathbb{Z}$", RED),
        (ax2, r"$[\rho]=[0]$ in $\mathbb{Z}/5\mathbb{Z}$", GREEN),
    ]:
        ax.text(3.0, -1.12, verdict, ha="center", color=col, fontsize=10.2, fontweight="bold")

    fig.suptitle(
        r"RE-R2 — allowed integral shears move the extension coordinate by "
        r"$\rho\mapsto\rho-Dx$"
        "\n"
        r"$\operatorname{diag}(M_\rho)=(3^u,2^n),\qquad "
        r"\operatorname{offdiag}(U_x^{-1}M_\rho U_x)=\rho-Dx,\qquad "
        r"x\in\mathbb{Z}$",
        color=AX,
        fontsize=11,
        y=1.02,
    )
    fig.text(
        0.5,
        0.015,
        r"Rational diagonalization is weaker: splitting over the original "
        r"lattice occurs exactly when $D\mid\rho(w)$.",
        ha="center",
        color=GREY,
        fontsize=9.5,
    )
    plt.tight_layout(rect=(0.02, 0.06, 0.98, 0.90), w_pad=2.2)

    save(fig, "fig03_monodromy_splitting")


# ─────────────────────────────────────────────────────────────────────────────
# fig04 — Knight orbit: powers of γ=6 mod 13  for (8,5,3)
# ─────────────────────────────────────────────────────────────────────────────


def fig04():
    D, gam, n, u = D8, GAM8, N8, U8
    order = 12  # φ(13)=12, gam=6 is a primitive root

    pows = [(gam**k) % D for k in range(order)]

    fig, ax = fig_ax(8, 8)
    ax.axis("off")
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-2.0, 1.9)
    ax.set_aspect("equal")

    R = 1.2
    angles = [np.pi / 2 - 2 * np.pi * k / order for k in range(order)]
    xs = [R * np.cos(a) for a in angles]
    ys = [R * np.sin(a) for a in angles]

    # Faint ring
    theta = np.linspace(0, 2 * np.pi, 300)
    ax.plot(R * np.cos(theta), R * np.sin(theta), color=GREY, lw=0.5, alpha=0.5)

    for k in range(order):
        x, y = xs[k], ys[k]
        special = k in (u, n)  # k==5 → value 2;  k==8 → value 3
        nc = BLUE if k == u else (ORNG if k == n else GREY)
        sz = 300 if special else (180 if k == 0 else 100)
        ax.scatter(x, y, s=sz, color=nc, zorder=4, alpha=0.9)

        # Value label outside circle
        lr = R + 0.24
        ax.text(
            lr * np.cos(angles[k]),
            lr * np.sin(angles[k]),
            str(pows[k]),
            ha="center",
            va="center",
            color=nc,
            fontsize=10 if special else 8.5,
            fontweight="bold" if special else "normal",
        )

        # Exponent label inside circle
        ir = R - 0.24
        ax.text(
            ir * np.cos(angles[k]),
            ir * np.sin(angles[k]),
            f"$\\gamma^{{{k}}}$",
            ha="center",
            va="center",
            color=GREY,
            fontsize=8,
        )

    # A directed arc makes the multiplicative order visible without relying
    # on the circular placement alone.
    ax.annotate(
        "",
        xy=(xs[1], ys[1]),
        xytext=(xs[0], ys[0]),
        arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.1, mutation_scale=11, connectionstyle="arc3,rad=-0.22"),
    )
    ax.text(0.32, 1.30, r"$\times\gamma$", color=GREY, fontsize=8.5, ha="center")

    # Radial arrows from centre to highlighted nodes
    for k, col, lbl in [(u, BLUE, r"$\gamma^u=\gamma^5\equiv 2$"), (n, ORNG, r"$\gamma^n=\gamma^8\equiv 3$")]:
        x, y = xs[k] * 0.85, ys[k] * 0.85
        ax.annotate(
            "", xy=(x, y), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6, mutation_scale=14)
        )
        mx = xs[k] * 0.45
        my = ys[k] * 0.45
        ha_ = "left" if xs[k] > 0 else "right"
        ax.text(
            mx + (0.06 if xs[k] > 0 else -0.06),
            my + (0.06 if ys[k] > 0 else -0.06),
            lbl,
            ha=ha_,
            va="center",
            color=col,
            fontsize=9.5,
        )

    ax.text(0, 0, r"$\mathbb{Z}/13\mathbb{Z}$", ha="center", va="center", color=AX, fontsize=9.5, alpha=0.4)

    ax.set_title(
        r"Knight unit $\gamma=6$ in $\mathbb{Z}/13\mathbb{Z}$,"
        r"  row $(8,5,3)$,  $D=13$"
        "\n"
        r"Bezout: $5s-8k=1$,  $(s,k)=(5,3)$  "
        r"$\Rightarrow$  $\gamma=2^5\cdot3^{-3}\equiv6\;(\mathrm{mod}\;13)$"
        "\n"
        r"$6^5\equiv2$ (blue),  $6^8\equiv3$ (orange)  — "
        r"$\mathcal{K}_{8,5}\cong\mathbb{Z}/13\mathbb{Z}$  (RE-R4)",
        color=AX,
        fontsize=9,
        pad=8,
    )

    save(fig, "fig04_knight_orbit")


# ─────────────────────────────────────────────────────────────────────────────
# fig05 — Lifted height  h_t = r_t + u*L_t   for (8,5,3) Example 3.6
# ─────────────────────────────────────────────────────────────────────────────


def fig05():
    n, u = N8, U8
    L = L_ex
    rt, _ = res_perm(n, u)  # (0,3,1,4,2)

    h_mech = list(rt)
    h_bridge = [rt[t] + u * L[t] for t in range(u)]
    ts = list(range(u))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.5), facecolor=BG, sharey=False)
    for ax in (ax1, ax2):
        _dark(fig, ax)

    def bar_panel(ax, hs, cols, title, lifted=None):
        bars = ax.bar(ts, hs, color=cols, width=0.55, zorder=3, linewidth=0.8, edgecolor=BG)
        ax.set_xticks(ts)
        ax.set_xticklabels([f"$t={t}$" for t in ts], color=AX, fontsize=9)
        ax.set_ylabel(r"$\mathfrak{h}_t$", color=AX, fontsize=11)
        ax.set_xlabel("odd step $t$", color=AX, fontsize=10)
        ax.set_title(title, color=AX, fontsize=9.5, pad=6)
        ax.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
        for t, (bar, h) in enumerate(zip(bars, hs)):
            is_lifted = bool(lifted and lifted[t])
            if is_lifted:
                bar.set_hatch("//")
                bar.set_edgecolor(GOLD)
                bar.set_linewidth(1.1)
            marker = "D" if is_lifted else "o"
            ax.scatter(
                [t],
                [h],
                s=58 if h else 72,
                marker=marker,
                facecolors=cols[t] if h else BG,
                edgecolors=GOLD if is_lifted else AX,
                linewidths=1.0 if h else 1.5,
                zorder=5,
            )
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.10, str(h), ha="center", va="bottom", color=AX, fontsize=9)

    bar_panel(ax1, h_mech, [GREY] * u, r"Mechanical  ($L=\mathbf{0}$):  $\mathfrak{h}_t = r_t$")
    bar_panel(
        ax2,
        h_bridge,
        [GREEN if L[t] > 0 else BLUE for t in range(u)],
        r"Example 3.6  ($L=(0,0,1,0,1)$):"
        "\n"
        r"$\mathfrak{h}_t = r_t + 5L_t$",
        lifted=[bool(v) for v in L],
    )

    # Annotate the lifted steps
    for t in range(u):
        if L[t] > 0:
            ax2.annotate(
                "",
                xy=(t, h_bridge[t] - 0.12),
                xytext=(t, rt[t] + 0.12),
                arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.3),
            )
            ax2.text(t + 0.32, (h_bridge[t] + rt[t]) / 2, f"+{u * L[t]}", color=GOLD, fontsize=8.5)
            ax2.text(t, h_bridge[t] + 0.43, r"$L_t=1$", ha="center", color=GOLD, fontsize=8.2)

    for t in range(u):
        ax1.text(t, -0.35, f"$r_{t}={rt[t]}$", ha="center", va="top", color=GREY, fontsize=8)

    ymax = max(h_bridge) + 1.2
    ax1.set_ylim(-0.6, ymax)
    ax2.set_ylim(-0.6, ymax)

    fig.suptitle(
        r"Lifted determinant height  $\mathfrak{h}_t=r_t+uL_t$,"
        r"  row $(8,5,3)$,  $r_t=3t\,\mathrm{mod}\,5$  (RE-R3)",
        color=AX,
        fontsize=10.5,
        y=1.01,
    )
    plt.tight_layout()
    save(fig, "fig05_lifted_height")


# ─────────────────────────────────────────────────────────────────────────────
# fig06 — Six equivalent realizations of o(w)
# ─────────────────────────────────────────────────────────────────────────────


def fig06():
    fig, ax = plt.subplots(figsize=(14, 9.2), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9.5)

    hx, hy, hr = 7.0, 4.75, 0.92
    circle = plt.Circle((hx, hy), hr, color=GOLD, fill=False, lw=2)
    ax.add_patch(circle)
    ax.text(hx, hy + 0.14, r"$\mathfrak{o}(w)$", ha="center", va="center", color=GOLD, fontsize=13, fontweight="bold")
    ax.text(hx, hy - 0.22, "obstruction class", ha="center", va="center", color=GOLD, fontsize=8, style="italic")

    faces = [
        (90, "Cokernel class", r"$[\mathbf{w}]\in\mathrm{coker}\,A_w$", "cyclic determinant coordinate", BLUE),
        (30, "Carry class", r"$-2^n[\kappa]\in\mathrm{coker}\,A_w$", "bounded 2-adic carry", TEAL),
        (-30, "Odd-phase class", r"$[\mathbf{1}]\in\mathrm{coker}\,\mathcal{B}_\gamma$", "odd-gap coordinate", GREEN),
        (
            -90,
            "Bridge gauge class",
            r"$[2^{-L}]\in\Lambda_L/\mathcal{G}_a\Lambda_L$",
            "weighted Green coordinate",
            ORNG,
        ),
        (
            -150,
            "Laurent section",
            r"$\mathcal{P}_L(\gamma)\equiv F(L)\cdot3^{1-u}\;(\mathrm{mod}\;D)$",
            "lifted sparse coordinate",
            PURP,
        ),
        (150, "Monodromy Ext class", r"$\rho(w)\,\mathrm{mod}\,D$", "integral splitting coordinate", RED),
    ]

    radius = 3.38
    bw, bh = 3.45, 1.02

    for deg, title, formula, info, col in faces:
        rad = np.radians(deg)
        sx = hx + hr * np.cos(rad)
        sy = hy + hr * np.sin(rad)
        bx = hx + radius * np.cos(rad)
        by = hy + radius * np.sin(rad)
        # End at the inner edge of each tile.  Bidirectional arrowheads encode
        # specified identifications rather than causal implications.
        edge_offset = 0.64 if abs(np.cos(rad)) < 0.45 else 1.55
        ex = bx - edge_offset * np.cos(rad)
        ey = by - (0.48 if abs(np.sin(rad)) > 0.45 else 0.28) * np.sin(rad)
        draw_equiv(ax, sx, sy, ex, ey, c=col, lw=1.15)

        rect = FancyBboxPatch(
            (bx - bw / 2, by - bh / 2), bw, bh, boxstyle="round,pad=0.06", lw=1.2, edgecolor=col, facecolor=BG
        )
        ax.add_patch(rect)
        ax.text(bx, by + 0.25, title, ha="center", va="center", color=col, fontsize=9, fontweight="bold")
        ax.text(bx, by, formula, ha="center", va="center", color=AX, fontsize=8.3)
        ax.text(bx, by - 0.28, info, ha="center", va="center", color=GREY, fontsize=8.0, style="italic")

    ax.text(
        7.0,
        9.24,
        r"RE-R6 — six equivalent integral realizations of "
        r"$\mathfrak{o}(w)$",
        ha="center",
        color=AX,
        fontsize=12,
        fontweight="bold",
    )
    ax.text(
        7.0,
        8.83,
        r"under the specified identifications, all six vanish "
        r"$\Longleftrightarrow D\mid\rho(w)$",
        ha="center",
        color=GREY,
        fontsize=9.5,
    )
    ax.text(
        7.0,
        0.24,
        "Equivalence does not erase geometry: each representative exposes a different structural operation.",
        ha="center",
        color=GREY,
        fontsize=9.2,
        style="italic",
    )

    save(fig, "fig06_five_faces")


# ─────────────────────────────────────────────────────────────────────────────
# fig07 — Boundary polynomial construction  (8,5,3) Example 3.6
# ─────────────────────────────────────────────────────────────────────────────


def fig07():  # noqa: C901 - the three synchronized panels share one data path
    n, u = N8, U8
    H, M, d, Q, K = bdata(n, u, L_ex)
    # H=(0,1,1,0,0), M=1, d=(2,1,1,2,2), Q=[2,0,1,0,-1], K=3
    rs = list(range(u))

    fig, axes = plt.subplots(1, 3, figsize=(14.5, 5.9), facecolor=BG)
    for ax in axes:
        _dark(fig, ax)

    # ── Panel 1: H_r as a step profile; zero levels remain visible ─
    ax1 = axes[0]
    ax1.step(np.arange(-0.5, u + 0.5), [*H, H[-1]], where="post", color=BLUE, lw=2.2, zorder=3)
    ax1.scatter(
        rs, H, s=72, marker="o", facecolors=BG, edgecolors=[GREEN if h else BLUE for h in H], linewidths=1.8, zorder=4
    )
    plateaux = []
    s = 0
    for r in range(1, u):
        if H[r] != H[r - 1]:
            plateaux.append((s, r - 1, H[s]))
            s = r
    plateaux.append((s, u - 1, H[s]))
    for i, (a_, b_, hv) in enumerate(plateaux):
        sc = BLUE if hv == 0 else GREEN
        ax1.axvspan(a_ - 0.45, b_ + 0.45, alpha=0.10, color=sc)
        ax1.text((a_ + b_) / 2, hv + 0.17, f"$P_{i + 1}$", ha="center", color=sc, fontsize=9)
    ax1.set_xticks(rs)
    ax1.set_xticklabels([f"$r={r}$" for r in rs], color=AX, fontsize=9)
    ax1.set_ylabel("height $H_r$", color=AX, fontsize=10)
    ax1.set_title(r"Linear residue profile $H_r=L_{\pi(r)}$", color=AX, fontsize=10)
    ax1.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
    ax1.set_xlim(-0.55, u - 0.45)
    ax1.set_ylim(-0.30, M + 0.88)
    ax1.text(u / 2 - 0.5, M + 0.62, f"$M={M}$,  $K={K}$ plateaux", ha="center", color=GOLD, fontsize=9.5)
    ax1.text(u / 2 - 0.5, -0.22, "endpoints are not identified", ha="center", color=GREY, fontsize=8.5, style="italic")

    # ── Panel 2: d_r with jump annotations ────────────────────────
    ax2 = axes[1]
    ax2.step(np.arange(-0.5, u + 0.5), [*d, d[-1]], where="post", color=GOLD, lw=2.2, zorder=3)
    ax2.scatter(rs, d, color=GOLD, marker="s", s=62, zorder=4, edgecolors=BG, linewidths=0.7)
    ax2.set_xticks(rs)
    ax2.set_xticklabels([f"$r={r}$" for r in rs], color=AX, fontsize=9)
    ax2.set_ylabel(r"$d_r=2^{M-H_r}$", color=AX, fontsize=10)
    ax2.set_title(r"Dyadic profile and signed jumps", color=AX, fontsize=10)
    ax2.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
    for r, dv in enumerate(d):
        ax2.text(r, dv + 0.09, str(dv), ha="center", va="bottom", color=AX, fontsize=10.5)
    ax2.set_xlim(-0.55, u - 0.45)
    ax2.set_ylim(0.20, max(d) + 0.82)

    # Annotate nonzero jumps with their polynomial consequence
    for r in range(1, u):
        delta = d[r] - d[r - 1]
        if delta != 0:
            col_j = GREEN if delta > 0 else RED
            power = u - r
            sign_str = f"+{delta}" if delta > 0 else str(delta)
            mid_x = r - 0.5
            marker = "$+$" if delta > 0 else "$-$"
            ax2.scatter([mid_x], [2.52], marker=marker, s=145, color=col_j, zorder=5)
            ax2.text(
                mid_x,
                2.27,
                rf"${sign_str}X^{{{power}}}$",
                ha="center",
                va="top",
                color=col_j,
                fontsize=9,
                fontweight="bold",
            )
    ax2.text(2.0, 0.34, r"$Q_0=2d_0-d_{u-1}$", ha="center", color=GREY, fontsize=8.5)

    # ── Panel 3: coefficient lollipops, including open zero marks ─
    ax3 = axes[2]
    for r, q in enumerate(Q):
        if q:
            col = GREEN if q > 0 else RED
            marker = "^" if q > 0 else "v"
            ax3.vlines(r, 0, q, color=col, lw=2.2, zorder=2)
            ax3.scatter([r], [q], s=95, marker=marker, color=col, edgecolors=AX, linewidths=0.6, zorder=4)
        else:
            ax3.scatter([r], [0], s=62, marker="o", facecolors=BG, edgecolors=GREY, linewidths=1.5, zorder=4)
            ax3.text(r, 0.16, "0", ha="center", color=GREY, fontsize=8.5)
    ax3.axhline(0, color=AX, lw=0.8, alpha=0.7)
    ax3.set_xticks(rs)
    ax3.set_xticklabels([f"$X^{r}$" for r in rs], color=AX, fontsize=9)
    ax3.set_ylabel("coefficient", color=AX, fontsize=10)
    ax3.set_title(
        r"$Q_L^\partial=2+X^2-X^4$"
        "\n"
        r"$K=3,\quad Q_L^\partial(1)=2=2^M$",
        color=AX,
        fontsize=10,
    )
    ax3.grid(axis="y", color=GRID, lw=0.5, alpha=0.5)
    for r, q in enumerate(Q):
        if q != 0:
            dy_ = 0.10 if q > 0 else -0.10
            va_ = "bottom" if q > 0 else "top"
            sign = f"+{q}" if q > 0 else str(q)
            ax3.text(r, q + dy_, sign, ha="center", va=va_, color=AX, fontsize=10)
    ax3.set_ylim(-1.72, 2.70)
    ax3.text(
        u / 2 - 0.5,
        -1.45,
        r"$Q_L^\partial(\xi)=Q_L^\partial(6)"
        r"\equiv3\;(\mathrm{mod}\;13)$"
        "\n"
        r"$\ne0$: this bridge is not admissible",
        ha="center",
        va="center",
        color=RED,
        fontsize=9.2,
        fontweight="bold",
    )

    fig.suptitle(
        r"Boundary polynomial construction,  row $(8,5,3)$,"
        r"  Example 3.6 bridge $L=(0,0,1,0,1)$",
        color=AX,
        fontsize=11,
        y=0.985,
    )
    plt.tight_layout(rect=(0.01, 0.02, 0.99, 0.94), w_pad=2.0)
    save(fig, "fig07_boundary_polynomial")


# ─────────────────────────────────────────────────────────────────────────────
# fig08 — Synchronized positive-profile and boundary repayment paths
# ─────────────────────────────────────────────────────────────────────────────


def fig08():
    fig, ax = plt.subplots(figsize=(15.8, 7.2), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 15.8)
    ax.set_ylim(0, 7.2)

    ax.text(
        7.75,
        6.86,
        r"Two synchronized quotients in "
        r"$\mathcal{A}=\mathbb{Z}[X]/(X^u-2)$",
        ha="center",
        color=AX,
        fontsize=12,
        fontweight="bold",
    )
    ax.text(
        7.75,
        6.48,
        r"$\mathfrak{r}_{n,u}=2X^z-3,\qquad "
        r"W=\sum_{k=0}^{u-1}3^{u-1-k}(2X^z)^k,\qquad "
        r"\mathfrak{r}_{n,u}W=D$",
        ha="center",
        color=GOLD,
        fontsize=10.2,
    )

    y_top, y_bottom = 4.72, 2.18
    lane_specs = [
        (
            y_top,
            BLUE,
            "positive-profile lane",
            r"$\mathcal{V}_L$",
            r"$B_{\mathcal{V}_L}$",
            "positive + primitive",
            r"$\eta_t=b_{u-1-r_t},\quad v_2(\eta_t)=M-L_t$"
            "\n"
            r"$x_t=\eta_t/2^{M-L_t}$ is positive odd",
            "positive odd orbit",
        ),
        (
            y_bottom,
            GREEN,
            "boundary lane",
            r"$Q_L^\partial$",
            r"$B_{Q_L^\partial}$",
            "least-period full support",
            r"$\#\operatorname{supp}B_{Q_L^\partial}=u$"
            "\n"
            r"zero runs $\Rightarrow$ $3$-adic growth",
            "gap packing",
        ),
    ]

    # One outlined engine emphasizes that both inputs undergo the same
    # integral inverse; separate rails preserve the distinct conclusions.
    engine = FancyBboxPatch(
        (2.92, 1.32),
        7.80,
        4.42,
        boxstyle="round,pad=0.10",
        linewidth=1.1,
        edgecolor=GOLD,
        facecolor=BG,
        linestyle=(0, (5, 3)),
    )
    ax.add_patch(engine)
    ax.text(6.82, 5.98, "shared integral inverse", ha="center", color=GOLD, fontsize=9.3, fontweight="bold")

    for y, col, lane, source, quotient, q_sub, consequence, endpoint in lane_specs:
        ax.text(0.30, y + 0.70, lane, ha="left", color=col, fontsize=9.2, fontweight="bold")
        draw_box(ax, 1.45, y, 2.15, 0.92, source, r"source in $\mathcal{A}$", ec=col, fs=11)
        for cx, label, sub in [
            (4.15, r"$\times W$", "Green numerator"),
            (6.70, r"$[\,\cdot\,]_{X^u=2}$", "twisted reduction"),
            (9.25, r"$\div D$", "integral exactly on admissibility"),
        ]:
            draw_box(ax, cx, y, 1.95, 0.92, label, sub, ec=GOLD, fs=9.8, lw=1.1)
        draw_box(ax, 11.82, y, 2.20, 0.98, quotient, q_sub, ec=col, fs=10.5, lw=1.7)
        draw_box(ax, 14.28, y, 2.60, 1.35, endpoint, consequence, ec=col, fs=9.2, lw=1.4)
        for x0, x1 in [
            (2.55, 3.16),
            (5.14, 5.71),
            (7.69, 8.26),
            (10.24, 10.70),
            (12.94, 12.98),
        ]:
            draw_arr(ax, x0, y, x1, y, c=col, lw=1.35)

    # Boundary formation commutes with the quotient operation.
    draw_arr(ax, 1.45, 4.23, 1.45, 2.69, c=AX, lw=1.35)
    ax.text(1.70, 3.45, r"$\times(X-1)$", ha="left", va="center", color=AX, fontsize=9.3)
    draw_arr(ax, 11.82, 4.20, 11.82, 2.69, c=AX, lw=1.35)
    ax.text(12.08, 3.45, r"$B_Q=(X-1)B_V$", ha="left", va="center", color=AX, fontsize=9.3, fontweight="bold")

    ax.text(
        7.75,
        0.55,
        r"Admissibility supplies both factorizations.  Orbit recovery uses "
        r"$B_{\mathcal{V}_L}$; support and gap estimates use "
        r"$B_{Q_L^\partial}$.",
        ha="center",
        color=GREY,
        fontsize=9.7,
    )

    save(fig, "fig08_repayment_circuit")


# ─────────────────────────────────────────────────────────────────────────────
# fig09 — Gap packing and plateau complexity
# ─────────────────────────────────────────────────────────────────────────────


def fig09():
    u = U8
    _, _, _, Q, _ = bdata(N8, U8, L_ex)
    rt, _ = res_perm(N8, U8)
    qt = q_temporal(Q, rt)  # (2,0,0,-1,1)

    fig = plt.figure(figsize=(15.5, 6.4), facecolor=BG)
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.35, 1.25], wspace=0.33)
    ax1, ax2, ax3 = [fig.add_subplot(gs[0, i]) for i in range(3)]
    for ax in (ax1, ax2, ax3):
        _dark(fig, ax)

    # ── Left: cyclic occupied-to-occupied spacings ────────────────
    ax1.axis("off")
    ax1.set_xlim(-1.65, 1.65)
    ax1.set_ylim(-1.70, 1.70)
    radius = 1.05
    angles = np.pi / 2 - 2 * np.pi * np.arange(u) / u
    xs, ys = radius * np.cos(angles), radius * np.sin(angles)
    theta = np.linspace(0, 2 * np.pi, 300)
    ax1.plot(radius * np.cos(theta), radius * np.sin(theta), color=GREY, lw=1.0)
    for t, (x, y, q) in enumerate(zip(xs, ys, qt)):
        if q > 0:
            marker, col, size = "^", GREEN, 150
        elif q < 0:
            marker, col, size = "v", RED, 150
        else:
            marker, col, size = "o", GREY, 64
        ax1.scatter(x, y, marker=marker, s=size, facecolors=col if q else BG, edgecolors=col, linewidths=1.7, zorder=4)
        ax1.text(
            1.27 * np.cos(angles[t]),
            1.27 * np.sin(angles[t]),
            rf"$t={t}$",
            ha="center",
            va="center",
            color=AX,
            fontsize=9,
        )
        ax1.text(x, y, str(q), ha="center", va="center", color=BG if q else GREY, fontsize=8, fontweight="bold")

    occupied = [0, 3, 4]
    spacings = [3, 1, 1]
    for start, stop, spacing, col in zip(occupied, occupied[1:] + occupied[:1], spacings, [GOLD, BLUE, PURP]):
        a0, a1 = angles[start], angles[stop]
        if stop <= start:
            a1 -= 2 * np.pi
        amid = (a0 + a1) / 2
        ax1.text(
            0.70 * np.cos(amid),
            0.70 * np.sin(amid),
            rf"$m={spacing}$",
            ha="center",
            va="center",
            color=col,
            fontsize=9.5,
            fontweight="bold",
        )
    ax1.text(0, 1.56, "cyclic temporal support", ha="center", color=AX, fontsize=10.2, fontweight="bold")
    ax1.text(0, -1.52, r"occupied sites $\{0,3,4\}$; spacings $(3,1,1)$", ha="center", color=GREY, fontsize=9)

    # ── Middle: one exact all-gap packing block ───────────────────
    ax2.axis("off")
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 7)
    ax2.text(
        5, 6.62, "gap divisibility becomes geometric packing", ha="center", color=AX, fontsize=10.2, fontweight="bold"
    )
    widths = [5.4, 1.8, 1.8]
    x_start = 0.5
    for i, (width, m, col) in enumerate(zip(widths, spacings, [GOLD, BLUE, PURP]), start=1):
        ax2.add_patch(
            FancyBboxPatch((x_start, 2.15), width, 3.55, boxstyle="round,pad=0.04", lw=1.3, edgecolor=col, facecolor=BG)
        )
        ax2.text(x_start + width / 2, 5.38, rf"$m_{i}={m}$", ha="center", color=col, fontsize=10, fontweight="bold")
        levels = list(range(m))
        for j in levels:
            # Gap divisibility gives descending lower bounds
            # 3^(m-1), ..., 3, 1 along the occupied-to-occupied block.
            bar_h = 0.45 + 0.66 * (m - 1 - j)
            bx = x_start + 0.35 + j * (width - 0.70) / max(m, 1)
            bw = (width - 0.85) / max(m, 1)
            ax2.add_patch(
                FancyBboxPatch(
                    (bx, 2.42), bw, bar_h, boxstyle="round,pad=0.02", lw=1.0, edgecolor=col, facecolor=col, alpha=0.22
                )
            )
            ax2.text(bx + bw / 2, 2.56 + bar_h, rf"$3^{m - 1 - j}$", ha="center", color=col, fontsize=8.5)
        x_start += width + 0.22
    ax2.text(
        5,
        1.42,
        r"$\|B\|_p^p\geq\sum_i\frac{3^{pm_i}-1}{3^p-1}$,"
        r"     $\sum_i m_i=u$",
        ha="center",
        color=AX,
        fontsize=10,
    )
    ax2.text(
        5,
        0.72,
        r"convexity:  $\sum_i3^{pm_i}\geq K\,3^{pu/K}$",
        ha="center",
        color=GOLD,
        fontsize=10.2,
        fontweight="bold",
    )

    # ── Right: the actual asymptotic exponent crossing ─────────────
    c = np.linspace(0.62, 2.15, 300)
    demand = log(3) / c
    capacity = c * log(2)
    c_star = sqrt(log(3) / log(2))
    y_star = c_star * log(2)
    ax3.plot(c, demand, color=GOLD, lw=2.2)
    ax3.plot(c, capacity, color=BLUE, lw=2.2, linestyle=(0, (6, 2)))
    ax3.fill_between(c, capacity, demand, where=demand > capacity, color=RED, alpha=0.12, hatch="//", edgecolor=RED)
    ax3.scatter([c_star], [y_star], s=115, marker="D", color=GREEN, edgecolors=AX, linewidths=0.8, zorder=5)
    ax3.axvline(c_star, color=GREEN, lw=1.0, linestyle=":")
    ax3.text(0.70, demand[12] - 0.08, r"packing demand  $\log3/c$", color=GOLD, fontsize=9.2, rotation=-37)
    ax3.text(1.54, 1.21, r"dyadic capacity  $c\log2$", color=BLUE, fontsize=9.2, rotation=24)
    ax3.text(
        c_star + 0.04,
        y_star - 0.17,
        rf"$c_*=\sqrt{{\log_2 3}}\approx{c_star:.3f}$",
        color=GREEN,
        fontsize=9.4,
        fontweight="bold",
    )
    ax3.text(0.69, 0.46, r"$c<c_*$: demand exceeds capacity", color=RED, fontsize=8.8, fontweight="bold")
    ax3.set_xlim(0.62, 2.15)
    ax3.set_ylim(0.38, 1.90)
    ax3.set_xlabel(r"$c=K/\sqrt{u}$", color=AX, fontsize=10)
    ax3.set_ylabel(r"coefficient of $\sqrt{u}$ in $\log$-scale", color=AX, fontsize=9.5)
    ax3.set_title("conditional asymptotic balance", color=AX, fontsize=10.2, fontweight="bold")
    ax3.grid(color=GRID, lw=0.5, alpha=0.55)
    ax3.text(
        2.10,
        1.79,
        r"Cor. 5.7 (conditional): $u_j\to\infty$"
        "\n"
        r"$\log(1/\delta_j)=o(\sqrt{u_j})$"
        "\n"
        r"least-period admissible coprime rows"
        "\n"
        r"not a finite-row exclusion",
        ha="right",
        va="top",
        color=GREY,
        fontsize=7.8,
        bbox=dict(boxstyle="round,pad=0.18", facecolor=BG, edgecolor=GREY, linewidth=0.7, alpha=0.94),
    )

    fig.suptitle(
        "From cyclic zero runs to the plateau-complexity threshold", color=AX, fontsize=11.5, y=0.985, fontweight="bold"
    )
    fig.subplots_adjust(left=0.025, right=0.985, bottom=0.10, top=0.88, wspace=0.33)
    save(fig, "fig09_gap_complexity")


# ─────────────────────────────────────────────────────────────────────────────
# fig10 — Low-rank exclusions
# ─────────────────────────────────────────────────────────────────────────────


def fig10():
    fig, ax = plt.subplots(figsize=(15, 7.6), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 7.6)

    ax.text(
        7.5,
        7.30,
        "Manuscript §6 — complete zero- and singleton-bridge exclusion",
        ha="center",
        color=AX,
        fontsize=12,
        fontweight="bold",
    )
    ax.text(
        7.5,
        6.93,
        "the coprime analytic chain and the noncoprime cofactor argument are distinct",
        ha="center",
        color=GREY,
        fontsize=9.5,
    )

    # Zero bridge: separate compact lane, valid on all rows after reduction.
    zero_panel = FancyBboxPatch(
        (0.35, 4.76), 14.30, 1.72, boxstyle="round,pad=0.09", linewidth=1.2, edgecolor=BLUE, facecolor=BG
    )
    ax.add_patch(zero_panel)
    draw_box(ax, 1.55, 5.62, 1.85, 0.82, r"$L=\mathbf{0}$", r"$Q_0^\partial=1$ when $d=1$", ec=BLUE, fs=10)
    draw_arr(ax, 2.52, 5.62, 3.20, 5.62, c=BLUE)
    draw_box(
        ax,
        4.50,
        5.62,
        2.45,
        0.82,
        r"$d=1$: $1\ne0$ in $\mathbb{Z}/D$",
        r"$D>1$; $D=1$ gives only $(2,1)$",
        ec=BLUE,
        fs=9,
    )
    draw_arr(ax, 5.75, 5.62, 6.42, 5.62, c=BLUE)
    draw_box(
        ax,
        8.05,
        5.62,
        2.95,
        0.82,
        r"$d>1$: the word is $v^d$",
        r"a fixed point of $T_v^d$ is fixed by $T_v$",
        ec=BLUE,
        fs=9,
    )
    draw_arr(ax, 9.55, 5.62, 10.22, 5.62, c=BLUE)
    draw_box(
        ax,
        12.35,
        5.62,
        3.55,
        0.82,
        "reduction to the coprime zero word",
        r"$\Longrightarrow$ no nontrivial cycle on any row",
        ec=BLUE,
        fs=9.2,
        lw=1.8,
    )
    ax.text(0.65, 6.28, "zero bridge", color=BLUE, fontsize=9.3, fontweight="bold")

    # Singleton source and the actual case split.
    draw_box(
        ax,
        2.00,
        3.75,
        2.75,
        1.20,
        r"legal singleton $L=e_p$",
        "primitive parity word"
        "\n"
        r"$\Rightarrow$ least period $n$",
        ec=GOLD,
        fs=10.2,
        lw=1.6,
    )
    draw_arr(ax, 3.42, 3.75, 4.22, 3.75, c=GOLD, lw=1.4)
    decision = FancyBboxPatch(
        (4.22, 3.18), 1.95, 1.14, boxstyle="round,pad=0.07", linewidth=1.5, edgecolor=GOLD, facecolor=BG
    )
    ax.add_patch(decision)
    ax.text(5.20, 3.75, r"$d=\gcd(n,u)$", ha="center", va="center", color=GOLD, fontsize=10.5, fontweight="bold")

    # Coprime analytic route.
    draw_arr(ax, 6.20, 3.92, 7.00, 4.15, c=GREEN, lw=1.4)
    ax.text(6.54, 4.25, r"$d=1$", color=GREEN, fontsize=9.3, fontweight="bold")
    coprime_panel = FancyBboxPatch(
        (7.05, 2.56), 7.60, 2.04, boxstyle="round,pad=0.08", linewidth=1.2, edgecolor=GREEN, facecolor=BG
    )
    ax.add_patch(coprime_panel)
    cp_xs = [8.15, 10.55, 13.25]
    cp = [
        (
            r"$K=3,\ \|Q\|_1=4$",
            "gap packing gives"
            "\n"
            r"exponentially small $\delta$",
        ),
        (
            "Eliahou",
            "nontrivial least period"
            "\n"
            r"$\Rightarrow u\geq8{,}543{,}958$",
        ),
        ("Laurent", "two-log lower bound contradicts\nthe packing upper bound"),
    ]
    cp_widths = [2.05, 2.00, 2.35]
    for cx, width, (lbl, sub) in zip(cp_xs, cp_widths, cp):
        draw_box(ax, cx, 3.72, width, 1.28, lbl, sub, ec=GREEN, fs=8.8)
    draw_arr(ax, 9.20, 3.72, 9.52, 3.72, c=GREEN)
    draw_arr(ax, 11.58, 3.72, 12.02, 3.72, c=GREEN)
    ax.text(10.85, 2.77, "coprime singleton contradiction", ha="center", color=GREEN, fontsize=8.8, fontweight="bold")

    # Noncoprime cofactor route.
    draw_arr(ax, 6.20, 3.55, 7.00, 2.17, c=PURP, lw=1.4)
    ax.text(6.45, 2.74, r"$d>1$", color=PURP, fontsize=9.3, fontweight="bold")
    noncoprime_panel = FancyBboxPatch(
        (7.05, 0.63), 7.60, 1.83, boxstyle="round,pad=0.08", linewidth=1.2, edgecolor=PURP, facecolor=BG
    )
    ax.add_patch(noncoprime_panel)
    draw_box(ax, 8.26, 1.56, 2.15, 1.08, r"$D=D_0S_d$", r"$F(e_p)=S_dF_0-\omega_p/2$", ec=PURP, fs=9.3)
    draw_arr(ax, 9.38, 1.56, 9.90, 1.56, c=PURP)
    draw_box(
        ax,
        11.15,
        1.56,
        2.30,
        1.08,
        r"$D\mid F(e_p)\Rightarrow S_d\mid\omega_p/2$",
        r"$S_d>1$ and $\gcd(S_d,6)=1$",
        ec=PURP,
        fs=8.9,
    )
    draw_arr(ax, 12.35, 1.56, 12.75, 1.56, c=PURP)
    draw_box(ax, 13.68, 1.56, 1.78, 1.08, "impossible", r"$\omega_p/2$ is a $2$-$3$ monomial", ec=PURP, fs=9.3, lw=1.8)
    ax.text(10.85, 0.80, "noncoprime cofactor contradiction", ha="center", color=PURP, fontsize=8.8, fontweight="bold")

    ax.text(
        7.50,
        0.22,
        r"Conclusion: neither $L=\mathbf{0}$ nor any legal $e_p$ "
        r"encodes a nontrivial positive integer cycle.",
        ha="center",
        color=AX,
        fontsize=9.5,
        fontweight="bold",
    )

    save(fig, "fig10_exclusions")


# ─────────────────────────────────────────────────────────────────────────────
# fig11 — Multi-sheet ring K_2 for row (6,2)
# ─────────────────────────────────────────────────────────────────────────────


def fig11():
    fig, ax = plt.subplots(figsize=(14.5, 7.0), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.0)

    ax.text(
        7.25,
        6.72,
        r"RT-R2 on row $(6,2)$ — integral sheet action versus character "
        r"specialization",
        ha="center",
        color=AX,
        fontsize=12,
        fontweight="bold",
    )
    ax.text(
        7.25,
        6.30,
        r"$d=2,\quad \mathcal{K}_2=\mathbb{Z}[S]/(S^2-1),\quad "
        r"h=8S-3,\quad D=D_0S_2=5\cdot11=55$",
        ha="center",
        color=GOLD,
        fontsize=10.5,
    )

    # Integral basis panel.
    integral = FancyBboxPatch(
        (0.45, 1.18), 7.05, 4.65, boxstyle="round,pad=0.10", linewidth=1.5, edgecolor=BLUE, facecolor=BG
    )
    ax.add_patch(integral)
    ax.text(3.98, 5.48, "integral basis $(1,S)$", ha="center", color=BLUE, fontsize=10.5, fontweight="bold")
    ax.text(
        3.98,
        4.90,
        r"$h\cdot1=-3\cdot1+8\cdot S$"
        "\n"
        r"$h\cdot S=8\cdot1-3\cdot S$",
        ha="center",
        va="center",
        color=AX,
        fontsize=11,
    )

    # Matrix with row/column role labels.
    matrix = np.array([[-3, 8], [8, -3]])
    x0, y0, cell = 2.62, 2.55, 0.86
    for row in range(2):
        for col in range(2):
            cx = x0 + col * cell
            cy = y0 + (1 - row) * cell
            edge = BLUE if row == col else GOLD
            ax.add_patch(
                FancyBboxPatch(
                    (cx - 0.37, cy - 0.34), 0.74, 0.68, boxstyle="round,pad=0.03", lw=1.2, edgecolor=edge, facecolor=BG
                )
            )
            ax.text(cx, cy, str(matrix[row, col]), ha="center", va="center", color=edge, fontsize=12, fontweight="bold")
    ax.text(3.05, 4.03, r"$[m_h]_{(1,S)}=$", ha="center", color=AX, fontsize=10.5)
    ax.text(1.78, 3.41, r"$1$", color=GREY, fontsize=9, ha="center")
    ax.text(1.78, 2.55, r"$S$", color=GREY, fontsize=9, ha="center")
    ax.text(2.62, 2.05, r"$h\cdot1$", color=GREY, fontsize=8.5, ha="center")
    ax.text(3.48, 2.05, r"$h\cdot S$", color=GREY, fontsize=8.5, ha="center")
    ax.text(
        5.60,
        3.00,
        r"$\det(m_h)=-55$"
        "\n"
        r"$\mathrm{SNF}(m_h)=\operatorname{diag}(1,55)$",
        ha="center",
        va="center",
        color=AX,
        fontsize=10,
    )
    ax.text(
        3.98,
        1.58,
        r"$\mathcal{K}_2/h\mathcal{K}_2\cong\mathbb{Z}/55\mathbb{Z}$",
        ha="center",
        color=BLUE,
        fontsize=10.5,
        fontweight="bold",
    )

    # Character specialization is a derived diagonal view, not the integral
    # basis action.  Dashed connectors make the scalar extension explicit.
    character = FancyBboxPatch(
        (8.05, 1.18),
        6.00,
        4.65,
        boxstyle="round,pad=0.10",
        linewidth=1.5,
        edgecolor=PURP,
        facecolor=BG,
        linestyle=(0, (5, 3)),
    )
    ax.add_patch(character)
    ax.text(
        11.05,
        5.48,
        r"after scalar extension: characters $S\mapsto\pm1$",
        ha="center",
        color=PURP,
        fontsize=10.2,
        fontweight="bold",
    )
    draw_box(ax, 9.73, 4.23, 2.45, 0.92, r"$\chi_+(S)=1$", r"$\chi_+(h)=8-3=5=D_0$", ec=GREEN, fs=9.5)
    draw_box(ax, 12.42, 4.23, 2.45, 0.92, r"$\chi_-(S)=-1$", r"$\chi_-(h)=-8-3=-11=-S_2$", ec=PURP, fs=9.5)
    ax.annotate(
        "",
        xy=(9.73, 4.72),
        xytext=(11.05, 5.18),
        arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.2, linestyle=(0, (4, 2))),
    )
    ax.annotate(
        "",
        xy=(12.42, 4.72),
        xytext=(11.05, 5.18),
        arrowprops=dict(arrowstyle="-|>", color=PURP, lw=1.2, linestyle=(0, (4, 2))),
    )
    ax.text(
        11.05,
        3.16,
        r"$\det(m_h)=\chi_+(h)\chi_-(h)=5(-11)=-55$",
        ha="center",
        color=AX,
        fontsize=10.5,
        fontweight="bold",
    )
    ax.text(
        11.05,
        2.40,
        "The character values factor the determinant.\nThey are not products of $h$ with the integral basis vectors.",
        ha="center",
        va="center",
        color=GREY,
        fontsize=9.3,
    )
    ax.text(
        11.05,
        1.58,
        r"integral cyclicity still comes from the Smith form",
        ha="center",
        color=PURP,
        fontsize=9.5,
        fontweight="bold",
    )

    ax.text(
        7.25,
        0.48,
        r"For $d=1$, the single Knight coordinate recovers the coprime "
        r"quotient; for $d>1$, character factorization does not assert an "
        r"integral direct-sum splitting.",
        ha="center",
        color=GREY,
        fontsize=9.2,
    )

    save(fig, "fig11_multisheet_ring")


# ─────────────────────────────────────────────────────────────────────────────
# fig_rt_two_boundary — RT-R4 cylinder and commuting repayment square
# ─────────────────────────────────────────────────────────────────────────────


def fig_rt_two_boundary():
    fig, ax = plt.subplots(figsize=(15.5, 7.6), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 7.6)

    ax.text(
        7.75,
        7.28,
        "RT-R4 — two boundary coordinates on the twisted cylinder",
        ha="center",
        color=AX,
        fontsize=12.5,
        fontweight="bold",
    )
    ax.text(7.75, 6.88, r"$\partial_dV=((Y-1)V,(S-1)V)=(Q_Y,Q_S)$", ha="center", color=GOLD, fontsize=10.8)

    # Left: a concrete schematic cylinder.  The example parameters make the
    # twist visible without claiming that the drawing is a general embedding.
    cylinder = FancyBboxPatch(
        (0.35, 0.65), 8.05, 5.85, boxstyle="round,pad=0.10", linewidth=1.3, edgecolor=BLUE, facecolor=BG
    )
    ax.add_patch(cylinder)
    ax.text(
        4.38,
        6.16,
        r"sheet/residue cylinder (schematic: $d=3,u_0=4,k=-1$)",
        ha="center",
        color=BLUE,
        fontsize=10.2,
        fontweight="bold",
    )

    x_nodes = [1.25, 2.95, 4.65, 6.35]
    y_nodes = [5.15, 3.75, 2.35]
    for sigma, y in enumerate(y_nodes):
        ax.text(0.70, y, rf"$\sigma={sigma}$", ha="center", va="center", color=GREY, fontsize=9)
        for r, x in enumerate(x_nodes):
            ax.scatter(x, y, s=118, marker="o", facecolors=BG, edgecolors=BLUE, linewidths=1.6, zorder=5)
            ax.text(x, y, rf"$V_{{{sigma},{r}}}$", ha="center", va="center", color=AX, fontsize=7.7, zorder=6)
            if r < len(x_nodes) - 1:
                draw_arr(ax, x + 0.28, y, x_nodes[r + 1] - 0.28, y, c=BLUE, lw=1.05)
        if sigma < len(y_nodes) - 1:
            for x in x_nodes:
                draw_arr(ax, x, y - 0.25, x, y_nodes[sigma + 1] + 0.25, c=PURP, lw=0.95)

    ax.text(3.80, 5.38, r"$Y$", color=BLUE, fontsize=9.2, fontweight="bold")
    ax.text(6.58, 4.45, r"$S$", color=PURP, fontsize=9.2, fontweight="bold")
    ax.text(4.82, 4.51, r"$Q_S=(S-1)V$", color=PURP, fontsize=8.7, ha="left")
    ax.text(3.72, 3.98, r"$Q_Y=(Y-1)V$", color=BLUE, fontsize=8.7, ha="center")

    # Highlight one commuting plaquette.
    ax.add_patch(
        FancyBboxPatch(
            (2.83, 3.61),
            1.94,
            1.68,
            boxstyle="round,pad=0.03",
            lw=1.8,
            edgecolor=GOLD,
            facecolor="none",
            linestyle=(0, (4, 2)),
        )
    )
    ax.text(3.80, 3.28, r"plaquette: $(S-1)Q_Y=(Y-1)Q_S$", ha="center", color=GOLD, fontsize=9.2, fontweight="bold")

    # One twisted wrap illustrates Y^{u0}=2S^k.  For k=-1 the target is the
    # preceding sheet.
    ax.annotate(
        "",
        xy=(1.25, 5.15),
        xytext=(6.35, 3.75),
        arrowprops=dict(
            arrowstyle="-|>",
            color=TEAL,
            lw=1.35,
            mutation_scale=12,
            connectionstyle="arc3,rad=0.32",
            linestyle=(0, (5, 2)),
        ),
    )
    ax.text(
        5.70,
        5.82,
        r"wrap $\times Y$: $V_{1,3}\mapsto2V_{0,0}$"
        "\n"
        r"because $Y^{u_0}=2S^k,\ k=-1$",
        ha="center",
        va="center",
        color=TEAL,
        fontsize=8.8,
        fontweight="bold",
    )
    ax.text(
        4.38,
        1.22,
        "horizontal differences and vertical sheet differences are jointly curl-free",
        ha="center",
        color=GREY,
        fontsize=9.1,
    )

    # Right, upper: Bezout reconstruction from the two boundaries.
    ax.text(11.82, 6.16, "split reconstruction", ha="center", color=GREEN, fontsize=10.2, fontweight="bold")
    draw_box(ax, 10.05, 5.22, 2.35, 0.90, r"$Q_Y=(Y-1)V$", r"horizontal boundary", ec=BLUE, fs=9.5)
    draw_box(ax, 13.58, 5.22, 2.35, 0.90, r"$Q_S=(S-1)V$", r"sheet boundary", ec=PURP, fs=9.5)
    draw_box(ax, 11.82, 3.92, 3.25, 1.02, r"$V=J_YQ_Y-2J_SQ_S$", r"$J_Y(Y-1)-2J_S(S-1)=1$", ec=GREEN, fs=10.2, lw=1.7)
    draw_arr(ax, 10.62, 4.75, 11.23, 4.43, c=BLUE, lw=1.3)
    draw_arr(ax, 13.00, 4.75, 12.40, 4.43, c=PURP, lw=1.3)

    # Right, lower: multiplication by h commutes with the boundary map.
    square_x0, square_x1 = 10.10, 13.55
    square_y0, square_y1 = 1.28, 2.58
    draw_box(ax, square_x0, square_y1, 1.75, 0.72, r"$U$", "source", ec=GOLD, fs=9.5)
    draw_box(ax, square_x1, square_y1, 2.55, 0.72, r"$(B_Y,B_S)=\partial_dU$", "boundary repayment", ec=GOLD, fs=8.8)
    draw_box(ax, square_x0, square_y0, 1.75, 0.72, r"$V=hU$", "target", ec=GREEN, fs=9.5)
    draw_box(ax, square_x1, square_y0, 2.55, 0.72, r"$(Q_Y,Q_S)=h(B_Y,B_S)$", r"$=\partial_dV$", ec=GREEN, fs=8.8)
    draw_arr(ax, square_x0 + 0.90, square_y1, square_x1 - 1.32, square_y1, c=GOLD)
    draw_arr(ax, square_x0 + 0.90, square_y0, square_x1 - 1.32, square_y0, c=GREEN)
    draw_arr(ax, square_x0, square_y1 - 0.38, square_x0, square_y0 + 0.38, c=AX)
    draw_arr(ax, square_x1, square_y1 - 0.38, square_x1, square_y0 + 0.38, c=AX)
    ax.text(9.82, 1.92, r"$\times h$", color=AX, fontsize=8.8, ha="right")
    ax.text(13.83, 1.92, r"$\times h$", color=AX, fontsize=8.8, ha="left")
    ax.text(
        11.82,
        0.62,
        r"$d=1$: $Q_S=0$; for the RT-R5 dense representative, "
        r"$Q_Y$ is the Part II canonical boundary.",
        ha="center",
        color=GREY,
        fontsize=8.9,
    )

    save(fig, "fig_rt_two_boundary")


# ─────────────────────────────────────────────────────────────────────────────
# fig_inner_outer_repayment — RT-R3 nested Green factorization
# ─────────────────────────────────────────────────────────────────────────────


def fig_inner_outer_repayment():
    fig, ax = plt.subplots(figsize=(15, 7.2), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 7.2)

    ax.text(
        7.5,
        6.90,
        "RT-R3 — repayment resolves at two cyclic scales",
        ha="center",
        color=AX,
        fontsize=12.5,
        fontweight="bold",
    )
    ax.text(
        7.5,
        6.50,
        r"$A=2S^cY^{z_0},\quad h=A-3,\quad "
        r"W=W_{\rm in}W_{\rm out}$",
        ha="center",
        color=GOLD,
        fontsize=10.5,
    )

    def cyclic_stage(cx, cy, radius, count, color, labels):
        angles = np.pi / 2 - 2 * np.pi * np.arange(count) / count
        pts = [(cx + radius * np.cos(a), cy + radius * np.sin(a)) for a in angles]
        for idx, (x, y) in enumerate(pts):
            ax.scatter(x, y, s=100, marker="o", facecolors=BG, edgecolors=color, linewidths=1.6, zorder=4)
            ax.text(x, y, labels(idx), ha="center", va="center", color=AX, fontsize=8, zorder=5)
            nx, ny = pts[(idx + 1) % count]
            ax.annotate(
                "",
                xy=(nx, ny),
                xytext=(x, y),
                arrowprops=dict(
                    arrowstyle="-|>", color=color, lw=0.95, mutation_scale=10, connectionstyle="arc3,rad=-0.18"
                ),
            )
        return pts

    # Inner residue scale.
    cyclic_stage(3.35, 3.65, 1.62, 5, BLUE, lambda j: rf"$j={j}$")
    ax.text(3.35, 5.70, "inner residue circuit", ha="center", color=BLUE, fontsize=10.3, fontweight="bold")
    ax.text(3.35, 3.86, r"$A$", ha="center", color=BLUE, fontsize=15, fontweight="bold")
    ax.text(3.35, 2.99, r"$W_{\rm in}=\sum_{j=0}^{u_0-1}3^{u_0-1-j}A^j$", ha="center", color=AX, fontsize=9.3)
    draw_box(
        ax,
        3.35,
        1.24,
        4.30,
        0.88,
        r"$hW_{\mathrm{in}}=\mathsf{U} S-\mathsf{V}$",
        "one full inner circuit leaves a sheet-edge operator",
        ec=BLUE,
        fs=10.0,
        lw=1.7,
    )
    draw_arr(ax, 3.35, 2.08, 3.35, 1.70, c=BLUE, lw=1.3)

    # The intermediate operator is the handoff between scales.
    draw_arr(ax, 5.65, 3.65, 6.90, 3.65, c=GOLD, lw=1.7)
    ax.text(6.28, 3.96, r"$\mathsf{U} S-\mathsf{V}$", ha="center", color=GOLD, fontsize=10, fontweight="bold")

    # Outer sheet scale.
    cyclic_stage(10.05, 3.65, 1.62, 4, PURP, lambda j: rf"$\sigma={j}$")
    ax.text(10.05, 5.70, "outer sheet circuit", ha="center", color=PURP, fontsize=10.3, fontweight="bold")
    ax.text(10.05, 3.86, r"$S$", ha="center", color=PURP, fontsize=15, fontweight="bold")
    ax.text(
        10.05,
        2.99,
        r"$W_{\mathrm{out}}=\sum_{\ell=0}^{d-1}"
        r"(\mathsf{U} S)^\ell\mathsf{V}^{d-1-\ell}$",
        ha="center",
        color=AX,
        fontsize=9.3,
    )
    draw_box(
        ax,
        10.05,
        1.24,
        4.55,
        0.88,
        r"$(\mathsf{U} S-\mathsf{V})W_{\mathrm{out}}=D$",
        "one full outer circuit closes the determinant",
        ec=PURP,
        fs=10.0,
        lw=1.7,
    )
    draw_arr(ax, 10.05, 2.08, 10.05, 1.70, c=PURP, lw=1.3)

    # Final determinant and divisibility criterion.
    draw_arr(ax, 11.82, 3.65, 12.72, 3.65, c=GOLD, lw=1.7)
    draw_box(ax, 13.55, 3.65, 2.05, 1.05, r"$hW=D$", r"$W=W_{\rm in}W_{\rm out}$", ec=GOLD, fs=11, lw=2.0)
    ax.text(
        7.50,
        0.36,
        r"$hU=V\ \Longleftrightarrow\ WV\in D\mathcal{K}_d,\qquad "
        r"U=WV/D$; coefficient comparison yields the determinant-$D$ outer "
        r"sheet circuit.",
        ha="center",
        color=GREY,
        fontsize=9.5,
    )

    save(fig, "fig_inner_outer_repayment")


# ─────────────────────────────────────────────────────────────────────────────
# fig12 — Current result and scope map
# ─────────────────────────────────────────────────────────────────────────────


def fig12():
    fig, ax = plt.subplots(figsize=(15.5, 10.2), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 15.5)
    ax.set_ylim(0, 10.2)

    ax.text(
        7.75,
        9.92,
        "IA V2 / RE / RT — current result-and-scope map",
        ha="center",
        color=AX,
        fontsize=12.5,
        fontweight="bold",
    )
    ax.text(
        7.75,
        9.56,
        "Grouped by proved scope; adjacency records program organization, not an implication DAG.",
        ha="center",
        color=GREY,
        fontsize=9.5,
    )

    def group_panel(y0, height, title, subtitle, color):
        panel = FancyBboxPatch(
            (0.38, y0), 14.74, height, boxstyle="round,pad=0.10", linewidth=1.2, edgecolor=color, facecolor=BG
        )
        ax.add_patch(panel)
        ax.text(0.72, y0 + height - 0.30, title, ha="left", va="center", color=color, fontsize=10, fontweight="bold")
        ax.text(14.78, y0 + height - 0.30, subtitle, ha="right", va="center", color=GREY, fontsize=8.4, style="italic")

    def result_tile(cx, cy, width, label, summary, color, dashed=False):
        draw_box(ax, cx, cy, width, 0.84, label, summary, ec=color, fs=8.8, lw=1.1, dashed=dashed)

    # Established inputs and coprime V2 conclusions.
    group_panel(7.65, 1.55, "Established inputs and Part II", "proved imports and manuscript results", GREEN)
    for cx, width, label, summary, col in [
        (2.00, 2.60, "ML-R4/5 + RE-R1–R6", "SNF, obstruction, six realizations", GOLD),
        (5.15, 2.85, "V2 Thm. 3.1 + §4", r"$Q^\partial$, $B_V$, $B_Q$, orbit recovery", GREEN),
        (8.40, 2.85, "V2 §5", "gap packing + conditional\nasymptotic pressure", GREEN),
        (11.55, 2.85, "V2 §6", "complete zero / singleton exclusion", GREEN),
        (14.05, 1.45, "imports", "WU · CBR · RBN", GREY),
    ]:
        result_tile(cx, 8.25, width, label, summary, col)

    # Formal transverse theorem.
    group_panel(5.88, 1.48, "RT-R1–RT-R5 — formal transverse framework", "proved at representative level", PURP)
    formal = [
        ("R1", "cyclic transfer"),
        ("R2", "twisted-sheet ring"),
        ("R3", "inner / outer Green"),
        ("R4", "two boundaries"),
        ("R5", "carry completion"),
    ]
    for i, (label, summary) in enumerate(formal):
        result_tile(1.90 + i * 2.92, 6.44, 2.46, f"RT-{label}", summary, PURP)

    # Algebraic residual and local decoders.
    group_panel(
        4.10,
        1.48,
        "RT-R6–RT-R10 — residual algebra and exact decoders",
        "proved within their stated legal / bounded domains",
        BLUE,
    )
    residual = [
        ("R6", "augmentation / cofactor"),
        ("R7", "finite pin-lift"),
        ("R8", "sheet defect derivative"),
        ("R9", "potential / work / decoder"),
        ("R10", "interval-transfer hull"),
    ]
    for i, (label, summary) in enumerate(residual):
        result_tile(1.90 + i * 2.92, 4.66, 2.46, f"RT-{label}", summary, BLUE)

    # Lifted-cylinder program.
    group_panel(
        2.04,
        1.84,
        "RT-R11–RT-R16 — lifted-cylinder results",
        "proved certificates, identities, and finite-state reductions",
        ORNG,
    )
    lifted = [
        ("R11", "height-two wall certificate"),
        ("R12", "constant seam factorization"),
        ("R13", "four-quantum legal wall"),
        ("R14", "finite graph + divergence"),
        ("R15", "positive top-layer peel"),
        ("R16", "mechanical ceiling / smoothing"),
    ]
    for i, (label, summary) in enumerate(lifted):
        result_tile(1.62 + i * 2.47, 2.68, 2.12, f"RT-{label}", summary, ORNG)
    ax.text(
        7.75,
        3.20,
        "R11 is an exact finite wall crossing; R15 proves the peel identity but not positivity-preserving absorption.",
        ha="center",
        color=GREY,
        fontsize=8.4,
    )

    # Explicit evidence boundary.
    group_panel(0.28, 1.47, "Open boundary", "not proved by split exactness or the current finite certificates", RED)
    open_items = [
        "all-row lifted-cylinder\ncycle rigidity",
        "pin-perfect rigidity /\nuniform bounded pin radius",
        "positivity-preserving\npeel absorption",
        "nonexistence of\nnontrivial Collatz cycles",
    ]
    for cx, text in zip([2.25, 5.85, 9.45, 13.05], open_items):
        result_tile(cx, 0.84, 2.95, text, "unresolved", RED, dashed=True)

    save(fig, "fig12_proof_roadmap")


# ─────────────────────────────────────────────────────────────────────────────
# PRIMER FIGURES (Phase 8)
# ─────────────────────────────────────────────────────────────────────────────

# ── P1: fig_height_to_poly — step fn → jumps → Q_L^∂  (§7 primer) ───────────


def fig_height_to_poly():
    """Three-panel pipeline: height profile → dyadic profile → boundary poly.
    Uses small example u=4, H=(0,1,1,0) so K=3 is visible by eye."""
    u = 4
    H = [0, 1, 1, 0]  # Knight-ordered height profile
    M = max(H)  # = 1
    d = [2 ** (M - h) for h in H]  # = [2, 1, 1, 2]
    # Boundary polynomial coefficients
    Q = [0] * u
    Q[0] = 2 * d[0] - d[u - 1]  # constant term = 4-2 = 2
    for r in range(1, u):
        Q[u - r] = d[r] - d[r - 1]  # coeff of X^{u-r}
    # Q = [2, 1, 0, -1]  at powers [0,1,2,3]

    rs = list(range(u))
    fig, axes = plt.subplots(1, 3, figsize=(13, 5.0), facecolor=BG)
    for ax in axes:
        _dark(fig, ax)

    # ── Panel 1: height profile ───────────────────────────────────────
    ax1 = axes[0]
    bar_c = [BLUE if h == 0 else GREEN for h in H]
    ax1.bar(rs, H, color=bar_c, width=0.55, zorder=3, linewidth=0.8, edgecolor=BG)
    ax1.set_xticks(rs)
    ax1.set_xticklabels([f"$r={r}$" for r in rs], color=AX, fontsize=10)
    ax1.set_ylabel("height $H_r$", color=AX, fontsize=10)
    ax1.set_title(r"Height profile $H_r$" + "\n" + r"$=(0,1,1,0)$, $M=1$", color=AX, fontsize=10)
    ax1.set_ylim(-0.15, M + 1.2)
    ax1.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
    ax1.axhline(M, color=GOLD, lw=1.1, linestyle="--", alpha=0.7)
    ax1.text(u / 2 - 0.5, M + 0.25, r"$M=1$  (max)", ha="center", color=GOLD, fontsize=9)
    # Annotate plateau runs
    ax1.axvspan(-0.35, 0.35, alpha=0.10, color=BLUE)
    ax1.axvspan(0.65, 2.35, alpha=0.10, color=GREEN)
    ax1.axvspan(2.65, 3.35, alpha=0.10, color=BLUE)
    ax1.text(0.0, 0.6, "pl 1", ha="center", color=BLUE, fontsize=8)
    ax1.text(1.5, 1.6, "pl 2", ha="center", color=GREEN, fontsize=8)
    ax1.text(3.0, 0.6, "pl 3", ha="center", color=BLUE, fontsize=8)
    ax1.text(u / 2 - 0.5, -0.12, r"$K=3$ plateaux", ha="center", color=GOLD, fontsize=9.5)

    # ── Panel 2: dyadic profile + jump annotations ────────────────────
    ax2 = axes[1]
    ax2.bar(rs, d, color=GOLD, width=0.55, zorder=3, linewidth=0.8, edgecolor=BG)
    ax2.set_xticks(rs)
    ax2.set_xticklabels([f"$r={r}$" for r in rs], color=AX, fontsize=10)
    ax2.set_ylabel(r"$d_r = 2^{M-H_r}$", color=AX, fontsize=10)
    ax2.set_title(r"Dyadic profile $d_r$" + "\n" + r"$=(2,1,1,2)$", color=AX, fontsize=10)
    ax2.set_ylim(0, max(d) + 1.5)
    ax2.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
    for r, dv in enumerate(d):
        ax2.text(r, dv + 0.08, str(dv), ha="center", va="bottom", color=AX, fontsize=12, fontweight="bold")

    # Mark jumps with annotated arrows
    jump_data = []  # (r, delta, label for Q coeff)
    for r in range(1, u):
        delta = d[r] - d[r - 1]
        if delta != 0:
            jump_data.append((r, delta))
    for r, delta in jump_data:
        col = RED if delta < 0 else GREEN
        mid_x = r - 0.5
        y_from = d[r - 1]
        y_to = d[r]
        ax2.annotate(
            "",
            xy=(mid_x + 0.05, y_to + 0.12),
            xytext=(mid_x + 0.05, y_from - 0.12),
            arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6, mutation_scale=12),
        )
        sign = "+" if delta > 0 else ""
        ax2.text(
            mid_x + 0.32,
            (y_from + y_to) / 2,
            f"{sign}{delta}",
            ha="left",
            va="center",
            color=col,
            fontsize=10,
            fontweight="bold",
        )
        # Label which X^{u-r} coefficient this produces
        ax2.text(
            mid_x + 0.32,
            (y_from + y_to) / 2 - 0.38,
            rf"$\to X^{{{u - r}}}$",
            ha="left",
            va="center",
            color=col,
            fontsize=8.5,
        )
    # Annotate the wrap-around constant term
    ax2.text(u / 2 - 0.5, -0.4, r"const term: $2d_0-d_{u-1}=4-2=2$ $\to$ $X^0$", ha="center", color=ORNG, fontsize=8.5)

    # ── Panel 3: Q_L^∂ coefficients ──────────────────────────────────
    ax3 = axes[2]
    cols3 = [GREEN if q > 0 else (RED if q < 0 else BG) for q in Q]
    ax3.bar(rs, Q, color=cols3, width=0.55, zorder=3, linewidth=0.8, edgecolor=BG)
    ax3.axhline(0, color=AX, lw=0.8, alpha=0.6)
    ax3.set_xticks(rs)
    ax3.set_xticklabels([f"$X^{r}$" for r in rs], color=AX, fontsize=10)
    ax3.set_ylabel("coefficient", color=AX, fontsize=10)
    ax3.set_title(
        r"Boundary polynomial $Q_L^\partial$" + "\n"
        r"$=2+X-X^3$,  $K=3$",
        color=AX,
        fontsize=10,
    )
    ax3.set_ylim(min(Q) - 0.8, max(Q) + 1.0)
    ax3.grid(axis="y", color=GRID, lw=0.5, alpha=0.5)
    for r, q in enumerate(Q):
        if q != 0:
            dy_ = 0.08 if q > 0 else -0.08
            va_ = "bottom" if q > 0 else "top"
            ax3.text(r, q + dy_, str(q), ha="center", va=va_, color=AX, fontsize=12, fontweight="bold")
    ax3.text(
        u / 2 - 0.5,
        min(Q) - 0.55,
        r"zero coeff at $X^2$: $d_2-d_1=0$ (flat plateau)",
        ha="center",
        color=GREY,
        fontsize=8.5,
        style="italic",
    )

    # Inter-panel arrows
    for ax_from, ax_to in [(axes[0], axes[1]), (axes[1], axes[2])]:
        fig.add_artist(
            plt.Line2D(
                [
                    (ax_from.get_position().x1 + ax_to.get_position().x0) / 2,
                    (ax_from.get_position().x1 + ax_to.get_position().x0) / 2,
                ],
                [0.3, 0.7],
                transform=fig.transFigure,
                color=GREY,
                lw=0,
                alpha=0,
            )
        )
    # Simple text arrows between panels
    axes[0].text(
        u + 0.05,
        M / 2,
        r"$d_r\!=\!2^{M-H_r}$",
        ha="left",
        va="center",
        color=GOLD,
        fontsize=8,
        transform=axes[0].transData,
    )
    axes[1].text(
        u + 0.05,
        1.0,
        r"jumps $\to$" + "\n" + r"coeffs",
        ha="left",
        va="center",
        color=GREY,
        fontsize=8,
        transform=axes[1].transData,
    )

    fig.suptitle(
        r"Height profile $\to$ dyadic profile $\to$ boundary polynomial $Q_L^\partial$"
        "\n"
        r"Primer example: $u=4$, $L^K=(0,1,1,0)$.  "
        r"Rule: jump at Knight rank $r$ sets coeff of $X^{u-r}$; flat run $\to$ zero coeff.",
        color=AX,
        fontsize=10,
        y=1.04,
    )
    plt.tight_layout()
    save(fig, "fig_height_to_poly")


# ── P2: fig_snf_steps — A_w for (5,3), schematic SNF reduction  (§2 primer) ─


def fig_snf_steps():  # noqa: C901 - retained legacy multi-panel figure recipe
    """Show A_w matrix for (5,3), a condensed schematic of SNF row/col ops,
    and the final diag(1,1,1,1,5), with D=5 highlighted."""
    w = [1, 1, 0, 1, 0]
    n = 5
    A = [[0] * n for _ in range(n)]
    for j in range(n):
        A[j][j] = -(3 if w[j] else 1)
        A[j][(j + 1) % n] = 2

    SNF = [[0] * n for _ in range(n)]
    for i in range(n - 1):
        SNF[i][i] = 1
    SNF[n - 1][n - 1] = 5  # = D = 2^5 - 3^3

    fig, axes = plt.subplots(1, 3, figsize=(13, 5.5), facecolor=BG, gridspec_kw={"width_ratios": [5, 1, 5]})
    ax_left, ax_mid, ax_right = axes
    for ax in axes:
        blank(fig, ax)

    def draw_matrix(ax, mat, title, highlight=None, cw=0.80, ch=0.72):
        size = len(mat)
        x0, y0 = 0.2, 0.5
        ax.set_xlim(-0.5, size * cw + x0 + 0.3)
        ax.set_ylim(-0.8, size * ch + y0 + 0.5)
        ax.set_title(title, color=AX, fontsize=9.5, pad=6)
        for j in range(size):
            for k in range(size):
                val = mat[j][k]
                cx = x0 + k * cw + cw / 2
                cy = y0 + (size - 1 - j) * ch + ch / 2
                if highlight and (j, k) in highlight:
                    col = GOLD
                    fw = "bold"
                    fs = 13
                elif j == k and val != 0:
                    col = GREEN if val == 1 else (RED if val < 0 else TEAL)
                    fw = "bold"
                    fs = 12
                elif val == 2:
                    col = BLUE
                    fw = "normal"
                    fs = 11
                elif val != 0:
                    col = ORNG
                    fw = "bold"
                    fs = 12
                else:
                    col = GREY
                    fw = "normal"
                    fs = 10
                txt = str(val) if val != 0 else "·"
                alpha = 1.0 if val != 0 else 0.3
                ax.text(cx, cy, txt, ha="center", va="center", color=col, fontsize=fs, fontweight=fw, alpha=alpha)
        # Bracket lines (left and right)
        lx = x0 - 0.15
        rx = x0 + size * cw + 0.15
        h_total = size * ch
        for bx, sg in [(lx, 1), (rx, -1)]:
            ax.plot(
                [bx, bx + sg * 0.12, bx + sg * 0.12, bx],
                [y0 - 0.08, y0 - 0.08, y0 + h_total + 0.08, y0 + h_total + 0.08],
                color=AX,
                lw=1.6,
            )

    # Left: A_w
    draw_matrix(ax_left, A, r"$A_w$ for $(5,3)$, $w=(1,1,0,1,0)$")
    ax_left.text(2.4, -0.55, r"$\det A_w = (-1)^4(2^5-3^3) = +5$", ha="center", color=AX, fontsize=9)
    ax_left.text(
        2.4,
        -0.78,
        r"off-diagonal $+2$ entries (blue); diagonal $-3$ (red), $-1$ (teal)",
        ha="center",
        color=GREY,
        fontsize=8,
        style="italic",
    )

    # Middle: arrow + label
    ax_mid.set_xlim(0, 1)
    ax_mid.set_ylim(0, 1)
    ax_mid.annotate(
        "", xy=(0.95, 0.5), xytext=(0.05, 0.5), arrowprops=dict(arrowstyle="-|>", color=AX, lw=2, mutation_scale=18)
    )
    ax_mid.text(0.5, 0.65, "SNF", ha="center", color=GOLD, fontsize=10, fontweight="bold")
    ax_mid.text(0.5, 0.35, "row/col\nops", ha="center", color=GREY, fontsize=8)

    # Right: SNF
    draw_matrix(ax_right, SNF, r"$\mathrm{SNF}(A_w) = \mathrm{diag}(1,1,1,1,5)$", highlight={(4, 4)})
    ax_right.text(
        2.4,
        -0.55,
        r"coker $A_w \cong \mathbb{Z}^5 / \mathrm{im}(A_w) \cong \mathbb{Z}/5\mathbb{Z}$",
        ha="center",
        color=AX,
        fontsize=9,
    )
    ax_right.text(
        2.4,
        -0.78,
        r"the $5$ in the corner is exactly $D = 2^5 - 3^3$",
        ha="center",
        color=GOLD,
        fontsize=9,
        style="italic",
    )

    fig.suptitle(
        r"Smith Normal Form primer:  every integer matrix $A$ can be diagonalized by integer row/column ops."
        "\n"
        r"The last invariant factor (here $5$) equals $|{\det}(A_w)|=D$.  "
        r"Coker $A_w \cong \mathbb{Z}/D\mathbb{Z}$ has exactly $D$ cosets.",
        color=AX,
        fontsize=9.5,
        y=1.04,
    )
    plt.tight_layout()
    save(fig, "fig_snf_steps")


# ── P3: fig_2adic_depth — v_2 depth diagram + orbit recovery  (§8 primer) ────


def fig_2adic_depth():
    """Vertical depth tower for v_2(m), m=1..16, plus orbit annotation."""
    vals = list(range(1, 17))

    def v2(m):
        if m == 0:
            return 99
        c = 0
        while m % 2 == 0:
            m //= 2
            c += 1
        return c

    depths = {m: v2(m) for m in vals}
    max_depth = max(depths.values())

    # Group by depth
    by_depth = {}
    for m, dep in depths.items():
        by_depth.setdefault(dep, []).append(m)

    fig, ax = fig_ax(9, 6.5)
    ax.axis("off")
    ax.set_xlim(-0.5, 9.5)
    ax.set_ylim(-0.8, max_depth + 1.5)

    ax.set_title(r"2-adic valuation $v_2(m)$: how many times 2 divides $m$", color=AX, fontsize=11, pad=8)

    depth_cols = [GREY, BLUE, TEAL, GREEN, GOLD, PURP]
    # Horizontal depth lanes
    lane_width = 8.5

    for dep in range(max_depth + 1):
        col = depth_cols[min(dep, len(depth_cols) - 1)]
        # Lane background
        ax.axhspan(dep - 0.38, dep + 0.38, xmin=0.01, xmax=0.99, color=col, alpha=0.07)
        # Depth label on left
        ax.text(-0.3, dep, f"$v_2={dep}$", ha="right", va="center", color=col, fontsize=9.5, fontweight="bold")
        # Numbers in this lane
        nums = sorted(by_depth.get(dep, []))
        xs = np.linspace(0.6, lane_width, len(nums)) if len(nums) > 1 else [lane_width / 2]
        for x, m in zip(xs, nums):
            dot_col = GOLD if m in (8, 12) else col  # highlight orbit examples
            ax.scatter(x, dep, s=220, color=BG, edgecolors=dot_col, linewidths=1.6, zorder=3)
            ax.text(x, dep, str(m), ha="center", va="center", color=dot_col, fontsize=9, fontweight="bold")

    # Dashed horizontal dividers
    for dep in range(1, max_depth + 1):
        ax.axhline(dep - 0.5, color=GRID, lw=0.8, linestyle="--", alpha=0.5, xmin=0.05, xmax=0.95)

    # Orbit recovery annotation
    ax.annotate(
        "",
        xy=(1.5, 1 + 0.4),
        xytext=(1.5, 2 - 0.4),
        arrowprops=dict(arrowstyle="<->", color=RED, lw=1.8, mutation_scale=12),
    )
    ax.text(2.2, 1.5, r"orbit example:  $M=2$, $L_t=1$", ha="left", va="center", color=RED, fontsize=9.5)
    ax.text(
        2.2,
        1.1,
        r"$v_2(\eta_t)=M-L_t=1$  $\Rightarrow$  $\eta_t\in\{2,6,10,14,\ldots\}$",
        ha="left",
        va="center",
        color=RED,
        fontsize=9,
    )
    ax.text(
        2.2,
        0.7,
        r"$x_t=\eta_t/2$  is the odd orbit entry",
        ha="left",
        va="center",
        color=ORNG,
        fontsize=9,
        style="italic",
    )

    ax.text(
        lane_width / 2,
        -0.55,
        r"$v_2(12)=2$ since $12=4\times3$;  "
        r"$v_2(8)=3$ since $8=8\times1$;  "
        r"$v_2(7)=0$ (odd)",
        ha="center",
        color=GREY,
        fontsize=9,
        style="italic",
    )

    save(fig, "fig_2adic_depth")


# ── P4: fig_sheet_necklace — two-sheet for (6,2)  (§11 primer) ───────────────


def fig_sheet_necklace():
    """Two parallel tracks (Sheet 0: S=+1, Sheet 1: S=-1) for (6,2).
    Show h=8S-3 acting on each basis element; product = D = 55."""
    fig, ax = plt.subplots(figsize=(12, 5.5), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.5)

    ax.set_title(
        r"Sheet primer for $(6,2)$:  $d=\gcd(6,2)=2$,  $D_0=5$,  $D_{\mathrm{cof}}=11$,  $D=55$"
        "\n"
        r"Ring  $\mathcal{K}_2=\mathbb{Z}[S,S^{-1},Y]/(S^2-1,Y-2)$,  "
        r"transfer factor $h=2S\cdot Y^{z_0}-3=8S-3$",
        color=AX,
        fontsize=10,
        pad=8,
    )

    # --- Row (6,2) header box -----------------------------------------------
    draw_box(ax, 2.2, 4.7, 3.6, 0.65, r"Row $(6,2)=2\times(3,1)$", r"$D=2^6-3^2=55=5\cdot11$", ec=ORNG, fs=9.5)

    # Factorization derivation
    ax.text(
        7.5,
        4.7,
        r"$2^6-3^2=(2^3-3)(2^3+3)=D_0\cdot D_{\mathrm{cof}}$",
        ha="left",
        va="center",
        color=ORNG,
        fontsize=9.5,
    )

    # --- Sheet 0: S = +1 ---------------------------------------------------
    sheet_ys = [3.15, 1.65]
    sheet_S = ["+1", "-1"]
    sheet_cols = [BLUE, PURP]
    results = [5, -11]
    labels = [r"$D_0=5$", r"$-D_{\mathrm{cof}}=-11$"]

    for y, S_val, col, res, res_lab in zip(sheet_ys, sheet_S, sheet_cols, results, labels):
        # Sheet label
        ax.text(0.25, y, f"Sheet $S\\mapsto{S_val}$", ha="left", va="center", color=col, fontsize=11, fontweight="bold")

        # Basis element box
        draw_box(ax, 3.0, y, 2.0, 0.65, r"basis:  $1$", "in $\\mathcal{K}_2$", ec=col, fs=10)

        # Arrow: × h
        draw_arr(ax, 4.05, y, 5.45, y, c=col)
        ax.text(4.75, y + 0.22, r"$\times\,h$", ha="center", va="bottom", color=col, fontsize=10)
        ax.text(4.75, y - 0.22, r"$h=8S-3$", ha="center", va="top", color=GREY, fontsize=8.5)

        # Substitution step
        s_num = 1 if S_val == "+1" else -1
        val_str = f"$8\\cdot({S_val})-3={8 * s_num}-3={res}$"
        draw_box(ax, 7.2, y, 3.2, 0.65, val_str, res_lab, ec=col, fs=9.5)

    # --- Vertical connector: S² = 1 ----------------------------------------
    ax.annotate(
        "", xy=(2.6, 1.65 + 0.33), xytext=(2.6, 3.15 - 0.33), arrowprops=dict(arrowstyle="<->", color=GREY, lw=1.2)
    )
    ax.text(2.0, 2.4, r"$S^2=1$", ha="center", color=GREY, fontsize=9.5)

    # --- Product = D --------------------------------------------------------
    draw_box(ax, 9.5, 2.4, 2.8, 0.75, r"$5\times 11=55=D$", r"$|\det(m_h)|=D$  (RT-R2)", ec=GOLD, fs=10.5)
    ax.annotate(
        "",
        xy=(9.5, 2.78),
        xytext=(8.82, 3.15),
        arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=1.1, mutation_scale=10),
    )
    ax.annotate(
        "",
        xy=(9.5, 2.02),
        xytext=(8.82, 1.65),
        arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=1.1, mutation_scale=10),
    )

    # --- Bottom summary -------------------------------------------------------
    ax.text(
        6,
        0.75,
        r"$\mathcal{K}_2/h\mathcal{K}_2 \cong \mathbb{Z}/55\mathbb{Z} = \mathbb{Z}/D\mathbb{Z}$"
        r"  for ALL rows with $d=2$",
        ha="center",
        color=AX,
        fontsize=10.5,
        fontweight="bold",
    )
    ax.text(
        6,
        0.30,
        r"Coprime case $d=1$: single sheet, $h=2Y^z-3$, "
        r"$\mathcal{K}_1/h\mathcal{K}_1\cong\mathbb{Z}/D\mathbb{Z}$  (RE-R4)",
        ha="center",
        color=GREY,
        fontsize=9,
        style="italic",
    )

    save(fig, "fig_sheet_necklace")


# ── P5: fig_quotient_ring_clock — clock picture for Z[Y]/(Y^5-2)  (§4 primer)


def fig_quotient_ring_clock():
    """5-position clock for Z[Y]/(Y^5=2), then dual constraint pins γ=6."""
    u = 5

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6.5), facecolor=BG)
    for ax in (ax1, ax2):
        blank(fig, ax)
        ax.set_xlim(-1.9, 1.9)
        ax.set_ylim(-2.1, 2.0)
        ax.set_aspect("equal")

    R = 1.35
    angles = [np.pi / 2 - 2 * np.pi * k / u for k in range(u)]
    xs = [R * np.cos(a) for a in angles]
    ys = [R * np.sin(a) for a in angles]

    def draw_clock(ax, highlight=None, arrow_k=None, arrow_label="", subtitle="", title=""):
        theta = np.linspace(0, 2 * np.pi, 300)
        ax.plot(R * np.cos(theta), R * np.sin(theta), color=GRID, lw=1.0, alpha=0.7)
        ax.set_title(title, color=AX, fontsize=9.5, pad=6)

        node_labels = ["$1$", "$Y$", r"$Y^2$", r"$Y^3$", r"$Y^4$"]
        for k in range(u):
            col = GOLD if (highlight and k == highlight) else BLUE
            sz = 280 if (highlight and k == highlight) else 160
            ax.scatter(xs[k], ys[k], s=sz, color=col, zorder=5, edgecolors=BG, linewidths=1.2)
            lr = R + 0.36
            ax.text(
                lr * np.cos(angles[k]),
                lr * np.sin(angles[k]),
                node_labels[k],
                ha="center",
                va="center",
                color=col,
                fontsize=11,
                fontweight="bold",
            )

        # Arrow from Y^4 back to 1 (the wrap-around Y^5=2)
        ax.annotate(
            "",
            xy=(xs[0] - 0.14, ys[0] - 0.08),
            xytext=(xs[u - 1] + 0.10, ys[u - 1] + 0.04),
            arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.8, connectionstyle="arc3,rad=-0.5", mutation_scale=14),
        )
        ax.text(-0.05, -1.82, r"$Y^5=2$  (wrap)", ha="center", color=GREEN, fontsize=9.5, fontweight="bold")

        # Optional extra arrow for specific power
        if arrow_k is not None:
            ax.annotate(
                "",
                xy=(xs[arrow_k] * 1.02, ys[arrow_k] * 1.02),
                xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.0, mutation_scale=14),
            )
            ax.text(
                xs[arrow_k] * 0.48 + 0.1,
                ys[arrow_k] * 0.48,
                arrow_label,
                ha="left" if xs[arrow_k] > 0 else "right",
                va="center",
                color=RED,
                fontsize=9,
            )

        if subtitle:
            ax.text(0, -2.0, subtitle, ha="center", color=GREY, fontsize=8.5, style="italic")

    # Left: the clock itself, with Y^8 traced
    draw_clock(
        ax1,
        highlight=3,  # Y^8 mod 5 = Y^3
        arrow_k=3,
        arrow_label=r"$Y^8\equiv2Y^3$",
        subtitle=r"$Y^8=Y^3\cdot Y^5=Y^3\cdot2=2Y^3$  (reduce using $Y^5=2$)",
        title=r"$\mathbb{Z}[Y]/(Y^5-2)$:  five basis monomials",
    )

    # Right: second constraint Y^8=3 pins γ
    draw_clock(
        ax2,
        highlight=3,
        arrow_k=3,
        arrow_label=r"$Y^3$  position",
        subtitle="",
        title=r"Adding $Y^8=3$: constraint on $Y^3$",
    )

    # Overlay the constraint boxes on ax2
    ax2.text(0, 0.85, r"From $Y^5=2$:  $Y^8\equiv 2Y^3\;(\mathrm{mod}\;Y^5-2)$", ha="center", color=TEAL, fontsize=9.5)
    ax2.text(0, 0.52, r"Second constraint: $Y^8=3$", ha="center", color=RED, fontsize=9.5)
    ax2.text(
        0,
        0.18,
        r"$\Rightarrow$  $2Y^3\equiv3$  $\Rightarrow$  $Y^3\equiv3/2\;(\mathrm{mod}\;13)$",
        ha="center",
        color=GOLD,
        fontsize=9.5,
        fontweight="bold",
    )
    ax2.text(0, -0.18, r"$3/2\equiv3\cdot7=21\equiv8\;(\mathrm{mod}\;13)$", ha="center", color=GREY, fontsize=9)
    ax2.text(
        0,
        -0.52,
        r"$Y^3\equiv8$,  $Y\equiv8^{1/3}$ s.t. $Y^5\equiv2\;(\mathrm{mod}\;13)$",
        ha="center",
        color=GREY,
        fontsize=8.5,
    )
    ax2.text(
        0,
        -0.90,
        r"Unique solution: $Y\equiv\gamma=6$  ($6^5\equiv2$, $6^8\equiv3$)",
        ha="center",
        color=GREEN,
        fontsize=9.5,
        fontweight="bold",
    )
    ax2.text(
        0,
        -1.30,
        r"$\mathcal{K}_{8,5}=\mathbb{Z}[Y,Y^{-1}]/(Y^5-2,Y^8-3)\cong\mathbb{Z}/13\mathbb{Z}$",
        ha="center",
        color=AX,
        fontsize=9,
    )
    ax2.text(
        0,
        -1.65,
        r"The two constraints pin $Y$ to $\gamma=6$ mod $D=13$",
        ha="center",
        color=GOLD,
        fontsize=8.5,
        style="italic",
    )

    fig.suptitle(
        r"Quotient ring primer:  $\mathbb{Z}[Y]/(Y^5-2)$ is a 5-dim $\mathbb{Z}$-module "
        r"where $Y^5$ is rewritten as $2$.  Adding $Y^8=3$ pins $Y$ to $\gamma=6\;(\mathrm{mod}\;13)$.",
        color=AX,
        fontsize=10,
        y=1.02,
    )
    plt.tight_layout()
    save(fig, "fig_quotient_ring_clock")


# ── P6: fig_extension_twist — sheared vs orthogonal lattice  (§3 primer) ─────


def fig_extension_twist():
    """2D picture: non-split (sheared lattice) vs split (direct sum).
    Uses concrete numbers from row (5,3): rho=23, D=5, rho mod D = 3."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6.0), facecolor=BG)
    for ax in (ax1, ax2):
        _dark(fig, ax)

    def draw_lattice(ax, shear, title, color_main, label_pts=True, extra_text=""):
        lim = 3.2
        ax.set_xlim(-lim, lim)
        ax.set_ylim(-lim, lim)
        ax.set_aspect("equal")
        ax.set_title(title, color=color_main, fontsize=10, pad=6)
        ax.set_xlabel(r"$\mathbb{Z}_{3^u}$ direction", color=AX, fontsize=9.5)
        ax.set_ylabel(r"$\mathbb{Z}_{2^n}$ direction", color=AX, fontsize=9.5)

        # Basis vectors
        e1 = np.array([1, 0])
        e2 = np.array([shear, 1])

        # Draw grid lines
        for i in range(-3, 4):
            for j in range(-3, 4):
                p = i * e1 + j * e2
                # dot
                col = color_main if (i == 0 and j == 0) else GREY
                sz = 60 if (i == 0 and j == 0) else 20
                ax.scatter(*p, s=sz, color=col, zorder=4, alpha=0.7)

        # Grid segments
        for i in range(-3, 4):
            pts_h = [i * e1 + j * e2 for j in range(-3, 4)]
            xs_ = [p[0] for p in pts_h]
            ys_ = [p[1] for p in pts_h]
            ax.plot(xs_, ys_, color=GRID, lw=0.7, alpha=0.6)
        for j in range(-3, 4):
            pts_v = [i * e1 + j * e2 for i in range(-3, 4)]
            xs_ = [p[0] for p in pts_v]
            ys_ = [p[1] for p in pts_v]
            ax.plot(xs_, ys_, color=GRID, lw=0.7, alpha=0.6)

        # Basis vectors as arrows
        ax.annotate(
            "", xy=tuple(e1), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.0, mutation_scale=14)
        )
        ax.annotate(
            "", xy=tuple(e2), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.0, mutation_scale=14)
        )
        ax.text(e1[0] + 0.08, e1[1] + 0.12, r"$e_1$", color=TEAL, fontsize=10, fontweight="bold")
        ax.text(e2[0] + 0.08, e2[1] + 0.12, r"$e_2$", color=RED, fontsize=10, fontweight="bold")

        if extra_text:
            ax.text(0, -lim + 0.35, extra_text, ha="center", color=GOLD, fontsize=9, style="italic")

    # Left: non-split (shear = ρ mod D = 3)
    draw_lattice(
        ax1,
        shear=0.6,
        title=r"Non-split:  $\rho(w)\not\equiv0\;(\mathrm{mod}\;D)$",
        color_main=RED,
        extra_text=r"Row $(5,3)$: $\rho=23$, $\rho\,\mathrm{mod}\,5=3$"
        r"  — grid is sheared by $3/5$",
    )
    ax1.text(
        0,
        -2.7,
        r"$e_2=(\rho/D)\,e_1+e_2^{\mathrm{free}}$  — no integer splitting",
        ha="center",
        color=RED,
        fontsize=8.5,
    )

    # Right: split (shear = 0, direct product)
    draw_lattice(
        ax2,
        shear=0.0,
        title=r"Split:  $D\mid\rho(w)$",
        color_main=GREEN,
        extra_text=r"$\rho(w)\equiv0\;(\mathrm{mod}\;D)$  — grid is orthogonal",
    )
    ax2.text(
        0,
        -2.7,
        r"$e_1,e_2$ orthogonal:  $\mathbb{Z}_{3^u}\oplus\mathbb{Z}_{2^n}$",
        ha="center",
        color=GREEN,
        fontsize=8.5,
    )

    fig.suptitle(
        r"Monodromy extension primer  (RE-R2):  "
        r"the off-diagonal entry $\rho(w)$ shears the lattice."
        "\n"
        r"$D\mid\rho(w)$  $\Leftrightarrow$  lattice unshears by an integer conjugation"
        r"  $\Leftrightarrow$  direct-product structure  $\Leftrightarrow$  admissible.",
        color=AX,
        fontsize=10,
        y=1.03,
    )
    plt.tight_layout()
    save(fig, "fig_extension_twist")


# ── P7: fig_gap_recurrence_tree — timeline + forcing (§9 primer) ─────────────


def fig_gap_recurrence_tree():
    """Horizontal timeline for (8,5,3) Example 3.6.
    Q=2+X^2-X^4; in temporal order: t=0 (q=2), t=1 (q=0), t=2 (q=0),
    t=3 (q=-1), t=4 (q=1).
    Wait — let me recalculate. Q = [2,0,1,0,-1] at powers [0,1,2,3,4].
    rt = (0,3,1,4,2) so q_t = Q[rt[t]]:
      t=0: Q[0]=2, t=1: Q[3]=0, t=2: Q[1]=0, t=3: Q[4]=-1, t=4: Q[2]=1.
    Zero run: t=1,2 (length 2).
    """
    n, u = N8, U8
    H, M, d, Q, K = bdata(n, u, L_ex)
    rt, _ = res_perm(n, u)  # (0,3,1,4,2)
    qt = [Q[rt[t]] for t in range(u)]  # (2,0,0,-1,1)

    fig, ax = fig_ax(12, 5.5)
    ax.axis("off")
    ax.set_xlim(-0.5, 11.5)
    ax.set_ylim(-1.0, 4.5)

    ax.set_title(
        r"Gap divisibility primer  (Lemma 5.3)  —  $(8,5,3)$, $Q=2+X^2-X^4$"
        "\n"
        r"Temporal $q_t=[X^{r_t}]Q$: occupied sources force 3-power divisibility on repayment coefficients",
        color=AX,
        fontsize=10,
        pad=8,
    )

    # Timeline positions
    tx = [1.5 + 2.0 * t for t in range(u)]
    ty_main = 2.6

    # Draw timeline rail
    ax.plot([tx[0] - 0.6, tx[-1] + 0.6], [ty_main, ty_main], color=GREY, lw=1.5, alpha=0.7)

    # Node colors
    node_cols = []
    for q in qt:
        if q > 0:
            node_cols.append(GREEN)
        elif q < 0:
            node_cols.append(RED)
        else:
            node_cols.append(GREY)

    # Draw nodes
    for t in range(u):
        col = node_cols[t]
        is_occ = qt[t] != 0
        sz = 420 if is_occ else 280
        ax.scatter(tx[t], ty_main, s=sz, color=col, zorder=5, edgecolors=BG, linewidths=1.5, alpha=0.9)
        # q_t label above node
        lab = f"$q_{t}={qt[t]}$"
        ax.text(
            tx[t],
            ty_main + 0.55,
            lab,
            ha="center",
            va="bottom",
            color=col,
            fontsize=10,
            fontweight="bold" if is_occ else "normal",
        )
        # t label below
        ax.text(tx[t], ty_main - 0.45, f"$t={t}$\n$r_t={rt[t]}$", ha="center", va="top", color=AX, fontsize=8.5)

    # Highlight zero run t=1,2
    x_z0 = tx[1] - 0.45
    x_z1 = tx[2] + 0.45
    ax.axvspan(x_z0, x_z1, ymin=0.35, ymax=0.75, color=GOLD, alpha=0.12)
    ax.annotate(
        "",
        xy=(x_z1, ty_main + 0.12),
        xytext=(x_z0, ty_main + 0.12),
        arrowprops=dict(arrowstyle="<->", color=GOLD, lw=2.0, mutation_scale=12),
    )
    ax.text(
        (tx[1] + tx[2]) / 2,
        ty_main + 0.88,
        r"zero run  $\ell=2$",
        ha="center",
        color=GOLD,
        fontsize=10,
        fontweight="bold",
    )

    # Forcing arrows: the zero run forces 3^ℓ | η at the preceding occupied source
    ax.annotate(
        "",
        xy=(tx[0], ty_main - 0.62),
        xytext=((tx[1] + tx[2]) / 2, ty_main - 0.62),
        arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.8, mutation_scale=13, connectionstyle="arc3,rad=0.0"),
    )
    ax.text(
        (tx[0] + (tx[1] + tx[2]) / 2) / 2,
        ty_main - 1.0,
        r"$3^2\mid\eta_0$  (recurrence forces $3^\ell$ divisibility)",
        ha="center",
        color=TEAL,
        fontsize=9.5,
        fontweight="bold",
    )

    # Recurrence annotation on right
    ax.text(10.5, ty_main + 1.8, r"Recurrence at zero source $t=1$:", ha="left", color=GREY, fontsize=9)
    ax.text(10.5, ty_main + 1.35, r"$2^{1+a_1}\eta_2 - 3\eta_1 = q_1 = 0$", ha="left", color=GREY, fontsize=9)
    ax.text(10.5, ty_main + 0.90, r"$\Rightarrow$  $3\mid\eta_1$", ha="left", color=TEAL, fontsize=9)
    ax.text(
        10.5,
        ty_main + 0.45,
        r"Similarly at $t=2$: $3\mid\eta_1\Rightarrow3^2\mid\eta_0$",
        ha="left",
        color=TEAL,
        fontsize=9,
    )

    # Lemma annotation
    ax.text(
        6,
        -0.7,
        r"Lemma 5.3: a run of $\ell$ consecutive zero sources forces $3^\ell\mid\eta$"
        r" at the preceding occupied source,",
        ha="center",
        color=GREY,
        fontsize=8.5,
        style="italic",
    )
    ax.text(
        6,
        -0.95,
        r"building the $\|B\|_p$ lower bound in Thm 5.1",
        ha="center",
        color=GREY,
        fontsize=8.5,
        style="italic",
    )

    save(fig, "fig_gap_recurrence_tree")


# ── P8: fig_weighted_lattice — weighted lattice + coset  (§5 primer) ─────────


def fig_weighted_lattice():
    """2D picture (u=2) of the weighted lattice Λ_L = diag(2^{-L}) Z^2.
    Two cases: L=(0,0) (standard Z^2) and L=(0,1) (y-axis is half-integer)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6.0), facecolor=BG)
    for ax in (ax1, ax2):
        _dark(fig, ax)

    def draw_lat(ax, Ly, title, color_lat, note=""):
        lim = 2.8
        Ly_scale = 2 ** (-Ly)  # y step size

        ax.set_xlim(-lim, lim)
        ax.set_ylim(-lim, lim)
        ax.set_aspect("equal")
        ax.set_title(title, color=color_lat, fontsize=10, pad=6)
        ax.set_xlabel(r"$y_0$ (integer steps)", color=AX, fontsize=9.5)
        ax.set_ylabel(r"$y_1$ (step = $2^{-L_1}$)", color=AX, fontsize=9.5)

        # Grid
        x_vals = [i for i in range(-3, 4)]
        y_vals = [
            j * Ly_scale
            for j in range(-int(lim / Ly_scale) - 1, int(lim / Ly_scale) + 2)
            if abs(j * Ly_scale) <= lim + 0.05
        ]

        for x in x_vals:
            ax.plot([x, x], [-lim, lim], color=color_lat, lw=0.6, alpha=0.35)
        for y in y_vals:
            ax.plot([-lim, lim], [y, y], color=color_lat, lw=0.6, alpha=0.35)

        # Lattice points
        for x in x_vals:
            for y in y_vals:
                ax.scatter(x, y, s=55, color=color_lat, zorder=4, alpha=0.7)

        # Highlight the origin and a few special points
        ax.scatter(0, 0, s=220, color=GOLD, zorder=6, edgecolors=BG, linewidths=1.5)
        ax.text(0.12, 0.12, "$(0,0)$", color=GOLD, fontsize=9)

        # Basis vectors
        ax.annotate(
            "", xy=(1, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.0, mutation_scale=13)
        )
        ax.annotate(
            "", xy=(0, Ly_scale), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.0, mutation_scale=13)
        )
        ax.text(1.08, 0.08, r"$e_0$", color=TEAL, fontsize=10, fontweight="bold")
        ax.text(0.10, Ly_scale + 0.08, r"$e_1=2^{-L_1}$", color=RED, fontsize=10, fontweight="bold")

        if note:
            ax.text(0, -lim + 0.4, note, ha="center", color=GREY, fontsize=8.5, style="italic")

    draw_lat(
        ax1,
        Ly=0,
        title=r"$L=(0,0)$:  $\Lambda_L=\mathbb{Z}^2$ (standard)",
        color_lat=BLUE,
        note=r"Both axes have integer steps; $2^{L_t}y_t\in\mathbb{Z}$ trivially",
    )

    draw_lat(
        ax2,
        Ly=1,
        title=r"$L=(0,1)$:  $\Lambda_L$ finer in $y_1$-direction",
        color_lat=GREEN,
        note=r"$y_1$ must be a half-integer: $2^1 y_1\in\mathbb{Z}$",
    )

    # Coset annotation on ax2
    ax2.text(
        0, 2.35, r"Coset representative: $2^{-L}=(1,\,1/2)$", ha="center", color=GOLD, fontsize=9.5, fontweight="bold"
    )
    ax2.text(
        0,
        1.95,
        r"$[2^{-L}]\in\Lambda_L/\mathcal{G}_a\Lambda_L$  — bridge gauge class",
        ha="center",
        color=GOLD,
        fontsize=9,
    )
    ax2.scatter(1, 0.5, s=280, color=GOLD, zorder=7, edgecolors=BG, linewidths=1.5)
    ax2.text(1.12, 0.60, r"$(1,\frac{1}{2})$", color=GOLD, fontsize=9.5)

    fig.suptitle(
        r"Weighted lattice primer  (RE-R5):  "
        r"$\Lambda_L=\{y\in\mathbb{Q}^u : 2^{L_t}y_t\in\mathbb{Z}\;\forall\,t\}$."
        "\n"
        r"Taller bridge ($L_t>0$) → finer $y_t$ step → lattice is larger in that coordinate."
        r"  The bridge gauge class $[2^{-L}]$ encodes which coset $F(L)$ occupies.",
        color=AX,
        fontsize=10,
        y=1.03,
    )
    plt.tight_layout()
    save(fig, "fig_weighted_lattice")


# ─────────────────────────────────────────────────────────────────────────────
# Registry and CLI
# ─────────────────────────────────────────────────────────────────────────────

ACTIVE_FIGURES = {
    "fig_mechanical_bridge": fig_mechanical_bridge,
    "fig01": fig01,
    "fig02": fig02,
    "fig03": fig03,
    "fig04": fig04,
    "fig05": fig05,
    "fig06": fig06,
    "fig07": fig07,
    "fig08": fig08,
    "fig09": fig09,
    "fig10": fig10,
    "fig11": fig11,
    "fig12": fig12,
    "fig_rt_two_boundary": fig_rt_two_boundary,
    "fig_inner_outer_repayment": fig_inner_outer_repayment,
}

# Retained for drafting provenance and explicit regeneration. These images are
# no longer embedded in the explainer, so a default run does not rebuild them.
LEGACY_FIGURES = {
    "fig_height_to_poly": fig_height_to_poly,
    "fig_snf_steps": fig_snf_steps,
    "fig_2adic_depth": fig_2adic_depth,
    "fig_sheet_necklace": fig_sheet_necklace,
    "fig_quotient_ring_clock": fig_quotient_ring_clock,
    "fig_extension_twist": fig_extension_twist,
    "fig_gap_recurrence_tree": fig_gap_recurrence_tree,
    "fig_weighted_lattice": fig_weighted_lattice,
}

# Kept as the public CLI registry name so existing commands remain valid.
FIGURES = {**ACTIVE_FIGURES, **LEGACY_FIGURES}

if __name__ == "__main__":
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(ACTIVE_FIGURES)
    unknown = [t for t in targets if t not in FIGURES]
    if unknown:
        print(f"Unknown figures: {unknown}")
        print(f"Available: {list(FIGURES)}")
        sys.exit(1)
    for name in targets:
        print(f"generating {name}...")
        FIGURES[name]()
    print(f"\nDone — {len(targets)} figure(s) in {OUTDIR}")
