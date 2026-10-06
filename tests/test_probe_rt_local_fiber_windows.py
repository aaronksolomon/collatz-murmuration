from tools.probe_rt_local_fiber_windows import local_fiber_search


def test_local_windows_recover_all_27_17_fibers() -> None:
    collisions, statistics = local_fiber_search(
        n0=27,
        u0=17,
        min_span=13,
        max_span=15,
    )

    assert statistics["unique_full_fibers"] == 187
    assert len(collisions) == 187
    assert {record["span"] for record in collisions} == {13, 14, 15}
    assert {int(record["loss_quotient"]) for record in collisions} == {-16, -12, -8, -4, 8, 12, 16, 20, 24, 28}
