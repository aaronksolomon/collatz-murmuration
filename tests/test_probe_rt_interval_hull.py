from tools.probe_rt_interval_hull import interval_hulls


def test_interval_hulls_compose_exact_residuals_and_bounds() -> None:
    hulls = interval_hulls(a=(2, 4, 8), b=(3, 5, 7), defects=(-10, 0, 0), max_radius=2)

    radius_one = hulls[0]
    assert radius_one["bounds"] == (0, 4, 0)
    radius_two = hulls[1]
    witness = radius_two["witnesses"][2]
    assert witness is not None
    assert witness["start"] == 0
    assert witness["residual"] == -40  # 4*d_0 + 3*d_1
    assert witness["a_product"] == 8
    assert witness["b_product"] == 15
    assert witness["bound"] == 3
