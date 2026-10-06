from tools.probe_low_q_mxq_random import (
    CandidateRow,
    build_candidate_rows,
    cyclic_numerator_mod,
    eligible_offsets,
    exact_probe_row,
    maybe_hit,
    q_abs_for_word,
    row_denominator,
)


def test_eligible_offsets_are_small_odd_divisors() -> None:
    assert eligible_offsets(3 * 11 * 23, 25) == (1, 3, 11, 23)


def test_candidate_rows_include_saved_m13_q9_long_cycle_row() -> None:
    rows = build_candidate_rows(
        max_multiplier=25,
        max_length=18,
        max_offset=25,
        min_length=12,
        offset_sign="positive",
    )

    assert any(
        row.multiplier == 13
        and row.length == 12
        and row.odd_steps == 3
        and 9 in row.eligible_offsets
        for row in rows
    )


def test_modular_numerator_matches_known_hit() -> None:
    word = tuple(int(bit) for bit in "000000011001")
    denominator = row_denominator(multiplier=13, length=12, odd_steps=3)

    assert cyclic_numerator_mod(word, multiplier=13, modulus=denominator) == 422


def test_maybe_hit_recovers_saved_m13_q9_cycle() -> None:
    word = tuple(int(bit) for bit in "000000011001")
    row = CandidateRow(
        multiplier=13,
        length=12,
        odd_steps=3,
        denominator=row_denominator(multiplier=13, length=12, odd_steps=3),
        pressure=0.0,
        eligible_offsets=(1, 3, 9),
    )

    hit = maybe_hit(word, row, max_offset=25, cycle_sign="positive")

    assert hit is not None
    assert hit.offset == 9
    assert hit.coordinates[0] == 128
    assert min(hit.coordinates) == 1


def test_q_abs_for_word_tracks_absorbed_denominator() -> None:
    word = tuple(int(bit) for bit in "000000011001")
    row = CandidateRow(
        multiplier=13,
        length=12,
        odd_steps=3,
        denominator=row_denominator(multiplier=13, length=12, odd_steps=3),
        pressure=0.0,
        eligible_offsets=(1, 3, 9),
    )

    assert q_abs_for_word(word, row) == (9, 211)


def test_exact_probe_row_returns_support_stats() -> None:
    row = CandidateRow(
        multiplier=5,
        length=5,
        odd_steps=2,
        denominator=row_denominator(multiplier=5, length=5, odd_steps=2),
        pressure=0.0,
        eligible_offsets=(1, 7),
    )
    heap = []
    seen = set()

    stats = exact_probe_row(
        row,
        max_offset=25,
        cycle_sign="positive",
        top=10,
        heap=heap,
        seen=seen,
    )

    assert stats.tested == 2
    assert stats.hits == 2
    assert stats.min_q_abs == 1
    assert stats.min_hit_q_abs == 1
