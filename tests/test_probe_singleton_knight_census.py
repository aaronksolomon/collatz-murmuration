import csv
import json
import math

from tools.probe_singleton_knight_census import (
    bridge_laurent_residues,
    iter_coprime_ab_rows,
    knight_unit,
    run_census,
    scan_row,
)


def test_general_bridge_laurent_identity_for_mechanical_and_singletons() -> None:
    for n, u in iter_coprime_ab_rows(40):
        z = n - u
        bridges = [tuple(0 for _ in range(u))]
        increments = tuple(((t + 1) * z // u) - (t * z // u) for t in range(u))
        for p in range(1, u):
            if increments[p - 1] == 1:
                bridges.append(tuple(1 if t == p else 0 for t in range(u)))
        for bridge in bridges:
            direct, laurent = bridge_laurent_residues(n, u, bridge)
            assert direct == laurent


def test_knight_unit_satisfies_both_power_identities() -> None:
    for n, u in iter_coprime_ab_rows(30):
        denominator = 2**n - 3**u
        q, k, gamma = knight_unit(n, u, denominator)
        assert q * u - k * n == 1
        assert pow(gamma, u, denominator) == 2
        assert pow(gamma, n, denominator) == 3


def test_row_iterator_matches_direct_predicate() -> None:
    observed = list(iter_coprime_ab_rows(25))
    expected = []
    for n in range(2, 26):
        for u in range(1, n):
            z = n - u
            if z <= u < 2 * z and z > 1 and 2**n > 3**u and math.gcd(n, u) == 1:
                expected.append((n, u))
    assert observed == expected


def test_incremental_scan_matches_direct_powers() -> None:
    for n, u in iter_coprime_ab_rows(25):
        result = scan_row(n, u)
        direct = tuple(
            delta
            for delta in range(1, result.z)
            if (pow(result.gamma, delta + 1, result.denominator) - result.gamma + 1) % result.denominator == 0
        )
        assert result.hit_deltas == direct


def test_small_census_streams_complete_artifacts(tmp_path) -> None:
    prefix = tmp_path / "singleton"
    metadata = run_census(30, prefix, progress_seconds=0.001)
    rows_path = tmp_path / "singleton_rows.csv"
    hits_path = tmp_path / "singleton_hits.jsonl"
    metadata_path = tmp_path / "singleton_metadata.json"
    with rows_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    durable_metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    assert metadata["status"] == "complete"
    assert durable_metadata == metadata
    assert len(rows) == metadata["rows_checked"]
    assert sum(int(row["phases_checked"]) for row in rows) == metadata["phases_checked"]
    assert hits_path.exists()
    assert sum(1 for line in hits_path.read_text(encoding="utf-8").splitlines() if line) == metadata["hits"]
