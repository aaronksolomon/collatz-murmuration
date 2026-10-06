"""Tests for the adversarial weak-ordinal RLL probe."""

import random

from tools.probe_rll_ordinal_adversarial import (
    PairCandidate,
    adversarial_candidates,
    exact_weak_audit,
    rotate_word,
)
from tools.probe_rll_ordinal_large_n import LargeWord


def _word(g: tuple[int, ...], r_value: int, q: int = 0) -> LargeWord:
    return LargeWord(g, r_value, q, True, "test")


def test_rotate_word_preserves_value_and_moves_selector() -> None:
    word = _word((0, 1, 2, 0), 17, q=2)

    rotated = rotate_word(word, 1)

    assert rotated.g == (1, 2, 0, 0)
    assert rotated.r_value == 17
    assert rotated.q == 1


def test_exact_weak_audit_detects_known_global_failure() -> None:
    candidate = PairCandidate(
        _word((0, 1, 0, 1, 1), 319),
        _word((1, 0, 1, 0, 1), 319),
        "known_failure",
    )

    result = exact_weak_audit(
        candidate,
        rng=random.Random(11),
        screen_prefix=16,
    )

    assert not result.passes
    assert result.exchanges_checked == result.eligible_exchanges == 4
    assert result.failed_prefix == 4


def test_adversarial_candidates_include_relative_alignments() -> None:
    pool = [
        _word((0, 1, 2, 0), 10, q=1),
        _word((1, 0, 1, 1), 11, q=3),
        _word((2, 0, 0, 1), 14, q=0),
    ]

    candidates = adversarial_candidates(
        pool,
        [],
        rng=random.Random(7),
        rank_window=1,
        tail_size=2,
        random_pairs=0,
    )

    relative_words = {
        candidate.y.g
        for candidate in candidates
        if candidate.x.g == pool[0].g and candidate.kind.startswith(("near_r_rank", "low_r_tail"))
    }
    assert len(relative_words) >= 3
