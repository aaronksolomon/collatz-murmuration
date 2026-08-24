from __future__ import annotations

from pathlib import Path

from tools.probe_xrs_ap_hulls import TemporalRow, _cut_channels, _full_channel
from tools.probe_xrs_attainable_defects import mechanical_increments
from tools.probe_xrs_backtrace import affine_runs, output_paths, trace_record


def test_affine_runs_preserve_holes() -> None:
    assert affine_runs(()) == (0, (), None)
    assert affine_runs((7,)) == (0, ((7,),), None)
    assert affine_runs((1, 3, 5, 9)) == (2, ((1, 3, 5), (9,)), 7)


def test_trace_record_reproduces_small_exact_closure() -> None:
    row = TemporalRow(5, 3, 2)
    increments = mechanical_increments(row.u, row.z)
    full = _full_channel(row, {(0, 0, 0, 0), (0, 0, 1, 0)})[1]
    channels, _ = _cut_channels(row, 1, increments, full)
    record = trace_record(row, 1, 0, 4, channels[0])
    assert record["forward_trace"] == ()
    assert record["exact_zero"] == 0


def test_output_paths_are_distinct(tmp_path: Path) -> None:
    paths = output_paths(tmp_path / "trace")
    assert len(set(paths.all_paths())) == len(paths.all_paths())
