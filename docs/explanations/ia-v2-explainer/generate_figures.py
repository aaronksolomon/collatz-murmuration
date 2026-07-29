#!/usr/bin/env python3
"""
IA V2 Explainer — Figure Generator (reset 2026-07-26)

12 figures:
  Part I  (RE §§2-6):    fig01 arc_overview, fig02 cokernel_matrix,
                          fig03 monodromy_splitting, fig04 knight_orbit,
                          fig05 lifted_height, fig06 five_faces
  Part II (poly §§7-10): fig07 boundary_polynomial, fig08 repayment_circuit,
                          fig09 gap_complexity, fig10 exclusions
  Part III (RT §§11-14): fig11 multisheet_ring, fig12 proof_roadmap

Usage:
  python generate_figures.py                    # all 12
  python generate_figures.py fig04              # single
  python generate_figures.py fig04 fig07 fig12  # subset
"""

import sys
from math import floor, sqrt, log
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# ── Output directory ──────────────────────────────────────────────────────────
OUTDIR = Path(__file__).parent / "figures"
OUTDIR.mkdir(exist_ok=True)

# ── Dark theme constants ──────────────────────────────────────────────────────
BG    = "#070707"
AX    = "white"
GRID  = "#2a2a2a"
BLUE  = "#7ec8e3"
GREEN = "#98c379"
RED   = "#e06c75"
GOLD  = "#e5c07b"
PURP  = "#c678dd"
TEAL  = "#56b6c2"
ORNG  = "#d19a66"
GREY  = "#5c6370"
DPI   = 150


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
    f, axs = plt.subplots(r, c, figsize=(w, h), facecolor=BG,
                          squeeze=squeeze, **kw)
    for a in (axs.flat if hasattr(axs, "flat") else [axs]):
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


# ── Diagram drawing helpers ───────────────────────────────────────────────────

def draw_box(ax, cx, cy, w, h, label, sublabel="", ec=BLUE, fs=9, lw=1.3,
             dashed=False):
    ls = (0, (4, 2)) if dashed else "solid"
    r = FancyBboxPatch((cx - w/2, cy - h/2), w, h,
                       boxstyle="round,pad=0.05",
                       linewidth=lw, edgecolor=ec, facecolor=BG, linestyle=ls)
    ax.add_patch(r)
    dy = 0.07 if sublabel else 0
    ax.text(cx, cy + dy, label, ha="center", va="center",
            color=ec, fontsize=fs, fontweight="bold")
    if sublabel:
        ax.text(cx, cy - 0.09, sublabel, ha="center", va="center",
                color=GREY, fontsize=fs - 1, style="italic")


def draw_arr(ax, x0, y0, x1, y1, c=AX, lw=1.1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=c, lw=lw,
                                mutation_scale=11))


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

N8, U8, Z8, D8, GAM8 = 8, 5, 3, 13, 6   # (8,5,3): γ=6, 6^5≡2, 6^8≡3 (mod 13)
L_ex = (0, 0, 1, 0, 1)                   # Example 3.6 bridge, t=0..4

N5, U5, Z5, D5 = 5, 3, 2, 5              # (5,3)
N6, U6, Z6, D6 = 6, 2, 4, 55             # (6,2): d=2, D0=5, S2=11


# ─────────────────────────────────────────────────────────────────────────────
# fig01 — Arc overview
# ─────────────────────────────────────────────────────────────────────────────

def fig01():
    fig, ax = plt.subplots(figsize=(14, 8.5), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9)

    ax.text(7, 8.65, "IA V2 Explainer — Proof Arc Overview",
            ha="center", color=AX, fontsize=12, fontweight="bold")

    # Column headers
    for cx, txt, c in [(2.0, "V1 Serial Obstructions", GREY),
                       (6.0, "Resonant Extension (RE)", GOLD),
                       (10.5, "Part II / Part III", GREEN)]:
        ax.text(cx, 7.85, txt, ha="center", color=c,
                fontsize=8.5, style="italic")

    # ── V1 boxes ──────────────────────────────────────────────────
    v1_items = ["AB Mechanical\nNecklace",
                "Carry/Corridor\nMismatch",
                "Triangular Address\n& Itineraries",
                "Shadow\nDecomposition",
                "Selector Phase"]
    v1_ys = [7.1, 6.1, 5.1, 4.1, 3.1]
    for lbl, y in zip(v1_items, v1_ys):
        draw_box(ax, 2.0, y, 2.6, 0.65, lbl, ec=GREY, fs=7.5)
    for y in v1_ys:
        draw_arr(ax, 3.35, y, 4.55, 4.8, c=GREY)

    # ── RE column ─────────────────────────────────────────────────
    draw_box(ax, 6.0, 6.5, 2.8, 0.75,
             r"$\mathfrak{o}(w)\in\mathrm{coker}\,A_w$",
             "one obstruction class", ec=GOLD, fs=8.5)

    re_items = [("RE-R1", r"coker $\cong\mathbb{Z}/D\mathbb{Z}$"),
                ("RE-R2", "monodromy splitting"),
                ("RE-R4", "Knight toric ring"),
                ("RE-R5", "bridge gauge"),
                ("RE-R6", "five equivalent faces")]
    re_ys = [5.6, 4.85, 4.1, 3.35, 2.6]
    for (lab, desc), y in zip(re_items, re_ys):
        draw_box(ax, 6.0, y, 2.8, 0.55, f"{lab}:  {desc}", ec=GOLD, fs=7.5)
    draw_arr(ax, 6.0, 6.1, 6.0, 5.88)
    for i in range(len(re_ys) - 1):
        draw_arr(ax, 6.0, re_ys[i] - 0.28, 6.0, re_ys[i + 1] + 0.28)

    # Forks to Part II and III
    draw_arr(ax, 7.45, 5.5, 8.3, 6.7, c=GREEN)
    draw_arr(ax, 7.45, 3.5, 8.3, 2.5, c=PURP)

    # ── Part II ───────────────────────────────────────────────────
    ax.text(10.5, 7.85, "Part II — Polynomial Realization",
            ha="center", color=GREEN, fontsize=8.5, style="italic")
    p2 = [(r"Boundary poly $Q_L^\partial$", "primitive, support=$K$"),
          ("Integral factorization",
           r"$Q=\mathfrak{r}_{n,u}B$ in $\mathcal{A}$"),
          ("Gap packing bound",
           r"$K\geq\sqrt{\log_2 3}\,\sqrt{u}$"),
          ("Low-rank exclusions", "zero bridge, singletons")]
    p2_ys = [6.9, 6.05, 5.2, 4.35]
    for (lbl, sub), y in zip(p2, p2_ys):
        draw_box(ax, 10.5, y, 3.2, 0.65, lbl, sub, ec=GREEN, fs=7.5)
    for i in range(len(p2_ys) - 1):
        draw_arr(ax, 10.5, p2_ys[i] - 0.33,
                 10.5, p2_ys[i + 1] + 0.33)

    # ── Part III ──────────────────────────────────────────────────
    ax.text(10.5, 3.3, "Part III — Resonant Transfer (RT)",
            ha="center", color=PURP, fontsize=8.5, style="italic")
    p3 = [(r"Twisted-sheet ring $\mathcal{K}_d$",
           r"all rows, $d=\gcd(n,u)$"),
          ("Inner-outer repayment",
           r"$hW=D$ in $\mathcal{K}_d$"),
          ("Two-boundary complex", "split exact sequence")]
    p3_ys = [2.7, 1.9, 1.1]
    for (lbl, sub), y in zip(p3, p3_ys):
        draw_box(ax, 10.5, y, 3.2, 0.60, lbl, sub, ec=PURP, fs=7.5)
    for i in range(len(p3_ys) - 1):
        draw_arr(ax, 10.5, p3_ys[i] - 0.30,
                 10.5, p3_ys[i + 1] + 0.30)

    ax.text(7, 0.35,
            r"V1 approaches are not independent barriers "
            r"— they are coordinates of $\mathfrak{o}(w)$",
            ha="center", color=GREY, fontsize=8.5, style="italic")

    save(fig, "fig01_arc_overview")


# ─────────────────────────────────────────────────────────────────────────────
# fig02 — Cokernel matrix for (5,3) mechanical word  w=(1,1,0,1,0)
# ─────────────────────────────────────────────────────────────────────────────

def fig02():
    w = [1, 1, 0, 1, 0]   # mechanical word for (5,3)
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
        color=AX, fontsize=10, pad=8)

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
                rect = FancyBboxPatch((cx - cw/2 + 0.04,
                                       cy - ch/2 + 0.04),
                                      cw - 0.08, ch - 0.08,
                                      boxstyle="round,pad=0.03",
                                      lw=0.9, edgecolor=col, facecolor=BG)
                ax.add_patch(rect)
                ax.text(cx, cy, str(val), ha="center", va="center",
                        color=col, fontsize=11.5, fontweight="bold")
            else:
                ax.text(cx, cy, "0", ha="center", va="center",
                        color=GREY, fontsize=10.5, alpha=0.35)

    for k, lbl in enumerate(col_labels):
        ax.text(x0 + k * cw + cw / 2, y0 + n * ch + 0.08,
                lbl, ha="center", va="bottom", color=AX, fontsize=10.5)
    for j, lbl in enumerate(row_labels):
        cy = y0 + (n - 1 - j) * ch + ch / 2
        ax.text(x0 - 0.15, cy, lbl,
                ha="right", va="center", color=AX, fontsize=10)

    # Source vector  w = (1,1,0,1,0)
    bx = x0 + n * cw + 0.7
    ax.text(bx, y0 + n * ch + 0.08, r"$\mathbf{w}$",
            ha="center", va="bottom", color=GOLD, fontsize=10.5)
    for j in range(n):
        cy = y0 + (n - 1 - j) * ch + ch / 2
        ax.text(bx, cy, str(w[j]), ha="center", va="center",
                color=GOLD, fontsize=11.5, fontweight="bold")

    # Bottom annotations
    ax.text(x0 + n * cw / 2, -0.12,
            r"$\det A_w = -(2^n - 3^u) = -D = -5$,  "
            r"$\mathrm{SNF}=\mathrm{diag}(1,1,1,1,5)$,  "
            r"$\mathrm{coker}\,A_w\cong\mathbb{Z}/5\mathbb{Z}$",
            ha="center", color=AX, fontsize=9.5)
    ax.text(x0 + n * cw / 2, -0.42,
            r"Class $\mathfrak{o}(w)=[\mathbf{w}]$ is nonzero: "
            r"$\rho(w)=23$,  $23\,\mathrm{mod}\,5=3\neq0$",
            ha="center", color=GREY, fontsize=9)

    # Color legend (compact, upper left of right panel)
    for xleg, lbl, col in [(6.2, r"$-3$: odd", RED),
                            (7.1, r"$-1$: even", TEAL),
                            (8.0, r"$+2$: shift", GREEN)]:
        ax.add_patch(FancyBboxPatch((xleg - 0.42, 5.18), 0.84, 0.40,
                                    boxstyle="round,pad=0.03",
                                    lw=0.8, edgecolor=col, facecolor=BG))
        ax.text(xleg, 5.38, lbl, ha="center", va="center",
                color=col, fontsize=8)

    # ── Coset strip: the 5 cosets of coker A_w ──────────────────────
    cx_c, bw_c, bh_c = 7.5, 3.2, 0.52
    ax.text(cx_c, 4.70,
            r"$\mathrm{coker}\,A_w \cong \mathbb{Z}/5\mathbb{Z}$",
            ha="center", color=AX, fontsize=9.5, fontweight="bold")
    ax.text(cx_c, 4.37,
            r"five cosets  —  $[0]$ = admissible",
            ha="center", color=GREY, fontsize=8.5, style="italic")

    coset_ys    = [3.80, 3.10, 2.40, 1.70, 1.00]
    coset_lbls  = [r"$[0]$", r"$[1]$", r"$[2]$", r"$[3]$", r"$[4]$"]
    coset_cols  = [GREEN,    GREY,     GREY,     RED,       GREY   ]
    coset_notes = [
        r"$\equiv0\;\Rightarrow$ admissible",
        r"$\equiv1$",
        r"$\equiv2$",
        r"$\equiv3$  $\leftarrow[\mathbf{w}]$",
        r"$\equiv4$",
    ]
    for k, (cy, lbl, col, note) in enumerate(
            zip(coset_ys, coset_lbls, coset_cols, coset_notes)):
        lw_c = 2.0 if k == 3 else (1.5 if k == 0 else 0.8)
        ax.add_patch(FancyBboxPatch(
            (cx_c - bw_c/2, cy - bh_c/2), bw_c, bh_c,
            boxstyle="round,pad=0.04", lw=lw_c,
            edgecolor=col, facecolor=BG))
        ax.text(cx_c - 1.2, cy, lbl,
                ha="center", va="center",
                color=col, fontsize=12, fontweight="bold")
        ax.text(cx_c - 0.55, cy, note,
                ha="left", va="center", color=col, fontsize=8.5)

    # Thin vertical separator between matrix and coset strip
    ax.plot([6.0, 6.0], [0.3, 4.55], color=GRID, lw=0.9, alpha=0.55)
    # Arrow from w vector to class [3] box, indicating which class [w] lands in
    ax.annotate("", xy=(cx_c - bw_c/2 - 0.08, 1.70),
                xytext=(bx + 0.28, 1.70),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.4,
                                mutation_scale=11))

    save(fig, "fig02_cokernel_matrix")


