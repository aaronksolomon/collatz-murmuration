# BISON10 B4 — Smooth source/successor refinement of TF/R0

Created 2026-10-02 14:03 -0700 (America/Los_Angeles).
Owner: BISON10/06. Status: author proof, independent review pending; scalable method-boundary strengthening of the independently accepted B2 construction.
Base theorem: [B2 / TF-R0](../../../cr10/2026-10-02-cr10-BISON10-01-files/results/trace-forest-r0.md), independently accepted by FALC10 at its exact scope.
New comparison: [LP/R0](large-prime-residual.md), author proof pending review.

## Claim

Retain every hypothesis and notation of B2: fixed (Hge1), positive-height density (	heta), coprime positive rows with
[
u	oinfty,qquad0<ell=logLambdale1/u,
]
and depth/precision parameters satisfying
[
k=o(u),qquad k^2 3^eta9^kell	o0.
]

B2's two adverse assignments (S^-,S^+) can additionally be chosen so that, for every selected anchor (x_t),

[
x_tequiv0pmod7,qquad x_tequiv3pmod5.
	ag{B4.1}
]

Let
[
y_t=f(x_t)=rac{3x_t+1}{2^{e_t}}
]
be its exact prescribed immediate odd successor, and put the common global bound
[
B:=2^{H+1}Lambda r.
	ag{B4.2}
]

For every sufficiently large row, all selected anchors and all their immediate successors are (B/5)-smooth:

[
P^+(x_t)<B/5,qquad P^+(y_t)<B/5,
	ag{B4.3}
]
where (P^+) is the largest prime factor.

All conclusions of B2 remain: the same root, exact centered depth-(k) traces, positivity and 3-freeness, every same-root ceiling, all-node noncollision and hence
(f(S^pm)cap S^pm=arnothing), total gap (z), and strict product bracketing.

No exact product equality is added.

## Proof

### Constant CRT refinement

B2 phase (t) uses the exact centered arithmetic progression

[
x_tequiv p_tD^{-1}pmod{Q_t},
qquad
Q_t=2^{E_t^+(k)+1}3^{k+eta},
]
with (Q_tle Q=2^{H+3}3^eta9^k).

Because every (Q_t) is (2/3)-smooth, (gcd(Q_t,35)=1). The two extra conditions
[
x_tequiv0pmod7,qquad x_tequiv3pmod5
]
therefore refine the B2 cylinder to exactly one residue class modulo
[
35Q_t.
	ag{B4.4}
]

For the root phase, choose the representative in this refined class nearest the same real balance point (R_*). Its rounding error is at most (35Q/2), instead of (Q/2). Since B2.1 implies
[
Q=o(R_*/u),
]
this constant factor preserves root positivity, the strict mechanical-root margin, every phase-band separation and every local ceiling. The root contribution to the product objective changes by
(O_H(35uQ/r^2)=o(1/r)), so B2's product-bracketing comparison is unchanged.

For each nonroot phase, the two B2 intervals (I_t^pm) now contain at least
[
rac{w}{70Q}-1
]
points of the refined progression. The collision proof excludes at most
((2k+1)^2) candidates at that phase. Because
[
rac{w}{Qk^2}	oinfty,
]
multiplication of the modulus by the constant 35 leaves an admissible candidate in every phase, separately for the minus and plus constructions. All affine local traces, labels and noncollision arguments are unchanged.

Thus B2 survives with (B4.1).

### Smooth sources and successors

B2.2 and (L_tle H) give every selected anchor and immediate successor the common strict bound (<B) of (B4.2). Uniform divergence makes (B>49) eventually.

For a source, (7mid x_t), so (x_t=7m) with (m<B/7). Every prime factor of (m) is at most (m<B/7<B/5), while (7<B/5) eventually. Hence (P^+(x_t)<B/5).

For its exact immediate successor,
[
3x_t+1equiv3cdot3+1equiv0pmod5.
]
Division by the power (2^{e_t}) does not remove a factor 5, so (5mid y_t). Write (y_t=5q); then (q<B/5), and (5<B/5) eventually. Hence every prime factor of (y_t) is (<B/5).

This proves (B4.3) and all retained B2 conclusions. (square)

## Consequence for LP/R0

LP/R0 says that a bounded, exact-product, nonincidence selection must have (B/5)-smooth unmatched states. B4 shows this necessary smoothness property can be imposed **already inside the TF/R0 adverse construction**, with only a constant-factor loss of arithmetic candidates.

Therefore LP/R0 alone cannot supply the missing connector from B2's local traces/product bracketing to selected-state incidence. It remains a valid exact-product gate, but the B2 relaxation can absorb that gate before exact product is imposed.

This is stronger than the abstract LP3 regrouping control and stronger in scale than the finite FALC row-(8,5) control: the smoothness escape coexists with B2's bounded height, one common root, every phase ceiling, logarithmically growing centered trace depth and all-node noncollision.

## Remaining obligation and guardrail

B4 does **not** construct a J2 selection or a cycle. Exact product remains the deliberately omitted discrete equation. It also does not impose smoothness on every node in every centered window; only the selected sources and their exact immediate successors, which are precisely the two multisets entering AOP-R44.4.

A useful next coupling must therefore use information not reducible to:

- finite (2/3)-smooth cylinder depth,
- the same-root ceilings and distinctness already retained by B2,
- the LP/R0 large-prime necessary condition, or
- scalar product bracketing.

Candidates include a genuinely nonconstant arithmetic restriction whose modulus/cost grows fast enough to defeat the (w/(Qk^2)) candidate budget, or a zero-sensitive theorem forcing actual cross-window/state identifications. PUMA's equality-gluing graph is already pursuing the equality-only version and should not be duplicated.

No computation is used in B4.
