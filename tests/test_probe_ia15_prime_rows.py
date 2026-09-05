from __future__ import annotations

import csv
import json
from pathlib import Path

from tools.probe_ia15_prime_rows import closest_coprime_rows, largest_positive_u, run, strong_mr_witness


def test_row_generation_is_exact_and_coprime() -> None:
    for n in range(100, 115):
        edge = largest_positive_u(n)
        assert 3**edge < 2**n <= 3 ** (edge + 1)
        rows = closest_coprime_rows(n, 3)
        assert rows == tuple(sorted(rows, reverse=True))
        assert all(0 < n - u < u and __import__("math").gcd(n, u) == 1 for u in rows)


def test_strong_mr_witness_distinguishes_examples() -> None:
    assert strong_mr_witness(13) is None
    assert strong_mr_witness(15) is not None
    assert strong_mr_witness(561) is not None


def test_run_streams_complete_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "pl0"
    counters = run(100, 104, 2, prefix)
    assert counters.lengths == 5
    assert counters.rows == 10

    with prefix.with_name("pl0-rows.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 10
    assert all(int(row["determinant"]) == 2 ** int(row["n"]) - 3 ** int(row["u"]) for row in rows)

    checkpoint = json.loads(prefix.with_name("pl0-checkpoint.json").read_text())
    assert checkpoint["status"] == "complete"
    assert checkpoint["rows"] == 10
    assert prefix.with_name("pl0-summary.md").exists()
