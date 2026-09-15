# PPA01 Compute Direction 02 — Geometry And Bound-Force Panels

Date: 2026-08-30

Status: active compute-program companion; PPA-1 exact baseline complete;
later phases remain gated

Governing local strategy:
[`PPA Direction 01`](../directions/ppa-directions-01.md)

Frozen predecessor:
[`PPA01-CDIR-01`](./PPA01-CDIR-01.md), whose exact coordinate design is
retained but whose exhaustive $n=26$--$30$ scale route is withdrawn

Theorem basis:
[manuscript v5](../../manuscript-v5/manuscript-review.md), especially the
boundary support identity, Theorem 5.3, Theorem 5.5, and the explicit proof
of Theorem 1.2.

Carrier basis:
[`XRS-R30`--`XRS-R31`](../../cross-row-structure/cross-row-structure-results.md)
and the current
[carrier-atlas return](../../cross-row-structure/compute-returns/2026-08-28-XRS-ar0b-01.md).

Canonical notation:
[IA symbol glossary](../../ia-canonical-symbol-glossary.md).

## 1. Program Correction

The small exact atlas and the quantitative lower bound live on different
scales. The explicit finite corollary in the proof of Theorem 1.2 is

```math
B(u):=
\frac{
\sqrt{\mathcal E(u)^2+4u\log2\log3}-\mathcal E(u)
}{2\log2},
\qquad
K>B(u).
\tag{PPA01-CD02.1}
```

Its asymptotic logarithmic coefficient is

```math
\frac{25.2\log3}{2\log2}=19.9705\ldots,
\tag{PPA01-CD02.2}
```

but $\mathcal H(u)=10$ throughout the small-row regime, giving
$\mathcal E(u)\approx2770$. Consequently

| $u$ | $B(u)$ |
|---:|---:|
| $18$ | $0.0071$ |
| $376$ | $0.1489$ |
| $1{,}000$ | $0.3958$ |
| $2{,}528$ | $1.0001$ |
| $5{,}059$ | $2.0004$ |
| $8{,}266$ | $3.0003$ |
| $10{,}000$ | $3.5006$ |
| $35{,}872$ | $10.0000$ |
| $100{,}000$ | $23.5943$ |
| $1{,}000{,}000$ | $167.6331$ |

Every nonzero legal bridge already has $K\ge3$. Thus the Laurent-uniform
corollary adds no new restriction before $u\approx8{,}266$, corresponding to
$n$ of order $13{,}000$ near $n/u=\log_2 3$. Extending an exhaustive atlas
from $n=25$ to $n=30$ raises the population from $706{,}559$ to
$16{,}635{,}209$ but leaves $u\le18$ and does not approach this transition.

The active program therefore has two separate registers:

```math
\boxed{
\begin{aligned}
\text{exact small rows}
&\longrightarrow
\text{plateau--word geometry and direct finite margins},\\
\text{sampled high-}u\text{ rows}
&\longrightarrow
\text{quantitative bound force and critical-tail behavior}.
\end{aligned}}
\tag{PPA01-CD02.3}
```

Small rows are not expected to test the asymptotic corollary. They remain
eligible because the direct Theorem 5.5 inequality uses the actual
$\|Q_L^{\mathrm K}\|_1$ and may be stronger than its height-aware and
plateau-only envelopes, while the full exact population exposes the
otherwise invisible geometry of the plateaux.

## 2. Exact Coordinate System

For every declared positive coprime row

```math
n=u+z,
\qquad
0<z<u,
\qquad
\gcd(n,u)=1,
\qquad
D=2^n-3^u>0,
\tag{PPA01-CD02.4}
```

retain the `PPA01-CDIR-01` identity, plateau, polynomial, native-word,
arithmetic, and carrier coordinates. In particular, preserve the canonical
word and bridge, $L^{\mathrm K}$, plateau heads and lengths, the complete
boundary support, and reconstructible witnesses.

The dense profile polynomial uses the manuscript's reverse residue indexing:

```math
v_r(L)=2^{\operatorname{ht}(L)-L_r^{\mathrm K}},
\qquad
\mathcal V_L(X)=\sum_{r=0}^{u-1}v_r(L)X^{u-1-r}.
\tag{PPA01-CD02.5}
```

### 2.1 Three nested finite margins

Put $K=\operatorname{plat}_{\mathrm K}(L)$ and
$g=\lceil u/K\rceil-1$. For each eligible nonzero bridge record

