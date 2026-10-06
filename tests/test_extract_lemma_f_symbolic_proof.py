import json
import subprocess
from pathlib import Path

from tools.extract_lemma_f_symbolic_proof import longest_path_ranks
from tools.lemma_f_symbolic_automaton import build_symbolic_automaton
from tools.probe_floor_phase_selector import compute_row


def test_longest_path_ranks_on_small_dag() -> None:
    graph = {
        "a": {"b", "c"},
        "b": {"d"},
        "c": {"d"},
        "d": set(),
    }
    ranks = longest_path_ranks(graph)
    assert ranks["d"] == 0
    assert ranks["b"] == 1
    assert ranks["c"] == 1
    assert ranks["a"] == 2


def test_symbolic_automaton_has_bad_nodes_for_extraction() -> None:
    records = [compute_row(27, 17), compute_row(46, 29), compute_row(65, 41)]
    data = build_symbolic_automaton(
        records=records,
        state_bits=12,
        certificate_bound=12,
        branches={"zero", "top"},
        terminal_radius="auto-active-plus-12",
        terminal_language="beatty-observed-factors",
    )
    assert any(int(row["bad_full_possible"]) == 1 for row in data["nodes"])


def test_certificate_records_reproducible_scope_and_span(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[1]
    subprocess.run(
        [
            str(root / ".venv/bin/python"),
            str(root / "tools/extract_lemma_f_symbolic_proof.py"),
            "--min-n",
            "27",
            "--max-n",
            "27",
            "--state-bits",
            "12",
            "--certificate-bound",
            "12",
            "--branch",
            "both",
            "--terminal-language",
            "beatty-observed-factors",
            "--terminal-radius",
            "auto-active-plus-12",
            "--output-dir",
            str(tmp_path),
        ],
        cwd=root,
        check=True,
    )

    certificate_path = tmp_path / "floor_phase_lemma_f_symbolic_proof_certificate_b12.json"
    certificate = json.loads(certificate_path.read_text())

    assert certificate["schema_version"] == 2
    assert certificate["scope"] == {
        "branches": ["top", "zero"],
        "input_rows": [{"n": 27, "u": 17}],
        "max_n": 27,
        "min_n": 27,
        "positive_d_only": True,
        "row_source": "load_canonical_convergent_rows",
        "terminal_radius": "auto-active-plus-12",
    }
    assert "max_bad_path_q_span" in certificate
    assert "all_edges_transition_valid" not in certificate["checks"]
    assert certificate["checks"]["all_certificate_edges_valid"] == 1
    assert "rejected_edges" in certificate
    assert certificate["checks"]["max_bad_path_q_span_le_certificate_bound"] == 1
