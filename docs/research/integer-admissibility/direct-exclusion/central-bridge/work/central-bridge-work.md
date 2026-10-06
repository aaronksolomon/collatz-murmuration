# Central Bridge Work

Date opened: 2026-07-19

Status: closed append-only work ledger; succeeded by
[`central-bridge-work-02.md`](./central-bridge-work-02.md)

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

## Entry 12: Low-Height Rigidity Theory Return And Audit

**Status: audited 2026-07-20; exact claims promoted as CBR-R9--CBR-R11.**

The complete received synthesis is preserved byte-for-byte as the dated
[`low-height rigidity theory snapshot`](./snapshots/central-bridge-low-height-rigidity-theory-return-2026-07-20.txt).
It uses the completed CBR-E2 panels to isolate the positive low-height
repayment residual and proposes exact span, chord, and octave reductions.

The audit checked every theorem-level claim against CBR-R2, CBR-R4--CBR-R7,
RBN-R7, and the canonical symbol glossary.  The following exact mathematics
survived and is now proved in
[`central-bridge-results.md`](./central-bridge-results.md):

- **CBR-R9:** the $M=1,2$ nested-layer normal forms; exact contraction of all
  zero-source spans to a cyclic rank-$K$ integral circuit; determinant $D$,
  Smith form $\operatorname{diag}(1,\ldots,1,D)$, mixed-radix pins, adjacent
  gcd restriction, and signed $K$-term closure;
- **CBR-R10:** exact Knight-chord determinants and the prime-power resonance
  bound
  $\gcd(D,D_k^{\mathrm{ch}})\mid\gcd(2^k-1,3^k-1)$; and
- **CBR-R11:** the rational chord-block identity and all-chord octave
  discrepancy for every coefficientwise positive rational repayment, without
  assuming exact boundary integrality.

Notation and scope were repaired during promotion.  The canonical dyadic
profile is $d_r(L)$, not the received $c_r$; Knight height is
$H_r^{\mathrm K}(L)$; total row excess is $\varepsilon_{n,u}$; the received
$A_i$ was replaced by the local span exponent $\alpha_i$ because $A_i$ is the
mechanical rooted numerator; and the received $\kappa_k,N_k,D_k$ were replaced
by $j_k^{\mathrm{ch}},N_k^{\mathrm{ch}},D_k^{\mathrm{ch}}$ to avoid collision
with carry sources and the row denominator.  The integral rank-$K$ circuit
applies only when $B_{Q_L^\partial}$ is integral.  CBR-R11 instead uses the
always-existing rational repayment $D^{-1}[Q_L^\partial W_2]$, so it applies
directly to the positive sampled residual; only a true admissible bridge
upgrades its rational coordinates to positive odd integers.

The received exclusion program remains conjectural and is retained here
without promotion:

1. classify the short-edge transition grammar for the exact maps in CBR-R9,
   retaining the pair $(m_i,m_{i+1})$, $\nu_i$, source type, signs, residues,
   positivity, and ratio monotonicity;
2. prove a dense short-edge no-cycle theorem forcing a controlled population
   of long repayment spans;
3. prove an $M=1$ paired-chord cancellation theorem from CBR-R10;
4. localize every exceptional shared prime to the order spectrum of the
   actual layer-chord lengths; and
5. combine CBR-R9 and CBR-R11 into a low-height integral-octave rigidity
   theorem.

The received compute recommendation is also retained: enrich the existing
positive residual records with contracted tuples
$(m_i,m_{i+1},\nu_i,\alpha_i,q_{s_{i+1}})$, short-edge frequencies, nested
layer interval lengths, $D_k^{\mathrm{ch}}$ and
$\gcd(D,D_k^{\mathrm{ch}})$, shared-prime/order-spectrum incidence, exact
octave discrepancies, and the signed factors of CBR-R9.10.  This entry does
not launch that computation or promote the proposed ordering into canonical
directions.

## Entry 13: Structured Low-Height Residual Enrichment

