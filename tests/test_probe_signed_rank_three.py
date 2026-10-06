import csv
from fractions import Fraction

from collatz.cycle_bounds import convergents_and_semiconvergents, log2_three_bounds
from tools.probe_signed_rank_three import (
    candidate_record,
    canonical_pair_rotation,
    positive_triples,
    rank_three_sources,
    run_probe,
)


def test_positive_triples_and_rotation_canonicalization() -> None:
    assert list(positive_triples(5)) == [
        (1, 1, 3),
        (1, 2, 2),
        (1, 3, 1),
        (2, 1, 2),
        (2, 2, 1),
        (3, 1, 1),
    ]
    assert canonical_pair_rotation((1, 2, 3), (2, 3, 4))
    assert not canonical_pair_rotation((2, 3, 1), (3, 4, 2))


def test_rank_three_sources_match_direct_formula_and_propagation() -> None:
    heights = (1, 1, 2)
    distances = (2, 2, 3)
    sources = rank_three_sources(heights, distances)
    assert sources == (345, 1147, 1273)

    length = sum(heights) + sum(distances)
    odd_steps = sum(distances)
    denominator = (1 << length) - 3**odd_steps
    for index in range(3):
        next_index = (index + 1) % 3
        previous_index = (index - 1) % 3
        assert 2 ** (heights[index] + distances[index]) * sources[next_index] - 3 ** distances[
            previous_index
        ] * sources[index] == denominator * (2 ** heights[index] - 1)


def test_candidate_record_and_streamed_probe(tmp_path) -> None:
    record = candidate_record(
        length=11,
        odd_steps=7,
        heights=(1, 1, 2),
        distances=(2, 2, 3),
    )
    assert record["denominator_abs"] == 139
    assert record["min_brox_source"] == 345
    assert record["full_divisibility"] == 0

    prefix = tmp_path / "negative_rank3"
    state = run_probe(
        max_length=11,
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        checkpoint_candidates=1,
    )
    assert state.complete
    assert state.candidates > 0
    assert state.size_survivors > 0

    with prefix.with_name(prefix.name + "_rows.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert sum(int(row["candidates"]) for row in rows) == state.candidates
    summary = prefix.with_name(prefix.name + "_summary.md").read_text()
    assert "Coprime Negative Rank-Three Census" in summary
    assert "reproducibility command" in summary


def test_global_rank_three_continued_fraction_front_certificate() -> None:
    log2_lower, _, lambda_lower, _ = log2_three_bounds(terms=40)
    prefix = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2)
    lower_convergents = [
        (numerator, denominator)
        for numerator, denominator, is_convergent in convergents_and_semiconvergents(prefix)
        if is_convergent and Fraction(numerator, denominator) < lambda_lower
    ]

    assert [item for item in lower_convergents if item[1] <= 799] == [
        (1, 1),
        (3, 2),
        (19, 12),
        (84, 53),
        (1054, 665),
    ]
    assert next(item for item in lower_convergents if item[1] > 799) == (50_508, 31_867)

    assert 25 * 800 > 155 * 129
    assert Fraction(12 * 64, 2**12) < log2_lower
    assert Fraction(3, 2**12) < Fraction(1, 9)
    assert Fraction(3**12 - 2**19, 3**12) > Fraction(1, 100)
    assert Fraction(3, 2**20) < Fraction(1, 1436)
    assert Fraction(3**53 - 2**84, 3**53) > Fraction(1, 1436)
    assert Fraction(3, 2**128) < Fraction(1, 65_064)
    assert Fraction(3**665 - 2**1054, 3**665) > Fraction(1, 65_064)