# ─────────────────────────────────────────────────────────────────────────────
# fig03 — Monodromy splitting (schematic, two panels)
# ─────────────────────────────────────────────────────────────────────────────

def fig03():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.5), facecolor=BG)
    for ax in (ax1, ax2):
        blank(fig, ax)
        ax.set_xlim(0, 6)
        ax.set_ylim(0, 5.5)

    def seq(ax, items, y, cols):
        xs = np.linspace(0.4, 5.6, len(items))
        for x, txt, col in zip(xs, items, cols):
            ax.text(x, y, txt, ha="center", va="center",
                    color=col, fontsize=12)
        for i in range(len(xs) - 1):
            draw_arr(ax, xs[i] + 0.25, y, xs[i + 1] - 0.25, y)

    # ── Left: non-split ───────────────────────────────────────────
    ax1.text(3, 5.1, r"Non-split: $D\not\mid\rho(w)$",
             ha="center", color=RED, fontsize=10, fontweight="bold")

    seq(ax1,
        ["$0$", r"$\mathbb{Z}_{3^u}$",
         r"$(\mathbb{Z}^2,M_w)$", r"$\mathbb{Z}_{2^n}$", "$0$"],
        3.8, [AX, TEAL, GOLD, BLUE, AX])

    ax1.text(3.0, 3.0, r"$M_w$ triangular: diag $=3^u,\,2^n$",
             ha="center", color=GOLD, fontsize=10)
    ax1.text(3.0, 2.5, r"off-diag $=\rho(w)\not\equiv 0\;(\mathrm{mod}\;D)$",
             ha="center", color=GOLD, fontsize=10)
    ax1.annotate(r"$\rho(w)\neq0\,\mathrm{mod}\,D$",
                 xy=(3.38, 2.85), xytext=(4.3, 2.35),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.1),
                 color=RED, fontsize=9.5)
    ax1.text(3, 1.6,
             r"extension class $\rho(w)\,\mathrm{mod}\,D\,\neq 0$",
             ha="center", color=RED, fontsize=10)
    ax1.text(3, 1.0,
             r"$\Rightarrow$ NO integer cycle for this word",
             ha="center", color=GREY, fontsize=9, style="italic")

    # ── Right: split ─────────────────────────────────────────────
    ax2.text(3, 5.1, r"Split: $D\mid\rho(w)$",
             ha="center", color=GREEN, fontsize=10, fontweight="bold")

    seq(ax2,
        ["$0$", r"$\mathbb{Z}_{3^u}$",
         r"$\mathbb{Z}_{3^u}\oplus\mathbb{Z}_{2^n}$",
         r"$\mathbb{Z}_{2^n}$", "$0$"],
        3.8, [AX, TEAL, GREEN, BLUE, AX])

    ax2.text(3.0, 2.8,
             r"$U_x^{-1}M_wU_x = \mathrm{diag}(3^u,\,2^n)$",
             ha="center", color=GREEN, fontsize=11)
    ax2.text(3.0, 1.8,
             r"splitting parameter $x=\rho(w)/D\in\mathbb{Z}$",
             ha="center", color=GREEN, fontsize=10)
    ax2.text(3.0, 1.2,
             r"$U_x$ upper-triangular unipotent, $x=\rho(w)/D\in\mathbb{Z}$",
             ha="center", color=GREY, fontsize=9)
    ax2.text(3.0, 0.55,
             r"$\Rightarrow$ integer admissible: orbit exists",
             ha="center", color=GREEN, fontsize=9.5, style="italic")

    # Divider
    fig.add_artist(plt.Line2D([0.5, 0.5], [0.04, 0.95],
                               color=GREY, lw=1, transform=fig.transFigure))
    fig.suptitle(
        r"Integral splitting of triangular monodromy  (RE-R2):"
        r"  $D\mid\rho(w)$ $\Leftrightarrow$ $M_w$ splits by integral unipotent conjugacy",
        color=AX, fontsize=10, y=1.01)

    save(fig, "fig03_monodromy_splitting")


# ─────────────────────────────────────────────────────────────────────────────
# fig04 — Knight orbit: powers of γ=6 mod 13  for (8,5,3)
# ─────────────────────────────────────────────────────────────────────────────

def fig04():
    D, gam, n, u = D8, GAM8, N8, U8
    order = 12   # φ(13)=12, gam=6 is a primitive root

    pows = [(gam ** k) % D for k in range(order)]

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
    ax.plot(R * np.cos(theta), R * np.sin(theta),
            color=GREY, lw=0.5, alpha=0.5)

    for k in range(order):
        x, y = xs[k], ys[k]
        special = k in (u, n)   # k==5 → value 2;  k==8 → value 3
        nc = BLUE if k == u else (ORNG if k == n else GREY)
        sz = 300 if special else (180 if k == 0 else 100)
        ax.scatter(x, y, s=sz, color=nc, zorder=4, alpha=0.9)

        # Value label outside circle
        lr = R + 0.24
        ax.text(lr * np.cos(angles[k]), lr * np.sin(angles[k]),
                str(pows[k]),
                ha="center", va="center", color=nc,
                fontsize=10 if special else 8.5,
                fontweight="bold" if special else "normal")

        # Exponent label inside circle
        ir = R - 0.24
        ax.text(ir * np.cos(angles[k]), ir * np.sin(angles[k]),
                f"$\\gamma^{{{k}}}$",
                ha="center", va="center", color=GREY, fontsize=7)

    # Radial arrows from centre to highlighted nodes
    for k, col, lbl in [(u, BLUE, r"$\gamma^u=\gamma^5\equiv 2$"),
                         (n, ORNG, r"$\gamma^n=\gamma^8\equiv 3$")]:
        x, y = xs[k] * 0.85, ys[k] * 0.85
        ax.annotate("", xy=(x, y), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=col,
                                    lw=1.6, mutation_scale=14))
        mx = xs[k] * 0.45
        my = ys[k] * 0.45
        ha_ = "left" if xs[k] > 0 else "right"
        ax.text(mx + (0.06 if xs[k] > 0 else -0.06),
                my + (0.06 if ys[k] > 0 else -0.06),
                lbl, ha=ha_, va="center", color=col, fontsize=9.5)

    ax.text(0, 0, r"$\mathbb{Z}/13\mathbb{Z}$",
            ha="center", va="center", color=AX, fontsize=9.5, alpha=0.4)

    ax.set_title(
        r"Knight unit $\gamma=6$ in $\mathbb{Z}/13\mathbb{Z}$,"
        r"  row $(8,5,3)$,  $D=13$"
        "\n"
        r"Bezout: $5s-8k=1$,  $(s,k)=(5,3)$  "
        r"$\Rightarrow$  $\gamma=2^5\cdot3^{-3}\equiv6\;(\mathrm{mod}\;13)$"
        "\n"
        r"$6^5\equiv2$ (blue),  $6^8\equiv3$ (orange)  — "
        r"$\mathcal{K}_{8,5}\cong\mathbb{Z}/13\mathbb{Z}$  (RE-R4)",
        color=AX, fontsize=9, pad=8)

    save(fig, "fig04_knight_orbit")


# ─────────────────────────────────────────────────────────────────────────────
# fig05 — Lifted height  h_t = r_t + u*L_t   for (8,5,3) Example 3.6
# ─────────────────────────────────────────────────────────────────────────────

def fig05():
    n, u = N8, U8
    L = L_ex
    rt, _ = res_perm(n, u)   # (0,3,1,4,2)

    h_mech   = list(rt)
    h_bridge = [rt[t] + u * L[t] for t in range(u)]
    ts = list(range(u))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.5),
                                    facecolor=BG, sharey=False)
    for ax in (ax1, ax2):
        _dark(fig, ax)

    def bar_panel(ax, hs, cols, title):
        bars = ax.bar(ts, hs, color=cols, width=0.55, zorder=3,
                      linewidth=0.8, edgecolor=BG)
        ax.set_xticks(ts)
        ax.set_xticklabels([f"$t={t}$" for t in ts], color=AX, fontsize=9)
        ax.set_ylabel(r"$\mathfrak{h}_t$", color=AX, fontsize=11)
        ax.set_xlabel("odd step $t$", color=AX, fontsize=10)
        ax.set_title(title, color=AX, fontsize=9.5, pad=6)
        ax.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
        for bar, h in zip(bars, hs):
            ax.text(bar.get_x() + bar.get_width() / 2, h + 0.10,
                    str(h), ha="center", va="bottom", color=AX, fontsize=9)

    bar_panel(ax1, h_mech,
              [GREY] * u,
              r"Mechanical  ($L=\mathbf{0}$):  $\mathfrak{h}_t = r_t$")
    bar_panel(ax2, h_bridge,
              [GREEN if L[t] > 0 else BLUE for t in range(u)],
              r"Example 3.6  ($L=(0,0,1,0,1)$):"
              "\n"
              r"$\mathfrak{h}_t = r_t + 5L_t$")

    # Annotate the lifted steps
    for t in range(u):
        if L[t] > 0:
            ax2.annotate("", xy=(t, h_bridge[t] - 0.12), xytext=(t, rt[t] + 0.12),
                         arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.3))
            ax2.text(t + 0.32, (h_bridge[t] + rt[t]) / 2,
                     f"+{u * L[t]}", color=GOLD, fontsize=8.5)

    for t in range(u):
        ax1.text(t, -0.35, f"$r_{t}={rt[t]}$",
                 ha="center", va="top", color=GREY, fontsize=8)

    ymax = max(h_bridge) + 1.2
    ax1.set_ylim(-0.6, ymax)
    ax2.set_ylim(-0.6, ymax)

    fig.suptitle(
        r"Lifted determinant height  $\mathfrak{h}_t=r_t+uL_t$,"
        r"  row $(8,5,3)$,  $r_t=3t\,\mathrm{mod}\,5$  (RE-R3)",
        color=AX, fontsize=10.5, y=1.01)
    plt.tight_layout()
    save(fig, "fig05_lifted_height")


