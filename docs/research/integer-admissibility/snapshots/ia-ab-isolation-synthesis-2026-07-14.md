# IA AB-Isolation Synthesis Snapshot

Date: 2026-07-14  
Status: immutable strategic snapshot; non-authoritative until individual claims
are promoted to results or proof files

This document preserves the 2026-07-14 synthesis agreed by the human research
lead, GPT theory agent, and Codex after the canonical AB-rooted constrained-
$\rho$ reduction.  It records the proposed simplification, the subsequent
scaling correction, and the resulting research plan.

The repository is an evidence and theorem library, not a boundary on future
proof architecture.  Existing theorems must be invoked only under their proved
hypotheses.  New structural results may enlarge their scope or replace the
current Integer Admissibility (IA) routing entirely.  The governing objective
is expedient exclusion of nontrivial integer cycles.

Canonical theorem sources remain:

- [`../constrained-rho-families/constrained-rho-families-results.md`](../constrained-rho-families/constrained-rho-families-results.md)
  for canonical AB-rooted loss algebra;
- [`../integer-admissibility-directions.md`](../integer-admissibility-directions.md)
  for the current, replaceable IA program;
- [`../../theory-result-index.md`](../../theory-result-index.md) for promoted
  theorem status.

## 1. Canonical AB-Rooted Reduction

Fix a positive-denominator row $(n,u)$, put $z=n-u$, and write

```math
D=2^n-3^u>0,
\qquad
\lambda=\frac{2^n}{3^u}>1,
\qquad
B=3^{u-1}.
```

For a maximum-walk AB-floor root, define

```math
L_t=\left\lfloor\frac{tz}{u}\right\rfloor-P(t),
\qquad
c_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
```

and

```math
M_{u,z}=\sum_{t=0}^{u-1}c_t.
```

The exact canonical rooted loss is

```math
\mathcal D_{\mathrm{AB}}(L)
=M_{u,z}-F_r(L)
=\sum_{t=0}^{u-1}c_t\left(1-2^{-L_t}\right).
```

By the imported Lagarias one-root criterion, integer admissibility is exactly

```math
\mathcal D_{\mathrm{AB}}(L)
\equiv M_{u,z}-D\pmod{2D}.
```

Thus rotations do not create an additional arithmetic coverage debt.  Any
deterministically selected maximum root retains the complete divisibility
test.  Canonical plateau tie-breaking remains useful for unique data records
and maximum visible rooted loss, but is not required for the foundational
arithmetic reduction.

## 2. Proof-Ready Rooted Bridge Algebra

Define the mechanical increments

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor.
```

Taking differences in the bridge definition gives the rooted inverse

```math
g_t=a_t+L_t-L_{t+1}.
```

A height array is therefore a legal maximum-rooted gap word exactly when

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t.
```

The gap-sum condition follows by telescoping.  In the IA AB strip,
$a_t\in\{0,1\}$, so the bridges are nonnegative excursions driven by a
Sturmian clock: no rise at a zero phase, at most a unit rise at a one phase,
and arbitrary legal downward jumps.

This statement characterizes legal maximum-rooted bridges.  Primitivity and a
particular maximum-plateau tie-break are additional conditions.

## 3. Immediate Isolation And Complexity Walls

The exact weights obey

```math
\frac{c_t}{B}
=\lambda^{t/u}2^{-\{tz/u\}}
>\frac12.
```

Consequently every nonzero bridge has

```math
\boxed{
\mathcal D_{\mathrm{AB}}(L)>\frac B4
}
```

and therefore

```math
\boxed{
\frac{\mathcal D_{\mathrm{AB}}(L)}D
>\frac{1}{12(\lambda-1)}.
}
```

If $s=|\{t:L_t>0\}|$, the support refinement is

```math
\boxed{
\frac{\mathcal D_{\mathrm{AB}}(L)}D
>\frac{s}{12(\lambda-1)}.
}
```

In the binary-increment strip, maximum height, excursion count, and directed
transfer count are also bounded in terms of support.  Precise definitions of
the different ranks must be fixed before using them interchangeably.

The unconditional wall gives a strong top-floor result: if
$\lambda-1<1/12$, every non-AB word loses more than one integer unit relative
to its canonical AB root.  Subject to the audited identification between that
root and the AB minimum coordinate, the exact AB integer-floor window then
contains only the AB mechanical necklace.

## 4. Band-Depth Versus Complexity

Let

```math
r_{u,z}=(M_{u,z}-D)\bmod 2D,
\qquad
0\le r_{u,z}<2D,
\qquad
\alpha_{u,z}=\frac{r_{u,z}}D.
```

Every admissible loss lies on a band

```math
\frac{\mathcal D_{\mathrm{AB}}}D
=\alpha_{u,z}+2j,
\qquad j\in\mathbb Z_{\ge0}.
```

The support wall yields the bandwise law

```math
\boxed{
s<12(\lambda-1)(\alpha_{u,z}+2j).
}
```

Thus the first admissible bands may contain no nonzero bridge, later bands may
permit only support one or two, and structural complexity can increase only
with depth below AB.  This is stronger and more precise than one support cap
computed from the complete Layer 0 width.

## 5. Laminar Interval Decomposition

Using $1-2^{-L_t}=\sum_{h=1}^{L_t}2^{-h}$ gives

```math
\boxed{
\mathcal D_{\mathrm{AB}}(L)
=\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}c_t.
}
```

Each level set $\{t:L_t\ge h\}$ is a union of intervals.  A unit interval
$[p,q)$ changes the mechanical gap word only at its boundaries:

