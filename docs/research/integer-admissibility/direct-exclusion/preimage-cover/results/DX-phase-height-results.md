# Phase-aligned integer height constraints

Date: 2026-09-24. Status: Proved analytic results DX-R24–DX-R25, accepted in the independent REX1 review and integrated under maintainer authorization; post-integration verification is separate.

This file follows the [results standard](../../../../results-file-standard.md). Provenance: [TIGR1 inverse-height proof](../../../coordination/rounds/cr02/2026-09-23-cr02-TIGR1-01-files/results/inverse-height.md), [RABT1 rise/phase proof](../../../coordination/rounds/cr02/2026-09-23-cr02-RABT1-01-files/results/rise-coverage.md), [REX1 review](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-02-rev.md) and [integration receipt](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-03-int.md). Elementary inverse-Collatz arithmetic is imported; the retained content is its source/phase application and the joint placement consequences. No independent historical novelty claim is made for the modular arithmetic.

## Common Result Context

Use the positive coprime, maximum-walk-rooted legal bridge domain:

```math
\begin{gathered}
n=u+z,\quad 0<z<u,\quad\gcd(n,u)=1,\quad D=2^n-3^u>1,\\
m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,\quad
L_0=L_u=0,\quad L_t\ge0,\quad L_{t+1}\le L_t+a_t,\\
g_t=a_t+L_t-L_{t+1},\quad y_t=2^{-L_t},\quad
R=\operatorname{rise}(L),\quad c_h=\#\{t:L_t=h\}.
\tag{DX-PH.1}
\end{gathered}
```

Temporal coordinates are cyclic modulo $u$. The actual odd integer edge of a zero is

```math
2^{1+a_t+L_t-L_{t+1}}X_{t+1}^{\mathrm{odd}}=3X_t^{\mathrm{odd}}+1.
\tag{DX-PH.2}
```

Odd states are positive and prime to three. These are imported facts from [RR context](../../../descent-completion/relative-response/results/relative-response-results.md) and the parity-cylinder/affine dictionary of [DX transport](DX-transport-results.md). For a partial record, anchored phase $t$ has known height $h_t$ and integer state $x_t=2^{h_t}\operatorname{Green}(y)_t$ on one common source. The frozen comparison object is [CR02-R0](../../../descent-completion/relative-response/results/RR-common-carrier-model.md); the refinements below do not change its definition.

Import [GC-R10](../../geometric-complexity/results/GC-rise-results.md): for cyclic anchors $A$, $V_A=\sum(h_q-h_p)_+$ is the exact least rise under the consecutive mechanical-cap inequalities, and its one-point envelope is $[\operatorname{lo}_i,\operatorname{hi}_i]$. With an exact histogram these remain necessary bounds, not simultaneous sufficiency claims.

## DX-R24 — Predecessor and successor heights on the same source

### Predecessor support

**Status: Proved; specialization of inherited integer-edge arithmetic.** Let $s$ be anchored, with height $h_s$ and positive odd unit state $x_s$. Let $\mathcal H_t$ be any finite sound allowed-height set for $t=s-1$, from the same record. Define

```math
\mathcal H_t(x_s)=\{h\in\mathcal H_t:
 k=1+a_t+h-h_s\ge1,\quad[2^kx_s]_9\in\{4,7\}\}.
\tag{DX-R24.1}
```

Every genuine zero matching the record satisfies

```math
L_t\in\mathcal H_t(x_s),\qquad
 y_t\in\operatorname{conv}\{2^{-h}:h\in\mathcal H_t(x_s)\}.
\tag{DX-R24.2}
```

The empty set rejects the candidate. The exponent residues are

| $x_s\bmod9$ | 1 | 2 | 4 | 5 | 7 | 8 |
|---|---|---|---|---|---|---|
| $k\bmod6$ | 2,4 | 1,3 | 0,2 | 3,5 | 0,4 | 1,5 |

Residue zero still requires $k\ge1$. All height tests use the same anchored state and source coordinate, not an independently chosen endpoint.

