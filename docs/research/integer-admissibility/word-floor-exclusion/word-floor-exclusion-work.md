# Word-Floor Exclusion — Work Ledger

Date started: 2026-07-16  
Status: active append-only work ledger

## Seed context

Fix a positive-denominator row $(n,u)$ and put

```math
z=n-u,
\qquad
D=2^n-3^u>0,
\qquad
\Lambda_{n,u}=\frac{2^n}{3^u}>1.
```

For a rooted word $w$, let $\rho_j(w)$ be the translation numerator at cyclic
phase $j$.  The necklace floor and its AB normalization are

```math
m(w)=\frac{\rho_{\min}(w)}D,
\qquad
\rho_{\min}(w)=\min_j\rho_j(w),
\qquad
r(w)=\frac{m(w)}{m_A}.
```

The objective is to exclude the largest possible deterministic word classes
using Archimedean floor, finite-basin, and word-structure arguments.  Every
class-facing ceiling $r(w)\le f(n,u)$ must be converted into the absolute test

```math
m_A(n,u)f(n,u)<X_{\mathrm{IA}},
```

with the current primary interface $X_{\mathrm{IA}}=X_{\mathrm{known}}=2^{71}$.
Relative decay alone is not a basin theorem because $m_A$ is unbounded.

This thread stops when the surviving class is no longer controlled by a
purely Archimedean structural bound.  Bounded-rank near-AB bridges,
singletons, and other arithmetic-facing survivors pass to
[`../constrained-rho-families/`](../constrained-rho-families/).

## Evidence boundary and proved imports

1. **AB endpoint.**  The AB mechanical necklace maximizes
   $\rho_{\min}$ in its supported fixed row, so $m(w)\le m_A$.
2. **Clumped endpoint.**  The necklace $[1^u0^z]$ realizes the absolute
   fixed-row minimum

   ```math
   \rho_{\min}(1^u0^z)=3^u-2^u,
   \qquad
   m(1^u0^z)=\frac{3^u-2^u}{D}.
   ```

   This follows from the rooted fixed-row extrema theorem together with the
   cyclic endpoint statement recorded in the AB minimax notes.
3. **R35, exact legal-bridge gauge.**  For a legal canonical bridge
   $L=(L_0,\ldots,L_u)$ with $L_0=L_u=0$, diagonal gauge conjugation gives the
   exact fixed mechanical Green equation and level-set superposition.
4. **R36, Green-column partition.**  The normalized columns
   $\pi_i(p)$ form a positive probability distribution and satisfy

   ```math
   \pi_i(p)<\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})},
   \qquad
   S_u(\Lambda)=\sum_{t=0}^{u-1}\Lambda^{t/u}.
   ```

5. **RLL imports.**  Rooted adjacent-swap monotonicity, the fixed-row rooted
   extrema, the mechanical global endpoint, and individually named closed
   transfer/return/plateau results may be used under their proved hypotheses.
   The main global RLL local-ascent conjecture is open and is not an import.
6. **Empirical scaling.**  Uniform fixed-row samples support a limiting
   distribution for $nr(w)$ and a median constant near $25$.  This motivates
   theorem selection but supplies no deterministic class coverage.

## First exact bridge target

Define locally

```math
Q_2(L)=\sum_{p=0}^{u-1}2^{-L_p}.
```

At the canonical mechanical trough, the R35–R36 identities appear to give

```math
\frac{m(L)}{m_A}
\le
\sum_{p=0}^{u-1}2^{-L_p}\pi_0(p)
<
\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}Q_2(L).
```

**Status: audit target, not yet promoted.**  The derivation must check the
canonical trough, bridge indexing, inverse gauge, legal-domain coverage, and
strict inequalities before it becomes a named result.  Once audited, every
fixed-$K$ class $Q_2(L)\le K$ has a deterministic $O_K(1/n)$ relative-floor
ceiling along near-critical rows.  This is the abstract boundary of the
constant-over-$n$ exclusion regime.

## Initial class register

The order below is a proof-development order, not yet a disjoint partition.
Every entry must eventually state its overlaps and the exact complement it
leaves.

