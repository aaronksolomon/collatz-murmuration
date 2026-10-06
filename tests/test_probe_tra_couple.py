"""Independent small exact controls for the connected coarse-query audit."""

from itertools import combinations

import pytest

from tools.probe_tra_coarse import Carrier, coarse_key, critical_candidate, g1_index
from tools.probe_tra_couple import (
    baseline_from_pair,
    boundary_jet,
    jet_check,
    physical_observation,
    query_status,
    step,
    transported_candidates,
)
from tools.probe_tra_cover import root_inventory


def words(n: int, u: int):
    for positions in combinations(range(n), u):
        chosen = set(positions)
        yield "".join(str(int(i in chosen)) for i in range(n))


def test_boundary_decoder_all_small_physical_words() -> None:
    n, u = 8, 5
    denominator = 2**n - 3**u
    charge = n + u - (denominator.bit_length() - 1)
    for word in words(n, u):
        original, shifted = root_inventory(word, denominator)[:2]
        jet = boundary_jet((original.k, original.a), (shifted.k, shifted.a), int(word[0]), charge)
        assert jet == (word + word)[original.k : original.k + len(jet)]
        assert physical_observation(word, u, charge) == (original.k, original.a, original.r2, original.r3)


def test_type_decoder_has_all_five_boundary_patterns() -> None:
    assert boundary_jet((6, 5), (5, 5), 0, 10) == ""
    assert boundary_jet((6, 4), (6, 4), 0, 10) == "0"
    assert boundary_jet((6, 4), (6, 5), 0, 10) == "1"
    assert boundary_jet((6, 4), (6, 4), 1, 10) == "1"
    assert boundary_jet((6, 4), (7, 3), 1, 10) == "00"
    assert boundary_jet((6, 4), (7, 4), 1, 10) == "01"
    with pytest.raises(ValueError):
        boundary_jet((6, 4), (8, 4), 1, 10)


def test_full_child_and_baseline_jet_partitions_agree() -> None:
    n, u, c = 13, 8, 0
    denominator = 2**n - 3**u
    charge = n + u - (denominator.bit_length() - 1)
    forward, backward = {}, {}
    for word in words(n, u):
        first = physical_observation(word, u, charge)
        second = physical_observation(word[1:] + word[:1], u, charge)
        bit = int(word[0])
        key0, key1 = coarse_key(*first, u, 1, c), coarse_key(*second, u, 1, c + 1 + bit)
        baseline = coarse_key(*first, u, 2, c + 1)
        assert baseline_from_pair(key0, key1, u, c) == baseline
        jet = boundary_jet(first[:2], second[:2], bit, charge)
        full, alternative = (key0, key1), (baseline, jet)
        assert forward.setdefault(full, alternative) == alternative
        assert backward.setdefault(alternative, full) == full


def test_candidate_transport_equals_independent_endpoint_check() -> None:
    n, u, upper, c = 13, 8, 100, 0
    charge = n + u - ((2**n - 3**u).bit_length() - 1)
    pool = [critical_candidate(x, n, u, upper) for x in range(1, upper + 1)]
    candidates = {item.x: item for item in pool}
    initial = g1_index(pool, u, 1, c)
    baseline_index = g1_index(pool, u, 2, c + 1)
    second_indices = {a: g1_index(pool, u, 1, c + 1 + a) for a in (0, 1)}
    seen = set()
    for word in words(n, u):
        first = physical_observation(word, u, charge)
        second = physical_observation(word[1:] + word[:1], u, charge)
        bit = int(word[0])
        key0, key1 = coarse_key(*first, u, 1, c), coarse_key(*second, u, 1, c + 1 + bit)
        if (key0, key1) in seen:
            continue
        seen.add((key0, key1))
        baseline = coarse_key(*first, u, 2, c + 1)
        jet = boundary_jet(first[:2], second[:2], bit, charge)
        second_candidates = second_indices[bit].get(key1, ())
        joint = transported_candidates(initial.get(key0, ()), second_candidates)
        assert joint == transported_candidates(baseline_index.get(baseline, ()), second_candidates)
        independent = tuple(
            x
            for x in baseline_index.get(baseline, ())
            if jet_check(candidates[x], jet, upper)["disposition"] == "survivor"
        )
        assert joint == independent
        if not jet:
            assert joint == baseline_index.get(baseline, ())


def test_properness_does_not_filter_arithmetically_rejected_members() -> None:
    first = (0, 10, 0, 7, 5, 3, 1, 2)
    carrier = Carrier(first)
    carrier.add(first)
    carrier.add((1, 10, 1, 7, 5, 3, 1, 2))
    assert not carrier.proper
    carrier.add((2, 11, 0, 8, 5, 3, 1, 2))
    assert carrier.proper
    assert transported_candidates((1,), ()) == ()
    assert carrier.words == 3 and carrier.proper


def test_query_admissibility_includes_rejecting_children() -> None:
    assert query_status(1, 0, 1, 2) == (False, False, "inadmissible")
    assert query_status(0, 0, 1, 2) == (True, True, "winning")
    assert query_status(0, 1, 1, 2) == (True, False, "endpoint_gain_survivor")
    assert query_status(0, 1, 0, 2) == (True, False, "baseline_rejection_survivor")
    assert query_status(0, 1, 0, 0) == (True, False, "nonfiring")


def test_invalid_precision_and_state_guards() -> None:
    with pytest.raises(ValueError, match="unclipped"):
        baseline_from_pair((4, 3, 1, 0), (4, 3, 1, 0), 4, 2)
    with pytest.raises(ValueError, match="positive"):
        step(0)
    candidate = critical_candidate(3, 13, 8, 100)
    with pytest.raises(ValueError, match="jet"):
        jet_check(candidate, "2", 100)
