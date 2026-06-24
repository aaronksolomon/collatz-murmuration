#!/usr/bin/env python3
"""
Generate Bokeh PNG figures for docs/research/d1-d3-routing-explainer.md.

Run:
    uv run python tools/generate_d1_d3_explainer_plots.py

Outputs go to docs/research/d1_d3_explainer/.

Requires: selenium, webdriver-manager, bokeh (all in project deps).
"""

from fractions import Fraction
import os

from bokeh.plotting import figure
from bokeh.io import export_png
from bokeh.models import Label, BoxAnnotation, Span, LegendItem

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "docs", "research", "d1_d3_explainer")
os.makedirs(OUT_DIR, exist_ok=True)

# ── colour constants ──────────────────────────────────────────────────────────
C_AB    = "#2166AC"   # AB word / reference  (blue)
C_OTHER = "#D6604D"   # non-AB word / defect (red-orange)
C_R     = "#4DAC26"   # r_j (AB heights, green)
C_E     = "#F4A582"   # e_j (excursion, light orange)
C_G     = "#7B2D8B"   # g_j (shielded gap, purple)
C_GRAY  = "#AAAAAA"
C_BAND  = "#E8F4FD"   # band shading (light blue)
C_SAFE  = "#4DAC26"   # safe / empty H_p (green)
C_HIT   = "#D6604D"   # harmful-middle hit (red)

PLOT_W = 720
PLOT_H = 380


def make_driver():
    service = Service(ChromeDriverManager().install())
    opts = webdriver.ChromeOptions()
    opts.add_argument("--headless")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(service=service, options=opts)


def save_fig(p, name):
    """Export figure to PNG using a fresh driver instance each time."""
    driver = make_driver()
    try:
        path = os.path.join(OUT_DIR, name)
        export_png(p, filename=path, webdriver=driver)
        print(f"  saved {name}")
    finally:
        driver.quit()


# ── Row (7,4) data ────────────────────────────────────────────────────────────
def row74_data():
    D    = 47
    w_ab  = [0, 1, 0, 1, 0, 1, 1]
    w_alt = [1, 0, 1, 0, 0, 1, 1]
    n     = 7

    def trajectory(word):
        rho_val, u_t = 0, 0
        u_total = sum(word)
        for t, wt in enumerate(word):
            if wt == 1:
                rho_val += (3 ** (u_total - u_t - 1)) * (2 ** t)
                u_t += 1
        x = Fraction(rho_val, D)
        traj = []
        for wt in word:
            traj.append(x)
            x = x / 2 if wt == 0 else (3 * x + 1) / 2
        return [float(v) for v in traj]

    traj_ab  = trajectory(w_ab)
    traj_alt = trajectory(w_alt)
    m_A   = min(traj_ab)
    m_alt = min(traj_alt)
    r_t   = [(x - m_A) / m_A for x in traj_ab]

    return dict(
        positions=list(range(n)),
        traj_ab=traj_ab, traj_alt=traj_alt,
        m_A=m_A, m_alt=m_alt,
        r_t=r_t, w_ab=w_ab, w_alt=w_alt,
    )


# ── Fig 01: AB height profile ─────────────────────────────────────────────────
def fig01_ab_height_profile():
    d         = row74_data()
    positions = d["positions"]
    r_t       = d["r_t"]
    w_ab      = d["w_ab"]
    K, M, f   = 0.11, 0.25, 0.15

    p = figure(
        title="Row (7,4)  AB word (0,1,0,1,0,1,1) — normalised heights  rₜ = hₐ(t) / mₐ",
        width=PLOT_W, height=PLOT_H,
        x_range=[-0.5, 6.5],
        toolbar_location=None,
    )

    p.vbar(x=positions, top=r_t, width=0.5,
           color=C_AB, alpha=0.8, legend_label="rₜ = (Xₜ(wAB) − mₐ) / mₐ")

    for y_val, lbl, col, dash in [
        (M, "M = 0.25  (upper-contact ceiling)", C_HIT,  "dashed"),
        (K, "K = 0.11  (no-shield boundary)",    C_E,    "dotted"),
        (f, "f = 0.15  (floor gate)",            C_SAFE, "dashed"),
    ]:
        p.line([-0.5, 6.5], [y_val, y_val],
               color=col, line_dash=dash, line_width=1.8, legend_label=lbl)

    p.line([-0.5, 6.5], [0, 0], color="black", line_width=1)

    p.scatter([5], [0], size=12, color=C_HIT, marker="circle",
               legend_label="minimum  t=5  (rₜ = 0,  below K)")

    p.xaxis.axis_label = "Position  t"
    p.yaxis.axis_label = "Normalised height  rₜ"
    p.xaxis.ticker = positions
    p.xaxis.major_label_overrides = {t: f"t={t} (w={b})" for t, b in zip(positions, w_ab)}

    legend = p.legend[0]
    p.legend.visible = False
    p.add_layout(legend, "right")

    save_fig(p, "fig01_ab_height_profile.png")


