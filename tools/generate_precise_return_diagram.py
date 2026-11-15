"""Render the schematic for Theorem 1(b); no trajectory data or search."""

from pathlib import Path


def main() -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    root = Path(__file__).resolve().parents[1]
    output = root / "docs/research/integer-admissibility/precise-return-paper/manuscript/paper"
    output.mkdir(exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
    fig, ax = plt.subplots(figsize=(9.4, 3.1))
    ax.set(xlim=(0, 10), ylim=(0, 3))
    ax.axis("off")
    ax.text(
        5, 2.75, r"Theorem 1(b): $x\to\infty$,  $n=x^{o(1)}$,  $|y-x|\leq x^{1-\varepsilon}$", ha="center", fontsize=12
    )
    boxes = [
        (1.1, 1.85, "Entrance\n" + r"$x_0=x$"),
        (5, 0.78, "An actual odd source\n" + r"$x_j=m=x^{o(1)}$,  $j<n$"),
        (8.9, 1.85, "Return endpoint\n" + r"$x_n=y\sim x$"),
    ]
    for x, y, label in boxes:
        ax.text(
            x,
            y,
            label,
            ha="center",
            va="center",
            linespacing=1.6,
            bbox={"boxstyle": "round,pad=0.6", "facecolor": "#f2f5f7", "edgecolor": "#284658"},
        )
    for start, end in [((2.25, 1.7), (3.65, 0.95)), ((6.35, 0.95), (7.75, 1.7))]:
        ax.annotate("", xy=end, xytext=start, arrowprops={"arrowstyle": "->", "lw": 1.8, "color": "#284658"})
    ax.text(2.95, 0.98, "Descent", ha="center", fontsize=10)
    ax.text(7.03, 0.73, "Recovery", ha="center", fontsize=10)
    ax.text(7.3, 0.22, r"$y/m^A\to\infty$ for every fixed $A>0$", ha="center", fontsize=10)
    ax.text(1.9, 0.23, "One path; arrows need not be monotone.", ha="center", fontsize=9, color="#444444")
    fig.tight_layout(pad=0.5)
    path = output / "descent-recovery.png"
    fig.savefig(path, dpi=300, facecolor="white")
    plt.close(fig)
    print(path)


if __name__ == "__main__":
    main()
