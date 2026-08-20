from __future__ import annotations

import io
import itertools
from pathlib import Path

from tools.probe_eis_adversarial_intervals import root_legal_bridge
from tools.probe_eis_hirow_closure import (
    DEFAULT_ROWS,
    build_gap_poset,
    local_context,
    output_paths,
    parse_rows,
    run_probe,
    sample_chain,
)
from tools.probe_ia11_endpoint_audit import flat_endpoint, ideal_from_bridge


def weak_compositions(total: int, parts: int):
    for cuts in itertools.combinations(range(total + parts - 1), parts - 1):
        previous = -1
        values = []
        for cut in (*cuts, total + parts - 1):
            values.append(cut - previous - 1)
            previous = cut
        yield tuple(values)


def test_fixed_pilot_rows_have_the_preregistered_exact_prime_powers() -> None:
    rows = parse_rows(DEFAULT_ROWS)
    assert [(row.n, row.u, row.z, row.prime_power) for row in rows] == [
        (127, 77, 50, 5),
        (127, 74, 53, 7),
        (127, 75, 52, 23),
        (1023, 613, 410, 5),
        (1023, 610, 413, 17),
        (1023, 619, 404, 29),
    ]


def test_compressed_local_endpoint_matches_gap_ideal_evaluation() -> None:
    spec = parse_rows("13:7:5")[0]
    context = local_context(spec)
    bridges = {root_legal_bridge(gap) for gap in weak_compositions(spec.z, spec.u)}
    assert len(bridges) == 132
    for bridge in bridges:
        ideal = ideal_from_bridge(spec.u, spec.z, bridge)
        assert context.endpoint(bridge) == flat_endpoint(
            ideal,
            alpha=context.alpha,
            modulus=spec.prime_power,
        )


def test_random_maximal_chain_retains_an_exact_convexity_witness() -> None:
    spec = parse_rows("13:7:5")[0]
    context = local_context(spec)
    poset = build_gap_poset(context)
    summary, witness = sample_chain(context, poset, seed=0)
    assert summary["gap_count"] == 15
    assert summary["convexity_witness"] is True
    assert witness is not None
    assert witness["verified_endpoints"][0] == 0
    assert witness["verified_endpoints"][1] != 0
    assert witness["verified_endpoints"][2] == 0


def test_tiny_probe_streams_all_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "hirow"
    output = io.StringIO()
    state = run_probe(
        rows=parse_rows("13:7:5"),
        output_prefix=prefix,
        uniform_per_row=100,
        pair_budget=100,
        chains_per_row=2,
        checkpoint_every=10,
        heartbeat_seconds=0.001,
        seed=17,
        session_name="test-hirow",
        log_path=tmp_path / "hirow.log",
        command="test command",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["rows_completed"] == 1
    assert state["uniform_profiles"] == 100
    assert state["chains_completed"] == 2
    assert state["chain_states"] == 30
    assert state["convexity_witnesses"] == 2
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    assert "[complete]" in output.getvalue()


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    prefix = tmp_path / "hirow"
    output_paths(prefix).profiles.touch()
    try:
        run_probe(
            rows=parse_rows("13:7:5"),
            output_prefix=prefix,
            uniform_per_row=1,
            pair_budget=0,
            chains_per_row=0,
            checkpoint_every=1,
            heartbeat_seconds=1,
            seed=1,
            session_name="test-hirow",
            log_path=tmp_path / "hirow.log",
            command="test command",
        )
    except FileExistsError:
        pass
    else:
        raise AssertionError("probe overwrote an existing artifact")