# ── Fig 02: AB vs non-AB word comparison ─────────────────────────────────────
def fig02_word_comparison():
    d         = row74_data()
    positions = d["positions"]
    traj_ab   = d["traj_ab"]
    traj_alt  = d["traj_alt"]
    m_A       = d["m_A"]

    y_ab  = [v / m_A for v in traj_ab]
    y_alt = [v / m_A for v in traj_alt]
    x_ab  = [t - 0.22 for t in positions]
    x_alt = [t + 0.22 for t in positions]
    m_alt_norm = d["m_alt"] / m_A

    p = figure(
        title="Row (7,4)  normalised trajectories  Xₜ / mₐ — AB word vs non-AB word",
        width=PLOT_W, height=PLOT_H,
        x_range=[-0.5, 6.5],
        toolbar_location=None,
    )

    p.vbar(x=x_ab,  top=y_ab,  width=0.38, color=C_AB,    alpha=0.85,
           legend_label="AB word   (0,1,0,1,0,1,1)")
    p.vbar(x=x_alt, top=y_alt, width=0.38, color=C_OTHER, alpha=0.85,
           legend_label="non-AB word   (1,0,1,0,0,1,1)")

    p.line([-0.5, 6.5], [1.0, 1.0], color="black", line_dash="dashed",
           line_width=1.8, legend_label="mₐ  (AB floor, normalised = 1.0)")

    p.line([-0.5, 6.5], [m_alt_norm, m_alt_norm], color=C_OTHER,
           line_dash="dotted", line_width=1.8,
           legend_label=f"m(w)  (non-AB floor ≈ {m_alt_norm:.2f} · mₐ)")

    p.xaxis.axis_label = "Position  t"
    p.yaxis.axis_label = "Xₜ / mₐ"
    p.xaxis.ticker = positions

    legend = p.legend[0]
    p.legend.visible = False
    p.add_layout(legend, "right")

    save_fig(p, "fig02_word_comparison.png")


