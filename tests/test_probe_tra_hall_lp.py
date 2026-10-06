from tools.probe_tra_hall_lp import fractional_gate


def test_triangle_fractional_cover() -> None:
    outcome = fractional_gate(3, [3, 5, 6])
    assert outcome["fractional"] == "sat"
    assert outcome["cover"] == [[0, "1/2"], [1, "1/2"], [2, "1/2"]]


def test_fork_signed_certificate() -> None:
    outcome = fractional_gate(3, [5, 6])
    assert outcome["fractional"] == "unsat"
    assert outcome["dual"] == "sat"
    assert outcome["singleton_bound"] == 1
    assert outcome["weights"] == [1, 1, -1]


def test_empty_interval_inventory() -> None:
    outcome = fractional_gate(2, [])
    assert outcome["fractional"] == "unsat"
    assert outcome["dual"] == "sat"
