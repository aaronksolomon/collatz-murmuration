from __future__ import annotations

from tools.generate_manuscript_v5_intro_figures import (
    bridge_figure_data,
    profile_boundary_data,
)


def test_bridge_figure_uses_exact_manuscript_example() -> None:
    data = bridge_figure_data()

    assert data.mechanical == (0, 0, 1, 1, 2, 3)
    assert data.bridge == (0, 0, 1, 0, 1, 0)
    assert data.cumulative == (0, 0, 0, 1, 1, 3)
    assert data.gaps == (0, 0, 1, 0, 2)
    assert all(
        cumulative == mechanical - height
        for cumulative, mechanical, height in zip(
            data.cumulative,
            data.mechanical,
            data.bridge,
            strict=True,
        )
    )


def test_profile_boundary_uses_exact_manuscript_example() -> None:
    data = profile_boundary_data()

    assert data.residues_by_time == (0, 3, 1, 4, 2)
    assert data.time_by_residue == (0, 2, 4, 1, 3)
    assert data.heights == (0, 1, 1, 0, 0)
    assert data.profile == (2, 1, 1, 2, 2)
    assert data.boundary_by_power == (2, 0, 1, 0, -1)
    assert data.plateaux == ((0, 0), (1, 2), (3, 4))
    assert sum(value != 0 for value in data.boundary_by_power) == len(data.plateaux)
