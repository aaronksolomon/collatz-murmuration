import csv
import json

from tools.probe_adversarial_admissibility_deficit import (
    FIELDS as INPUT_FIELDS,
)
from tools.probe_adversarial_admissibility_deficit import (
    iter_class_bridges,
    score_bridge,
    select_near_critical_row,
)
from tools.probe_cbr_r5_residual import (
    run_analysis,
    score_r5_record,
    source_gap_lengths,
)


def singleton_input_record(n: int = 40) -> dict[str, str]:
    _, u = select_near_critical_row(n)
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
    return {key: str(value) for key, value in record.items()}


def test_source_gap_lengths_partition_cycle() -> None:
    coefficients = (2, 0, -1, 0, 1)
    gaps = source_gap_lengths(coefficients, z=2)

    assert len(gaps) == 3
    assert sum(gaps) == 5
    assert min(gaps) > 0


def test_singleton_is_excluded_by_exact_r5_profile() -> None:
    record = score_r5_record(singleton_input_record())

    assert record["K"] == 3
    assert record["M_height"] == 1
    assert record["r5_profile_excluded"] == 1
    assert int(record["r5_profile_lhs"]) >= int(record["r5_profile_rhs"])
    assert record["r5_envelope_excluded"] == 1


def test_run_analysis_streams_complete_artifacts(tmp_path) -> None:
    input_path = tmp_path / "input.csv"
    input_record = singleton_input_record()
    with input_path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=INPUT_FIELDS)
        writer.writeheader()
        writer.writerow(input_record)

    output_prefix = tmp_path / "r5"
    metadata = run_analysis(
        input_path=input_path,
        output_prefix=output_prefix,
        checkpoint_every=1,
        progress_seconds=60.0,
        session_name="test_r5",
    )

    assert metadata["status"] == "complete exact reclassification"
    assert metadata["records"] == 1
    assert metadata["profile_excluded"] == 1
    assert metadata["failures"] == 0
    durable = json.loads((tmp_path / "r5_metadata.json").read_text(encoding="utf-8"))
    assert durable["status"] == "complete exact reclassification"
    assert (tmp_path / "r5_records.csv").exists()
    assert (tmp_path / "r5_witnesses.jsonl").exists()
    assert (tmp_path / "r5_summary.md").exists()
