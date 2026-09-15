import itertools

import pytest

from tools.probe_dx_ancestry_bank import derive_forest, source_trace
from tools.probe_dx_preimage_cover import PreimageMap, children
from tools.probe_dx_preimage_finite import lower_survives


def test_source_stop_is_exact_and_longer_words_are_disallowed():
    record = source_trace(3, 100, 63, 32)
    assert record["upward_stop"] == 4
    assert record["row_stop"] == 4
    q = 0
    for b, bit in enumerate(record["parity"], 1):
        q += int(bit)
        assert (3**q > 2**b) == (b < 4)


def test_capped_source_is_not_a_complete_certificate():
    record = source_trace(27, 100, 63, 100, step_cap=3)
    assert record["status"] == "step_cap"
    assert record["upward_stop"] == 0
    assert record["steps"] == 3


def test_source_edges_match_all_short_words_and_closed_bank():
    roots = [x for x in range(3, 256, 4) if lower_survives(x, 8, 100, 63)]
    members = set(roots)
    traced = set()
    for root in roots:
        source_trace(
            root,
            100,
            63,
            32,
            visit=lambda x, depth, word, root=root: (
                traced.add((root, x, word)) if x in members and depth <= 8 else None
            ),
        )
    maps = [PreimageMap("", 0, 0, 0)]
    expected = set()
    for _ in range(8):
        maps = [child for parent in maps for child in children(parent)]
        for target, mapping in itertools.product(roots, maps):
            parent = mapping.ancestor(target)
            if parent is not None:
                assert parent in members
                expected.add((parent, target, mapping.word))
    assert traced == expected


def test_forest_preserves_primitive_sources_and_rejects_missing_parent():
    assert derive_forest([3, 7, 11, 15], {7: 3, 15: 7}) == {3: 3, 7: 3, 11: 11, 15: 3}
    with pytest.raises(ArithmeticError):
        derive_forest([7], {7: 3})


def test_noncritical_row_stop_and_universal_stop_are_distinct():
    records = [source_trace(x, 5, 3, 32) for x in range(3, 128, 4)]
    assert any(r["upward_stop"] < r["row_stop"] for r in records)
    assert all(r["row_stop"] == 0 or r["upward_stop"] <= r["row_stop"] for r in records)


def test_ancestry_visits_after_an_excursion_above_the_window_are_kept():
    visits = []
    source_trace(27, 100, 63, 32, visit=lambda x, depth, word: visits.append((x, depth, word)))
    assert visits[:3] == [(41, 1, "1"), (62, 2, "11"), (31, 3, "110")]


def test_stronger_survival_inherits_the_all_depth_core():
    roots = [x for x in range(3, 256, 4) if lower_survives(x, 8, 100, 63)]
    records = {}
    pairs = set()
    for root in roots:
        records[root] = source_trace(
            root, 100, 63, 64, visit=lambda x, depth, word, root=root: pairs.add((root, x)) if x in roots else None
        )
    core = set(roots) - {x for _, x in pairs}
    for h in (8, 12, 16, 24, 32):
        kept = {x for x in roots if records[x]["row_stop"] == 0 or records[x]["row_stop"] > h}
        assert all(y in kept for y, x in pairs if x in kept)
        assert kept - {x for y, x in pairs if y in kept} == kept & core
