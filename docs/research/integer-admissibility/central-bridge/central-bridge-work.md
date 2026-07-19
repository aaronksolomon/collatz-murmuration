# Central Bridge Work

Date opened: 2026-07-19

Status: active append-only work ledger

## Seed Context

This workspace tries to falsify the central IA-02 architecture as quickly as
possible, beginning with the dependency chain A1/A2 $\rightarrow$ B3.  The
first work set will enumerate exact legal bridges on progressively increasing
small rows once, keep all-legal and exactly integer-admissible populations
separate, and reuse the records to seek:

1. a collision, cancellation, valuation, legality, or orientation failure in
   the proposed A1/A2 boundary reduction;
2. a direct counterexample to B3 / IA-02/C4 repayment packing;
3. primitive-boundary fractions tending toward zero against IA-02/C1;
4. collapsing rooted- or total-loss lower envelopes against IA-02/C2--C3; and
5. collapsing $K(L)(M(L)+\log u)/u$ or reduced-circuit ratios on the exact
   admissible subset against the governing complexity law and IA-02/C6.

Exact witnesses outrank trend evidence.  Failed universal statements are
reported immediately; surviving finite searches are not theorem evidence.
Reciprocal-cut Fourier and mixed-radix lift maps remain later work sets unless
the first census exposes a specific need.

Canonical promotions go to
[`central-bridge-results.md`](./central-bridge-results.md)
or
[`central-bridge-emp-results.md`](./central-bridge-emp-results.md).
Raw rows, checkpoints, logs, plots, and one evolving multi-run summary belong
under `working_data/central_bridge_falsification/`.

## Entry 1: Exact Maximum-Root Census Through $n=22$

**Status: launched detached 2026-07-19.**

The first panel enumerates every maximum-walk root of every gap necklace in
the coprime positive-$D$ IA strip through $n=22$.  It tests the exact A1
support, height, and admissibility implications; quotient/evaluation
equivalence; and the concrete B3 $\ell^1$ packing inequality whenever the
reduced boundary has only primitive nonzero impulses and an integral
repayment quotient.  It also tracks the IA-02/C1 primitive fraction,
IA-02/C2--C3 displayed lower-envelope ratios, and admissible
$K(M+\log u)/u$ ratios.

- session: `ia_cbf_n22_20260719`
- run script: `working_data/central_bridge_falsification/run_cbf_n22_20260719.zsh`
- records: `working_data/central_bridge_falsification/cbf_n22_20260719_records.csv`
- witnesses: `working_data/central_bridge_falsification/cbf_n22_20260719_witnesses.jsonl`
- metadata: `working_data/central_bridge_falsification/cbf_n22_20260719_metadata.json`
- live summary: `working_data/central_bridge_falsification/cbf_n22_20260719_summary.md`
- log: `working_data/central_bridge_falsification/cbf_n22_20260719.log`
- status check: `screen -ls | rg ia_cbf_n22_20260719`

## Entry 2: First Falsification — Universal Loss Bounds Fail

**Status: panel complete; exact counterfamily promoted as CBF-R1.**

The detached run completed in `7.4` seconds with `72,168` nonzero legal roots
across `19` coprime rows.  It found no A1 support/height failure and exact
boundary-evaluation/quotient equivalence throughout, but it contained no
nonzero integer-admissible root.  A1's admissibility implication and B3 were
therefore not tested nonvacuously.

The IA-02/C3 lower envelope was attained by the singleton bridge $L=e_2$ in
the row $(n,u,z)=(21,11,10)$.  Extending its exact pattern gives the family

```math
(n,u,z)=(2u-1,u,u-1),
\qquad
\boldsymbol\gamma_u=(0,0,2,1,\ldots,1),
\qquad
L_u=e_2.
```

