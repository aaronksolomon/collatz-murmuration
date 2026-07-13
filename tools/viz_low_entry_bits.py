#!/usr/bin/env python3
"""
Low-entry bit-structure schematic — §6 of the integer-admissibility explainer.

Two aligned horizontal bars show how the cap-B split partitions:
  - top row    : parity word w  into prefix (free) | suffix (integer itinerary)
  - bottom row : residue R      into entry bits (free) | address bits (all zero)

Both bars share the same cap-B boundary, making the coupling
    ℓ_j = 0  ⟹  w_j ≡ q_j (mod 2)   for j ≥ B
immediately visible.

Usage
-----
    python tools/viz_low_entry_bits.py

Output
------
    docs/explanations/integer_admissibility_explainer/fig_low_entry_bits.html
"""
import pathlib

from bokeh.models import Label
from bokeh.plotting import figure, output_file, save

OUTPUT = pathlib.Path(
    "docs/explanations/integer_admissibility_explainer/fig_low_entry_bits.html"
)

# ── schematic parameters (proportional; not tied to any specific row) ─────────
N_BITS  = 20   # total bits shown in schematic
CAP_B   = 6    # cap position

# Colours
GREEN = "#b7e4c7"   # free / unconstrained region
RED   = "#ffc8dd"   # constrained / forced region
EDGE  = "#333333"   # bar outlines
CAP_C = "#cc2200"   # cap-B divider colour


def _label(p: figure, x: float, y: float, text: str, **kw) -> None:
    """Shorthand: add a centred Label at (x, y)."""
    defaults = dict(text_align="center", text_baseline="middle",
                    text_font_size="12px")
    defaults.update(kw)
    p.add_layout(Label(x=x, y=y, text=text, **defaults))


def build(n: int = N_BITS, B: int = CAP_B,
          width: int = 820, height: int = 270) -> figure:
    """Return the paired bit-field Bokeh figure."""

    h       = 0.58          # bar height
    y_w     = 1.55          # y-centre of word-w row
    y_R     = 0.72          # y-centre of residue-R row
    lw      = float(B)      # width of the free (left) region
    rw      = float(n - B)  # width of the constrained (right) region
    lx      = 0.0           # left edge of both bars
    rx      = float(B)      # x where constrained region starts

    p = figure(
        width=width, height=height,
        x_range=(-2.4, n + 0.8),
        y_range=(0.18, 2.18),
        title=(
            "Bit-field structure at cap B — "
            "parity word w (top) and residue R (bottom)"
        ),
        toolbar_location=None,
    )
    p.axis.visible      = False
    p.grid.visible      = False
    p.outline_line_color = None

    # ── word w  (step-ordered: w_0 at left, w_{n-1} at right) ───────────────
    # prefix region — free (green)
    p.rect(x=lx + lw / 2, y=y_w, width=lw, height=h,
           fill_color=GREEN, line_color=EDGE, line_width=1.5)
    # suffix region — forced (red)
    p.rect(x=rx + rw / 2, y=y_w, width=rw, height=h,
           fill_color=RED, line_color=EDGE, line_width=1.5)

    _label(p, lx + lw / 2, y_w + 0.10, "Prefix  w₀ ··· w_{B-1}",
           text_font_size="11px")
    _label(p, lx + lw / 2, y_w - 0.10, "(free)",
           text_font_size="10px", text_color="#225522")

    _label(p, rx + rw / 2, y_w + 0.10,
           "Suffix  w_B ··· w_{n-1}",
           text_font_size="11px")
    _label(p, rx + rw / 2, y_w - 0.10,
           "parity itinerary of q_B  (forced by integer dynamics)",
           text_font_size="10px", text_color="#771133")

    # row label
    p.add_layout(Label(x=-0.2, y=y_w, text="w :",
                       text_align="right", text_baseline="middle",
                       text_font_size="13px", text_font_style="bold"))

    # ── residue R  (\ell_0 at left, \ell_{n-1} at right) ────────────────────
    # entry bits — free (green)
    p.rect(x=lx + lw / 2, y=y_R, width=lw, height=h,
           fill_color=GREEN, line_color=EDGE, line_width=1.5)
    # address bits — all zero (red)
    p.rect(x=rx + rw / 2, y=y_R, width=rw, height=h,
           fill_color=RED, line_color=EDGE, line_width=1.5)

    _label(p, lx + lw / 2, y_R + 0.10,
           "Entry bits  ℓ₀ ··· ℓ_{B-1}",
           text_font_size="11px")
    _label(p, lx + lw / 2, y_R - 0.10, "= x = R  (free)",
           text_font_size="10px", text_color="#225522")

    _label(p, rx + rw / 2, y_R + 0.10,
           "Address bits  ℓ_B ··· ℓ_{n-1}",
           text_font_size="11px")
    _label(p, rx + rw / 2, y_R - 0.10,
           "all zero  →  low entry  (R < 2ᴵ)",
           text_font_size="10px", text_color="#771133")

    # row label
    p.add_layout(Label(x=-0.2, y=y_R, text="R :",
                       text_align="right", text_baseline="middle",
                       text_font_size="13px", text_font_style="bold"))

    # ── cap-B vertical divider ────────────────────────────────────────────────
    p.line(x=[B, B],
           y=[y_R - h / 2 - 0.06, y_w + h / 2 + 0.04],
           line_width=2.2, line_color=CAP_C, line_dash="dashed")
    p.add_layout(Label(
        x=B, y=y_w + h / 2 + 0.06,
        text="cap B",
        text_align="center", text_baseline="bottom",
        text_font_size="11px", text_color=CAP_C,
    ))

    # ── coupling annotation (between bars, in the constrained region) ─────────
    mid_y = (y_w + y_R) / 2
    mid_x = rx + rw * 0.42
    p.add_layout(Label(
        x=mid_x, y=mid_y,
        text="ℓⱼ = 0  ⇒  wⱼ ≡ qⱼ (mod 2)   for j ≥ B",
        text_align="center", text_baseline="middle",
        text_font_size="10px", text_color="#555555",
        text_font_style="italic",
    ))

    # ── bit-index tick marks along the bottom ────────────────────────────────
    tick_base = y_R - h / 2 - 0.04
    for label, xp in [("0", 0.0), ("B", float(B)), ("n−1", float(n - 1))]:
        p.line(x=[xp, xp], y=[tick_base, tick_base - 0.07],
               line_width=1.2, line_color="#666666")
        p.add_layout(Label(
            x=xp, y=tick_base - 0.09,
            text=label,
            text_align="center", text_baseline="top",
            text_font_size="10px", text_color="#555555",
        ))

    # ── legend note ───────────────────────────────────────────────────────────
    # small coloured swatches + labels at top-right
    sw_y = 2.07
    sw_h = 0.16
    sw_w = 0.6
    for i, (col, lbl) in enumerate([(GREEN, "free"), (RED, "constrained")]):
        sx = float(n) - 3.2 + i * 2.0
        p.rect(x=sx, y=sw_y, width=sw_w, height=sw_h,
               fill_color=col, line_color=EDGE, line_width=1)
        p.add_layout(Label(x=sx + sw_w * 0.6, y=sw_y, text=lbl,
                           text_align="left", text_baseline="middle",
                           text_font_size="10px"))

    return p


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    output_file(str(OUTPUT), title="Low-entry bit structure — §6")
    p = build()
    save(p)
    print(f"Written → {OUTPUT}")


if __name__ == "__main__":
    main()