**Status: specification accepted; implementation beginning 2026-07-20.**

The next computation reuses every coefficientwise positive record from both
completed CBR-E2 panels; it does not generate new bridges.  For each record it
will reconstruct the CBR-R9 contracted source cycle, retain the ordered tuples

```math
(m_i,m_{i+1},\nu_i,\alpha_i,q_{s_{i+1}}),
```

the exact signed closure factors, and aggregate the short-edge transition
types.  It will independently reconstruct every linear interval in the
$M=1$ layer or the two nested $M=2$ layers and retain its length,
$D_k^{\mathrm{ch}}$, and $\gcd(D,D_k^{\mathrm{ch}})$.

For every prime dividing a positive residual's $G_D>1$, the panel will test
whether that prime occurs in the order spectrum of at least one actual layer
chord, equivalently whether both $2^k\equiv1$ and $3^k\equiv1\pmod p$ for
one recorded interval length $k$.  Failure is a counterexample to the
proposed exceptional-prime localization lemma, not to CBR-R10.

The existing exact inverse-boundary vectors already determine all octave
ratios.  To avoid duplicating hundreds of megabytes, the enrichment will
retain exact adjacent-ratio extrema and floating logarithmic renderings per
bridge, while the original JSONL remains the source for reconstructing the
full sequence.  The CBR-R9 contraction, signed closure, and CBR-R10 resonance
identities will be checked exactly; CBR-R11 logarithmic discrepancies will be
checked from the retained exact ratios.  Any identity disagreement is a
priority witness.

Planned durable outputs are a bridge summary CSV, exact contracted-circuit
JSONL, exact layer-chord JSONL, aggregate edge-type CSV, shared-prime check
CSV, witness stream, metadata, detached log, and one factual summary under
`working_data/central_bridge/`.

Launch configuration:

- session: `ia_cbr_low_height_structure_20260720`
- script: `working_data/central_bridge/run_cbr_low_height_structure_20260720.zsh`
- source panels: `cbr_r7_low_height_n40_n300_20260719` and
  `cbr_r7_factor_n301_n600_20260719`
- artifact prefix: `working_data/central_bridge/cbr_low_height_structure_20260720`
- log: `working_data/central_bridge/cbr_low_height_structure_20260720.log`
- status check: `screen -ls | rg ia_cbr_low_height_structure_20260720`

### Completion

The detached derived pass completed in 7.0 seconds and processed all 5,874
positive CBR-E2 residuals.  It reconstructed 407,037 contracted edges and
240,973 nested-layer intervals with zero CBR-R9 contraction/closure, CBR-R10
resonance, or CBR-R11 adjacent-discrepancy failures.

The edge population is strongly short: 259,090 spans have $m_i=1$, 88.47%
have $m_i\le3$, and 318,898 transitions (`78.35%`) have both
$m_i,m_{i+1}\le3$.  Every bridge has maximum span at most 10, although only
164 bridges have every adjacent span pair in the $\{1,2,3\}$ grammar.  The
407,037 sources split into 205,563 positive and 201,474 negative sources,
including exactly one anchor per bridge.  The exact aggregate contains 1,353
observed transition types after retaining both span lengths, $\nu_i$,
$\alpha_i$, source value, and height-transition type.

Only 1,254 of 240,973 actual layer intervals (`0.5204%`) have
$\gcd(D,D_k^{\mathrm{ch}})>1$.  The 264 positive residuals with $G_D>1$
produce 265 distinct-prime checks.  An actual individual layer chord explains
113 checks; 152 checks across 151 bridges are unexplained.  Thus the proposed
single-chord exceptional-prime localization lemma is false on the sampled
population.  All four $(317,200)$ cases are counterexamples: their layer
lengths are at most seven, while the joint order lengths are 648 for
$p=2{,}593$ and 3,395 for $p=6{,}791$.  The earlier $(43,27)$ factors $43$
and $53$ are also unexplained by an individual chord.

