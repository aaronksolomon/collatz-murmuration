# Green and exact-floor repayment boundaries

Date: 2026-09-23. Status: analytic proofs independently checked by CINT1; staged for Codex integration, not promoted on main. Proposed labels GC-R8–GC-R9. These are absorption and benchmark-scope results, not new zero-exclusion bounds.

This file follows the [results standard](../../../../results-file-standard.md). It imports the common context and positive inverse kernel of [GC-R1–GC-R4](GC-response-results.md). Provenance: [RABT1, proposition A](../../../coordination/cr01/2026-09-23-cr01-RABT1-01-files/results/transport-budget.md), [CFOX1 exact-floor boundary](../../../coordination/cr01/2026-09-23-cr01-CFOX1-01-work.md), and [CINT1 review](../../../coordination/cr01/2026-09-23-cr01-CINT1-01-work.md).

## Common Result Context

Work on the GC positive row domain $n=u+z$, $0<z<u$, $\gcd(u,z)=1$, $D=2^n-3^u>1$, with cyclic mechanical increments $a_t$ and $\Lambda_{n,u}=2^n/3^u$. For a positive source $y$, put $v=\operatorname{Green}(y)$ using GC-R3. Positive coefficients give $v_t>0$, and GC-R4.1 states

```math
2^{1+a_t}v_{t+1}-3v_t=y_t.
\tag{GC-RC.1}
```

For the anchored histogram relaxation, $y$ lies in the convex hull of permutations of a fixed positive dyadic multiset, with specified entries $y_t=2^{-\ell_t}$ at an anchor set $A$. All symbols in this extension are local except the imported row and Green notation.

## GC-R8 — Reciprocal-product saturation of the signed Green hull

**Status: proved for every strictly positive source; the anchored consequence uses the FULL signed common-placement system.** Set $x_t=v_t/y_t$. Then

```math
\prod_{t=0}^{u-1}\left(1+\frac1{3x_t}\right)=\Lambda_{n,u}.
\tag{GC-R8.1}
```

If a tuple of anchored states belongs to the projection of the full signed anchored Green hull and $A\subsetneq\{0,\ldots,u-1\}$, then

```math
\prod_{t\in A}\left(1+\frac1{3x_t}\right)<\Lambda_{n,u}.
\tag{GC-R8.2}
```

Here the anchored state is $x_t=2^{\ell_t}v_t$. Consequently the bare anchored reciprocal-product inequality cannot further separate a tuple already in that signed common-placement projection. This does not say that separate marginal ceilings imply the product inequality.

**Proof.** Divide (GC-RC.1) by $3v_t$ to get

```math
1+\frac{y_t}{3v_t}=\frac{2^{1+a_t}v_{t+1}}{3v_t}.
\tag{GC-R8.3}
```

Multiplying telescopes the $v$ ratios; $\sum_t(1+a_t)=n$ proves (GC-R8.1). Every factor is strictly greater than one, so a proper subproduct is strictly smaller. A point in the stated projection has a common witness $y$ in the anchored hull; at anchors $v_t/y_t=2^{\ell_t}v_t$. Apply the subproduct statement to that witness. GC-R4.2 identifies the full signed support-inequality system with precisely this common hull. No integer, legal, or actual-trajectory premise was needed in the proof.

## GC-R9 — Exact-profile flooring is already detected by repayment

**Bound Result. Status: proved for any positive rational cyclic odd-state profile.** Let $\widehat X_t>0$ satisfy

```math
2^{1+g_t}\widehat X_{t+1}-3\widehat X_t=1,\quad
\sum_t(1+g_t)=n.
\tag{GC-R9.1}
```

Suppose integers $x_t>0$ obey $x_t\le\lfloor\widehat X_t\rfloor$ for every one of the $u$ odd phases. If any $\widehat X_t$ is nonintegral, then

```math
\prod_t\frac{3x_t+1}{3x_t}>
\prod_t\frac{3\widehat X_t+1}{3\widehat X_t}
=\Lambda_{n,u}.
\tag{GC-R9.2}
```

Thus full exact-profile floors plus the complete cycle-product identity already reject every such nonintegral profile, before any transported Hall refinement. If one floor is zero, the positive integer assignment is impossible even earlier.

**Proof.** The factor $(3x+1)/(3x)$ is strictly decreasing for positive $x$. Every factor on the left is at least the corresponding factor on the right, and flooring a noninteger makes one comparison strict. The right product telescopes by (GC-R9.1).

**Scope.** These floors assume the full specified rational profile is already known. They are not an economical unknown-parent oracle. Their rejection of a completely specified nonzero-phase profile is not evidence of extra transport power on a legal family that survives the strongest simultaneous comparator. Discrete inventory, nonmerging and repair costs remain genuinely additional questions for weaker or partially specified domains; see [DX-R19–DX-R23](../../preimage-cover/results/DX-transport-results.md).
