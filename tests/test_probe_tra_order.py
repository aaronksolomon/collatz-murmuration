"""Order direction, balanced excursions and whole-carrier bypass controls."""

from tools.probe_tra_order import excursions, geometry, incoming_less


def test_order_and_excursions() -> None:
    assert incoming_less("1010", "0101")
    assert not incoming_less("0101", "1010")
    assert excursions("1010", "0101") == 2
    assert excursions("1100", "0011") == 1
    assert excursions("1010", "1010") == 0


def test_whole_carrier_bypass() -> None:
    words = ["101010", "010101", "100110"]
    above, escape, covers = geometry(words)
    assert above[0] == [1, 2]
    assert escape[0] == 1  # Three-excursion target has a one-excursion bypass.
    assert (0, 1, 3) not in covers


def test_empty_and_antichain() -> None:
    assert geometry([]) == ([], [], [])
    assert geometry(["1001", "0110"])[0] == [[], []]
