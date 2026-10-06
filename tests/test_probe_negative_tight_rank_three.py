import csv
import json

import pytest

from tools.probe_negative_tight_rank_three import analyze_exponent, run_probe
from tools.probe_signed_tight_ray import descent_transition, tight_ray_state


def test_analysis_matches_three_direct_negative_transitions() -> None:
    for exponent in range(2, 42, 2):
        state = tight_ray_state(-1, exponent)
        for _ in range(3):
            state = descent_transition(state, -1).target

        record = analyze_exponent(exponent)
        start = tight_ray_state(-1, exponent)
        assert record["third_state_bits"] == state.bit_length()
        assert record["third_vs_start"] == (state > start) - (state < start)
        terminal = state - 1
        expected_exponent = terminal.bit_length() - 1 if terminal > 0 and not terminal & (terminal - 1) else ""
        assert record["terminal_tight_exponent"] == expected_exponent


def test_known_low_exponents_and_input_validation() -> None:
    assert analyze_exponent(2)["status"] == "second_quotient_tight"
    assert analyze_exponent(4)["status"] == "second_quotient_tight"
    assert analyze_exponent(6)["unique_tight_branch"] == 1
    with pytest.raises(ValueError):
        analyze_exponent(5)
    with pytest.raises(ValueError):
        analyze_exponent(6, power_three=3**4)


def test_probe_streams_rows_and_refuses_overwrite(tmp_path) -> None:
    prefix = tmp_path / "negative_tight_rank3"
    state = run_probe(
        min_exponent=2,
        max_exponent=12,
        heartbeat_seconds=0.001,
        checkpoint_exponents=1,
        output_prefix=prefix,
    )
    assert state.complete
    assert state.exponents_completed == 6
    assert state.exact_rank_three_returns == 0

    with prefix.with_suffix(".csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert [int(row["exponent"]) for row in rows] == [2, 4, 6, 8, 10, 12]

    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text())
    assert checkpoint["complete"]
    summary = prefix.with_name(prefix.name + "_summary.md").read_text()
    assert "SDP-R13.5" in summary

    with pytest.raises(FileExistsError):
        run_probe(
            min_exponent=2,
            max_exponent=4,
            heartbeat_seconds=1,
            checkpoint_exponents=1,
            output_prefix=prefix,
        )