The exact signed factors are retained for every circuit.  Their positive and
negative logarithmic masses cancel strongly: the observed total-variation to
net-row-excess ratio ranges from $5.9703\ldots$ to $333.9515\ldots$.  No
record approaches the full CBR-R11 discrepancy allowance more closely than
$0.2738$ of $\varepsilon_{n,u}$.

These are exact derived classifications of the two deterministic sampled
panels, except for displayed logarithmic renderings.  They do not prove a
population law.  The individual-chord localization proposal is retired;
multi-chord combinations and the contracted transition circuit remain live.
All raw and aggregate artifacts are linked from
`working_data/central_bridge/cbr_low_height_structure_20260720_summary.md`.

## Entry 14: Multi-Chord And Prime-Local Circuit Decomposition

**Status: specification accepted; implementation beginning 2026-07-20.**

The next derived panel restricts to the 265 prime occurrences in the 264
positive residuals with $G_D>1$.  For each prime $p$, it will evaluate every
actual weighted layer chord modulo $p$ and solve the exact finite subset
problem for the smallest number of those contributions whose sum cancels the
constant low-height anchor $2^M$.  The retained witness will identify its
layers, interval lengths, endpoints, and residues.  This tests whether the
observed multi-chord cancellation is pairwise, bounded-order, or genuinely
distributed; it does not assert that an arbitrary cancelling subset is itself
a legal bridge.

The same record will be normalized at

```math
d_p=v_p(G_D),
\qquad
e_p=v_p(D).
```

Dividing the exact scaled CBR-R9 amplitudes by $p^{d_p}$ gives

```math
2^{\alpha_i}\widetilde Y_i
-3^{m_{i+1}}\widetilde Y_{i+1}
=\frac{D}{p^{d_p}}q_{s_{i+1}}.
```

The panel will retain the complete reduced residue cycle modulo $p$, verify
every transition, and distinguish the partial-depth homogeneous case
$d_p<e_p$ from the full local-depth source-driven case $d_p=e_p$.  Exact
subset or circuit disagreements are priority witnesses.  Outputs will stream
to a prime-case CSV, exact witness JSONL, failure JSONL, metadata, detached
log, and factual summary under `working_data/central_bridge/`.

Launch configuration:

- session: `ia_cbr_multi_chord_20260720`
- script: `working_data/central_bridge/run_cbr_multi_chord_20260720.zsh`
- source prefix: `working_data/central_bridge/cbr_low_height_structure_20260720`
- artifact prefix: `working_data/central_bridge/cbr_multi_chord_20260720`
- log: `working_data/central_bridge/cbr_multi_chord_20260720.log`
- status check: `screen -ls | rg ia_cbr_multi_chord_20260720`

### Completion

The detached exact pass completed in 1.5 seconds and resolved all 265
shared-prime cases with zero subset, chord-decomposition, amplitude-division,
or circuit-congruence failures.  Minimum anchor-cancelling chord-subset size
is one in 228 cases, two in 30, three in five, and four in two.  Thus the
sampled cancellation is uniformly low-order (at most four), not distributed
over a growing fraction of the available chords.  This is a finite sampled
finding, not a population bound, and the selected subset need not itself be a
legal bridge.

The 152 cases missed by individual-chord resonance split as 115 singleton
anchor cancellations, 30 pairs, five triples, and two quadruples.  The four
$(317,200)$ cases require two or three chords: the $p=6{,}791$ witness has
lengths $[2,6]$, while the $p=2{,}593$ witnesses have lengths $[1,1]$,
$[3,1]$, and $[1,1,4]$.  The two size-four cases are $(43,27,M=1,p=53)$
with lengths $[2,2,4,1]$ and $(65,41,M=1,p=19)$ with four length-one
chords.