**Proof.** The unique possible predecessor is $(2^kx_s-1)/3$. Divisibility by three and exclusion of a multiple of three are exactly numerator residues 3 or 6 modulo nine, giving (DX-R24.1). With $k\ge1$ the resulting integer is positive and odd. Conversely those conditions give one actual odd edge, not an entire cycle. Powers of two have period six modulo nine, yielding the table. A zero has such a predecessor, proving the source-support cut.

### Phase-aware successor and shared inventories

**Bound Result. Status: Proved.** At each anchored state put

```math
e_t=\nu_2(3x_t+1),\qquad
\widehat h_{t+1}=h_t+1+a_t-e_t,\qquad
\widehat x_{t+1}=\operatorname{OddNext}(x_t).
\tag{DX-R24.3}
```

Every genuine zero must use this height at the prescribed temporal phase $t+1$, not at an arbitrary location. Therefore all distinct new successor positions in $(A+1)\setminus A$ must jointly satisfy:

1. Predicted heights are nonnegative; already anchored successors agree in height and state.
2. Each height lies in the GC-R10 envelope. The merged anchor list $A'=A\cup(A+1)$ satisfies every consecutive mechanical-cap inequality and $V_{A'}\le R$.
3. For every height $h$,

```math
\#\{t+1\notin A:\widehat h_{t+1}=h,\ t\in A\}
\le c_h-\#\{t\in A:h_t=h\}.
\tag{DX-R24.4}
```

A stronger one-generation source alignment is

```math
y_{t+1}=2^{-\widehat h_{t+1}}\qquad(t\in A).
\tag{DX-R24.5}
```

The common Green response at that source coordinate then gives $\widehat x_{t+1}$ automatically. The finite inventory screen and the stronger source equality are distinct cuts.

**Proof.** In (DX-PH.2), the successor is odd, so $e_t=1+g_t$. Substituting the bridge gap gives (DX-R24.3). GC-R10 gives the joint variation and mechanical-cap tests; the residual histogram gives (DX-R24.4). The map $t\mapsto t+1$ is injective, so each predicted position is charged once. Finally, the normalized Green equation is $2^{1+a_t}v_{t+1}=3v_t+y_t$. With $v_t=2^{-h_t}x_t$ and (DX-R24.5), it gives $v_{t+1}/y_{t+1}=(3x_t+1)/2^{e_t}$.

**Bound Result. Valuation form.** If the successor envelope is $[\operatorname{lo}_{t+1},\operatorname{hi}_{t+1}]$, then

```math
\max\{1,h_t+1+a_t-\operatorname{hi}_{t+1}\}
\le\nu_2(3x_t+1)
\le h_t+1+a_t-\operatorname{lo}_{t+1}.
\tag{DX-R24.6}
```

In a saturated nonincreasing corridor, $e_t\ge1+a_t$. At an $a_t=1$ edge this forces $x_t\equiv1\pmod4$, whereas a recorded unit rise forces $x_t\equiv3\pmod4$. These are necessary parity consequences of the shared rise budget, not extra free observations.

**Discussion.** The predecessor and successor tests can be applied with the same residual histogram and joint variation budget. Do not sum overlapping one-point excursion charges. Where both adjacent dyadic sources and odd states are already anchored, the edge and alignment are implied by the existing Green relation. Iterating exact phase alignment around the entire row reconstructs the orbit and is not a new algorithmic result. Strictness against the full declared partial model is proved separately in [RR-R41](../../../descent-completion/relative-response/results/RR-common-carrier-results.md), not by the elementary arithmetic alone.

## DX-R25 — Terminal height floors and last-peak localization

**Bound Result. Status: Proved.** Let a zero have terminal gap $g=1$, canonical root $x=x_L$ and terminal odd state $x_{u-1}=(4x-1)/3$. Every positive core row has $a_{u-2}=1$. If additionally $n/u<5/3$, then $a_{u-3}=0$. In that slope strip:

