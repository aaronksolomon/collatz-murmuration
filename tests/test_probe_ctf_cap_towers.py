import pytest

from tools.probe_adversarial_admissibility_deficit import mechanical_increments
from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_ctf_cap_towers import cap_residues, mechanical_character, parse_rows


def test_parse_rows() -> None:
    assert parse_rows("12:7,13:8") == ((12, 7), (13, 8))


def test_cap_residues_match_direct_depth_sources() -> None:
    bridge = (0, 1, 2, 0, 0)
    weights = mechanical_weights(4, 3)
    denominator = 2**7 - 3**4
    assert weights == (27, 18, 24, 32)
    assert cap_residues(bridge, weights=weights, denominator=denominator) == (
        24,
        (2 * 18 + 24) % denominator,
        (4 * 27 + 2 * 18 + 24 + 4 * 32) % denominator,
    )


def test_cap_residues_reject_dimension_mismatch() -> None:
    with pytest.raises(ValueError, match="incompatible"):
        cap_residues((0, 1, 0), weights=(1,), denominator=5)


def test_mechanical_character_sends_bridge_image_to_determinant_root() -> None:
    n, u = 7, 4
    increments = mechanical_increments(u, n - u)
    values = (2, 3, 5, 7)
    source = tuple((1 << (increments[index] + 1)) * values[(index + 1) % u] - 3 * values[index] for index in range(u))
    weights = mechanical_weights(u, n - u)
    assert mechanical_character(source, weights=weights) == ((1 << n) - 3**u) * values[0]
