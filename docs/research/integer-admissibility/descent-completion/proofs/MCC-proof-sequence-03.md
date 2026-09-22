# MCC full-zero proof sequence — 03

Date: 2026-09-19. Status: intermediate proof sequence; unresolved closure
obligations remain. This is a proof checkpoint, not a replacement direction
or a proof of MCC. It extends [sequence 02](MCC-proof-sequence-02.md) with
DX-R18, RR-R29–R33 and TRA-S127. Earlier individual-candidate, four-column,
multiplied-row and no-survivor questions remain open within their scopes.

## 1. Imports and the contradiction target

Retain the exact common domain and zero/descent dictionary from
[SP15-SH-02](../../shared-research/state-packets/drafts/SP15-SH-02.md),
[SP15-DC-04](../state-packets/drafts/SP15-DC-04.md) and
[sequence 02](MCC-proof-sequence-02.md):

```math
n=u+z,\quad 0<z<u,\quad\gcd(u,z)=1,\quad D=2^n-3^u>1,
\qquad\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}.
```

The root is canonical maximum-walk, without a minimum-state assumption.
For a nonzero legal parent use its positive ideal mass $S_+(I(L))$,
exposure $E(I(L))$, multiplier ceiling $m_{\max}(L)=\lfloor E(I(L))/D\rfloor$,
support $\sigma(L)$, rise and physical first shift as defined in
[the RR results](../relative-response/results/relative-response-results.md).

**Imported TRA-S120.** MCC is equivalent to absence of exposed
inclusion-minimal zeros. Full-row exclusion additionally needs absence of
no-wrap zeros. A minimal element below an exposed zero need not remain
exposed unless an independent theorem supplies that fact on the row.

The strengthened parent-only constraints below may be applied before any
survivor is supplied. The endpoint constraints in section 4 may not.

## 2. General parent-only packing restrictions

**Imported DX-R18.** For $N$ selected starts with distinct length-$\ell$
factors of one legal parent's cyclic word and $2\ell<n$,

```math
\log_2N\le\log_2(2\ell+1)
+\ell\operatorname{EditEnt}\bigl(\operatorname{rise}(L)/N\bigr),
```

where $\operatorname{EditEnt}(p)=-2p\log_2p-(1-2p)\log_2(1-2p)$ for
$0\le p\le1/3$ and is $\log_2 3$ thereafter. The encoding retains
inserted-zero and deleted-zero markers of the same parent; each marker
belongs to at most $\ell$ selected windows.

For a full zero, apply integer-state separation to its $u-\sigma(L)$
zero-height odd starts at the stated separation length, or to DX-R17's
physical low-height starts. Together with the explicit CC-R11 calibration,
this yields the uniform asymptotic support floor $\sigma(L)=\Omega(u)$.
The theorem does not require a height bound, but does not supply one.

**Imported RR-R29.** Exact exposure and root-loss upper caps on support
and rise can contradict that packing inequality. The asymptotic
consequences are

```math
(\Lambda_{n,u}-1)(m_{\mathrm{mech}}-x_L)>\eta u,
```

and, for exposed cheap-prefix zeros,

```math
(\Lambda_{n,u}-1)2^{\operatorname{FirstShift}(L)}>\eta u,
```

for each fixed $0<\eta<\eta_\circ$ and sufficiently large rows, with
the exact $\eta_\circ$ and imported hypotheses of RR-R29 retained.
No finite uniform onset is asserted. The excluded cheap-prefix subregion
has a nonempty arithmetic root fiber, so this is additional exclusion
beyond RR-R24's empty-fiber test.

**Boundary.** Non-firing capacities do not construct a legal parent or a
full zero. A combined inventory of different contained-child words cannot
reuse the single-word marker budget without a new incidence bound;
$K\le L$ does not imply $\operatorname{rise}(K)\le\operatorname{rise}(L)$.

## 3. A finite class closes by combining head rejection with older packing

**Imported TRA-S127, computer-assisted proved.** On exactly TRA-HC,

```math
u\ge64,\quad19/12<n/u<65/41,\quad m_{\mathrm{mech}}<2^{75},
```

the sixteen explicit roots left by TRA-S116 each have a negative-density
prefix by depth 108. The periodic extension of the legal ballot inequality
rejects them at any such depth, even if it exceeds $n$. Hence

```math
\operatorname{PrefDown}_{25}\cap\mathcal Z_{u,z}=\varnothing,
\qquad L\in\mathcal Z_{u,z}\Longrightarrow
\min\operatorname{supp}(L)\le43,\quad\operatorname{FirstShift}(L)\le67.
```

This closes both earlier TRA-S118 root fibers in their original domain.
Their conditional minimality statements remain valid but have empty
antecedents there.

**Imported RR-R33.** On common rows satisfying

```math
u\ge2^{37},\quad0<\Lambda_{n,u}-1\le2^{-40},\quad
m_{\mathrm{mech}}<2^{75},
```