```math
\delta g_{p-1}=-1,
\qquad
\delta g_{q-1}=+1.
```

An arbitrary legal bridge is therefore a legal laminar family of directed
zero transfers, and its canonical loss is the additive weighted syndrome of
the corresponding interval tokens.  This is the proposed common language for
constrained-$\rho$, sparse residue work, carry coordinates, Layer 2 response,
and residual RLL rigidity.

## 6. Unrestricted Rooted Rank-One Minimum

For any nonzero legal bridge, let $p$ be its first positive phase.  Then
$L_p\ge1$ and $a_{p-1}=1$, so

```math
\mathcal D_{\mathrm{AB}}(L)\ge\frac{c_p}{2}.
```

Conversely, whenever $a_{p-1}=1$, the singleton $L=e_p$ is legal and has loss
$c_p/2$.  Hence over all nonzero legal maximum-rooted bridges,

```math
\boxed{
\min_{L\ne0}\mathcal D_{\mathrm{AB}}(L)
=\min_{a_{p-1}=1}\frac{c_p}{2}.
}
```

The stronger statement for primitive, canonically tie-broken necklaces still
has two explicit debts: classify imprimitive minimizing singletons and handle
the selected maximum-plateau representative.

## 7. Scaling Correction

Let

```math
S_u(\lambda)=\sum_{t=0}^{u-1}\lambda^{t/u}
=\frac{\lambda-1}{\lambda^{1/u}-1}.
```

The weight bounds give

```math
\frac B2S_u(\lambda)<M_{u,z}\le BS_u(\lambda).
```

Once the notation audit establishes the exact identification
$M_{u,z}=\rho_{\min}(w_A)=Dm_A$, this implies

```math
\frac{1}{6(\lambda^{1/u}-1)}
<m_A
\le
\frac{1}{3(\lambda^{1/u}-1)}.
```

For the crude normalized wall

```math
G_0=\frac{1}{12(\lambda-1)},
```

one obtains

```math
\frac{1}{4S_u(\lambda)}
\le\frac{G_0}{m_A}
<\frac{1}{2S_u(\lambda)}.
```

Near the critical line, $S_u(\lambda)\sim u$, so

```math
G_0\asymp\frac{m_A}{u}.
```

Near-criticality therefore makes the wall large in absolute integer units but
does not make the unrestricted wall comparable to the complete interval from
$m_A$ down to a fixed verified-basin threshold.  The crude wall isolates a
large absolute stack of top bands; it does not by itself close the full
infinite Layer 0 survivor strip.

## 8. Stronger-Wall Research Target

The scaling correction limits only the minimum over arbitrary nonzero legal
bridges.  It does not rule out a much stronger loss requirement after imposing
primitivity, exact residue compatibility, canonical cyclic structure, or a
proof-useful carry representation.

The central target is:

> Prove that every nonzero primitive legal bridge attaining the required
> residue either loses more than the complete surviving Archimedean width or
> cannot exist.

Exact residue compatibility is already the complete integer-cycle criterion
for the rooted word.  Carry and closure-gap constraints are alternative
representations that may make nonattainment provable; they must not be counted
as logically independent evidence.

The intended amplification hierarchy is

```math
\text{legal bridge}
\longrightarrow
\text{primitive cyclic word}
\longrightarrow
\text{required residue band}
\longrightarrow
\text{structural residue/carry obstruction}
\longrightarrow
\text{cycle exclusion}.
```

No current repository architecture is privileged.  A new global theorem may
replace bandwise Layer 2 or RLL routing if it gives a faster exclusion.

## 9. Claim Register At Capture Time

| Claim | Capture status | Required action |
|---|---|---|
| Exact canonical loss and congruence | Proved in current constrained-$\rho$ results | Retain theorem source |
| Maximum-rooted bridge bijection | Proof-ready | Check indices and promote |
| Nonzero isolation and support walls | Proof-ready from current weight bounds | Promote |
| Band-depth/support law | Proof-ready consequence | Promote |
| Laminar interval-token decomposition | Proof-ready | Check cyclic boundary convention and promote |
| Unrestricted rooted singleton minimum | Proof-ready | Promote separately from primitivity and tie-break |
| Scaling bounds and $G_0/m_A\asymp1/u$ | Conditional on notation/interface audit | Prove the AB-root identity, then promote |
| Exact AB-floor-window isolation | Conditional on the same root identity | State precise domain |
| Primitive canonical singleton minimum | Certified through $n\le18$ | Prove or classify exceptions |
| Full-width closure from the crude wall | Generally unsupported | Do not promote |
| Structural amplification to a full wall | Strategic theorem target | Search without architectural restriction |
| Rank-one/rank-two residue closure | Strategic | Attempt only where rank exhaustiveness is proved |

## 10. Agreed Execution Sequence

1. Preserve this snapshot.
2. Promote the checked bridge, wall, laminar, rooted rank-one, scaling, and
   band-depth results to their theorem home.
3. Audit IA notation, Layer 0 imports, root conventions, primitive reduction,
   and ABC/Layer 2/RLL interfaces.
4. Derive fast Christoffel/Euclidean evaluators for mechanical numerators,
   residues, singleton minima, and interval-token sums.
5. Run a neutral width-and-band diagnostic, first against the certified
   $n\le18$ data and then on declared near-critical row panels.
6. Return factual compute packets to the GPT theory agent for interpretation.
7. Rewrite canonical IA directions only after the audit and first diagnostic.
8. Pursue structural amplification and low-rank residue nonattainment wherever
   the certified band bounds make those searches exhaustive.

Compute reports may state literal mathematical outcomes, but they do not
choose research strategy or infer the next program architecture.
