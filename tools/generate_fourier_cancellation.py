"""Make a cancellation-focused poster from the saved SZA Fourier census.

Run from the repository root: .venv/bin/python -m tools.generate_fourier_cancellation
"""

from __future__ import annotations

import json

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

from tools.generate_fourier_poster import BG, COUNT, CYAN, GOLD, INK, MUTED, ROOT, TARGET, D, load_data

OUTPUT = ROOT / "working_data/fourier-cancellation"
STRIDE = 16


def make_path(spectrum: np.ndarray) -> np.ndarray:
    """Save every numerical partial sum; validate closure without forcing it."""
    phases = (np.arange(D, dtype=np.int64) * TARGET) % D
    terms = COUNT / D * spectrum * np.exp(-2j * np.pi * phases / D)
    path = np.concatenate(([0j], np.cumsum(terms)))
    if abs(path[-1]) > 1e-9 or abs(terms[0] - COUNT / D) > 1e-12:
        raise ArithmeticError("Partial-sum closure or DC contribution validation failed")
    np.savez_compressed(OUTPUT / "partial-sums.npz", path=path)
    (OUTPUT / "path-validation.json").write_text(
        json.dumps(
            {
                "terms": D,
                "target_count": 0,
                "first_term": float(terms[0].real),
                "accumulated_endpoint_real": float(path[-1].real),
                "accumulated_endpoint_imag": float(path[-1].imag),
                "accumulated_endpoint_error": float(abs(path[-1])),
                "display_stride": STRIDE,
                "equal_axis_scale": True,
            },
            indent=2,
        )
        + "\n"
    )
    print(f"[path] {D:,} terms; endpoint error={abs(path[-1]):.3g}", flush=True)
    return path


def draw_path(fig: plt.Figure, path: np.ndarray) -> None:
    ax = fig.add_axes([0.085, 0.39, 0.85, 0.425], facecolor=BG)
    ax.set_aspect("equal", adjustable="box")
    indices = np.unique(np.concatenate((np.arange(0, len(path), STRIDE), [1, len(path) - 1])))
    vertices = np.column_stack((path[indices].real, path[indices].imag))
    segments = np.stack((vertices[:-1], vertices[1:]), axis=1)
    for width, alpha in [(2.4, 0.018), (0.48, 0.80)]:
        ax.add_collection(
            LineCollection(
                segments,
                cmap="cool",
                array=indices[:-1] / D,
                clim=(0, 1),
                linewidths=width,
                alpha=alpha,
            )
        )
    ax.autoscale()
    ax.margins(x=0.09, y=0.12)
    ax.axhline(0, color="#3b425d", lw=0.5, zorder=0)
    ax.axvline(0, color="#3b425d", lw=0.5, zorder=0)
    ax.tick_params(colors=MUTED, labelsize=8, length=0, pad=7)
    ax.set_xlabel("REAL PART OF THE RUNNING SUM", color=MUTED, fontsize=8, labelpad=10)
    ax.set_ylabel("IMAGINARY PART", color=MUTED, fontsize=8, labelpad=10)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.scatter([0], [0], s=70, facecolor=BG, edgecolor=GOLD, linewidth=1.5, zorder=10)
    ax.scatter([0], [0], s=10, color=GOLD, zorder=11)
    ax.annotate(
        "START / FINISH\nExact count: 0",
        (0, 0),
        xytext=(-95, -46),
        textcoords="offset points",
        color=GOLD,
        fontsize=10,
        linespacing=1.5,
        arrowprops={"arrowstyle": "-", "color": GOLD, "lw": 0.7},
        zorder=12,
        bbox={"facecolor": BG, "edgecolor": "none", "pad": 3},
    )
    ax.annotate(
        "", (path[1].real, path[1].imag), (0, 0), arrowprops={"arrowstyle": "->", "color": GOLD, "lw": 1.0}, zorder=8
    )
    ax.annotate(
        "First contribution\n$k=0$: +0.01927",
        (path[1].real, 0),
        xytext=(40, -48),
        textcoords="offset points",
        color=GOLD,
        fontsize=9,
        linespacing=1.5,
        arrowprops={"arrowstyle": "-", "color": GOLD, "lw": 0.6},
        zorder=12,
        bbox={"facecolor": BG, "edgecolor": "none", "pad": 3},
    )
    ax.text(0.01, 0.029, "502,829", ha="center", va="center", color=INK, fontsize=29, fontweight="bold")
    ax.text(0.01, 0.023, "COMPLEX CONTRIBUTIONS", ha="center", color=MUTED, fontsize=9)
    ax.text(0.01, 0.018, "ONE RECONSTRUCTED COUNT", ha="center", color=MUTED, fontsize=8)