The valuation split is 191 full-depth and 74 partial-depth cases.  Exact
pairs $(v_p(G_D),v_p(D))$ are $(1,1)$ in 187 cases, $(1,2)$ in 18, $(1,3)$
in 48, $(2,2)$ in three, $(2,3)$ in eight, and $(3,3)$ in one.  Every
partial-depth system becomes homogeneous modulo $p$ and has no zero reduced
amplitude.  Complete residue cycles and minimum subsets are retained in the
artifacts linked from
`working_data/central_bridge/cbr_multi_chord_20260720_summary.md`.

## Entry 15: Span–Pin Closure Theory Return And Audit

**Status: theory return preserved and audited 2026-07-20; exact claims
promoted, closure targets open.**

The complete received packet is preserved byte-for-byte as the
[`span–pin closure theory snapshot`](./snapshots/central-bridge-span-pin-theory-return-2026-07-20.txt),
SHA-256
`57342e88bd59bdbf52f62b2d229096af6b95c7cad379dc290bd4034ef16512da`.
It synthesizes Entries 13--14 into a primary Archimedean span–pin branch for
all positive low-height repayments and a secondary prime-local additive-chord
branch for the 265 shared-prime cases.

Audit against CBR-R9--CBR-R11 and RBN-R7 validates, after canonical
reindexing, four new exact blocks:

1. CBR-R12 proves the one-dimensional local obstruction, nonvanishing of
   every coordinate in a partial-depth reduced circuit, equality of all
   partial valuations, and an explicit scalar span obstruction.
2. CBR-R13 proves the exact positive span decomposition, weighted layer-area
   identity, rank-sensitive area upper bound, and rearranged span lower bound.
3. CBR-R14 combines the two adjacent mixed-radix pins into CRT-minimal
   amplitudes, proves the pin–rearrangement inequality, classifies adjacent
   unit-amplitude transitions, and excludes proper neutral $M=1$ segments.
4. CBR-R15 identifies the exact Knight subgroup order and gives exact
   anchored one-chord, homogeneous two-chord, and equal-length coset tests.

Notation was repaired before promotion.  The packet's scalar $\rho$ is the
canonical $\Lambda_{n,u}^{1/u}$, not the translation numerator $\rho(w)$;
$\mathcal C_{\mathrm{span}}(L)$ replaces its overloaded $\mathcal C_L$;
$\alpha_i$ replaces its local exponent $A_i$; and
$\mathsf K_p,o_p^{\mathrm K},\Theta_0^{\mathrm{span}}$ replace its colliding
$H_p,N_p,\Omega_0$.  The byte-exact snapshot retains the received notation.

The empirical four-chord localization statement remains conjectural: the
run proves only that all 265 sampled shared-prime cases have a cancelling
subset of size at most four.  The logarithmic-moment Hensel hierarchy and
sparse-discriminant program remain proposed secondary work and were not
promoted as a completed closure theorem.  No claim that a cancelling subset
is itself a legal bridge was adopted.

The user accepted the packet's Section 17 low-height span–pin closure theorem
as the primary IA-03/D2 target.  It has been added compactly to active
`ia-directions-03.md`.  Its supporting open chain is quantitative CRT-pin
density, joint endpoint/area rearrangement, then unit-skeleton exclusion.
The bounded local chord/Hensel chain is reserved for any exceptional
near-equality family.  This is a direction adoption, not a proof of the target
inequality.

As an indexing audit, the 5,874 retained exact circuits were replayed from the
Entry 13 JSONL.  In every record, the explicit scalar
$\Theta_0^{\mathrm{span}}$ equaled the reconstructed zeroth adjugate
numerator exactly.  Independently reconstructing each layer profile and
evaluating both sides of CBR-R13.5 at 70-decimal precision gave zero failures;
the maximum relative discrepancy was
$1.916\times10^{-65}$, consistent with numerical rendering error.  This
diagnostic checks the cyclic indexing against the existing exact artifacts;
the proofs of CBR-R12--CBR-R15 remain algebraic.

## Entry 16: Exact Span–Pin Gap And Unit-Skeleton Census

**Status: specification accepted; implementation beginning 2026-07-20.**

