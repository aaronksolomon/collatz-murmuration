from tools.catalog_pareto_witnesses import (
    CatalogEntry,
    dedupe_entries,
    entry_from_record,
    word_shape,
)
from tools.probe_floor_cokernel import floor_cokernel_records


def test_word_shape_reports_blocks_extra_zeros_and_range() -> None:
    blocks, extra_zeros, log_range = word_shape((1, 1, 0, 1, 0))

    assert blocks == 2
    assert extra_zeros == 0
    assert log_range > 0


def test_entry_from_record_carries_shared_metrics() -> None:
    record = floor_cokernel_records(((1, 1, 0, 1, 0),), denominator=5, ab_weight=1)[0]

    entry = entry_from_record(
        family="test",
        source="unit",
        row=(5, 3),
        record=record,
        denominator_bits=3,
    )

    assert entry.family == "test"
    assert entry.row == (5, 3)
    assert entry.block_count == 2
    assert entry.extra_zeros == 0
    assert entry.word == (1, 1, 0, 1, 0)


def test_dedupe_entries_keeps_first_matching_word_source() -> None:
    entry = CatalogEntry(
        family="test",
        source="a",
        row=(5, 3),
        floor_ratio=1,
        absorbed_gcd=1,
        absorbed_bits=0,
        pressure=-1,
        block_count=2,
        extra_zeros=0,
        log_range_bits=1,
        word=(1, 1, 0, 1, 0),
    )

    assert dedupe_entries([entry, entry]) == [entry]
