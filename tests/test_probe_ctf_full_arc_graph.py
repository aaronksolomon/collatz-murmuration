from tools.probe_ctf_full_arc_graph import FullArc, full_arcs


def test_full_arcs_include_tail_source_exactly() -> None:
    bridge = (0, 0, 1, 0, 1, 0)
    assert full_arcs(bridge, n=8, u=5) == (
        FullArc(8, 9, 5, 2, 3),
        FullArc(32, 27, 31, 3, 5),
    )


def test_zero_bridge_has_no_top_entrance_arcs() -> None:
    assert full_arcs((0, 0, 0, 0), n=5, u=3) == ()
