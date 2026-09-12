# EIS Architectural-Repair Return Audit

Date: 2026-08-21

Status: completed provenance, proof, scope, overlap, and notation audit;
verified mathematics promoted; strategy reconciliation deferred

## Intake And Placement

The byte-exact received return is
[`EIS-repair-return-20260821.txt`](./snapshots/EIS-repair-return-20260821.txt),
SHA-256
`730686069c6744ca314fd965116a8a5d83deffd449a9834ca24e699d8009dadd`.
Its distinctive critical-type and synchronization-square text did not occur
elsewhere in the repository before intake.

No new workspace is warranted. The exact material refines the endpoint
cylinder and rooted-code layer already housed here. The cyclic containment
consequence is cross-recorded in the RWZ ledger. Proposed route
reorganization, inverse-incidence theory, synchronization-square
classification, and probes remain work-ledger material; no direction,
priority, debt, TODO, state-packet, or high-level navigation file is changed.
The local immutable-snapshot catalog is updated solely for provenance.

## Disposition Summary

| Received package | Disposition | Canonical home |
|---|---|---|
| Exact suffix interval and deterministic cylinder decoder | Verified; already present, in stronger form, in `EIS-R20.2` | Overlap only |
| First-critical frontier and at-most-one completion per prefix | Verified as an exact corollary of `EIS-R20`; promoted with canonical critical notation | `EIS-R22a` |
| At most $z+1$ critical types and forced same-type triple | Verified under the displayed hypotheses | `EIS-R22b` |
| Critical-type partition and factorial moment | Verified as an intrinsic disjoint target partition | `EIS-R22c` |
| Necklace-refined critical statistic | Formally valid, but definitionally conditional on already partitioning zero words into zero necklaces | `EIS-R22c` scope note |
| Injective prefix/suffix residue matching | Verified under the full-determinant inequality and promoted | `EIS-R23a` |
| $H_D^{\mathrm{crit}}(\vartheta)\le2$ as a sufficient exclusion criterion | Verified as a conditional criterion; no such list-two bound proved | `EIS-R23a` |
| Dyadic and ternary state congruences | Verified and promoted | `EIS-R23b` |
| Exact dyadic genealogy | Verified; promoted with its same-type hypotheses | `EIS-R23c` |
| Eventual absolute bi-adic state pinning | Valid; received $O(1)$ condition replaced by an exact sufficient inequality | `EIS-R23d` |
| Rooted-to-Pascal equivalence and $r_{\mathrm{Pas}}$ stratification | Formal equivalence valid for supplied signed configurations; no canonical rooted-to-cell map received | EIS work Entry 18 |
| Synchronization squares | Correct under an additional no-wrap placement condition; retained as a proposed structural object, not a theorem | EIS and RWZ ledgers |
| Five proposed probes | Falsification designs only; none authorized or run | EIS work Entry 18 |

## Verification And Repairs

### Cylinder frontier

For suffix length $N$ and weight $U$, the exact numerator interval is

```math
3^U-2^U
\le \rho(s)
\le 2^{N-U}(3^U-2^U),
```

with diameter

```math
\operatorname{diam}_{\rho}(N,U)
:=(2^{N-U}-1)(3^U-2^U).
```

This is the exact bound already used in `EIS-R20.2`. At the first prefix
whose weighted depth reaches
$n+u-\log_2D$, its remaining parameters satisfy
$N+U\le\log_2D$, hence
$\operatorname{diam}_{\rho}(N,U)<D$. The fixed prefix therefore has at most
one zero-fiber completion. This is still cylinder-local.

### Critical-type count

Write $d_2(D):=n-\log_2D$ and
$\operatorname{CritDepth}(D):=u+d_2(D)$. The received assumptions

```math
\log_2D>z+2,
\qquad
u-z>2
```

ensure that the two possible first-crossing depths
$h=\lceil\operatorname{CritDepth}(D)\rceil$ and $h+1$ lie in the regime where
the feasibility interval for the prefix length is

```math
\left\lceil\frac{\sigma}{2}\right\rceil
\le k\le
\left\lfloor\frac{z+\sigma}{2}\right\rfloor.
```

The two consecutive counts sum exactly to $z+1$, for both parities of $z$.
Since $n=u+z>2(z+1)$, $n$ distinct rotations force a same-type triple.
Exact enumeration checked the type bound and frontier uniqueness on every
positive row through $n=14$.

### Critical target statistics

Partitioning rooted zero words by their unique first-critical type is
intrinsic, disjoint, and exhaustive. It supplies a valid target-specific
factorial moment without gauges or alias classes.

The further statistic that sums $(H_D^{\mathrm{cyc}}(\vartheta,\mathfrak N))_3$
over zero necklaces is also logically valid. Its positivity is equivalent to
a zero necklace under the triple theorem. This equivalence is partly
definition-level rather than an independent detection theorem: the statistic
already presupposes the zero set and its necklace partition. It is retained
as a cycle-specific counting interface, not advertised as a computable
reduction by itself.

### Critical matching

At first crossing,
$\sigma<\operatorname{CritDepth}(D)+2$. The hypothesis

```math
z>2d_2(D)+2
```

