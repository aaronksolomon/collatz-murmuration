import random

import pytest

from tools.profile_pareto_neighborhoods import (
    one_swap_neighbors,
    parse_word,
    sampled_swap_neighbors,
    summarize_neighborhood,
)


def test_parse_word_rejects_non_binary_text() -> None:
    with pytest.raises(Exception, match="word"):
        parse_word("1012")


def test_one_swap_neighbors_preserve_row() -> None:
    word = (1, 1, 0, 1, 0)

    neighbors = one_swap_neighbors(word)

    assert len(neighbors) == 6
    assert all(len(neighbor) == len(word) for neighbor in neighbors)
    assert all(sum(neighbor) == sum(word) for neighbor in neighbors)


def test_sampled_swap_neighbors_are_deterministic_for_seed() -> None:
    word = (1, 1, 0, 1, 0)

    left = sampled_swap_neighbors(word, swaps=2, samples=4, rng=random.Random(1))
    right = sampled_swap_neighbors(word, swaps=2, samples=4, rng=random.Random(1))

    assert left == right


def test_summarize_neighborhood_reports_factor_hits() -> None:
    words = ((1, 1, 0, 1, 0), (1, 0, 1, 1, 0))

    summary = summarize_neighborhood(
        "test",
        words,
        denominator=5,
        ab_weight=1,
        factor=5,
    )

    assert summary.label == "test"
    assert summary.count == 2
    assert summary.expected_hits == pytest.approx(2 / 5)
    assert summary.hits == 0
    assert summary.best_hit is None
