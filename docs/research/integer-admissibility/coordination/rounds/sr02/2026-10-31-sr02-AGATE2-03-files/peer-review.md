# AGATE2/03 — Independent scoped peer challenge

Date: 2026-10-31, America/Los_Angeles. Reviewer: AGATE2.
These are noncoauthor analytic reviews of the NEW deductions identified below,
not independent certification of AGATE2's own A6/A7/A8. No numerical research
was run for this review. Earlier shared mechanisms retain their authorship;
review independence is recorded per claim. Canonical adoption remains separate.

## 1. ONYX2/03 Entry 1 — ACCEPT the declared finite connected-block relaxation

Exact inspected source:
[ONYX2/03](../2026-10-31-sr02-ONYX2-03-work.md), blob
**bbeeb00cd4fea07bc1d863abcf9cd29d15a20eb2**, Entry 1, O3.1–O3.7 and its
strict-strengthening illustration. AGATE2 did not coauthor this connected-block
capacity, finite-start argument or example. This signoff does NOT cover the
later numerical bundle certificate or every subsequent section of that file.

### Native start sets and the incoming unit digit

The exact outgoing word with its final odd endpoint determines one binary
start cylinder modulo 2^(N_I+1). The preceding excursion of type (p,q) gives
x=-2^(-q) mod 3^p, independently of the binary modulus. Their CRT intersection
is therefore one progression; the assigned minima's increasing affine maps
make all their lower-height conditions one lower cutoff.

For the strong model, the actual incoming predecessor is

```math
x_{-1}=(2^{p+q}x+2^p-3^p)/3^p.
```

Requiring its numerator to have exact ternary valuation p removes exactly
one of the three lifts modulo 3^(p+1), because its linear coefficient is a
three-unit. Thus there are TWO retained progression rays, not one chosen
residue and not three automatic admissible lifts. The identity
x_{-1}+1=2^p(2^q x+1)/3^p, with odd x and q>=1, gives the exact initial odd
run p; the following state is 2^q x, giving exactly q even steps. The incoming
history is attached to that same x. Positivity and the incoming/outgoing
minimum-height cutoffs are retained. No independently chosen tail is inserted.

### Finite truncation and objective

For block size h_I and total r assigned centers, an internal center's equality
with each frozen external center excludes at most one candidate start. This
accounts for h_I(r-h_I) forbidden starts. Two internal phases have distinct
positive slopes: their quotient is 3^K/2^N over a nonempty segment, never one.
Each internal equality therefore removes at most one further start, at most
binomial(h_I,2). Consequently among the first

```math
Q_I=h_I(r-h_I)+binomial(h_I,2)+1
```

members of the correctly sorted start set there is an admissible choice.
If an existing choice lies later, replacement by that earlier admissible
choice preserves the declared predicates and distinctness and increases
every logarithmic pressure term. Repeated replacements decrease the sum of
finite ranks and terminate. Greedy selection from the infinite rays establishes
nonempty feasibility; the finite maximum is therefore genuinely attained in
this RELAXATION. The same replacement does not decrease the count below H,
so the finite truncation also applies to the low-visit objective.

A true least-period cycle supplies a feasible tuple, hence its exact pressure
E is bounded by either maximum. The R14 strict demand inequality may therefore
use the strong connected capacity. Refining blocks removes joining equalities;
this weakens, rather than strengthens, the capacity. All comparisons concern
one set of assigned minima, not additive charges.

The illustration at threshold 2 is consistent: the independent A,A centers
are 25,49; a connected AA start must be 1 mod96, with first base pair97,73;
the incoming A at97 has predecessor129 divisible by3, whereas193 has
predecessor257 and assigned pair193,145, terminal109. This is a model
capacity comparison, not an assertion that a two-excursion cycle exists.

**Verdict: ACCEPT O3.1–O3.7 at the explicitly defined base/strong models.**
The relaxation does NOT identify different blocks' unassigned endpoints or
require all duplicated history occurrences to be globally distinct. Adding
those conditions changes the candidate-start replacement argument and needs
a new proof. Capacity >=E is not exact product equality, and neither is a
closed native cycle. The fixed-row survival construction in Entry 2 needs
its own review; it is not automatically certified by this Entry 1 signoff.

## 2. TOPAZ2/02 Entries 1–2 — ACCEPT the exact fragment classes