| Rank | Class | Cyclic definition | Available import | First target | Status |
|---:|---|---|---|---|---|
| 0 | Degenerate and known repetitions | Pure words where in scope; alternating repetitions at $n=2u$; known trivial-cycle traversals | AP singleton identity, primitivity conventions, known trivial cycle | Remove from the nontrivial primitive cycle domain explicitly | Imported cleanup |
| 1 | One block / clumped | $[1^u0^z]$ | Exact absolute endpoint $\rho_{\min}=3^u-2^u$ | State and tabulate the exact basin condition $(3^u-2^u)/D<X_{\mathrm{IA}}$ | Exact formula imported; discharge table open |
| 2 | Two cyclic blocks | $[1^{k_1}0^{\ell_1}1^{k_2}0^{\ell_2}]$ with positive block lengths and fixed totals | Rooted numerator formula, rotation recurrence, adjacent-swap monotonicity | Derive the exact boundary-root minima and the sharpest elementary run ceiling | Open; first new class calculation |
| 3 | Bounded block count | At most $b$ cyclic one-runs, equivalently at most $b$ rise/fall pairs, for fixed $b$ | Block affine maps and selected RLL transfers | Prove a bound explicit in $b,n,u$ and identify when it is $O_b(1/n)$ relative to AB | Open |
| 4 | Long-run / high-discrepancy classes | A declared long $1$-run, long $0$-run, or cyclic gap-discrepancy threshold | Clumped endpoint, centered gap walk, mechanical endpoint | Force one low boundary root and give an absolute basin ceiling | Open |
| 5 | Bounded low-height mass | Bounds on $N_h(L)=|\{p:L_p<h\}|$ for declared levels $h$ | R35 level-set superposition | Convert the $N_h$ profile into an explicit $Q_2$ ceiling | Open |
| 6 | Bounded dyadic mass | Legal bridges with $Q_2(L)\le K$ for fixed $K$ | Proposed audited R35–R36 consequence | Prove $m(L)/m_A\le C(K,n,u)/n$ and tabulate basin discharge | Central audit target |
| 7 | RLL-certified shells | Words satisfying a named proved return, plateau, repayment, or finite-shell hypothesis | Individually proved RLL results only | Show the hypothesis forces bounded $Q_2$ or a direct floor deficit | Open import map |
| 8 | High-$Q_2$ exceptional tail | Complement of the discharged classes | Laminar bridge structure, H2 results, R35 superposition | Localize into bounded-rank intervals/singletons or another explicit handoff family | Open handoff |

## Per-class proof record

Every class entry added below should contain:

1. a rotation-invariant definition and nonempty domain;
2. exact proved imports with hypotheses;
3. an exact formula or declared target inequality for $m(w)$ or $r(w)$;
4. the absolute basin predicate against $X_{\mathrm{IA}}$;
5. containment, overlap, and complement relations;
6. status: proved, conditional, empirical, open, or falsified;
7. the first counterexample if a proposed ceiling fails.

Counting rarity is not exclusion.  Empirical prevalence may prioritize a
class, but only a deterministic ceiling plus the basin predicate discharges
it.

## Entry 1 — Program initialization and first proof order

Date: 2026-07-16

The exclusion program begins at both endpoints needed for useful progress:

1. **Close the trivial endpoint cleanly.**  Write the one-block theorem as an
   exact necklace statement, not merely a rooted-numerator observation, and
   compute its absolute basin condition on the canonical positive-$D$ row
   catalog.
2. **Audit the broad bridge ceiling.**  Derive the displayed $Q_2$ inequality
   line by line from R35–R36, checking root and legal-bridge coverage.  This
   supplies the common endpoint for every later $C/n$ class.
3. **Solve the two-block class.**  Express every possible cyclic minimum at
   the two `01` boundaries, reduce by symmetry, and seek an exact ceiling in
   the four block lengths.  Do not assume that rooted adjacent-swap
   monotonicity survives root competition.
4. **Build the RLL import map.**  List only proved RLL results that imply a
   floor deficit, bounded low-height mass, or bounded $Q_2$ for an original
   word.  The open global ladder is not needed.
5. **Maintain an explicit remainder.**  After every discharged class, state
   the structural complement.  The intended convergence is toward a
   high-$Q_2$, low-discrepancy, near-mechanical tail suitable for the
   constrained-$\rho$ handoff.

The immediate proof surface is therefore the clumped exact discharge plus the
R35–R36 $Q_2$ audit, followed by the two-block calculation.  Broad new
computation is deferred until one of these derivations identifies a precise
finite predicate or counterexample search.

## Entry 2 — Dyadic ceiling audit and first exact families

Date: 2026-07-16

The first proof tranche closes three items.

