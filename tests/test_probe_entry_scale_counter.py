from tools.probe_entry_scale_counter import (
    build_cap_summaries,
    build_distribution_summaries,
    parse_bit_string,
    record_filters,
    score_row,
    start_count_up_to,
)


def test_parse_bit_string_rejects_non_binary_text() -> None:
    assert parse_bit_string("101") == (1, 0, 1)


def test_score_row_counts_first_visible_entries_for_tiny_row() -> None:
    records = score_row(row=(2, 1), floor_value=1)

    assert len(records) == 2
    assert sorted(record.floor_entry for record in records) == [1, 2]
    assert sum(start_count_up_to(record, 1) for record in records) == 1
    assert sum(start_count_up_to(record, 4) for record in records) == 2


def test_cap_summaries_report_entry_and_start_counts() -> None:
    records = score_row(row=(2, 1), floor_value=1)
    filters = record_filters(records, max_losses=(), include_cylinder=False)

    caps = build_cap_summaries(filters, entry_bits=(0, 2), total_words=len(records))
    by_cap = {summary.cap_bits: summary for summary in caps}

    assert by_cap[0].entry_words == 1
    assert by_cap[0].starts == 1
    assert by_cap[2].entry_words == 2
    assert by_cap[2].starts == 2


def test_distribution_summaries_include_empty_loss_filter() -> None:
    records = score_row(row=(2, 1), floor_value=1)
    filters = record_filters(records, max_losses=(-1.0,), include_cylinder=False)

    summaries = build_distribution_summaries(filters)
    by_label = {summary.label: summary for summary in summaries}

    assert by_label["all"].count == 2
    assert by_label["loss<=-1"].count == 0
    assert by_label["loss<=-1"].entry_bits is None
