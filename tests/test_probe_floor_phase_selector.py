import csv
import json

from collatz.cycles import cycle_denominator, rho_vector, uniform_ab_parity_vector
from tools.probe_floor_phase_selector import (
    ab_support_positions,
    analyze_beatty_defect_path,
    build_branch_repel_core,
    build_survival_graph_edge_rows,
    build_survival_graph_node_rows,
    build_terminal_carry_path_rows,
    build_terminal_carry_state_row,
    build_terminal_carry_summary_row,
    FIELDS,
    REPORT_FIELDS,
    bounded_float_ratio,
    build_report_row,
    classify_floor_status,
    compute_row,
    compute_terminal_carry_core,
    defect_hensel_certificate,
    hensel_certificate,
    minimum_rho_with_index,
    select_terminal_carry_rows,
    write_terminal_carry_report,
    write_boundary_branch_repulsion_automaton_report,
    write_boundary_branch_cycle_audit_report,
    write_zero_branch_quotient_defect_report,
    write_boundary_lock_falsification_report,
    write_beatty_defect_path_report,
    write_boundary_survival_graph_report,
)


def test_floor_phase_record_includes_requested_gate_fields() -> None:
    record = compute_row(89, 56)

    assert record.n == 89
    assert record.u == 56
    assert record.epsilon > 0
    assert record.m == record.ell
    assert record.h == record.m_A_floor
    assert record.T == record.t
    assert isinstance(record.Phi, float)
    assert isinstance(record.mu_LD, float)
    assert isinstance(record.mu_crude, float)
    assert isinstance(record.log2_LD_over_M, float)
    assert record.hensel_slack == record.m - record.hensel_v2


def test_minimum_rho_with_index_matches_rho_vector() -> None:
    word = uniform_ab_parity_vector(89, 56)
    rhos = rho_vector(word)

    assert minimum_rho_with_index(word, denominator=cycle_denominator(word)) == (
        min(rhos),
        rhos.index(min(rhos)),
    )


def test_floor_phase_known_front_violation_is_actual_violation() -> None:
    record = compute_row(35, 22)

    assert record.t_geq_L == 0
    assert record.F_positive == 0
    assert record.floor_status == "actual violation"
    assert record.hensel_candidate_exists == 1
    assert record.hensel_candidate_e == 1
    assert record.hensel_v2 < record.m


def test_floor_phase_theorem_scope_row_passes_with_hensel_shortfall() -> None:
    record = compute_row(89, 56)

    assert record.t_geq_L == 1
    assert record.F_positive == 1
    assert record.floor_status == ("LD/M failed and Hensel candidate present but valuation short")
    assert record.hensel_candidate_exists == 1
    assert record.hensel_candidate_e == 1
    assert record.hensel_v2 < record.m


def test_hensel_certificate_marks_candidate_absent_outside_H() -> None:
    candidate, valuation, slack = hensel_certificate(N=1, u=1, H=1, m=6)

    assert candidate == 1
    assert valuation == 2
    assert slack == 4

    candidate, valuation, slack = hensel_certificate(N=1, u=1, H=0, m=6)

    assert candidate == 0
    assert valuation == 0
    assert slack == 6


def test_classify_floor_status_prioritizes_actual_violation() -> None:
    assert (
        classify_floor_status(
            F_positive=0,
            LD_le_M=1,
            r_is_zero=0,
            hensel_candidate_exists=0,
            hensel_v2=0,
            m=6,
        )
        == "actual violation"
    )


def test_bounded_float_ratio_saturates_huge_ratio() -> None:
    assert bounded_float_ratio(3, 2) == 1.5
    assert bounded_float_ratio(1 << 5000, 1) == float("inf")


def test_csv_fields_include_section_11_probe_columns() -> None:
    for field in (
        "n",
        "u",
        "epsilon",
        "p_star",
        "h",
        "L",
        "D_lt_M",
        "LD_le_M",
        "Phi",
        "mu_LD",
        "mu_crude",
        "r_is_zero",
        "log2_LD_over_M",
        "floor_status",
        "hensel_candidate_exists",
        "hensel_candidate_e",
        "hensel_v2",
        "hensel_slack",
    ):
        assert field in FIELDS


