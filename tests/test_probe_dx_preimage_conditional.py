from tools.probe_dx_preimage_conditional import descend
from tools.probe_dx_preimage_cover import PreimageMap, TernaryCover


def test_ancestry_chain_and_explicit_cap():
    cover = TernaryCover()
    cover.insert(PreimageMap("1", 1, 1, 2))
    cover.insert(PreimageMap("110", 2, 3, 4))
    root, chain, complete = descend(31, cover)
    assert complete and root == 27
    assert chain == [dict(target=31, parent=27, word="110", weight=2)]
    root, chain, complete = descend(31, cover, 0)
    assert not complete and root == 31 and chain == []


def test_three_divisible_ancestor_is_retained():
    cover = TernaryCover()
    cover.insert(PreimageMap("1", 1, 1, 2))
    root, chain, complete = descend(47, cover)
    assert root == 31 and complete
    cover.insert(PreimageMap("110", 2, 3, 4))
    root, chain, complete = descend(47, cover)
    assert root == 27 and complete
    assert len(chain) == 2
