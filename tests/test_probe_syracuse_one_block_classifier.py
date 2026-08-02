import csv
import json

from tools.probe_syracuse_one_block_classifier import (
    classify_exponent,
    first_positive_denominator_height,
    run_probe,
)


def test_first_positive_denominator_height_is_exact() -> None:
    assert first_positive_denominator_height(1) == 1
    assert first_positive_denominator_height(2) == 2
    assert first_positive_denominator_height(3) == 2


def test_small_exponents_leave_only_the_trivial_fixed_point() -> None:
    first = classify_exponent(1)
    assert (first.denominator, first.max_quotient, first.odd_quotients_tested) == (1, 1, 1)
    assert [(item["p"], item["h"], item["quotient"], item["source"], item["target"]) for item in first.solutions] == [
        (1, 1, 1, 1, 1)
    ]

    assert classify_exponent(2).max_quotient == 0
    assert classify_exponent(3).solutions == ()


def test_probe_streams_complete_finite_certificate(tmp_path) -> None:
    prefix = tmp_path / "one_block"
    state = run_probe(max_p=10, output_prefix=prefix)

    assert state.complete
    assert state.exponents_completed == 10
    assert state.solutions == 1
    with prefix.with_name(prefix.name + "_rows.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    with prefix.with_name(prefix.name + "_solutions.csv").open(newline="") as handle:
        solutions = list(csv.DictReader(handle))
    assert len(rows) == 10
    assert [(row["p"], row["h"], row["quotient"]) for row in solutions] == [("1", "1", "1")]

    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text())
    assert checkpoint["complete"] is True
    status = prefix.with_name(prefix.name + "_status.md").read_text()
    assert "uniform theorem" in status
    assert "independently proved analytic" in status
