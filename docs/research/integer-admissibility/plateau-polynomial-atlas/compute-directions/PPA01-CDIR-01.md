# PPA01 Compute Direction 01 — Plateau And Boundary Atlas

Date: 2026-08-30

Status: frozen initial scale program; superseded before its first probe by
[`PPA01-CDIR-02`](./PPA01-CDIR-02.md), which separates small-row geometry
from high-$u$ bound-force sampling

Governing local strategy:
[`PPA Direction 01`](../directions/ppa-directions-01.md)

Theorem basis:
[manuscript v5](../../manuscript-v5/manuscript-review.md), especially the
boundary support identity, Theorem 5.3, Theorem 5.5, and Sections 7.1–7.2.
The first carrier join uses
[`XRS-R30`--`XRS-R31`](../../cross-row-structure/cross-row-structure-results.md)
for the exact boundary-jet and completion-fiber interface.

Finite evidence basis:
the
[exact legal bridge atlas through $n=18$](../../../../../working_data/space-scale-rigidity/ssr_qf01_n18_20260809_summary.md)
and the current
[carrier-atlas return](../../cross-row-structure/compute-returns/2026-08-28-XRS-ar0b-01.md).

Canonical notation:
[IA symbol glossary](../../ia-canonical-symbol-glossary.md).

## 1. Structural Question

The v5 support bound is expressed in a coordinate that is exact but visually
remote from the parity word:

```math
w
\longmapsto
L
\longmapsto
L^{\mathrm K}
\longmapsto
\mathcal V_L(X)
\longmapsto
Q_L^{\mathrm K}(X).
\tag{PPA01-CD01.1}
```

The boundary satisfies

```math
\#\operatorname{supp}Q_L^{\mathrm K}
=\operatorname{plat}_{\mathrm K}(L),
\tag{PPA01-CD01.2}
```

but the current theorem is pointwise. It does not show how plateau counts,
boundary mass, or complementary gaps are distributed over word space, nor
how the resulting necessary condition acts inside a candidate carrier.

PPA therefore asks:

```math
\boxed{
\begin{gathered}
\text{What plateau and boundary geometries occur on exact legal rows?}\\
\text{Where do the proved losses become sharp or strongly nonsharp?}\\
\text{Which carrier fibers are wholly, partly, or not at all removed?}
\end{gathered}}
\tag{PPA01-CD01.3}
```

The objective is a statistical and witness-preserving atlas, not a claim
that ambient frequencies describe hypothetical cycles.

## 2. Domain And Notation Crosswalk

For

```math
n=u+z,
\qquad
0<z<u,
\qquad
\gcd(n,u)=1,
\qquad
D=2^n-3^u>0,
\tag{PPA01-CD01.4}
```

let $\mathcal L_{u,z}$ be the exact canonical legal-bridge population. Its
expected necklace count is

```math
N_{u,z}=\frac1n\binom{n}{u}.
\tag{PPA01-CD01.5}
```

Every run must verify (PPA01-CD01.5) independently. The mechanical zero
bridge is retained as a control but is not passed through bounds whose
hypotheses require a nonzero bridge.

The canonical symbols used here correspond to the manuscript's local
notation as follows:

| Canonical PPA coordinate | Manuscript-v5 local coordinate |
|---|---|
| $\operatorname{ht}(L)$ | $M$ |
| $\operatorname{plat}_{\mathrm K}(L)$ | $K(L)$ |
| $v_r(L)$ | $d_r$ |
| $\mathcal V_L(X)$ | $V_L(X)$ |
| $Q_L^{\mathrm K}(X)$ | $Q_L(X)$ |

This crosswalk is confined to the coprime boundary-polynomial scope. It is
not a license to replace canonical symbols in other IA layers.

## 3. Exact Coordinate Types

### 3.1 Identity and reconstruction coordinates

Preserve for every profile:

- $(n,u,z,D)$, deterministic row ordinal, canonical rooted word, and bridge;
- the temporal bridge $L$ and Knight-ordered bridge $L^{\mathrm K}$;
- enough canonical encoding to reconstruct the word and verify unique
  enumeration; and
- source-atlas identifiers when a row is reproduced from existing data.

