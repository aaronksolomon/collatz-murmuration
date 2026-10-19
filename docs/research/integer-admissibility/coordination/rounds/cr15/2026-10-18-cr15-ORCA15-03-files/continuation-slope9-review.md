# Independent review: bounded mutable slope order after freezing

Reviewer: internal ORCA15 support `actual_continuation`, 2026-10-18,
America/Los_Angeles. The reviewer did not construct or coauthor the
reviewed slope propagation theorem, its constants, or its passing-fiber
corollary. Reviewer construction of UF3/UF3-R is a separate input and is
not being reviewed in this receipt.

**Disposition: ACCEPT, with the exact conditional scope below. No
mathematical correction is required.** No numerical experiment, formal
check, external publication or source modification was performed.

## Exact object and scope of acceptance

Reviewed file:
`/workspace/scratch/ab29802e6911/support03/arithmetic_routes_slope_precision.md`.
Whole-file size 23,511 bytes; SHA-256
`0d3a6a656c506cb09ce55dddf219870c237c40d6f0f5908dc289c0dfb9762462`.

The accepted target is **section 9 only**, beginning at byte offset
19,861 and extending for 3,650 bytes to the end of that revision. Its
SHA-256 is
`d2cc4b0458f4eae70d3b96102675332384df39b66bfc13435333dc491ded9e7b`.
The source identity S9 and the needed fixed-fiber implication from
section 4 were checked as local premises. This is not a blanket review
of every claim elsewhere in the file.

Let $1\le e_j\le E$, $E\ge2$, with the original positive rational
periodic profile and $n=u\log_2 3+\eta$, $0<\eta\le1$. Freeze any
nonempty phase set of cardinality $f$ and let the remaining phases be
mutable. Define

```math
H_E=\max_{1\le a<b\le E}\nu_3(2^a-2^b),\qquad B_E=H_E+1.
```

Under

```math
u\ge\max\{2(E-1)f(B_E+1),\ 3(f(B_E+1)+1)\},
```

the mutable set has at least two distinct slopes and its least finite
slope-difference order satisfies $r_I\le H_E$. The statement is
uniform over the locations of the frozen phases and does not presume
contiguity.

The conditional passing-baseline paragraph is also accepted: if
$K>H_E$ and a native ordinary exact-moment base vector has original
PIN precision $K+H_E$ at every phase, then regarding its mutable
fiber at demanded precision $K$ makes the section-4 residual pass.
An attaining mutable pair gives the stated unit product lift without
changing any frozen value. Any additional common dyadic factor in
the pair increments preserves that unit status modulo three.

## Checked vulnerable implications

### 1. Exact source identity and local propagation

With $b_j=3-2^{e_j}$ and
$\sigma_j=1/(b_jq_jq_{j+1})$, the native recurrence gives

```math
-\frac1{\sigma_j}
=-b_jq_jq_{j+1}
=q_j(1-3(q_{j+1}-q_j)).
```

Thus common mutable slope residues modulo $3^{B_E}$ give one common
three-unit right-hand residue, call it $c$. A length-$t$ interval of
mutable phases beginning at $j$, with $t\le B_E$, implies
$q_j\equiv c\pmod{3^t}$. For the induction from $t-1$ to $t$,
the length-$t$ interval contains both required length-$(t-1)$
intervals beginning at $j$ and $j+1$. Hence both reference values
are $c$ modulo $3^{t-1}$; their difference acquires that depth,
and the displayed factor of three gives $q_j\equiv c\pmod{3^t}$.
No unavailable global mutable cycle is assumed.

A length-$(B_E+1)$ mutable interval therefore makes both $q_j$
and $q_{j+1}$ equal to $c$ modulo $3^{B_E}$. Its starting exponent
has the common power residue $(3c+1)/c$. This is the exact extra
one-position guard used in the proof.

### 2. The exceptional-start count and exponent identification

Each frozen phase belongs to at most $B_E+1$ of the cyclic windows
under consideration. A union bound gives at most
$L=f(B_E+1)$ exceptional starting positions. The size condition
$u\ge3(L+1)$ ensures nonexceptional positions exist and avoids any
empty-complement inference.

Distinct exponents in $\{1,\ldots,E\}$ cannot have equal powers
modulo $3^{B_E}$ by the definition $B_E=H_E+1$. Thus all
nonexceptional exponents equal one integer $e_*$. No distribution,
equidistribution, randomness or word-primitivity premise is used.

### 3. Both possible common exponents contradict the mean

If $e_*=1$, the exception allowance yields
$n\le u+(E-1)L\le3u/2$, contradicting
$n>u\log_2 3>3u/2$.

If $e_*\ge2$, it yields
$n\ge2u-L\ge5u/3+1$, contradicting
$n\le u\log_2 3+1<5u/3+1$.

The strict comparisons remain valid at equality in the displayed
size conditions. Both cases are covered. Consequently the mutable
slopes cannot all agree modulo $3^{B_E}$; their least difference
order is finite and at most $H_E$.

### 4. Formula for the alphabet constant

$H_2=0$ is immediate from the only pair $2,4$. For $E\ge3$,
odd exponent differences give order zero and an even difference
$d$ gives $1+\nu_3(d/2)$. The largest attainable power of three
dividing $d/2$ is determined by $2\cdot3^k\le E-1$, giving

```math
H_E=1+\left\lfloor\log_3\frac{E-1}{2}\right\rfloor.
```

The source provides an elementary proof of the valuation identity;
its use here is consistent with the finite maximum definition.

### 5. Passing baseline and finite lifting scope

The product defect is a polynomial with three-integral coefficients
in the original native variables, and it vanishes at the reference.
An all-phase reference congruence modulo $3^{K+H_E}$ therefore
makes the baseline product defect divisible by that same power.
Since $r_I\le H_E<K$, this implies the section-4 residual
divisibility modulo $3^{K+r_I}$.

For the selected pair, the moment-preserving native increments in
S17 have linear product coefficient of exact order $K+r_I$ and
quadratic coefficient of order $2K$. The strict guard $K>r_I$
therefore leaves a unit normalized derivative modulo three. An
extra common factor $2^h$ scales the linear coefficient by $2^h$
and the quadratic coefficient by $2^{2h}$, preserving these
ternary valuations while preserving the corresponding finer
dyadic class. Frozen coordinates remain exactly unchanged.

## Scope and source comparison retained

This is a nonautomatic existence theorem for a bounded-order pair
outside a specified small frozen set. It is stronger than merely
knowing that some pair exists somewhere in the whole word; the
exception count and mean contradiction are the real transfer.

It does **not** establish a target rejection, an ordinary integer
product root, a positive physical parameter interval, or a
compensation/overlap-compatible lift. The conditional baseline
costs additional incoming precision, and centered product-digit
representatives still need the same original physical, root,
history and join checks. A construction of those physical
conjunctions would be a further theorem requiring its own review.

The bounded alphabet and size/mean guards are essential parts of
the accepted statement. It does not give an $E$-independent bound,
control an arbitrary large frozen set, or supersede the complete
fixed-fiber ordinary square/divisibility condition. Its arithmetic
use is a dependent application of the original product and exact
moment, with the remaining variable outside-history union intact.
