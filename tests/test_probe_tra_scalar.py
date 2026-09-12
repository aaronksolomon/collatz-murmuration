from tools.probe_tra_scalar import full_trace


def test_positive_cycle_control():
    trace = full_trace(1, 2, 1, 2, 4)
    assert trace["word"] == "10"
    assert all(trace[key] for key in ("weight_pass", "window_pass", "residue_pass", "closes"))


def test_separate_weight_and_window():
    trace = full_trace(3, 5, 2, 7, 1)
    assert trace["word"] == "11000"
    assert trace["weight_pass"]
    assert not trace["window_pass"]
    assert not trace["closes"]
