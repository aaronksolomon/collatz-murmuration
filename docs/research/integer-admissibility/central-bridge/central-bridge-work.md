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

**Status: panel complete; exact counterfamily promoted as CBR-R1.**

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
zero.  [`CBR-R1`](./central-bridge-results.md#cbr-r1--singleton-counterfamily-to-the-universal-loss-bounds)
records the proof; CBR-C1 records the finite certificate.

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

**Status: audited 2026-07-19; exact claims promoted as CBR-R2--CBR-R7.**

The complete received *Algebraic reduction report* is preserved byte-for-byte
as the dated
[`theory-return snapshot`](./snapshots/central-bridge-algebraic-reduction-theory-return-2026-07-19.txt).
The audit checked it against constrained-$\rho$ R47--R52, RE-R4--RE-R5, and
RBN-R7--RBN-R11.  Its main algebraic chain survived after explicit row-scope,
inverse-legality, congruence, sign, and symbol repairs.

The promoted statements and proofs are in
[`central-bridge-results.md`](./central-bridge-results.md):

- **CBR-R2--CBR-R3:** the unimodular boundary decoder, exact valuations,
  nested legal layers, $M(L)\le K(L)-2$, coarea, Green pairing, and the
  two-order boundary ledger;
- **CBR-R4--CBR-R5:** the positive representative, exact orbit recovery,
  full-support least-period repayment, all-gap packing, and the general
  plateau-rank obstruction; and
- **CBR-R6--CBR-R7:** constant-coefficient repayment energy, sign
  localization, and octave ordering for $M(L)\le2$.

The received low-rank, low-height, sign-changing, and high-rank follow-on
directions remain proposals in the preserved snapshot; this audit did not
promote their ordering into canonical strategy.  Named theorem status is also
indexed in [`theory-result-index.md`](../../theory-result-index.md).

## Entry 7: Adversarial Deficit Grid Complete

**Status: complete 2026-07-19; sampled finding promoted as CBR-E1.**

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
boundary are linked there.  CBR-E1 records the durable empirical finding;
no strategy document is changed by this completion entry.

## Entry 8: CBR-R2--CBR-R7 Priority Audit And Residual Reclassification

**Status: reviewed and completed 2026-07-19.**

The new theorem package changes the active compute and proof interfaces.
CBR-R2 supplies the exact primitive canonical boundary with support $K$ and
the fixed-row legality decoder; CBR-R3 supplies nested layers,
$M\le K-2$, mechanical-weight distortion, and the two boundary ledgers;
CBR-R4 supplies full-support repayment on a least-period admissible bridge;
and CBR-R5 proves the formerly conjectural all-gap packing nonvacuously.
Thus the IA-02 A1/A2 extraction-normalization work and B3 packing work are no
longer live debts in the coprime IA strip.  CBR-R6 and CBR-R7 expose the new
closure interfaces: concentrated versus diffuse positive boundary work, and
positive octave-ordered repayment when $M\le2$.

The prior 142,770-record adversarial grid was reclassified by the exact
profile form of CBR-R5,

```math
3^{m_{\max}}D
<2^{n+1}\lVert Q_L^\partial\rVert_1,
```

which every least-period admissible record must satisfy.  Exact integer
arithmetic certified 84,828 records as nonadmissible by this inequality and
left 57,942 not excluded by it, with zero reconstruction or certificate
failures.  The coarser $(K,M)$ envelope alone certified 48,699, so actual
source-gap placement supplies substantial additional exclusion.

Every singleton, 25,218 of 25,231 sparse records, and 23,096 of 23,226
interval records were certified; no tall record was.  No record with
$K\le5$ remained.  Among the not-excluded population, 2,623 records had
$M\le2$ (2,429 at height two and 194 at height one), mostly in the dense
generator class.  This finite split supports using low-height survivors to
probe the CBR-R7 octave interface and reserving CBR-R6/two-order boundary
analysis for the tall, quantized, and dense high branch.  It does not assert
that a not-excluded record is admissible or that generator frequencies define
a probability law.

- session: `ia_cbr_r5_residual_20260719`
- script: `working_data/central_bridge/run_cbr_r5_residual_grid_n40_n300_20260719.zsh`
- input: `working_data/central_bridge_falsification/cbf_adversarial_grid_n40_n300_20260719_records.csv`
- output: `working_data/central_bridge/cbr_r5_residual_grid_n40_n300_20260719_records.csv`
- summary: `working_data/central_bridge/cbr_r5_residual_grid_n40_n300_20260719_summary.md`
- metadata: `working_data/central_bridge/cbr_r5_residual_grid_n40_n300_20260719_metadata.json`
- log: `working_data/central_bridge/cbr_r5_residual_grid_n40_n300_20260719.log`
- status check: `screen -ls | rg ia_cbr_r5_residual_20260719`

This review authorizes a compact sequential direction epoch centered on the
full-support repayment residual.  It does not select among the remaining
octave, boundary-work, reciprocal, and lift-zero proof architectures beyond
their now-proved interfaces.

## Entry 9: Unit-Free Row-Uniform Complexity Corollary

**Status: proved and promoted as CBR-R8 on 2026-07-19.**

The RBN-R9 audit separated its row-only Gouillon estimate from the
coefficientwise $3$-adic-unit hypothesis needed by its generic sparse-span
argument.  Combining that row estimate with CBR-R5.4a--CBR-R5.5 instead gives,
for every least-period integer-admissible canonical boundary in the coprime
CBR domain,

```math
\left(\left\lceil\frac uK\right\rceil-1\right)\log3
<
C_G\max\{\log(cu)+3.1,1000\}
+\log\!\left(\frac{4KH_Q}{3}\right),
```

and

```math
\left(\frac uK-1\right)\log3
<
C_G\max\{\log(cu)+3.1,1000\}
+M\log2+\log\!\left(\frac{4(K+1)}3\right).
```

Hence

```math
\begin{aligned}
K(L)(\log H_Q+\log u)&=\Omega(u),\\
K(L)(M(L)+\log u)&=\Omega(u).
\end{aligned}
```

without any coefficientwise unit condition.  CBR-R4 full support is the
replacement mechanism: it makes every source-free repayment arc contribute
its full $3$-power lower bound even when the following boundary coefficient
is divisible by $3$.

The first line closes the displayed IA-02/C6 circuit-height law for canonical
boundaries in the theorem's coprime least-period domain; the second closes the
parallel governing bridge-height law.  Neither line itself contradicts a
hypothetical cycle, handles the noncoprime cofactor, or selects among the
remaining high-complexity closure architectures.  No strategy document is
reconciled by this entry.

## Entry 10: Targeted CBR-R7 Low-Height Panel

**Status: specification accepted; implementation beginning 2026-07-19.**

CBR-R8 discharges the proposed row-uniform boundary-complexity synthesis, so
no computation will be spent estimating an already-proved $K$ law.  The next
specific compute target is the surviving CBR-R7 low-height interface.  The
panel will sample primitive legal bridges with exact height $M=1$ or $M=2$
on every closest positive-$D$ coprime row for $40\le n\le300$, using several
sparse, dense, and sticky height-capped generators.

Each unique bridge is first tested against the exact CBR-R5 source-profile
condition

```math
3^{m_{\max}}D
<2^{n+1}\lVert Q_L^\partial\rVert_1.
```

Expensive repayment products are computed only for the not-excluded
population.  For those records the probe will retain the exact product
$[Q_L^\partial W_2]_{X^u=2}$, its sign pattern, the independently checked
Knight-evaluation/content gcd, the exact divisor deficit, and the scaled
inverse-boundary vector.  It will verify that coefficientwise response
positivity is equivalent to

```math
U_0<U_1<\cdots<U_{u-1}<2U_0.
```

Under CBR-R7, a mixed-sign response excludes least-period admissibility at
$M\le2$; a positive response merely survives that necessary condition.  An
exact divisor hit, a positivity/octave-equivalence failure, or a disagreement
between the two gcd computations is a priority witness.  The panel is a
deterministic seeded sample, not an enumeration or a probability model.

CBR-R6 isolated/diffuse metrics remain deliberately out of scope pending a
precise theorem-side definition.

Launch configuration:

- session: `ia_cbr_r7_low_height_20260719`
- script: `working_data/central_bridge/run_cbr_r7_low_height_n40_n300_20260719.zsh`
- artifact prefix: `working_data/central_bridge/cbr_r7_low_height_n40_n300_20260719`
- log: `working_data/central_bridge/cbr_r7_low_height_n40_n300_20260719.log`
- status check: `screen -ls | rg ia_cbr_r7_low_height_20260719`

### Completion

The detached run completed in 32.8 seconds after 156,600 deterministic seeded
attempts.  It produced 155,220 unique bridges of exact height one or two.
CBR-R5 certified 142,330 as nonadmissible.  Of the 12,890 not excluded by
CBR-R5, exact repayment response signs certified another 9,151 by CBR-R7,
leaving 3,739 coefficientwise positive, strictly octave-ordered response
candidates.  Thus the two proved filters independently certify 151,481 of
155,220 unique targeted bridges (`97.59%`).

The final positive-response set contains 862 height-one and 2,877 height-two
records.  Of these, 260 engage a nontrivial divisor of $D$; none covers all of
$D$.  The best normalized exact deficit is
$0.8571243752\ldots$ at $(n,u)=(43,27)$ with $M=1$, $K=14$, and $G_D=53$.
The closest positive-response survivor to the CBR-R5 boundary has profile
log-ratio $0.0006510086\ldots$ at $(n,u)=(116,73)$ with $M=2$, $K=29$,
but its repayment content is coprime to $D$.

There were zero exact boundary-congruence hits, zero full bridge hits, zero
gcd disagreements, and zero response-positivity/octave-equivalence failures.
Every retained bridge was primitive.  The positive-response population is
only the residual of two necessary conditions; it is not asserted to be
admissible.

## Entry 11: Factor-Conditioned Larger-Row Low-Height Panel

**Status: specification accepted; implementation beginning 2026-07-19.**

The next panel extends the CBR-R7 target to $301\le n\le600$ without merely
increasing the earlier per-row sample count.  On each closest positive-$D$
coprime row, it first computes the exact portion of
$D=2^n-3^u$ supported on primes at most $10{,}000$.  The range is divided
into six fixed bands of width 50, and the four rows in each band with the
largest normalized small-prime portion are selected, with exact deterministic
tie-breaking.  The complete row screen and selected manifest will be retained.

The resulting 24 denominator-conditioned, scale-diverse rows receive 1,000
requests from each of the six direct $M=1,2$ generators with seed `20260720`.
All subsequent filters, exact response details, gcd cross-checks, priority
witnesses, and claim boundaries are identical to Entry 10.  Selection by a
bounded small-prime screen is an adversarial sampling rule, not a full
factorization statement or a probability model.

CBR-R6 quantities remain out of scope.

Launch configuration:

- session: `ia_cbr_r7_factor_20260719`
- script: `working_data/central_bridge/run_cbr_r7_factor_n301_n600_20260719.zsh`
- artifact prefix: `working_data/central_bridge/cbr_r7_factor_n301_n600_20260719`
- selection manifest: `working_data/central_bridge/cbr_r7_factor_n301_n600_20260719_row_selection.csv`
- log: `working_data/central_bridge/cbr_r7_factor_n301_n600_20260719.log`
- status check: `screen -ls | rg ia_cbr_r7_factor_20260719`

### Completion

The detached panel completed in 83.7 seconds.  All 144,000 requested bridges
were unique, primitive, and of exact height one or two.  CBR-R5 certified
138,300 as nonadmissible.  CBR-R7 response sign certified another 3,565 of
the 5,700 residual records, leaving 2,135 positive, octave-ordered responses.
There were zero boundary-congruence hits, zero full bridge hits, and zero
identity or equivalence failures.

The residual is sharply row-concentrated: 2,111 positive records occur at
$(n,u)=(317,200)$, 23 at $(303,191)$, and one at $(509,321)$; the other 21
selected rows have none.  Although 228 CBR-R5 survivors engage a nontrivial
divisor of $D$, CBR-R7 excludes 224 of them by sign.  The four remaining
nontrivial-gcd positive responses all occur at $(317,200)$: one engages
$6{,}791$ and three engage $2{,}593$.  None covers all of $D$.  The best
normalized exact divisor deficit is $0.9588589011\ldots$ with gcd $6{,}791$.

The computation therefore exposes strong denominator-row heterogeneity but
does not supply an admissible bridge or a new theorem.  The factual two-run
comparison and complete artifact links are in
`working_data/central_bridge/cbr_r7_low_height_multi_run_summary.md`.
