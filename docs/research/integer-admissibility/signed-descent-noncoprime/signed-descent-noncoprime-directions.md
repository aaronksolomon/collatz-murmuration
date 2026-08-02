# Signed Descent Noncoprime Directions

Date: 2026-08-01

Status: active workspace-local direction; not a repository-wide IA strategy
reconciliation

Governing results:
[`signed-descent-noncoprime-results.md`](./signed-descent-noncoprime-results.md)

Governing work ledger:
[`signed-descent-noncoprime-work.md`](./signed-descent-noncoprime-work.md)

## Established Starting Point

For $d=\gcd(u,z)>1$, SDN-R1--SDN-R8 establish:

1. an exact torsion-sheet semimodule model in
   $(\mathbb Z/d\mathbb Z)\times\mathbb Z$;
2. a finite sheet-gap poset exactly isomorphic to the full legal cell poset;
3. descent rank as the minimal generator number of the sheet semimodule;
4. removable-filter antichains and the same linear principal-cone path
   valuation as in the coprime domain;
5. a full-$D$ sheet-valued neutral-filter character and sparse descent
   boundary;
6. a rank-$d$ scalar flat core giving the exact reduced-$D_0$ gate; and
7. a sheet-graded toric presentation whose norm and Collatz specialization
   are the formerly unresolved difference-of-powers factors; and
8. the same $\delta\ge41$ descent floor for every hypothetical least-period
   nontrivial positive cycle, without a coprimality restriction.

The noncoprime problem is therefore no longer a missing formal connector. It
is a legal positive-cone rigidity problem for a finite sheet-gap ideal and one
cyclic full-$D$ character.

## Priority 1: High Rank To A Full-$D$ Neutral Sheet Path

The direct analogue of the coprime high-rank target is:

> Let $L$ be an inclusion-minimal nonzero full-$D$ obstruction-zero legal
> profile in the positive integral-response cone. If its descent rank is in
> the cycle-facing high-rank regime, then $I(L)$ contains a nonempty proper
> upper filter whose sheet principal-cone path has character zero modulo $D$.

SDN-R2 linearizes any chosen filter to at most $2k-1$ principal tokens.
SDN-R3 keeps the exact sheet phase and the positive fixed-height source. The
remaining debt is existence, not evaluation. SDN-R8 supplies the concrete
cycle-facing lower bound $\delta\ge41$ on every gcd branch.

Useful stratifications are:

- intersection with the resonant antichain
  $\{\tau_{\mathrm{sh}},\ldots,(d-1)\tau_{\mathrm{sh}}\}$;
- exterior rank $\delta$ and generator excess $\kappa=z-\delta$;
- proper sheet stabilizer versus aperiodic sheet geometry;
- split versus nonsplit augmentation, governed by
  $\gcd(D_0,S_d)=\gcd(D_0,d)$; and
- the RT-R4 primewise choice between inner and outer boundary components.

## Priority 2: Resonant Reduction Before New Inequalities

Apply exact reductions before attempting a new global estimate:

1. SDN-R7 removes every proper sheet-period profile as a proper-power
   reduction.
2. A repeated normalized descent exponent marks a lower-winding sheet
   return. Determine when such a cut inherits a legal obstruction equation;
   no inheritance is presently asserted.
3. In the endpoint-zero reduced-block domain, import RT-R9, RT-R13, RT-R14,
   and RT-R16 immediately rather than rebuilding their sheet-potential and
   fixed-lift conclusions.

The irreducible residue is an aperiodic heterogeneous profile without an
obstruction-preserving resonant cut.

## Priority 3: Sorted Semimodule Flags And Braid Defect

Sorting the $d$ sheet heights at each reduced phase produces $d$ legal
profiles on the primitive clock and decomposes the reduced flat core into
$d$ coprime flat layers. The ordering forgets the phase-to-phase matching,
which is a legal permutation braid with cyclic sheet monodromy.

SDN-R5a now proves the exact braid-defect inequality

```math
\sum_q\delta_q-\delta(L)
=
\kappa(L)-\sum_q\kappa_q
\ge0.
```

Thus some legal layer on the coprime reduced row has rank at least
$\lceil\delta(L)/d\rceil$, and every layer satisfies
$\delta_q\ge z_0-\kappa(L)$. The next question is
whether these rank transfers force either:

- a high-rank layer with a braid-liftable neutral filter;
- a small braid-defect class susceptible to finite local analysis; or
- large braid work contradicting RT-R9/RT-R13 quantization.

The missing step is arithmetic and legal alignment: the aggregate reduced
character may vanish even though no individual high-rank layer does.

## Priority 4: Cyclotomic Sheet Characters

Over a splitting field, the sheet-graded determinant separates into

```math
X^z-Z^u
=
\prod_{\zeta^d=1}
\left(X^{z_0}-\zeta Z^{u_0}\right).
```

Use this only as a character decomposition, not an automatic integral CRT.
For each divisor $e\mid d$:

1. isolate the $\Phi_e$ sheet component of a principal-path character;
2. distinguish nonzero resultants, where size or norm bounds may apply, from
   exact roots-of-unity cancellation;
3. classify the zero-resultant supports as regular sheet polygons; and
4. retain the augmentation filtration at primes dividing $\gcd(D_0,d)$.

## Focused Computation

The next probe should be conditional on a theorem-facing predicate. Useful
exact panels are:

- sorted-layer ranks, braid monodromy, and the rank-$d$ core on bounded legal
  profiles;
- counterexamples to the unjustified implication “aggregate reduced zero
  forces one layer zero”;
- sheet-neutral principal paths on full-$D$ zero candidates, if any appear;
- resonant-antichain footprint and proper sheet stabilizers; and
- endpoint-zero block tuples using reduced SDP token values together with the
  full RT outer circuit.

Every run remains a bounded falsification or calibration. It must not select
the proof route from frequency data.

## Closed Or Insufficient Routes

- The scalar semigroup $\langle u,z\rangle\subset\mathbb N$ has infinite
  complement for $d>1$ and is not the right gap geometry.
- Projection to $\langle u_0,z_0\rangle$ loses sheet phase and the $S_d$
  obstruction.
- Aggregate core zero modulo $D_0$ does not imply individual block or layer
  zero.
- Fourier factorization does not give independent integral congruences in
  the nonsplit cases.
- High exterior rank alone still does not manufacture an interior neutral
  filter.
- RT-R4's two signed boundary components are not independent positive cones.
