from fractions import Fraction

from tools.probe_abc_layer2_reflected_two_arc_kernel import (
    in_forward_open_closed,
    interval_product,
    prefix_ones,
)


def test_interval_product_wraps_on_cycle() -> None:
    bits = (1, 0, 1, 0)
    prefix = prefix_ones(bits)

    assert interval_product(prefix, n=4, start=3, stop=1) == Fraction(3, 4)


def test_forward_open_closed_arc_membership_wraps() -> None:
    assert in_forward_open_closed(start=3, stop=1, phase=0, n=5)
    assert in_forward_open_closed(start=3, stop=1, phase=1, n=5)
    assert not in_forward_open_closed(start=3, stop=1, phase=3, n=5)
    assert not in_forward_open_closed(start=3, stop=1, phase=2, n=5)
