from itertools import product

import pytest

from tools.probe_tra_budget import PrefixPolicy, scalar_trace
from tools.probe_tra_horizon import residual_ok


def test_scalar_trace_has_known_positive_cycle_control():
    assert all(not r["failures"] for r in scalar_trace(1, 2, 1, 2))
    assert all(not r["failures"] for r in scalar_trace(2, 2, 1, 2))


def test_primitive_repetition_and_scalar_horizon():
    rows = scalar_trace(1, 5, 3, 10)
    assert "repeat" in rows[2]["failures"]
    assert len(rows) == 6
    assert rows[3]["bits"] == "101"
    assert rows[3]["value"] == 2


def test_fixed_weight_extrema_and_residual_baseline():
    for n in range(1, 7):
        for u in range(n + 1):
            nums = []
            for word in product((0, 1), repeat=n):
                if sum(word) == u:
                    rho = 0
                    for j, bit in enumerate(word):
                        rho = 3**bit * rho + (1 << j) * bit
                    nums.append(rho)
            assert min(nums) == 3**u - 2**u
            assert max(nums) == 2 ** (n - u) * (3**u - 2**u)
    for row in scalar_trace(47, 22, 13, 312):
        assert residual_ok(47, row["value"], row["length"], row["weight"]) == (
            "weight" not in row["failures"] and "envelope" not in row["failures"]
        )


def test_two_live_answers_and_independent_policy_replay():
    game = PrefixPolicy(["00", "00", "11", "11"], [1, 2, 3, 4], [1, 2, 3, 4], ["01", "10"])
    assert game.solve()[0] == 2
    replay = game.replay()
    assert sum(not r["candidates"] for r in replay) == 2


def test_future_candidate_bits_are_unavailable():
    game = PrefixPolicy(["0", "0", "1", "1"], [1, 2, 3, 4], [1, 2, 3, 4], ["0", "1"])
    assert game.solve()[0] is None
    assert game.nodes == 1


def test_rejecting_singleton_makes_query_illegal():
    game = PrefixPolicy(["01", "10"], [1, 2], [1, 2], ["00"])
    assert game.solve()[0] is None


def test_constant_physical_answer_can_remove_one_of_two_pins():
    game = PrefixPolicy(["00", "00"], [1, 2], [1, 2], ["01", "10"])
    assert game.solve()[0] == 2
    game.replay()


def test_invalid_row_and_unaligned_prefixes():
    with pytest.raises(ValueError):
        scalar_trace(1, 4, 2, 10)
    with pytest.raises(ValueError):
        PrefixPolicy(["01", "10"], [1, 2], [1, 2], ["0"])
