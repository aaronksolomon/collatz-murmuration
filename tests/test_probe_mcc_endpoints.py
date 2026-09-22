"""Known controls and graph fixtures only; never execute the experimental panel."""

from __future__ import annotations

import csv
import json
import threading
from fractions import Fraction
from pathlib import Path

import pytest

from collatz.mcc import Ideal, Row
from collatz.mcc_endpoints import (
    ModelError,
    child_from_word,
    complete_graph,
    defect_interval,
    endpoint_edges,
    orbit_records,
    trace_trial,
)
from collatz.mcc_theory import cap_ideal, neutral_pair_control
from tools import probe_mcc_endpoints as probe


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()]


def small_parent() -> Ideal:
    return Ideal(Row(8, 5), (0, 0, 1, 1, 2, 0))


def test_carry_five_reconstructs_child_and_exact_fixed_endpoint() -> None:
    parent, child = neutral_pair_control()
    steps = []
    trial = trace_trial(parent, 5, on_step=steps.append)
    assert trial["classification"] == "fixed_match"
    assert trial["matched"] and trial["edge"] and trial["fixed"]
    assert trial["endpoint_multiplier"] == 5 and trial["defect"] == 0
    assert tuple(trial["child"]["L"]) == child.L
    assert trial["child"]["R"] == 5 * parent.row.D
    assert trial["start"] == trial["period_end"]
    assert len(steps) == 29 and trial["prefix"][27:] == "11"
    assert child_from_word(parent, child.word) == child


def test_child_decoder_rejects_wrong_composition_and_noncontained_word() -> None:
    parent, child = neutral_pair_control()
    with pytest.raises(ModelError, match="composition"):
        child_from_word(parent, "11")
    with pytest.raises(ModelError, match="containment"):
        child_from_word(child, parent.word)


def test_capacity_interval_is_exact_and_excludes_zero() -> None:
    parent, _ = neutral_pair_control()
    interval = defect_interval(parent, 5)
    assert interval["lower"] == interval["upper"] == 0
    assert interval["nonzero_intervals"] == []
    assert interval["nonzero_count"] == 0
    with pytest.raises(ValueError):
        defect_interval(parent, 0)


def test_saved_parent_orbit_closes_and_slot_guard_is_exact() -> None:
    parent, _ = neutral_pair_control()
    records, slots = orbit_records(parent)
    assert len(records) == parent.row.n
    for slot in slots:
        record = records[slot["j"]]
        assert record["available"] and record["denominator_condition"]
        state = Fraction(record["state"]["numerator"], record["state"]["denominator"])
        assert state == parent.root + 4 * slot["m"]


def test_affine_disagreement_keeps_exact_witness(monkeypatch: pytest.MonkeyPatch) -> None:
    from collatz import mcc_endpoints

    parent, _ = neutral_pair_control()
    original = mcc_endpoints.rational_step
    calls = 0

    def corrupt(value: Fraction) -> tuple[int, Fraction]:
        nonlocal calls
        bit, after = original(value)
        calls += 1
        return bit, after + 2 if calls == parent.row.n else after

    monkeypatch.setattr(mcc_endpoints, "rational_step", corrupt)
    with pytest.raises(ModelError, match="affine") as error:
        trace_trial(parent, 5)
    assert error.value.witness["m"] == 5
    assert error.value.witness["endpoint"] != error.value.witness["start"]


def test_complete_control_panel_checks_known_failures_and_fixed_return(tmp_path: Path) -> None:
    parent, child = neutral_pair_control()
    panel = (
        probe.ParentSpec("carry5-parent", parent, True),
        probe.ParentSpec("carry5-child", child, True),
        probe.ParentSpec("certified-cap-2", cap_ideal(parent.row, 2), True),
    )
    result = probe.run_probe(tmp_path / "unused", tmp_path / "output", test_panel=panel)
    assert result["status"] == "complete" and result["parents_complete"] == 3
    assert result["trials"] == 37
    rows = read_jsonl(tmp_path / "output/trials.jsonl")
    assert [(r["parent_id"], r["m"]) for r in rows if r["matched"]] == [(0, 5)]
    edges = read_jsonl(tmp_path / "output/edges.jsonl")
    assert edges[0]["target_class"] == "fixed_match"
    assert read_jsonl(tmp_path / "output/cycles.jsonl") == [{"parent_id": 0, "multipliers": [5]}]
    with (tmp_path / "output/trials.csv").open() as handle:
        csv_rows = list(csv.DictReader(handle))
    assert len(csv_rows) == 37
    checkpoint = json.loads((tmp_path / "output/checkpoint.json").read_text())
    assert checkpoint["steps"] == result["steps"] and checkpoint["status"] == "complete"