Hashes or aggregate counts without a reconstructible word and bridge are not
an adequate primary record.

### 3.2 Plateau geometry

Record exactly:

- $\operatorname{ht}(L)$;
- $\operatorname{Jump}_{\mathrm K}^{\mathrm{lin}}(L)$;
- $\operatorname{plat}_{\mathrm K}(L)$;
- the ordered plateau lengths and plateau values of $L^{\mathrm K}$;
- the support of $Q_L^{\mathrm K}$; and
- after pulling boundary support back to odd-phase order, the cyclic spacings
  $(m_i)$, their maximum zero run, and the excess over
  $\lceil u/\operatorname{plat}_{\mathrm K}(L)\rceil-1$.

The full compositions are required through the rich-atlas phase. A later
scale extension may retain only exact reconstructible witnesses plus scalar
summaries if its preregistration justifies the contraction.

### 3.3 Polynomial coordinates

Compute and preserve:

```math
v_r(L)=2^{\operatorname{ht}(L)-L_r^{\mathrm K}},
\qquad
\mathcal V_L(X)=\sum_{r=0}^{u-1}v_r(L)X^{u-1-r},
\tag{PPA01-CD01.6}
```

and

```math
Q_L^{\mathrm K}(X)
=\partial^{\mathrm K}\mathcal V_L(X)
=[(X-1)\mathcal V_L(X)]_{X^u=2}.
\tag{PPA01-CD01.7}
```

Store the signed coefficient vector, support, sign pattern,
$\|Q_L^{\mathrm K}\|_1$, $\|Q_L^{\mathrm K}\|_\infty$, and the inverse
reconstruction check. The primary consistency identity is (PPA01-CD01.2).

### 3.4 Bound-loss coordinates

For each eligible nonzero bridge retain the exact height slack

```math
s_{\mathrm{ht}}(L)
:=\operatorname{plat}_{\mathrm K}(L)-2-\operatorname{ht}(L)
\ge0,
\tag{PPA01-CD01.8}
```

the exact mass envelope

```math
B_{\mathrm{mass}}(L)
:=(\operatorname{plat}_{\mathrm K}(L)+1)
2^{\operatorname{ht}(L)}
-\operatorname{plat}_{\mathrm K}(L),
\tag{PPA01-CD01.9}
```

the plateau-only envelope

```math
B_K(L)
:=(K+1)2^{K-2}-K,
\qquad K=\operatorname{plat}_{\mathrm K}(L),
\tag{PPA01-CD01.10}
```

and the two exact losses

```math
B_{\mathrm{mass}}(L)-\|Q_L^{\mathrm K}\|_1,
\qquad
B_K(L)-B_{\mathrm{mass}}(L).
\tag{PPA01-CD01.11}
```

The direct finite plateau inequality is tested without floating point. Put
$K=\operatorname{plat}_{\mathrm K}(L)$ and define

```math
\Delta_{\mathrm{pl}}(L)
:=
2^{n+1}\|Q_L^{\mathrm K}\|_1
-3D\,3^{\lceil u/K\rceil-1}.
\tag{PPA01-CD01.12}
```

Every integrally realizable bridge must satisfy
$\Delta_{\mathrm{pl}}(L)>0$. Record the signed integer margin, not merely a
Boolean. Also retain the corresponding envelope-only margin so that loss in
the actual boundary mass can be separated from the height-aware and
plateau-only steps in Theorem 5.3.

### 3.5 Word-native controls

Record cyclic parity-run lengths, zero-gap composition, $\operatorname{chg}(L)$,
and temporal support size $\sigma(L)$. Any descent or $m$-cycle statistic may
enter only after its native-order definition and rooting convention are
fixed and independently tested. Correlation is to be reported in both raw
and row-conditioned form; pooled correlations alone are inadmissible.

### 3.6 Arithmetic labels

Retain $\operatorname{EndRes}_D(L)$, its zero indicator, and
$\gcd(D,\operatorname{EndRes}_D(L))$. Endpoint zero is audited independently
from plateau attrition. No bridge passing (PPA01-CD01.12) is labeled
realizable unless the exact realizability criterion is separately certified.

### 3.7 Carrier-fiber coordinates

