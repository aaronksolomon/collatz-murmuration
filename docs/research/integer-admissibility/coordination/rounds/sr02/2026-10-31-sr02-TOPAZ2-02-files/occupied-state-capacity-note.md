# Analytic exploration: occupied odd states and a collapsing height ladder

**Disposition: conditional capacity and method limit; no ONYX rejection.**
This is an authored exploration by internal task `repair_certificate`,
not an independent review of a theorem by that task. No numerical run,
root or trajectory scan, or remote write was performed.

## Scope and exact additional input

Fix the SAME ordinary minimum m, native head U, and native tail J ending
at m. In a proposed middle, fix one actual native expanding prefix P and
write its remaining return segment as R:z->y. Let R have t steps, b>=1
odd steps, and v=t-b even steps. Require that the source slot at the actual
minimum already lies outside R; this is automatic for the retained nonempty
64-step ONYX head U. Let E consist ONLY of already occupied odd SOURCE
states of this SAME actual complementary path, from U,J and, if actually
fixed, P. The segment source slots are disjoint. Shared endpoints are
assigned to the segment for which they are source states, so the output z
of P belongs to R and is not excluded just for being that shared endpoint.

A primitive target cycle needs b distinct odd three-units outside E and
strictly above m. Distinctness is legitimate on the full target row:
repeating a shorter cycle would make the repeat number divide both
10456 and 6597, whose gcd is 1. One cannot take a union of occupied states
from different competing repaired prefixes; they are not one path.
If the minimum's source slot were instead inside R, m would have to remain
eligible when not already used; the strict-above-m formulation below is
not asserted in that different setup.

## Sharpened odd-source height bound

If n_i is the i-th odd source in R, then

```math
n_i\le H_i:=\left\lfloor
\min\left\{
(3/2)^{i-1}(z+1)-1,
(2/3)^{b-i+1}(2^v y+1)-1
\right\}\right\rfloor.
```

For the forward bound, odd steps multiply state+1 by 3/2 and even steps
decrease it. For the backward bound, at most v inverse even steps are
available; moving their doublings before the contracting inverse odd
steps only increases the upper envelope. The remaining b-i+1 inverse odd
steps then give the second term. These bounds require no external cap on
all trajectory states. The H_i are nondecreasing.

Let S be the unused odd three-units above m, sorted as s_1<s_2<... . The
first i odd positions must fit i distinct eligible integers under H_i.
Thus

```math
s_i\le H_i\qquad(1\le i\le b).
```

These are sufficient for the nested-set occupancy relaxation, not for
native transitions. A minimum-product assignment in this relaxation is
obtained from the right: choose t_b largest in S at most H_b, then choose
t_i largest in S at most H_i and strictly less than t_(i+1). After sorting any feasible
assignment, this greedy assignment dominates it componentwise.

## Exact product capacity, and its dependence on closure

With g(n)=1+1/(3n), an actual return satisfies

```math
\frac{2^t y}{3^b z}
=\prod_{i=1}^b g(n_i)
=1+\frac{\rho(R)}{3^b z}.
```

The product identity itself is EXACTLY the affine endpoint identity in
another coordinate. Its logarithm is not an independent resource.
Distinct unused-state packing can bound that one product:

```math
\prod_{i=1}^b g(t_i)
\le\frac{2^t y}{3^b z}
\le C_b(E;m):=\prod_{i=1}^b g(s_i).
```

In particular, the expansion must leave

```math
\frac{2^t y}{3^b C_b(E;m)}\le z<\frac{2^t y}{3^b}.
```

Any such bound must intersect the existing numerator interval
`3^b-2^b <= rho(R) <= 2^v(3^b-2^b)`. It must not be added to that interval
as a separately incurred loss. No claim that either new endpoint is
binding for an ONYX pair has been established.

## Collapse without consequential occupied-state holes

Put

```math
Q=\min\{z+1,(2/3)^b(2^v y+1)\}.
```

Then `H_i=floor((3/2)^(i-1) Q-1)`, so all occupancy inequalities reduce to

```math
\max_{1\le i\le b}(2/3)^{i-1}(s_i+1)\le Q.
```

Without removed states, consecutive odd three-units differ by at most 4.
For s_1>=7, this gives `s_(i+1)+1 <= (3/2)(s_i+1)`. The displayed maximum
is consequently just s_1+1. In the SR02 range, the entire height ladder
then collapses to the first-available-odd barrier. Its b inequalities are
not b accumulated charges.

Genuine extra restriction would have to come from consequential holes
created by this same actual path, or from a binding full product bound.
The paired-repair control remains compatible: its final 1100 segment has
two odd sources attaining their two height caps, so the lower packing
capacity is attained. No universal positive loss or rejection of the
zero-residual branch follows.

## Prior and lead comparison

- Canonical AOP-R2/R20 already identify the native product with the
  affine endpoint equation. AOP-R14/R16 already impose distinct-state
  and arithmetic-capacity restrictions, while R19 preserves surviving
  freedom when numerical joins are omitted. The relevant source is
  [actual-orbit-packing-results.md](../../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md),
  blob 3376cf34eddca6cef70a22285b5576c2111df4b4. The companion noncoauthor
  review inspects these exact clauses; this note does not recredit their
  mechanisms as new or import their separate basin/period-floor premises.
  The modest refinement considered here records the actual already-used
  odd sources and endpoint/count-derived height cutoffs for one fixed
  return segment. No strict improvement over those priors has been
  demonstrated for an ONYX endpoint pair.
- ONYX2/01 Entry 6, supplied at blob
  `061b4c3c23c4a2162b2b0dc5a0f7213e804abaa6`, fixes the native finite ends
  but leaves attachment through one common middle unpaid. Only those
  actual ends, not the different rational fixed-root history, may supply
  E in this argument.
- The parent's prior comparison identifies CR17 C1, OTTER17/01 sections
  1-3, as already owning the terminal-congruence/near-return pinning
  mechanism, and section 8 A1 as already owning repeated native
  shadowing with exponential entrance cost. Neither is recredited here.
  This note does not assert an independent reinspection of that source.
- The current lead advance is TOPAZ2/02 Entries 6-7: same-cycle forward-A
  and backward-B capacities actually exclude <=30 circular fragments and
  seven defined interval exchanges at every displayed root. Entry 7 was
  separately reviewed at section SHA-256
  `8a127a94091314fa929a112036418f9abc0fda686658ca2806673d3641093226`.
  The present occupancy route establishes no comparable exclusion and
  cannot be counted as another independent deficit alongside that result.

No ONYX endpoint pair has been rejected by this note, no many-fragment
class has been excluded, and no external novelty or canonical promotion
is claimed. The useful result is the precise additional-input requirement
and the proved collapse when that input supplies no consequential holes.
