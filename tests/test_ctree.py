from anytree import LevelOrderIter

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


def test_ctree_exposes_browser_free_tree_data() -> None:
    tree = Ctree(5, 3)
    nodes = list(tree.traverse(nodes=True))
    edges = [(node.parent.val, node.val) for node in nodes if node.parent]

    assert tree.rootval == 5
    assert tree.child_list(5) == [10, 3]
    assert tree.leaves == [20, 3]
    assert (tree.min, tree.max) == (3, 20)
    assert edges == [(5, 10), (10, 20), (5, 3)]


def test_ctree_traversal_supports_level_order_without_display() -> None:
    tree = Ctree(5, 3)

    assert tree.traverse(iterator=LevelOrderIter) == [5, 10, 3, 20]
