import pytest

from tools.probe_tra_seed import extension, seed_word


def test_known_seed_extension():
    small = seed_word(441, 9)
    assert small is not None
    assert extension(small, 99) == seed_word(441)


def test_seed_validation():
    with pytest.raises(ValueError):
        seed_word(0)
    with pytest.raises(ValueError):
        extension("101", 1)
