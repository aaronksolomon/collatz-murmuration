import csv
import json
import math

from tools.probe_adversarial_admissibility_deficit import (
    CLASSES,
    gaps_from_bridge,
    iter_class_bridges,
    parse_target_range,
    run_panel,
    score_bridge,
    select_near_critical_row,
)


def test_parse_target_range_is_inclusive() -> None:
    assert parse_target_range("40:42") == (40, 41, 42)


def test_select_near_critical_row_is_valid_and_closest() -> None:
    n, u = select_near_critical_row(40)
    z = n - u

    assert n == 40
    assert z <= u < 2 * z
    assert math.gcd(n, u) == 1
    assert (1 << n) - 3**u > 1

    candidates = [
        candidate_u
        for candidate_u in range(1, n)
        if n - candidate_u <= candidate_u < 2 * (n - candidate_u)
        and math.gcd(n, candidate_u) == 1
        and (1 << n) - 3**candidate_u > 1
    ]
    assert n * math.log(2) - u * math.log(3) == min(
        n * math.log(2) - candidate_u * math.log(3) for candidate_u in candidates
    )


def test_every_adversarial_class_generates_legal_nonzero_bridges() -> None:
    n, u = select_near_critical_row(15)
    z = n - u

    for class_index, kind in enumerate(CLASSES):
        generated = list(
            iter_class_bridges(
                u=u,
                z=z,
                kind=kind,
                samples=20,
                seed=900 + class_index,
            )
        )
        assert generated
        for _, bridge in generated:
            gaps = gaps_from_bridge(bridge, z=z)
            assert max(bridge) > 0
            assert len(gaps) == u
            assert sum(gaps) == z
            assert min(gaps) >= 0


def test_score_bridge_has_exact_content_gcd_and_deficit() -> None:
    n, u = select_near_critical_row(15)
    z = n - u
    _, bridge = next(iter_class_bridges(u=u, z=z, kind="singleton", samples=1, seed=1))

    record = score_bridge(
        ordinal=1,
        target_n=n,
        n=n,
        u=u,
        kind="singleton",
        sample_index=0,
        bridge=bridge,
    )
    denominator = (1 << n) - 3**u

    assert record["content_gcd_equivalence_ok"] == 1
    assert record["admissibility_deficit"] == denominator // int(record["repayment_content_gcd_D"])
    assert record["boundary_congruence_survivor"] == int(record["admissibility_deficit"] == 1)
    assert 0 < float(record["deficit_fraction_log2"]) <= 1


def test_run_panel_streams_complete_small_artifacts(tmp_path) -> None:
    prefix = tmp_path / "small_panel"
    metadata = run_panel(
        targets=(15,),
        samples_per_class=8,
        seed=20260719,
        output_prefix=prefix,
        progress_seconds=60.0,
        checkpoint_every=5,
        session_name="test_panel",
    )

    assert metadata["status"] == "complete exact sampled computation"
    assert int(metadata["records"]) > 0
    assert metadata["identity_failures"] == 0

    records_path = tmp_path / "small_panel_records.csv"
    metadata_path = tmp_path / "small_panel_metadata.json"
    witnesses_path = tmp_path / "small_panel_witnesses.jsonl"
    summary_path = tmp_path / "small_panel_summary.md"
    assert records_path.exists()
    assert witnesses_path.exists()
    assert summary_path.exists()
    durable = json.loads(metadata_path.read_text(encoding="utf-8"))
    assert durable["status"] == "complete exact sampled computation"
    with records_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == int(metadata["records"])
    assert all(row["content_gcd_equivalence_ok"] == "1" for row in rows)
