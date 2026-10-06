"""Tests for diagonal binary-E extremizer probe."""

from pathlib import Path

from tools.probe_diagonal_binary_e_extremizers import run_probe


def test_diagonal_binary_e_probe_streams_rows(tmp_path: Path) -> None:
    csv_path = tmp_path / "diagonal.csv"
    md_path = tmp_path / "diagonal.md"

    class Args:
        min_k = 4
        max_k = 6
        top_per_k = 3
        report_top = 5
        heartbeat_seconds = 1000.0
        output_csv = csv_path
        output_md = md_path

    run_probe(Args(), None)

    csv_text = csv_path.read_text()
    md_text = md_path.read_text()
    assert "support_polynomial" in csv_text
    assert "k_sigma_G" in csv_text
    assert "normalized_mean_displacement" in csv_text
    assert "binary_E" in csv_text
    assert "Best By `k`" in md_text
