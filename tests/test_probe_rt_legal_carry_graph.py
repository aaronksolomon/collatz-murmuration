from tools.probe_rt_legal_carry_graph import carry_solution, least_period


def test_constant_defect_has_zero_carry_solution() -> None:
    solution = carry_solution(capital_u=32, capital_v=27, defects=(4, 4, 4))
    assert solution == {
        "closed": True,
        "cofactor": 2617,
        "states": (4, 4, 4),
        "carries": (0, 0, 0),
        "constant": True,
        "nonzero_carries": 0,
        "elementary_adjacent_carry": False,
    }


def test_nonclosed_source_and_least_period() -> None:
    assert carry_solution(capital_u=32, capital_v=27, defects=(0, 4))["closed"] is False
    assert least_period(((0,), (1,), (0,), (1,))) == 2
