# Lemma F Automaton Summary

Date: 2026-06-28  
Status: standalone data summary for the automaton/certificate work behind Lemma F

This note records the current known machine-generated data for the terminal carry automaton work used by Lemma F in the concise proof draft:

- [terminal-boundary-proof-draft.md](USER_HOME/Desktop/Projects/collatz/docs/research/integer-admissibility/floor-phase-work/terminal-boundary-proof-draft.md)

It is intended as a stable reference separate from the append-heavy working log:

- [terminal-carry-rigidity-proof-work.md](USER_HOME/Desktop/Projects/collatz/docs/research/integer-admissibility/floor-phase-work/terminal-carry-rigidity-proof-work.md)

## 1. Envelope

Primary certified envelope:

```text
positive-D rows
min_n = 4
max_n = 10000
state_bits = 12
certificate_bound = 12
terminal radius = auto-active-plus-12
```

Primary theorem-facing terminal language:

```text
beatty-observed-factors
```

## 2. Artifact Map

Core automaton outputs:

```text
working_data/floor_phase_boundary_branch_repel_summary_n5000_b12.csv
working_data/floor_phase_boundary_branch_repel_nodes_n5000_b12.csv
working_data/floor_phase_boundary_branch_repel_edges_n5000_b12.csv
working_data/floor_phase_boundary_branch_repel_extremes_n5000_b12.csv
working_data/floor_phase_boundary_branch_repel_trace_samples_n5000_b12.csv
```

Bad-cycle realizability audit:

```text
working_data/floor_phase_boundary_branch_cycle_audit_n5000_b12.csv
working_data/floor_phase_boundary_branch_cycle_audit_summary_n5000_b12.csv
working_data/floor_phase_boundary_branch_cycle_audit_n10000_b12.csv
working_data/floor_phase_boundary_branch_cycle_audit_summary_n10000_b12.csv
```

Lemma F trace/certificate envelope:

```text
working_data/floor_phase_lemma_f_certificate_nodes_n10000_b12.csv
working_data/floor_phase_lemma_f_certificate_edges_n10000_b12.csv
working_data/floor_phase_lemma_f_certificate_components_n10000_b12.csv
working_data/floor_phase_lemma_f_certificate_summary_n10000_b12.csv
working_data/floor_phase_lemma_f_certificate_witnesses_n10000_b12.csv
```

Theorem-scope audit:

```text
working_data/floor_phase_theorem_scope_audit_n10000.csv
working_data/floor_phase_theorem_scope_audit_summary_n10000.csv
working_data/floor_phase_theorem_scope_audit_failures_n10000.csv
```

Symbolic automaton:

```text
working_data/floor_phase_lemma_f_symbolic_nodes_b12.csv
working_data/floor_phase_lemma_f_symbolic_edges_b12.csv
working_data/floor_phase_lemma_f_symbolic_scc_b12.csv
working_data/floor_phase_lemma_f_symbolic_witnesses_b12.csv
working_data/floor_phase_lemma_f_symbolic_summary_b12.csv
```

Symbolic descent extraction:

```text
working_data/floor_phase_lemma_f_symbolic_proof_nodes_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_edges_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_bad_dag_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_rank_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json
working_data/floor_phase_lemma_f_symbolic_proof_summary_b12.csv
```

## 3. Section 11 Base Automaton Result

From:

```text
working_data/floor_phase_boundary_branch_repel_summary_n5000_b12.csv
```

Summary:

```text
total_positive_D_rows = 14
zero_boundary_flags = 0
top_boundary_flags = 0
finite_front_flags = 0

max_zero_bad_q_span_full = 3
max_top_bad_q_span_full = 4
max_zero_bad_q_span_clipped = 3228
max_top_bad_q_span_clipped = 4

bad_cycle_candidates_full_b = 5
bad_cycle_candidates_delta_b = 5
bad_cycle_candidates_min_b = 3
```

Interpretation:

- The theorem-facing boundary/front flags were already zero on the first `5000/12` automaton envelope.
- The apparent obstruction was quotient-level, not full-span:

```text
max_zero_bad_q_span_full = 3
max_zero_bad_q_span_clipped = 3228
```

## 4. Section 13 Cycle Audit Result

From:

```text
working_data/floor_phase_boundary_branch_cycle_audit_summary_n5000_b12.csv
working_data/floor_phase_boundary_branch_cycle_audit_summary_n10000_b12.csv
```

At `max_n = 5000`:

