from __future__ import annotations

import csv
import io
import json
import math
from pathlib import Path

import pytest

from tools.probe_eis_critical_types import canonical_rotation, row_parameters
from tools.probe_eis_cyclic_atlas import (
    numerator_from_word,
    output_paths,
    positive_divisors,
    root_record,
    run_probe,
)


def test_divisors_and_root_record_are_exact() -> None:
    assert positive_divisors(1) == (1,)
    assert positive_divisors(72) == (1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 36, 72)
    with pytest.raises(ValueError, match="positive"):
        positive_divisors(0)

    word = "00101101"
    _, determinant, threshold = row_parameters(len(word), word.count("1"))
    record = root_record(word, determinant, threshold)
    assert record["rho"] == numerator_from_word(word)
    assert (record["pre_res"] == record["suf_res"]) == (record["residue"] == 0)


def test_small_atlas_streams_complete_necklace_records(tmp_path: Path) -> None:
    prefix = tmp_path / "atlas"
    output = io.StringIO()
    result = run_probe(
        rows=((8, 5),),
        output_prefix=prefix,
        checkpoint_words=7,
        heartbeat_seconds=0.001,
        session_name="test-atlas",
        command="test command",
        out=output,
        enforce_hypotheses=False,
    )
    paths = output_paths(prefix)
    necklaces = tuple(json.loads(line) for line in paths.necklaces.read_text(encoding="utf-8").splitlines())
    row = next(csv.DictReader(paths.rows.open(encoding="utf-8")))
    divisors = tuple(csv.DictReader(paths.divisors.open(encoding="utf-8")))

    assert result["status"] == "complete"
    assert result["total_pass1_words"] == math.comb(8, 5) == 56
    assert result["total_pass2_words"] == 56
    assert result["total_necklaces"] == 7
    assert len(necklaces) == 7
    assert all(record["necklace"] == canonical_rotation(record["necklace"]) for record in necklaces)
    assert all(len(record["rho"]) == 8 for record in necklaces)
    assert all(len(record["critical"]) == 8 for record in necklaces)
    assert int(row["necklace_count"]) == 7
    assert row["prior_crosscheck"] == "not_requested"
    assert sum(int(record["necklace_divisible_count"]) for record in divisors if int(record["M"]) == 1) == 7
    assert json.loads(paths.checkpoint.read_text(encoding="utf-8"))["status"] == "complete"
    assert all(path.exists() for path in paths.all_paths())
    assert "[progress]" in output.getvalue()
    assert "[complete]" in output.getvalue()


def test_prior_crosscheck_and_overwrite_refusal(tmp_path: Path) -> None:
    prior = tmp_path / "prior.csv"
    prior.write_text(
        "n,u,total_words,observed_type_count,zero_count\n8,5,56,4,0\n",
        encoding="utf-8",
    )
    prefix = tmp_path / "atlas"
    result = run_probe(
        rows=((8, 5),),
        output_prefix=prefix,
        checkpoint_words=10,
        heartbeat_seconds=1.0,
        session_name="test-atlas",
        command="test command",
        prior_rows_path=prior,
        enforce_hypotheses=False,
    )
    assert result["status"] == "complete"
    row = next(csv.DictReader(output_paths(prefix).rows.open(encoding="utf-8")))
    assert row["prior_crosscheck"] == "passed"

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            rows=((8, 5),),
            output_prefix=prefix,
            checkpoint_words=10,
            heartbeat_seconds=1.0,
            session_name="test-atlas",
            command="test command",
            enforce_hypotheses=False,
        )
