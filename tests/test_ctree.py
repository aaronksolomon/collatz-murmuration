from collatz.ctree import Ctree


def test_ctree_defaults_to_canonical_inverse_map() -> None:
    tree = Ctree(1, 3)

    assert tree.rootval == 1
    assert tree.traverse() == [1, 2, 4, "c1"]


def test_ctree_accepts_none_filter_and_generalized_mk_pair() -> None:
    tree = Ctree(1, 3, None, (5, 1))

    assert tree.traverse() == [1, 2, 4]


def test_ctree_accepts_keyword_mk_pair() -> None:
    tree = Ctree(1, depth=3, mk_pair=(5, 1))

    assert tree.traverse() == [1, 2, 4]
