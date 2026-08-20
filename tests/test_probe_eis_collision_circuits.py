from __future__ import annotations

import csv
import io
from pathlib import Path

from tools.probe_eis_collision_circuits import atlas_rows, output_paths, run_probe


def test_atlas_rows_and_complete_identity_panel() -> None:
    rows = atlas_rows(8)
    assert rows == ((3, 2, 5), (4, 3, 47), (5, 3, 13))


def test_run_probe_generates_direct_flat_dataset_and_identity_checks(tmp_path: Path) -> None:
    prefix = tmp_path / "eis"
    output = io.StringIO()
    metadata = run_probe(
        max_n=8,
        identity_max_n=8,
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        checkpoint_every=1,
        session_name="test-eis",
        log_path=tmp_path / "eis.log",
        command="test command",
        out=output,
    )
    assert metadata["status"] == "complete"
    assert metadata["rows_completed"] == 3
    assert metadata["profiles_generated"] == 14
    assert metadata["identity_failures"] == 0
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    with output_paths(prefix).rows.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert rows
    assert all(row["identity_checked"] == "1" and row["identity_passed"] == "1" for row in rows)
    assert "[complete]" in output.getvalue()