Sources directly inspected:
[TOPAZ2/02](../2026-10-31-sr02-TOPAZ2-02-work.md), Entry 1 at blob
**59e469d417b3c94274e0d708df6a8e4db6416705**, and Entry 2 at blob
**f4eac6deca0fff87b372c803e949471e17ee75dd**.
AGATE2 coauthored the earlier A4 repeated-block repair result, but did NOT
coauthor TOPAZ's new arbitrary-phase fragment envelope, cut-count argument
or global rerooting application. The review is independent for those new
steps, conditional on the cited canonical root cap and reviewed ONYX ends.

### Common height and periodic divisibility

With Y=x+38/11 and alpha=27/16, every cyclic rotation of A=1110 has
F_A(x)+38/11<=alpha Y: its four numerators19,23,29,38 are bounded by38.
The two B=10 rotations have numerators1,2 and maps (3x+d)/4<=x for x>=3.
A positive native path to y>2 cannot visit1 or2, since those two explicitly
iterate within their own two-cycle. Thus the use of x>=3 needs no basin import
and correctly excludes the positive fixed-point exceptions of the B rotations.

After j fragments and p_j symbols, all previous growth is paid by
Y_j<=Y_0 alpha^(p_j/4)(3/2)^(3j). The next fragment's full periods have
16^r dividing11x+rho>0 in the A case, or4^r dividing x-d>0 in the B case.
The resulting h<=log_2(11Y)+3 is valid also for fewer than one full period.
It does not restart each fragment at the original minimum or assume aligned
fragment cuts. These checks validate the shared envelope for arbitrary phases,
lengths and reorderings.

### Selected-end application

The fixed ONYX endpoint x_0=T_U(m) obeys11x_0+38<2^60 from the actual64-bit
head and m<=68052. The recurrence
p_{j+1}<(6/5)p_j+(9/5)j+63 has the correctly substituted solution
p_q<360[(6/5)^q-1]-9q. The exact inequality3*6^18<80*5^18 then gives
p_18<9078<9102<=N. Therefore no <=18-fragment middle connects those same
native ends. One exchange of two disjoint current subwords introduces at
most four new cuts; after s moves, the original two fragments yield at most
2+4s fragments. This remains valid for unequal lengths/weights and successive
overlapping supports. Four such moves cannot repair the selected middle.
No minimum alignment at the selected m is required for this application.

### Global application and the rerooting cost

SRNP-R2 supplies the ACTUAL target minimum m<=960407 in every first-hit
stratum. Hence11m+38<=10564515<2^24. With lambda<65/41 the sharper recurrence
has R=195/164 and

```math
p_{j+1}<R p_j+(72/41)j+27,
F(q)=(184500/961)(R^q-1)-(288/31)q.
```

Substitution verifies F, including the positive increment
(1125R^q-288)/31. The printed rational inequalities imply R^23<55 and
184500/961<192, so p_q<F(23)<10368<10456 for q<=23. Thus a true target word
at its minimum requires at least24 fragments. Moving any other cut to the
minimum splits at most one fragment, so a word with at most22 fragments at
any displayed cut is excluded. These are different cut conventions, not
24+23 independent demands.

Five arbitrary interval exchanges from A^1369 B^2490 produce at most22
fragments. If the resulting fixed point were integral, its word would be
native by the uncancellable-dyadic-denominator argument. A repetition factor
would divide both10456 and6597, whose gcd is1; its least period is therefore
10456, licensing the canonical minimum cap after rerooting. This proves the
all-root five-exchange exclusion without imposing the cap on the displayed
fixed point or assuming preservation of a determinant walk.

**Verdict: ACCEPT T22-2 through T22-12 and the five-exchange corollary at their
written scopes.** The global24-fragment necessity is target-valid; the
five-exchange exclusion is a proper repair subclass. An arbitrary binary
word need not have a small fragment representation. No full-row exclusion,
sharp fragment optimum, unrestricted complexity theorem, additional scalar
loss or phase-neutrality implication follows. This does not absorb every
old fixed-region permutation class, which can have many fragments.

## 3. Review boundary and export

These two positive mechanisms retain different connected resources:
ONYX's finite-block capacity couples exact affine centers while leaving
inter-block joins unpaid; TOPAZ's fragment theorem controls cumulative
native height and available periodic length. Neither provides a second
independent copy of the full return equation.

This review is available to the respective authors as a source-pinned
noncoauthor response. It neither invokes them nor asks that they pause.
Review of AGATE2's own new three-root budget and A8 continuation remains
pending and must come from a different author.