```text
candidate_count = 10
realisable_candidate_count = 0
nonrealisable_candidate_count = 10
clipped_only_count = 7
cross_row_merge_count = 3
full_bad_break_count = 0
```

At `max_n = 10000`:

```text
candidate_count = 10
realisable_candidate_count = 0
nonrealisable_candidate_count = 10
clipped_only_count = 7
cross_row_merge_count = 3
full_bad_break_count = 0
```

Interpretation:

- The candidate-cycle counts are stable from `5000` to `10000`.
- No quotient candidate survives as a realizable full-bad cycle.

## 5. Lemma F Certificate Result

From:

```text
working_data/floor_phase_lemma_f_certificate_summary_n10000_b12.csv
```

Summary:

```text
total_positive_D_rows = 19
branches_checked = top|zero
state_bits = 12
certificate_bound = 12

bad_full_nodes = 63
bad_full_edges = 28
bad_clipped_nodes = 109
bad_clipped_edges = 52

full_bad_scc_count = 26
full_bad_cycle_count = 0
max_full_bad_q_span_zero = 3
max_full_bad_q_span_top = 4
max_clipped_bad_q_span_zero = 8498
max_clipped_bad_q_span_top = 1659

realisable_bad_cycle_count = 0
clipped_only_cycle_count = 3
cross_row_or_nonmonotone_merge_count = 13

boundary_zero_flags = 0
boundary_top_flags = 0
finite_front_flags = 0
certificate_pass = 1
```

Interpretation:

- The row-trace/certificate envelope passes cleanly at `n <= 10000`.
- Full-bad persistence remains uniformly tiny:

```text
max_full_bad_q_span_zero = 3
max_full_bad_q_span_top = 4
```

## 6. Theorem-Scope Audit Result

From:

```text
working_data/floor_phase_theorem_scope_audit_summary_n10000.csv
```

Summary:

```text
total_rows_examined = 19
rows_passed = 19
rows_failed = 0

small_window_failures = 0
finite_front_flags = 0
finite_front_uncertified = 0
terminal_index_failures = 0
gap_alphabet_failures = 0
identity_failures = 0
lemma_F_not_applied = 0

boundary_zero_flags = 0
boundary_top_flags = 0
max_full_bad_q_span_zero = 3
max_full_bad_q_span_top = 4
certificate_bound = 12
scope_audit_pass = 1
```

Interpretation:

- Every row in the intended theorem scope passed the scope audit on the certified envelope.

## 7. Symbolic Automaton Result

Important note:

- [floor_phase_lemma_f_symbolic_summary_b12.csv](USER_HOME/Desktop/Projects/collatz/working_data/floor_phase_lemma_f_symbolic_summary_b12.csv) currently reflects the latest run, which is the relaxed `all-gap-words` stress mode.
- The theorem-facing result for Lemma F should still cite the `beatty-observed-factors` mode unless explicitly upgraded.

### 7.1 Beatty-observed-factors mode

From the recorded symbolic run result and its corresponding proof-extraction inputs:

```text
terminal_language_mode = beatty-observed-factors
observed_trace_edges = 107
symbolic_rule_edges = 109
realisability_pruned_edges = 2
symbolic_only_nodes = 0
symbolic_only_edges = 2
bad_full_symbolic_cycle_count = 0
max_bad_path_q_span = 4
certificate_pass_symbolic = 1
```

Interpretation:

- The symbolic graph generated from transition rules over the observed AB/Beatty terminal factor language closes.
- This is stronger than the trace certificate because:

```text
symbolic_rule_edges > observed_trace_edges
symbolic_only_edges = 2
```

### 7.2 All-gap-words stress mode

From:

```text
working_data/floor_phase_lemma_f_symbolic_summary_b12.csv
```

Summary:

```text
terminal_language_mode = all-gap-words
observed_trace_edges = 107
symbolic_rule_edges = 107
realisability_pruned_edges = 0
symbolic_only_nodes = 0
symbolic_only_edges = 0
bad_full_symbolic_cycle_count = 0
max_bad_path_q_span = 4
certificate_pass_symbolic = 1
```

Interpretation:

- This run also passes, but only over the observed symbolic node set.
- It does **not** yet synthesize genuinely symbolic-only states outside the observed envelope.
- Therefore this stress run is useful, but it should not be oversold as a full abstract `{1,2}` language theorem.

## 8. Symbolic Proof Extraction Result

From:

```text
working_data/floor_phase_lemma_f_symbolic_proof_summary_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json
working_data/floor_phase_lemma_f_symbolic_proof_rank_b12.csv
```