# ── Fig 03: H_p interval — empty vs non-empty ────────────────────────────────
def fig03_hp_interval():
    alpha_p, beta_p = 10, 25
    d_step = 25   # 3^{o_p}

    # Case A: r_Q = 2  → nearest representative at 2 and 27; neither in (10,25]
    rq_A  = 2
    pts_A = [rq_A + k * d_step for k in range(-1, 4)]
    hp_A  = [v for v in pts_A if alpha_p <= v <= beta_p]

    # Case B: r_Q = 15 → 15 ∈ [10,25]
    rq_B  = 15
    pts_B = [rq_B + k * d_step for k in range(-1, 3)]
    hp_B  = [v for v in pts_B if alpha_p <= v <= beta_p]

    p = figure(
        title="Cap interval  Iₚ  and harmful-middle set  Hₚ  (schematic,  Wₚ = 16,  spacing = 25)",
        width=PLOT_W, height=320,
        y_range=[-0.15, 1.55],
        x_range=[-5, 60],
        toolbar_location=None,
    )
    p.yaxis.visible = False
    p.ygrid.visible = False
    p.xaxis.axis_label = "Entrance value  Qb"

    for (row_y, case_label, pts, hp, col) in [
        (1.1, "Case A — Hₚ = ∅  (rQ = 2, spacing = 25)",  pts_A, hp_A, C_SAFE),
        (0.4, "Case B — Hₚ ≠ ∅  (rQ = 15, spacing = 25)", pts_B, hp_B, C_HIT),
    ]:
        # Interval bar
        p.segment(x0=[alpha_p], y0=[row_y], x1=[beta_p], y1=[row_y],
                  color="black", line_width=3)
        p.segment(x0=[alpha_p, beta_p], y0=[row_y - 0.06, row_y - 0.06],
                  x1=[alpha_p, beta_p], y1=[row_y + 0.06, row_y + 0.06],
                  color="black", line_width=2)

        # Row label (placed to the left, as y-label)
        p.add_layout(Label(x=-3, y=row_y - 0.01, text=case_label,
                           text_font_size="9px", text_color="black",
                           text_align="right"))

        p.add_layout(Label(x=alpha_p, y=row_y - 0.14,
                           text=f"αₚ={alpha_p}", text_font_size="8px",
                           text_align="center"))
        p.add_layout(Label(x=beta_p, y=row_y - 0.14,
                           text=f"βₚ={beta_p}", text_font_size="8px",
                           text_align="center"))

        # Lattice points
        visible_pts = [v for v in pts if -4 < v < 58]
        for v in visible_pts:
            in_interval = (alpha_p <= v <= beta_p)
            dot_col = col if in_interval else C_GRAY
            p.scatter([v], [row_y], size=10, color=dot_col, marker="circle")
            p.add_layout(Label(x=v, y=row_y + 0.09, text=str(v),
                               text_font_size="8px", text_align="center",
                               text_color=dot_col))

        # Result annotation
        if hp:
            result = f"Hₚ = {{{hp[0]}}}  ← hit!"
            rc = C_HIT
        else:
            result = "Hₚ = ∅  ✓ safe"
            rc = C_SAFE
        p.add_layout(Label(x=(alpha_p + beta_p) / 2, y=row_y - 0.22,
                           text=result, text_font_size="9px",
                           text_color=rc, text_align="center"))

    # Legend as custom scatter
    p.scatter([-99], [-99], size=10, color=C_SAFE, legend_label="lattice point (safe)")
    p.scatter([-99], [-99], size=10, color=C_HIT,  legend_label="lattice point (hits Iₚ)")
    p.scatter([-99], [-99], size=10, color=C_GRAY, legend_label="lattice point (outside Iₚ)")

    legend = p.legend[0]
    p.legend.visible = False
    p.add_layout(legend, "right")

    save_fig(p, "fig03_hp_interval.png")


# ── Fig 04: Reduced-gap criterion  τ_p vs W_p ────────────────────────────────
def fig04_reduced_gap():
    W_p   = 16
    tau_A = 20    # Case A: τ ≥ W  → empty H_p
    tau_B = 8     # Case B: τ < W  → non-empty H_p

    xs_A, xs_B = [0], [1]

    p = figure(
        title="Reduced-gap criterion:  τₚ ≥ Wₚ  ⟺  Hₚ = ∅",
        width=500, height=PLOT_H,
        x_range=[-0.5, 1.5],
        toolbar_location=None,
    )

    p.vbar(x=xs_A, top=[tau_A], width=0.45, color=C_SAFE, alpha=0.85,
           legend_label=f"τₚ = {tau_A}  (Case A — Hₚ = ∅)")
    p.vbar(x=xs_B, top=[tau_B], width=0.45, color=C_HIT,  alpha=0.85,
           legend_label=f"τₚ = {tau_B}  (Case B — Hₚ ≠ ∅)")

    # Threshold line
    p.line([-0.5, 1.5], [W_p, W_p], color="black", line_dash="dashed",
           line_width=2, legend_label=f"Wₚ = {W_p}  (interval width, threshold)")

    # Value labels
    for x, tau, ok in [(0, tau_A, True), (1, tau_B, False)]:
        col = C_SAFE if ok else C_HIT
        p.add_layout(Label(x=x, y=tau + 0.5, text=f"τₚ = {tau}",
                           text_align="center", text_font_size="11px"))
        verdict = "τₚ ≥ Wₚ  ✓" if ok else "τₚ < Wₚ  ✗"
        p.add_layout(Label(x=x, y=tau + 1.5, text=verdict,
                           text_align="center", text_font_size="10px",
                           text_color=col))

    # x-axis labels
    p.xaxis.ticker = [0, 1]
    p.xaxis.major_label_overrides = {0: "Case A  (safe)", 1: "Case B  (hit)"}
    p.yaxis.axis_label = "Value"
    p.y_range.start = 0
    p.y_range.end   = 26

    legend = p.legend[0]
    p.legend.visible = False
    p.add_layout(legend, "right")

    save_fig(p, "fig04_reduced_gap.png")


