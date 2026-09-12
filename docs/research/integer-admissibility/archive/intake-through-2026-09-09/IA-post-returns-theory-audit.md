# Post-Returns Theory Audit

Date: 2026-08-24

Status: completed claim, scope, notation, and subsequent strategy reconciliation;
verified statements promoted

## Source And Boundary

The received return is preserved byte-exactly at
[`IA-post-returns-theory-20260824.txt`](./snapshots/IA-post-returns-theory-20260824.txt),
SHA-256
`7ac63cbb004b0a475e66e2492495dcf5438540fe24339a5d6df338523c25a53f`.
It was checked against `BHC-R1`--`BHC-R7`, `EIS-R28`--`EIS-R32`,
`XRS-R19`, and the canonical symbol registry.

No claim below proves zero-fiber emptiness or positive-cycle exclusion.
State Packet 13.4 and the current theory/compute directions were not edited.

## Claim Disposition

| Received claim | Audited disposition | Promotion |
|---|---|---|
| Legal affine-quiver extension closure is a triangular Hall wedge | Proved for every positive coprime row with $z>1$, including the exceptional $(u,z)=(3,2)$ row | `BHC-R8` |
| Ordinary thick closure is the full legal support band | Proved off $(u,z)=(3,2)$; the exceptional thick category is generated only by $\operatorname{Int}[3,4]$ | `BHC-R9` |
| The relative derived quotient retains only weights below $k_{\mathrm{leg}}$ | Proved as the Verdier quotient in `BHC-R9`; for $1<u/z<2$, $k_{\mathrm{leg}}=3$ | `BHC-R9a` |
| Canonical signed legal projection | Proved directly from `EIS-R31`; it produces signed legal-span membership only | `EIS-R33` |
| All but bounded endpoint blocks of a zero-fiber carry lie in the Hall wedge | Proved as an affine-quiver extension-membership statement | `BHC-R10` |
| One-seam displacement factorization and exact trace matching | Proved for integer target state and typed contiguous temporal blocks | `XRS-R20`--`XRS-R20b` |
| One-sided trace is the coarsest exact summary against arbitrary partners | Proved for finite integer sets and coprime coefficients | `XRS-R20c` |
| Fixed-length, fixed-weight dyadic side is empty or singleton | Proved by parity reconstruction of $\rho(U)\bmod 2^{|U|}$ | `XRS-R20d` |
| Prefix/suffix seam-displacement field | Proved for a hypothetical full-$D$ integer zero; it is a repackaging of the same orbit states | `XRS-R20e` |
| Covariant rooted-ball hit kernel, arc overlap, no-wrap law, and target average | Proved by multiplicative rerooting and exact double counting | `EIS-R34`--`EIS-R34c` |
| Arc-conditioned self-incidence is the remaining small-ball coordinate | Exact centering identities proved; its usefulness or nonvanishing is open | `EIS-R34d` plus work-ledger route |
| “The large interior is saturated; the obstruction is cyclic boundary gluing” | Accepted only as a guarded strategy-level synthesis. The theorems localize failure for the audited BHC, temporal, and small-ball interfaces; they do not identify the global cycle obstruction with one boundary invariant. | Direction 13 and reconciliation snapshot |
| Filtered Hall object and four-way inverse alternative | Open proposal. No filtered exact category, positive lift theorem, or inverse implication was supplied. | Work ledgers only |

## Mathematical Checks And Scope Repairs

### Hall wedge

With

```math
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor,
\qquad
\operatorname{Wall}_{u,z}:=u+k_{\mathrm{leg}}+1,
```

a legal interval summand $\operatorname{Int}[\ell_-,\ell_+]$ satisfies
$\ell_-\ge k_{\mathrm{leg}}$,
$\ell_-+\ell_+\ge\operatorname{Wall}_{u,z}$, and
$\ell_+\le n-1$. The type-$A$ interval extension formula preserves both
inequalities and cannot create the excluded top singleton. The legal cell
$(1,u-\lfloor u/z\rfloor-1)$ supplies the wall intervals; legal singleton
and adjacent-interval cells generate the rest. Direct substitution leaves
only $\operatorname{Int}[3,4]$ on $(u,z)=(3,2)$.

