# T3REV1 — Wave-3 strongest-prior and consequence audit

Reviewer: **T3REV1**, continuing independent nonauthor lineage.
Date: **2026-11-13 (America/Los_Angeles)**.
Task: read-only audit for growing complexity, uniformly growing selected
heights, and a supplied actual fixed-positive-precision endpoint.

**Audit disposition:** the route remains a research question, but its
baseline has strengthened since the earlier handoff. The narrow
quantitative recovery premise is now accepted, and the finite merger
recovery gate is accepted. A new rate law must receive separate verdicts
for mathematical correctness and for its claimed consequence.
No new candidate theorem or construction is assessed or authored here.

## 1. Inspected source cutoff

The local intake snapshots identify these upstream blobs:

| Source | Blob and relevant locators |
|---|---|
| Wave-3 board | d609f8cec35e603f066d0b041cfc599d094989fa; Current wave instructions and TOPAZ suggested start |
| Focused prior map | 51ef82b94a6c4b9f3e168462a5e5cc824a770f17; Wave 3 selection, common starting sources and comparison boundaries |
| OSI Merle comparison | b92806302e3d9a12473b5c61096dbb8c98073813; common context and OSI-C3 |
| Adopted SRRP | f36eecf763d32991081097ee330fc9e7aaafc5e5; common context and R1–R9 |
| Accepted AGATE/02 final packet | 062ff6ed5eb4b3466217e134bdeaa35f4fb4a3cc; Entries 13–15 |
| Accepted ONYX/02 final packet | 549638de0a944569da725c28a5a7045908b5e40a; §§12–15 |

The accepted TOPAZ/02 controls are reused at their existing exact proof
pins and T3REV1 receipts. In particular, the through-Entry-6 mathematical
source was blob 123043956c44b61b0e34978e5b23585f7795d4f5.
No frozen /02 body is changed.

OSI-C3 and SRRP have their stated adopted status. The wave-2 AGATE,
ONYX and TOPAZ results remain reviewed coordination candidates pending
canonical integration. Their mathematical licenses may be reused at
their actual scopes; reuse is not implicit canonical adoption.

## 2. The endpoint predicate that must remain fixed

For this audit, fixed positive normalized endpoint precision means
one actual native path with

```math
x\to\infty,\qquad y=T^n(x),\qquad
E_n(x)=|y-x|\le x^{1-\varepsilon},
\qquad \varepsilon>0\ \text{fixed}.
```

For nonzero error this is $\operatorname{Qual}(x;E_n)\ge\varepsilon$.
Exact return is included under the adopted infinite-precision convention.

This is stronger than $E_n/x\to0$, stronger than divergent bit precision,
and stronger than agreement of leading logarithmic heights.
The accepted wave-2 weak-return constructions do not pay this predicate.

Keep the original integer source, all intermediate states, the selected
time and endpoint, and the actual low source on the same witness.
Replacing the source by a convenient lift, changing the terminal cut,
or attaching a separately chosen recovery changes the object that
requires proof.

## 3. OSI-C3 is an immediate adverse control, at its exact quantifiers

OSI-C3 uses accelerated odd depth $k$, not maximal odd-run count,
binary fragment count or shortcut time. It gives

```math
p_j=\lceil j\lambda\rceil,\qquad
a_j=j\lambda-p_j,\qquad
\mathcal R_k=\sum_{j<k}2^{a_{\min,k}-a_j},
```

with exponents in $\{1,2\}$ and

```math
k/2<\mathcal R_k\le k,\qquad
\mathcal R_k/k\longrightarrow\frac1{2\ln2}.
```

For each fixed $k$, arbitrarily large native odd entrances realize
that exponent prefix, with actual harmonic occupancy tending to
$\mathcal R_k$. Sufficiently large lifts have distinct odd states.
The source explicitly uses a per-depth choice of lift to refute every
unrestricted bound $Ck^\beta$ with fixed $\beta<1$.