# ── Fig 05: Suffix band — upper-contact trajectory ───────────────────────────
def fig05_suffix_band():
    j      = list(range(6))
    y_j    = [0.200, 0.183, 0.215, 0.250, 0.191, 0.223]
    r_j    = [0.400, 0.120, 0.650, 0.050, 0.380, 0.210]
    f, M   = 0.15, 0.25
    i_contact = 3

    p = figure(
        title="Suffix trajectory in upper-contact band  [f·mₐ, M·mₐ]  (schematic)",
        width=PLOT_W, height=PLOT_H,
        x_range=[-0.3, 5.3],
        toolbar_location=None,
    )

    p.add_layout(BoxAnnotation(bottom=f, top=M, fill_color=C_BAND, fill_alpha=0.55))

    p.line([-0.3, 5.3], [f, f], color=C_SAFE, line_dash="dashed",
           line_width=1.8, legend_label="f = 0.15  (lower floor)")
    p.line([-0.3, 5.3], [M, M], color=C_HIT, line_dash="dashed",
           line_width=1.8, legend_label="M = 0.25  (upper ceiling)")

    p.line(j, y_j, color=C_OTHER, line_width=2.5,
           legend_label="yⱼ(x) — suffix amplitude (candidate)")
    p.scatter(j, y_j, size=9, color=C_OTHER)

    p.scatter(j, r_j, size=9, color=C_AB, marker="triangle",
               legend_label="rⱼ = hₐ(B+j)/mₐ  (AB reference height)")

    p.scatter([i_contact], [y_j[i_contact]], size=15, color=C_HIT,
               marker="star", legend_label=f"upper contact  j={i_contact}:  yⱼ = M")

    p.add_layout(Label(x=i_contact + 0.12, y=M + 0.004,
                       text="upper contact  eᵢ = 0",
                       text_font_size="9px", text_color=C_HIT))

    p.xaxis.axis_label = "Suffix position  j"
    p.yaxis.axis_label = "Normalised amplitude  (units of mₐ)"
    p.xaxis.ticker = j

    legend = p.legend[0]
    p.legend.visible = False
    p.add_layout(legend, "right")

    save_fig(p, "fig05_suffix_band.png")


# ── Fig 06: No-shield trace — row (7,4) suffix [3,7) ─────────────────────────
def fig06_noshield_trace():
    d      = row74_data()
    r_vals = d["r_t"][3:]           # r at positions 3,4,5,6
    # e_j at Ω_M with contact at j=5 (suffix index 2 in [3,7)):
    # backward from e_5=0 through bits (1,0,1,1):
    #   j=4→5 bit=0: e_5=(e_4-M)/2 → e_4 = 2e_5+M = 0.25
    #   j=3→4 bit=1: e_4=(3e_3+M)/2 → e_3 = (2e_4-M)/3 ≈ 0.083
    # forward from e_5=0 through bit=1:
    #   j=5→6 bit=1: e_6=(3e_5+M)/2 = M/2 = 0.125
    e_vals = [0.083, 0.250, 0.000, 0.125]
    g_vals = [r - e for r, e in zip(r_vals, e_vals)]
    K      = 0.11
    j      = [3, 4, 5, 6]
    off    = 0.28

    p = figure(
        title="No-shield argument on row (7,4) suffix  J = [3,7)  —  rⱼ, eⱼ, gⱼ  at contact j=5",
        width=PLOT_W, height=PLOT_H,
        x_range=[2.3, 6.7],
        toolbar_location=None,
    )

    p.vbar(x=[jj - off for jj in j], top=r_vals, width=0.22,
           color=C_R, alpha=0.85, legend_label="rⱼ  (AB height)")
    p.vbar(x=j,                      top=e_vals, width=0.22,
           color=C_E, alpha=0.85, legend_label="eⱼ  (excursion above M at Ω_M)")
    p.vbar(x=[jj + off for jj in j], top=g_vals, width=0.22,
           color=C_G, alpha=0.85, legend_label="gⱼ = rⱼ − eⱼ  (shielded gap)")

    p.line([2.3, 6.7], [K, K], color="black", line_dash="dashed",
           line_width=2, legend_label=f"K = {K}  (no-shield boundary)")

    # Annotation: contact
    p.add_layout(Label(x=5, y=max(r_vals[2], 0.02) + 0.04,
                       text="contact\ne₅=0, r₅<K",
                       text_align="center", text_font_size="9px", text_color=C_HIT))
    # Annotation: witness
    p.add_layout(Label(x=6 + off, y=g_vals[3] + 0.03,
                       text=f"witness\ng₆≈{g_vals[3]:.2f} > K",
                       text_align="center", text_font_size="9px", text_color=C_G))

    p.xaxis.axis_label = "Position  j"
    p.yaxis.axis_label = "Normalised value  (units of mₐ)"
    p.xaxis.ticker = j

    legend = p.legend[0]
    p.legend.visible = False
    p.add_layout(legend, "right")

    save_fig(p, "fig06_noshield_trace.png")