The primary follow-on evaluates the accepted IA-03/D2 target on all 5,874
positive low-height residuals from Entries 10--11.  For every contracted
amplitude it will combine CBR-R14.1--CBR-R14.2 by CRT, retain the least
positive representative $\mu_i$, and aggregate the 407,037 transitions by
their complete adjacent pin data.  It will record pin-density counts,
including $\mu_i=1$, $\mu_i\ge2$, and $\mu_i\ge3$.

For each bridge it will form the Section 17 gap

```math
\mathfrak G_{\mathrm{pin}}(L)
=
\sum_{j=1}^{K}\alpha^{j-1}
\left[
\mu_i3^{m_i}
\left(\Lambda_{n,u}^{m_i/u}-1\right)
\right]_{(j)}^\downarrow
-2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right].
```

Using $\alpha^u=2$, every term will be reduced to an integer polynomial of
degree below $u$.  The sign at $\alpha=2^{1/u}$ will be certified with exact
rational root brackets and directed-rounding interval evaluation.  Thus a
nonpositive record is a genuine counterexample to the target as stated, not
a floating-point near miss.

The same pass will count the three CBR-R14 unit-amplitude motifs, maximal
cyclic runs of those motifs, and every exact proper neutral contracted
segment.  Any $M=1$ neutral segment or any noncanonical two-internal-source
$M=2$ neutral motif is an identity failure.  Outputs will stream to bridge
and edge CSVs, a transition-type aggregate, exact witness JSONL, metadata,
detached log, and one factual summary under `working_data/central_bridge/`.

Launch configuration:

- session: `ia_cbr_span_pin_20260720`
- script: `working_data/central_bridge/run_cbr_span_pin_20260720.zsh`
- source prefix: `working_data/central_bridge/cbr_low_height_structure_20260720`
- artifact prefix: `working_data/central_bridge/cbr_span_pin_20260720`
- log: `working_data/central_bridge/cbr_span_pin_20260720.log`
- status check: `screen -ls | rg ia_cbr_span_pin_20260720`

Actual-orientation refinement configuration:

- session: `ia_cbr_span_pin_orientation_20260720`
- script: `working_data/central_bridge/run_cbr_span_pin_orientation_20260720.zsh`
- source prefix: `working_data/central_bridge/cbr_span_pin_20260720`
- artifact prefix: `working_data/central_bridge/cbr_span_pin_orientation_20260720`
- log: `working_data/central_bridge/cbr_span_pin_orientation_20260720.log`
- status check: `screen -ls | rg ia_cbr_span_pin_orientation_20260720`

### Completion

The primary detached pass completed all 5,874 bridges and 407,037 edges in
33.5 seconds with zero verification failures or uncertain algebraic signs.
CRT minima satisfy $\mu_i=1$ on 29,640 edges (`7.2819%`), $\mu_i\ge2$ on
377,397 (`92.7181%`), and $\mu_i\ge3$ on 344,952 (`84.7471%`).  The complete
adjacent pin tuple has 17,023 observed types.

The three unit motifs occur on 28,451 edges (`6.9898%`): 11,748 of type
$(2,1,1)$, 15,468 of type $(1,1,-1)$, and 1,235 of type $(3,2,-1)$.  Maximum
cyclic unit-run length is zero on 642 bridges, one on 3,814, two on 1,252,
and three on 166.  No nonempty proper neutral contracted segment occurs in
the population.

The accepted rearranged span–pin target is positive on 5,844 records and
negative on 30, with no zero or uncertain sign.  The negative records occur
only on $(46,29)$, $(65,41)$, and $(317,200)$, with counts 12, 17, and one;
one is height one and 29 are height two.  Their signs are exact certificates,
so the universal Section 17 target is false as stated.

The actual-orientation refinement completed the 30 failures in 0.4 seconds.
It rescues eight, including the only height-one failure and the only
$(317,200)$ failure.  Twenty-two height-two cases remain negative: nine on
$(46,29)$ and 13 on $(65,41)$.  The closest has
$(n,u,M,K)=(46,29,2,22)$ and certified gap interval