```math
\begin{aligned}
\Delta_Q(L)
&:=2^{n+1}\|Q_L^{\mathrm K}\|_1-3D\,3^g,\\
\Delta_H(L)
&:=2^{n+1}\bigl((K+1)2^{\operatorname{ht}(L)}-K\bigr)
   -3D\,3^g,\\
\Delta_K(L)
&:=2^{n+1}\bigl((K+1)2^{K-2}-K\bigr)
   -3D\,3^g.
\end{aligned}
\tag{PPA01-CD02.6}
```

Theorem 5.3 requires

```math
\Delta_Q(L)\le\Delta_H(L)\le\Delta_K(L),
\tag{PPA01-CD02.7}
```

and integral realizability requires all three to be positive. Record signed
integer margins, pass indicators, and the two envelope losses. The mechanical
zero bridge is a separate control and receives no theorem-eligible margin.

### 2.2 Plateau and native-word geometry

Record at least:

- $\operatorname{ht}(L)$, area, $\sigma(L)$,
  $\operatorname{chg}(L)$, and temporal rise;
- the Knight-ordered height vector, plateau heads, lengths, and values;
- $K$, $K/\sqrt u$, the boundary coefficient vector, support, signs,
  $\ell^1$ mass, and $\ell^\infty$ mass;
- boundary support pulled back through
  $e_t=u-1-(tz\bmod u)$, its cyclic spacings $(m_i)$, longest zero run,
  and excess over $\lceil u/K\rceil-1$;
- rooted zero-gap composition, cyclic binary run count, maximum zero run,
  and other explicitly defined native-order counts; and
- $\operatorname{EndRes}_D(L)$, its zero indicator, and
  $\gcd(D,\operatorname{EndRes}_D(L))$.

Report pooled distributions only alongside row-conditioned distributions.
Every extremum and every nonpositive margin retains its exact word, bridge,
profile, and boundary witness.

## 3. Sampling Registers

### 3.1 Uniform ambient register

At fixed coprime $(n,u)$, sample weight-$u$ binary words uniformly and apply
the canonical root. Coprimality makes every necklace primitive with orbit
size $n$, so uniform rooted words induce uniform canonical necklace samples.
Deduplicate canonical keys and report both attempted and accepted counts.

This register estimates the typical plateau scale. It is not expected to
populate the low-$K$ tail efficiently.

### 3.2 Low-$K$ critical-tail register

Use a declared, auditable proposal distribution that favors legal profiles
with $K$ near the finite thresholds $B(u)$ and the square-root scale. Record
the proposal law and all conditioning variables. Results from this register
are conditional or importance-weighted; they are never presented as uniform
word frequencies without a proved weight correction.

Construction failure is informative. If a proposed low-$K$ profile cannot
be inverted to a legal bridge, preserve the failure type rather than silently
resampling until success.

### 3.3 Arithmetic row register

For every sampled $u$ distinguish:

- near-critical rows with the least eligible $n>u\log_2 3$ after the
  coprimality adjustment;
- a declared small set of larger-$\delta=D/2^n$ controls; and
- any carrier-conditioned row selected by an exact external interface.

This prevents a pooled $K$ effect from concealing the strong dependence of
the direct margin on $\delta$.

## 4. Program Phases And Gates

### PPA-0 — Implementation and identity audit

Reuse the established legal iterator, canonical word reconstruction,
translation numerator, and Knight boundary implementation. Add focused tests
for population, unique encoding, boundary support, inverse reconstruction,
pulled support spacings, and all three exact margins.

**Stop:** any mismatch in word reconstruction, rational-Catalan population,
boundary support, boundary inverse, numerator evaluation, or margin nesting
blocks data collection.

### PPA-1 — Exact geometry baseline through $n=18$

Enumerate all $5{,}853$ canonical profiles on the $13$ positive coprime rows
through $n=18$. Preserve the rich profile record and rowwise distributions;
give $(15,8,7)$ a detailed summary.

**Purpose:** validate the coordinate layer, measure plateau↔word geometry,
and distinguish the direct boundary-mass gate from both coarser envelopes.
This phase makes no claim to test the Laurent-uniform lower bound.

**Outcome:** completed exactly on 2026-08-30 under the
[PPA-1 preregistration](../preregistrations/2026-08-30-PPA-p1-01.md). The
operational manifest is
[`PPA-p1-01_summary.md`](../../../../../working_data/plateau-polynomial-atlas/PPA-p1-01_summary.md).

### PPA-2 — Exact structural atlas through $n=25$