# ── Fig 07: High vs. low endpoint cases ──────────────────────────────────────
def fig07_endpoint_cases():
    K, M, f = 0.11, 0.25, 0.15

    # High endpoint: r_i = 0.18 ≥ K
    r_high = 0.18
    g_high = r_high    # e_i=0, so g_i = r_i

    # Low endpoint: r_i = 0.07 < K  → forced (w_i,a_i)=(1,1) successor step
    r_low  = 0.07
    e_next = M / 2                  # ≈ 0.125
    r_next = 3 * r_low / 2 + 0.5   # ≈ 0.605  (for large m_A)
    g_next = r_next - e_next        # ≈ 0.480

    xs = [0, 1]
    p = figure(
        title="L5B: high endpoint (rᵢ ≥ K) vs low endpoint (rᵢ < K) — both yield G⁻ₐ ≥ c₀",
        width=640, height=PLOT_H,
        x_range=[-0.5, 1.5],
        toolbar_location=None,
    )

    # r_i at contact
    p.vbar(x=[-0.15, 0.85], top=[r_high, r_low], width=0.25,
           color=C_R, alpha=0.85, legend_label="rᵢ at contact  (eᵢ = 0)")

    # g at witness  (only relevant for low endpoint)
    p.vbar(x=[1.15], top=[g_next], width=0.25,
           color=C_G, alpha=0.85,
           legend_label=f"g_{{h(i)}} ≈ {g_next:.2f}  (adjacent witness, low case)")

    # g_i for high case = r_i itself
    p.vbar(x=[0.15], top=[g_high], width=0.25,
           color=C_G, alpha=0.85)  # same bar, no extra legend

    # K line
    p.line([-0.5, 1.5], [K, K], color="black", line_dash="dashed",
           line_width=2, legend_label=f"K = {K}  (no-shield threshold)")

    # x-axis labels
    p.xaxis.ticker = [0, 1]
    p.xaxis.major_label_overrides = {
        0: "High endpoint  (rᵢ = 0.18 ≥ K)",
        1: "Low endpoint   (rᵢ = 0.07 < K)",
    }

    # Value labels
    p.add_layout(Label(x=0, y=r_high + 0.01,
                       text=f"rᵢ={r_high}, gᵢ={g_high}",
                       text_align="center", text_font_size="9px"))
    p.add_layout(Label(x=0, y=r_high + 0.025,
                       text="direct damage: rᵢ+f−M = c₀",
                       text_align="center", text_font_size="8px", text_color=C_SAFE))
    p.add_layout(Label(x=1.15, y=g_next + 0.01,
                       text=f"g_{{h(i)}}={g_next:.2f}>K",
                       text_align="center", text_font_size="9px", text_color=C_G))
    p.add_layout(Label(x=1.15, y=g_next + 0.025,
                       text="S_M > K → damage",
                       text_align="center", text_font_size="8px", text_color=C_SAFE))

    p.yaxis.axis_label = "Normalised height"
    p.y_range.start = 0
    p.y_range.end   = max(r_high, g_next) * 1.5

    legend = p.legend[0]
    p.legend.visible = False
    p.add_layout(legend, "right")

    save_fig(p, "fig07_endpoint_cases.png")


# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    print("Generating Bokeh figures for d1-d3-routing-explainer.md ...")
    fig01_ab_height_profile()
    fig02_word_comparison()
    fig03_hp_interval()
    fig04_reduced_gap()
    fig05_suffix_band()
    fig06_noshield_trace()
    fig07_endpoint_cases()
    print(f"Done — all figures written to {os.path.abspath(OUT_DIR)}")


if __name__ == "__main__":
    main()
