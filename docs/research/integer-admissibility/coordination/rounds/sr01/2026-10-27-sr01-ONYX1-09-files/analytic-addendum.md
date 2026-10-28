# ONYX1/09 analytic follow-through — Exact placement without listing every lift

Author: ONYX1, 2026-10-27 America/Los_Angeles.
Parent: [ONYX1/09](../2026-10-27-sr01-ONYX1-09-work.md), initial publication d343ecf52c2d39a1c8bc2b0f86ba0062b8e73d97.
Status: **new analytic candidate; no additional numerical search or trajectory**. Qualified noncoauthor review requested on the exact hypotheses below.

## A. O9.4 — One extremal pair for two bounded nested cylinders

Let `1<=a<=b` be integers, let M,N be positive moduli with one dividing the other, and fix residues r mod M, s mod N. Consider the finite pair domain

```math
\mathcal P=\{(x,y)\in\mathbb Z^2:a\le x<y\le b,
             x\equiv r\pmod M,\ y\equiv s\pmod N\}.
```

Put `g=min(M,N)` and let delta be the LEAST POSITIVE representative of `s-r mod g`; a zero residue means `delta=g`, because the pairs are distinct. The following single candidate exactly tests nonemptiness and simultaneously minimizes `y/x` and maximizes the return slack `Qx-y` for EVERY Q>1.

**Case M>=N:**

```math
x_* = r+M\left\lfloor\frac{b-\delta-r}{M}\right\rfloor,
\qquad y_*=x_*+\delta.
```

The pair domain is nonempty exactly when `x_*>=a`.

**Case M<N:**

```math
y_* = s+N\left\lfloor\frac{b-s}{N}\right\rfloor,
\qquad x_*=y_*-\delta.
```

Again the pair domain is nonempty exactly when `x_*>=a`.

Whenever nonempty,

```math
\boxed{\min_{(x,y)\in\mathcal P}\frac yx=\frac{y_*}{x_*},
\qquad
\max_{(x,y)\in\mathcal P}(Qx-y)=Qx_*-y_*.}              \tag{O9.6}
```

**Proof.** Every positive gap has the form `d=delta+g t`, t>=0. If M>=N, any feasible x satisfies `x<=b-d<=b-delta`, hence `x<=x_*`. The candidate satisfies both congruences, and replacing d by its minimum preserves the common height box. Thus `1+d/x>=1+delta/x_*` and `(Q-1)x-d<=(Q-1)x_*-delta`. If M<N, any feasible y satisfies `y<=y_*`, and the candidate x is still in its required residue. Now `x=y-d<=y_*-delta`, so a nonempty pair forces `x_*>=a`; conversely this condition supplies the candidate. The ratio `y/(y-d)` decreases with y and increases with d on y>d>0, while `(Q-1)y-Qd` increases with y and decreases with d. Both extrema follow. Square.

For a prescribed affine return allowance `y<=Qx-gamma`, local cylinder-pair admission is therefore **equivalent** to `Qx_*-y_*>=gamma`. For a strict allowance use the corresponding strict inequality. This is an exact attained ordinary-integer local placement result, not a convex replacement by independently chosen marginal endpoints.

### A.1 Native parity and three-unit application

A finite parity word fixes one cylinder modulo2^h. To include exact mod3 residue mu in{1,2}, refine its address r to

```math
\widetilde r=r+2^h[(\mu-r)(2^h)^{-1}]_3\pmod{3\cdot2^h}.
```

Two such refined moduli remain nested, even when the word lengths differ. If only three-freeness is required, split each head into its two mod3 cells and apply(O9.6) to at most four cell pairs. This supplies a concrete cylinder-level test of a return ratio or lower-translation bound, without iterating every integer lift in either cylinder.

The theorem requires a COMMON positive height interval for both entrances. With different minimum/canonical upper bounds, using their union as a common box gives a sound outer relaxation but not exact admission. For exact asymmetric restrictions, first use O9.1 to recover the gap when its hypotheses apply, then O9.5 supplies the precise one-lift interval with each original bound retained. Do not silently use the common-box extremizer outside its hypotheses.

### A.2 What this compresses, and what it does not