def test_parent_trial_cap_continues_later_parent(tmp_path: Path) -> None:
    parent, _ = neutral_pair_control()
    panel = (probe.ParentSpec("capped", parent), probe.ParentSpec("small", small_parent()))
    result = probe.run_probe(
        tmp_path / "unused", tmp_path / "output", probe.Config(max_trials_per_parent=1), test_panel=panel
    )
    assert result["status"] == "partial"
    assert result["parents_partial"] == result["parents_complete"] == 1
    incomplete, complete = result["parent_summaries"]
    assert incomplete["untested_interval"] == [2, 14]
    assert incomplete["max_indegree"] is incomplete["cycles"] is incomplete["collision_fibers"] is None
    assert complete["status"] == "complete" and result["trials"] == 2


def test_total_trial_limit_preserves_completed_parent_and_unknown_suffix(tmp_path: Path) -> None:
    panel = (probe.ParentSpec("first", small_parent()), probe.ParentSpec("second", small_parent()))
    result = probe.run_probe(tmp_path / "unused", tmp_path / "output", probe.Config(max_trials=1), test_panel=panel)
    assert result["status"] == "partial" and result["reason"] == "total_trial_limit"
    assert result["trials"] == 1 and result["parents_complete"] == result["parents_partial"] == 1
    assert result["parent_summaries"][1]["untested_interval"] == [1, 1]


def test_step_limit_leaves_current_exact_prefix_and_no_fake_completed_trial(tmp_path: Path) -> None:
    parent, _ = neutral_pair_control()
    result = probe.run_probe(
        tmp_path / "unused",
        tmp_path / "output",
        probe.Config(max_steps=parent.row.n + 2),
        test_panel=(probe.ParentSpec("fixed", parent),),
    )
    assert result["status"] == "partial" and result["reason"] == "step_limit"
    assert result["steps"] == 2 and result["trials"] == 0
    assert result["physical_steps"] == parent.row.n + 2
    assert result["current_trial"]["prefix"] == "11"
    assert result["current_trial"]["end"]["denominator"] % 2 == 1
    assert read_jsonl(tmp_path / "output/trials.jsonl")[0]["event"] == "partial_trial"
    assert len((tmp_path / "output/trials.csv").read_text().splitlines()) == 1


def test_interrupt_after_durable_trial_is_usable(tmp_path: Path) -> None:
    def interrupt(stream: str, record: dict) -> None:
        if stream == "trials" and record["event"] == "trial":
            assert read_jsonl(tmp_path / "output/trials.jsonl")[0]["m"] == record["m"]
            raise KeyboardInterrupt

    parent, _ = neutral_pair_control()
    result = probe.run_probe(
        tmp_path / "unused", tmp_path / "output", test_panel=(probe.ParentSpec("fixed", parent),), callback=interrupt
    )
    assert result["status"] == "partial" and result["trials"] == 1
    assert result["parent_summaries"][0]["untested_interval"] == [2, 14]
    assert json.loads((tmp_path / "output/summary.json").read_text())["reason"] == "interrupted"


@pytest.mark.parametrize("artifact", ["trials.csv", "edges.jsonl", "errors.jsonl", "checkpoint.json.tmp"])
def test_orphan_artifacts_are_never_overwritten(tmp_path: Path, artifact: str) -> None:
    output = tmp_path / "output"
    output.mkdir()
    (output / artifact).write_text("preserve")
    with pytest.raises(FileExistsError):
        probe.run_probe(tmp_path, output, test_panel=())
    assert (output / artifact).read_text() == "preserve"