1. **The $Q_2$ ceiling is proved.**  R35 gives
   $\mathcal G_a y=(2^{-L_p})_p$, while R36 identifies
   $(\mathcal G_a^{-1}e_p)_i/\alpha_i=\pi_i(p)$.  Hence

   ```math
   \frac{y_i}{\alpha_i}=\sum_p2^{-L_p}\pi_i(p)
   ```

   exactly.  At the canonical trough, $L_0=0$, $x_0=y_0$, and
   $\alpha_0=m_A$; taking the cyclic minimum and applying R36 gives W1 in the
   results file.  The inverse gauge therefore causes no missing factor at the
   selected root.
2. **Low-height counts have an exact interface.**  W2 proves

   ```math
   Q_2(L)=\sum_{h\ge1}2^{-h}N_h(L).
   ```

   This converts every later deterministic low-height profile directly into
   a W1 ceiling.
3. **The two-block cyclic competition is solved exactly.**  W3 shows that
   only the two `01` boundaries can minimize and evaluates both rooted
   numerators in closed form.  Direct cyclic evaluation agrees on 1,998
   positive-$D$ tuples with block lengths at most seven.

The clumped endpoint was also evaluated against the reviewed continued-
fraction catalog.  Its exact predicate succeeds on 96 of 101 positive-$D$
rows; five very high-epoch rows lie above $2^{71}$.  This is a useful warning:
even the absolute row-minimum family is not uniformly discharged by the known
finite basin without further Diophantine or integer-supply structure.

The next proof question is no longer the two-block minimum formula.  It is to
extract useful sufficient ceilings from that formula—first in terms of the
larger zero-run or block discrepancy, then in a form comparable with W1's
$Q_2$ and W2's $N_h$ coordinates.

## Entry 3 — Complete two-block $C/n$ ceiling

Date: 2026-07-16

W3's exact formula admits an immediate rotation argument.  For the two
candidate boundary roots, define

```math
X=2^b(2/3)^a,
\qquad
Y=2^d(2/3)^c.
```

The row closure gives $XY=\Lambda_{n,u}$, so one boundary has multiplier at
most $\sqrt{\Lambda_{n,u}}$.  Selecting that boundary proves W4:

```math
\rho_{\min}(w)\le3^u(1+\sqrt{\Lambda_{n,u}}),
```

and hence

```math
\frac{m(w)}{m_A}
<\frac{6(1+\sqrt{\Lambda_{n,u}})}{S_u(\Lambda_{n,u})}
<\frac{12(1+\sqrt{\Lambda_{n,u}})}n.
```

This is the first nontrivial complete class in the program with a proved
row-uniform $C/n$ relative-floor ceiling.  Its exact absolute basin predicate
is

```math
\frac{1+\sqrt{\Lambda_{n,u}}}{\Lambda_{n,u}-1}<X_{\mathrm{IA}}.
```

The product form shows both the gain and the remaining obstruction.  Bounded
block complexity alone controls the numerator relative to the mechanical
trough, but an exceptionally small denominator can still defeat a fixed
basin.  The natural next generalization is a cyclic partial-product lemma for
$k$ one-runs: the two-block proof is precisely the $k=2$ geometric-mean case.

## Entry 4 — All bounded-block families

Date: 2026-07-16

The two-block multiplier proof extends to every cyclic block count.  If

```math
X_i=2^{b_i}(2/3)^{a_i},
```

then $\prod_iX_i=\Lambda_{n,u}$.  Subtracting the mean
$k^{-1}\log\Lambda_{n,u}$ from the logarithms and rooting immediately after a
maximum cumulative sum produces a cyclic boundary at which every prefix
product is at most $\Lambda_{n,u}^{j/k}$.  Exact summation of the run
contributions then proves W5:

```math
\rho_{\min}(w)\le3^uS_k(\Lambda_{n,u}),
\qquad
\frac{m(w)}{m_A}
<\frac{6S_k(\Lambda_{n,u})}{S_u(\Lambda_{n,u})}.
```

This closes Rank 3 of the initial class register.  It also expands the class
substantially: for bounded $\Lambda_{n,u}$, every family with a sublinear
number of one-runs has vanishing relative floor at rate $O(k/u)$.  The exact
absolute basin predicate remains

```math
\frac{S_k(\Lambda_{n,u})}{\Lambda_{n,u}-1}<X_{\mathrm{IA}}.
```

The next structural boundary is therefore not bounded block count.  It is the
linear-block regime, where $k=\Theta(u)$ and a $C/n$ result must come from
bridge-height mass, discrepancy, or RLL localization rather than run count
alone.

