import pytest

from tools.generate_ia_v2_mechanical_bridge import bridge_data, mechanical_profile


def test_mechanical_and_example_bridge_reconstruct_expected_words() -> None:
    assert mechanical_profile(8, 5) == (0, 0, 1, 1, 2, 3)

    mechanical = bridge_data(8, 5, (0, 0, 0, 0, 0, 0))
    example = bridge_data(8, 5, (0, 0, 1, 0, 1, 0))
    clumped = bridge_data(8, 5, (0, 0, 1, 1, 2, 0))

    assert mechanical.gaps == (0, 1, 0, 1, 1)
    assert mechanical.word == (1, 1, 0, 1, 1, 0, 1, 0)
    assert example.gaps == (0, 0, 1, 0, 2)
    assert example.word == (1, 1, 1, 0, 1, 1, 0, 0)
    assert clumped.gaps == (0, 0, 0, 0, 3)
    assert clumped.word == (1, 1, 1, 1, 1, 0, 0, 0)


def test_bridge_validation_rejects_an_illegal_rise() -> None:
    with pytest.raises(ValueError, match="legal-rise"):
        bridge_data(8, 5, (0, 1, 1, 1, 0, 0))
