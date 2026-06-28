from tools.lemma_f_symbolic_automaton import build_symbolic_automaton
from tools.probe_floor_phase_selector import compute_row


def test_build_symbolic_automaton_produces_summary_and_nodes() -> None:
    records = [compute_row(5, 3), compute_row(8, 5), compute_row(27, 17), compute_row(46, 29)]

    data = build_symbolic_automaton(
        records=records,
        state_bits=12,
        certificate_bound=12,
        branches={"zero", "top"},
        terminal_radius="auto-active-plus-12",
        terminal_language="beatty-observed-factors",
    )

    assert data["nodes"]
    assert data["edges"]
    assert data["summary"]
    summary = data["summary"][0]
    assert summary["terminal_language_mode"] == "beatty-observed-factors"
    assert int(summary["symbolic_rule_edges"]) > 0
    assert "certificate_pass_symbolic" in summary
