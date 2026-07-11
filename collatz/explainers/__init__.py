"""Explainer notebook support — math, rendering, and display for the Layer 0/1/2 series."""

from collatz.explainers.render import (
    DARK,
    LIGHT,
    ExplainerTheme,
    apply_explainer_theme,
    make_figure,
    style_explainer_table,
    ab_word_diagram,
    ab_profile_plot,
    survivor_strip_diagram,
    survivor_floor_diagram,
    support_gap_bar,
    rotation_circle,
    wall_neighborhood_diagram,
    semiconvergent_chain_diagram,
    threshold_coding_diagram,
    cylinder_arc_diagram,
    ab_beatty_alignment_diagram,
    ab_necklace_diagram,
)
from collatz.explainers.rotation import (
    beatty_support,
    support_gaps,
    fractional_phases,
    cf_parent,
    active_phase,
    main_cylinder_width,
    semiconvergent_chain,
    integer_depth,
    wall_zone,
    defect_survival,
    arrival_region,
    cf_small_classify,
)
from collatz.explainers.christoffel import (
    ab_run_skeleton,
    centered_walk,
    lambda_star,
    endpoint_root_set,
    is_endpoint_root,
    reflected_cut_index,
)
from collatz.explainers.layer2 import (
    ab_floor,
    parent_anchor_constants,
    clearance_psi,
    three_term_decomposition,
    forbidden_arc_radius,
    dangerous_lengths,
)

__all__ = [
    # themes
    "DARK", "LIGHT", "ExplainerTheme",
    # render utilities
    "apply_explainer_theme", "make_figure", "style_explainer_table",
    # Layer 0 figures
    "ab_word_diagram", "ab_profile_plot", "survivor_strip_diagram",
    "survivor_floor_diagram",
    # Layer 1 figures
    "support_gap_bar", "rotation_circle",
    "wall_neighborhood_diagram", "semiconvergent_chain_diagram",
    "threshold_coding_diagram", "cylinder_arc_diagram",
    "ab_beatty_alignment_diagram", "ab_necklace_diagram",
    # Layer 1 math
    "beatty_support", "support_gaps", "fractional_phases",
    "cf_parent", "active_phase", "main_cylinder_width", "semiconvergent_chain",
    "integer_depth", "wall_zone", "defect_survival", "arrival_region",
    "cf_small_classify",
    # Layer 2 math — walk
    "ab_run_skeleton", "centered_walk", "lambda_star",
    "endpoint_root_set", "is_endpoint_root", "reflected_cut_index",
    # Layer 2 math — clearance
    "ab_floor", "parent_anchor_constants", "clearance_psi",
    "three_term_decomposition", "forbidden_arc_radius", "dangerous_lengths",
]
