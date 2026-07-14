# Research Priorities

Active research queue for Collatz and generalized Collatz exploration. This
document is separate from `TODO.md`, which tracks repository modernization,
workspace cleanup, documentation, and code structure.

Canonical IA strategy:
`docs/research/integer-admissibility/integer-admissibility-directions.md`.

Use this list for mathematical experiment sequencing. When a thread produces
stable formulas, helper code, or regression examples, port those artifacts back
into package modules, tests, or focused research notes.

## Current ABC / IAP Order (2026-07-04)

The active proof-facing decomposition is now the **ABC program** in
`docs/research/integer-admissibility/abc/abc-program-directions.md`, with current
result summaries in:

- `docs/research/integer-admissibility/abc/layer0/abc-layer0-results.md`
- `docs/research/integer-admissibility/abc/layer1/abc-layer1-results.md`
- `docs/research/integer-admissibility/abc/layer2/abc-layer2-results.md`

Current picture:

```text
Layer 0 is effectively closed as an imported result.
Layer 1 / 1.5 supplies the parent-ray / determinant / survivor-band handoff.
Layer 2 supplies the parent-anchor clearance / Green-response handoff.
Working hypothesis: Layer 2 closes all theorem-scope channels before any
terminal hard-band / Lemma F regime is actually reached.
```

That hypothesis is now the main organizing principle for the queue below.
Lemma F remains valuable theory, but is currently treated as a **conditional
backstop** rather than the presumptive active bottleneck.

### Active Queue

1. **Layer 2 theorem upgrade**
   Promote the current clearance identities into an actual positive-defect /
   wide-window exclusion theorem.  Main task: prove that the closure
   contribution exceeds `Ψ_0`, equivalently `Ψ_Δ < 0`, in theorem-scope rows.

2. **Layer 2 theorem-facing data push**
   Extend the current panels to a deliberate family of parent rays and defect
   offsets.  Record `Ψ_0`, `C_Δ`, `G_prof`, `μ_Δσ_Δ`, `T_drift`, repointed
   phase data, two-arc sign scalars, and the good-sign regime.  The point is
   to identify which term actually drives closure and what uniform theorem
   statement the data supports.

3. **Residual reachability test**
   Treat hard-band / terminal-boundary survival as a falsifiable question.
   Use funnel-style and direct Layer 2 diagnostics to test whether any
   theorem-scope candidates survive Layer 2 long enough to enter a genuine
   Lemma F regime at all.

4. **Parallel AB-relative near-equality / RLL entrance audit**
   On selected convergent and theorem-scope rows, classify exact zero-floor-loss
   and smallest-$\Delta_m$ words by return rank, primitivity, terminal-full
   status, orbit order, and optimized Green margin.  The goal is to test the
   entrance-theorem shape

   ```math
   \text{anomalously small AB-relative response}
   \Longrightarrow
   \text{return or affine-monodromy rigidity}.
   ```

   Keep this parallel and diagnostic: do not displace the Layer 2 theorem
   upgrade, and do not reuse raw Hamming distance or defect count as the main
   classifier.

5. **Layer 1.5 terminal-language closure**
   Push the AB/Sturmian local-state and terminal-factor interface far enough to
   describe the residual post-Layer-2 state space cleanly.  This is still
   useful, but now mainly to prove that the terminal regime is sharply
   constrained or unreachable.

6. **D3/L5B theorem-lift audit**
   Finish scope cleanup for the local no-shield lemma: theorem-scope suffix
   length, endpoint ties, singleton leakage, and finite-front handling.
   This remains a good lower-risk theorem branch.

7. **Large-defect complement and L1B routing**
   Keep this as a genuine open branch, but evaluate it against the sharper ABC
   layer picture rather than the older undifferentiated IAP framing.

8. **Lemma F**
   Demoted to contingent residual theory.  Resume only if probes produce real
   post-Layer-2 terminal-boundary survivors or if Layer 1.5 classification
   makes a short unreachability argument impossible.

### Current Working Interpretation

- The main open front is no longer “close Lemma F first.”
- The main open front is “show Layer 2 closes the active channel before the
  terminal carry theory ever becomes dynamically relevant.”
- In parallel, the $\rho$ program can test a distinct entrance theorem:
  substantial AB-relative Green response gives floor loss, while anomalously
  small response forces a rigid family that RLL or integer admissibility can
  close.  This is conjectural and currently a classification experiment.
- The best residual theorem shape is:

  ```text
  if a theorem-scope candidate survives Layer 2,
  then it must enter a sharply constrained residual class;
  ideally that residual class is empty or incompatible with theorem-scope rows.
  ```

### Active TNH-Gen / External Review Prompts

When using `tnh-gen` or similar review pushes, prefer prompts matched to the
current queue:

1. **Layer 2 theorem upgrade:** ask for clean sufficient criteria forcing
   `Ψ_Δ < 0`, especially from the repointed and two-arc forms.
2. **Residual reachability audit:** ask whether a post-Layer-2 terminal regime
   is even logically reachable, and what the weakest bridge statement would be.
3. **D3/L5B theorem-lift audit:** ask for missing hypotheses, indexing risks,
   and shortest clean theorem statements.
4. **Large-defect complement review:** ask for routes from the defect normal
   form and discrepancy recurrence to an exclusion or Barina high-band bridge.

---

Earlier ranking decisions, completed probe tracks, and parked threads are
preserved in
[historical_research_outline.md](historical_research_outline.md).
