from collections import Counter
from fractions import Fraction

from tools.probe_dx_endpoint_width import multiplicity_cap, offset_width
from tools.probe_dx_survivor_tails import prefix_completions, unrank_prefix


def test_offset_width_contains_all_offsets_and_bounds_multiplicity():
    for n, u, depth in ((13, 8, 10), (100, 63, 12), (11, 6, 11)):
        counts = prefix_completions(n, u, depth)
        grouped = Counter()
        for rank in range(counts[0][0]):
            root, endpoint, q, bits = unrank_prefix(counts, rank)
            normalized = Fraction((1 << depth) * endpoint - 3**q * root, 3**q)
            minimum = 1 - Fraction(2, 3) ** q
            assert minimum <= normalized <= minimum + offset_width(n, u, depth, q)
            assert root % 4 == 3
            grouped[q, endpoint] += 1
        for (q, _), count in grouped.items():
            assert count <= multiplicity_cap(offset_width(n, u, depth, q))


def test_zero_width_has_singleton_cap():
    assert offset_width(100, 63, 12, 12) == 0
    assert multiplicity_cap(Fraction()) == 1
