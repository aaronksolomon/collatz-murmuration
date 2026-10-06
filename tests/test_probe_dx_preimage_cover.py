import csv
from fractions import Fraction

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_preimage_cover import (
    PreimageMap,
    TernaryCover,
    catalog,
    children,
    load_cover,
    root_count,
    threshold_disagreement,
)


def replay(root, word):
    for char in word:
        assert root % 2 == int(char)
        root = (3 * root + 1) // 2 if char == "1" else root // 2
    return root


def test_all_small_map_domains_and_upward_invariants():
    level = [PreimageMap("", 0, 0, 0)]
    for _ in range(8):
        level = [child for parent in level for child in children(parent)]
        for mapping in level:
            for k in range(4):
                target = mapping.endpoint + 3**mapping.weight * k
                source = mapping.ancestor(target)
                assert 0 < source < target
                assert replay(source, mapping.word) == target
                if target % 4 == 3:
                    assert source % 4 == 3


def test_ternary_nested_disjoint_union_and_crt_count():
    cover = TernaryCover()
    first = PreimageMap("1", 1, 1, 2)
    nested = PreimageMap("11", 2, 3, 8)
    other = PreimageMap("110", 2, 3, 4)
    assert cover.insert(nested)
    assert cover.insert(first)
    assert not cover.insert(nested)
    assert cover.insert(other)
    assert cover.density() == Fraction(4, 9)
    for upper in (3, 11, 127, 1000):
        count = sum(root_count(m, upper) for m in cover.maps())
        brute = sum(cover.lookup(x) is not None for x in range(3, upper + 1, 4))
        assert count == brute
    assert cover.lookup(9) is None
    assert cover.lookup(7) is None


def test_catalog_streams_and_matches_brute_union(tmp_path):
    output = Stream(tmp_path, {"test": True})
    try:
        assert catalog(output, 8) == "complete"
    finally:
        output.close("test_done")
    cover = load_cover(tmp_path / "antichains.csv", 8)
    with (tmp_path / "prefixes.csv").open() as f:
        all_maps = [
            PreimageMap(r["word"], int(r["weight"]), int(r["entrance"]), int(r["endpoint"])) for r in csv.DictReader(f)
        ]
    for x in range(3, 1000, 4):
        assert (cover.lookup(x) is not None) == any(m.ancestor(x) is not None for m in all_maps)


def test_threshold_control_is_not_always_identical():
    assert threshold_disagreement(5, 3, 24) == 5
    assert threshold_disagreement(100, 63, 24) is None
