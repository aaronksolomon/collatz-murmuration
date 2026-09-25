# Exact legal-fiber admission and finite-group legality codes

Date: 2026-09-24. Status: proposed GC-R14, independently reviewed from TED1/06 in cr03/REX1/05.

## Common context

Fix one CR03-R1 record (\theta), candidate root (x), and supplied original anchored integer tuple (x_A). The support-conditioned screened legal profiles are the finite set
[
\mathscr C^{\rm scr}_\theta(x,x_A).
]
The statements below concern exact admission of one common source from the convex hull of WHOLE legal profiles. Standard network-flow decomposition, convex separation and finite-group/cardinality-polytope facts are imported primitives.

## GC-R14.1 — exact-fiber relaxation boundary

For local legal components (\Sigma_k), additive resources (r_k:\Sigma_k\to\mathbb Z^q), response labels (\phi_k), and exact total (b), put
[
\mathfrak F_b=\{\sigma:\sum_k r_k(\sigma_k)=b\},
qquad
\mathcal P_b=\operatorname{conv}\{(\phi_k(\sigma_k))_k:\sigma\in\mathfrak F_b\}.
]
If each component is convexified independently while only the EXPECTED resource total is retained, the resulting relaxation (\widetilde{\mathcal P}_b) satisfies
[
\mathcal P_b\subseteq\widetilde{\mathcal P}_b.
]
The inclusion can be strict. The SG4 parity gap of RR-R47 is an explicit CR03 instance.

The lost information is that every positive-weight configuration must belong to one exact common resource fiber before convexification.

## GC-R14.2 — resource-augmented legal-flow representation

Scan temporal phases in order. A DAG state records at least
[
(t,h,\mathbf c,\chi,\mathbf N),
]
where (h) is current bridge height, (mathbf c) the used height histogram, (chi) the change count, and (mathbf N) the accumulated DX effective-height physical counts.

An edge (h\to h') at phase (t) is present exactly when it respects:

- bridge legality (h'\le h+a_t);
- the complete all-rise record;
- fixed anchors;
- the supplied R1 support-conditioned height set;
- the corresponding resource increments.

The physical positions attached to edge (t) are (j_t,ldots,j_t+g_t); since (j_{t+1}=j_t+g_t+1), these blocks are disjoint. Terminal states retain exactly the requested histogram and the R1 G1/G17/G18/G25 screens.

Let (\mathsf{Flow}(\mathcal D)) be the unit source-sink flow polytope. If (mu_{t,h}) is height occupation, then
[
\boxed{
\operatorname{conv}\{2^{-L}:L\in\mathscr C^{\rm scr}_\theta(x,x_A)\}
=
\left\{y:y_t=\sum_h2^{-h}\mu_{t,h},f\in\mathsf{Flow}(\mathcal D)\right\}.}
]

Proof: accepted paths are exactly screened legal bridges; unit flow on a finite DAG decomposes into path flows.

## GC-R14.3 — linear common-response admission

For consecutive original anchors (p<q),
[
x_q=A_{pq}x_p+\Phi_{pq}(y),
]
where (Phi_{pq}) is linear in the source. Therefore, after the supplied tuple passes its finite integer/unit/cylinder/injection checks, exact common-source admission is the linear system
[
f\in\mathsf{Flow}(\mathcal D),qquad
\mathbb E_f[\phi_{pq}]=x_q-A_{pq}x_p
]
for every anchor corridor, equivalently the projected Green equalities at the anchors.

Thus fixed-tuple CR03-R1 legal-source admission is an exact rational extended LP once the finite accepted resource states are fixed. This does not solve the outer search for an integer tuple/root.

## GC-R14.4 — complete support-function/Bellman separation

Let (\mathcal I) be the attainable innovation polytope. Its support function
[
H(\lambda)=\max_{L\in\mathscr C^{\rm scr}}
\lambda\cdot\phi(L)
]
gives the exact characterization
[
d\in\mathcal I
\iff
\lambda\cdot d\le H(\lambda)
\quad\text{for every real }\lambda.
]

The maximum can be evaluated by dynamic programming on the same legal/resource automaton. In a time-scan implementation, the Bellman state must retain the current legality state as well as accumulated resources:
[
V_{t+1}(h',r')=
\max_{h,r:\,h\to h'}
\{V_t(h,r)+\lambda\cdot\phi_t(h,h')\}.
]
If stages are whole fixed-endpoint corridors, boundary compatibility may instead be internalized in the local stage state.

A separating (lambda) is therefore an exact all-source legal-admission certificate at the supplied tuple.

## GC-R14.5 — fixed-height size bound

For fixed (H), every tracked histogram/count/change resource has (O(u)) possible values on the core strip, and there are (O(H)) resource coordinates. Consequently the exact resource-augmented legal-flow formulation has
[
u^{O(H)}
]
states/arcs.

Equivalently a nonincreasing corridor of length (d) on at most (H+1) heights has at most
[
\binom{d+H}{H}=u^{O(H)}
]
local completions.

This is polynomial in numeric row length for fixed (H), not in the bit length of (u), and it does not solve the integer-tuple search.

## GC-R14.6 — finite-group legality codes

Choose a baseline exact-fiber tuple and write local resource deviations (delta_k). For any homomorphism
[
\psi:\mathbb Z^q\to G
]
to a finite abelian group, every deterministic legal support profile obeys
[
\sum_k\psi(\delta_k)=0\quad\text{in }G.
]
Therefore the local-state marginals of every common legal distribution belong to the corresponding codeword polytope.

These are necessary projections of exact legality. They are not generally sufficient for the full legal fiber.

## GC-R14.7 — modular plateau activation

For adjacent-height corridors sharing an exact plateau-count total, choose baseline lengths (r_j) and restrict a legal face to
[
k_j\in\{r_j-a,r_j,r_j+b\},qquad a,b>0.
]
If (P) corridors take (-a) and (Q) take (+b), exact total preservation gives
[
-aP+bQ=0.
]
With (g=\gcd(a,b)),
[
P=(b/g)t,qquad Q=(a/g)t,
]
hence the number of active corridors is divisible by
[
q=(a+b)/g.
]
Thus activation marginals lie in the mod-(q) cardinality polytope
[
\operatorname{conv}\{z\in\{0,1\}^m:|z|\equiv0\pmod q\}.
]

For (a=b=1) this is the even-parity constraint used by RR-R47. For (a=1,b=2) it is a mod-3 activation law.

## Scope

GC-R14 is an exact admission representation and hierarchy of legality facets, not a cycle exclusion. A generic finite-group quotient need not give exact membership; RR-R47's SG4 balance/orientation structure is stronger than parity alone. The global remaining problem is to derive a tractable separator on a zero-covering class or construct a broad common legal-flow witness satisfying the correlated integer target.