def test_csv_fields_include_section_14_defect_hensel_columns() -> None:
    for field in (
        "h0_defect",
        "q_defect",
        "s_h",
        "s_candidate_present",
        "Q_h_parity",
        "R_h",
        "first_lift_fails",
        "first_lift_succeeds",
        "v2_defect",
        "slack_defect",
    ):
        assert field in FIELDS


def test_defect_hensel_certificate_first_lift_fails_gives_v2_equals_h0() -> None:
    # D=3, L=2, m=10, r=3: s_h=1, val=6, v2(6)=1=h0
    cert = defect_hensel_certificate(r=3, D=3, L=2, m=10)
    assert cert.h0_defect == 1
    assert cert.q_defect == 2
    assert cert.s_h == 1
    assert cert.s_candidate_present == 1
    assert cert.Q_h_parity == 1
    assert cert.first_lift_fails == 1
    assert cert.first_lift_succeeds == 0
    assert cert.v2_defect == cert.h0_defect  # core conjecture
    assert cert.slack_defect == 10 - 1


def test_defect_hensel_certificate_first_lift_succeeds() -> None:
    # D=3, L=2, m=10, r=1: s_h=1, val=4, v2(4)=2 > h0=1
    cert = defect_hensel_certificate(r=1, D=3, L=2, m=10)
    assert cert.s_h == 1
    assert cert.s_candidate_present == 1
    assert cert.first_lift_fails == 0
    assert cert.first_lift_succeeds == 1
    assert cert.v2_defect > cert.h0_defect


def test_defect_hensel_certificate_candidate_absent() -> None:
    # D=3, L=3, m=10, r=3: s_h = (-3 * pow(3,-1,4)) % 4 = (-9) % 4 = 3 >= L=3
    cert = defect_hensel_certificate(r=3, D=3, L=3, m=10)
    assert cert.h0_defect == 2
    assert cert.q_defect == 4
    assert cert.s_h == 3
    assert cert.s_candidate_present == 0
    assert cert.Q_h_parity == -1
    assert cert.v2_defect == -1
    assert cert.slack_defect == -1
    assert cert.first_lift_fails == 0
    assert cert.first_lift_succeeds == 0


def test_negative_denominator_row_uses_negative_branch() -> None:
    rec = compute_row(1054, 665)

    assert rec.L <= 0
    assert rec.floor_status == "negative-denominator branch"
    assert rec.s_candidate_present == 0


def test_defect_hensel_certificate_l1_odd_r_first_lift_fails() -> None:
    # L=1, h0=0, q=1, s_h=0 always; r odd => R_h=1=s_h+q=1, first_lift_fails
    cert = defect_hensel_certificate(r=3, D=5, L=1, m=10)
    assert cert.h0_defect == 0
    assert cert.q_defect == 1
    assert cert.s_h == 0
    assert cert.s_candidate_present == 1
    assert cert.first_lift_fails == 1
    assert cert.v2_defect == 0 == cert.h0_defect


def test_defect_hensel_record_fields_on_theorem_scope_row() -> None:
    rec = compute_row(89, 56)
    # Basic structural invariants
    assert rec.q_defect == 1 << rec.h0_defect
    assert rec.q_defect >= rec.L or rec.L == 0
    # Exactly one of the lift outcomes is set when candidate present
    if rec.s_candidate_present:
        assert rec.first_lift_fails + rec.first_lift_succeeds == 1
        assert rec.v2_defect >= 0
        assert rec.slack_defect == rec.m - rec.v2_defect
        # Must not be a floor violation
        assert rec.v2_defect < rec.m
    else:
        assert rec.Q_h_parity == -1
        assert rec.v2_defect == -1
        assert rec.slack_defect == -1


def test_defect_hensel_record_fields_on_violation_row() -> None:
    # (35, 22) is the known front violation: t=0 < L=1 => floor failure
    rec = compute_row(35, 22)
    assert rec.F_positive == 0
    assert rec.s_candidate_present == 1  # L=1, s_h=0 always present
    # Violation means r + 0*D = r is divisible by 2^m (v2_defect >= m)
    assert rec.v2_defect >= rec.m


