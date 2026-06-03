import pytest

from collatz.colorint import ColInt, UnknownColorError
from collatz.ctree import Ctree, Filter


def test_colint_color_uses_odd_mod6_and_even_mod9_classes() -> None:
    assert ColInt.color(5) == ColInt.WHITE
    assert ColInt.iscolor(5, ColInt.WHITE)
    assert not ColInt.iscolor(5, ColInt.BLUE)

    assert ColInt.color(8) == ColInt.DEEPGREEN
    assert ColInt.iscolor(8, ColInt.GREEN)
    assert ColInt.iscolor(8, ColInt.DEEPGREEN)
    assert not ColInt.iscolor(8, ColInt.WHITE)


def test_colint_rejects_unknown_color() -> None:
    with pytest.raises(UnknownColorError):
        ColInt.iscolor(5, "ORANGE")


def test_ctree_color_filter_uses_modular_color_classes() -> None:
    tree = Ctree(5, 3)
    filtered = tree.traverse(_filter=Filter.color([ColInt.WHITE]))

    assert filtered == [5]