@pytest.mark.parametrize(
    "config",
    [
        probe.Config(max_trials=20_001),
        probe.Config(max_steps=0),
        probe.Config(seconds=float("nan")),
        probe.Config(max_trials_per_parent=True),
    ],
)
def test_resource_expansion_is_rejected(config: probe.Config) -> None:
    with pytest.raises(ValueError):
        config.validate()


def test_graph_fibers_cycles_and_sink_paths_use_declared_complete_fixture() -> None:
    # Pure graph fixture, deliberately not claimed to be a realized Collatz panel.
    mapping = {1: 2, 2: 1, 3: 2, 4: 5, 6: 6}
    edges = [dict(m=m, target=target) for m, target in mapping.items()]
    trials = {m: dict(classification="first_word_failure" if m == 5 else "matched") for m in range(1, 7)}
    graph = complete_graph(edges, trials)
    assert graph["cycles"] == [[1, 2], [6]]
    assert graph["collisions"] == [dict(target=2, sources=[1, 3], target_class="matched")]
    assert graph["max_indegree"] == 2
    assert next(path for path in graph["paths"] if path["source"] == 4)["terminal_class"] == "first_word_failure"


def test_missing_partial_target_is_unknown_and_complete_target_is_required() -> None:
    parent, _ = neutral_pair_control()
    trial = dict(edge=True, endpoint_multiplier=7, defect=2, child={"R": 1})
    partial = endpoint_edges(parent, {5: trial}, [], complete=False)
    assert partial[0]["target_class"] == "unknown"
    with pytest.raises(ModelError, match="missing an endpoint"):
        endpoint_edges(parent, {5: trial}, [], complete=True)


def test_landing_clock_audits_known_target_even_in_partial_graph() -> None:
    parent, _ = neutral_pair_control()
    trial = dict(edge=True, endpoint_multiplier=7, defect=2, child={"R": 1})
    target = dict(edge=False, first_bad=2, classification="first_word_failure")
    with pytest.raises(ModelError, match="landing clock"):
        endpoint_edges(parent, {5: trial, 7: target}, [dict(m=7, j=3)], complete=False)


def test_preflight_ceiling_preserves_unfinished_parent(tmp_path: Path) -> None:
    result = probe.run_probe(
        tmp_path,
        tmp_path / "output",
        probe.Config(max_steps=1),
        test_panel=(probe.ParentSpec("small", small_parent()),),
    )
    assert result["status"] == "partial" and result["parents_partial"] == 1
    assert result["physical_steps"] == 0
    assert result["parent_summaries"][0]["untested_interval"] == [1, 1]


def test_deferred_cancellation_finishes_trial_commit_and_retains_partial_scope(tmp_path: Path) -> None:
    cancellation = threading.Event()

    def cancel(stream: str, record: dict) -> None:
        if stream == "trials" and record["event"] == "trial":
            cancellation.set()

    parent, _ = neutral_pair_control()
    result = probe.run_probe(
        tmp_path,
        tmp_path / "output",
        test_panel=(probe.ParentSpec("fixed", parent),),
        callback=cancel,
        cancellation=cancellation,
    )
    assert result["status"] == "partial" and result["trials"] == 1
    records = read_jsonl(tmp_path / "output/trials.jsonl")
    assert [row["event"] for row in records] == ["trial", "stop_checkpoint"]
    with (tmp_path / "output/trials.csv").open() as handle:
        assert len(list(csv.DictReader(handle))) == 1
    assert result["parent_summaries"][0]["trials"] == 1
    assert result["parent_summaries"][0]["cycles"] is None


def test_time_ceiling_is_durable_without_tracing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    ticks = iter((0.0, 0.0, 181.0, 181.0))
    monkeypatch.setattr(probe.time, "monotonic", lambda: next(ticks, 181.0))
    result = probe.run_probe(tmp_path, tmp_path / "output", test_panel=(probe.ParentSpec("small", small_parent()),))
    assert result["status"] == "partial" and result["reason"] == "time_limit"
    assert result["parents_unstarted"] == 1 and result["physical_steps"] == 0