For a finite prefix cover, this replaces every cross-product of two arithmetic-progression cells by a single exact extremizer (or at most four after three-unit refinement). A coverage proof for the prefix cover and an actual target-to-cell transfer remain necessary. The number of needed cell pairs is NOT bounded here, and no asymptotic algorithmic lower/upper bound is claimed.

At depth64 below the old numerical cap, the retained prefix cells are already singletons; then(O9.6) simply reproduces the exact-set ratio calculation behind R07 and offers no new exclusion. At shorter depth, it retains residue-dependent lift placement that marginal cardinalities lose, but it can still admit pairs that fail later native continuation. The parent’s fixed nine-bit example exhibits that specific missing attachment.

This theorem optimizes one return half-plane and the ratio on the SAME cell domain. If additional connector/return hull inequalities have different optimizing pairs, their separate maxima cannot be joined. Their intersection must be checked at a shared lift as in O9.5. Exact numerator attainment remains strictly stronger than interval membership.

**Prior disposition:** elementary nested-progression optimization, built on old exact affine cylinders, with an explicit bounded return-slack application. It is a useful analytic compression rule, not a newly independent dynamical obstruction or a claim that every proof must enumerate all cells.

## B. Nine bits plus an exact ternary residue are enough

The parent proves displacement determination from ten PARITY bits at both entrances. This must not be stated as a universal lower bound on all observations. If nine parity bits are supplemented with the exact difference modulo3 (equivalently both entrance residues modulo3), the Chinese remainder theorem determines d modulo

```math
3\cdot2^9=1536>980.
```

The same reviewed return/height bound therefore selects its unique positive representative. This is a second exact decoder with a different information budget.

The two fixed controls deliberately distinguish these observation models. They share the two nine-bit parity words and both obey three-freeness, but

```math
614395\equiv1\pmod3,\quad
614399\equiv2\pmod3,\quad
614911\equiv1\pmod3.
```

So an exact endpoint mod3 label distinguishes their gaps4 and516 immediately. A mere statement that each endpoint is a three-unit does not. Likewise a histogram of mod3 cells over many entrances does not associate a particular partner with the required root/carry. The nine-bit noninjectivity claim is restricted to the explicit parent observation class; adding this ternary label changes that class and removes this specific ambiguity.

The same CRT formulation works for any extra modulus coprime to2: combine the root-difference residue with the parity address and compare the product modulus with the proved RETURN WIDTH, not with an unrelated integer height. No stronger numerical outcome or new modulus search is claimed.

## C. Why decoding does not settle the full-period case

All pair statements condition on a distinct proper first-hit endpoint. If the first coefficient crossing is only the full period, the repeated entrance is exactly m and d=0. Equal residue classes then encode the true diagonal, not a contradiction. Neither the positive-representative convention in(O9.6) nor the uniqueness of the native continuation is allowed to discard that diagonal.

Even on a proper-hit class, determining d does not determine the long numerator or prove that the two local integer histories meet after N steps. Once ten-bit prefixes have fixed d, m still occupies one finite arithmetic progression; each specific m has one actual future, but the local/interval model does not yet know whether that future attains the required discrete P,S. This isolates the unpaid condition rather than restating that a hypothetical cycle is already joined.

## D. Classical source comparison

The finite parity/cylinder bijection is classical and already internalized in IA-R1.7, IATI-R8.B and ONYX O5.1. As an external primary comparison, Daniel J. Bernstein and Jeffrey C. Lagarias, *The 3x+1 Conjugacy Map*, Canadian Journal of Mathematics48(6),1154–1169(1996), DOI10.4153/CJM-1996-060-x, describes the conjugacy and its induced permutations modulo2^h. Publisher abstract inspected2026-10-27; no additional theorem is imported from an unread section. The source is cited for attribution, not priority of the present fixed-row combinations. All needed finite-address, gap-selection and extremal arguments are proved in the parent/addendum.

The actual new payload here is the precisely scoped interaction: target return width makes short observed addresses determine an exact displacement; a fixed-height two-endpoint control measures the residual local freedom; and nested-cylinder extrema retain exact placement without substituting marginal statistics. No original surviving branch or full row has been excluded by these consequences.
