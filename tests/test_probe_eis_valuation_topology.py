from __future__ import annotations

import math
from collections import Counter

import pytest

from tools.probe_eis_valuation_topology import (
    label_symmetry_distribution,
    row_alignment_distribution,
    tree_signature,
    upper_tail,
    valuation,
)


def test_valuation_and_ultrametric_tree_signature() -> None:
    assert valuation(72, 2) == 3
    assert valuation(-72, 3) == 2
    assert tree_signature({"01": 1, "02": 1, "12": 4}) == ("12", 1, 3)
    assert tree_signature({"01": 2, "02": 2, "12": 2}) == ("eq", 2, 0)
    with pytest.raises(ArithmeticError, match="minimum"):
        tree_signature({"01": 0, "02": 1, "12": 1})


def test_row_alignment_distribution_counts_record_permutations() -> None:
    fixed = ("01", "02", "eq")
    movable = ("01", "02", "eq")
    distribution = row_alignment_distribution(fixed, movable)
    assert distribution == Counter({0: 3, 1: 2, 2: 1})
    assert sum(distribution.values()) == math.factorial(3)
    assert upper_tail(distribution, 2) == (1, 6)


def test_pair_label_symmetry_distribution_preserves_exact_denominator() -> None:
    distribution = label_symmetry_distribution((1, 2))
    assert distribution == Counter({1: 5, 0: 2, 2: 2})
    assert sum(distribution.values()) == 3**2
    assert upper_tail(distribution, 2) == (2, 9)
