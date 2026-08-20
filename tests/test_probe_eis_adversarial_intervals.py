from __future__ import annotations

import io
import itertools
from collections import Counter
from pathlib import Path

from tools.probe_eis_adversarial_intervals import (
    RowSpec,
    analyze_pair,
    bridge_state,
    output_paths,
    root_legal_bridge,
    row_context,
    row_panel,
    run_probe,
)
from tools.probe_ia11_endpoint_audit import flat_endpoint, ideal_from_bridge


def _weak_compositions(total: int, parts: int):
    for cuts in itertools.combinations(range(total + parts - 1), parts - 1):
        previous = -1
        values = []
        for cut in (*cuts, total + parts - 1):
            values.append(cut - previous - 1)
            previous = cut
        yield tuple(values)


def test_maximum_root_sampler_has_constant_exact_multiplicity() -> None:
    counts = Counter(root_legal_bridge(gap) for gap in _weak_compositions(2, 3))
    assert counts == Counter({(0, 0, 0, 0): 3, (0, 0, 1, 0): 3})


def test_incremental_endpoint_and_compressed_collision_components() -> None:
    spec = RowSpec("known-collision", 21, 13, 8, 502829)
    context = row_context(spec)
    left_bridge = (0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 0)
    right_bridge = (0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0)
    left = bridge_state(left_bridge, context)
    right = bridge_state(right_bridge, context)
    assert left.endpoint == flat_endpoint(
        ideal_from_bridge(spec.u, spec.z, left_bridge),
        alpha=context.alpha,
        modulus=spec.denominator,
    )
    analysis = analyze_pair(left, right, context, component_cap=128, support_cap=4)
    assert analysis["endpoint_equal"] == 1
    assert analysis["component_count"] == 2
    assert sorted(component["size"] for component in analysis["components"]) == [3, 17]
    assert analysis["minimum_circuit_support"] == 2


def test_tiny_probe_streams_uniform_and_adversarial_outputs(tmp_path: Path) -> None:
    prefix = tmp_path / "eis-adv"
    output = io.StringIO()
    rows = row_panel((7,))
    state = run_probe(
        bands=(7,),
        output_prefix=prefix,
        uniform_per_row=2,
        adversarial_per_row=6,
        stress_at_n=100,
        stress_uniform=1,
        stress_adversarial=1,
        analysis_every=2,
        stress_analysis_every=2,
        restart_every=3,
        random_acceptance=0.1,
        component_cap=16,
        checkpoint_every=1,
        heartbeat_seconds=0.001,
        seed=17,
        session_name="test-eis-adv",
        log_path=tmp_path / "eis-adv.log",
        command="test command",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["rows_completed"] == len(rows)
    assert state["uniform_pairs"] == 2 * len(rows)
    assert state["adversarial_proposals"] == 6 * len(rows)
    assert state["interval_analyses"] >= state["uniform_pairs"]
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    assert "[complete]" in output.getvalue()
