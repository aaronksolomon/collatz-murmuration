import csv
import json
import random
import time
from fractions import Fraction

import pytest

from tools.probe_dx_cylinder_controls import (
    ControlOutput,
    bridge_from_word,
    choose_prefixes,
    conditional_probability,
    conditioned,
    input_survival,
    prefix_state,
    require_completed_prefix_source,
    sample_completion,
)
from tools.probe_dx_family_lab import Row, word_from_bridge
from tools.probe_dx_prefix_cover import completion_table
from tools.probe_eis_collision_circuits import iter_legal_bridges


def test_conditional_weights_give_uniform_probability_on_all_99_words():
    row = Row(13, 8)
    counts = completion_table(row)
    words = [word_from_bridge(row, bridge) for bridge in iter_legal_bridges(row.u, row.z)]
    assert len(words) == 99
    for prefix in ("", "11", "110", "111"):
        depth, weight = prefix_state(row, prefix, counts)
        selected = [word for word in words if word[:depth] == tuple(map(int, prefix))]
        assert len(selected) == counts[depth][weight]
        assert {conditional_probability(row, prefix, word, counts) for word in selected} == {Fraction(1, len(selected))}


def test_conditioned_sampler_reproducible_legal_and_prefix_preserving():
    row = Row(13, 8)
    counts = completion_table(row)
    for prefix in ("", "11", "110", "111"):
        for seed in range(16):
            word = sample_completion(row, prefix, counts, random.Random(seed))
            assert word == sample_completion(row, prefix, counts, random.Random(seed))
            assert word[: len(prefix)] == tuple(map(int, prefix))
            bridge = bridge_from_word(row, word)
            assert word_from_bridge(row, bridge) == word
    with pytest.raises(ValueError):
        sample_completion(row, "01", counts, random.Random(1))


def test_longest_prefix_then_lexicographic_tie_break(tmp_path):
    path = tmp_path / "prefixes.csv"
    fields = ("n", "u", "prefix", "depth", "candidate_count", "completion_count", "kind")
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for prefix, candidates, completions in (("11", 4, 500), ("111", 1, 300), ("110", 2, 256), ("1110", 1, 255)):
            writer.writerow(
                dict(
                    n=13,
                    u=8,
                    prefix=prefix,
                    depth=len(prefix),
                    candidate_count=candidates,
                    completion_count=completions,
                    kind="survivor",
                )
            )
    selected = choose_prefixes(path, (Row(13, 8),), 256)
    assert selected[Row(13, 8)]["prefix"] == "110"


def test_completed_source_gate_and_old_survival_labels(tmp_path):
    path = tmp_path / "prefixes.csv"
    events = tmp_path / "events.jsonl"
    events.write_text(json.dumps({"kind": "heartbeat"}) + "\n")
    with pytest.raises(ValueError):
        require_completed_prefix_source(path)
    events.write_text(json.dumps({"kind": "complete"}) + "\n")
    require_completed_prefix_source(path)
    assert input_survival({"strengthened_reject": "False"}) is True
    assert input_survival({"old_survive": "False"}) is False
    assert input_survival({"joint_reject": "False", "local_reject": "True"}) is False
    assert input_survival({}) is None


def test_control_stream_preserves_full_sample_and_distinct_counts(tmp_path):
    row = Row(13, 8)
    bridge = tuple(0 for _ in range(row.u + 1))
    output = ControlOutput(tmp_path, {"test": True})
    try:
        for draw in range(2):
            output.evaluate(
                row, bridge, mode="replay", draw=draw, seed=5, max_length=8, source={"strengthened_reject": "False"}
            )
    finally:
        output.close("test_complete")
    accepted = [json.loads(line) for line in (tmp_path / "accepted.jsonl").read_text().splitlines()]
    assert len(accepted) == 2
    assert json.loads(accepted[0]["bridge"]) == list(bridge)
    summary = json.loads((tmp_path / "summary.jsonl").read_text())
    assert summary["distinct"] == 1
    assert summary["counts"]["draws"] == 2
    assert summary["counts"]["old_survivors"] == 2


def test_conditional_stream_rechecks_selected_count_and_preserves_seed(tmp_path):
    row = Row(13, 8)
    counts = completion_table(row)
    source = tmp_path / "source"
    source.mkdir()
    path = source / "prefixes.csv"
    with path.open("w", newline="") as handle:
        fields = ("n", "u", "prefix", "depth", "candidate_count", "completion_count", "kind")
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(
            dict(n=13, u=8, prefix="111", depth=3, candidate_count=1, completion_count=counts[3][3], kind="survivor")
        )
    (source / "events.jsonl").write_text(json.dumps({"kind": "complete"}) + "\n")
    destination = tmp_path / "output"
    output = ControlOutput(destination, {"test": True})
    try:
        assert conditioned(
            path,
            (row,),
            output,
            deadline=time.monotonic() + 30,
            samples=4,
            seed=20260912,
            minimum=1,
            max_length=8,
            max_dp_cells=10000,
        )
    finally:
        output.close("test_complete")
    accepted = [json.loads(line) for line in (destination / "accepted.jsonl").read_text().splitlines()]
    assert len(accepted) == 4
    assert [record["seed"] for record in accepted] == [20260912 + 1300000 + draw for draw in range(4)]
    assert all(record["word"].startswith("111") for record in accepted)
    assert json.loads((destination / "chosen.jsonl").read_text())["source"]["prefix"] == "111"
