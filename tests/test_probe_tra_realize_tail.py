"""Regression controls for exact-prior retry and paired forward rejection."""

from tools.probe_tra_realize_tail import prehistories, scan


def test_complete_canonical_control_family() -> None:
    word = "1110110111111001111011011111100000011001110100"
    prefix = word[:20]
    family = prehistories(167, 26, 29 - prefix.count("1"), admit_suffix=lambda d, b: 29 * d >= 46 * b)
    assert {prefix + h for h in family} == {word}
    assert list(family.values()) == [2331]


def test_matched_forward_control() -> None:
    upper = 2**17 * (3**29 - 2**29) // (2**46 - 3**29)
    result = scan(167, 46, 29, upper, critical=False)
    assert result["step"] == 30 and result["status"] == "envelope"