# ─────────────────────────────────────────────────────────────────────────────
# fig06 — Five equivalent faces of o(w)
# ─────────────────────────────────────────────────────────────────────────────

def fig06():
    fig, ax = plt.subplots(figsize=(13, 8.5), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(-0.5, 13.5)
    ax.set_ylim(-0.5, 8.5)
    ax.set_aspect("equal")

    hx, hy, hr = 6.5, 4.0, 0.95
    circle = plt.Circle((hx, hy), hr, color=GOLD, fill=False, lw=2)
    ax.add_patch(circle)
    ax.text(hx, hy + 0.14, r"$\mathfrak{o}(w)$",
            ha="center", va="center", color=GOLD, fontsize=13,
            fontweight="bold")
    ax.text(hx, hy - 0.22, "obstruction class",
            ha="center", va="center", color=GOLD, fontsize=8, style="italic")

    faces = [
        (90,  "Cokernel class",
              r"$[\mathbf{w}]\in\mathrm{coker}\,A_w$",
              "exact class label",
              BLUE),
        (30,  "Carry class",
              r"$-2^n[\kappa]\in\mathrm{coker}\,A_w$",
              "bounded 2-adic carry, threshold",
              TEAL),
        (-30, "Odd-phase class",
              r"$[\mathbf{1}]\in\mathrm{coker}\,\mathcal{B}_\gamma$",
              "gap structure",
              GREEN),
        (-90, "Bridge gauge class",
              r"$[2^{-L}]\in\Lambda_L/\mathcal{G}_a\Lambda_L$",
              "bridge height, positivity",
              ORNG),
        (-150, "Laurent section",
               r"$\mathcal{P}_L(\gamma)\equiv F(L)\cdot3^{1-u}\;(\mathrm{mod}\;D)$",
               "sparse lifted support",
               PURP),
        (150, "Monodromy Ext class",
              r"$\rho(w)\,\mathrm{mod}\,D$",
              "triangular extension",
              RED),
    ]

    spoke = 2.7
    bw, bh = 3.1, 0.92

    for deg, title, formula, info, col in faces:
        rad = np.radians(deg)
        sx = hx + hr * np.cos(rad)
        sy = hy + hr * np.sin(rad)
        ex = hx + (hr + spoke - 0.55) * np.cos(rad)
        ey = hy + (hr + spoke - 0.55) * np.sin(rad)
        draw_arr(ax, sx, sy, ex, ey, c=col)

        bx = hx + (hr + spoke + 0.1) * np.cos(rad)
        by = hy + (hr + spoke + 0.1) * np.sin(rad)

        rect = FancyBboxPatch((bx - bw/2, by - bh/2), bw, bh,
                               boxstyle="round,pad=0.06",
                               lw=1.2, edgecolor=col, facecolor=BG)
        ax.add_patch(rect)
        ax.text(bx, by + 0.19, title,
                ha="center", va="center", color=col, fontsize=9,
                fontweight="bold")
        ax.text(bx, by - 0.01, formula,
                ha="center", va="center", color=col, fontsize=8)
        ax.text(bx, by - 0.25, info,
                ha="center", va="center", color=GREY, fontsize=7.5,
                style="italic")

    ax.text(6.5, 8.1,
            r"Six equivalent realizations (RE-R6):  all vanish  "
            r"$\Leftrightarrow$  $D\mid\rho(w)$",
            ha="center", color=AX, fontsize=11, fontweight="bold")
    ax.text(6.5, -0.2,
            "Representative-level geometry differs — "
            "each coordinate retains distinct structural information",
            ha="center", color=GREY, fontsize=9, style="italic")

    save(fig, "fig06_five_faces")


# ─────────────────────────────────────────────────────────────────────────────
# fig07 — Boundary polynomial construction  (8,5,3) Example 3.6
# ─────────────────────────────────────────────────────────────────────────────

def fig07():
    n, u = N8, U8
    H, M, d, Q, K = bdata(n, u, L_ex)
    # H=(0,1,1,0,0), M=1, d=(2,1,1,2,2), Q=[2,0,1,0,-1], K=3
    rs = list(range(u))

    fig, axes = plt.subplots(1, 3, figsize=(13, 5.2), facecolor=BG)
    for ax in axes:
        _dark(fig, ax)

    # ── Panel 1: H_r with plateau shading ─────────────────────────
    ax1 = axes[0]
    bar_c = [BLUE if h == 0 else GREEN for h in H]
    ax1.bar(rs, H, color=bar_c, width=0.55, zorder=3,
            linewidth=0.8, edgecolor=BG)
    # Find and shade plateau runs
    plateaux = []
    s = 0
    for r in range(1, u):
        if H[r] != H[r - 1]:
            plateaux.append((s, r - 1, H[s]))
            s = r
    plateaux.append((s, u - 1, H[s]))
    for i, (a_, b_, hv) in enumerate(plateaux):
        sc = BLUE if hv == 0 else GREEN
        ax1.axvspan(a_ - 0.35, b_ + 0.35, alpha=0.12, color=sc)
        ax1.text((a_ + b_) / 2, hv + 0.18, f"pl.{i+1}",
                 ha="center", color=sc, fontsize=7.5)
    ax1.set_xticks(rs)
    ax1.set_xticklabels([f"$r={r}$" for r in rs], color=AX, fontsize=9)
    ax1.set_ylabel("height $H_r$", color=AX, fontsize=10)
    ax1.set_title(r"Height profile $H_r=L_{\pi(r)}$", color=AX, fontsize=9.5)
    ax1.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
    ax1.set_ylim(-0.15, M + 0.9)
    ax1.text(u/2 - 0.5, M + 0.62,
             f"$M={M}$,  $K={K}$ plateaux",
             ha="center", color=GOLD, fontsize=9.5)

    # ── Panel 2: d_r with jump annotations ────────────────────────
    ax2 = axes[1]
    ax2.bar(rs, d, color=GOLD, width=0.55, zorder=3,
            linewidth=0.8, edgecolor=BG)
    ax2.set_xticks(rs)
    ax2.set_xticklabels([f"$r={r}$" for r in rs], color=AX, fontsize=9)
    ax2.set_ylabel(r"$d_r=2^{M-H_r}$", color=AX, fontsize=10)
    ax2.set_title(r"Dyadic profile $d_r$" + "\n"
                  r"jumps $d_r-d_{r-1}$ become coefficients of $Q_L^\partial$",
                  color=AX, fontsize=9.5)
    ax2.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
    for r, dv in enumerate(d):
        ax2.text(r, dv + 0.06, str(dv),
                 ha="center", va="bottom", color=AX, fontsize=10.5)
    ax2.set_ylim(0, max(d) + 0.9)

    # Annotate nonzero jumps with their polynomial consequence
    for r in range(1, u):
        delta = d[r] - d[r - 1]
        if delta != 0:
            col_j = GREEN if delta > 0 else RED
            power = u - r
            sign_str = f"+{delta}" if delta > 0 else str(delta)
            mid_x = r - 0.5
            y_lo = min(d[r - 1], d[r]) + 0.08
            y_hi = max(d[r - 1], d[r]) - 0.08
            ax2.annotate("", xy=(mid_x, y_hi + 0.12),
                         xytext=(mid_x, y_lo - 0.12),
                         arrowprops=dict(arrowstyle="<->", color=col_j,
                                         lw=1.5, mutation_scale=11))
            ax2.text(mid_x + 0.15, (y_lo + y_hi) / 2,
                     f"${sign_str}$",
                     ha="left", va="center",
                     color=col_j, fontsize=10, fontweight="bold")
            ax2.text(mid_x + 0.15, (y_lo + y_hi) / 2 - 0.38,
                     fr"$\to X^{{{power}}}$",
                     ha="left", va="center", color=col_j, fontsize=8.5)

    # ── Panel 3: Q_L^∂ ────────────────────────────────────────────
    ax3 = axes[2]
    cols3 = [GREEN if q > 0 else (RED if q < 0 else BG) for q in Q]
    ax3.bar(rs, Q, color=cols3, width=0.55, zorder=3,
            linewidth=0.8, edgecolor=BG)
    ax3.axhline(0, color=AX, lw=0.8, alpha=0.7)
    ax3.set_xticks(rs)
    ax3.set_xticklabels([f"$X^{r}$" for r in rs], color=AX, fontsize=9)
    ax3.set_ylabel("coefficient", color=AX, fontsize=10)
    ax3.set_title(
        r"Boundary polynomial $Q_L^\partial$"
        "\n"
        r"$=2+X^2-X^4$,  $K=3$,  $Q(1)=2=2^M$",
        color=AX, fontsize=9.5)
    ax3.grid(axis="y", color=GRID, lw=0.5, alpha=0.5)
    for r, q in enumerate(Q):
        if q != 0:
            dy_ = 0.05 if q > 0 else -0.05
            va_ = "bottom" if q > 0 else "top"
            ax3.text(r, q + dy_, str(q),
                     ha="center", va=va_, color=AX, fontsize=10.5)
    ax3.text(u/2 - 0.5, min(Q) - 0.35,
             r"$Q(\gamma=6)\equiv3\;(\mathrm{mod}\;13)\neq0$"
             r"  — not admissible",
             ha="center", color=RED, fontsize=8.5)

    fig.suptitle(
        r"Boundary polynomial construction,  row $(8,5,3)$,"
        r"  Example 3.6 bridge $L=(0,0,1,0,1)$",
        color=AX, fontsize=10.5, y=1.01)
    plt.tight_layout()
    save(fig, "fig07_boundary_polynomial")


# ─────────────────────────────────────────────────────────────────────────────
# fig08 — Repayment circuit
# ─────────────────────────────────────────────────────────────────────────────

def fig08():
    fig, ax = plt.subplots(figsize=(13, 5.8), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 5.8)

    ax.set_title(
        r"Repayment circuit:  $D\cdot B=[Q_L^\partial\cdot W]_{X^u=2}$"
        r"  in  $\mathcal{A}=\mathbb{Z}[X]/(X^u-2)$",
        color=AX, fontsize=10.5, pad=8)

    # Main pipeline
    steps = [
        (1.5,  3.5, r"$Q_L^\partial$",
         "boundary poly\n" r"$K$ nonzero terms", GREEN),
        (4.5,  3.5, r"$\times\,W$",
         r"repayment poly" + "\n" + r"$W=\sum_k3^{u-1-k}(2X^z)^k$", GOLD),
        (7.5,  3.5, "reduce",
         r"mod $X^u-2$" + "\n" + r"in $\mathcal{A}$", TEAL),
        (10.5, 3.5, r"$\div D$",
         "divide by $D$\n" r"(integrality: $D\mid[QW]$)", BLUE),
    ]
    for cx, cy, lbl, sub, col in steps:
        draw_box(ax, cx, cy, 2.4, 1.0, lbl, sub, ec=col, fs=11)
    for x0, x1 in [(2.72, 3.28), (5.72, 6.28), (8.72, 9.28)]:
        draw_arr(ax, x0, 3.5, x1, 3.5)

    # Output B
    draw_box(ax, 10.5, 1.9, 2.4, 0.72,
             r"$B\in\mathcal{A}$", "integral quotient", ec=BLUE, fs=10)
    draw_arr(ax, 10.5, 3.0, 10.5, 2.27)

    # Repayment identity callout
    draw_box(ax, 4.5, 5.1, 3.8, 0.65,
             r"$\mathfrak{r}_{n,u}\cdot W=D$  in  $\mathcal{A}$",
             r"$\mathfrak{r}_{n,u}=2X^z-3$", ec=GOLD, fs=9)
    draw_arr(ax, 4.5, 4.78, 4.5, 4.02)

    # Admissibility equivalence
    ax.text(4.5, 2.2,
            r"$Q=\mathfrak{r}_{n,u}B$  in  $\mathcal{A}$",
            ha="center", color=AX, fontsize=10)
    ax.text(4.5, 1.7,
            r"$\Leftrightarrow$  $Q(\gamma)\equiv0\;(\mathrm{mod}\;D)$"
            r"  $\Leftrightarrow$  $D\mid F(L)$",
            ha="center", color=AX, fontsize=9, style="italic")

    # Orbit recovery
    draw_box(ax, 7.0, 1.25, 3.0, 0.65,
             "Orbit recovery",
             r"$\eta_t$  coeffs of $B$  give  $\{x_t\}$", ec=PURP, fs=9)
    draw_arr(ax, 9.28, 1.9, 8.52, 1.58, c=PURP)

    ax.text(7.0, 0.45,
            r"recurrence  $2^{1+a_t}\eta_{t+1}-3\eta_t=2^{M-L_t}$,"
            r"  $\nu_2(\eta_t)=M-L_t$",
            ha="center", color=GREY, fontsize=8.5)

    save(fig, "fig08_repayment_circuit")


# ─────────────────────────────────────────────────────────────────────────────
# fig09 — Gap packing and plateau complexity
# ─────────────────────────────────────────────────────────────────────────────

def fig09():
    n, u = N8, U8
    H, M, d, Q, K = bdata(n, u, L_ex)
    rt, _ = res_perm(n, u)
    qt = q_temporal(Q, rt)   # (2, Q[3]=0, Q[1]=0, Q[4]=-1, Q[2]=1)

    ts = list(range(u))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.5), facecolor=BG)
    for ax in (ax1, ax2):
        _dark(fig, ax)

    # ── Left: temporal q_t ────────────────────────────────────────
    cols1 = [GREY if q == 0 else (GREEN if q > 0 else RED) for q in qt]
    ax1.bar(ts, qt, color=cols1, width=0.55, zorder=3,
            linewidth=0.8, edgecolor=BG)
    ax1.axhline(0, color=AX, lw=0.7, alpha=0.7)
    ax1.set_xticks(ts)
    ax1.set_xticklabels(
        [f"$t={t}$\n$r_t={rt[t]}$" for t in ts], color=AX, fontsize=8.5)
    ax1.set_ylabel(r"$q_t=[X^{r_t}]\,Q^\partial$", color=AX, fontsize=10)
    ax1.set_title(
        r"$Q^\partial$ in temporal residue order"
        "\n"
        r"$(8,5,3)$ Example 3.6,  $Q=2+X^2-X^4$",
        color=AX, fontsize=9.5)
    ax1.grid(axis="y", color=GRID, lw=0.5, alpha=0.5)
    for t, q in zip(ts, qt):
        if q != 0:
            dy_ = 0.07 if q > 0 else -0.07
            va_ = "bottom" if q > 0 else "top"
            ax1.text(t, q + dy_, str(q),
                     ha="center", va=va_, color=AX, fontsize=10.5)
        else:
            ax1.text(t, 0.07, "0",
                     ha="center", va="bottom", color=GREY,
                     fontsize=10.5, style="italic")

    # Annotate zero run (t=1,2)
    ax1.annotate("", xy=(2.0, 0.22), xytext=(1.0, 0.22),
                 arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.5))
    ax1.text(1.5, 0.40, r"$\ell=2$ zeros",
             ha="center", color=GOLD, fontsize=9)
    ax1.text(1.5, 0.60,
             r"$\Rightarrow3^2\mid\beta_0$",
             ha="center", color=GOLD, fontsize=9.5, fontweight="bold")

    ax1.set_ylim(-1.4, 2.4)
    ax1.text(u/2 - 0.5, -1.25,
             r"support $\{0,2,4\}$,  gaps $m_1=m_2=1$",
             ha="center", color=GREY, fontsize=8.5, style="italic")

    # ── Right: K/sqrt(u) threshold ────────────────────────────────
    u_vals = np.linspace(6, 220, 400)
    thr = sqrt(log(3) / log(2))   # ≈ 1.259

    K_hi   = 1.55 * np.sqrt(u_vals)
    K_near = (thr + 0.12) * np.sqrt(u_vals)
    K_lo   = 0.85 * np.sqrt(u_vals)

    ax2.plot(np.sqrt(u_vals), K_hi   / np.sqrt(u_vals),
             color=GREEN, lw=1.8, label=r"$K/\sqrt{u}\approx1.55$")
    ax2.plot(np.sqrt(u_vals), K_near / np.sqrt(u_vals),
             color=BLUE,  lw=1.8, label=r"$K/\sqrt{u}\approx1.37$")
    ax2.plot(np.sqrt(u_vals), K_lo   / np.sqrt(u_vals),
             color=RED, lw=1.8, linestyle="--", label="excluded family")

    ax2.axhline(thr, color=GOLD, lw=1.6, linestyle="--")
    ax2.text(1.5, thr + 0.05,
             fr"$\sqrt{{\log_2 3}}\approx{thr:.3f}$",
             color=GOLD, fontsize=9.5)
    ax2.fill_between(np.sqrt(u_vals), 0, thr,
                     color=RED, alpha=0.07, label="excluded")

    ax2.set_xlabel(r"$\sqrt{u}$", color=AX, fontsize=11)
    ax2.set_ylabel(r"$K(L)/\sqrt{u}$", color=AX, fontsize=11)
    ax2.set_title(
        r"Asymptotic plateau complexity  (Cor 5.7)"
        "\n"
        r"hypothesis: $K/\sqrt{u}\geq\sqrt{\log_2 3}\approx1.259$",
        color=AX, fontsize=9.5)
    ax2.grid(color=GRID, lw=0.5, alpha=0.5)
    ax2.legend(fontsize=8, facecolor=BG, edgecolor=GREY,
               labelcolor=AX, loc="upper right")
    ax2.set_ylim(0, 2.1)

    fig.suptitle(
        "Gap divisibility (Lemma 5.3) and plateau complexity lower bound",
        color=AX, fontsize=10.5, y=1.01)
    plt.tight_layout()
    save(fig, "fig09_gap_complexity")