The received phrase “the obstruction is therefore a boundary-gluing
obstruction” was narrowed: `BHC-R10` proves this only for membership in the
specified affine-quiver extension closure.

### Temporal trace

For a word cut $W=UV$ and integer $x$,

```math
\operatorname{Def}_x(UV)
=3^{|V|_1}\operatorname{Def}_x(U)
+2^{|U|}\operatorname{Def}_x(V).
```

Coprimality of the two coefficients gives the integral displacement
factorization. The minimality statement was retained only for finite sets,
exact divisibility, and comparison against every finite partner set. The
empty-or-singleton conclusion requires fixed word length, fixed weight, and
integer $x$; it is not a statement that the backward ternary trace is small.

### Rooted small balls

The overlap kernel is intrinsic to the cyclic arc type $(\ell,v)$ only after
covariant transport. The no-wrap formula is conditional on

```math
(3^v+2^\ell)R<D.
```

The target-average subtraction is an exact profilewise centering identity,
not equality of individual target labels. At radii
$R=\lfloor D/2^8\rfloor$ and $R=\lfloor D/2^{12}\rfloor$, the adjacent-arc
no-wrap hypotheses follow immediately. No claim was made for larger scaled
radii without checking the displayed inequality.

As a bounded audit check, the Hall-wedge equality was independently
enumerated for every coprime $2\le z\le8$, $z<u\le12$; the signed projection,
word-seam identity, and no-wrap count were also checked exhaustively on small
integer coefficient/word/radius domains. These checks support the displayed
derivations but are not separate computational results.

## Symbol Reconciliation

Received collision-prone names were replaced as follows:

| Received | Audited notation | Reason |
|---|---|---|
| $q,k,N,\Theta$ in the Hall theorem | $\lfloor u/z\rfloor$, $k_{\mathrm{leg}}$, $n-1$, $\operatorname{Wall}_{u,z}$ | Avoids Knight, row-count, and established $\Theta$ families |
| $\mathcal G_{u,z}^{\mathrm{leg}}$ | $\operatorname{Add}^{\mathrm{leg}}_{u,z}$ | Avoids the reserved Green base |
| $\Pi_{\mathrm{leg}}^{\mathrm{lin}}$ | $\operatorname{Proj}^{\mathrm{leg}}_{u,z}$ | Avoids the canonical parity-projection family $\Pi_{\mathbf e}$ |
| cumulative $A_t$ | $\operatorname{ones}_{\le j}(w)$ | Avoids the anchored-polynomial and cap-profile families; $j$ is physical phase |
| seam $\eta$ and $\eta_j$ | $\operatorname{Disp}_x(U)$ and $\operatorname{Disp}_j(w;x)$ | Avoids the retired per-step expansion symbol and types the displacement |
| $\mathfrak F_h,\mathfrak B_h$ | $\operatorname{FwdTrace}_h,\operatorname{BackTrace}_h$ | Descriptive one-seam operators |
| $K_{L,R},\Omega_{\ell,v}$ | $\operatorname{HitKer}_{w,R},\operatorname{ArcOv}_{\ell,v}$ | Avoids generic $K$ and the canonical ordered cross determinant $\Omega(U,V)$ |
| $\mathcal B_L,\mathcal E,\mathcal P$ | $\operatorname{RootNbr}_w,\operatorname{SelfRes},\operatorname{PairRes}$ | Avoids boundary/coarea, endpoint, and gap-poset bases |

All of these remain result-family-local descriptive operators; no new global
base glyph was required.

## Promotion And Strategy Boundary

The exact mathematics is promoted to the BHC, XRS, and EIS results files and
the theory-result index. The local work ledgers preserve the received
organizing principle, its filtered-Hall proposal, the exact backward-trace
compute, and the arc-conditioned stored-profile reuse proposal.

The later explicit reconciliation is recorded in
[`ia-boundary-transport-2026-08-24.md`](./snapshots/ia-boundary-transport-2026-08-24.md).
It freezes IA Direction 12 and the superseded compute companions and activates
IA Direction 13, EIS Direction 02, BHC Direction 02, and `IA13-CDIR-04`.
That later strategy action does not broaden any theorem above, authorize a
run, or edit State Packet 13.4.
