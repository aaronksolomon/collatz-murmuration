"""Sound fixed-count residual envelopes and exact critical thresholds."""

from tools.probe_tra_hidden import prehistories, trajectory
from tools.probe_tra_horizon import canonical_ceiling, residual_ok, scan


def test_all_small_valid_prehistories_obey_every_bound() -> None:
    for terminal in range(1, 9):
        for length in range(5):
            for weight in range(length + 1):
                for word, entrance in prehistories(terminal, length, weight).items():
                    for depth, value in enumerate(trajectory(entrance, word)):
                        assert residual_ok(terminal, value, length - depth, weight - word[:depth].count("1"))


def test_two_bit_symbolic_control() -> None:
    assert residual_ok(47, 206, 12, 6)
    assert residual_ok(47, 103, 11, 6)
    assert not residual_ok(47, 155, 10, 5)
    assert not residual_ok(47, 1, 3, 4)


def test_canonical_bound_and_critical_stop() -> None:
    # Numerator 81 + 54 + 72 + 48 + 64 = 319; determinant 13.
    assert canonical_ceiling(8, 5) == 24
    result = scan(47, 21, 13, 807)
    assert result["step"] == 9 and result["status"] == "critical"
    # D = 502829 is already below rho_min = 1586131 at depth zero.
    assert scan(1, 21, 13, 807)["status"] == "envelope"
    assert scan(1, 21, 13, 807)["step"] == 0
