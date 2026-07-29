import pytest

from tools.probe_ctf_full_arc_graph import FullArc
from tools.probe_ctf_row_consistent_crt import ComposedArc, compose_arcs, evaluate_window


def test_compose_arcs_preserves_ordered_source() -> None:
    arcs = (
        FullArc(8, 9, 5, 2, 3),
        FullArc(32, 27, 31, 3, 5),
    )
    assert compose_arcs(arcs) == ComposedArc(
        dyadic=256,
        ternary=243,
        source=27 * 5 + 8 * 31,
    )


def test_window_reproduces_ctf_r3c_minimum_class() -> None:
    arcs = (
        FullArc(32, 27, 7, 3, 5),
        FullArc(16, 9, 5, 2, 4),
        FullArc(8, 9, 1, 2, 3),
    )
    result = evaluate_window(arcs, root=1, radius=1)
    assert result.lower == 2
    assert result.upper == 0
    assert result.survivor is False
    assert result.disposition == "empty_crt_interval"


def test_window_requires_a_proper_two_sided_radius() -> None:
    arcs = (
        FullArc(8, 9, 5, 2, 3),
        FullArc(32, 27, 7, 3, 5),
    )
    with pytest.raises(ValueError, match="proper"):
        evaluate_window(arcs, root=0, radius=1)