The first join target is the existing `BoundaryJet` carrier and its
$\operatorname{CompFib}$ fibers. For each declared fiber $F$, let $F^*$ be
the nonzero members to which the finite plateau theorem applies, and record

```math
F^{+}_{\mathrm{pl}}
:=\{L\in F^*:\Delta_{\mathrm{pl}}(L)>0\}.
\tag{PPA01-CD01.13}
```

For nonempty $F^*$, classify the plateau condition as:

- **whole-fiber exclusion** if $F^{+}_{\mathrm{pl}}=\varnothing$;
- **partial attrition** if $0<\#F^{+}_{\mathrm{pl}}<\#F^*$; or
- **no attrition** if $F^{+}_{\mathrm{pl}}=F^*$.

Preserve fiber size, survivor count, the full conditional distribution of
$K$, the least positive and greatest nonpositive margins, and reconstructible
boundary witnesses. A later carrier may be joined only through an exact,
named carrier map; informal similarity classes are not eligible.

## 4. Statistical Panels

The atlas must support at least the following exact rowwise summaries:

1. the distribution of $K$ and $K/\sqrt u$, with counts and quantiles;
2. joint distributions of $K$, height, boundary mass, and both bound slacks;
3. actual complementary-gap maxima versus the pigeonhole lower bound;
4. support-location and sign-pattern frequencies in residue and temporal
   order;
5. row-conditioned relations between plateau geometry and native word
   features;
6. counts and rates of direct and envelope-only plateau exclusions; and
7. whole-fiber, partial, and null attrition for every joined carrier panel.

Every extremum and sparse cell retains witnesses. Visualizations are
secondary derivatives of the exact tables. If produced, they use the
repository's Bokeh research-plot rules and have a standalone generator.

## 5. Program Phases And Gates

### PPA-0 — Implementation and identity audit

Reuse the established canonical legal iterator and boundary-profile
conversion rather than creating a second mathematical implementation by
copy. Add focused tests for population, unique canonical encoding, boundary
support, inverse reconstruction, integer inequality evaluation, and the
manuscript's displayed profile example.

**Entry gate:** an approved local preregistration describing the concrete
schema, paths, commands, streaming cadence, and resource ceiling.

**Stop:** any mismatch in word reconstruction, row population, support
identity, boundary inverse, or direct arithmetic evaluation blocks all scale
work.

### PPA-1 — Existing-atlas reproduction through $n=18$

Recompute PPA coordinates over all positive coprime rows through $n=18$ and
cross-check the $5{,}853$ expected profiles against the existing atlas. Give
$(15,8,7)$ a detailed row report; it contains $429$ canonical legal profiles,
including the mechanical control.

**Purpose:** validate the new coordinate layer against durable prior data and
obtain the first complete plateau distributions without a large run.

**Stop:** do not overwrite the prior atlas. Any identity mismatch is
preserved as a witness and resolved before PPA-2.

### PPA-2 — Rich exact atlas through $n=25$

Extend the same all-coprime census through $n=25$. The projected cumulative
population is $706{,}559$ profiles across $25$ rows. Preserve the full rich
coordinate record defined in Section 3.

**Entry gate:** PPA-1 completes exactly, the row record is streaming and
restartable, and the preregistered storage projection is confirmed by an
early completed shard.

**Stop:** schema changes after launch create a new versioned output rather
than an in-place rewrite. Completion alone does not authorize a larger cap.

### PPA-3 — Scale checkpoint through $n=28$

After reviewing PPA-2 information density, extend to at most $n=28$ if the
larger rows answer a declared scaling or extremal question. The projected
cumulative population is $4{,}646{,}114$ profiles across $31$ rows.

**Entry gate:** a new or amended preregistration fixes whether records remain
rich or use a lossless compact split between scalar rows and retained
witnesses.

**Stop:** if PPA-2 already stabilizes the declared distributions and no
extremal witness moves, record that fact instead of scaling by default.

### PPA-4 — Separate $n=29,30$ expansion

Treat the final proposed extension as a separate, row-sharded run. The
cumulative population through $n=30$ is $16{,}635{,}209$ profiles across
$36$ rows; most of the increase occurs at $n=29$.

