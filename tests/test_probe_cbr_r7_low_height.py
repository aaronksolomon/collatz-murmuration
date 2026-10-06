import csv
import json
import random

from tools.probe_adversarial_admissibility_deficit import (
    gaps_from_bridge,
    select_near_critical_row,
)
from tools.probe_cbr_r7_low_height import (
    capped_legal_bridge,
    inverse_boundary,
    run_panel,
    score_low_height_bridge,
)


def test_capped_generators_have_legal_requested_height() -> None:
    n, u = select_near_critical_row(40)
    z = n - u
    cases = (
        ("h1_sparse", 1),
        ("h1_dense", 1),
        ("h1_sticky", 1),
        ("h2_dense", 2),
        ("h2_sticky", 2),
        ("h2_reset", 2),
    )
    for index, (kind, height) in enumerate(cases):
        rng = random.Random(100 + index)
        bridges = [capped_legal_bridge(u, z, height=height, kind=kind, rng=rng) for _ in range(30)]
        assert all(max(bridge) <= height for bridge in bridges)
        assert any(max(bridge) == height for bridge in bridges)
        for bridge in bridges:
            gaps = gaps_from_bridge(bridge, z=z)
            assert min(gaps) >= 0
            assert sum(gaps) == z


def test_inverse_boundary_recovers_strict_positivity_as_octave_order() -> None:
    product = (3, 2, 5, 7)
    scaled_u = inverse_boundary(product)

    assert all(scaled_u[index] < scaled_u[index + 1] for index in range(3))
    assert scaled_u[-1] < 2 * scaled_u[0]


def test_scored_low_height_survivors_obey_internal_equivalences() -> None:
    n, u = select_near_critical_row(40)
    z = n - u
    rng = random.Random(20260719)
    records = []
    for sample_index in range(300):
        bridge = capped_legal_bridge(u, z, height=2, kind="h2_dense", rng=rng)
        if max(bridge) != 2:
            continue
        record = score_low_height_bridge(
            ordinal=sample_index + 1,
            attempt=sample_index + 1,
            n=n,
            u=u,
            kind="h2_dense",
            sample_index=sample_index,
            bridge=bridge,
        )
        if record is not None:
            records.append(record)
    assert records
    assert all(record["primitive"] == 1 for record in records)
    assert all(record["M_height"] == 2 for record in records)
    assert all(record["positivity_octave_equivalence_ok"] == 1 for record in records)
    assert all(record["content_gcd_equivalence_ok"] == 1 for record in records)


def test_run_panel_streams_complete_small_artifacts(tmp_path) -> None:
    prefix = tmp_path / "low_height"
    metadata = run_panel(
        min_n=40,
        max_n=40,
        samples_per_class=12,
        seed=20260719,
        output_prefix=prefix,
        checkpoint_every=10,
        progress_seconds=60.0,
        session_name="test_low_height",
    )

    assert metadata["status"] == "complete exact sampled computation"
    assert metadata["attempts"] == 72
    assert metadata["records"] > 0
    assert metadata["failures"] == 0
    durable = json.loads((tmp_path / "low_height_metadata.json").read_text(encoding="utf-8"))
    assert durable["status"] == "complete exact sampled computation"
    with (tmp_path / "low_height_records.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == metadata["records"]
    assert (tmp_path / "low_height_details.jsonl").exists()
    assert (tmp_path / "low_height_witnesses.jsonl").exists()
    assert (tmp_path / "low_height_summary.md").exists()