def test_ab_support_positions_matches_beatty_formula() -> None:
    assert ab_support_positions(89, 56) == tuple((j * 89) // 56 for j in range(57))


def test_analyze_beatty_defect_path_produces_terminal_state() -> None:
    rec = compute_row(89, 56)
    summary = analyze_beatty_defect_path(rec, window=25)

    assert summary["terminal_interval_left"] == -rec.L + 1
    assert summary["terminal_interval_right"] == 0
    assert isinstance(summary["eta_m_unsigned"], int)
    assert isinstance(summary["eta_m_signed"], int)
    assert summary["last_gap"] == rec.m - summary["last_q_below_m"]
    assert len(summary["eta_window"]) <= 26


def test_write_beatty_defect_path_report_creates_markdown(tmp_path) -> None:
    records = [compute_row(89, 56), compute_row(35, 22)]
    prefix = tmp_path / "floor_phase"

    write_beatty_defect_path_report(records, report_prefix=str(prefix), max_n=300, window=20)

    output = tmp_path / "floor_phase_beatty_defect_path_n300.md"
    text = output.read_text()

    assert "# Floor-Phase Beatty Defect Path Report" in text
    assert "(89,56)" in text
    assert "(35,22)" in text


# ---------------------------------------------------------------------------
# Tight-lift report tests
# ---------------------------------------------------------------------------


def test_report_fields_list_has_expected_columns() -> None:
    for col in (
        "n", "u", "epsilon", "p_star", "m", "p_star_over_n", "m_over_n",
        "h", "L", "h0_defect", "q_defect", "s_h", "s_candidate_present",
        "v2_defect", "delta", "slack", "status",
        "K", "modulus_2K", "r_mod_2K", "D_mod_2K", "N_mod_2K", "h_mod_2K",
    ):
        assert col in REPORT_FIELDS, f"missing column: {col}"


def test_build_report_row_delta_and_slack() -> None:
    # (89, 56): s_candidate_present=1, v2_defect=0, h0_defect=0
    rec = compute_row(89, 56)
    assert rec.s_candidate_present == 1
    row = build_report_row(rec)
    # delta = v2_defect - h0_defect
    assert row["delta"] == rec.v2_defect - rec.h0_defect
    # slack = m - v2_defect = slack_defect
    assert row["slack"] == rec.slack_defect
    assert row["slack"] == rec.m - rec.v2_defect


def test_build_report_row_K_computation() -> None:
    rec = compute_row(89, 56)
    row = build_report_row(rec)
    delta = rec.v2_defect - rec.h0_defect
    expected_K = min(rec.m, rec.h0_defect + delta + 4)
    assert row["K"] == expected_K


def test_build_report_row_residue_fields_candidate_present() -> None:
    rec = compute_row(89, 56)
    assert rec.s_candidate_present == 1
    row = build_report_row(rec)
    # All residue fields non-empty
    for field in ("K", "modulus_2K", "r_mod_2K", "D_mod_2K", "N_mod_2K", "h_mod_2K"):
        assert row[field] != "", f"{field} should be populated"
    # modulus_2K = 2^K
    assert int(row["modulus_2K"]) == 1 << row["K"]
    # N_mod = h_mod * D_mod + r_mod  (mod 2^K) — verify self-consistency
    mod = int(row["modulus_2K"])
    N_check = (int(row["h_mod_2K"]) * int(row["D_mod_2K"]) + int(row["r_mod_2K"])) % mod
    assert N_check == int(row["N_mod_2K"])


def test_build_report_row_candidate_absent_has_empty_residue_fields() -> None:
    # (233, 147): s_h=3 >= L=3, so candidate absent
    rec = compute_row(233, 147)
    assert rec.s_candidate_present == 0
    row = build_report_row(rec)
    assert row["delta"] == ""
    assert row["slack"] == ""
    assert row["v2_defect"] == ""
    assert row["K"] == ""
    for field in ("modulus_2K", "r_mod_2K", "D_mod_2K", "N_mod_2K", "h_mod_2K"):
        assert row[field] == "", f"{field} should be empty for absent row"


def test_build_report_row_scalar_fields() -> None:
    rec = compute_row(89, 56)
    row = build_report_row(rec)
    assert row["p_star_over_n"] == rec.p_star / rec.n
    assert row["m_over_n"] == rec.m / rec.n
    assert row["status"] == rec.floor_status


def test_tight_lift_sort_order() -> None:
    # Tight-lift: ascending slack, descending delta, ascending n
    rows = [
        {"n": 100, "slack": 5, "delta": 3},
        {"n": 50,  "slack": 2, "delta": 1},
        {"n": 75,  "slack": 2, "delta": 4},
        {"n": 60,  "slack": 2, "delta": 4},
    ]
    sorted_rows = sorted(rows, key=lambda r: (r["slack"], -r["delta"], r["n"]))
    ns = [r["n"] for r in sorted_rows]
    # slack=2,delta=4 tie: n=60 before n=75; then slack=2,delta=1 n=50; then slack=5 n=100
    assert ns == [60, 75, 50, 100]


def test_high_delta_sort_order() -> None:
    # High-delta: descending delta, ascending slack, ascending n
    rows = [
        {"n": 100, "slack": 5, "delta": 3},
        {"n": 50,  "slack": 2, "delta": 5},
        {"n": 75,  "slack": 4, "delta": 5},
        {"n": 60,  "slack": 2, "delta": 1},
    ]
    sorted_rows = sorted(rows, key=lambda r: (-r["delta"], r["slack"], r["n"]))
    ns = [r["n"] for r in sorted_rows]
    # delta=5 tie: slack=2 n=50 before slack=4 n=75; then delta=3 n=100; then delta=1 n=60
    assert ns == [50, 75, 100, 60]


def test_candidate_absent_sort_order() -> None:
    rows = [{"n": 300}, {"n": 50}, {"n": 150}]
    sorted_rows = sorted(rows, key=lambda r: r["n"])
    assert [r["n"] for r in sorted_rows] == [50, 150, 300]


def test_terminal_carry_core_exposes_requested_state_fields() -> None:
    rec = compute_row(233, 147)
    core = compute_terminal_carry_core(rec, terminal_radius=4)
    summary = build_terminal_carry_summary_row(core)
    state = build_terminal_carry_state_row(core)

    assert summary["n"] == rec.n
    assert summary["u"] == rec.u
    for field in (
        "D_sign",
        "M_bits",
        "signed_window_ok",
        "candidate_present",
        "s_h",
        "v2_lift",
        "delta",
        "slack",
        "eta_m_unsigned",
        "eta_m_signed",
        "eta_in_harmful_unsigned",
        "eta_in_harmful_signed",
        "terminal_interval_left",
        "terminal_interval_right",
        "signed_distance_to_harmful_interval",
        "eta_side",
        "h0",
    ):
        assert field in summary

    for field in (
        "J",
        "q_J",
        "finite_front_flag",
        "kappa_J_unsigned",
        "sigma_J_signed",
        "q_J_plus_1",
        "d0",
        "gap_to_next",
        "a_J",
        "extreme_carry_flag",
        "top_extreme_flag",
        "zero_extreme_flag",
        "last_R_q_values",
        "last_R_gaps",
        "terminal_gap_word",
        "i0",
        "q_i0",
        "B_i0",
        "kappa_i0",
        "beta_i0",
        "B_J",
        "kappa_J",
        "beta_J",
        "eta_recovered_from_kappa",
        "eta_recovery_ok",
        "transition_all_ok",
        "beta_transition_all_ok",
        "kappa_transition_all_ok",
        "final_kappa_matches_eta",
        "terminal_signature_R",
        "carry_signature_low_b",
        "carry_signature_terminal_b",
    ):
        assert field in state

    assert core["transition_all_ok"] == 1
    assert core["beta_transition_all_ok"] == 1
    assert core["kappa_transition_all_ok"] == 1
    assert core["eta_recovery_ok"] == 1
    assert core["final_kappa_matches_eta"] == 1
    assert core["finite_front_flag"] == 0
    assert core["extreme_carry_flag"] == 0
    assert core["top_extreme_flag"] == 0
    assert core["zero_extreme_flag"] == 0

    low_b = json.loads(state["carry_signature_low_b"])
    terminal_b = json.loads(state["carry_signature_terminal_b"])
    assert sorted(low_b) == ["10", "12", "16", "4", "6", "8"]
    assert sorted(terminal_b) == ["10", "12", "16", "4", "6", "8"]
    assert state["sigma_J_signed"] not in (-1, 0)


def test_terminal_carry_path_rows_cover_terminal_window() -> None:
    rec = compute_row(89, 56)
    core = compute_terminal_carry_core(rec, terminal_radius=4)
    path_rows = build_terminal_carry_path_rows(rec, core, terminal_window=6)

    assert path_rows[0]["sample_kind"] == "terminal_window"
    assert path_rows[-1]["k"] == rec.m
    assert "nearest_q_support" in path_rows[0]
    assert "gap_to_previous_q" in path_rows[0]


def test_terminal_carry_row_selection_prefers_requested_metrics() -> None:
    recs = [compute_row(89, 56), compute_row(233, 147), compute_row(35, 22)]
    summaries = [build_terminal_carry_summary_row(compute_terminal_carry_core(rec, terminal_radius=4)) for rec in recs]

    selection = select_terminal_carry_rows(summaries, top_k=2)

    assert selection
    assert any("small_signed_distance" in reasons for reasons in selection.values())
    assert any("small_slack" in reasons for reasons in selection.values())


def test_terminal_carry_report_writes_csv_suite(tmp_path) -> None:
    records = [compute_row(89, 56), compute_row(35, 22)]
    prefix = tmp_path / "floor_phase"

    write_terminal_carry_report(
        records,
        report_prefix=str(prefix),
        max_n=300,
        top_k=2,
        terminal_radius=4,
        terminal_window=6,
    )

    summary_path = tmp_path / "floor_phase_terminal_carry_summary_n300.csv"
    extremes_path = tmp_path / "floor_phase_terminal_carry_extremes_n300.csv"
    states_path = tmp_path / "floor_phase_terminal_carry_states_n300.csv"
    path_samples_path = tmp_path / "floor_phase_terminal_carry_path_samples_n300.csv"

    for path in (summary_path, extremes_path, states_path, path_samples_path):
        assert path.exists()

    with summary_path.open(newline="") as handle:
        summary_reader = csv.DictReader(handle)
        summary_fields = summary_reader.fieldnames or []
        summary_rows = list(summary_reader)

    with states_path.open(newline="") as handle:
        state_reader = csv.DictReader(handle)
        state_fields = state_reader.fieldnames or []
        state_rows = list(state_reader)

    with path_samples_path.open(newline="") as handle:
        path_reader = csv.DictReader(handle)
        path_fields = path_reader.fieldnames or []
        path_rows = list(path_reader)

    for field in (
        "n",
        "u",
        "D_sign",
        "epsilon",
        "p_star",
        "m",
        "M_bits",
        "h",
        "L",
        "h0",
        "finite_front_flag",
        "kappa_J_unsigned",
        "sigma_J_signed",
        "signed_window_ok",
        "candidate_present",
        "s_h",
        "v2_lift",
        "delta",
        "slack",
        "eta_m_unsigned",
        "eta_m_signed",
        "a_J",
        "extreme_carry_flag",
        "top_extreme_flag",
        "zero_extreme_flag",
        "eta_in_harmful_unsigned",
        "eta_in_harmful_signed",
        "terminal_interval_left",
        "terminal_interval_right",
        "signed_distance_to_harmful_interval",
        "eta_side",
    ):
        assert field in summary_fields

    for field in (
        "terminal_signature_R",
        "carry_signature_low_b",
        "carry_signature_terminal_b",
        "transition_all_ok",
        "beta_transition_all_ok",
        "kappa_transition_all_ok",
        "eta_recovery_ok",
        "finite_front_flag",
        "kappa_J_unsigned",
        "sigma_J_signed",
        "a_J",
        "extreme_carry_flag",
        "top_extreme_flag",
        "zero_extreme_flag",
    ):
        assert field in state_fields

    for field in (
        "finite_front_flag",
        "kappa_J_unsigned",
        "sigma_J_signed",
        "a_J",
        "extreme_carry_flag",
        "top_extreme_flag",
        "zero_extreme_flag",
    ):
        assert field in summary_fields

    for field in (
        "sample_kind",
        "k",
        "eta_k_unsigned",
        "eta_k_signed",
        "nearest_q_support",
        "gap_to_previous_q",
        "selection_reasons",
    ):
        assert field in path_fields

    assert len(summary_rows) == 2
    assert len(state_rows) == 2
    assert len(path_rows) > 0
    assert any("selection_reasons" in row for row in path_rows)


def test_boundary_lock_report_writes_csv_suite(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    records = [compute_row(89, 56), compute_row(2593, 1636), compute_row(3647, 2301)]

    write_boundary_lock_falsification_report(
        records,
        max_n=5000,
        positive_d_only=True,
    )

    summary_path = tmp_path / "working_data/floor_phase_boundary_lock_falsification_n5000.csv"
    extremes_path = tmp_path / "working_data/floor_phase_boundary_lock_extremes_n5000.csv"

    assert summary_path.exists()
    assert extremes_path.exists()

    with summary_path.open(newline="") as handle:
        summary_reader = csv.DictReader(handle)
        summary_fields = summary_reader.fieldnames or []
        summary_rows = list(summary_reader)

    with extremes_path.open(newline="") as handle:
        extremes_reader = csv.DictReader(handle)
        extremes_fields = extremes_reader.fieldnames or []
        extremes_rows = list(extremes_reader)

    for field in (
        "n",
        "u",
        "p_star",
        "m",
        "L",
        "D_sign",
        "J",
        "q_J",
        "d0",
        "finite_front_flag",
        "sigma_J",
        "kappa_J_unsigned",
        "a_J",
        "c_J",
        "zero_boundary_flag",
        "top_boundary_flag",
        "zero_suffix_len",
        "zero_suffix_q_span",
        "top_suffix_len",
        "top_suffix_q_span",
        "q_first_nonzero_from_J",
        "q_first_nonmax_from_J",
        "zero_margin",
        "top_margin",
        "candidate_present",
        "s_h",
        "v2_lift",
        "slack",
        "delta",
    ):
        assert field in summary_fields

    assert len(summary_rows) == 3
    assert len(extremes_rows) > 0
    assert any("selection_reasons" in row for row in extremes_rows)


def test_survival_graph_rows_expose_compact_state_signatures() -> None:
    rec = compute_row(233, 147)
    core = compute_terminal_carry_core(rec, terminal_radius=4)

    node_rows = build_survival_graph_node_rows(rec, core, state_bits=8)
    edge_rows = build_survival_graph_edge_rows(rec, core, state_bits=8)

    assert node_rows
    assert edge_rows
    for field in (
        "i",
        "q_i",
        "B_i",
        "sigma_i_signed",
        "branch_class",
        "beta_i_mod_2b",
        "kappa_i_mod_2b",
        "g_to_next",
        "state_signature",
        "terminal_gap_word",
        "d0",
    ):
        assert field in node_rows[0]

    for field in (
        "from_i",
        "to_i",
        "g",
        "from_branch_class",
        "to_branch_class",
        "from_signature",
        "to_signature",
    ):
        assert field in edge_rows[0]

    assert len(edge_rows) == len(node_rows) - 1


def test_boundary_survival_graph_report_writes_csv_suite(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    records = [compute_row(89, 56), compute_row(233, 147), compute_row(2593, 1636)]

    write_boundary_survival_graph_report(
        records,
        report_prefix="working_data/floor_phase_option_a",
        max_n=5000,
        terminal_radius=4,
        state_bits=8,
    )

    nodes_path = tmp_path / "working_data/floor_phase_option_a_survival_graph_nodes_n5000.csv"
    edges_path = tmp_path / "working_data/floor_phase_option_a_survival_graph_edges_n5000.csv"
    summary_path = tmp_path / "working_data/floor_phase_option_a_survival_graph_summary_n5000.csv"

    for path in (nodes_path, edges_path, summary_path):
        assert path.exists()

    with nodes_path.open(newline="") as handle:
        node_reader = csv.DictReader(handle)
        node_fields = node_reader.fieldnames or []
        node_rows = list(node_reader)

    with edges_path.open(newline="") as handle:
        edge_reader = csv.DictReader(handle)
        edge_fields = edge_reader.fieldnames or []
        edge_rows = list(edge_reader)

    with summary_path.open(newline="") as handle:
        summary_reader = csv.DictReader(handle)
        summary_rows = list(summary_reader)

    for field in (
        "n",
        "u",
        "i",
        "B_i",
        "sigma_i_signed",
        "branch_class",
        "beta_i_mod_2b",
        "kappa_i_mod_2b",
        "state_signature",
    ):
        assert field in node_fields

    for field in (
        "from_i",
        "to_i",
        "g",
        "from_signature",
        "to_signature",
    ):
        assert field in edge_fields

    assert summary_rows
    assert int(summary_rows[0]["rows"]) == 3
    assert int(summary_rows[0]["unique_node_signatures"]) > 0
    assert node_rows
    assert edge_rows


def test_branch_repel_core_exposes_required_mismatch_fields() -> None:
    rec = compute_row(233, 147)
    analysis = build_branch_repel_core(rec, state_bits=8, terminal_radius=4)
    node_rows = analysis["node_rows"]
    edge_rows = analysis["edge_rows"]

    assert node_rows
    assert edge_rows
    for field in (
        "row_id",
        "branch_type",
        "Z_i_unsigned",
        "T_i_unsigned",
        "branch_i_unsigned",
        "Delta_i_unsigned",
        "Delta_i_mod_b",
        "mismatch_depth_full",
        "mismatch_depth_clipped",
        "bad_cylinder_flag",
        "bad_cylinder_full_flag",
        "sigma_J",
        "zero_boundary_flag",
        "top_boundary_flag",
        "finite_front_flag",
    ):
        assert field in node_rows[0]

    for field in (
        "sig_full_b_from",
        "sig_full_b_to",
        "sig_delta_b_from",
        "sig_min_b_from",
        "bad_from",
        "bad_to",
        "separates_here",
        "extends_bad",
    ):
        assert field in edge_rows[0]


def test_boundary_branch_repulsion_automaton_report_writes_csv_suite(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    records = [compute_row(89, 56), compute_row(233, 147), compute_row(2593, 1636)]

    write_boundary_branch_repulsion_automaton_report(
        records,
        max_n=5000,
        state_bits=8,
        terminal_radius="auto-active-plus-12",
    )

    nodes_path = tmp_path / "working_data/floor_phase_boundary_branch_repel_nodes_n5000_b8.csv"
    edges_path = tmp_path / "working_data/floor_phase_boundary_branch_repel_edges_n5000_b8.csv"
    summary_path = tmp_path / "working_data/floor_phase_boundary_branch_repel_summary_n5000_b8.csv"
    extremes_path = tmp_path / "working_data/floor_phase_boundary_branch_repel_extremes_n5000_b8.csv"
    trace_path = tmp_path / "working_data/floor_phase_boundary_branch_repel_trace_samples_n5000_b8.csv"

    for path in (nodes_path, edges_path, summary_path, extremes_path, trace_path):
        assert path.exists()

    with nodes_path.open(newline="") as handle:
        node_reader = csv.DictReader(handle)
        node_fields = node_reader.fieldnames or []
        node_rows = list(node_reader)
    with edges_path.open(newline="") as handle:
        edge_reader = csv.DictReader(handle)
        edge_fields = edge_reader.fieldnames or []
        edge_rows = list(edge_reader)
    with summary_path.open(newline="") as handle:
        summary_reader = csv.DictReader(handle)
        summary_rows = list(summary_reader)

    for field in (
        "branch_type",
        "Delta_i_unsigned",
        "mismatch_depth_full",
        "bad_cylinder_flag",
        "bad_cylinder_full_flag",
        "zero_boundary_flag",
        "top_boundary_flag",
    ):
        assert field in node_fields

    for field in (
        "sig_full_b_from",
        "sig_delta_b_from",
        "sig_min_b_from",
        "separates_here",
        "extends_bad",
    ):
        assert field in edge_fields

    assert summary_rows
    assert int(summary_rows[0]["total_positive_D_rows"]) == 3
    assert int(summary_rows[0]["unique_sig_full_b"]) > 0
    assert node_rows
    assert edge_rows


def test_zero_branch_quotient_defect_report_writes_csv_suite(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    records = [
        compute_row(1539, 971),
        compute_row(2593, 1636),
        compute_row(3647, 2301),
        compute_row(4701, 2966),
    ]

    write_zero_branch_quotient_defect_report(
        records,
        state_bits=12,
        extra_bits=[16, 20, 24, 32],
        terminal_radius="auto-active-plus-12",
    )

    nodes_path = tmp_path / "working_data/floor_phase_zero_branch_quotient_defect_nodes_b12.csv"
    pairs_path = tmp_path / "working_data/floor_phase_zero_branch_quotient_defect_pairs_b12.csv"
    summary_path = tmp_path / "working_data/floor_phase_zero_branch_quotient_defect_summary_b12.csv"

    for path in (nodes_path, pairs_path, summary_path):
        assert path.exists()

    with nodes_path.open(newline="") as handle:
        node_reader = csv.DictReader(handle)
        node_fields = node_reader.fieldnames or []
        node_rows = list(node_reader)
    with summary_path.open(newline="") as handle:
        summary_rows = list(csv.DictReader(handle))

    for field in (
        "Delta0_full",
        "Delta0_mod_12",
        "Delta0_mod_16",
        "A_i_mod_12",
        "P_i_mod_12",
        "a_i_mod_12",
        "sig_delta_12",
        "sig_floor_12",
        "sig_prefix_12",
        "bad_cylinder_clipped_flag",
        "bad_cylinder_full_flag",
    ):
        assert field in node_fields

    assert node_rows
    assert summary_rows
    assert int(summary_rows[0]["rows_examined"]) == 4
    assert int(summary_rows[0]["false_clipped_zero_nodes"]) > 0
    assert summary_rows[0]["smallest_signature_with_zero_bad_cycle_candidates"] == "delta_12"


def test_boundary_branch_cycle_audit_report_writes_csv_suite(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    records = [compute_row(5, 3), compute_row(8, 5), compute_row(27, 17), compute_row(46, 29)]

    write_boundary_branch_cycle_audit_report(
        records,
        max_n=100,
        state_bits=12,
        branch_type="zero",
        terminal_radius="auto-active-plus-12",
    )

    audit_path = tmp_path / "working_data/floor_phase_boundary_branch_cycle_audit_n100_b12.csv"
    summary_path = tmp_path / "working_data/floor_phase_boundary_branch_cycle_audit_summary_n100_b12.csv"

    for path in (audit_path, summary_path):
        assert path.exists()

    with audit_path.open(newline="") as handle:
        audit_reader = csv.DictReader(handle)
        audit_fields = audit_reader.fieldnames or []
        audit_rows = list(audit_reader)
    with summary_path.open(newline="") as handle:
        summary_rows = list(csv.DictReader(handle))

    assert summary_rows
    assert int(summary_rows[0]["rows_examined"]) == 4
    assert int(summary_rows[0]["candidate_count"]) >= 0
    if audit_rows:
        for field in (
            "candidate_sig",
            "sig_type",
            "branch_type",
            "occurrence_count",
            "all_edges_bad_full",
            "has_clipped_only_persistence",
            "cycle_is_realisable",
            "reason_if_not",
        ):
            assert field in audit_fields
    else:
        assert int(summary_rows[0]["candidate_count"]) == 0
