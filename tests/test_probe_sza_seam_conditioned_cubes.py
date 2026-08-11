import csv
import io

from tools.probe_sza_legal_spectrum import run_probe as run_spectrum_probe
from tools.probe_sza_seam_conditioned_cubes import cube_vertices, stratum_metrics


def test_cube_vertices_and_partition_identity_on_small_row(tmp_path) -> None:
    prefix = tmp_path / "source"
    run_spectrum_probe(
        rows=((7, 4),),
        output_prefix=prefix,
        heartbeat_seconds=60,
        checkpoint_every=2,
        session_name="source",
        log_path=tmp_path / "source.log",
        command="source",
        out=io.StringIO(),
    )
    with prefix.with_name("source_bridges.csv").open(newline="") as handle:
        records = list(csv.DictReader(handle))
    height_zero = [record for record in records if record["height"] == "0"]
    vertices = cube_vertices(height_zero[0], denominator=47)
    assert len(vertices) == 1 << int(height_zero[0]["upward_toggle_dimension"])
    metrics = stratum_metrics(height_zero, frequency=1, denominator=47)
    assert float(metrics["partition_error"]) < 1e-12
    assert int(metrics["distinct_vertices"]) <= int(metrics["cube_vertices_with_multiplicity"])
