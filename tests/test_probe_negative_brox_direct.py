import csv
import json

from tools.probe_negative_brox_direct import brox_sources, odd_gap_word, run_probe, word_record


def test_known_negative_cycles_give_exact_brox_sources() -> None:
    minus_five = (1, 1, 0)
    minus_seventeen = (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0)

    assert odd_gap_word(minus_five) == (0, 1)
    assert brox_sources((0, 1)) == (1,)
    assert odd_gap_word(minus_seventeen) == (0, 0, 0, 1, 0, 0, 3)
    assert brox_sources((0, 0, 0, 1, 0, 0, 3)) == (139, 695)

    record = word_record(minus_seventeen)
    assert record["denominator_abs"] == 139
    assert record["size_boundary"] == 1
    assert record["full_divisibility"] == 1

    heights = (1, 3)
    distances = (3, 4)
    sources = (139, 695)
    determinant = -139
    for index, (height, distance) in enumerate(zip(heights, distances, strict=True)):
        next_index = (index + 1) % len(sources)
        assert 2 ** (height + distance) * sources[next_index] - 3 ** distances[index - 1] * sources[
            index
        ] == determinant * (2**height - 1)


def test_probe_streams_rows_checkpoint_and_summary(tmp_path) -> None:
    prefix = tmp_path / "brox_direct"
    state = run_probe(
        max_length=5,
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        checkpoint_rows=1,
    )

    assert state.rows_written > 0
    with prefix.with_suffix(".csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == state.rows_written
    assert all(int(row["denominator_abs"]) > 0 for row in rows)

    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text())
    assert checkpoint["rows_written"] == state.rows_written
    summary = prefix.with_name(prefix.name + "_summary.md").read_text()
    assert "Negative Brox Direct-Obstruction Census" in summary
    assert "raw rows" in summary