| $x\bmod108$ | 19 | 31 | 55 | 67 | 91 | 103 |
|---|---|---|---|---|---|---|
| $x_{u-1}\bmod9$ | 7 | 5 | 1 | 8 | 4 | 2 |
| Allowed $L_{u-2}\bmod6$ | 2,4 | 1,3 | 0,2 | 3,5 | 0,4 | 1,5 |
| Necessary $\max(L_{u-3},L_{u-2})$ floor | 3 | 2 | 1 | 4 | 0 | 1 |

These are lower bounds, not sufficiency or joint-attainability assertions for each root.

**Proof.** Since $\log_2 3<n/u<2$, $m_{u-1}=n-2$ and $m_{u-2}=n-4$. Under $n/u<5/3$, $m_{u-3}=n-5$. These imply the two terminal increments. Boundary pins give $x\equiv7\pmod{12}$. Write $x=7+12j$ modulo108; then $x_{u-1}\equiv7j\pmod9$. Its unit condition removes $j=0,3,6$, leaving the six listed root classes.

The preceding odd exponent is $k=2+h$, $h=L_{u-2}$. Apply DX-R24.1 to obtain the permitted height residues and respective minima $2,1,0,3,0,1$. If $2^{2+h}x_{u-1}\equiv4\pmod9$, its predecessor $x_{u-2}$ is 1 modulo3; an integer predecessor of that state needs an even exponent $k'\ge2$. Since $k'=1+L_{u-3}-h$, it requires $L_{u-3}\ge h+1$. If the residue is seven, $x_{u-2}$ is 2 modulo3 and needs an odd exponent $k'\ge1$, requiring $L_{u-3}\ge h$. Minimize over the first six exponent residues. This gives maxima $3,2,1,4,0,1$; adding six to $k$ raises $h$ by six and cannot improve the minimum. Requiring the earlier predecessor also to be a unit can only strengthen the necessary floor.

For arbitrary terminal gap, the general one-edge formula remains

```math
x_{u-1}=(2^{g+1}x-1)/3,\qquad k=3+h-g.
\tag{DX-R25.1}
```

The specialized six-class table is not transferred to other $g$.

### Last recorded peak

**Bound Result. Status: Proved.** In an all-rise record of [GC-R11](../../geometric-complexity/results/GC-rise-results.md) with $R>0$, put $t_* =\max O$ and $H_{\mathrm{tail}}=h_{t_*+1}$. Under $g=1$ and $n/u<5/3$,

```math
H_{\mathrm{tail}}\ge\max\{L_{u-3},L_{u-2}\}.
\tag{DX-R25.2}
```

Thus the six floors in the table also constrain the last recorded peak, regardless of earlier peaks. For example,

```math
g=1,\quad n/u<5/3,\quad H_{\mathrm{tail}}\le2,
\quad x\equiv19\ \text{or}\ 67\pmod{108}
\Longrightarrow\text{no zero completion of the record at }x.
\tag{DX-R25.3}
```

**Proof.** GC-R11 exhausts all rises at $O$, leaving a nonincreasing tail after the last peak. The last rise cannot be at $u-2$, since the terminal height is zero, or at $u-3$, since $a_{u-3}=0$. Hence both displayed phases occur in that tail. Their necessary terminal floor must be paid by the last peak. If $R=0$, use $H_{\mathrm{tail}}=0$ as the separate mechanical case.

**Discussion.** TIGR1 supplied the inverse-height and initial terminal restrictions; RABT1 completed the six-class table and localized it with the all-rise cover. This is one attributed result, not multiple independent discoveries. Every zero reaches an all-rise record at the GC-R11 cost, but the table does not reject all root classes, large last peaks or all terminal-gap strata. Neither a whole row nor neutral descent is established. No additional R0 data field is introduced by $t_*$ or $H_{\mathrm{tail}}$: both are derived from the selected complete rise set.

## Evidence boundary

**Compute Support.** The predecessor equivalences, terminal floors and fixed source-aware strictness fixtures have independent bounded checks in the [REX1 audit](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-02-files/run.md). The proofs above are analytic and do not depend on numerical extrapolation or a root census.
