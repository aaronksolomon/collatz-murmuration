import csv

from tools.certify_lemma_f import generate_certificate
from tools.probe_floor_phase_selector import compute_row


def test_generate_certificate_produces_expected_summary() -> None:
    records = [compute_row(5, 3), compute_row(8, 5), compute_row(27, 17), compute_row(46, 29)]

    data = generate_certificate(
        records=records,
        max_n=100,
        state_bits=12,
        branches={"zero", "top"},
        terminal_radius="auto-active-plus-12",
        certificate_bound=12,
    )

    assert data["summary"]
    summary = data["summary"][0]
    assert int(summary["total_positive_D_rows"]) == 4
    assert summary["branches_checked"] == "top|zero"
    assert int(summary["nodes_total"]) > 0
    assert int(summary["edges_total"]) > 0
    assert "certificate_pass" in summary


def test_generate_certificate_writes_witness_ready_rows(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    records = [compute_row(1539, 971), compute_row(2593, 1636)]

    data = generate_certificate(
        records=records,
        max_n=5000,
        state_bits=12,
        branches={"zero"},
        terminal_radius="auto-active-plus-12",
        certificate_bound=12,
    )

    assert data["nodes"]
    assert data["edges"]
    assert data["witnesses"]

    path = tmp_path / "witnesses.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(data["witnesses"][0].keys()))
        writer.writeheader()
        writer.writerows(data["witnesses"])

    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert any(row["witness_type"] == "rejected_cycle_candidate" for row in rows)
