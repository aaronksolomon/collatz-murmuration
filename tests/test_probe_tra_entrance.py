"""Independent small-domain checks for forward carrier enumeration."""

import pytest

from tools.probe_tra_entrance import entrance_candidates, forward_word, target_geometry
from tools.probe_tra_hidden import prehistories


def test_forward_sieve_matches_inverse() -> None:
    for length in range(7):
        for weight in range(length + 1):
            for terminal in range(1, 14):
                expected = prehistories(terminal, length, weight)
                actual = {}
                for value in entrance_candidates(terminal, length, weight):
                    status, word = forward_word(value, terminal, length, weight)
                    if status == "accepted":
                        actual[word] = value
                assert actual == expected
                for residue in range(3):
                    restricted = {h: v for h, v in actual.items() if v % 3 == residue}
                    found = {}
                    for value in entrance_candidates(terminal, length, weight, residue, 3):
                        status, word = forward_word(value, terminal, length, weight)
                        if status == "accepted":
                            found[word] = value
                    assert found == restricted


def test_geometry() -> None:
    assert target_geometry([], 2) == "empty"
    assert target_geometry([1, 3], 2) == "internal_missing"
    assert target_geometry([1, 3], 3) == "match"
    assert target_geometry([1, 3], 4) == "outside"


def test_invalid_domain() -> None:
    with pytest.raises(ValueError):
        entrance_candidates(0, 2, 1)
    with pytest.raises(ValueError):
        forward_word(1, 1, 1, 2)
