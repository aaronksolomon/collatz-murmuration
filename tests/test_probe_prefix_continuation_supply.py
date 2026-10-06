from random import Random

from tools.probe_prefix_continuation_supply import (
    continuation_word,
    sampled_lifts,
    score_prefix,
)
from tools.profile_parity_cylinders import parity_cylinder_residue


def test_sampled_lifts_stay_in_prefix_cylinder() -> None:
    prefix = (1, 1, 0)
    residue = parity_cylinder_residue(prefix)
    starts = sampled_lifts(
        residue=residue,
        modulus=1 << len(prefix),
        min_bits=5,
        max_bits=8,
        samples=20,
        rng=Random(1),
    )

    assert starts
    assert all(start % (1 << len(prefix)) == residue for start in starts)
    assert all(1 << 4 <= start < 1 << 8 for start in starts)


def test_continuation_word_returns_requested_length() -> None:
    assert len(continuation_word(7, 5)) == 5


def test_score_prefix_counts_compatible_suffixes() -> None:
    record = score_prefix(
        prefix=(1,),
        source="target",
        row=(4, 2),
        min_bits=4,
        max_bits=6,
        samples=16,
        rng=Random(1),
    )

    assert record.samples > 0
    assert record.residual_length == 3
    assert record.residual_odd_steps == 1
    assert 0 <= record.positive_denominator <= record.matched_suffix <= record.samples
