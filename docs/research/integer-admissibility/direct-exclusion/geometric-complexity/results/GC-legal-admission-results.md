# GC-R14 — exact legal-fiber admission and finite-group legality codes

Date: 2026-09-24. Status: Proved analytic results after independent REX1
mathematical review; placement under the maintainer-authorized CR03 integration.
No worldwide novelty certification.

This file follows the [results standard](../../../../results-file-standard.md).
[Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-05-rev.md).

## Common Result Context

Fix one [CR03-R1](../../../descent-completion/relative-response/results/RR-screened-carrier-model.md)
record $\theta$, candidate root $x$, and supplied original anchored integer tuple
$x_A$. The support-conditioned screened legal profiles form the finite set

```math
\mathscr C^{\rm scr}_\theta(x,x_A).
\tag{GC-R14.Ctx.1}
```

The statements below concern exact admission of one common source from the
convex hull of whole legal profiles. Standard finite-DAG flow decomposition,
convex separation and finite-group/cardinality-polytope facts are imported
primitives. [RR-R47](../../../descent-completion/relative-response/results/RR-bounded-innovation-results.md)
is the unusually explicit SG4 specialization.

## GC-R14.1 — exact-fiber relaxation boundary

**Status: Proved.** For local legal components $\Sigma_k$, additive resources
$r_k:\Sigma_k\to\mathbb Z^q$, response labels $\phi_k$, and exact total $b$,
put

```math
\mathfrak F_b=\left\{\sigma:\sum_k r_k(\sigma_k)=b\right\},
\qquad
\mathcal P_b=\operatorname{conv}\{(\phi_k(\sigma_k))_k:
\sigma\in\mathfrak F_b\}.
\tag{GC-R14.1a}
```

If each component is convexified independently while only the expected
resource total is retained, the resulting relaxation
$\widetilde{\mathcal P}_b$ satisfies

```math
\mathcal P_b\subseteq\widetilde{\mathcal P}_b.
\tag{GC-R14.1b}
```

The inclusion can be strict; RR-R47.4 is an explicit CR03 instance.

**Proof.** Project any distribution supported on $\mathfrak F_b$ to its local
marginals. Each marginal lies in the appropriate local convex hull, and
linearity of expectation preserves the resource total. The converse fails
because the marginals need not couple inside one exact common fiber. RR-R47.4
exhibits that failure.

## GC-R14.2 — resource-augmented legal-flow representation

**Status: Proved.** Scan temporal phases in order. A finite DAG state records at
least

```math
(t,h,\mathbf c,\chi,\mathbf N),
\tag{GC-R14.2a}
```

where $h$ is current bridge height, $\mathbf c$ the used height histogram,
$\chi$ the change count, and $\mathbf N$ the accumulated DX effective-height
physical counts. An edge $h\to h'$ at phase $t$ is present exactly when it
respects bridge legality $h'\le h+a_t$, the complete all-rise record, fixed
anchors, the supplied R1 support-conditioned height set, and the corresponding
resource increments.

The physical positions attached to edge $t$ are
$j_t,\ldots,j_t+g_t$. Since $j_{t+1}=j_t+g_t+1$, these blocks are disjoint.
Terminal states retain exactly the requested histogram and the R1
G1/G17/G18/G25 screens.

Let $\mathsf{Flow}(\mathcal D)$ be the unit source-sink flow polytope and
$\mu_{t,h}$ the height occupation. Then

```math
\boxed{
\operatorname{conv}\{2^{-L}:L\in\mathscr C^{\rm scr}_\theta(x,x_A)\}
=
\left\{y:y_t=\sum_h2^{-h}\mu_{t,h},\quad
f\in\mathsf{Flow}(\mathcal D)\right\}.}
\tag{GC-R14.2b}
```

**Proof.** The retained resources make accepted paths exactly the screened legal
bridges. Unit flow on a finite DAG decomposes into source-sink path flows, and
the occupation projection of each path is its dyadic source vector. Convexifying
the two descriptions proves (GC-R14.2b).

## GC-R14.3 — linear common-response admission

**Status: Proved.** For consecutive original anchors $p<q$,

```math
x_q=A_{pq}x_p+\Phi_{pq}(y),
\tag{GC-R14.3a}
```

where $\Phi_{pq}$ is linear in the source. After the supplied tuple passes its
finite integer/unit/cylinder/injection checks, exact common-source admission is

```math
f\in\mathsf{Flow}(\mathcal D),\qquad
\mathbb E_f[\phi_{pq}]=x_q-A_{pq}x_p
\quad\text{for every anchor corridor}.
\tag{GC-R14.3b}
```

Equivalently, these are the projected Green equalities at the anchors.

**Proof.** With the tuple fixed, Green propagation is affine in an initial
anchor and linear in $y$. Substitute (GC-R14.2b) into each anchor equation.
The resulting constraints are linear in the path-flow variables, and every
feasible flow decomposes into one common distribution on accepted profiles.