For this family $K=3$, $M=1$, rotation loss is zero, and

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}=4\cdot3^{u-3},
\qquad
M_{u,u-1}=2\cdot4^{u-1}-3^{u-1}.
```

Both displayed IA-02/C2 and IA-02/C3 normalized ratios therefore tend to
zero.  [`CBF-R1`](./central-bridge-results.md#cbf-r1--singleton-counterfamily-to-the-universal-loss-bounds)
records the proof; CBF-C1 records the finite certificate.

This does not weaken the sparse-arithmetic/full-cycle dichotomy: singleton
bridges are already excluded and are not integer admissible.  It does remove
the proposed universal loss shortcut.  Any surviving Sequence C theorem must
apply only to a theorem-defined admissible/high-complexity residual family;
otherwise the D/E reciprocal or lift-zero routes move forward in priority.

## Entry 3: Multi-Scale Adversarial Admissibility-Deficit Program

**Status: accepted compute direction 2026-07-19.**

Small exhaustive panels remain the implementation and universal-falsification
layer, but empty admissible populations cannot expose the mechanics of the
residual obstruction.  The next panels therefore use three scales: one final
exhaustive frontier near $n=24$--$25$, exact adversarial sampling on selected
near-critical and control rows around $40\le n\le300$, and parametric sparse
families at theorem scale.

For a reduced boundary polynomial $Q$, define

```math
G_D(Q)
=\gcd\!\left(D,\operatorname{cont}[QW_2]_{X^u=2}\right),
\qquad
\mathfrak d_D(Q)=\frac{D}{G_D(Q)}.
```

RBN-R7 gives $Q$ admissible exactly when $\mathfrak d_D(Q)=1$.  The exact bit
deficit $\log_2\mathfrak d_D(Q)$ provides a nonempty pressure coordinate when
actual admissible hits are absent.  Sampling should minimize this deficit
within sparse/low-$K$, tall, dense-boundary, primitive-poor or quantized-jump,
and WU early/late adversarial classes, while retaining the full prime-free
integer gcd certificate.  Actual hits, exact identity failures, and explicit
counterfamilies outrank small deficits; a small deficit is not approximate
admissibility.

## Entry 4: Deficit Baseline and Strategic Adversarial Panel

**Status: launched detached 2026-07-19.**

Two reproducible panels implement Entry 3.  The first reruns the exact
maximum-root census through $n=22$ with $\mathfrak d_D$, both independent gcd
computations, and their equality recorded on every row.  This supplies the
calibrated small-scale baseline without replacing the original run.  The
second selects the closest positive-$D$ coprime IA row at each
$n\in\{40,60,80,120,160,220,300\}$ and tests deterministic singletons plus
seeded interval, sparse, tall, dense, and quantized-jump legal bridges.  It
deduplicates exact bridges within each row and uses seed `20260719` with 500
requests per stochastic class and row.

Baseline run:

- session: `ia_cbf_deficit_n22_20260719`
- script: `working_data/central_bridge_falsification/run_cbf_deficit_n22_20260719.zsh`
- artifact prefix: `working_data/central_bridge_falsification/cbf_deficit_n22_20260719`
- log: `working_data/central_bridge_falsification/cbf_deficit_n22_20260719.log`
- status check: `screen -ls | rg ia_cbf_deficit_n22_20260719`

Adversarial run:

- session: `ia_cbf_adv_n300_20260719`
- script: `working_data/central_bridge_falsification/run_cbf_adversarial_n300_20260719.zsh`
- artifact prefix: `working_data/central_bridge_falsification/cbf_adversarial_n300_20260719`
- log: `working_data/central_bridge_falsification/cbf_adversarial_n300_20260719.log`
- status check: `screen -ls | rg ia_cbf_adv_n300_20260719`

The primary falsifiers are an exact content/evaluation gcd disagreement, a
boundary-congruence survivor, or a fully integer-admissible bridge.  In their
absence, the panel reports exact deficit minima by scale and morphology; these
rank follow-up families but establish no asymptotic claim.

## Entry 5: Anchor Result and Broad Near-Critical Grid

**Status: anchor panel complete; grid launched detached 2026-07-19.**

The baseline completed with 72,168 roots and the seven-row adversarial panel
with 16,022 unique bridges.  Both had zero gcd-identity failures, zero boundary
survivors, and zero full integer-admissible bridges.  In the adversarial panel,
only 57 records had nontrivial gcd.  They occurred on the selected rows at
$n=40$, $80$, and $300$; every sampled record at $n=60$, $120$, $160$, and
$220$ had gcd one.  Thus raw deficit minima across a few anchor rows mostly
measure denominator-factor accidents, not morphology.

The follow-up grid samples every closest positive-$D$ coprime row for
$40\le n\le300$.  It requests 100 bridges per stochastic class and retains
all deterministic singleton bridges.  Records now include
$\log_2\mathfrak d_D/\log_2D$ for cross-scale ranking while preserving the
exact integers.  This is a denominator-diversity panel, not evidence that the
normalized ratio has asymptotic meaning.

- session: `ia_cbf_adv_grid_40_300_20260719`
- script: `working_data/central_bridge_falsification/run_cbf_adversarial_grid_n40_n300_20260719.zsh`
- artifact prefix: `working_data/central_bridge_falsification/cbf_adversarial_grid_n40_n300_20260719`
- log: `working_data/central_bridge_falsification/cbf_adversarial_grid_n40_n300_20260719.log`
- status check: `screen -ls | rg ia_cbf_adv_grid_40_300_20260719`

## Entry 6: Algebraic Reduction Theory Return And Audit

**Status: audited 2026-07-19; exact claims promoted as CBF-R2--CBF-R7.**

The complete received *Algebraic reduction report* is preserved byte-for-byte
as the dated
[`theory-return snapshot`](./snapshots/central-bridge-algebraic-reduction-theory-return-2026-07-19.txt).
The audit checked it against constrained-$\rho$ R47--R52, RE-R4--RE-R5, and
RBN-R7--RBN-R11.  Its main algebraic chain survived after explicit row-scope,
inverse-legality, congruence, sign, and symbol repairs.

The promoted statements and proofs are in
[`central-bridge-results.md`](./central-bridge-results.md):

- **CBF-R2--CBF-R3:** the unimodular boundary decoder, exact valuations,
  nested legal layers, $M(L)\le K(L)-2$, coarea, Green pairing, and the
  two-order boundary ledger;
- **CBF-R4--CBF-R5:** the positive representative, exact orbit recovery,
  full-support least-period repayment, all-gap packing, and the general
  plateau-rank obstruction; and
- **CBF-R6--CBF-R7:** constant-coefficient repayment energy, sign
  localization, and octave ordering for $M(L)\le2$.

The received low-rank, low-height, sign-changing, and high-rank follow-on
directions remain proposals in the preserved snapshot; this audit did not
promote their ordering into canonical strategy.  Named theorem status is also
indexed in [`theory-result-index.md`](../../theory-result-index.md).

## Entry 7: Adversarial Deficit Grid Complete

**Status: complete 2026-07-19; sampled finding promoted as CBF-E1.**

The broad grid completed in 153.5 seconds with 142,770 unique legal bridges.
The independent Knight-evaluation and repayment-content gcds agreed on every
record.  There were zero boundary-congruence survivors and zero full
integer-admissible bridges.  A nontrivial gcd occurred in 7,492 records
(`5.2476%`) and on 168 of the 261 selected near-critical rows.

The best normalized record was a dense bridge at $(n,u)=(55,34)$ with
$(K,M)=(19,3)$, $G_D=99{,}391$, and
$\log_2\mathfrak d_D/\log_2D=0.6931642521\ldots$.  Best observed normalized
deficits rose across the six successive $n$ bands, from `0.6932` on
$40\le n\le79$ to `0.9484` on $240\le n\le300$.  This is a sampled finite
description, not an asymptotic claim.  The central operational conclusion is
that row/denominator diversity must precede morphology comparisons: the
seven-anchor panel mostly measured factorization accidents, while the grid
gave all six retained morphologies nontrivial gcd engagement without a hit.

The single consolidated report is
[`admissibility_deficit_multi_run_summary.md`](../../../../working_data/central_bridge_falsification/admissibility_deficit_multi_run_summary.md).
Exact raw rows, metadata, logs, run scripts, seed, domains, and the claim
boundary are linked there.  CBF-E1 records the durable empirical finding;
no strategy document is changed by this completion entry.
