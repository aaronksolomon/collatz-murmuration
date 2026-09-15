# $\rho$ Local-Ladder Work

Date started: 2026-07-14  
Status: active append-only work ledger

This is the active successor to
[`../rho-cascade/rho-monodromy-work.md`](../rho-cascade/rho-monodromy-work.md).
The monodromy ledger
records the route through column-floor conjugation, constant block slope, the
cyclic Green formula, forcing-profile audits, and the first plateau-selector
panel.  This ledger begins after those reductions.

Append new work as sequentially numbered entries at EOF.  Do not rewrite
earlier entries to reconcile later findings.  Promote stable exact results to
[`rho-local-ladder-results-v3.md`](./rho-local-ladder-results-v3.md), and keep
the current research queue in
[`rho-ll-directions.md`](./rho-ll-directions.md).

Every probe used here must stream progress and durable partial results, run
detached under `screen`, and have a cross-linked summary in `working_data/`
as specified by `AGENTS.md`.

## Seed Context

The RLL conjecture concerns the fixed-row minimum translation numerator

```math
R(g)=\min_iF_i(g)
```

on primitive cyclic gap words.  It is a structural layer in the IA program.
The canonical larger context is
[`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/integer-admissibility-directions.md):
IA first retains an original potential admissible word, measures its
AB-relative floor loss, and seeks an entrance classification; RLL then helps
describe or close the return/contact/affine family into which that original
word has been placed.  The ladder move compares words in a row and is not
required to preserve integer divisibility at each move.  No entry in this
ledger should treat an RLL ascent path as a path of integer-admissible words
or as an immediate cycle-exclusion argument.

For a plateau-optimized mixed zero-return pair $(q,r)$, the exact target is

```math
A_q-2A_r>0.
```

In terminal-full geometry this now has two complementary exact forms.

Barrier form:

```math
\frac{A_q-2A_r}{B}
=
\sum_{\Delta_t=2}\theta^t2^{h_t-1}
-
\sum_{\substack{\Delta_t=0\\0<t<u}}\theta^t.
```

Monodromy form:

```math
Y_{j+1}=aY_j+C_j,
\qquad
C_j=\sum_t\kappa_t2^{-h_{j,t}},
```

where both the cyclic Green weights and the internal block kernel are
positive.  Under $\Gamma_j>0$, the strong target is

```math
\mathcal R_j>\Theta(a,H,N).
```

The larger selector panel established only empirical evidence:

```text
optimized Gamma-positive edges = 150
distributed Green successes = 150/150
predecessor-dominance successes = 148/150
```

Thus the current proof debt is distributed selector-forced repayment, not
unconditional predecessor dominance.

## Entry 1: Direction Reset After The Monodromy Review

An external synthesis of the monodromy ledger and v3 results proposed a
useful reorganization.  The following items survive direct checking.

### Exact promotions

1. **Common baseline-tail kernel.**  Since the column-floor baseline is
   $m$-periodic and $\tau=md$, all aligned $\tau$-blocks have the same baseline
   tail.  The former empirical identity is therefore proved, and the block
   translations differ only through their height arrays.
2. **Terminal-full height repayment.**  The barrier formula collapses to
   positive active-height contributions minus explicit zero-return debts.
3. **Orbit-density criterion.**  If an orbit has $p$ active phases, then
   $H=2p/N$ and
   $\Gamma>0\Longleftrightarrow2p+d\log_2\lambda>N$.

These are recorded as R31–R33 in the v3 results file.

### Main accepted proof direction

Use the full family of plateau-selector inequalities as generators.  Search
for an exact nonnegative combination yielding either $A_q-2A_r$ or the Green
margin.  The preferred common basis is the separable positive-kernel height
array

```math
U_{j,t}=2^{-h_{j,t}},
\qquad
K\otimes\kappa.
```

The first computational task is an exact low-order certificate search on
legal profiles, with the broader rational abstract cone retained as a
falsification control.

### Secondary accepted directions

- Minimize exact slack at fixed return skeleton to test whether terminal-full
  or a finite $\{0,1,2\}$ defect family is canonically extremal.
- Classify the exact nonpositive-$\Gamma$ region rather than prove the stronger
  $H\ge1$ statement.
- Run a short exact exchange-convexity diagnostic and stop if small
  counterexamples rule out a clean framework.
- Separate geometry-universe identities from legal-word-universe theorem
  evidence in every probe summary.

### Demoted or rejected as organizing routes

- Unconditional or immediate-predecessor dominance is too strong.
- Support-only repayment loses necessary height information.
- Terminal-full extremality is not yet proved and may not be assumed.
- Residue preservation along ladder moves is not an RLL obligation.  RLL is a
  structural comparison layer for potential admissible words; arithmetic
  filters remain attached to the original IA candidate.

### Next entry target

Specify a finite exact basis for selector gaps and the target on the smallest
legal terminal-full $N=4$ profiles, then determine whether a stable dual
certificate exists.  Any implementation must be designed as a streaming,
detached probe before it is run.

## Entry 2: Discrete and Ordinal Convexity Exploration

This entry summarizes the complete computation round; intermediate runs were
kept in `working_data/local_ladder/` rather than entered separately here.

The first exact panel audited every positive-denominator fixed-sum simplex
with $u+z\le12$.  Additive M-concavity of $R$, M-concavity of $\log R$, and
the corresponding additive and product inequalities on forced predecessor
counterflows all fail.  They had respectively $291{,}537$, $318{,}402$,
$212{,}528$, and $232{,}370$ failures.  Each numerical claim already fails
with both inputs primitive and mixed zero-return, so numerical discrete
concavity is not an RLL mechanism.

The order-only condition for

```math
x'=x-e_i+e_j,
\qquad
y'=y+e_i-e_j
```

was

```math
R(x')>R(x)
\quad\text{or}\quad
R(y')>R(y)
\quad\text{or}\quad
\bigl(R(x')=R(x)\text{ and }R(y')=R(y)\bigr).
```

Strong, weak, and forced-predecessor ordinal exchange all fail globally in
the same exact panel, with $3{,}390$, $75$, and $19{,}037$ failures.  On pairs
where both words are primitive mixed zero-return, the small panel had no
strong or weak failures but had $150$ forced-predecessor failures.

Large near-critical noncoprime rows separate the two surviving conditional
forms.  At total lengths $52,102,204,406,812$, strong ordinal exchange failed
on $656$ of $5{,}092$ exact sampled-donor obligations.  Weak exchange survived
all $1{,}280$ sampled pairs, and the plateau-selected single-word move
improved on all $320$ sampled words.

The final adversarial panel stressed weak exchange using near-$R$ ranks, both
$R$-tails, opposite tails, relative cyclic alignments, random controls, and
prior strong-failure witnesses and their valid one-exchange neighbors.  Every
one of $10{,}846$ adversarially selected primitive mixed pairs had a successful
reciprocal exchange.  An exhaustive audit of the hardest pair in each row and
its two neighboring alignments also found no failure.  The thinnest success
set was at $(u,z)=(256,150)$, where exactly $198$ of $9{,}702$ eligible
exchanges succeeded, giving density $1/49$; the neighboring alignments had
densities $10/64$ and $84/2601$.

The $1/49$ pair is also quantitatively AB-like.  After optimal rotation:

| AB proximity statistic | $x$ | $y$ |
|---|---:|---:|
| gap Hamming distance | $4/256$ | $4/256$ |
| gap $L^1$ distance / unit transfers | $4/2$ | $4/2$ |
| centered-walk width (AB: $127/128$) | $253/128$ | $255/128$ |
| AB-valid one-runs | $148/150$ | $147/149$ |
| expanded-bit Hamming distance | $74/406$ | $44/406$ |

The pair has $99$ donor and $98$ recipient coordinates.  Exactly $198$ of
the $99\cdot98$ exchanges succeed—$130$ by improving $x$, $68$ by improving
$y$, with no overlaps or double equalities—so its density reduces to $1/49$.
This is a statistic of this pair, not a row-wide or asymptotic law.

Round observations:

- standard numerical convexity, global ordinal convexity, forced-predecessor
  ordinal convexity, and conditional strong ordinal convexity were falsified
  by the panels above;
- conditional weak ordinal exchange had zero failures in the stated panels;
  the primitive-mixed subset is not exchange closed, so this is not a test of
  standard ordinal concavity on an exchange-closed domain;
- the plateau-selected move had zero failures on the $320$ sampled primitive
  mixed words in the large-row panel.

Artifacts:

- [`exact numerical and ordinal panel`](../../../working_data/local_ladder/rll_ordinal_exchange_max12_20260714.md);
- [`large-row conditional panel`](../../../working_data/local_ladder/rll_ordinal_large_n_20260714.md);
- [`adversarial weak-exchange panel`](../../../working_data/local_ladder/rll_ordinal_adversarial_20260714.md);
- [`hard-pair neighboring-alignment audit`](../../../working_data/local_ladder/rll_ordinal_hard_neighbors_20260714.md).

## Entry 3: Exact $N=4$ Selector-Cone Obstruction

The first selector-duality computation used all three legal terminal-full
$N=4$ presentations from the exact census.  For each profile it expanded
$X_q-2X_r$ and the four simultaneous-return selector gaps

```math
L_s=X_q-X_{q+s},
\qquad
U_s=X_{r+s}-X_r,
\qquad
s\in\{2,4\},
```

in the exact positive-forcing basis $U_i=2^{-h_i}$.  Two cones were tested:
independent site forcing and forcing tied across sites of equal realized
height.

Both cones are exactly infeasible in all three presentations.  The common
dual functional selects the half-integral height classes, has nonnegative
coordinates, annihilates all four selector generators, and pairs with the
target as

```math
-\frac{2\sqrt2}{23}<0.
```

The realized legal profile nevertheless has

```math
X_q-2X_r=\frac{353725}{770431}>0,
```

with selector gaps

```math
\left(
\frac{2424}{33497},
\frac{1698}{33497},
\frac{280}{817},
\frac{2}{817}
\right).
```

Thus selector gaps plus coordinatewise positivity do not yield the target,
even after equal-height tying.  The obstruction belongs to the broader
forcing cone and does not contradict repayment on the legal specialization;
any stronger certificate at this order must use relations between distinct
height values or equivalent terminal-full realizability constraints.

Artifacts:

- [`exact audit summary`](../../../working_data/local_ladder/rll_selector_duality_n4_20260714.md);
- [`streaming cone rows`](../../../working_data/local_ladder/rll_selector_duality_n4_20260714.csv);
- [`detached run log`](../../../working_data/local_ladder/rll_selector_duality_n4_20260714.log).

## Entry 4: Push 1 — Conditional Transport Interpretation Of Weak Exchange

Status: external theoretical synthesis; the deductions below are conditional
on an endpoint weak-exchange statement and are not new proved RLL results.

The convexity failures separate numerical exchange structure from an
order-only transport structure.  Standard M-concavity, log-M-concavity,
forced-predecessor exchange, and donorwise strong ordinal exchange are already
falsified.  The surviving empirical statement has the weaker form that some
discrepancy-reducing transfer is not bad for both members of a pair.

Let $b$ be a balanced mechanical maximizer in the row and let $x$ be
nonbalanced.  For coordinates with $x_i>b_i$ and $x_j<b_j$, set

```math
x'=x-e_i+e_j,
\qquad
b'=b+e_i-e_j.
```

If weak ordinal exchange holds for the endpoint pair $(x,b)$, then its
alternative $R(b')>R(b)$ is impossible by global maximality of $b$.
Consequently,

```math
R(x')\ge R(x),
\qquad
\lVert x'-b\rVert_1=\lVert x-b\rVert_1-2.
```

This gives a conditional endpoint-transport lemma: availability of endpoint
weak exchange at every iterate produces a nondecreasing path to $b$ of length
$\lVert x-b\rVert_1/2$.  When the endpoint value is strictly larger, at least
one step on that path is strict.  This statement is weaker than RLL because
the first step can be neutral or nonadjacent and need not be the
plateau-selected predecessor transfer.

The equality case naturally defines a neutral-exchange graph,

```math
x\sim_0x'
\quad\Longleftrightarrow\quad
x'=x-e_i+e_j
\text{ and }
R(x')=R(x).
```

Under endpoint transport, strict ascent can fail at a step only through a
neutral edge for both endpoint-pair members.  Thus the logical residue is the
structure of neutral components and their exits, not a missing numerical
concavity inequality.  Rotation, imprimitive descent, and plateau-tie
families are distinct possible sources of such neutrality; no classification
is asserted here.

Nonclosure of the primitive mixed domain does not by itself invalidate this
conditional transport mechanism.  A transfer that exits into the balanced,
zero-free, coprime, imprimitive, or another already closed stratum can be
treated as termination in a stratified state space rather than as failure of
an induction confined to the unresolved stratum.

Finally, cyclic symmetry supplies a plausible explanation for the mismatch
with ordinary rooted-vector convexity.  The $1/49$ hard pair consists of two
words each only two unit transfers from a suitable balanced rotation, yet in
their adverse relative rooting they expose $99$ donor and $98$ recipient
coordinates.  This supports a quotient-space interpretation: individual
distance to the balanced necklace can be small while rooted coordinatewise
distance between two representatives is large.  The exact success count
$198=2\cdot99$ is suggestive of sparse cyclic transport structure, but its
degree or offset organization has not been computed and is not claimed.

## Entry 5: Push 2 — Canonical AB-Defect Convexity And Root Competition

Status: external theoretical synthesis.  The displayed algebraic identities
follow directly from the rooted numerator formula once the canonical-root
inequalities hold.  The classifications and exchange expectations are
proposed interpretations, not proved global RLL statements.

Canonical rooting does not automatically restore M-concavity of $R$: the
root selector is piecewise defined and can jump after an exchange.  Two roots
must also be distinguished.  The $\rho$-minimizing root realizes $R(g)$ but
need not obey the AB prefix floor.  The canonical AB-floor root is the
deterministically tie-broken choice

```math
r\in\arg\min_{S_i=\max S}F_i,
```

for which

```math
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor
```

at every phase.  The two roots need not coincide; their competition is a
separate component of floor loss.

### Exact canonical floor-defect coordinates

Define the nonnegative bridge and mechanical weights

```math
L_t=\left\lfloor\frac{tz}{u}\right\rfloor-P_r(t),
\qquad
c_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
0\le t<u,
```

with $L_0=L_u=0$, and set

```math
M_{u,z}=\sum_{t=0}^{u-1}c_t.
```

The balanced mechanical endpoint has $L_t=0$ throughout.  Substitution into
the rooted numerator gives the exact identities

```math
F_r(g)=\sum_{t=0}^{u-1}c_t2^{-L_t},
```

and

```math
M_{u,z}-F_r(g)
=
\sum_{t=0}^{u-1}c_t\left(1-2^{-L_t}\right).
```

Thus $F_r$ is separable discrete convex in the defect heights because

```math
c_t2^{-(k+2)}-2c_t2^{-(k+1)}+c_t2^{-k}
=c_t2^{-k-2}>0.
```

Equivalently, the canonical AB-floor loss is separable discrete concave, with
marginal loss

```math
\mathcal D_{\mathrm{AB}}(L+e_t)-\mathcal D_{\mathrm{AB}}(L)
=c_t2^{-L_t-1}.
```

Opening a new defect at phase $t$ costs $c_t/2$, whereas successive units at
that phase cost $c_t/4,c_t/8,\ldots$.  For comparable total defect, broad
shallow support is therefore more expensive than concentrated height,
subject to the strongly nonuniform phase weights.

### Exact separation of floor loss and root competition

Since $R(g)\le F_r(g)\le M_{u,z}$,

```math
M_{u,z}-R(g)
=
\underbrace{M_{u,z}-F_r(g)}_{\text{canonical AB-floor loss}}
+
\underbrace{F_r(g)-R(g)}_{\text{root-competition loss}}.
```

This separates words whose canonical AB presentation has already lost
substantial floor value from words that remain close in that presentation but
have a substantially lower competing rotation.  A genuinely dangerous word
must keep both summands small.

The floor-loss term gives immediate support bounds.  If $L_t>0$ on a set
$I$, then

```math
M_{u,z}-F_r(g)\ge\frac12\sum_{t\in I}c_t.
```

More generally, if $L_t\ge h$ on $I$, then

```math
M_{u,z}-F_r(g)
\ge
\left(1-2^{-h}\right)\sum_{t\in I}c_t.
```

Writing $B=3^{u-1}$ and $\lambda=2^{u+z}/3^u$,

```math
\frac{c_t}{B}
=
\lambda^{t/u}2^{-\{tz/u\}},
\qquad
\frac12\lambda^{t/u}<\frac{c_t}{B}\le\lambda^{t/u}.
```

Hence, in near-critical rows, weighted support duration is already a
factor-two proxy for canonical AB loss.  First-loss phase alone is not
decisive; duration, weighted support, height, area, and excursion count retain
the quantitative information.

### Paired floor and ceiling defects in the RLL slack

For the optimized lower root $q$, define

```math
U_t=P_q(t)-\left\lceil\frac{tz}{u}\right\rceil\ge0,
\qquad
\chi_t=\left\lceil\frac{tz}{u}\right\rceil
-\left\lfloor\frac{tz}{u}\right\rfloor\in\{0,1\}.
```

Then the extremal separation and the lower-root weights are

```math
\Delta_t=P_q(t)-P_r(t)=\chi_t+U_t+L_t,
\qquad
W_t=c_t2^{-L_t}.
```

The exact extremal-pair identity therefore becomes

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}
c_t\left(2^{\chi_t+U_t}-2^{1-L_t}\right).
```

This is an AB-relative normal form for local-ladder slack.  At a nonlattice
phase, $\chi_t=1$ and $U_t=L_t=0$ gives a neutral contribution.  At a lattice
phase, $\chi_t=0$ and $U_t=L_t=0$ gives the debt $-c_t$.  Increasing $U_t$
raises the positive term exponentially, while increasing $L_t$ attenuates
the negative term.  The coprime case has no internal lattice phase and hence
no true simultaneous-contact debt.  The noncoprime hard families are those
that retain repeated lattice contacts while both canonical bridges remain on
their AB boundaries.

### Resulting family hierarchy

The paired bridges $(L,U)$ and the root-competition loss distinguish four
regimes:

1. **Rapid floor loss:** large weighted support or height in $L$ already
   forces a large endpoint deficit.
2. **Floor-close, ceiling-divergent:** $L$ is small but $U$ supplies large
   positive ladder slack.
3. **AB-like but rotationally unstable:** the bridges can be small while
   $F_r-R$ is large because a competing root falls lower.
4. **Dual-AB-like and root-stable:** both bridges are sparse and small, both
   endpoint-loss summands are small, and repeated simultaneous lattice
   contacts survive.  This is the residue in which the zero-return and
   monodromy machinery is genuinely needed.  Terminal-full systems appear to
   lie deep in this class, but no universal identification is asserted.

### Canonical-root exchange geometry and recorded recommendation

The completed convexity panel did not test the full quotient operation unless
it canonicalized each input, exchanged canonical coordinates, and then
canonicalized both outputs again.  Post-hoc optimal alignment of a hard pair
is not equivalent.  Three claims remain distinct:

- full numerical M-concavity of $R$ remains unlikely because minima and root
  switching are intrinsic;
- within a fixed-root chamber, $F_r(L)=\sum_tc_t2^{-L_t}$ has exact separable
  convexity, and a gap transfer changes $L$ by an interval indicator;
- weak ordinal exchange after canonicalization remains a quotient-space
  hypothesis rather than standard ordinal concavity, because the canonical
  representative set need not be exchange closed.

The computation recommended by this push is a canonical-root exchange panel
using the deterministic optimized upper-plateau root.  For each exchange it
should retain:

- whether the root stays fixed, switches within the same maximum plateau, or
  switches plateau;
- numerical and ordinal exchange outcomes;
- changes in $M-F_r$, $F_r-R$, and $M-R$;
- the interval change and support, weighted area, maximum height, and
  excursion count of $L$;
- the corresponding ceiling-defect statistics for $U$.

The principal diagnostic separation is fixed-root failure versus root-switch
failure.  A focused subpanel should restrict to AB-directed transfers that
reduce distance to the canonical mechanical word, the weighted linear defect
$\sum_tc_tL_t$, or the exact loss $M-F_r$.  The associated concepts are best
described as canonical-root exchange geometry or necklace-quotient ordinal
exchange, not as conventional M-concavity of $R$.

## Entry 6: Push 3 — Lossless Canonical Rooting For Integer Admissibility

Status: exact proposition derived from the established adjacent-root
recurrence and AB-floor rooting.  This narrows the arithmetic IA domain; it
does not turn RLL itself into a direct cycle-exclusion theorem.

Let $g$ be a cyclic gap word with

```math
D=2^{u+z}-3^u>0,
```

and let $F_i$ be its translation numerator when rooted at the $i$-th one-bit.
The adjacent-root recurrence is

```math
2^{g_i+1}F_{i+1}=3F_i+D.
```

Then the following condition is independent of the chosen root:

```math
g\text{ realizes its associated positive odd cycle}
\quad\Longleftrightarrow\quad
D\mid F_i
\text{ for one, equivalently every, root }i.
```

The forward implication follows from the rooted fixed-point equation:

```math
2^{u+z}x_i=3^ux_i+F_i
\quad\Longrightarrow\quad
F_i=Dx_i.
```

Conversely, suppose $F_i=Dx_i$.  Since $D$ is odd, the adjacent recurrence
and $\gcd(D,2^{g_i+1})=1$ imply $D\mid F_{i+1}$; iteration propagates
divisibility around the necklace.  Every $F_j$ is odd: its first rooted term
is $3^{u-1}$ and all later terms are even.  Hence every $x_j=F_j/D$ is a
positive odd integer.  Dividing the recurrence by $D$ gives

```math
3x_i+1=2^{g_i+1}x_{i+1}.
```

Because $x_{i+1}$ is odd,

```math
v_2(3x_i+1)=g_i+1,
```

so the prescribed zero gap is realized exactly at every step.  Thus checking
one root supplies both integrality and the required parity itinerary.

### Canonical AB rooting is arithmetically lossless

Choose any deterministic canonical root among the maximum-walk roots,

```math
r_{\mathrm{AB}}(g)\in\arg\max_iS_i.
```

Every such root obeys

```math
P_{r_{\mathrm{AB}}}(t)
\le
\left\lfloor\frac{tz}{u}\right\rfloor.
```

The existing tie-break

```math
r\in\arg\min_{S_i=\max S}F_i
```

is especially natural because it exposes the largest rooted AB-floor loss,
but integer admissibility does not depend on this choice.  Divisibility at
one root is divisibility at every root.  Therefore

```math
g\text{ is integer-cycle admissible}
\quad\Longleftrightarrow\quad
D\mid F_{r_{\mathrm{AB}}}(g).
```

Rotations are still essential to cyclic profile geometry and to the
definition of $R(g)=\min_iF_i(g)$, but they do not generate separate
arithmetic admissibility cases.

### Exact floor-loss congruence

Using the canonical defect bridge from Entry 5, define

```math
M_{u,z}
=
\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
```

and

```math
\mathcal D_{\mathrm{AB}}(g)
=
M_{u,z}-F_r(g)
=
\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}
\left(1-2^{-L_t}\right).
```

Integer admissibility is exactly the congruence

```math
\mathcal D_{\mathrm{AB}}(g)\equiv M_{u,z}\pmod D.
```

The oddness of $F_r/D$ gives the sharper and equivalent form

```math
F_r\equiv D\pmod{2D}
\quad\Longleftrightarrow\quad
\mathcal D_{\mathrm{AB}}(g)
\equiv
M_{u,z}-D
\pmod{2D}.
```

Thus canonical AB-floor geometry interfaces directly with the complete
arithmetic condition, rather than serving only as a necessary filter.

### Narrowed IA domain and retained role of RLL

For a fixed row, let the attainable canonical loss spectrum be

```math
\mathscr L_{u,z}
=
\left\{
\mathcal D_{\mathrm{AB}}(g):
g\text{ is canonically AB-rooted}
\right\}.
```

A nontrivial integer cycle in the row can exist only if

```math
\mathscr L_{u,z}
\cap
\left(M_{u,z}-D+2D\mathbb Z\right)
\ne\varnothing.
```

Accordingly, the arithmetic IA classification can be carried out on one
canonically AB-rooted representative per necklace:

```math
\text{canonical defect bridge }L
\longrightarrow
\text{attainable floor-loss spectrum}
\longrightarrow
\text{the required residue class modulo }2D.
```

This removes redundant rotation cases from the arithmetic census.  It does
not remove rotation competition from structural questions about
$\rho_{\min}$, nor does it make positive floor loss an exclusion by itself.
The required obstruction is nonattainment of the specified residue class.
RLL retains its distinct role in extremal comparison, deformation, and
rigidity of the residual dual-AB-like families; canonical rooting simply
gives IA a lossless single-root arithmetic interface to those families.

## Entry 7: Provenance Correction And Program Branch

The one-root divisibility statement in Entry 6 is established infrastructure,
not a new result of the three-push synthesis.  The repository theory index
already records the Lagarias rational-cycle theorem and integer-cycle
criterion, citing Jeffrey C. Lagarias, “The set of rational cycles for the
$3x+1$ problem,” *Acta Arithmetica* **56** (1990), 33–53, Theorem 2.1 and the
denominator discussion.  The repository's cyclic Smith normal form theorem
independently rederives the fact that the complete integer-lattice obstruction
is the single cyclic denominator $D$.

The new contribution of Entries 5–6 is therefore not rotation propagation.
It is the use of that known result to make canonical AB rooting a lossless IA
reduction, followed by the exact weighted floor-loss coordinate and its
residue formulation.

This creates a program branch.  The generalized RLL work has supplied its
needed structural infrastructure; proving the full local-ladder conjecture is
not necessary for the new arithmetic target.  Active work moves to
[`../integer-admissibility/constrained-rho-families/`](../integer-admissibility/direct-exclusion/constrained-rho-families), where the
primary objects are legal canonical defect bridges, constrained word–$\rho$
families, attainable AB-relative floor losses, and the required residue class
modulo $2D$.  RLL is retained as a supporting comparison and rigidity module
for residual families that later require it.