# ─────────────────────────────────────────────────────────────────────────────
# fig10 — Low-rank exclusions
# ─────────────────────────────────────────────────────────────────────────────

def fig10():
    n, u = N8, U8
    L_zero = tuple([0] * u)
    H0, M0, d0, Q0, K0 = bdata(n, u, L_zero)

    L_sing = [0] * u; L_sing[2] = 1
    Hs, Ms, ds, Qs, Ks = bdata(n, u, tuple(L_sing))

    He, Me, de, Qe, Ke = bdata(n, u, L_ex)

    rs = list(range(u))
    data = [
        (Q0,  K0,  r"Zero bridge $L=\mathbf{0}$",
         r"$Q_0^\partial=1$  ($K=1$)",
         r"$Q_0^\partial(\gamma)=1\neq0\;(\mathrm{mod}\;D)$  — excluded",
         RED),
        (Qs,  Ks,  r"Singleton $e_2$ on $(8,5,3)$",
         r"$Q_{e_2}^\partial=2+X^3-X^4$  ($K=3$, $\|Q\|_1=4$)",
         r"$K=3$: packing + Laurent + Eliahou  — excluded",
         ORNG),
        (Qe,  Ke,  r"Example 3.6  $L=(0,0,1,0,1)$",
         r"$Q_L^\partial=2+X^2-X^4$  ($K=3$)",
         r"$Q(\gamma=6)\equiv3\;(\mathrm{mod}\;13)\neq0$  — not admissible",
         BLUE),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(13, 5.5), facecolor=BG)
    for ax in axes:
        _dark(fig, ax)

    for ax, (Q, K, title, sub, verdict, col) in zip(axes, data):
        bar_c = [GREEN if q > 0 else (RED if q < 0 else BG) for q in Q]
        ax.bar(rs, Q, color=bar_c, width=0.55, zorder=3,
               linewidth=0.8, edgecolor=BG)
        ax.axhline(0, color=AX, lw=0.7, alpha=0.7)
        ax.set_xticks(rs)
        ax.set_xticklabels([f"$X^{r}$" for r in rs], color=AX, fontsize=9)
        ax.set_ylabel("coefficient", color=AX, fontsize=9)
        ax.set_title(f"{title}\n{sub}", color=col, fontsize=8.5)
        ax.grid(axis="y", color=GRID, lw=0.5, alpha=0.5)

        ymin, ymax = min(Q) - 0.4, max(Q) + 0.75
        ax.set_ylim(ymin, ymax)

        for r, q in enumerate(Q):
            if q != 0:
                dy_ = 0.05 if q > 0 else -0.05
                va_ = "bottom" if q > 0 else "top"
                ax.text(r, q + dy_, str(q),
                        ha="center", va=va_, color=AX, fontsize=10.5)

        ax.text(u/2 - 0.5, max(Q) + 0.45,
                f"$K={K}$",
                ha="center", color=GOLD, fontsize=12, fontweight="bold")
        ax.text(u/2 - 0.5, ymin + 0.05,
                verdict, ha="center", color=col, fontsize=7.5,
                style="italic")

    fig.suptitle(
        r"Low-rank exclusions (manuscript §6):"
        r"  $K=1$ immediate;  $K=3$ via packing + Laurent + Eliahou",
        color=AX, fontsize=10, y=1.01)
    plt.tight_layout()
    save(fig, "fig10_exclusions")


# ─────────────────────────────────────────────────────────────────────────────
# fig11 — Multi-sheet ring K_2 for row (6,2)
# ─────────────────────────────────────────────────────────────────────────────

