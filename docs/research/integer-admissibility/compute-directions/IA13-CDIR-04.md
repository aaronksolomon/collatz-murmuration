# IA13 Compute Direction 04 — Exact Boundary Diagnostics

Date: 2026-08-24

Status: frozen completed compute-program companion; BD-0 and BD-1 completed
on their stored populations; BD-2 did not open and is not transferred to IA
Direction 14; no phase authorized

Governing strategy:
[`IA Direction 13`](../directions/ia-directions-13.md)

Successor strategy:
[`IA Direction 14`](../directions/ia-directions-14.md), with no active compute
companion pending its exact continuation-state theory gate

Accepted reset:
[`IA exact boundary-transport reconciliation`](../snapshots/ia-boundary-transport-2026-08-24.md)

Frozen predecessor:
[`IA12-CDIR-03`](./IA12-CDIR-03.md)

## 1. Structural Question

The predecessor found no eligible row-scale transition and did not open its
modulus ladder. The new exact theory removes the dominant relaxations:

```math
\boxed{
\text{full defect sets}
\rightsquigarrow
\text{exact seam traces},
\qquad
\text{raw rooted overlap}
\rightsquigarrow
\text{arc-conditioned centered residuals}.}
\tag{IA13-CD04.1}
```

This companion asks whether either remaining boundary record retains
nontrivial, falsification-resistant structure on already generated data.
It does not enlarge rows or create a BHC surrogate.

## 2. Exact Coordinate Types

### 2.1 Temporal seam record

For each typed contiguous cut and height channel retain

```math
\left(
B_{\mathrm L},B_{\mathrm R},h_0,h,h_2,x,
n_{\mathrm L},u_{\mathrm R},
\operatorname{FwdTrace}_h(x),
\operatorname{BackTrace}_h(x)
\right).
\tag{IA13-CD04.2}
```

Every accepted match retains the exact common displacement. Every false
compressed match retains the proposed displacement, the absent exact side,
and its nearest exact alternatives. No interval, box, convex, or AP hull of
the unnormalized defect set is an eligible exact state.

### 2.2 Rooted arc-conditioned record

For each stored profile, target, and radius retain

```math
\left(
w,D,R,\zeta,
\{(\ell_{jk},v_{jk})\}_{j<k},
\operatorname{RootNbr}_w(R),
\operatorname{SelfRes}_{w,\zeta}(R),
\operatorname{PairRes}_{w,\zeta}(R)
\right).
\tag{IA13-CD04.3}
```

The arc overlap is computed exactly from `EIS-R34b`, with the no-wrap formula
used only when its inequality is certified. A wrapped contribution retains
the first nonzero integer $m$ in
$3^vx-2^\ell y=mD$ and the corresponding arc/root pair.

## 3. Program Phases

### BD-0 — Exact backward-trace falsification

Owner: Cross-Row Structure.

Outcome status: completed exact finite stored-panel probe; all $73$ traces
were empty or singleton. No general singleton theorem follows.

Reuse the existing exact temporal panels. Since the forward trace is empty or
singleton, test candidate descriptions only for
$\operatorname{BackTrace}_h(x)$: singleton, bounded multiplicity, bounded
coset union, or another explicitly preregistered lossless class.

**Purpose:** obtain the first exact structural law or the first witness that
closes each proposed compression.

**Stop:** one missing or extra displacement falsifies the declared class.
Preserve that witness and do not scale until a revised exact class is stated.

### BD-1 — Arc-conditioned stored-profile residual

Owner: Endpoint Image Tractability.

Outcome status: completed deterministic stored-profile probe; $11/18$ cells
were unique extremes in at least one centered coordinate, $7/18$ absorbed,
and no same-panel/coordinate/direction survivor repeated for three consecutive
rows. No held-out gate was opened.

Reuse the completed RT-1 profiles only. Subtract the exact arc kernel
profilewise, condition comparisons on the complete cyclic arc census, and
rank zero only through `SelfRes` and `PairRes` against preregistered covariant
translated-target controls.

**Purpose:** decide whether the remaining small-ball signal survives the
homogeneous rerooting geometry.

**Stop:** if zero is absorbed under every resolvable conditioned cell, close
the small-ball branch and do not open held-out rows. If a residual survives,
preserve its first wrapped-arc witness when one exists; otherwise certify
no-wrap for every contributing arc before any new sampling.

### BD-2 — Cross-interface boundary comparison

Owner: IA synthesis; theory-gated.

Enter only if BD-0 yields a nontrivial exact backward-trace invariant and
BD-1 yields a nonabsorbed centered residual. A theory note must first define
a common map or implication between them. Mere correlation or shared rooting
does not open this phase.

**Stop:** failure to define a lossless common object leaves the two outcomes
separate and closes computational comparison.

Current status: gated. The finite BD-0 singleton outcome and nonabsorbed BD-1
cells do not define a common lossless object or implication.

## 4. BHC Boundary

`BHC-R8`--`BHC-R10` analytically supersede ordinary closure tables, while
`BHC-R11`--`BHC-R13` close the standard phasewise lift as an autonomous
working edge. `BHC01-CDIR-01` is frozen. No BHC phase exists in this
companion. Re-entry requires independently defined integral legal incidence
or geometric correspondence data and a finite exact falsification predicate.

## 5. Controls And Witnesses

Every concrete phase must preserve:

- source artifact identity and exact reuse population;
- rooted versus canonical profile convention;
- absolute temporal cut and all endpoint heights;
- exact binary and ternary divisibility before compression;
- zero and covariantly transported nonzero controls;
- complete cyclic arc census, not only adjacent offsets;
- no-wrap certification or the first wrapped equation;
- the first false inclusion, false exclusion, or surviving residual; and
- all terminal counters and partial-run state required by repository rules.

## 6. Outcome Routing

| Outcome | Route |
|---|---|
| Stored backward trace obeys a small class | Finite low-height support only; `XRS-R21` falsifies universal height-independent bounded multiplicity |
| First false backward displacement | Close that class; retain exact trace or propose a new theorem |
| Arc-conditioned zero residual absorbed | Close `IA-13/D6` and the small-ball branch |
| Arc-conditioned residual survives | Preserve wrapped witness; require analytic explanation before new rows |
| Both phases survive with proved common map | Consider BD-2 under a new theory gate |

## 7. Authorization Boundary

This file records rationale, phase dependencies, coordinates, witnesses, and
stops only. It supplies no exact panels, seeds, commands, resource ceilings,
or run authorization. Each concrete phase requires explicit user approval and
a workspace-local preregistration.
