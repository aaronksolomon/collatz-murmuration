import csv
import time
from collections import OrderedDict

import pytest

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_survivor_tails import LARGE_ROW, trace_root
from tools.probe_dx_tail_reuse import Certificate, cache_path, replay, run_cohort, score_path, transfers


def test_strict_slack_and_horizon_conditions():
    certificate = Certificate(5, 10, 123, 75)
    assert transfers(100, 63, 76, 47, certificate)
    assert not transfers(100, 63, 76, 48, certificate)
    assert not transfers(100, 63, 99, 0, certificate)
    assert not transfers(100, 60, 1, 1, Certificate(1, 40, 1, 0))


def test_saved_failure_replay_and_certificate_soundness():
    root = (1 << 75) - 1
    row = trace_root(*LARGE_ROW, root, 1000)
    path = replay({k: str(v) for k, v in row.items()}, *LARGE_ROW)
    cache = OrderedDict()
    cache_path(path, cache, root, *LARGE_ROW, 1000)
    hit = score_path(path, cache, *LARGE_ROW)
    assert hit["hit"] and hit["hit_depth"] == 75
    assert hit["saved_steps"] == row["first_failure"] - 75
    for b, q, state in path[75:-1]:
        certificate = cache[state]
        assert transfers(*LARGE_ROW, b, q, certificate)
        value, ones = state, 0
        for _ in range(certificate.length):
            bit = value & 1
            ones += bit
            value = (3 * value + 1) // 2 if bit else value // 2
        assert certificate.threshold == LARGE_ROW[1] * certificate.length - LARGE_ROW[0] * ones
    row["last_state"] += 1
    with pytest.raises(ArithmeticError):
        replay({k: str(v) for k, v in row.items()}, *LARGE_ROW)


def test_cohort_streams_distinct_source_and_witness_fields(tmp_path):
    record = trace_root(*LARGE_ROW, (1 << 75) - 1, 1000)
    source = tmp_path / "input.csv"
    with source.open("w") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(record))
        writer.writeheader()
        writer.writerow(record)
        writer.writerow(record)
    output = Stream(tmp_path / "out", {"test": True})
    try:
        with (tmp_path / "accepted.jsonl").open("w") as accepted:
            summary = run_cohort(source, False, output, accepted, time.monotonic() + 10)
        assert summary["unique"] == 1
        assert summary["duplicates"] == 1
        assert summary["hits"] == 0
        assert output.count == 1
    finally:
        output.close("test_done")
