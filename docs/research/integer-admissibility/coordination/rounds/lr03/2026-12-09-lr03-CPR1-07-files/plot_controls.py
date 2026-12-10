"""Render four published native paths from the BASALT3/01 exact witness shard."""
import json
from fractions import Fraction
from math import log2
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "2026-12-06-lr03-BASALT3-01-files" / "witnesses-01.jsonl"


def main():
    records = [json.loads(line)["least"] for line in SOURCE.read_text().splitlines()]
    by_start = {int(record["start"]): record for record in records}
    figure, axes = plt.subplots(1, 2, figsize=(11, 4.9), layout="constrained")
    for axis, (clock, starts, title) in zip(axes, (
        (9, (1763, 1749), "One of two paths exceeds the correction cap"),
        (15, (112867, 112853), "Both fit the cap. One admits the prior odd step."),
    )):
        for start, color, style in zip(starts, ("#125780", "#a74620"), ("-", "--")):
            r = by_start[start]
            values = list(map(int, r["states"]))
            parities = "".join(str(x % 2) for x in values[:-1])
            if parities != r["word"] or any(
                y != ((3*x+1)//2 if x % 2 else x//2) for x, y in zip(values, values[1:])
            ):
                raise ValueError(f"Native replay failed for {start}")
            if values.index(31) != clock or values[-1] != 242 or int(r["lift"]) != 0:
                raise ValueError(f"First-hit or endpoint mismatch for {start}")
            product = Fraction(1)
            for x in values[:-1]:
                if x % 2:
                    product *= Fraction(3*x+1, 3*x)
            fits = product <= Fraction(94, 93)**3
            prior_odd = (2*start-1) % 3 == 0
            if fits != (start != 1749) or (clock == 15 and prior_odd != (start == 112853)):
                raise ValueError(f"Unexpected control outcome for {start}")
            root_share = Fraction(int(r["root_share"]["numerator"]), int(r["root_share"]["denominator"]))
            p = log2(start / abs(start-values[-1]))
            verdict = ("fits cap" if fits else "over cap") if clock == 9 else (
                "odd predecessor" if prior_odd else "no odd predecessor")
            axis.plot(range(len(values)), [log2(x) for x in values], style, color=color,
                      lw=2, label=f"{start:,} · {verdict} · R {float(root_share):.4g}\nP_end {p:.4f} bits · Q_end {p/log2(start):.5f}")
        axis.axvline(clock, color="#65737c", alpha=.55, lw=1)
        axis.annotate("first 31", (clock, log2(31)), xytext=(4, 9), textcoords="offset points")
        axis.set(title=title, xlabel="Shortcut steps from original entrance", ylabel="log₂ integer state")
        axis.title.set_fontsize(11)
        axis.grid(alpha=.17)
        axis.legend(frameon=False, loc="upper right", fontsize=8)
    figure.suptitle("The same residue and first landing can carry different costs", fontsize=15)
    figure.savefig(HERE / "native-controls.png", dpi=150)
    plt.close(figure)


if __name__ == "__main__":
    main()