def fig11():
    fig, ax = plt.subplots(figsize=(12, 6.5), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.5)

    ax.set_title(
        r"Twisted-sheet ring  $\mathcal{K}_d$  for row $(6,2)$:  "
        r"$d=2$,  $n_0=3$,  $u_0=1$,  $D_0=5$,  $S_2=11$,  $D=55$",
        color=AX, fontsize=10.5, pad=8)

    # Ring definition box (top centre)
    draw_box(ax, 3.5, 5.85, 4.6, 0.70,
             r"$\mathcal{K}_2=\mathbb{Z}[S,S^{-1},Y]/(S^2-1,\,Y-2)$",
             r"Bezout: $cu_0+kz_0=1$  with $(c,k)=(1,0)$  $\Rightarrow$  $Y=2$",
             ec=GOLD, fs=9)

    # D factoring box
    draw_box(ax, 9.0, 5.85, 2.5, 0.70,
             r"$D=D_0\cdot S_2$",
             r"$55=5\cdot11$", ec=ORNG, fs=10)

    # Element h
    draw_box(ax, 3.5, 4.7, 4.2, 0.65,
             r"$h=2S^cY^{z_0}-3=2S\cdot4-3=8S-3$",
             r"$Y^2=4$,  $c=1$,  $z_0=2$", ec=GOLD, fs=9)
    draw_arr(ax, 3.5, 5.50, 3.5, 5.03)

    # Two sheets
    for sig, y_s, col, sv, dv, factor in [
        (0, 3.3, BLUE,   "+1",  5,  r"$=D_0=5$"),
        (1, 1.9, PURP,   "-1", -11, r"$=-S_2=-11$"),
    ]:
        ax.text(1.0, y_s,
                f"Sheet $\\sigma={sig}$  ($S\\mapsto{sv}$)",
                ha="left", va="center", color=col, fontsize=10,
                fontweight="bold")

        # Basis element
        draw_box(ax, 5.2, y_s, 2.2, 0.65,
                 f"$S^{sig}\\cdot1$",
                 f"basis element of $\\mathcal{{K}}_2$",
                 ec=col, fs=10)

        # Arrow: multiply by h
        draw_arr(ax, 6.32, y_s, 7.5, y_s, c=col)
        ax.text(6.9, y_s + 0.18, r"$\times h$",
                ha="center", va="bottom", color=col, fontsize=9)

        # Result
        draw_box(ax, 9.0, y_s, 2.8, 0.65,
                 f"$h\\cdot S^{sig}={8*(1 if sig==0 else -1)-3}$",
                 factor, ec=col, fs=10)

    # Determinant conclusion
    ax.text(6, 1.0,
            r"$|\det(m_h)|=D_0\cdot S_2=5\cdot11=55=D$",
            ha="center", color=AX, fontsize=11, fontweight="bold")
    ax.text(6, 0.50,
            r"$\Rightarrow$  $\mathcal{K}_2/h\mathcal{K}_2\cong\mathbb{Z}/55\mathbb{Z}$"
            r"  — quotient = $\mathbb{Z}/D\mathbb{Z}$ for all rows  (RT-R2)",
            ha="center", color=AX, fontsize=10)
    ax.text(6, 0.08,
            r"(For $d=1$ coprime case: single Knight unit $\gamma$, "
            r"$\mathcal{K}_1\cong\mathbb{Z}/D\mathbb{Z}$ is RE-R4)",
            ha="center", color=GREY, fontsize=8.5, style="italic")

    # Connection arrow between sheets
    ax.annotate("", xy=(5.2, 1.9 + 0.33), xytext=(5.2, 3.3 - 0.33),
                arrowprops=dict(arrowstyle="<->", color=GREY, lw=1))
    ax.text(4.35, 2.6, r"$S^2=1$", ha="center", color=GREY, fontsize=9)

    save(fig, "fig11_multisheet_ring")


# ─────────────────────────────────────────────────────────────────────────────
# fig12 — Full proof roadmap
# ─────────────────────────────────────────────────────────────────────────────

def fig12():
    fig, ax = plt.subplots(figsize=(14, 9.5), facecolor=BG)
    blank(fig, ax)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9.5)

    ax.set_title("IA V2 — Full Proof Dependency Roadmap",
                 color=AX, fontsize=12, fontweight="bold", pad=8)

    def b(cx, cy, w, h, lbl, sub="", ec=GREY, fs=8.0, dash=False):
        draw_box(ax, cx, cy, w, h, lbl, sub, ec=ec, fs=fs, dashed=dash)

    def a(x0, y0, x1, y1, c=GREY):
        draw_arr(ax, x0, y0, x1, y1, c=c)

    # ── Row 1: External imports ────────────────────────────────────
    ax.text(7, 9.2, "External imports",
            ha="center", color=GREY, fontsize=8, style="italic")
    b(1.5, 8.65, 2.4, 0.55, "ML-R4: SNF",
      r"coker $A_w\cong\mathbb{Z}/D$")
    b(4.5, 8.65, 2.4, 0.55, "ML-R5",
      r"$D\mid\rho(w)$ criterion")
    b(7.5, 8.65, 2.4, 0.55, "Eliahou",
      r"$n\geq17{,}087{,}915$")
    b(10.5, 8.65, 2.4, 0.55, "Laurent",
      "two-logarithm bound")
    b(12.8, 8.65, 1.8, 0.55, "WU-R4",
      "carry recurrence")

    # ── Row 2: RE results ─────────────────────────────────────────
    ax.text(5.0, 7.78, "Resonant Extension  RE-R1 — RE-R6",
            ha="center", color=GOLD, fontsize=8.5, style="italic")
    for xi, lab, sub in [
        (1.5, "RE-R1", r"obstruction class $\mathfrak{o}$"),
        (4.0, "RE-R2", "monodromy splitting"),
        (6.5, "RE-R4", "Knight toric ring"),
        (9.0, "RE-R5", "bridge gauge"),
    ]:
        b(xi, 7.2, 2.2, 0.55, lab, sub, ec=GOLD)
    for xi in (1.5, 4.0, 6.5, 9.0):
        a(xi, 8.37, xi, 7.5, c=GOLD)

    b(5.5, 6.2, 2.4, 0.55, "RE-R6",
      "five equivalent faces", ec=GOLD)
    for xi in (1.5, 4.0, 6.5, 9.0):
        a(xi, 6.92, 5.5 + (-0.5 if xi < 5.5 else 0.5) * (abs(xi-5.5)/(xi-5.5+0.0001)), 6.48, c=GOLD)
    # cleaner: direct arrows to RE-R6
    for xi in (1.5, 4.0):
        a(xi, 6.92, 5.3, 6.48, c=GOLD)
    for xi in (6.5, 9.0):
        a(xi, 6.92, 5.7, 6.48, c=GOLD)

    # ── Polynomial realization ────────────────────────────────────
    ax.text(3.5, 5.6, "Polynomial Realization  (manuscript §§3–6)",
            ha="center", color=GREEN, fontsize=8.5, style="italic")
    b(1.8, 5.1, 3.0, 0.55, "Thm 3.1 (1-3)",
      r"$Q^\partial$ primitive, $K$, admissibility", ec=GREEN)
    b(5.2, 5.1, 3.0, 0.55, "Thm 3.1 (4-5)",
      "orbit recovery, full support", ec=GREEN)
    a(5.5, 5.92, 1.8, 5.40, c=GREEN)
    a(5.5, 5.92, 5.2, 5.40, c=GREEN)

    b(1.8, 4.1, 3.0, 0.55, "Thm 5.1",
      "gap packing bound", ec=GREEN)
    b(5.2, 4.1, 3.0, 0.55, "Cor 5.7",
      r"$K\geq\sqrt{\log_2 3}\,\sqrt{u}$", ec=GREEN)
    a(1.8, 4.82, 1.8, 4.40, c=GREEN)
    a(5.2, 4.82, 5.2, 4.40, c=GREEN)
    a(5.2, 4.82, 1.8, 4.40, c=GREEN)

    b(1.8, 3.1, 3.0, 0.55, "Prop 6.2",
      "zero bridge excluded", ec=GREEN)
    b(5.2, 3.1, 3.0, 0.55, "Thm 6.6",
      "singleton exclusion", ec=GREEN)
    a(1.8, 3.82, 1.8, 3.40, c=GREEN)
    a(5.2, 3.82, 5.2, 3.40, c=GREEN)
    # Laurent + Eliahou into Thm 6.6
    a(10.5, 8.37, 6.5, 3.40, c=GREY)
    a(7.5, 8.37, 6.3, 3.40, c=GREY)

    # ── RT results ────────────────────────────────────────────────
    ax.text(10.5, 5.6, "Resonant Transfer  RT-R1 — RT-R4",
            ha="center", color=PURP, fontsize=8.5, style="italic")
    b(9.0, 5.1, 2.4, 0.55, "RT-R1", "functorial transfer", ec=PURP)
    b(12.0, 5.1, 2.4, 0.55, "RT-R2", "twisted-sheet ring", ec=PURP)
    a(5.5, 5.92, 9.0, 5.40, c=PURP)
    a(5.5, 5.92, 12.0, 5.40, c=PURP)
    # WU-R4 into RT
    a(12.8, 8.37, 12.0, 5.40, c=GREY)

    b(9.0, 4.1, 2.4, 0.55, "RT-R3", "inner-outer repayment", ec=PURP)
    b(12.0, 4.1, 2.4, 0.55, "RT-R4", "two-boundary complex", ec=PURP)
    a(9.0, 4.82, 9.0, 4.40, c=PURP)
    a(12.0, 4.82, 12.0, 4.40, c=PURP)

    # ── Open problems ─────────────────────────────────────────────
    ax.text(7, 2.5, "Open problems",
            ha="center", color=RED, fontsize=8.5, style="italic")
    b(2.0, 1.95, 3.2, 0.55, r"uniform $\|B\|_p$ bound",
      "all bridges", ec=RED, fs=7.5, dash=True)
    b(6.0, 1.95, 3.2, 0.55, "exclude all families",
      "beyond singletons", ec=RED, fs=7.5, dash=True)
    b(10.5, 1.95, 3.2, 0.55, "non-coprime plateau",
      r"polynomial realization, $d>1$", ec=RED, fs=7.5, dash=True)

    a(5.2, 2.82, 6.0, 2.28, c=RED)
    a(1.8, 2.82, 2.0, 2.28, c=RED)
    a(12.0, 3.82, 10.5, 2.28, c=RED)

    # ── Legend ────────────────────────────────────────────────────
    for xl, lbl, c in [(0.7, "Imported", GREY),
                        (2.6, "RE", GOLD),
                        (4.2, "Polynomial", GREEN),
                        (6.2, "RT", PURP),
                        (7.7, "Open", RED)]:
        ax.add_patch(FancyBboxPatch((xl, 0.15), 1.6, 0.40,
                                    boxstyle="round,pad=0.03",
                                    lw=0.8, edgecolor=c, facecolor=BG))
        ax.text(xl + 0.80, 0.35, lbl,
                ha="center", va="center", color=c, fontsize=7.5)

    save(fig, "fig12_proof_roadmap")


# ─────────────────────────────────────────────────────────────────────────────
# PRIMER FIGURES (Phase 8)
# ─────────────────────────────────────────────────────────────────────────────

# ── P1: fig_height_to_poly — step fn → jumps → Q_L^∂  (§7 primer) ───────────