the gate itself implies TRA-HC. Existing TRA-S124 at 48 odd gaps and
TRA-S125 give, for every full zero,

```math
\sigma(L)\ge\lceil u/49\rceil-1>12\,2^{27},\quad
m_{\mathrm{mech}}-x_L>2^{67},\quad
E(I(L))/D>2^{65},\quad m_{\max}(L)\ge2^{65}.
```

Every zero here is exposed. TRA-S127 now gives

```math
m_{\max}(L)\ge2^{65}\ge2^{\operatorname{FirstShift}(L)-2},
```

excluding the entire cheap-prefix class. The exact row
$(n,u,z)=(217976794617,137528045312,80448749305)$ satisfies this gate:
the independent rational certificate gives
$0<\Lambda-1<1036079/2^{60}<2^{-40}$, and the mechanical ceiling is
an imported proved bound.

**Proof dependencies.** The support/mass implications are analytic;
the cheap-head exclusion imports the finite TRA-S127 certificate and the
frontier application imports the logarithmic certificate. The entropy
calibration supplies a second checked application but is not needed in
this shorter proof. This is a finite combination of the older packing
theorem and the new head exclusion, not a new packing mechanism.

**Remaining contradiction target on this gate.** If the zero set is
nonempty, choose a minimal zero. It is necessarily exposed and non-cheap.
RR-R24 therefore forces an early legal disagreement trial and a rejection
tree cost above its basic query floor. Its multiplier-range hypothesis holds:

```math
1\le m_{\max}(L)\le E(I(L))/D<S_+(I(L))/D
<m_{\mathrm{mech}}/4<2^{73}<2^{n-2}.
```

Writing $s=\operatorname{FirstShift}(L)$, the actual bounded multiplier
$m=2^{s-2}\le m_{\max}(L)$ has a legal disagreement prefix of length
$s+1\le68$. Minimality supplies a complete rejection tree in RR-R24's
specified uncontracted next-bit model; the cost comparison is restricted
to that model. None of this forces survival through
one word, terminal matching, a landing or a neutral child. MCC on this
gated population would complete full-row exclusion there; MCC remains
unproved.

## 4. Endpoint incidence remains conditional

**Imported RR-R30.** A bounded candidate start coinciding with a nonroot
parent state fails before depth $n$. Thus the overlap inventory gives
$N_P+A_{P,n-1}\le C_P$ and an exact vacancy decomposition without requiring
an anchored survivor population. No universal capacity violation is proved.

**Imported RR-R31/R32.** For an exposed inclusion-minimal zero, with their
supplied nonempty-child matched population and one-step mass regime, each successor is the adjacent bounded
candidate $m\pm2^{b-2}$. Upward sources precede downward sources. There is
at most one double endpoint outside the source population; it requires
mass span at least $2\cdot3^u2^{b-2}$. The row-only condition
$u\Lambda\le3\cdot2^{b+1}$ excludes that collision. Below the reversal
threshold, each source run has one exit. The stated saturated,
isolated-failure pattern would force the collision and is then excluded.

The two-chain counterfamily realizes the declared affine counting
relaxation at the collision threshold. It does not realize legal children,
an actual rational landing or a full zero. It violates the row mass ceiling
in the collision-excluded regime, so it cannot establish sharpness there.
Empty children retain RR-R31's separate exception.

| Remaining branch | Exact preserved obligation |
|---|---|
| No applicable survivor population | Connect the forced early legal disagreement or exact prefix occupancy to a later reachable target; final neutral occupancy is the original problem. |
| Vacancy or non-saturation | Bound the actual missing states using common-parent edit and transition constraints; do not assume saturation. |
| A permitted double landing | Decide simultaneous legal attainment of the two masses $D\widehat m\pm3^u2^{b-2}$, where $\widehat m$ is the target multiplier, and the same actual parent suffix. |
| Collision excluded but no contradiction | Retain boundary or nonisolated failed slots and source-to-source chains; run exits alone do not count every source as a landing. |
| Larger-span multiplied-row cycle | Preserve RR-R27's actual cross-row compatibility data; the noncoprime multiplied row is not a smaller original-row zero descendant. |

Every branch retains its proved local hypotheses. Closing one conditional
incidence pattern does not cover the no-survivor branch. Neither these
method limits nor an expensive rejection tree show that all analytic
simplification requires reconstruction of every legal word.

Canonical statements and proofs:
[DX-R18](../../direct-exclusion/preimage-cover/results/DX-factor-results.md#dx-r18--mechanical-edit-incidence-packing),
[RR-R29–R33](../relative-response/results/relative-response-results.md),
[TRA-S127](../../shared-research/tractable-row-atlas/results/tra-head-closure-results.md#tra-s127--exclusion-of-the-adjacent-mechanical-head-downset),
[head certificate](../../shared-research/tractable-row-atlas/proofs/TRA-pinned-head-certificate.md),
[gap certificate](DC-entropy-gate.md).
Provenance and proposed continuations are preserved in
[DC work Entries 18–21](../work/DC-work-01.md).
