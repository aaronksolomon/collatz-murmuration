"""Render parity-necklace obstruction maps for fixed cycle rows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from math import gcd, log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

import matplotlib.pyplot as plt
import numpy as np

from collatz.cycles import all_words_with_u, canonical_parity_vector, cycle_denominator, rho_vector
from tools.probe_cycle_obstructions import primitive_period


def as_word(word: tuple[int, ...]) -> str:
    return "".join(map(str, word))


def row_data(
    n: int, u: int, *, primitive_only: bool
) -> tuple[int, list[tuple[int, ...]], list[int]]:
    """Return denominator, canonical words, and obstruction gcd values."""
    denominator = abs(cycle_denominator((1,) * u + (0,) * (n - u)))
    seen: set[tuple[int, ...]] = set()
    words: list[tuple[int, ...]] = []
    gcds: list[int] = []

    for word in all_words_with_u(n, u):
        canonical = canonical_parity_vector(word)
        if canonical in seen:
            continue
        seen.add(canonical)
        if primitive_only and primitive_period(canonical) != n:
            continue
        words.append(canonical)
        gcds.append(gcd(denominator, abs(rho_vector(canonical)[0])))

    order = sorted(range(len(words)), key=lambda index: (gcds[index], words[index]), reverse=True)
    return denominator, [words[index] for index in order], [gcds[index] for index in order]


def render_map(n: int, u: int, output: Path, *, primitive_only: bool, max_rows: int | None) -> None:
    """Render a parity-word matrix with a side band for obstruction strength."""
    denominator, words, gcds = row_data(n, u, primitive_only=primitive_only)
    if max_rows is not None:
        words = words[:max_rows]
        gcds = gcds[:max_rows]
    if not words:
        raise ValueError("no words to render")

    bit_matrix = np.array(words, dtype=float)
    strength = np.array(
        [0.0 if value <= 1 else log2(value) / log2(denominator) for value in gcds],
        dtype=float,
    )
    side_band = np.repeat(strength[:, None], max(1, len(words[0]) // 5), axis=1)
    separator = np.full((len(words), 1), 0.5)
    image = np.concatenate([bit_matrix, separator, side_band], axis=1)

    output.parent.mkdir(parents=True, exist_ok=True)
    height = min(14, max(5, len(words) / 1800))
    width = max(8, len(words[0]) / 2.2)
    fig, ax = plt.subplots(figsize=(width, height), dpi=180)
    ax.imshow(image, aspect="auto", cmap="Greys", interpolation="nearest", vmin=0, vmax=1)
    ax.set_title(
        f"Obstruction map n={n}, u={u}, D={denominator}, rows={len(words)}",
        fontsize=9,
    )
    ax.set_xlabel("parity word; right band = log2(gcd(D,rho))/log2(D)")
    ax.set_ylabel("necklaces sorted by obstruction strength")
    ax.set_xticks([])
    ax.set_yticks([])
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)
    print(output)
    for word, value in zip(words[:8], gcds[:8], strict=True):
        print(f"  gcd={value:<12} word={as_word(word)}")


def parse_row(row: str) -> tuple[int, int]:
    try:
        n_text, u_text = row.split(",", maxsplit=1)
        return int(n_text), int(u_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form n,u") from exc


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", type=parse_row, required=True, help="Fixed row as n,u.")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--primitive-only", action="store_true")
    parser.add_argument("--max-rows", type=int)
    args = parser.parse_args()

    n, u = args.row
    render_map(
        n,
        u,
        args.output,
        primitive_only=args.primitive_only,
        max_rows=args.max_rows,
    )


if __name__ == "__main__":
    main()