def fig_height_to_poly():
    """Three-panel pipeline: height profile → dyadic profile → boundary poly.
    Uses small example u=4, H=(0,1,1,0) so K=3 is visible by eye."""
    u = 4
    H = [0, 1, 1, 0]      # Knight-ordered height profile
    M = max(H)             # = 1
    d = [2 ** (M - h) for h in H]  # = [2, 1, 1, 2]
    # Boundary polynomial coefficients
    Q = [0] * u
    Q[0] = 2 * d[0] - d[u - 1]          # constant term = 4-2 = 2
    for r in range(1, u):
        Q[u - r] = d[r] - d[r - 1]      # coeff of X^{u-r}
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
    ax1.set_title(r"Height profile $H_r$" + "\n" + r"$=(0,1,1,0)$, $M=1$",
                  color=AX, fontsize=10)
    ax1.set_ylim(-0.15, M + 1.2)
    ax1.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
    ax1.axhline(M, color=GOLD, lw=1.1, linestyle="--", alpha=0.7)
    ax1.text(u / 2 - 0.5, M + 0.25, r"$M=1$  (max)",
             ha="center", color=GOLD, fontsize=9)
    # Annotate plateau runs
    ax1.axvspan(-0.35, 0.35, alpha=0.10, color=BLUE)
    ax1.axvspan(0.65, 2.35, alpha=0.10, color=GREEN)
    ax1.axvspan(2.65, 3.35, alpha=0.10, color=BLUE)
    ax1.text(0.0, 0.6, "pl 1", ha="center", color=BLUE, fontsize=8)
    ax1.text(1.5, 1.6, "pl 2", ha="center", color=GREEN, fontsize=8)
    ax1.text(3.0, 0.6, "pl 3", ha="center", color=BLUE, fontsize=8)
    ax1.text(u / 2 - 0.5, -0.12,
             r"$K=3$ plateaux", ha="center", color=GOLD, fontsize=9.5)

    # ── Panel 2: dyadic profile + jump annotations ────────────────────
    ax2 = axes[1]
    ax2.bar(rs, d, color=GOLD, width=0.55, zorder=3, linewidth=0.8, edgecolor=BG)
    ax2.set_xticks(rs)
    ax2.set_xticklabels([f"$r={r}$" for r in rs], color=AX, fontsize=10)
    ax2.set_ylabel(r"$d_r = 2^{M-H_r}$", color=AX, fontsize=10)
    ax2.set_title(r"Dyadic profile $d_r$" + "\n" + r"$=(2,1,1,2)$",
                  color=AX, fontsize=10)
    ax2.set_ylim(0, max(d) + 1.5)
    ax2.grid(axis="y", color=GRID, lw=0.5, alpha=0.6)
    for r, dv in enumerate(d):
        ax2.text(r, dv + 0.08, str(dv), ha="center", va="bottom",
                 color=AX, fontsize=12, fontweight="bold")

    # Mark jumps with annotated arrows
    jump_data = []   # (r, delta, label for Q coeff)
    for r in range(1, u):
        delta = d[r] - d[r - 1]
        if delta != 0:
            jump_data.append((r, delta))
    for r, delta in jump_data:
        col = RED if delta < 0 else GREEN
        mid_x = r - 0.5
        y_from = d[r - 1]
        y_to   = d[r]
        ax2.annotate("", xy=(mid_x + 0.05, y_to + 0.12),
                     xytext=(mid_x + 0.05, y_from - 0.12),
                     arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6,
                                     mutation_scale=12))
        sign = "+" if delta > 0 else ""
        ax2.text(mid_x + 0.32, (y_from + y_to) / 2,
                 f"{sign}{delta}", ha="left", va="center",
                 color=col, fontsize=10, fontweight="bold")
        # Label which X^{u-r} coefficient this produces
        ax2.text(mid_x + 0.32, (y_from + y_to) / 2 - 0.38,
                 fr"$\to X^{{{u-r}}}$",
                 ha="left", va="center", color=col, fontsize=8.5)
    # Annotate the wrap-around constant term
    ax2.text(u / 2 - 0.5, -0.4,
             r"const term: $2d_0-d_{u-1}=4-2=2$ $\to$ $X^0$",
             ha="center", color=ORNG, fontsize=8.5)

    # ── Panel 3: Q_L^∂ coefficients ──────────────────────────────────
    ax3 = axes[2]
    cols3 = [GREEN if q > 0 else (RED if q < 0 else BG) for q in Q]
    ax3.bar(rs, Q, color=cols3, width=0.55, zorder=3, linewidth=0.8, edgecolor=BG)
    ax3.axhline(0, color=AX, lw=0.8, alpha=0.6)
    ax3.set_xticks(rs)
    ax3.set_xticklabels([f"$X^{r}$" for r in rs], color=AX, fontsize=10)
    ax3.set_ylabel("coefficient", color=AX, fontsize=10)
    ax3.set_title(r"Boundary polynomial $Q_L^\partial$" + "\n"
                  r"$=2+X-X^3$,  $K=3$", color=AX, fontsize=10)
    ax3.set_ylim(min(Q) - 0.8, max(Q) + 1.0)
    ax3.grid(axis="y", color=GRID, lw=0.5, alpha=0.5)
    for r, q in enumerate(Q):
        if q != 0:
            dy_ = 0.08 if q > 0 else -0.08
            va_ = "bottom" if q > 0 else "top"
            ax3.text(r, q + dy_, str(q), ha="center", va=va_,
                     color=AX, fontsize=12, fontweight="bold")
    ax3.text(u / 2 - 0.5, min(Q) - 0.55,
             r"zero coeff at $X^2$: $d_2-d_1=0$ (flat plateau)",
             ha="center", color=GREY, fontsize=8.5, style="italic")

    # Inter-panel arrows
    for ax_from, ax_to in [(axes[0], axes[1]), (axes[1], axes[2])]:
        fig.add_artist(plt.Line2D(
            [(ax_from.get_position().x1 + ax_to.get_position().x0) / 2,
             (ax_from.get_position().x1 + ax_to.get_position().x0) / 2],
            [0.3, 0.7],
            transform=fig.transFigure,
            color=GREY, lw=0, alpha=0))
    # Simple text arrows between panels
    axes[0].text(u + 0.05, M / 2, r"$d_r\!=\!2^{M-H_r}$",
                 ha="left", va="center", color=GOLD, fontsize=8,
                 transform=axes[0].transData)
    axes[1].text(u + 0.05, 1.0, r"jumps $\to$" + "\n" + r"coeffs",
                 ha="left", va="center", color=GREY, fontsize=8,
                 transform=axes[1].transData)

    fig.suptitle(
        r"Height profile $\to$ dyadic profile $\to$ boundary polynomial $Q_L^\partial$"
        "\n"
        r"Primer example: $u=4$, $L^K=(0,1,1,0)$.  "
        r"Rule: jump at Knight rank $r$ sets coeff of $X^{u-r}$; flat run $\to$ zero coeff.",
        color=AX, fontsize=10, y=1.04)
    plt.tight_layout()
    save(fig, "fig_height_to_poly")


# ── P2: fig_snf_steps — A_w for (5,3), schematic SNF reduction  (§2 primer) ─

