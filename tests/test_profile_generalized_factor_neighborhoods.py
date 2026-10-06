from tools.profile_generalized_factor_absorption import row_records
from tools.profile_generalized_factor_neighborhoods import (
    focus_adjacency_summary,
    neighborhood_words,
    one_swap_neighbors,
    records_for_words,
    summarize_records,
)


def test_one_swap_neighbors_preserve_fixed_row() -> None:
    word = (1, 1, 0, 1, 0)

    neighbors = one_swap_neighbors(word)

    assert len(neighbors) == 6
    assert all(len(neighbor) == len(word) for neighbor in neighbors)
    assert all(sum(neighbor) == sum(word) for neighbor in neighbors)


def test_neighborhood_words_canonicalizes_and_excludes_focus() -> None:
    denominator, records = row_records(
        multiplier=5,
        length=7,
        odd_steps=3,
        max_offset=101,
        sign="positive",
    )
    assert denominator == 3
    focus = tuple(record for record in records if record.missing_offset == 1)

    neighbors = neighborhood_words(focus, exclude_words=tuple(record.word for record in focus))

    assert neighbors
    assert all(word not in {record.word for record in focus} for word in neighbors)
    assert all(len(word) == 7 and sum(word) == 3 for word in neighbors)


def test_summarize_records_tracks_low_offset_rate() -> None:
    denominator, records = row_records(
        multiplier=5,
        length=7,
        odd_steps=3,
        max_offset=101,
        sign="positive",
    )
    focus = tuple(record for record in records if record.missing_offset == 1)
    neighbor_records = records_for_words(
        neighborhood_words(focus, exclude_words=tuple(record.word for record in focus)),
        denominator=denominator,
        multiplier=5,
        max_offset=101,
        sign="positive",
    )

    summary = summarize_records(
        "test",
        neighbor_records,
        denominator=denominator,
        max_offset=101,
    )

    assert summary.label == "test"
    assert summary.count == len(neighbor_records)
    assert summary.low_offset_count == summary.count


def test_focus_adjacency_counts_internal_links() -> None:
    _denominator, records = row_records(
        multiplier=5,
        length=7,
        odd_steps=3,
        max_offset=101,
        sign="positive",
    )
    focus = tuple(record for record in records if record.missing_offset == 1)

    summary = focus_adjacency_summary(focus, records)

    assert summary.focus_count == 2
    assert summary.internal_directed_edges == 2
    assert summary.internal_undirected_edges == 1
    assert summary.external_directed_edges > 0
