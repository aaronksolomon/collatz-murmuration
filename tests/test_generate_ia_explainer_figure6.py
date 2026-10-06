from __future__ import annotations

import pytest

from tools.generate_ia_explainer_figure6 import load_figure_data


def test_figure6_data_preserves_c_over_n_coordinates() -> None:
    data = load_figure_data()

    assert len(data.supplied["n"]) == 6
    assert len(data.uniform["n"]) == 10
    assert data.uniform["n"][-1] == 1_000_000
    assert data.uniform["median_scaled"][-1] == pytest.approx(22.907769063655337)
    assert [
        low <= center <= high
        for low, center, high in zip(
            data.median_bands["low"],
            data.median_bands["center"],
            data.median_bands["high"],
            strict=True,
        )
    ] == [True] * 4
    assert max(data.median_bands["low"]) >= 24.867288010031764
    assert min(data.median_bands["high"]) <= 25.206949286790337
