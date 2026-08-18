# Catalan Cofactor Avoidance Work Ledger

Date opened: 2026-08-14

Status: active append-only ledger; $z=u-1$ endpoint closed, near-critical
record-row cap and decoder boundaries open

## Seed Context

This workspace begins where the Direction 10 tractability-boundary work
specializes to $z=u-1$. The governing imported layer is `TB-R5`--`TB-R7`; the
new theorem layer is
[catalan-cofactor-avoidance-results.md](./catalan-cofactor-avoidance-results.md).
Canonical notation follows the
[IA symbol glossary](../ia-canonical-symbol-glossary.md).

## Entry 1: Bounded Lift And Cofactor-Avoidance Return

**Status: theory return preserved and audited 2026-08-14; `CCA-R1`--`CCA-R8`
promoted; strategy reconciliation deferred.**

The received return is preserved verbatim at
[CCA-theory-return-20260814.txt](./snapshots/CCA-theory-return-20260814.txt),
SHA-256
`86ae2339c3694fbde06d5367e8477eab14b8987631df29d9bf3caaad0c482b99`.
Its source is the GPT theory response to the exact split-cover compute handoff
recorded in the tractability-boundary workspace.

The strongest advance is `CCA-R1`: for every legal profile on $z=u-1$, the
Apéry endpoint has a positive odd lift $\mathcal B_u(L)\equiv1\pmod3$ with
$0<\mathcal B_u(L)<4D$. The only possible multiples $D,2D,3D$ are excluded,
closing every legal zero on this infinite primitive row family. This is a
genuine row theorem, not a finite extrapolation and not a proof for other
positive rows.

The return further yields a plane-tree encoding with a one-seam integral
near-kernel, exact removal of the distinguished root from the two Apéry
resultants, an injective two-adic decoder for the endpoint lift, finite
quotient levels for any squarefree complete paired signature, and a generalized
odd-part decoder. The exact-single-$5$ off signature is impossible uniformly.

The audit made four material qualifications: the scalar was renamed from
$B_L$ to avoid collision; the paired-support formula uses the product
$\mathcal B_u\Omega_\cap$; the general upper quotient bound is weak rather
than strict; and the decoder converse carries explicit residual and legality
conditions. The claim that the single-$5$ theorem alone classifies the earlier
candidates was narrowed to profiles already known to have exact off set
$\{5\}$.

The received cyclotomic gcd spot checks and targeted $u=16$ decoder counts were
independently reproduced. They remain supporting verification, not promoted
results. The degree-cost factor-mass model is heuristic and likewise remains
unpromoted.

The return proposes replacing broad profile enumeration by signature-first
decoding and targeting the first profile with at least two off primes through
a finite-field-product Łukasiewicz dynamic program. The precise remaining
method-level conjecture is

```math
m_L:=\frac{D}{\gcd(D,\mathcal B_u(L))}
\nmid\Omega_\cap(L).
```

This conjecture is not needed for cycle exclusion on $z=u-1$, which is already
complete. Its value is as a sharply reduced test of whether cyclotomic
off-root synchronization can create a complete false resultant cover and as a
possible interface transferable to other rows. No canonical strategy file is
changed pending an explicit reconciliation request.

## Entry 2: Direct Two-Prime Łukasiewicz Construction

**Status: exact probe completed 2026-08-15; two distinct `O` primes
constructed; supporting evidence only.**

The selected-factor probe proposed in Entry 1 was implemented as
`tools/probe_cca_multi_off.py`. It uses the plane-tree height nesting from
`CCA-R3` to store the least reachable height for each state in a finite-field
product, reconstructs a legal path at the zero residue, and then verifies the
entire row signature independently with exact polynomial gcds. The focused
test `tests/test_probe_cca_multi_off.py` includes the resulting witness as a
regression certificate.

The first tractable target used $u=27$, where

```math
D=5\cdot47\cdot38296058115983.
```

