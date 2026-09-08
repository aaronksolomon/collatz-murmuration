"""Early-window, full-lap and positive-cycle evolution controls."""

from tools.probe_tra_evolve import evolve


def test_pre_lap_window_exit() -> None:
    result = evolve(137, 21, 13, 807, "101110111")
    assert result["branch"] == "window" and result["step"] == 10
    assert result["states"][-1] == 890 and result["pre_lap"]


def test_full_lap_closure_control() -> None:
    result = evolve(337, 21, 13, 807, "1010011111")
    assert result["branch"] == "closure" and result["step"] == 21
    assert result["states"][-1] == 263 and not result["pre_lap"]


def test_known_small_cycle_and_primitive_repeat() -> None:
    assert evolve(1, 2, 1, 2, "10")["branch"] == "cycle"
    assert evolve(1, 5, 3, 2, "10")["branch"] == "repeat"
