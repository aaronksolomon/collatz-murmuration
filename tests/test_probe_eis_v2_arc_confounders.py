from __future__ import annotations

import pytest

from tools.probe_eis_critical_types import row_parameters
from tools.probe_eis_v2_arc_confounders import (
    critical_type_from_word,
    metric_winners,
)


def test_critical_type_from_word_matches_known_row_record() -> None:
    word = "001101110110101101"
    _, _, threshold = row_parameters(18, 11)
    assert critical_type_from_word(word, 18, threshold)[:2] == (13, 8)


def test_metric_winners_preserve_ties_and_direction() -> None:
    values = {"01": 2, "02": 5, "12": 5}
    assert metric_winners(values, "max") == ("02", "12")
    assert metric_winners(values, "min") == ("01",)
    with pytest.raises(ValueError, match="direction"):
        metric_winners(values, "sideways")
