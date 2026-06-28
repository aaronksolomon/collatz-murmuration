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