A candidate must therefore not assert generic sublinear harmonic
occupancy for distinct native prefixes, even in the restricted exponent
alphabet, without a genuinely additional condition.

The following limitations are equally important:

- the finite minimum $a_{\min,k}$ is not identically minus one;
- the native limit fixes $k$ before sending the entrance to infinity;
- no uniform convergence rate in $k$, prescribed entrance scale, cycle
  closure or fixed-positive-precision endpoint is supplied;
- the result is about an open odd prefix, not a circular mechanical
  word or an integer fixed cycle;
- occupancy, odd-run fractional length and arithmetic rank are
  different quantities.

Thus OSI-C3 does not itself refute an endpoint-conditioned occupancy
claim or decide the proposed $\sigma_r$ fraction upper rate. It does
force a proposed added hypothesis to be checked against the actual
native control, rather than dismissed as a merely homogeneous or
nonnative example.

## 4. What SRRP already controls before a new rate is used

### 4.1 Short horizons and the source scale

SRRP-R2.2 applies uniformly to every actual word in each fixed horizon

```math
n\le b\log_2x,\qquad b<\lambda/(\lambda-1).
```

It gives the stated polylogarithmic relative-error lower bound.
A supplied fixed-positive-precision endpoint must consequently satisfy
SRRP-R2.3:

```math
\liminf\frac n{\log_2x}\ge\frac{\lambda}{\lambda-1},
\qquad 0<x<2^n\quad\text{eventually}.
```

The latter is already the least-positive-representative condition for
the actual length-$n$ source-bit cylinder. Leastness is necessary,
not sufficient.

Positive full-word lifts with source height at least the word length,
and bounded-prefix modifications of that method, lie in the controlled
short-horizon regime. Another native, huge, sharp-profile or weak-return
example there needs a distinct behavioral conclusion to be scientifically
new for this wave. It does not become a fixed-positive-precision example.

### 4.2 First descent and minimum-rooted exact cycles

SRRP-R3 controls the entire first-descent prefix. A fixed-positive-
precision endpoint before or at first descent already requires its
displayed polynomial time lower bound. For an exact return rooted
at an actual minimum, R3.3 already gives a polynomial lower bound
in that minimum.

Therefore a supposed new exclusion of subpolynomial-time,
minimum-rooted exact cycles would be an already controlled case.
If the source is a different point of a hypothetical cycle, its size
and its relation to the actual minimum must be retained; those are
different normalizations.

### 4.3 Actual recovery and the meaning of “uniformly high”

Under the supplied precision predicate and $n=x^{o(1)}$, SRRP-R4
already provides an actually visited odd source

```math
m<\frac{2n(n+1)^\nu}{3c_{\mathrm W}}=x^{o(1)}
```

and the same-path recovery $y/m^A\to\infty$ for every fixed $A>0$.

This does not forbid that recovery. It also does not contradict mere
uniform numerical growth of the selected heights:
a low state relative to $x$ may still tend to infinity absolutely.

By contrast, a polynomial floor in $x$ over the whole actual observed
path would conflict with R4 in this time/precision domain.
A new claim using such a floor must identify whether it is already
assuming away the compulsory recovery.
A floor on only a selected window does not automatically cover the
remaining descent, a terminal halving segment or the original prefix.

SRRP-R1 is the exact finite resource behind this distinction:
the count defect, correction and endpoint ratio form one identity.
The harmonic alternative locates an actually visited odd source.
It does not permit choosing another eligible low integer, and it
cannot be counted again as a separate numerator or return budget.

## 5. Existing complexity floors and their changing parameters

For a fixed binary dictionary with an expanding period, SRRP-R6.4
already requires

```math
\liminf\frac{q_{\mathscr P}(w)}{\log_R\ln x}\ge1
```

