"""Tests for weighted-gluing signature probe."""

from pathlib import Path

from tools.probe_weighted_gluing_signatures import run_probe


def test_weighted_gluing_probe_streams_signature_table(tmp_path: Path) -> None:
    csv_path = tmp_path / "weighted.csv"
    md_path = tmp_path / "weighted.md"

    class Args:
        mode = "exhaustive"
        max_uz = 8
        report_top = 5
        progress_interval = 1
        heartbeat_seconds = 1000.0
        output_csv = csv_path
        output_md = md_path

    run_probe(Args(), None)

    csv_text = csv_path.read_text()
    md_text = md_path.read_text()
    assert "sigma_G" in csv_text
    assert "transport_beta_sum" in csv_text
    assert "transport_beta_sum_over_TZ" in csv_text
    assert "cancellation_order_cap" in csv_text
    assert "theta_active_minus_zero_centroid" in csv_text
    assert "signed_event_displacements" in csv_text
    assert "terminal_full+binary_E" in csv_text
    assert "Smallest Normalized" in md_text
    assert "Scale-Stratified Minimum" in md_text