At both $p=5$ and $p=47$, the selected minimum-degree pair was
$\Phi=X^2+X+1$ on the binary side and $\Psi=X+1$ on the ternary side. The
exact product DP had $5^3 47^3=12{,}977{,}875$ states and completed in $377$
height transitions. Its first reconstructed profile has signature

```text
5:O|47:O|38296058115983:0
```

with $H_{\mathrm{diag}}^{\mathrm{Ap}}=1$ and
$H_{\mathrm{pair}}^{\mathrm{Ap}}=235$. The complete factual return, legal
profile, local gcd degrees, and scope boundary are recorded in
[2026-08-15-CCA-multi-off-compute.md](./prompts/2026-08-15-CCA-multi-off-compute.md).

This outcome rules out a universal assertion that distinct `O` primes never
synchronize on a legal $z=u-1$ profile. It does not falsify `CCA-O.1`: the
third row prime is absent, so the profile is not a complete paired false
cover. It also does not prove that $u=27$ is the least row admitting two `O`
primes, because the exact prior census ends at $u=16$. No results file,
empirical-results index, canonical direction, state packet, or debt matrix is
changed by this probe round.

## Entry 3: Near-Critical Record-Row Lift And Cap Return

**Status: theory return preserved and audited 2026-08-15; `CCA-R9`--`CCA-R14`
promoted; strategy reconciliation deferred.**

The received response to the near-critical lift request is preserved verbatim
at
[CCA-lift-return-20260815.txt](./snapshots/CCA-lift-return-20260815.txt),
SHA-256
`5a48d282b99e18305e15f90cd1791a77ceb47cfcac9a22ac227aef5c4446b022`.
The complete verification and symbol crosswalk are in
[CCA-near-critical-audit.md](./CCA-near-critical-audit.md).

On any strict upper-record row, the legal-bridge positions satisfy
$j_t=\lfloor t\lambda_3\rfloor-L_t$. This turns the standard numerator into
an exact positive height lift and proves that the canonical bridge root is the
unique least cycle state. The lift identity is the bridge-height presentation
of the existing AOP full-return identity; its new reusable content is the
strict least-state locking.

The coprime mechanical weights also give a sharper two-sided row envelope.
Combined with the verified basin below $2^{71}$ and the all-row zero-bridge
exclusion, it forces

```math
\bar\varepsilon_{n,u}<1.46915675194\times10^{-22}
```

at the current period scale. On the first surviving upper-record row

```math
(n,u)=(217976794617,137528045312),
```

one obtains $2^{71}\le x_{\min}<2^{75}$. The coprime support floor sharpens
the upper endpoint to $3.67977804856259\times10^{22}$, and exact height-mass
counting forces at least $176{,}343{,}262$ phases at height at most three and
$3{,}370{,}832{,}656$ at height at most four.

The natural positive prefix-cut construction does not yield a bounded
quotient: its quotient is exactly the actual state at the cut. This statement
was narrowed during audit to the displayed canonical wrap-lift family; the
return did not classify all conceivable positive lifts.

Canonical height truncation supplies the surviving completion interface. At
height $80$, every closing bridge on the displayed row must have

```math
[\rho(L^{[80]})]_D
\in2^{139}\mathbb Z_{\ge0},
\qquad
0\le[\rho(L^{[80]})]_D<0.030439D.
```

At height $43$, the cutoff begins at temporal phase $76$, so the first $76$
bridge heights determine the complete least state modulo $2^{76}$; the
Archimedean bound below $2^{75}$ makes this an exact integer decoder.

The remaining theorem debt is either cap-residue avoidance or exact tail
nonrealizability. For a capped candidate $K$, the tail must obey the exact
extension condition $L^{[B]}=K$; coordinatewise $L\ge K$ alone is
insufficient. The return proposes a 76-phase exact prefix gate, adversarial
cap-residue search, and a targeted basin extension. These are recorded as
proposals only; no probe was run in this integration pass, and no canonical
directions or high-level strategy documents were changed.