```math
[-0.013439008067167340437470289885060701,
 -0.013439008067167340437470289885060696].
```

CBR-C2 records the exact counterexamples, the empirical results file records
the finite census, and IA-03 Section 9 now marks the universal target retired.
CBR-R12--CBR-R15 remain valid.  IA-03/D2 remains open, and no replacement
closure inequality is adopted here; the 22 cases and full pin/unit tables are
the factual handoff for the next theory synthesis.  Complete artifacts are
linked from `working_data/central_bridge/cbr_span_pin_20260720_summary.md` and
`working_data/central_bridge/cbr_span_pin_orientation_20260720_summary.md`.

## Entry 17: Pin–Lift Theory Return And Audit

**Status: corrected theory return preserved and audited 2026-07-20; exact
claims promoted as CBR-R16--CBR-R17, closure target open.**

The complete corrected first packet is preserved byte-for-byte as the
[`pin-lift theory snapshot`](./snapshots/central-bridge-pin-lift-theory-return-2026-07-20.txt),
SHA-256
`198d935b11d5245581eafda51d0a2adccbc1b470f1f88973aaa3982d417740f3`.
The attachment initially supplied in its place was byte-identical to the
already preserved Entry 15 span--pin packet (SHA-256
`57342e88bd59bdbf52f62b2d229096af6b95c7cad379dc290bd4034ef16512da`),
so it required no duplicate snapshot or result promotion.

The packet identifies the exact information discarded by independent CRT
minimization.  Writing each actual amplitude as its least adjacent CRT
representative plus a nonnegative correction produces a second cyclic
mixed-radix circuit.  Audit against CBR-R9, CBR-R13, and CBR-R14 validates,
after repairing the span/edge index shift, the following exact chain:

1. CBR-R16 proves that the correction circuit again has determinant $D$ and
   gives the exact actual-orientation budget
   $\mathfrak G_0+\sum_iW_i^{\mathrm{lift}}t_i=0$.
2. Every nonzero correction costs at least
   $18(\Lambda_{n,u}^{1/u}-1)$, so the open negative interval above that
   first-lift quantum is forbidden.
3. CBR-R17 proves the one-sided correction forced by each signed defect and
   the primitive power-of-two/power-of-three propagation across every proper
   maximal zero-defect block.  Summing its signed block demands gives the
   exact sufficient exclusion
   $\mathfrak G_0+\mathfrak L_1^{\mathrm{pin}}>0$.
4. Vanishing of every defect is exactly the pin-perfect branch in which the
   adjacent minima themselves solve the contracted system; there is no
   nonzero homogeneous correction because $D\ne0$.
5. Exact segment elimination supplies two-sided multi-window pins.  A radius
   $r$ with
   $6^r>2^M/[3(\Lambda_{n,u}^{1/u}-1)]$ uniquely determines every admissible
   amplitude.

Canonical notation separates the edge coefficient
$b_i=3^{m_{i+1}}$ from the cost span $m_i$.  The packet's generic
$N_i,d_i,\Phi_i,W_i,\Lambda_1$ become
$\mathcal N_i^{\mathrm{pin}},d_i^{\mathrm{pin}},
\Phi_i^{\mathrm{span}},W_i^{\mathrm{lift}},
\mathfrak L_1^{\mathrm{pin}}$.  Its $A_i$, $\rho$, $\lambda$, and bare
$\varepsilon$ are respectively the canonical $\alpha_i$,
$\Lambda_{n,u}^{1/u}$, $\lambda_3$, and $\varepsilon_{n,u}$.

The proposed universal implication

```math
d^{\mathrm{pin}}\ne0
\Longrightarrow
\mathfrak L_1^{\mathrm{pin}}> -\mathfrak G_0
```

