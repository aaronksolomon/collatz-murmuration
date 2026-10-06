from tools.probe_rt_intercept_quotients import intercept_quotient


def test_intercept_quotient_detects_closure_and_known_gap() -> None:
    assert intercept_quotient(n0=5, u0=3, h=2, loss_chord=59) == (0, 0)
    assert intercept_quotient(n0=23, u0=14, h=2, loss_chord=2_354_660) == (
        -3,
        -10_816_917,
    )
