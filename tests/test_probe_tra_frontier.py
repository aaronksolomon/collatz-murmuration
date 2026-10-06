"""Exact controls for the clipped all-answer-proper precision frontier."""

from itertools import combinations

import pytest

from tools.probe_tra_coarse import coarse_key, decoded_prefix
from tools.probe_tra_cover import root_inventory
from tools.probe_tra_frontier import aggregate, disclosure_control, disclosure_threshold


def toy_members(n: int, u: int) -> list[tuple[int, int, int, int, int, int, int, int]]:
    members = []
    for identifier, ones in enumerate(combinations(range(n), u)):
        chosen = set(ones)
        word = "".join("1" if i in chosen else "0" for i in range(n))
        rotations = [word[j:] + word[:j] for j in range(n)]
        profile = int(min(rotations), 2)
        root = root_inventory(word, 2**n - 3**u)[0]
        members.append(
            (identifier, profile, rotations.index(min(rotations)), profile % 3, root.k, root.a, root.r2, root.r3)
        )
    return members


def test_disclosure_thresholds_and_even_odd_control_shapes() -> None:
    for n, u, expected in ((21, 13, 4), (22, 13, 2)):
        beta = disclosure_threshold(n, u)
        assert beta == expected
        word, key = disclosure_control(n, u)
        assert len(word) == n and word.count("1") == u
        assert decoded_prefix(key[2], beta) == "1" * beta
        k, a = key[:2]
        threshold = n + u - ((2**n - 3**u).bit_length() - 1)
        if (threshold - (n - u)) % 2 == 0:
            assert (k, a) == (beta + n - u, beta)
        else:
            assert (k, a) == (beta + n - u + 1, beta + 1)
    with pytest.raises(ValueError, match="invalid"):
        disclosure_threshold(5, 4)


def test_beta_control_is_a_singleton_on_complete_toy_row() -> None:
    n, u = 8, 5
    members = toy_members(n, u)
    beta = disclosure_threshold(n, u)
    _, key = disclosure_control(n, u)
    carrier = aggregate(members, u, beta, 0)[key]
    assert carrier.words == 1 and not carrier.proper


def test_all_proper_predicate_is_a_downset_on_complete_toy_row() -> None:
    members = toy_members(8, 5)
    partitions = {(b, c): aggregate(members, 5, b, c) for b in range(4) for c in range(4)}
    for (b, c), fine in partitions.items():
        for low_b in range(b + 1):
            for low_c in range(c + 1):
                coarse = partitions[low_b, low_c]
                if all(carrier.proper for carrier in fine.values()):
                    assert all(carrier.proper for carrier in coarse.values())
                for key, carrier in fine.items():
                    parent = coarse[coarse_key(*key, 5, low_b, low_c)]
                    assert carrier.words <= parent.words
                    assert carrier.profiles <= parent.profiles
                    assert carrier.phases <= parent.phases


def test_precision_clipping_supplies_the_terminal_upper_boundary() -> None:
    members = toy_members(8, 5)
    for b in range(4):
        low, high = aggregate(members, 5, b, 5), aggregate(members, 5, b, 20)
        assert low.keys() == high.keys()
        for key in low:
            assert low[key].words == high[key].words