**Entry gate:** PPA-3 review identifies a concrete unresolved statistic,
the larger storage model is audited, and the user separately authorizes the
expansion.

**Stop:** no automatic escalation from $n=28$. Preserve row-complete partial
outputs if the expansion is stopped.

### PPA-5 — Carrier-fiber attrition

Join the plateau atlas to existing carrier data first on the carrier panels
contained within $n\le18$, beginning with $(15,8,7)$. Report
(PPA01-CD01.13) per fiber
and determine whether the plateau constraint acts only wordwise or deletes
complete carrier classes. Larger carrier panels are selected only after this
join demonstrates a nontrivial question.

**Entry gate:** a versioned, exact carrier key and independently audited join
cardinality. The census does not authorize recomputation of carrier data.

**Stop:** if every nonzero word passes the plateau inequality, report a null
attrition outcome and retain the conditional slack distributions. Do not
manufacture a sharper carrier claim from correlation alone.

## 6. Controls

Every eligible phase must distinguish:

- the mechanical zero bridge from nonzero bridges;
- ambient legal words from integrally realizable words;
- the direct boundary-mass inequality from its coarser mass envelope;
- residue-ordered plateaux from temporal/native word changes;
- pooled trends from row-conditioned trends;
- endpoint zero from generic endpoint residues;
- census profiles from independently defined carrier fibers; and
- exact exclusions from near-boundary positive margins.

Required positive controls are the manuscript's displayed
$w=11101100$ profile-boundary example, the exact $n\le18$ atlas totals, and
selected reconstructed carrier fibers from the current XRS return. Required
negative controls include deliberately noncanonical rotations and corrupted
boundary vectors in focused tests; these are test fixtures, not probe rows.

## 7. Witness Preservation And Streaming

Preserve:

- every excluded word with its full bridge, profile, boundary, and signed
  margin;
- the least positive margins and sharpest height/mass/gap witnesses per row;
- every support-identity or reconstruction failure before stopping;
- exact row counters and accepted-record counters during execution;
- carrier keys and both endpoint words for every extremal fiber; and
- provenance linking reused $n\le18$ and carrier records to their original
  artifacts.

Concrete probes must follow repository probe rules: detached execution,
frequent visible progress, append-only or equivalently durable streaming
records, resumable row boundaries, combined logs, and a compact operational
manifest under `working_data/plateau-polynomial-atlas/`. Exact commands,
session names, schemas, checkpoint cadence, and resource ceilings belong in
the concrete preregistration.

## 8. Interpretation And Promotion Gates

A completed phase has a probe outcome. Routine tables, distributions, plots,
and null exclusions remain in `working_data/` and receive one compact factual
work-ledger entry for the completed round.

Promotion to an empirical result requires a reviewed, durable structural
constraint that future theory work needs and an explicit finite-domain
boundary. Theorem-level promotion requires the repository's exceptional
certificate threshold. No finite histogram, absence of a zero endpoint, or
apparent asymptotic trend is promoted by scale alone.

The following are immediate stops for interpretation:

- a zero endpoint, which triggers an independent exact audit;
- disagreement between equivalent coordinate constructions;
- a trend visible only after pooling unlike rows;
- an apparent carrier effect caused by fiber-size weighting; or
- a proposed manuscript claim that extrapolates beyond the computed domain.

## 9. Ownership And Current Gate

| Phase | Primary owner | Required interface |
|---|---|---|
| PPA-0 implementation audit | PPA | existing bridge iterator and boundary converter |
| PPA-1 $n\le18$ reproduction | PPA | SSR exact atlas |
| PPA-2 $n\le25$ rich census | PPA | validated PPA-1 schema |
| PPA-3 $n\le28$ checkpoint | PPA | reviewed PPA-2 outcome |
| PPA-4 $n=29,30$ expansion | PPA | separately authorized scale question |
| PPA-5 carrier join | PPA with XRS data interface | exact `BoundaryJet` key |

The current operational state is **program accepted, compute idle**. The next
eligible artifact is a workspace-local preregistration for PPA-0 through
PPA-2. This companion does not authorize its creation, implementation, or
launch beyond the user's separate instruction.
