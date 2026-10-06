from math import gcd

from collatz.cycles import cyclic_numerator
from tools.probe_floor_cokernel import (
    bucket_records,
    cokernel_gcd,
    exact_necklaces,
    floor_cokernel_records,
    summarize_bucket,
)


def test_floor_cokernel_records_track_missing_denominator() -> None:
    words = exact_necklaces(5, 3, primitive_only=False)
    records = floor_cokernel_records(words, denominator=5, ab_weight=1)

    assert len(records) == 2
    assert {record.missing_denominator for record in records} == {5}
    assert all(record.floor_ratio > 0 for record in records)


def test_cokernel_gcd_matches_rooted_cyclic_numerator() -> None:
    word = (1, 1, 0, 1, 0)

    assert cokernel_gcd(5, word) == gcd(5, cyclic_numerator(word))


def test_bucket_records_include_threshold_and_top_floor() -> None:
    words = exact_necklaces(8, 5, primitive_only=True)
    records = floor_cokernel_records(words, denominator=13, ab_weight=1)

    buckets = bucket_records(records, thresholds=(0.5,), top_count=2)

    assert buckets[0].label == "all"
    assert buckets[0].count == len(records)
    assert any(bucket.label == "floor >= 0.5" for bucket in buckets)
    top = buckets[-1]
    assert top.label == "top floor 2"
    assert top.count == 2


def test_summarize_bucket_records_best_absorption() -> None:
    words = exact_necklaces(6, 3, primitive_only=False)
    records = floor_cokernel_records(words, denominator=7, ab_weight=1)
    summary = summarize_bucket("all", records)

    assert summary.count == len(records)
    assert summary.best_gcd >= 1
    assert summary.best_missing == 7 // summary.best_gcd