is not proved and is retained as the packet's primary algebraic target.  The
pin-perfect forbidden-window theorem and its suggested bounded-chord finish
also remain conjectural.  The requested evaluation of defect sequences,
zero-defect blocks, signed first-lift bounds, pin-perfect counts, and radius
$2$--$5$ window minima on the existing 5,874 records is recorded as the next
neutral computation; it has not been run in this integration pass.  No active
directions file is changed here.

## Entry 18: Closest–Row Theory Return And Audit

**Status: theory return preserved and audited 2026-07-20; exact claims
promoted as CBR-R18--CBR-R19, proposed architecture retained without
directions reconciliation.**

The complete second packet is preserved byte-for-byte as the
[`closest-row theory snapshot`](./snapshots/central-bridge-closest-row-theory-return-2026-07-20.txt),
SHA-256
`3da28037d6d57198c620224cada0d56873cf7f087ba46e473140335750f4ad16`.

The principal theorem survives audit.  CBR-R7 positivity makes the $u$
integral repayment coefficients sum to $U_0\ge u$, hence
$x_{\min}\ge u/2^M$.  Torus closure then gives
$\varepsilon_{n,u}<1$ directly for $M=1$.  For $M=2$, assuming
$\varepsilon_{n,u}>1$ makes the per-step row ratio exceed $2^{1/u}$.
The exact CBR-R13 span identity then combines with:

- a coarse cost $2(u-K)$ for nonunit spans;
- CBR-R14.6's even/ternary amplitude costs; and
- the exact three-level area/incidence inequality
  $3(E_2+2E_3)+4A_0\ge(5/2)(K-1)$

to force

```math
4>3+\frac52(2^{1/u}-1)(u-1)>4,
```

a contradiction.  CBR-R18 therefore proves

```math
M\le2
\Longrightarrow
0<\varepsilon_{n,u}<1,
\qquad
n=\lceil u\lambda_3\rceil
```

throughout the least-period integer-admissible CBR domain.

CBR-R19 records the immediate exact reduction.  For $u\ge67$ the mechanical
slope lies in $(1/2,3/5)$, so the increment word has no `00` and no `111`.
Each repayment span obeys
$m_i3^{m_i}(\Lambda_{n,u}^{1/u}-1)\le4$.  Legendre gives
$m_i3^{m_i}\le8u^2/\log2$ off the convergent rows, while the imported
Gouillon row bound supplies $m_{\max}=O(\log u)$ and
$K=\Omega(u/\log u)$ on all closest rows.

The packet's further claims are separated by status.  Exact multi-window
determination is already CBR-R17.  Stabilization to the fixed Sturmian factor
language of slope $\lambda_3-1$, the embedding of that local cylinder into a
macroscopic reciprocal cut, the explicit reciprocal-band threshold check,
and the generic-versus-upper-convergent division of the final closure proof
remain proposed program architecture.  The interpretation that the 22
small-row actual-orientation failures should not control the live-cycle proof
is consistent with the imported finite front, but is strategic rather than a
new theorem.  These proposals are recorded here for the next theory handoff;
no canonical directions reconciliation is performed.

## Entry 19: Ledger Closure And IA-04 Handoff

**Status: closed 2026-07-20; active work continues in
[`central-bridge-work-02.md`](./central-bridge-work-02.md).**

This ledger began as the IA-02 A1/A2 and B3 falsification workspace.  Across
Entries 1--18 it instead established the canonical boundary/repayment
reduction, falsified the universal loss and independent span--pin shortcuts,
and promoted the exact low-height contraction, pin--lift, closest-row, and
span-locality packages through CBR-R19.  Its original seed no longer gives a
compact current handoff.

The accepted active strategy is now
[`IA Directions 04`](../directions/ia-directions-04.md).  The immediate work
is one exact derived pin--lift diagnostic on the existing 5,874 CBR-E2
records, followed by a self-contained theory reconciliation packet combining
that diagnostic with separately prepared baseline information.  No broad
sampling, generic high-height probe, or upper-convergent arithmetic search is
authorized by this handoff.

Earlier entries remain unchanged as provenance.  Entry numbering restarts at
1 in the successor ledger.
