"""Render an outreach poster from the existing SZA 21/13 spectrum; no new search."""

from __future__ import annotations

import json
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/collatz-poster-mpl")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "working_data/sparse_zero_avoidance/sza_spectral_supply_heldout_21_13_20260808"
OUTPUT = ROOT / "working_data/fourier-poster"
D = 502_829
COUNT = 9_690
TARGET = 274_096
BINS = 4096
BG = "#070914"
INK = "#eef2fc"
MUTED = "#939fb8"
CYAN = "#77e6df"
GOLD = "#ffcf89"
PHASE = LinearSegmentedColormap.from_list("phase", ["#ba78ed", "#688bff", "#60d9e4", "#f5df8d", "#ff8f9b", "#ba78ed"])


def load_data(output: Path = OUTPUT) -> tuple[np.ndarray, np.ndarray, dict[str, float | int]]:
    """Validate the saved floating-point spectrum against the exact histogram."""
    bridges = pd.read_csv(f"{SOURCE}_bridges.csv", usecols=["obstruction_residue", "target_residue"])
    if len(bridges) != COUNT or not (bridges.target_residue == TARGET).all():
        raise ValueError("Unexpected source bridge domain")
    histogram = np.bincount(bridges.obstruction_residue.to_numpy(), minlength=D)
    print(f"[load] {len(bridges):,} saved bridges; reading spectrum", flush=True)
    frame = pd.read_csv(f"{SOURCE}_spectrum.csv", usecols=["frequency", "z_real", "z_imag"])
    if not np.array_equal(frame.frequency.to_numpy(), np.arange(D)):
        raise ValueError("Incomplete or unordered spectrum")
    spectrum = (frame.z_real.to_numpy() + 1j * frame.z_imag.to_numpy()) / COUNT
    recomputed = np.fft.ifft(histogram) * D / COUNT
    error = float(np.max(np.abs(spectrum - recomputed)))
    energy = float(np.vdot(spectrum, spectrum).real)
    parseval = float(D * np.dot(histogram, histogram) / COUNT**2)
    if error > 1e-10 or abs(energy - parseval) > 1e-9:
        raise ArithmeticError("Spectrum reconstruction or Parseval validation failed")
    # Reduce integer phases before exponentiation to avoid large-angle error.
    residues = (np.arange(D, dtype=np.int64) * TARGET) % D
    terms = COUNT / D * spectrum * np.exp(-2j * np.pi * residues / D)
    target_error = float(abs(terms.sum() - histogram[TARGET]))
    if target_error > 1e-9:
        raise ArithmeticError("Target inversion validation failed")
    stats = {
        "n": 21,
        "u": 13,
        "D": D,
        "bridges": COUNT,
        "occupied_residues": int(np.count_nonzero(histogram)),
        "target": TARGET,
        "target_count": int(histogram[TARGET]),
        "total_energy": energy,
        "nonzero_mode_energy": energy - 1,
        "parseval_rhs": parseval,
        "spectrum_max_error": error,
        "target_inversion_error": target_error,
        "display_bins": BINS,
    }
    (output / "validation.json").write_text(json.dumps(stats, indent=2) + "\n")
    print(f"[validated] Parseval energy={energy:.9f}; target error={target_error:.3g}", flush=True)
    return histogram, spectrum, stats


