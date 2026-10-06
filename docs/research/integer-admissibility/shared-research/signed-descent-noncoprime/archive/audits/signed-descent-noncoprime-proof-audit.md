# Signed Descent Noncoprime Opening Proof Audit

Date: 2026-08-01

Status: completed claim, dependency, notation, and scope audit for the opening
theory round

## Audit Inputs

The opening round used three independent theory-only passes. They were
instructed not to run computations or edit files:

1. direct transport of SDP-R18--SDP-R18e into the RT twisted-sheet ring;
2. primitive-row, sheet-period, and cofactor reductions; and
3. replacement structures when scalar transport loses information.

Codex then reconstructed the algebra against IA-R1.0, RT-R2--RT-R6,
SDP-R3, and SDP-R18--SDP-R18e. The bounded probe was implemented and run
separately; no theory-agent computation was imported.

## Claim Disposition

| Candidate | Disposition | Principal check |
|---|---|---|
| Torsion-sheet affine semigroup | Promoted as SDN-R1 | $u_0\boldsymbol q-z_0\boldsymbol p=(1,0)$ and the only nonnegative degree relation is $(z,-u)$ |
| Legal-profile/semimodule bijection | Promoted as SDN-R1 | Closure under $\boldsymbol q$ is exactly $g_t\ge0$; the two ambient inclusions are exactly $0\le L_t\le\lambda_t$ |
| Finite sheet-gap coordinates | Promoted as SDN-R1a | Explicit conversion $\Phi_d(a,b)=\theta_{u-b}+(\lambda_{u-b}-a)\boldsymbol p$ |
| Pure-sheet resonant antichain | Promoted as SDN-R1a | Equality $au+bz=uz$ gives precisely $(a,b)=(\ell z_0,(d-\ell)u_0)$ |
| Descent rank equals generator number | Promoted as SDN-R2 | The predecessor identity excludes subtraction by both semigroup generators exactly at $g_t>0$ |
| Filter path valuation | Promoted as SDN-R2 | Reverse-product Frobenius order makes nonadjacent intersections cancel as in SDP-R18e |
| Full-$D$ sheet-neutral filter | Promoted as SDN-R3 | Fixed-height cell charges are one common unit times inverse sheet monomials; RT-R2 identifies the quotient with $\mathbb Z/D\mathbb Z$ |
| Sheet-valued sparse descent boundary | Promoted as SDN-R4 | Direct temporal-basis recurrence and $2(S^cY^{z_0}-1)=h+1$ |
| Rank-$d$ scalar flat core | Promoted as SDN-R5 | Each temporal sheet is a complete residue transversal; division by $[u_0]_T$ is a $0/1$ ray boundary |
| Sorted legal semimodule layers | Promoted inside SDN-R5 | Order statistics preserve the one-step Lipschitz inequality; the cyclic sheet shift preserves endpoint multisets |
| Sorted-layer braid-rank inequality | Promoted as SDN-R5a after separate audit | Convex Monge uncrossing minimizes $(g-1)_+$ under the sorted legal matching, hence maximizes support at fixed gap mass |
| Full zero implies reduced-core zero | Promoted inside SDN-R5 | Augmentation $S\mapsto1$ followed by the reduced Knight character; only necessity is claimed |
| Sheet-graded toric presentation | Promoted as SDN-R6 | The $G_d$ grading removes scalar residue collisions; adjacent binomials telescope and the two cyclic matchings give the determinant |
| Proper sheet-period reduction | Promoted as SDN-R7 | Translation by $(1,0)$ is temporal shift by $u_0$; the numerator and denominator share one geometric cofactor |
| Positive descent floor without coprimality | Promoted as SDN-R8 | Least-period parity implies primitive gap word; NDC-R10.8, CC-R11, and IA-R9.0 are row-uniform, so SDP-R8's arithmetic proof applies unchanged |
| Resonant-cut induction | Retained as a direction | A degree return is exact, but obstruction inheritance across the cut is unproved |
| Individual block/layer vanishing | Rejected as an implication | Augmentation gives only a sum of reduced classes; RT-R6 retains a separate cofactor class |
| Scalar normalized core of mass one | Falsified as a direct extension | The exact scalar core has value $d$ and coefficient collisions up to $d$ |
| Independent cyclotomic CRT | Rejected without extra hypotheses | The sheet factors need not be comaximal; the nonsplit boundary is $\gcd(D_0,d)>1$ |

## Integral-Ring Repair

One theory return initially wrote the sheet character with negative powers of
$Y$ directly in $\mathscr K_d$. The integral RT ring does not make $Y$ a
unit. The promoted statements use either:

- the integral dense representative
  $\Psi_d((2^{H-L_t})_t)$; or
- the localized ring $\mathscr K_d\otimes\mathbb Z[1/2]$, where $Y$ becomes
  a unit and evaluation modulo the odd determinant remains valid.

The sheet descent boundary SDN-R4 is entirely integral. The localized inverse
monomials in SDN-R3 are always multiplied by a common factor that returns the
actual filter charge to $\mathscr K_d$.

## Sign Boundary

SDN-R1, SDN-R1a, SDN-R2, the formal SDN-R4 identity, the formal SDN-R5
factorization, SDN-R6's graded algebra, and SDN-R7's proper-power reduction do
not require $D>0$. The full modular character and neutral-filter equivalence
are promoted only for $D>0$, matching the proved scope of IA-R1/RT-R2. No
unsigned reuse of that positive-domain import is made on $D<0$.

## Computation Boundary

The exact panel in the empirical-results file checks implementations and
measures reduced-versus-full cancellation on six bounded rows. It is not used
to prove SDN-R1--SDN-R7. No absence statement is made outside its explicit
height-capped domain.

## Final Scope Clarification

A separate final theory-only audit confirmed the convex-uncrossing proof of
SDN-R5a and the arithmetic chain in SDN-R8. It also identified three
presentation repairs now incorporated in the results layer: SDN-R8 locally
allows $d\ge1$ despite the workspace's standing noncoprime setting; full
character equivalences in the consequences are explicitly restricted to
$D>0$; and sorted components are called legal layers on the coprime reduced
row rather than “primitive layers.” None changes a displayed formula or
claim status.