def draw_explanation(fig: plt.Figure) -> None:
    fig.text(0.07, 0.305, "01 / WHAT IS BEING COUNTED?", color=CYAN, fontsize=12, fontweight="bold")
    fig.text(
        0.07,
        0.283,
        "The census contains 9,690 legal bridges: constrained\n"
        "integer paths encoding candidate Collatz cycle patterns.\n"
        "Each has an arithmetic label, its rooted loss modulo D.\n"
        "We ask how many labels equal the target 274,096.",
        color=INK,
        fontsize=10,
        va="top",
        linespacing=1.65,
    )
    fig.text(0.54, 0.305, "02 / WHY DOES THE PATH CLOSE?", color=GOLD, fontsize=12, fontweight="bold")
    fig.text(
        0.54,
        0.283,
        "Fourier inversion writes that count as a sum of complex\n"
        "vectors. Their lengths and angles determine how they add.\n"
        "No bridge has the target label, so the exact sum is zero.\n"
        "The bright loop is the running sum, drawn tip to tail.",
        color=INK,
        fontsize=10,
        va="top",
        linespacing=1.65,
    )
    fig.text(0.07, 0.188, "THE IDENTITY BEHIND THE IMAGE", color=MUTED, fontsize=9, fontweight="bold")
    fig.text(
        0.07, 0.152, r"$C(r_*)=\frac{N}{D}\sum_{k=0}^{D-1}\widehat\mu(k)e^{-2\pi i k r_*/D}=0$", color=INK, fontsize=22
    )
    fig.text(
        0.07,
        0.124,
        r"$\mu(r)$ = fraction of bridges with label $r$;  "
        r"$\widehat\mu(k)=\sum_{r=0}^{D-1}\mu(r)e^{2\pi i kr/D}$.",
        color=MUTED,
        fontsize=10,
    )
    fig.text(0.07, 0.104, r"$N=9{,}690,\quad D=2^{21}-3^{13}=502{,}829,\quad r_*=274{,}096.$", color=MUTED, fontsize=10)
    fig.text(0.07, 0.07, "The path depends on the order of addition. Its final sum does not.", color=INK, fontsize=12)
    fig.text(
        0.07,
        0.047,
        "This is a Fourier-sum path, not a Collatz orbit. The zero count concerns this finite census only.",
        color=MUTED,
        fontsize=8.5,
    )
    fig.text(
        0.07,
        0.029,
        "Saved row (21,13) · Equal axis scales · Every 16th partial sum shown, plus the first term and endpoints",
        color=MUTED,
        fontsize=8,
    )
    fig.text(
        0.07,
        0.015,
        "Exact census; floating-point rendering checked against Fourier inversion.  /  CANCELLATION PROTOTYPE 02",
        color=MUTED,
        fontsize=7.5,
    )


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    _, spectrum, _ = load_data(OUTPUT)
    path = make_path(spectrum)
    plt.rcParams.update({"font.family": "DejaVu Sans", "savefig.facecolor": BG})
    fig = plt.figure(figsize=(12, 16), facecolor=BG)
    fig.text(
        0.07, 0.954, "C O L L A T Z   /   C O U N T I N G   B Y   I N T E R F E R E N C E", color=MUTED, fontsize=9
    )
    fig.text(0.065, 0.913, "THE GEOMETRY OF CANCELLATION", color=INK, fontsize=29, fontweight="bold")
    fig.text(0.07, 0.877, "Half a million complex vectors. A final sum of zero.", color=CYAN, fontsize=16)
    fig.text(
        0.07,
        0.849,
        "Each Fourier mode contributes an arrow in the complex plane. Add the arrows tip to tail:\n"
        "the running sum traces this intricate path, then returns to its starting point.",
        color="#c2cbdd",
        fontsize=11,
        va="top",
        linespacing=1.6,
    )
    print("[render] Drawing enlarged cancellation path", flush=True)
    draw_path(fig, path)
    key = fig.add_axes([0.30, 0.346, 0.40, 0.009])
    key.imshow(np.linspace(0, 1, 256)[None, :], cmap="cool", aspect="auto", extent=(0, D, 0, 1))
    key.set(yticks=[], xticks=[0, D / 2, D], xticklabels=["FIRST MODES", "HALFWAY", "LAST MODES"])
    key.tick_params(colors=MUTED, labelsize=7, length=0, pad=4)
    for spine in key.spines.values():
        spine.set_visible(False)
    fig.text(0.07, 0.348, "COLOR = ADDITION ORDER", color=MUTED, fontsize=8)
    draw_explanation(fig)
    for name, dpi in [("fourier-cancellation.png", 240), ("fourier-cancellation-preview.png", 90)]:
        destination = OUTPUT / name
        fig.savefig(destination, dpi=dpi)
        print(f"[saved] {destination}", flush=True)
    plt.close(fig)
    print("[complete] Cancellation poster rendered", flush=True)


if __name__ == "__main__":
    main()