Summary:

```text
terminal_language_mode = beatty-observed-factors
state_bits = 12
certificate_bound = 12
nodes_total = 11790
edges_total = 109
symbolic_only_nodes = 0
symbolic_only_edges = 2
bad_nodes = 26
bad_edges = 7
bad_scc_count = 0
bad_cycle_count = 0
max_rank = 1
max_bad_path_q_span = 4
all_bad_edges_rank_decrease = 1
certificate_pass = 1
failure_reason = none
```

JSON checks:

```text
all_edges_transition_valid = true
all_bad_edges_rank_decrease = true
bad_scc_count_zero = true
bad_cycle_count_zero = true
max_rank_le_certificate_bound = true
certificate_pass = true
```

Witness/rank highlights:

```text
rank rows = 26
max-rank witness node = top|4|1|1|43|16
example row = 27,17
max_bad_path_q_span = 4
```

Interpretation:

- The bad symbolic subgraph is acyclic in the theorem-facing sense.
- A finite descent rank exists.
- Every full-bad symbolic edge strictly decreases rank.
- This is the cleanest current machine-checkable formulation of Lemma F.

## 9. Compact Lemma F Certificate

Section 15 of the concise proof draft requires a compact certificate and a deterministic verifier, not just summary-table citations. For the present theorem, the required certificate is only the single symbolic-descent run in the certified theorem-facing mode:

```text
terminal_language_mode = beatty-observed-factors
min_n = 4
max_n = 10000
state_bits = 12
certificate_bound = 12
branches = top|zero
terminal_radius = auto-active-plus-12
```

The compact certificate payload is:

```text
working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json
```

Its companion summary/check files are:

```text
working_data/floor_phase_lemma_f_symbolic_proof_summary_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_rank_b12.csv
working_data/floor_phase_theorem_scope_audit_summary_n10000.csv
```

The certificate content needed for citation is:

```text
state_definition = branch_type|s_clip|g_to_next|active_flag|beta_mod_12|Delta_mod_12
nodes_total = 11790
edges_total = 109
symbolic_only_edges = 2
bad_nodes = 26
bad_edges = 7
bad_scc_count = 0
bad_cycle_count = 0
max_rank = 1
max_bad_path_q_span = 4
all_bad_edges_rank_decrease = 1
certificate_pass = 1
```

The JSON check vector is:

```text
all_edges_transition_valid = true
all_bad_edges_rank_decrease = true
bad_scc_count_zero = true
bad_cycle_count_zero = true
max_rank_le_certificate_bound = true
certificate_pass = true
```

The deterministic verifier command for this certificate is:

```bash
uv run python tools/extract_lemma_f_symbolic_proof.py \
  --min-n 4 \
  --max-n 10000 \
  --state-bits 12 \
  --certificate-bound 12 \
  --branch both \
  --terminal-language beatty-observed-factors \
  --terminal-radius auto-active-plus-12
```

Acceptance criterion:

```text
working_data/floor_phase_lemma_f_symbolic_proof_summary_b12.csv
  -> certificate_pass = 1

working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json
  -> every entry in checks is true

working_data/floor_phase_theorem_scope_audit_summary_n10000.csv
  -> scope_audit_pass = 1
```

This is the compact theorem-facing Lemma F certificate that should be cited. The later `all-gap-words` stress run is not part of this compact certificate.

## 10. Current Theorem-Facing Form of Lemma F

The strongest current supported statement is:

**Lemma F — Symbolic Finite-State Descent Form.** In the positive-defect terminal carry automaton over the certified terminal language `beatty-observed-factors`, with state quotient

```text
branch_type | s_clip | g_to_next | active_flag | beta_mod_12 | Delta_mod_12,
```

the full-bad symbolic subgraph admits a rank function strictly decreasing along every full-bad edge. Hence no realizable full-bad path persists beyond q-span `12`; in the extracted certificate the maximal bad q-span is `4`.

## 11. Practical Citation Guidance

For the concise proof draft:

- cite the symbolic proof extraction summary and JSON certificate as the primary Lemma F data source;
- cite the theorem-scope audit summary for theorem-envelope validation;
- cite the branch cycle audit only as historical support that the earlier quotient candidates were non-realizable.

The most theorem-facing files are:

```text
working_data/floor_phase_lemma_f_symbolic_proof_summary_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json
working_data/floor_phase_theorem_scope_audit_summary_n10000.csv
```
