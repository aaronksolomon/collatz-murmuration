import csv
import json

from tools.probe_generalized_fiber_divisibility import (
    auto_rows,
    row_work_units,
    stream_records,
)


def test_auto_rows_starts_with_explicit_row_then_advances_near_critical() -> None:
    rows = list(auto_rows(start_row=(8, 5), max_length=10))

    assert rows[0] == (8, 5)
    assert rows[1:] == [(9, 5), (10, 6)]


def test_row_work_units_switches_to_sampled_chunks_above_exact_limit() -> None:
    work = list(
        row_work_units(
            row=(8, 5),
            exact_limit=1,
            chunk_size=3,
            sample_chunks=2,
            seed=17,
        )
    )

    assert [unit.source for unit in work] == [
        "sampled_fixed_row_words",
        "sampled_fixed_row_words",
    ]
    assert [unit.chunk_index for unit in work] == [0, 1]
    assert all(len(unit.words) == 3 for unit in work)
    assert work[0].sample_seed != work[1].sample_seed


def test_stream_records_writes_csv_checkpoint_and_summary(tmp_path) -> None:
    output_prefix = tmp_path / "rho_div_stream"

    stream_records(
        rows=[(8, 5)],
        multipliers=(3,),
        output_prefix=output_prefix,
        exact_limit=1,
        chunk_size=3,
        sample_chunks=2,
        seed=17,
        heartbeat_seconds=0.001,
    )

    csv_paths = list(tmp_path.glob("rho_div_stream_*.csv"))
    checkpoint_paths = list(tmp_path.glob("rho_div_stream_*.checkpoint.json"))
    assert len(csv_paths) == 1
    assert len(checkpoint_paths) == 1

    with csv_paths[0].open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 6
    assert {row["source"] for row in rows} == {"sampled_fixed_row_words"}
    assert {row["multiplier"] for row in rows} == {"3"}

    checkpoint = json.loads(checkpoint_paths[0].read_text())
    assert checkpoint["records_written"] == 6
    assert checkpoint["chunks_done"] == 2
    assert checkpoint["current_row"] == [8, 5]

    summary_path = tmp_path / "rho_div_stream_summary.md"
    assert "records written: `6`" in summary_path.read_text()