def fig_snf_steps():
    """Show A_w matrix for (5,3), a condensed schematic of SNF row/col ops,
    and the final diag(1,1,1,1,5), with D=5 highlighted."""
    w = [1, 1, 0, 1, 0]
    n = 5
    A = [[0] * n for _ in range(n)]
    for j in range(n):
        A[j][j]         = -(3 if w[j] else 1)
        A[j][(j+1) % n] = 2

    SNF = [[0]*n for _ in range(n)]
    for i in range(n-1):
        SNF[i][i] = 1
    SNF[n-1][n-1] = 5   # = D = 2^5 - 3^3

    fig, axes = plt.subplots(1, 3, figsize=(13, 5.5), facecolor=BG,
                             gridspec_kw={"width_ratios": [5, 1, 5]})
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
                ax.text(cx, cy, txt, ha="center", va="center",
                        color=col, fontsize=fs, fontweight=fw, alpha=alpha)
        # Bracket lines (left and right)
        lx = x0 - 0.15
        rx = x0 + size * cw + 0.15
        h_total = size * ch
        for bx, sg in [(lx, 1), (rx, -1)]:
            ax.plot([bx, bx + sg * 0.12, bx + sg * 0.12, bx],
                    [y0 - 0.08, y0 - 0.08, y0 + h_total + 0.08, y0 + h_total + 0.08],
                    color=AX, lw=1.6)

    # Left: A_w
    draw_matrix(ax_left, A, r"$A_w$ for $(5,3)$, $w=(1,1,0,1,0)$",
                highlight={(0,0), (1,1), (3,3)})   # the -3 diagonal entries
    ax_left.text(2.4, -0.55,
                 r"$\det A_w = -(2^5-3^3) = -5$",
                 ha="center", color=AX, fontsize=9)
    ax_left.text(2.4, -0.78,
                 r"off-diagonal $+2$ entries (blue); diagonal $-3$ (red), $-1$ (teal)",
                 ha="center", color=GREY, fontsize=8, style="italic")

    # Middle: arrow + label
    ax_mid.set_xlim(0, 1)
    ax_mid.set_ylim(0, 1)
    ax_mid.annotate("", xy=(0.95, 0.5), xytext=(0.05, 0.5),
                    arrowprops=dict(arrowstyle="-|>", color=AX, lw=2,
                                    mutation_scale=18))
    ax_mid.text(0.5, 0.65, "SNF", ha="center", color=GOLD, fontsize=10,
                fontweight="bold")
    ax_mid.text(0.5, 0.35, "row/col\nops", ha="center", color=GREY, fontsize=8)

    # Right: SNF
    draw_matrix(ax_right, SNF,
                r"$\mathrm{SNF}(A_w) = \mathrm{diag}(1,1,1,1,5)$",
                highlight={(4, 4)})
    ax_right.text(2.4, -0.55,
                  r"coker $A_w \cong \mathbb{Z}^5 / \mathrm{im}(A_w) \cong \mathbb{Z}/5\mathbb{Z}$",
                  ha="center", color=AX, fontsize=9)
    ax_right.text(2.4, -0.78,
                  r"the $5$ in the corner is exactly $D = 2^5 - 3^3$",
                  ha="center", color=GOLD, fontsize=9, style="italic")

    fig.suptitle(
        r"Smith Normal Form primer:  every integer matrix $A$ can be diagonalized by integer row/column ops."
        "\n"
        r"The last invariant factor (here $5$) equals $|{\det}(A_w)|=D$.  "
        r"Coker $A_w \cong \mathbb{Z}/D\mathbb{Z}$ has exactly $D$ cosets.",
        color=AX, fontsize=9.5, y=1.04)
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

    ax.set_title(
        r"2-adic valuation $v_2(m)$: how many times 2 divides $m$",
        color=AX, fontsize=11, pad=8)

    depth_cols = [GREY, BLUE, TEAL, GREEN, GOLD, PURP]
    depth_labels = ["odd (depth 0)", r"$2\times$odd (depth 1)",
                    r"$4\times$odd (depth 2)", r"$8\times$odd (depth 3)",
                    r"$16$ (depth 4)"]

    # Horizontal depth lanes
    lane_width = 8.5
    lane_xs = np.linspace(0.5, lane_width, 9)

    for dep in range(max_depth + 1):
        col = depth_cols[min(dep, len(depth_cols)-1)]
        # Lane background
        ax.axhspan(dep - 0.38, dep + 0.38, xmin=0.01, xmax=0.99,
                   color=col, alpha=0.07)
        # Depth label on left
        ax.text(-0.3, dep, f"$v_2={dep}$", ha="right", va="center",
                color=col, fontsize=9.5, fontweight="bold")
        # Numbers in this lane
        nums = sorted(by_depth.get(dep, []))
        xs = np.linspace(0.6, lane_width, len(nums)) if len(nums) > 1 else [lane_width/2]
        for x, m in zip(xs, nums):
            dot_col = GOLD if m in (8, 12) else col  # highlight orbit examples
            ax.scatter(x, dep, s=220, color=BG, edgecolors=dot_col,
                       linewidths=1.6, zorder=3)
            ax.text(x, dep, str(m), ha="center", va="center",
                    color=dot_col, fontsize=9, fontweight="bold")

    # Dashed horizontal dividers
    for dep in range(1, max_depth + 1):
        ax.axhline(dep - 0.5, color=GRID, lw=0.8, linestyle="--", alpha=0.5,
                   xmin=0.05, xmax=0.95)

    # Orbit recovery annotation
    ax.annotate("",
                xy=(1.5, 1 + 0.4), xytext=(1.5, 2 - 0.4),
                arrowprops=dict(arrowstyle="<->", color=RED, lw=1.8,
                                mutation_scale=12))
    ax.text(2.2, 1.5,
            r"orbit example:  $M=2$, $L_t=1$",
            ha="left", va="center", color=RED, fontsize=9.5)
    ax.text(2.2, 1.1,
            r"$v_2(\eta_t)=M-L_t=1$  $\Rightarrow$  $\eta_t\in\{2,6,10,14,\ldots\}$",
            ha="left", va="center", color=RED, fontsize=9)
    ax.text(2.2, 0.7,
            r"$x_t=\eta_t/2$  is the odd orbit entry",
            ha="left", va="center", color=ORNG, fontsize=9, style="italic")

    ax.text(lane_width / 2, -0.55,
            r"$v_2(12)=2$ since $12=4\times3$;  "
            r"$v_2(8)=3$ since $8=8\times1$;  "
            r"$v_2(7)=0$ (odd)",
            ha="center", color=GREY, fontsize=9, style="italic")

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
        color=AX, fontsize=10, pad=8)

    # --- Row (6,2) header box -----------------------------------------------
    draw_box(ax, 2.2, 4.7, 3.6, 0.65,
             r"Row $(6,2)=2\times(3,1)$",
             r"$D=2^6-3^2=55=5\cdot11$", ec=ORNG, fs=9.5)

    # Factorization derivation
    ax.text(7.5, 4.7,
            r"$2^6-3^2=(2^3-3)(2^3+3)=D_0\cdot D_{\mathrm{cof}}$",
            ha="left", va="center", color=ORNG, fontsize=9.5)

    # --- Sheet 0: S = +1 ---------------------------------------------------
    sheet_ys = [3.15, 1.65]
    sheet_S  = ["+1", "-1"]
    sheet_cols = [BLUE, PURP]
    results  = [5, -11]
    labels   = [r"$D_0=5$", r"$-D_{\mathrm{cof}}=-11$"]

    for y, S_val, col, res, res_lab in zip(sheet_ys, sheet_S, sheet_cols, results, labels):
        # Sheet label
        ax.text(0.25, y, f"Sheet $S\\mapsto{S_val}$",
                ha="left", va="center", color=col, fontsize=11, fontweight="bold")

        # Basis element box
        draw_box(ax, 3.0, y, 2.0, 0.65,
                 r"basis:  $1$",
                 f"in $\\mathcal{{K}}_2$", ec=col, fs=10)

        # Arrow: × h
        draw_arr(ax, 4.05, y, 5.45, y, c=col)
        ax.text(4.75, y + 0.22, r"$\times\,h$",
                ha="center", va="bottom", color=col, fontsize=10)
        ax.text(4.75, y - 0.22,
                r"$h=8S-3$",
                ha="center", va="top", color=GREY, fontsize=8.5)

        # Substitution step
        s_num = 1 if S_val == "+1" else -1
        val_str = f"$8\\cdot({S_val})-3={8*s_num}-3={res}$"
        draw_box(ax, 7.2, y, 3.2, 0.65,
                 val_str, res_lab, ec=col, fs=9.5)

    # --- Vertical connector: S² = 1 ----------------------------------------
    ax.annotate("", xy=(2.6, 1.65 + 0.33), xytext=(2.6, 3.15 - 0.33),
                arrowprops=dict(arrowstyle="<->", color=GREY, lw=1.2))
    ax.text(2.0, 2.4, r"$S^2=1$", ha="center", color=GREY, fontsize=9.5)

    # --- Product = D --------------------------------------------------------
    draw_box(ax, 9.5, 2.4, 2.8, 0.75,
             r"$5\times 11=55=D$",
             r"$|\det(m_h)|=D$  (RT-R2)", ec=GOLD, fs=10.5)
    ax.annotate("", xy=(9.5, 2.78), xytext=(8.82, 3.15),
                arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=1.1,
                                mutation_scale=10))
    ax.annotate("", xy=(9.5, 2.02), xytext=(8.82, 1.65),
                arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=1.1,
                                mutation_scale=10))

    # --- Bottom summary -------------------------------------------------------
    ax.text(6, 0.75,
            r"$\mathcal{K}_2/h\mathcal{K}_2 \cong \mathbb{Z}/55\mathbb{Z} = \mathbb{Z}/D\mathbb{Z}$"
            r"  for ALL rows with $d=2$",
            ha="center", color=AX, fontsize=10.5, fontweight="bold")
    ax.text(6, 0.30,
            r"Coprime case $d=1$: single sheet, $h=2Y^z-3$, "
            r"$\mathcal{K}_1/h\mathcal{K}_1\cong\mathbb{Z}/D\mathbb{Z}$  (RE-R4)",
            ha="center", color=GREY, fontsize=9, style="italic")

    save(fig, "fig_sheet_necklace")


# ── P5: fig_quotient_ring_clock — clock picture for Z[Y]/(Y^5-2)  (§4 primer)

def fig_quotient_ring_clock():
    """5-position clock for Z[Y]/(Y^5=2), then dual constraint pins γ=6."""
    u, n, D, gam = 5, 8, 13, 6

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

    def draw_clock(ax, highlight=None, arrow_k=None, arrow_label="",
                   subtitle="", title=""):
        theta = np.linspace(0, 2 * np.pi, 300)
        ax.plot(R * np.cos(theta), R * np.sin(theta),
                color=GRID, lw=1.0, alpha=0.7)
        ax.set_title(title, color=AX, fontsize=9.5, pad=6)

        node_labels = ["$1$", "$Y$", r"$Y^2$", r"$Y^3$", r"$Y^4$"]
        node_sublab = ["$=Y^0$", "", "", "", ""]

        for k in range(u):
            col = GOLD if (highlight and k == highlight) else BLUE
            sz  = 280 if (highlight and k == highlight) else 160
            ax.scatter(xs[k], ys[k], s=sz, color=col, zorder=5,
                       edgecolors=BG, linewidths=1.2)
            lr = R + 0.36
            ax.text(lr * np.cos(angles[k]), lr * np.sin(angles[k]),
                    node_labels[k], ha="center", va="center",
                    color=col, fontsize=11, fontweight="bold")

        # Arrow from Y^4 back to 1 (the wrap-around Y^5=2)
        ax.annotate("",
                    xy=(xs[0] - 0.14, ys[0] - 0.08),
                    xytext=(xs[u-1] + 0.10, ys[u-1] + 0.04),
                    arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.8,
                                    connectionstyle="arc3,rad=-0.5",
                                    mutation_scale=14))
        ax.text(-0.05, -1.82, r"$Y^5=2$  (wrap)",
                ha="center", color=GREEN, fontsize=9.5, fontweight="bold")

        # Optional extra arrow for specific power
        if arrow_k is not None:
            ax.annotate("",
                        xy=(xs[arrow_k] * 1.02, ys[arrow_k] * 1.02),
                        xytext=(0, 0),
                        arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.0,
                                        mutation_scale=14))
            ax.text(xs[arrow_k] * 0.48 + 0.1, ys[arrow_k] * 0.48,
                    arrow_label, ha="left" if xs[arrow_k] > 0 else "right",
                    va="center", color=RED, fontsize=9)

        if subtitle:
            ax.text(0, -2.0, subtitle, ha="center", color=GREY, fontsize=8.5,
                    style="italic")

    # Left: the clock itself, with Y^8 traced
    draw_clock(ax1,
               highlight=3,   # Y^8 mod 5 = Y^3
               arrow_k=3,
               arrow_label=r"$Y^8\equiv2Y^3$",
               subtitle=r"$Y^8=Y^3\cdot Y^5=Y^3\cdot2=2Y^3$  (reduce using $Y^5=2$)",
               title=r"$\mathbb{Z}[Y]/(Y^5-2)$:  five basis monomials")

    # Right: second constraint Y^8=3 pins γ
    draw_clock(ax2,
               highlight=3,
               arrow_k=3,
               arrow_label=r"$Y^3$  position",
               subtitle="",
               title=r"Adding $Y^8=3$: constraint on $Y^3$")

    # Overlay the constraint boxes on ax2
    ax2.text(0, 0.85,
             r"From $Y^5=2$:  $Y^8\equiv 2Y^3\;(\mathrm{mod}\;Y^5-2)$",
             ha="center", color=TEAL, fontsize=9.5)
    ax2.text(0, 0.52,
             r"Second constraint: $Y^8=3$",
             ha="center", color=RED, fontsize=9.5)
    ax2.text(0, 0.18,
             r"$\Rightarrow$  $2Y^3\equiv3$  $\Rightarrow$  $Y^3\equiv3/2\;(\mathrm{mod}\;13)$",
             ha="center", color=GOLD, fontsize=9.5, fontweight="bold")
    ax2.text(0, -0.18,
             r"$3/2\equiv3\cdot7=21\equiv8\;(\mathrm{mod}\;13)$",
             ha="center", color=GREY, fontsize=9)
    ax2.text(0, -0.52,
             r"$Y^3\equiv8$,  $Y\equiv8^{1/3}$ s.t. $Y^5\equiv2\;(\mathrm{mod}\;13)$",
             ha="center", color=GREY, fontsize=8.5)
    ax2.text(0, -0.90,
             r"Unique solution: $Y\equiv\gamma=6$  ($6^5\equiv2$, $6^8\equiv3$)",
             ha="center", color=GREEN, fontsize=9.5, fontweight="bold")
    ax2.text(0, -1.30,
             r"$\mathcal{K}_{8,5}=\mathbb{Z}[Y,Y^{-1}]/(Y^5-2,Y^8-3)\cong\mathbb{Z}/13\mathbb{Z}$",
             ha="center", color=AX, fontsize=9)
    ax2.text(0, -1.65,
             r"The two constraints pin $Y$ to $\gamma=6$ mod $D=13$",
             ha="center", color=GOLD, fontsize=8.5, style="italic")

    fig.suptitle(
        r"Quotient ring primer:  $\mathbb{Z}[Y]/(Y^5-2)$ is a 5-dim $\mathbb{Z}$-module "
        r"where $Y^5$ is rewritten as $2$.  Adding $Y^8=3$ pins $Y$ to $\gamma=6\;(\mathrm{mod}\;13)$.",
        color=AX, fontsize=10, y=1.02)
    plt.tight_layout()
    save(fig, "fig_quotient_ring_clock")


