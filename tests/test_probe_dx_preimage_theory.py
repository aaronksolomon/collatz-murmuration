from fractions import Fraction
from math import comb

from tools.probe_dx_preimage_cover import threshold_disagreement
from tools.probe_dx_preimage_finite import lower_survives


def test_upper_error_records_have_no_earlier_language_difference():
    for n, u in ((8, 5), (27, 17), (46, 29), (65, 41)):
        assert 2**n > 3**u >= 2 ** (n - 1)
        for v in range(1, u):
            m = (3**v).bit_length()
            assert 2 ** (n - m) < 3 ** (u - v)
        assert threshold_disagreement(n, u, n) == n
    assert threshold_disagreement(100, 63, 100) == 46


def test_divisible_primitive_lower_bound_on_exact_small_survivors():
    for n, u in ((5, 3), (100, 63)):
        for b in range(6, 13):
            q = (u * b + n - 1) // n
            if q > b - 2:
                continue
            count = sum(lower_survives(x, b, n, u) for x in range(3, 1 << b, 12))
            assert count >= Fraction(comb(b - 2, q), b - 2)