gives $\sigma<\log_2D$. The exact numerator-diameter bound then makes both
the prefix and suffix residue projections injective. Their intersection
therefore counts zero words of the type exactly. Exhaustive checks through
$n=14$ verified the two injections and the intersection count on every
small row satisfying the hypothesis.

The proposed uniform bound
$H_D^{\mathrm{crit}}(\vartheta)\le2$ would imply at most $2(z+1)<n$ rooted
zeros and therefore exclude a cycle. It is an open sufficient condition, not
a return result.

### State congruences and genealogy

For a target word $w=ps$ with state $x=\rho(w)/D$, fixed type determines
$(k,A,N,U)$ and gives

```math
x\equiv-3^{-A}\rho(p)\pmod{2^k},
\qquad
x\equiv2^{k-n}\rho(s)\pmod{3^U}.
```

The first congruence is equivalent to `EIS-R20.5` after substituting
$D\equiv-3^u\pmod{2^k}$; the second uses
$D\equiv2^n\pmod{3^U}$. Together they determine $x$ modulo $2^k3^U$.

For distinct fixed-length, fixed-weight words,

```math
\nu_2(\rho(p)-\rho(q))=\operatorname{lcp}(p,q).
```

Applied to distinct same-type target words, reduction modulo $2^k$ gives

```math
\nu_2(x_i-x_j)=\operatorname{lcp}(p_i,p_j).
```

Exact enumeration checked this same-type genealogy on all applicable
zero-word pairs through $n=14$.

### Exact absolute-pinning condition

The received asymptotic comparison is correct, but its $O(1)$ condition is
not a reusable theorem statement. With $\lambda_3=\log_2 3$ and
$d_2(D)=n-\log_2D$, the proof gives the exact sufficient condition

```math
(3-\lambda_3)u
>
(\lambda_3+1)d_2(D)+2(\lambda_3-1).
```

Under this inequality every critical type satisfies
$2^k3^U$ greater than the state ceiling in the preceding display, so the two
CRT residues uniquely determine the actual
positive state. It holds eventually when $d_2(D)=o(u)$. This remains
reconstruction, not exclusion.

### Synchronization-square boundary

For two same-type roots at oriented separation $d$, the overlap and disjoint
block identities in the return are exact when the chosen linear
representative satisfies $d+k\le n$. The choice $d\le n/3$ alone does not
state that placement condition. It holds in the intended large
full-determinant regime after the critical-$k$ bounds are combined with the
row hypotheses, but outside that scope the four-block display may wrap around
the chosen cut and must be reformulated cyclically. The return did not state
the missing condition in Stage C, so the squares are recorded as a scoped
proposal rather than promoted as a theorem.

## Symbol Reconciliation

| Received notation | Canonical notation or disposition |
|---|---|
| $\Delta(N,U)$ | $\operatorname{diam}_{\rho}(N,U)$; avoids the canonical defect families |
| $\delta_D$ | $d_2(D):=n-\log_2D$; typed determinant bit deficit |
| $\Theta_D$ | $\operatorname{CritDepth}(D):=u+d_2(D)$; avoids the established contraction $\Theta$ family |
| $\tau(w)=(\sigma_*,k_*)$ | $\operatorname{ctype}_D(w)=(\sigma_*,k_*)$; descriptive critical-type operator |
| $\mathcal Z_\tau(D)$, $H_\tau(D)$ | $\mathcal Z_D^{\mathrm{crit}}(\vartheta)$, $H_D^{\mathrm{crit}}(\vartheta)$ |
| $h_{\tau,\mathfrak N}$ | $H_D^{\mathrm{cyc}}(\vartheta,\mathfrak N)$ |
| $\operatorname{CritCol}^{\ne}_q$ | Retained as $\operatorname{CritCol}^{\ne}_q(0;D)$ |
| $\operatorname{CycCritCol}^{\ne}_3$ | Retained as $\operatorname{CycCritCol}^{\ne}_3(0;D)$ with its definition-level scope note |
| $\mathcal P_\tau$ | $\operatorname{Pref}_D(\vartheta)$; avoids the gap-poset $P_{u,z}$ |
| $\mathscr A_\tau,\mathscr B_\tau$ | $\operatorname{PreRes}_D(\vartheta)$, $\operatorname{SufRes}_D(\vartheta)$ |
| $r_D(p)$ | $\operatorname{SufTgt}_D(p)$ |
| $\mathcal R_{r,v}$ | $\operatorname{NumSet}_{r,v}$; avoids physical residue and result-code bases |
| $\xi\sim_{\mathrm{Pas}}\eta$ | Retained only for already supplied signed cell configurations |
| $r_{\mathrm{Pas}}$ | Retained as a proposed rank only after a canonical rooted-to-cell map exists |

## Exact Boundary After Intake

The repaired theorem layer now gives a canonical first-critical partition,
forces a same-type rooted triple from any cycle in the stated regime, realizes
each type as an intersection of two injective recursive codes, and supplies
exact dyadic genealogy plus conditional absolute state pinning. It does not
prove the list-two bound, classify a three-point intersection, establish the
cycle synchronization-square obstruction, or construct a canonical
rooted-to-Pascal object. Those remain proposed inputs to the later strategy
reconciliation.