on fixed-positive-precision families.
For pure odd/even runs the reference dictionary is $\{0,1\}$;
a complete alternating prefix's fragment count is determined by
its actual run decomposition. Merely proving that the count grows,
or restating this logarithmic-logarithmic scale, is not a new
precision consequence.

For all-contracting dictionaries, SRRP-R7 already gives the stronger
necessary order $q=\Omega(\ln x)$.
Its scope is distinct from the expanding case.

Two further limits prevent artificial globalization:

- SRRP-R8 explains why choosing the whole varying word as a new
  period either violates the relevant root/ceiling guard in the
  contracting near-return case or makes the constants vary with the
  word. A fixed bit-complete dictionary gives coverage, not a small
  description count.
- SRRP-R9 allows arbitrarily many complete contracting blocks with
  a proper terminal prefix. It does not allow arbitrary phase cuts.
  The latter language can cover every binary word, so transferring
  the constant relative gap to it is false.

Dictionary size, period coefficients, fragment count, odd depth and
shortcut duration must remain separate parameters. A changing dictionary
needs a separately licensed quantitative dependence, not notation that
hides it.

## 6. The stronger AGATE recovery floor is now active

The earlier HOLD in AGATE Entry 13 is historical. Entry 14 accepts
the narrow fixed-dictionary positive-integer premise QH and activates
the previously reviewed consumer. Entry 15 accepts that actual
source-activation and selection assembly.

The licensed premise has effective fixed-$W$ constants uniform in
the starting odd integer and piece cost:

```math
\ln(z+G_W)\le
\exp\!\left(C_W\frac{k+1}{\ln(k+2)}\right)\ln(m+G_W).
```

The scope is the audited integer fixed-dictionary route. It does
not certify arbitrary adaptive dictionaries or rational-denominator
extensions. No repeat audit of those unneeded deep results is called
for by the current route.

On one supplied subpolynomial-time power-precise return, the accepted
consumer retains the R4 low source and the last large odd source
before the selected endpoint. It does not replace the endpoint by
its possibly small odd part. The fixed binary decomposition converts
to at most $2q-1$ exponent pieces, and the growing last odd source
pays the represented-cycle stopping guard.

Writing $\mathcal R=\ln x/\ln(n+2)$, the resulting accepted floor is

```math
q\ge c\ln\mathcal R\,\ln\ln\mathcal R
\quad\text{eventually}.
```

At a fixed polylogarithmic horizon it gives

```math
q\ge c_{D,A}\ln\ln x\,\ln\ln\ln x.
```

A proposed new recovery-complexity consequence must compare against
this floor, not only the older fixed-count theorem.
The general $\mathcal R$-dependent expression need not dominate
SRRP-R6 in every subpolynomial horizon, and the all-contracting
R7 floor remains stronger in its domain. Retain the applicable
strongest prior rather than replacing every earlier bound with
one formula.

This accepted lower-complexity law does not supply a complexity
upper bound, forbid the recovery, or construct a precise return.

## 7. ONYX's accepted finite gate replaces a merely time-based boundary

The current strongest O3-K interface is ONYX §13, accepted in §14.
For the same paired sources, equal prefix counts, merger and selected
endpoint, use the exact rational prefix floor $V_*$ and the actual
total odd count $u$.

The finite hypotheses are

```math
u>0,\quad0<d\le1,\quad
|n\ln2-u\ln3|\ge d,\quad
|y-x|/x<d/4,\quad
V_*\ge2u/(3d).
```

The error comparison is strict; the floor comparison is inclusive.
They locate an actual odd source strictly after the merger and
identify one shared recovery. Exact return is included.
The rational choice
$|2^n-3^u|/\max(2^n,3^u)$ is a licensed defect lower bound.

The finite conclusion alone does not assert recovery beyond every
fixed power of the low source. The accepted polynomial-time corollary
has the explicit restrictions

```math
\nu\theta<\varepsilon,\qquad
(\nu+1)\theta<\delta,
```