After PPA-1 review, extend the rich all-coprime atlas through $n=25$, for
$706{,}559$ cumulative profiles across $25$ rows. Its purpose remains exact
geometry, rare small-row extremizers, and row-conditioned word comparison.

**Entry gate:** PPA-1 completes exactly and its early-shard storage model is
audited. PPA-2 requires separate run authorization.

**Stop:** do not continue exhaustively through $n=26$--$30$ merely to add
population. That former scale route is inactive.

### PPA-3 — High-$u$ uniform pilot

Sample declared coprime rows in transition bands beginning near
$u\sim10^4$, then near $10^5$ and $10^6$ as cost permits. Pair near-critical
rows with larger-$\delta$ controls. Measure $K$, the three margins, and the
native-word coordinates under uniform canonical sampling.

Exact $u$ values, row pairs, attempts, accepted samples, seeds, resource
ceilings, and streaming cadence belong in a separate preregistration.

**Stop:** if uniform samples have $K$ far above both $B(u)$ and $\sqrt u$,
do not buy larger uniform panels merely to repeat trivial passage. Route the
question to PPA-4.

### PPA-4 — High-$u$ low-$K$ critical tail

Enter only with a validated legal low-$K$ proposal or conditioning method.
Sample around the first nontrivial $B(u)>3$ transition and later bands where
$B(u)$ is appreciably larger. Preserve proposal failures, acceptance rates,
and exact margins.

**Stop:** no tail frequency is inferred without a proved sampling weight.
If legality itself prevents the targeted plateau scale, preserve witnesses
and route that observation to theory before expanding numerically.

### PPA-5 — Carrier-fiber attrition

Join PPA-1 first to existing `BoundaryJet`/$\operatorname{CompFib}$ panels
contained within $n\le18$, beginning with $(15,8,7)$. For eligible nonzero
fiber members classify direct-margin survivors as whole-fiber exclusion,
partial attrition, or no attrition.

High-$u$ carrier conditioning requires a separately declared exact carrier
map. The census and uniform sample do not authorize carrier recomputation.

## 5. Controls And Witness Preservation

Every phase distinguishes:

- mechanical versus nonzero bridges;
- direct, height-envelope, and plateau-envelope margins;
- residue-order plateaux, pulled boundary gaps, and temporal word changes;
- ambient, low-$K$-conditioned, and carrier-conditioned populations;
- near-critical and larger-$\delta$ rows; and
- exact exclusions from small positive margins.

Required controls are the manuscript's $w=11101100$ example, the existing
$n\le18$ population totals, direct versus bridge-formula numerator equality,
and selected reconstructed XRS fibers when PPA-5 enters.

Preserve all nonpositive-margin words, rowwise least positive margins,
sharpest height/mass/gap witnesses, complete failure records, current
counters, sample seeds and proposal states, and provenance for reused data.

Every run streams accepted records and checkpoints, emits visible progress
at least every few seconds, runs detached under `screen`, and maintains a
compact operational manifest under
`working_data/plateau-polynomial-atlas/`. Exact operational details belong
in the run preregistration.

## 6. Interpretation And Stop Rules

The small exact atlas answers geometry questions even if every nonzero word
passes all three margins. Such an outcome is a null attrition outcome, not a
vacuous computation. Conversely, a direct-margin rejection with a passing
$K$ envelope identifies loss hidden by the manuscript's final displayed
bound but does not itself improve the theorem uniformly.

Stop interpretation on any invariant mismatch, endpoint-zero hit pending
independent audit, pooled-only trend, unweighted biased sample, or carrier
effect explained only by fiber size. Finite distributions do not extrapolate
to hypothetical cycles.

Routine outcomes remain in `working_data/` and the work ledger. Empirical or
theoretical promotion follows the repository thresholds; manuscript use
requires separate review and release-version handling.

## 7. Ownership And Current Gate

| Phase | Primary owner | Status |
|---|---|---|
| PPA-0 implementation audit | PPA | completed; focused tests passed |
| PPA-1 $n\le18$ baseline | PPA | completed exactly |
| PPA-2 $n\le25$ atlas | PPA | gated on PPA-1 review and new authorization |
| PPA-3 high-$u$ uniform | PPA | gated on sampled-run preregistration |
| PPA-4 low-$K$ tail | PPA with theory interface | gated on valid proposal law |
| PPA-5 carrier join | PPA with XRS interface | gated on audited exact join |

The current operational state is **PPA-1 complete, outcome review active**.
No later phase is authorized by this companion.
