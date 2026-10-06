import pytest

from tools.analyze_ctf_complementary_window_frontier import (
    aggregate_bridge_rows,
    iter_root_outcomes,
    parameter_key,
)


def test_parameter_key_uses_exact_coarea_identity() -> None:
    row = {"n": "27", "u": "17", "height": "7", "rank": "3"}
    key = parameter_key(row)
    assert (key.height, key.top_rank, key.coarea_slack) == (7, 3, 1)


def test_bridge_partition_and_window_outcomes() -> None:
    bridge_rows = [
        {
            "ordinal": "1",
            "n": "13",
            "u": "8",
            "height": "1",
            "rank": "3",
            "roots": "3",
            "eliminated_roots": "2",
            "terminal_crossing_roots": "1",
            "roots_surviving_all_proper_windows": "0",
        }
    ]
    strata, totals = aggregate_bridge_rows(bridge_rows)
    assert totals["roots"] == 3
    assert next(iter(strata)).coarea_slack == 2

    window_rows = [
        {
            "ordinal": "1",
            "n": "13",
            "u": "8",
            "height": "1",
            "rank": "3",
            "root": "0",
            "radius": "1",
            "upper": "4",
            "survivor": "False",
            "disposition": "empty_crt_interval",
        },
        {
            "ordinal": "1",
            "n": "13",
            "u": "8",
            "height": "1",
            "rank": "3",
            "root": "1",
            "radius": "1",
            "upper": "",
            "survivor": "",
            "disposition": "no_proper_forward_upper_bound",
        },
    ]
    outcomes = list(iter_root_outcomes(window_rows))
    assert outcomes[0].eliminated
    assert outcomes[0].empty_crt_interval
    assert not outcomes[0].backward_failure
    assert not outcomes[0].terminal
    assert outcomes[1].terminal
    assert outcomes[1].coarea_slack == 2


def test_window_outcome_distinguishes_backward_failure() -> None:
    rows = [
        {
            "ordinal": "1",
            "n": "13",
            "u": "8",
            "height": "1",
            "rank": "3",
            "root": "0",
            "radius": "1",
            "upper": "",
            "survivor": "False",
            "disposition": "backward_not_supercritical",
        }
    ]
    outcome = next(iter_root_outcomes(rows))
    assert outcome.eliminated
    assert outcome.backward_failure
    assert not outcome.empty_crt_interval
    assert not outcome.terminal


def test_bridge_partition_rejects_inconsistent_counts() -> None:
    rows = [
        {
            "ordinal": "7",
            "n": "13",
            "u": "8",
            "height": "1",
            "rank": "3",
            "roots": "3",
            "eliminated_roots": "1",
            "terminal_crossing_roots": "1",
            "roots_surviving_all_proper_windows": "0",
        }
    ]
    with pytest.raises(ValueError, match="root partition failed"):
        aggregate_bridge_rows(rows)


def test_low_rank_bridge_rows_are_outside_the_window_domain() -> None:
    rows = [
        {
            "ordinal": "1",
            "n": "5",
            "u": "3",
            "height": "1",
            "rank": "1",
            "roots": "1",
            "eliminated_roots": "0",
            "terminal_crossing_roots": "0",
            "roots_surviving_all_proper_windows": "0",
        }
    ]
    strata, totals = aggregate_bridge_rows(rows)
    assert not strata
    assert totals["roots"] == 0
    assert totals["untested_low_rank_bridges"] == 1