and only gives $y/m^A\to\infty$ when
$A(\nu+1)\theta<1$. Those polynomial-time cases are already controlled
and cannot be presented as an untouched “long-time” alternative.

Conversely, failure of either sufficient gate is not a proof that
the low state lies before the merger or that later recovery is
impossible. The prefix floor discards positive affine offsets, and
a chosen defect lower bound may be weak. The residual task concerns
that actual attachment, not another copy of the common suffix budget.

ONYX's least-source and unit-lift five-run weak returns are now
accepted controls. Leastness plus actual relative closeness still
does not imply positive limiting normalized quality.
Their terminal halving segment is not necessarily a last even peak;
TOPAZ's peak-conditioned fraction formulas cannot be transferred
without the cut comparison.

## 8. Easy controls a new candidate must survive

| Proposed inference | Existing adverse control or prior |
|---|---|
| Distinct, large native odd prefixes have uniformly sublinear harmonic occupancy | OSI-C3's explicit balanced native prefix limits |
| Sharp coarse profile or an actual weak return is already a hard precise-return witness | TOPAZ/02 Entries 5–6, AGATE's critical profiles, and SRRP-R2 |
| Least native representative plus weak relative return gives fixed positive quality | Accepted ONYX/02 §8 least-source control |
| Growing-count relative balance at $\sigma_r$ forces all separators to be negligible | TOPAZ/02 Entry 6's uniformly high, actual weak-return rigidity counterexample |
| Each fixed selected entrance eventually grows, so the whole array has a uniform height floor | TOPAZ/02 Entry 4's moving collapse |
| Uniform numerical height growth removes the R4 recovery regime | R4's low source is small relative to $x$, not necessarily bounded |
| A new subpolynomial recovery lower bound need only beat the old fixed-count result | Accepted AGATE Entries 13–14 |
| Any non-subpolynomial attaining time is outside available merger localization | Accepted ONYX finite gate and its explicit polynomial corollary |
| A finite-horizon error lower bound controls the all-time minimum from below | SRRP.C4 gives the opposite ordering |
| Native entrance, rational closing root, grammar complexity and prime rank are interchangeable | The wave-3 prior map expressly leaves these translations as research obligations |

These controls refute only their specified overbroad statements.
They are not barriers to every return-conditioned estimate or every
new source/height correlation.

## 9. Separate proof review from consequence review

A candidate upper rate for maximal odd-run fractions may be
mathematically new and correct while leaving the target recovery
implication unchanged. Its statement must first declare the array,
cuts, uniform-height guard, constants and limit order exactly.

Its consequence then needs an independent argument answering:

- Which parameter of the supplied precise path is constrained beyond
  the strongest applicable SRRP/AGATE floor?
- Is the useful height relation to the original source, the actual
  low source, or a separately normalized run entrance?
- Does the result constrain the necessary recovery, or only guarantee
  one small local fraction somewhere in a growing list?
- Does a claimed counterfamily satisfy the actual precision predicate,
  or only the already-controlled weaker return?
- Which extra same-path correlation is used, and where is it proved?

An absence of a currently supplied bridge is an unresolved implication,
not a proof that no bridge can exist. Conversely, a native construction
that omits fixed positive normalized precision cannot refute a theorem
conditioned on that precision.

The wave's requested scientific disposition should therefore identify
whether a new result changes a recovery requirement, proves an exact
failure of a proposed transfer, or is best retained compactly as a
rate or scope control. Mathematical acceptance alone does not decide
that consequence classification.

## 10. Boundaries for later independent review

I remain an independent nonauthor. A later candidate will be reviewed
at its actual text and pin for both proof and claimed consequence.
Nothing in this audit is prospective acceptance of that candidate.

No repository, board or owned research file was edited. No numerical
research, formal checking, new construction or deep external-source
reaudit was performed. The work consists of reading accepted interfaces,
recording their exact guards, and identifying the comparisons they
already require.

