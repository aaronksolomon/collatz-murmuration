import csv
import json

from tools.probe_singleton_resultant_front import (
    explicit_front_certificate,
    phase_size_result,
    run_front_scan,
)


def test_explicit_front_certificate() -> None:
    certificate = explicit_front_certificate()
    assert certificate["certified"] is True
    assert certificate["front_margin_bits"] > 0
    assert certificate["derivative_lower"] > 0


def test_phase_result_matches_direct_bound_expressions() -> None:
    for n, u in ((7, 4), (12, 7), (19, 12), (27, 17)):
        z = n - u
        denominator = 2**n - 3**u
        if denominator <= 0:
            continue
        for delta in range(1, z):
            result = phase_size_result(n, u, delta)
            assert result.r_side_excludes == (3 ** (2 * delta + 2 + u) < denominator**2)
            if result.m == 1:
                residual = 5**z - 3 * 2 ** (z - 1)
                assert result.m_side_excludes == (0 < residual < denominator)
            else:
                assert result.m_side_excludes == (25**result.m * 17**z < denominator**2)


def test_front_scan_streams_consistent_counts(tmp_path) -> None:
    source = tmp_path / "source.csv"
    with source.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["n", "u", "z", "denominator"])
        writer.writeheader()
        for n, u in ((7, 4), (12, 7), (19, 11)):
            writer.writerow({"n": n, "u": u, "z": n - u, "denominator": 2**n - 3**u})
    metadata = run_front_scan(source, tmp_path / "front", progress_seconds=0.001)
    rows = list(csv.DictReader((tmp_path / "front_rows.csv").open(encoding="utf-8")))
    survivors = [
        json.loads(line) for line in (tmp_path / "front_survivors.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert metadata["status"] == "complete"
    assert metadata["rows_checked"] == 3
    assert metadata["phases_checked"] == sum(int(row["phases_checked"]) for row in rows)
    assert metadata["size_survivors"] == len(survivors)
