"""Tests for the proposed diagonal terminal-full family probe."""

from pathlib import Path

from tools.probe_diagonal_terminal_family import candidate_word, run_probe


def test_candidate_word_matches_known_members() -> None:
    assert candidate_word(2) == (0, 1, 2, 0, 2, 1, 0, 2)
    assert candidate_word(3) == (0, 1, 2, 0, 2, 0, 2, 1, 0, 2, 0, 2)


def test_diagonal_terminal_family_probe_streams_rows(tmp_path: Path) -> None:
    csv_path = tmp_path / "family.csv"
    md_path = tmp_path / "family.md"

    class Args:
        min_ell = 2
        max_ell = 4
        output_csv = csv_path
        output_md = md_path

    run_probe(Args(), None)

    csv_text = csv_path.read_text()
    md_text = md_path.read_text()
    assert "sigma_G" in csv_text
    assert "terminal_full+binary_E" in csv_text
    assert "Family Rows" in md_text