Thus fixed-tuple CR03-R1 legal-source admission is an exact rational extended
LP once the accepted finite resource states are fixed. This does not solve the
outer search for an integer tuple or root.

## GC-R14.4 — complete support-function/Bellman separation

**Status: Proved.** Let $\mathcal I$ be the attainable innovation polytope. Its
support function

```math
H(\lambda)=\max_{L\in\mathscr C^{\rm scr}}
\lambda\cdot\phi(L)
\tag{GC-R14.4a}
```

gives the exact characterization

```math
d\in\mathcal I
\iff
\lambda\cdot d\le H(\lambda)
\quad\text{for every real }\lambda.
\tag{GC-R14.4b}
```

The maximum can be evaluated by dynamic programming on the same
legal/resource automaton. In a time-scan implementation, the Bellman state must
retain current legality as well as accumulated resources:

```math
V_{t+1}(h',r')=
\max_{h,r:\,h\to h'}
\{V_t(h,r)+\lambda\cdot\phi_t(h,h')\}.
\tag{GC-R14.4c}
```

If stages are whole fixed-endpoint corridors, boundary compatibility may
instead be internalized in the local stage state.

**Proof.** Equation (GC-R14.4b) is finite-dimensional convex separation for the
compact polytope $\mathcal I$. Equation (GC-R14.4c) is the longest-path
recursion on the acyclic accepted-path graph; retaining $h$ prevents the
independent-stage relaxation flagged by the review.

A separating $\lambda$ is therefore an exact all-source legal-admission
certificate at the supplied tuple.

## GC-R14.5 — fixed-height size bound

**Bound Result. Status: Proved.** For fixed $H$, every tracked histogram,
count, or change resource has $O(u)$ possible values on the core strip, and
there are $O(H)$ resource coordinates. Consequently the exact
resource-augmented legal-flow formulation has

```math
u^{O(H)}
\tag{GC-R14.5a}
```

states and arcs. Equivalently, a nonincreasing corridor of length $d$ on at
most $H+1$ heights has at most

```math
\binom{d+H}{H}=u^{O(H)}
\tag{GC-R14.5b}
```

local completions.

**Proof.** Take the product of the $O(u)$ ranges of the $O(H)$ integer resource
coordinates, together with temporal position and current height. The corridor
count is the stars-and-bars count of weak compositions into at most $H+1$
height blocks.

This is polynomial in numeric row length for fixed $H$, not in the bit length
of $u$, and it does not solve the integer-tuple search.

## GC-R14.6 — finite-group legality codes

**Status: Proved.** Choose a baseline exact-fiber tuple and write local resource
deviations $\delta_k$. For any homomorphism
$\psi:\mathbb Z^q\to G$ to a finite abelian group, every deterministic legal
support profile obeys

```math
\sum_k\psi(\delta_k)=0\quad\text{in }G.
\tag{GC-R14.6}
```

Therefore the local-state marginals of every common legal distribution belong
to the corresponding codeword polytope.

**Proof.** Apply $\psi$ to the exact additive resource identity profile by
profile and then take convex combinations. These are necessary projections of
exact legality; they are not generally sufficient for the full legal fiber.

## GC-R14.7 — modular plateau activation

**Status: Proved.** For adjacent-height corridors sharing an exact
plateau-count total, choose baseline lengths $r_j$ and restrict a legal face to

```math
k_j\in\{r_j-a,r_j,r_j+b\},\qquad a,b>0.
\tag{GC-R14.7a}
```

If $P$ corridors take $-a$ and $Q$ take $+b$, exact total preservation gives

```math
-aP+bQ=0.
\tag{GC-R14.7b}
```

With $g=\gcd(a,b)$,

```math
P=(b/g)t,\qquad Q=(a/g)t,
\tag{GC-R14.7c}
```

so the number of active corridors is divisible by
$q=(a+b)/g$. Thus activation marginals lie in the mod-$q$ cardinality
polytope

```math
\operatorname{conv}\{z\in\{0,1\}^m:|z|\equiv0\pmod q\}.
\tag{GC-R14.7d}
```

**Proof.** Divide (GC-R14.7b) by $g$; coprimality of $a/g$ and $b/g$ forces
the parametrization (GC-R14.7c), and summing $P+Q$ gives the divisibility.

For $a=b=1$ this is the even-parity constraint in RR-R47. For $a=1,b=2$
it is a mod-$3$ activation law.

## Open boundary and source map

GC-R14 is an exact admission representation and hierarchy of legality facets,
not a cycle exclusion. A generic finite-group quotient need not give exact
membership; RR-R47's SG4 balance/orientation structure is stronger than parity
alone. The remaining problem is to derive a tractable separator on a
zero-covering class or construct a broad common legal-flow witness satisfying
the correlated integer target.

The general framework is TED1/06, blob
`b7000d6ba7776349bb4dc5944ef8a60e75cb6e3e`. REX1/05 independently reviewed
LF0–LF6 and supplied the Bellman-state and generic-code precision boundaries.