# ── P6: fig_extension_twist — sheared vs orthogonal lattice  (§3 primer) ─────

def fig_extension_twist():
    """2D picture: non-split (sheared lattice) vs split (direct sum).
    Uses concrete numbers from row (5,3): rho=23, D=5, rho mod D = 3."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6.0), facecolor=BG)
    for ax in (ax1, ax2):
        _dark(fig, ax)

    def draw_lattice(ax, shear, title, color_main, label_pts=True,
                     extra_text=""):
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
        ax.annotate("", xy=tuple(e1), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.0,
                                    mutation_scale=14))
        ax.annotate("", xy=tuple(e2), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.0,
                                    mutation_scale=14))
        ax.text(e1[0] + 0.08, e1[1] + 0.12, r"$e_1$",
                color=TEAL, fontsize=10, fontweight="bold")
        ax.text(e2[0] + 0.08, e2[1] + 0.12, r"$e_2$",
                color=RED, fontsize=10, fontweight="bold")

        if extra_text:
            ax.text(0, -lim + 0.35, extra_text, ha="center",
                    color=GOLD, fontsize=9, style="italic")

    # Left: non-split (shear = ρ mod D = 3)
    draw_lattice(ax1, shear=0.6,
                 title=r"Non-split:  $\rho(w)\not\equiv0\;(\mathrm{mod}\;D)$",
                 color_main=RED,
                 extra_text=r"Row $(5,3)$: $\rho=23$, $\rho\,\mathrm{mod}\,5=3$"
                             r"  — grid is sheared by $3/5$")
    ax1.text(0, -2.7,
             r"$e_2=(\rho/D)\,e_1+e_2^{\mathrm{free}}$  — no integer splitting",
             ha="center", color=RED, fontsize=8.5)

    # Right: split (shear = 0, direct product)
    draw_lattice(ax2, shear=0.0,
                 title=r"Split:  $D\mid\rho(w)$",
                 color_main=GREEN,
                 extra_text=r"$\rho(w)\equiv0\;(\mathrm{mod}\;D)$  — grid is orthogonal")
    ax2.text(0, -2.7,
             r"$e_1,e_2$ orthogonal:  $\mathbb{Z}_{3^u}\oplus\mathbb{Z}_{2^n}$",
             ha="center", color=GREEN, fontsize=8.5)

    fig.suptitle(
        r"Monodromy extension primer  (RE-R2):  "
        r"the off-diagonal entry $\rho(w)$ shears the lattice."
        "\n"
        r"$D\mid\rho(w)$  $\Leftrightarrow$  lattice unshears by an integer conjugation"
        r"  $\Leftrightarrow$  direct-product structure  $\Leftrightarrow$  admissible.",
        color=AX, fontsize=10, y=1.03)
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
    rt, _ = res_perm(n, u)        # (0,3,1,4,2)
    qt = [Q[rt[t]] for t in range(u)]  # (2,0,0,-1,1)

    fig, ax = fig_ax(12, 5.5)
    ax.axis("off")
    ax.set_xlim(-0.5, 11.5)
    ax.set_ylim(-1.0, 4.5)

    ax.set_title(
        r"Gap divisibility primer  (Lemma 5.3)  —  $(8,5,3)$, $Q=2+X^2-X^4$"
        "\n"
        r"Temporal $q_t=[X^{r_t}]Q$: occupied sources force 3-power divisibility on repayment coefficients",
        color=AX, fontsize=10, pad=8)

    # Timeline positions
    tx = [1.5 + 2.0 * t for t in range(u)]
    ty_main = 2.6

    # Draw timeline rail
    ax.plot([tx[0] - 0.6, tx[-1] + 0.6], [ty_main, ty_main],
            color=GREY, lw=1.5, alpha=0.7)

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
        ax.scatter(tx[t], ty_main, s=sz, color=col, zorder=5,
                   edgecolors=BG, linewidths=1.5, alpha=0.9)
        # q_t label above node
        lab = f"$q_{t}={qt[t]}$"
        ax.text(tx[t], ty_main + 0.55, lab,
                ha="center", va="bottom", color=col,
                fontsize=10, fontweight="bold" if is_occ else "normal")
        # t label below
        ax.text(tx[t], ty_main - 0.45,
                f"$t={t}$\n$r_t={rt[t]}$",
                ha="center", va="top", color=AX, fontsize=8.5)

    # Highlight zero run t=1,2
    x_z0 = tx[1] - 0.45
    x_z1 = tx[2] + 0.45
    ax.axvspan(x_z0, x_z1, ymin=0.35, ymax=0.75, color=GOLD, alpha=0.12)
    ax.annotate("", xy=(x_z1, ty_main + 0.12),
                xytext=(x_z0, ty_main + 0.12),
                arrowprops=dict(arrowstyle="<->", color=GOLD, lw=2.0,
                                mutation_scale=12))
    ax.text((tx[1] + tx[2]) / 2, ty_main + 0.88,
            r"zero run  $\ell=2$",
            ha="center", color=GOLD, fontsize=10, fontweight="bold")

    # Forcing arrows: the zero run forces 3^ℓ | η at the preceding occupied source
    ax.annotate("",
                xy=(tx[0], ty_main - 0.62),
                xytext=((tx[1] + tx[2]) / 2, ty_main - 0.62),
                arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.8,
                                mutation_scale=13,
                                connectionstyle="arc3,rad=0.0"))
    ax.text((tx[0] + (tx[1]+tx[2])/2)/2, ty_main - 1.0,
            r"$3^2\mid\eta_0$  (recurrence forces $3^\ell$ divisibility)",
            ha="center", color=TEAL, fontsize=9.5, fontweight="bold")

    # Recurrence annotation on right
    ax.text(10.5, ty_main + 1.8,
            r"Recurrence at zero source $t=1$:",
            ha="left", color=GREY, fontsize=9)
    ax.text(10.5, ty_main + 1.35,
            r"$2^{1+a_1}\eta_2 - 3\eta_1 = q_1 = 0$",
            ha="left", color=GREY, fontsize=9)
    ax.text(10.5, ty_main + 0.90,
            r"$\Rightarrow$  $3\mid\eta_1$",
            ha="left", color=TEAL, fontsize=9)
    ax.text(10.5, ty_main + 0.45,
            r"Similarly at $t=2$: $3\mid\eta_1\Rightarrow3^2\mid\eta_0$",
            ha="left", color=TEAL, fontsize=9)

    # Lemma annotation
    ax.text(6, -0.7,
            r"Lemma 5.3: a run of $\ell$ consecutive zero sources forces $3^\ell\mid\eta$"
            r" at the preceding occupied source,",
            ha="center", color=GREY, fontsize=8.5, style="italic")
    ax.text(6, -0.95,
            r"building the $\|B\|_p$ lower bound in Thm 5.1",
            ha="center", color=GREY, fontsize=8.5, style="italic")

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
        y_vals = [j * Ly_scale for j in range(-int(lim/Ly_scale)-1, int(lim/Ly_scale)+2)
                  if abs(j * Ly_scale) <= lim + 0.05]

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
        ax.annotate("", xy=(1, 0), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.0,
                                    mutation_scale=13))
        ax.annotate("", xy=(0, Ly_scale), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.0,
                                    mutation_scale=13))
        ax.text(1.08, 0.08, r"$e_0$", color=TEAL, fontsize=10, fontweight="bold")
        ax.text(0.10, Ly_scale + 0.08, r"$e_1=2^{-L_1}$",
                color=RED, fontsize=10, fontweight="bold")

        if note:
            ax.text(0, -lim + 0.4, note, ha="center", color=GREY,
                    fontsize=8.5, style="italic")

    draw_lat(ax1, Ly=0,
             title=r"$L=(0,0)$:  $\Lambda_L=\mathbb{Z}^2$ (standard)",
             color_lat=BLUE,
             note=r"Both axes have integer steps; $2^{L_t}y_t\in\mathbb{Z}$ trivially")

    draw_lat(ax2, Ly=1,
             title=r"$L=(0,1)$:  $\Lambda_L$ finer in $y_1$-direction",
             color_lat=GREEN,
             note=r"$y_1$ must be a half-integer: $2^1 y_1\in\mathbb{Z}$")

    # Coset annotation on ax2
    ax2.text(0, 2.35,
             r"Coset representative: $2^{-L}=(1,\,1/2)$",
             ha="center", color=GOLD, fontsize=9.5, fontweight="bold")
    ax2.text(0, 1.95,
             r"$[2^{-L}]\in\Lambda_L/\mathcal{G}_a\Lambda_L$  — bridge gauge class",
             ha="center", color=GOLD, fontsize=9)
    ax2.scatter(1, 0.5, s=280, color=GOLD, zorder=7, edgecolors=BG, linewidths=1.5)
    ax2.text(1.12, 0.60, r"$(1,\frac{1}{2})$", color=GOLD, fontsize=9.5)

    fig.suptitle(
        r"Weighted lattice primer  (RE-R5):  "
        r"$\Lambda_L=\{y\in\mathbb{Q}^u : 2^{L_t}y_t\in\mathbb{Z}\;\forall\,t\}$."
        "\n"
        r"Taller bridge ($L_t>0$) → finer $y_t$ step → lattice is larger in that coordinate."
        r"  The bridge gauge class $[2^{-L}]$ encodes which coset $F(L)$ occupies.",
        color=AX, fontsize=10, y=1.03)
    plt.tight_layout()
    save(fig, "fig_weighted_lattice")


# ─────────────────────────────────────────────────────────────────────────────
# Registry and CLI
# ─────────────────────────────────────────────────────────────────────────────

FIGURES = {
    "fig01": fig01, "fig02": fig02, "fig03": fig03, "fig04": fig04,
    "fig05": fig05, "fig06": fig06, "fig07": fig07, "fig08": fig08,
    "fig09": fig09, "fig10": fig10, "fig11": fig11, "fig12": fig12,
    # Primer figures
    "fig_height_to_poly":       fig_height_to_poly,
    "fig_snf_steps":            fig_snf_steps,
    "fig_2adic_depth":          fig_2adic_depth,
    "fig_sheet_necklace":       fig_sheet_necklace,
    "fig_quotient_ring_clock":  fig_quotient_ring_clock,
    "fig_extension_twist":      fig_extension_twist,
    "fig_gap_recurrence_tree":  fig_gap_recurrence_tree,
    "fig_weighted_lattice":     fig_weighted_lattice,
}

if __name__ == "__main__":
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(FIGURES)
    unknown = [t for t in targets if t not in FIGURES]
    if unknown:
        print(f"Unknown figures: {unknown}")
        print(f"Available: {list(FIGURES)}")
        sys.exit(1)
    for name in targets:
        print(f"generating {name}...")
        FIGURES[name]()
    print(f"\nDone — {len(targets)} figure(s) in {OUTDIR}")