## Entry 5 — Few-low-contact bulk class

Date: 2026-07-16

W1–W2 give a complete class that does not constrain bit-run count.  If at
most $B$ bridge phases have height below $H$, then

```math
Q_2(L)\le B+(u-B)2^{-H}.
```

At the logarithmic height $H=\lceil\log_2u\rceil+s$, W6 therefore gives

```math
\frac{m(L)}{m_A}
<\frac{8\Lambda_{n,u}}n(B+2^{-s}).
```

This is a second deterministic $C/n$ family, complementary to W5.  W5
handles sublinear bit-block count directly; W6 permits linear block count but
requires only boundedly many returns to the low bridge levels.  The exact
contrapositive says that any survivor above the W6 ceiling has more than $B$
low contacts.  The next proof task is to use bridge legality, laminar
intervals, or proved RLL return structure to classify arrays with many such
contacts rather than merely count them.

## Entry 6 — Median-zone structural extraction

Date: 2026-07-16

A finite exploratory panel extracted every word in the empirical
45th--55th-percentile floor band from 10,000 uniform fixed-weight words at
rows $(149,94)$, $(317,200)$, and $(1024,646)$. It reconstructed the
canonical AB bridge and exact Green coordinates for 1,000 words per row and
retained aligned bit and bridge profiles for 64 rank-spaced words per row.
All 70,000 words in the source baseline have a unique maximum-walk root, so
the displayed root agrees with the canonical minimum-$F$ RLL convention
without invoking its plateau tie-break.

The principal observation is that the median $C/n$ scale is carried by the
low bridge levels rather than by bounded maximum height or small bit-run
count. Mean $Q_2$ is 13.886, 15.370, and 16.342 while $u$ grows from 94 to
646; mean zero-level contacts are 4.739, 4.849, and 4.951. The first four
terms of W2 contribute 10.305, 10.858, and 11.176 to mean $Q_2$, even as mean
maximum bridge height grows from 10.084 to 29.171. Within each narrow band,
$\operatorname{corr}(nr,Q_2)$ lies between 0.916 and 0.954, whereas run count
and maximum height have near-zero local correlation with $nr$.

The exact Green root-mixture correction has mean ratio 0.992, 0.992, and
0.982 relative to uniform dyadic averaging. Thus the finite data support the
mechanism $r\approx Q_2/u$: tight low-height layer mass yields $C/n$ when
$u=\Theta(n)$. This is not yet a probabilistic theorem or a uniform class
ceiling. The next empirical comparison should use matched floor-quantile
bands and held-out rows to identify how $N_h$ changes toward the high-floor
tail. Raw tables, reproducibility, plots, and the exact finite boundary are
recorded in
`working_data/word_floor_exclusion/median_zone_word_structure_20260716_summary.md`.

## Entry 7 — GPT-5.6 Sol high-tail theory return

Date: 2026-07-16

The self-contained high-tail packet was run with `gpt-5.6-sol`, reasoning
`xhigh` (the endpoint's highest accepted value), and a 128,000-token return
cap. The complete 11.9 kB return and provenance are preserved at
`working_data/tnh_gen_word_floor_high_tail_sol_20260716.md`.

**Recovered established structure.** The return independently reconstructed
the legal staircase $G_t\le\lfloor tz/u\rfloor$, R1's exact weighted rooted
coordinate, R3/R8 weighted support and layer decompositions, and R9's
first-ascent singleton comparison. These are overlaps, not new results.

**Candidate deductions pending audit.** It proposes the exact identification
$\pi_0(t)=\omega_t/M_{u,z}$, an improved pointwise kernel constant using the
fractional-part range of $tz/u$, a plateau compression formula implying
$Q_2(L)<4k$ for $k=|\{t:g_t>0\}|$, and weighted multiscale survivor
certificates. If correct, the kernel estimate improves W1's convenient
$8\Lambda_{n,u}/n$ coefficient to $4\Lambda_{n,u}/n$. These claims are not
promoted until their indexing, strict inequalities, and overlap with R35--R36
are checked line by line.

**Proposed direction.** The return isolates rotation compatibility as the
remaining obstacle to upgrading rooted first-ascent domination: test and then
seek a proof of $m(L)\le m(e_{p(L)})$. It also suggests a singleton residue
orbit scan, but that proposal overlaps the existing Knight/singleton program
and should be reconciled with R38--R40 and the canonical singleton census
before any new computation.
