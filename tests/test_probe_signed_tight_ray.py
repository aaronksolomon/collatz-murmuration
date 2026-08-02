import csv
import json

from tools.probe_signed_tight_ray import (
    descent_transition,
    run_probe,
    tight_exponent,
    tight_ray_state,
    trace_tight_start,
)


def test_known_tight_ray_transitions() -> None:
    assert tight_ray_state(1, 2) == 3
    assert tight_ray_state(-1, 4) == 17
    assert tight_exponent(3, 1) == 2
    assert tight_exponent(17, -1) == 4
    assert tight_exponent(41, -1) is None

    assert descent_transition(1, 1).target == 1
    assert descent_transition(5, -1).target == 5
    assert descent_transition(17, -1).target == 41
    assert descent_transition(41, -1).target == 17


def test_adjacent_exponent_collapse() -> None:
    def iterate(state: int, sign: int, steps: int) -> int:
        for _ in range(steps):
            state = descent_transition(state, sign).target
        return state

    for half_exponent in range(1, 21):
        positive_odd = tight_ray_state(1, 2 * half_exponent - 1)
        positive_even = tight_ray_state(1, 2 * half_exponent)
        assert iterate(positive_odd, 1, 2) == iterate(positive_even, 1, 1)

        negative_even = tight_ray_state(-1, 2 * half_exponent)
        negative_odd = tight_ray_state(-1, 2 * half_exponent + 1)
        assert iterate(negative_even, -1, 2) == iterate(negative_odd, -1, 2)


def test_tight_ray_known_cycles_and_transient_funnels() -> None:
    def no_progress(*_args: object) -> None:
        return None

    common = {"step_limit": 20, "bit_limit": 1_000, "progress_steps": 5, "on_progress": no_progress}

    positive_one = trace_tight_start(sign=1, exponent=1, **common)
    negative_one = trace_tight_start(sign=-1, exponent=1, **common)
    negative_five = trace_tight_start(sign=-1, exponent=2, **common)
    negative_nine = trace_tight_start(sign=-1, exponent=3, **common)
    negative_seventeen = trace_tight_start(sign=-1, exponent=4, **common)

    assert (positive_one["status"], positive_one["cycle_length"]) == ("ray_cycle", 1)
    assert negative_one["status"] == "negative_boundary"
    assert (negative_five["status"], negative_five["cycle_length"]) == ("ray_cycle", 1)
    assert (negative_nine["status"], negative_nine["terminal_exponent"]) == ("ray_return", 2)
    assert (negative_seventeen["status"], negative_seventeen["cycle_length"]) == ("ray_cycle", 2)


def test_probe_streams_results_and_checkpoints(tmp_path) -> None:
    prefix = tmp_path / "tight_ray"
    state = run_probe(
        max_exponent=4,
        step_limit=20,
        bit_limit=1_000,
        progress_steps=2,
        heartbeat_seconds=0.001,
        output_prefix=prefix,
    )

    assert state.starts_completed == 8
    with prefix.with_suffix(".csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 8
    assert {row["sign"] for row in rows} == {"-1", "1"}

    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text())
    assert checkpoint["starts_completed"] == 8
    summary = prefix.with_name(prefix.name + "_summary.md").read_text()
    assert "Signed Tight-Ray Return Probe" in summary
    assert "uniform tight-ray theorem" in summary
