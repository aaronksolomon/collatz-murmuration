# Integer Admissibility Directions 04 — Closest-Row Pin–Lift Residual

Date: 2026-07-20

Status: active accepted IA direction; narrow pre-reconciliation epoch, not a
proof claim

Supersedes:
[`ia-directions-03.md`](./ia-directions-03.md)

## 1. Objective And Epoch Change

The objective remains full exclusion of nontrivial positive integer cycles.
IA-03 reduced the coprime branch to canonical boundary repayment and
complexity closure, but its low-height work order and provisional span--pin
target are now superseded.  CBR-R16--CBR-R19 replace that target by an exact
pin--lift circuit and prove that every least-period integer-admissible bridge
with $M(L)\le2$ lies on the single closest positive row.

This is a narrow direction epoch.  It governs the next neutral computation
and the subsequent requested strategy reconciliation.  It does not yet adopt
the fixed-Sturmian local-to-cut proposal, the universal signed-lift proposal,
or a choice between them as a proved or final proof architecture.

Exact theorem statements and hypotheses are in
[`central-bridge-results.md`](../central-bridge/central-bridge-results.md).
Theory provenance and audits are in
[`central-bridge-work.md`, Entries 17--18](../central-bridge/central-bridge-work.md#entry-17-pinlift-theory-return-and-audit);
active computation and reconciliation work continues in
[`central-bridge-work-02.md`](../central-bridge/central-bridge-work-02.md).
No all-bridge contradiction is currently proved.

## 2. Established Low-Height Reduction

Assume a coprime positive-$D$ row in the CBR strip and a hypothetical
least-period integer-admissible nonzero legal bridge with $M(L)\le2$.
The established reduction now gives:

1. coefficientwise positive integral repayment and strict octave ordering
   (CBR-R7);
2. an exact rank-$K$ contracted mixed-radix circuit, span decomposition,
   layer-area identity, and adjacent CRT pins (CBR-R9, CBR-R13--CBR-R14);
3. unique adjacent-pin decompositions
   $y_i=\mu_i+\mathcal N_i^{\mathrm{pin}}t_i$ and the exact budget

   ```math
   \mathfrak G_0(L)+\sum_iW_i^{\mathrm{lift}}t_i=0
   ```

   (CBR-R16);
4. signed defect demands, primitive zero-defect block propagation, and the
   sufficient exclusion

   ```math
   \mathfrak G_0(L)+\mathfrak L_1^{\mathrm{pin}}(L)>0
   ```

   (CBR-R17);
5. pin-perfect equivalence: $d_i^{\mathrm{pin}}=0$ for all $i$ exactly when
   the adjacent CRT minima already form the positive integral contracted
   solution (CBR-R17.4);
6. closest-row localization

   ```math
   0<\varepsilon_{n,u}<1,
   \qquad
   n=\lceil u\log_2 3\rceil
   ```

   (CBR-R18); and
7. for large $u$, isolated zeroes and one-runs of length at most two in the
   mechanical increment word, $m_{\max}=O(\log u)$,
   $K=\Omega(u/\log u)$, and polylogarithmic exact determining windows
   (CBR-R19 together with CBR-R17.6).

CBR-C2 permanently retires the universal independent span--pin rearrangement
inequality.  Restoring actual span orientation does not repair it on all
legal bridges.

## 3. Evidence Boundary

The completed CBR-E2 panels contain 5,874 deterministic sampled positive
low-height rational repayments.  They are structural diagnostics rather than
live cycle candidates: every sampled row lies far below the imported finite
cycle front.  In particular, the 22 negative actual-orientation span--pin
records do not require individual exclusion in a final cycle proof.

Computation may test exact algebraic predicates on this population and expose
which theorem branch survives.  It may not convert sample frequencies into
population laws or choose a proof architecture.

## 4. Live Debts

| ID | Exact debt | Discharge condition |
|---|---|---|
| IA-04/D1 | Signed pin--lift closure | Prove, weaken, or refute the proposed uniform implication $d^{\mathrm{pin}}\ne0\Rightarrow\mathfrak G_0+\mathfrak L_1^{\mathrm{pin}}>0$ on the closest-row admissible domain. |
| IA-04/D2 | Pin-perfect/local-window closure | Exclude the pin-perfect branch, or prove an exact local-cylinder theorem connecting its saturated determining window to a reciprocal cut or a bounded exceptional arithmetic circuit. |
| IA-04/D3 | Architecture reconciliation | Reconcile the signed-lift target with the closest-row fixed-Sturmian local-to-cut proposal, preserving the exact gap between proved CBR-R17 exclusion and the stronger claim that every positive-lift branch is removed. |
| IA-04/D4 | Sign-changing and high-rank closure | For $M(L)\ge3$, convert CBR-R6 positive boundary work or the CBR-R3 two-order ledgers into a uniform contradiction. |
| IA-04/D5 | Noncoprime completion | Extend the canonical reduction across the RBN-R12d cyclotomic cofactor, or exclude the surviving noncoprime population by another exact interface. |

## 5. Immediate Work Order

1. Run one exact derived pin--lift diagnostic on the existing 5,874 CBR-E2
   records.  Compute every defect sequence, maximal zero-defect block,
   primitive block profile, signed block demand, first-lift bound,
   pin-perfect count, and the sign of
   $\mathfrak G_0+\mathfrak L_1^{\mathrm{pin}}$.  Compute radius-$2$ through
   radius-$5$ refined pins only for survivors.  Report closest-row status
   separately.
2. Add the completed diagnostic and the independently prepared baseline to
   one self-contained theory packet.  Ask for an explicit strategy
   reconciliation, not an unqualified adoption of either received proposal.
3. If the reconciliation supplies explicit reciprocal-band constants, run
   the single monotone threshold check against the imported finite front.
4. Keep broad low-height sampling, generic high-$M$ probes, and
   upper-convergent chord searches paused until a theorem supplies an exact
   falsification predicate.

## 6. Required Strategy-Reconciliation Questions

The next theory packet should request:

1. an audit of the proposed implication in IA-04/D1 and the exact survivor
   class if it fails;
2. a proved fixed-language stabilization radius for closest rational rows;
3. an exact saturated-window cylinder carrying entrance residue, endpoint
   residue, translation, and amplitude, with overlap compatibility;
4. a theorem or sharply stated debt connecting that cylinder to an enclosing
   reciprocal-cut pair on generic closest rows;
5. a precise upper-convergent exceptional family and the weakest bounded
   chord/Hensel criterion needed there; and
6. explicit constants for any reciprocal-band threshold intended to fall
   below the imported live-cycle front.

Theory status must remain separated into proved, conditional, conjectural,
and falsified claims.  The phrase that all positive-lift branches have been
removed may be used only if the return proves the required uniform
implication or supplies a different exact exclusion.

## 7. Other IA Branches

IA-04 prioritizes the coprime low-height residual because it currently has
the sharpest exact interface.  It does not demote or discharge the older
sign-changing, high-rank/two-order, or noncoprime debts.  Those branches retain
their proved entrances from CBR-R2--CBR-R8 and RBN-R12d, but no new neutral
computation is authorized until their open closure quantities are stated
exactly.

## 8. Handoff And Update Discipline

Substantial theory pushes and completed compute rounds append to
[`central-bridge-work-02.md`](../central-bridge/central-bridge-work-02.md).
Exact
proved results belong in the central-bridge results file and theory result
index.  This direction file should next change only after the requested
strategy reconciliation is explicitly reviewed and accepted.

- [Central bridge results](../central-bridge/central-bridge-results.md)
- [Central bridge empirical results](../central-bridge/central-bridge-emp-results.md)
- [Theory result index](../../theory-result-index.md)
- [RBN results](../reciprocal-band-norm/reciprocal-band-norm-results.md)
