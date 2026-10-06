# Borel–Hall Theory-Return Audit

Date: 2026-08-23

Status: completed claim, notation, literature, and routing audit; four exact
results promoted in the new BHC workspace; exploratory direction accepted
inside IA Direction 12; no computation authorized or launched

Verbatim return:
[`BHC-return-20260823.txt`](./snapshots/BHC-return-20260823.txt)

SHA-256:
`e2b63c2bf8ddfbd4342b9fbcbd2bab088a4972198cc60f81b84a20d073f1c4dc`.

## 1. Disposition

| Received claim | Audited disposition | Destination |
|---|---|---|
| Full monodromy as an integral extension class | Established `RE-R2`; not new | Imported foundation |
| Branch matrices define a $\mathbb Z$-local system | Repaired: their determinants are not units in $\mathbb Z$; they form a genuine local system over $\mathbb Z[1/6]$, which preserves the $D$-torsion obstruction | `BHC-R2` |
| Cyclic carry classes form an integral rank-one local system | Repaired: the general classes lie in the rational quotient of `EIS-R28b`; the integral quotient is the zero-fiber specialization | Imported foundation and open functorial lift |
| $\operatorname{Ext}^1_{C_n}\cong\mathbb Z/D\mathbb Z$ | Replaced by the defined and proved global module statement $\operatorname{Ext}^1_{A[T]}(A_{2^n},A_{3^u})\cong A/DA$ with $A=\mathbb Z[1/6]$ | `BHC-R2` |
| Pascal relation is a Borel exact sequence | Proved after replacing the full Borel normalization by $B^{\mathrm{aff}}=\mathbb G_a\rtimes\mathbb G_m$, for which the standard quotient is trivial | `BHC-R1` |
| Ambient Pascal quotient is a Grothendieck group | Proved for the exact nonnegative-weight $B^{\mathrm{aff}}$ representation category | `BHC-R1` |
| Positive integral carry has a categorical object | Proved on the full-$D$ zero fiber using canonical $c_t^{\mathrm{orb}}$ and $\Xi_w^{\mathrm{car}}$ notation | `BHC-R4` |
| Legal semimodules are compactified-Jacobian cells | Imported at the common indexing-set level | `BHC-R3` |
| The compactified Jacobian is the relevant affine Springer fiber | Narrowed: the literature gives coverings/homeomorphism relations and closely related affine Springer fibers, not the project-specific identification asserted informally | Sources and open direction |
| Legal inclusion equals cell closure; Hasse moves are Hall/Hecke correspondences | Open | BHC Direction 01 |
| Universal map $\Phi_{u,z}$ recovers endpoint, carry, and rerooting | Open and currently undefined | BHC Direction 01 |
| Relative categorical quotient detects legal rectification | Open; quotient formation first requires an exact Serre/thick subcategory | BHC Direction 01 and `IA-12/D11` |
| Hecke/Hall propagation of one legal split point | Conjectural architecture | BHC Direction 01 |
| Selmer or Langlands interpretation | Analogy only; no Galois, shtuka, arithmetic-curve, or automorphic object is known | Explicit boundary |

## 2. Principal Repair

The exact near-term framework is

```math
\boxed{
\text{integral filtered monodromy}
+\text{ affine-Borel Pascal categorification}
+\text{ semimodule-indexed Catalan geometry}.}
\tag{BHC-A.1}
```

The word “Langlands” does not name a theorem here. It names a possible later
architecture only if a universal legal-to-extension functor and a compatible
Hall/Hecke action are constructed.

The categorical gain is also sharply delimited:

```math
\operatorname{CarObj}_w
\longmapsto
[\operatorname{CarObj}_w]
\longmapsto
\operatorname{Car}_{w,\rho(w)/D}(X)
\tag{BHC-A.2}
```

forgets successively extension data and then all structure beyond the
character. The existing signed HNF/SNF test lives at the rightmost additive
level; it cannot decide categorical or one-sided legal liftability.

## 3. Symbol Reconciliation

| Received notation | Audited notation | Reason |
|---|---|---|
| $B$ with $0\to L\to V\to\mathbf1$ | $B^{\mathrm{aff}}$ | The displayed sequence is exact for the normalized affine Borel subgroup; a full $\mathrm{GL}_2$ Borel has a second diagonal character. |
| $E_{a,b}$ | $\operatorname{PasRep}_{a,b}$ | Descriptive categorical lift of the Pascal basis; avoids the canonical endpoint family $E_M(I)$. |
| $\Gamma_w$, $\delta_t$ | $\Xi_w^{\mathrm{car}}$, $c_t^{\mathrm{orb}}$ | Canonical EIS symbols; received bases conflict with established semigroup and defect families. |
| $\mathcal C_w$ | $\operatorname{CarObj}_w$ | Typed categorical carry object, distinct from cells $\mathcal C_\Delta$ and earlier core/configuration families. |
| $R_{n,u}$ | $R_{n,u}^{\mathbb Q}$ generally; integral quotient on the zero fiber | Preserves the repaired `EIS-R28b` coefficient scope. |
| $V^{\mathrm{leg}}$ | $\operatorname{Span}^{\mathrm{leg}}_{u,z}$ | Canonical `EIS-R30` signed image. |
| $\Phi_{u,z}$ | Reserved as an open proposed map only | $\Phi$ is already used for the Frobenius cell bijection; any future map needs a nonconflicting canonical name. |

## 4. Strategy And Compute Boundary

The BHC route is a guarded subarchitecture of `IA-12/D4`, not a replacement
for cyclic multiscale classification and not a new IA epoch. It creates the
new theory debt `IA-12/D11`: determine whether the positive carry object has
a support-preserving legal categorical lift and whether any exact
correspondence propagates split points.

`IA12-CDIR-02` remains the active compute companion. Its signed Phase 04 is
unchanged and typable. A categorical comparison is not yet typable: it must
wait for a finite invariant, a defined legal exact/Serre/thick subcategory,
and a witness-preserving relative obstruction. Small cell-incidence checks
may later falsify proposed correspondences, but none is authorized here.

Packet 13.4 is outside this integration and was not edited.
