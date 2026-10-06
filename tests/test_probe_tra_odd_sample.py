"""Exact row-selection and big-population sampling checks."""

import math
import random

from tools.probe_tra_odd_sample import sample_indices, top_weights


def test_exact_row_selection():
    for n in range(5, 70):
        expected = [u for u in range(n - 1, n // 2, -1) if math.gcd(n, u) == 1 and 2**n - 3**u > 1][:2]
        assert top_weights(n) == expected


def test_large_population_sample():
    population = 10**100
    a = sample_indices(population, random.Random(19))
    assert a == sample_indices(population, random.Random(19))
    assert len(set(a)) == 8 and all(0 <= i < population for i in a)
    assert sample_indices(4, random.Random(19)) == [0, 1, 2, 3]