def bin_spectrum(spectrum: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Retain the strongest non-DC frequency in each contiguous angular bin."""
    edges = np.linspace(1, D, BINS + 1, dtype=int)
    energy = abs(spectrum) ** 2
    peaks = np.array([left + np.argmax(energy[left:right]) for left, right in zip(edges[:-1], edges[1:])])
    angles = 2 * np.pi * peaks / D
    heights = np.clip((np.log10(energy[peaks]) + 6) / 6, 0, 1)
    phase = (np.angle(spectrum[peaks]) + np.pi) / (2 * np.pi)
    pd.DataFrame(
        {
            "bin_start": edges[:-1],
            "bin_stop_exclusive": edges[1:],
            "peak_frequency": peaks,
            "peak_energy": energy[peaks],
            "phase_radians": np.angle(spectrum[peaks]),
        }
    ).to_csv(OUTPUT / "display-bins.csv", index=False)
    return angles, heights, PHASE(phase)


def draw_spectrum(fig: plt.Figure, spectrum: np.ndarray) -> None:
    ax = fig.add_axes([0.025, 0.335, 0.95, 0.51])
    ax.set_aspect("equal")
    ax.set(xlim=(-1.04, 1.04), ylim=(-1.04, 1.04))
    ax.axis("off")
    angle, height, colors = bin_spectrum(spectrum)
    # Frequency zero is at twelve o'clock; frequency increases clockwise.
    vectors = np.column_stack((np.sin(angle), np.cos(angle)))
    end = 0.28 + 0.68 * height
    segments = np.stack((0.28 * vectors, end[:, None] * vectors), axis=1)
    colors[:, 3] = 0.25 + 0.75 * height
    for width, alpha in [(5.5, 0.025), (2, 0.10), (0.42, None)]:
        ax.add_collection(LineCollection(segments, colors=colors, linewidths=width, alpha=alpha))
    tips = end[:, None] * vectors
    ax.scatter(tips[:, 0], tips[:, 1], s=0.45, c=colors, linewidths=0)
    theta = np.linspace(0, 2 * np.pi, 1000)
    for exponent in [-6, -4, -2, 0]:
        radius = 0.28 + 0.68 * (exponent + 6) / 6
        ax.plot(radius * np.sin(theta), radius * np.cos(theta), color="#626e8c", lw=0.45, alpha=0.27)
        ax.text(
            0.025,
            radius + 0.012,
            f"$10^{{{exponent}}}$",
            color=MUTED,
            fontsize=7,
            bbox={"facecolor": BG, "edgecolor": "none", "pad": 0.7},
        )
    for x, y, label in [(0, 1.035, "k / D = 0"), (1.015, 0, "¼"), (0, -1.01, "½"), (-1.015, 0, "¾")]:
        ax.text(x, y, label, color=MUTED, fontsize=9, ha="center", va="center")
    ax.text(0, 0.09, "502,829", color=INK, ha="center", fontsize=26, fontweight="bold")
    ax.text(0, 0.015, "FOURIER MODES", color=MUTED, ha="center", fontsize=9)
    ax.text(0, -0.08, r"$\widehat{\mu}(k)=\sum_r\mu(r)e^{2\pi i kr/D}$", color=INK, ha="center", fontsize=13)
    ax.text(0, -0.155, "DC MODE OMITTED FROM RING", color=MUTED, ha="center", fontsize=6.5)


def style_axis(ax: plt.Axes) -> None:
    ax.set_facecolor(BG)
    ax.tick_params(colors=MUTED, labelsize=7, length=0, pad=5)
    for spine in ax.spines.values():
        spine.set_visible(False)


def draw_residues(fig: plt.Figure, histogram: np.ndarray) -> None:
    fig.text(0.07, 0.239, "01 / SPARSE IN ARITHMETIC SPACE", color=INK, fontsize=11, fontweight="bold")
    ax = fig.add_axes([0.07, 0.135, 0.38, 0.088])
    style_axis(ax)
    edges = np.linspace(0, D, 257, dtype=int)
    counts = np.array([histogram[a:b].sum() for a, b in zip(edges[:-1], edges[1:])])
    ax.bar(edges[:-1] / D, counts, width=np.diff(edges) / D, align="edge", color=CYAN, linewidth=0, alpha=0.8)
    ax.set(xlim=(0, 1), xticks=[0, 0.5, 1])
    ax.set_xlabel("RESIDUE r / D", fontsize=7, color=MUTED, labelpad=7)
    ax.text(0, 1.06, "BRIDGES PER RESIDUE BIN", transform=ax.transAxes, color=MUTED, fontsize=7)
    fig.text(0.07, 0.09, "9,688 occupied residues · 1.93% of the modulus", color=CYAN, fontsize=9)
    fig.text(0.07, 0.075, "256 contiguous bins; exact bridge counts summed.", color=MUTED, fontsize=8)


def draw_cancellation(fig: plt.Figure, spectrum: np.ndarray) -> None:
    fig.text(0.54, 0.239, "02 / PHASES CANCEL AT THE TARGET", color=INK, fontsize=11, fontweight="bold")
    residues = (np.arange(D, dtype=np.int64) * TARGET) % D
    terms = COUNT / D * spectrum * np.exp(-2j * np.pi * residues / D)
    path = np.concatenate(([0j], np.cumsum(terms)))
    indices = np.unique(np.concatenate((np.arange(0, len(path), 96), [1, len(path) - 1])))
    sample = path[indices]
    pd.DataFrame({"terms_added": indices, "real": sample.real, "imag": sample.imag}).to_csv(
        OUTPUT / "cancellation-path.csv", index=False
    )
    ax = fig.add_axes([0.54, 0.133, 0.39, 0.091])
    style_axis(ax)
    vertices = np.column_stack((sample.real, sample.imag))
    segments = np.stack((vertices[:-1], vertices[1:]), axis=1)
    ax.add_collection(LineCollection(segments, cmap="cool", array=indices[:-1] / D, linewidths=0.6, alpha=0.65))
    ax.autoscale()
    ax.scatter([0], [0], color=GOLD, s=15, zorder=5)
    ax.annotate("return to 0", (0, 0), xytext=(7, -14), textcoords="offset points", color=GOLD, fontsize=7)
    ax.set_xlabel("REAL PART", color=MUTED, fontsize=7, labelpad=7)
    ax.text(0, 1.06, "COMPLEX PARTIAL SUMS", transform=ax.transAxes, color=MUTED, fontsize=7)
    fig.text(0.54, 0.09, "Target residue 274,096 · exact count 0", color=GOLD, fontsize=9)
    fig.text(0.54, 0.075, "Frequency order; every 96th partial sum displayed.", color=MUTED, fontsize=8)


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    histogram, spectrum, stats = load_data()
    plt.rcParams.update({"font.family": "DejaVu Sans", "savefig.facecolor": BG})
    fig = plt.figure(figsize=(12, 16), facecolor=BG)
    fig.text(0.07, 0.954, "C O L L A T Z   /   H A R M O N I C   A N A L Y S I S", color=MUTED, fontsize=10)
    fig.text(0.065, 0.909, "ARITHMETIC INTERFERENCE", color=INK, fontsize=33, fontweight="bold")
    fig.text(0.07, 0.878, "Sparse residues. A rich spectrum. Exact cancellation.", color="#c1cce0", fontsize=15)
    fig.text(0.07, 0.851, "9,690 LEGAL BRIDGES", color=CYAN, fontsize=10, fontweight="bold")
    fig.text(0.54, 0.851, r"$(n,u)=(21,13)\quad D=2^{21}-3^{13}=502{,}829$", color=MUTED, fontsize=11)
    print("[render] Drawing spectral annulus and companion panels", flush=True)
    draw_spectrum(fig, spectrum)
    fig.text(
        0.07, 0.302, r"RADIUS: $|\widehat\mu(k)|^2$ · LOG SCALE     /     HUE: COMPLEX PHASE", color=INK, fontsize=10
    )
    fig.text(
        0.07,
        0.283,
        "4,096 contiguous frequency bins; each ray shows its strongest mode. Brighter rays carry more energy.",
        color=MUTED,
        fontsize=8,
    )
    key = fig.add_axes([0.71, 0.317, 0.22, 0.009])
    key.imshow(np.linspace(0, 1, 256)[None, :], cmap=PHASE, aspect="auto", extent=(-np.pi, np.pi, 0, 1))
    key.set(yticks=[], xticks=[-np.pi, 0, np.pi], xticklabels=["−π", "0", "+π"])
    key.tick_params(colors=MUTED, labelsize=7, length=0, pad=3)
    for spine in key.spines.values():
        spine.set_visible(False)
    fig.text(
        0.07,
        0.327,
        r"$\sum_k|\widehat\mu(k)|^2=D\sum_r\mu(r)^2=$" + f" {stats['total_energy']:.3f}",
        color=INK,
        fontsize=13,
    )
    draw_residues(fig, histogram)
    draw_cancellation(fig, spectrum)
    fig.text(
        0.07,
        0.058,
        r"$\mu(r)$ is the fraction of legal bridges whose rooted mechanical loss equals $r$ modulo $D$.",
        color=MUTED,
        fontsize=8,
    )
    fig.text(0.07, 0.042, "Energy records magnitude. Target counts depend on phase as well.", color=INK, fontsize=11)
    fig.text(
        0.07,
        0.024,
        "Finite saved legal-bridge census; floating-point Fourier transform. "
        "No general cycle exclusion is claimed.  /  PROTOTYPE 01",
        color=MUTED,
        fontsize=7.5,
    )
    for name, dpi in [("fourier-spectrum.png", 240), ("fourier-spectrum-preview.png", 90)]:
        path = OUTPUT / name
        fig.savefig(path, dpi=dpi)
        print(f"[saved] {path}", flush=True)
    plt.close(fig)
    print("[complete] Poster rendered; source CSVs unchanged", flush=True)


if __name__ == "__main__":
    main()
