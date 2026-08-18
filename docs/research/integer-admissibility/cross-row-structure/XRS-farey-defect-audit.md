# XRS Farey Coupled-Defect Audit

Date: 2026-08-16

Status: Group D verification complete; `FR-5`--`FR-11` proved after scope,
overlap, numerical, and symbol repairs; the exact fixed-profile content of
`FR-12` promoted as a closure normal form; proposed coupled-search and
ancestor-hierarchy exclusions remain open

## Source And Boundary

The audited byte-exact source is
[cross-row-farey-return-20260815.txt](./snapshots/cross-row-farey-return-20260815.txt),
SHA-256
`86971dbed257473f755fd3d5139b3b9744a9370bb34edb8d6884e98a66065e99`.
Temporary claim keys and routing come from the
[2026-08-15 intake map](../theory-return-intake-2026-08-15.md).

This audit addresses only Group D. It imports the Group B torsion firewall,
the canonical legal bridge and Knight ordering, the `IA-R3.35` dense
repayment/orbit identity, and the `CCA-R9`--`CCA-R11` strict-record root and
first-surviving state bound. It does not launch the proposed coupled-parent
computation or alter strategy.

## Claim Disposition

| Claim | Disposition | Promotion |
|---|---|---|
| `FR-5` | Proved for every legal rational profile on a positive child with determinant-one upper/lower parents of opposite error sign. The gap vector is positive rational in general and positive integral under integer admissibility. On this row class it strengthens the existing low-height factor-two theorem; under admissibility it is exactly the canonical dense boundary repayment. | `XRS-R12.1`--`XRS-R12.4` |
| `FR-6` | Proved as the algebraic $d$-stride factorization through the determinant-one gap vector. It is an elimination corollary inside `XRS-R12`, not an independent architecture. | `XRS-R12.5` |
| `FR-7` | Proved after replacing the collision-prone defect $q$ and auditing physical block lengths. The defect is positive for every legal rational profile and a positive odd integer under admissibility. The parent matrix has determinant $D$ and Smith form $\operatorname{diag}(1,D)$. | `XRS-R13` |
| `FR-8` | Proved with the received signs. The lower endpoint uses $|D_{\mathrm{low}}|/3^{u_{\mathrm{low}}}$ and the upper endpoint uses $D_{\mathrm{up}}/2^{n_{\mathrm{up}}}$; their exact difference is the normalized child determinant. | `XRS-R14` |
| `FR-9` | Proved with the missing lower-parent condition made explicit. The simultaneous least-representative conclusion holds if $x<2^{\ell_{\mathrm{pre}}}\min\{1,|D_{\mathrm{low}}|/D_{\mathrm{up}}\}$; replacing $\ell_{\mathrm{pre}}$ by $u_{\mathrm{up}}$ is a row-uniform sufficient condition. | `XRS-R15` |
| `FR-10` | Proved on the displayed record row using `CCA-R9`--`CCA-R11`. High-precision evaluation with conservative outward rounding reproduces the two normalized parent-error endpoints, and the lower-parent threshold exceeds $2^{61{,}617{,}571{,}399}$, so $x=x_0=x_{\min}<2^{75}$ makes both least-representative reductions automatic. | `XRS-R16.1`--`XRS-R16.6` |
| `FR-11` | The parity-illegal completion identity is proved. The return's broad statement about absence of legality-only contraction is repaired by an explicit witness: the maximal legal bridge on the record row has seam height $42{,}150{,}895{,}612$ and defect/state ratio greater than $2^{42{,}150{,}895{,}575}$. No closure-sensitive no-contraction theorem is claimed. | `XRS-R16.7`--`XRS-R16.8` |
| `FR-12` | The fixed-profile equivalence survives: on the record row, closure is equivalent to equality of the two parent least lifts, oddness, and agreement of the two reconstructed positive integer states. This is an exact normal form for the original endpoint, not a new obstruction. Proposed coupled searches, parent reentry, and ancestor hierarchies remain unrun proposals. | `XRS-R17`; open boundary retained |

## Symbol And Type Reconciliation

| Received notation | Canonical disposition |
|---|---|
| Parent rows $R_+=(N,K)$ and $R_-=(n_-,u_-)$ | Descriptive coordinates $(n_{\mathrm{up}},u_{\mathrm{up}})$ and $(n_{\mathrm{low}},u_{\mathrm{low}})$; this avoids bare row labels and the established plateau use of $K$. |
| $D_+$ and $D_-$ | Typed $D_{\mathrm{up}}>0$ and $D_{\mathrm{low}}<0$; absolute values are explicit when the lower modulus is used. |
| Parent errors $\varepsilon_+,\varepsilon_-$ | Typed $\varepsilon_{\mathrm{up}}$ and $\varepsilon_{\mathrm{low}}$ using the canonical row-error convention $n-u\lambda_3$. |
| Odd-phase states $X_t$ and scaled states $\mathscr Z_r$ | Canonical temporal odd-state notation $x_t$ and scaled coordinates $\widetilde x_r$, matching the `IA-R3.35`/`IA-R5.3` orbit-repayment realization. |
| Global bridge height $H$ | Canonical $\operatorname{ht}(L)$. |
| Seam height $h=L_K$ | Typed $H_{\mathrm{seam}}:=L_{u_{\mathrm{up}}}$; it is a phase value, not a generic superlevel index. |
| Blocks $A,B$ and numerators $\rho_A,\rho_B$ | Physical words $w_{\mathrm{pre}},w_{\mathrm{suf}}$ with $\rho_{\mathrm{pre}},\rho_{\mathrm{suf}}$; this avoids collision with the established AB word classes. |
| Seam defect $q$ | The theorem-local descriptive $\operatorname{fdef}(L)$; bare $q$ remains available for source coefficients and selector data. |
| Least positive notation $[\cdot]^+_M$ in the return | Canonical least nonnegative brackets $[\cdot]_M$. Positivity and oddness prove that the selected residue is also the least positive representative. |
| Coupled lifts $q_+,q_-$ | Typed parent residues $\mu_{\mathrm{up}}(L)$ and $\mu_{\mathrm{low}}(L)$. |
| Farey orbit polynomial | The theorem-local descriptive $\operatorname{Orb}_{\mathrm F}(L;X)$ in the canonical repayment indeterminate $X$. |

No new global persistent symbol is required, so the canonical glossary is
unchanged.

## Farey Phase And Repayment Verification

Let the child be the sum of determinant-one parents. Then

```math
u_{\mathrm{up}}n-n_{\mathrm{up}}u=-1.
```

Advancing $u_{\mathrm{up}}$ odd phases therefore decreases Knight rank by
one. Away from the unique wrap, the complementary block has the exact
lower-parent length and odd count. After the bridge-height powers cancel,
positivity of that block's affine numerator gives

```math
2^{n_{\mathrm{low}}}\widetilde x_r
>3^{u_{\mathrm{low}}}\widetilde x_{r-1}.
```

Since the lower parent has negative row error, this implies strict increase.
The wrap complement has one additional zero and gives

```math
\widetilde x_{u-1}
<2^{1+\varepsilon_{\mathrm{low}}}\widetilde x_0
<2\widetilde x_0.
```

Thus `FR-5` is correct for every legal rational profile. Under integer
admissibility, `IA-R3.35` identifies the scaled-orbit polynomial with
$\beta_{\mathcal V_L}^{(2)}$ and its $X-1$ difference with
$\beta_{Q_L^{\mathrm K}}^{(2)}$. The positive Farey gap vector is therefore
not a new repayment object. It does, however, prove positivity of the
existing boundary repayment on this determinant-one row class without the
low-height hypothesis of `CBR-R7`.

Once the determinant-one difference is fixed, every same-orientation
$d$-stride difference satisfies

```math
(X^d-1)\operatorname{Orb}_{\mathrm F}
=(1+X+\cdots+X^{d-1})(X-1)\operatorname{Orb}_{\mathrm F}.
```

This verifies `FR-6` as overlap and elimination rather than a new linear
cross-row interface.

## Seam System And Sign Verification

The phase $u_{\mathrm{up}}$ has mechanical physical prefix length
$n_{\mathrm{up}}-1$. If its bridge height is $H_{\mathrm{seam}}$, the actual
prefix and suffix lengths are

```math
\ell_{\mathrm{pre}}
=n_{\mathrm{up}}-1-H_{\mathrm{seam}},
\qquad
\ell_{\mathrm{suf}}
=n_{\mathrm{low}}+1+H_{\mathrm{seam}}.
```

The XRS-R12 wrap inequality proves
$\operatorname{fdef}(L)=2^{H_{\mathrm{seam}}+1}x-y>0$. Direct substitution
in the two affine block equations gives

```math
D_{\mathrm{up}}x-\rho_{\mathrm{pre}}
=2^{\ell_{\mathrm{pre}}}\operatorname{fdef}(L),
```

```math
\rho_{\mathrm{suf}}
=3^{u_{\mathrm{low}}}\operatorname{fdef}(L)
+2^{H_{\mathrm{seam}}+1}D_{\mathrm{low}}x.
```

The matrix determinant is
$3^{u_{\mathrm{low}}}D_{\mathrm{up}}
+2^{n_{\mathrm{up}}}D_{\mathrm{low}}=D$. Because its first row contains an
odd determinant and a power of two, the gcd of all entries is one, proving
the received Smith form.

Positivity of the two block numerators gives the strict bounds

```math
2^{H_{\mathrm{seam}}+1}
\frac{|D_{\mathrm{low}}|}{3^{u_{\mathrm{low}}}}x
<\operatorname{fdef}(L)
<2^{H_{\mathrm{seam}}+1}
\frac{D_{\mathrm{up}}}{2^{n_{\mathrm{up}}}}x.
```

The difference of the normalized endpoints has numerator
$3^{u_{\mathrm{low}}}D_{\mathrm{up}}
+2^{n_{\mathrm{up}}}D_{\mathrm{low}}=D$, verifying `FR-8` and its sign.

## Least-Representative Verification

The parent equations give the residue identities

```math
\operatorname{fdef}(L)
\equiv-2^{-\ell_{\mathrm{pre}}}\rho_{\mathrm{pre}}
\pmod{D_{\mathrm{up}}},
```

```math
\operatorname{fdef}(L)
\equiv3^{-u_{\mathrm{low}}}\rho_{\mathrm{suf}}
\pmod{|D_{\mathrm{low}}|}.
```

The upper interval endpoint proves both modulus bounds when

```math
x<2^{\ell_{\mathrm{pre}}}
\min\left\{1,
\frac{|D_{\mathrm{low}}|}{D_{\mathrm{up}}}
\right\}.
```

This is the missing explicit lower-parent condition in the return. Since
$\ell_{\mathrm{pre}}\ge u_{\mathrm{up}}$, replacing the former by the latter
exponent gives a row-uniform sufficient condition. XRS-R1a makes the two
parent moduli coprime, but the theorem does not define a homomorphism between
them: both independent classes select the same small ordinary integer.

## Record-Row Arithmetic Verification

For the displayed three rows, exact integer arithmetic gives both parent and
child cross determinants equal to one. Evaluation at 100-digit precision,
followed by conservative outward rounding, gives

```math
\varepsilon_{\mathrm{up}}
=7.9505338120508670926175639\ldots\times10^{-12},
```

```math
\varepsilon_{\mathrm{low}}
=-6.6540488863878472740183498\ldots\times10^{-12},
```

and

```math
\frac{|D_{\mathrm{low}}|}{3^{u_{\mathrm{low}}}}
=4.6122352248971438299374146\ldots\times10^{-12},
```

```math
\frac{D_{\mathrm{up}}}{2^{n_{\mathrm{up}}}}
=5.5108900957543877023998543\ldots\times10^{-12}.
```

The conservative outward bounds promoted in XRS-R16 contain these values.
For the lower-parent size condition,

```math
u_{\mathrm{up}}+n_{\mathrm{low}}-n_{\mathrm{up}}
=61{,}617{,}571{,}400,
```

and the ratio of the two conservative normalized-error bounds exceeds
$1/2$. Therefore

```math
2^{u_{\mathrm{up}}}
\frac{|D_{\mathrm{low}}|}{D_{\mathrm{up}}}
>2^{61{,}617{,}571{,}399}\gg2^{75}.
```

Together with `CCA-R9`'s $x=x_0=x_{\min}$ identification and `CCA-R11`, this
verifies simultaneous least representatives for every hypothetical cycle on
the record row.

## Completion And Contraction Boundary

Appending all missing seam zeros to the prefix gives

```math
T_{w_{\mathrm{pre}}0^{H_{\mathrm{seam}}+1}}(x)
=x-\frac{\operatorname{fdef}(L)}
{2^{H_{\mathrm{seam}}+1}}.
```

For an integer-admissible profile the defect is odd, so the completion is
nonintegral. This proves the exact local firewall but does not analyze legal
redistributions of those zeros.

The received magnitude warning needed a witness. On the record row, the
maximal legal bridge $L_t=\lfloor t(n-u)/u\rfloor$ has
$H_{\mathrm{seam}}=42{,}150{,}895{,}612$. The lower normalized parent error
exceeds $4\times10^{-12}>2^{-38}$, hence

```math
\frac{\operatorname{fdef}(L)}x
>2^{42{,}150{,}895{,}575}>1.
```

This is an exact legality-only counterexample to contraction. It is not
integer-admissible and does not refute a future closure-driven seam-height
bound.

## Exact-Equivalence And Overlap Boundary

On the record row, full closure implies that the two parent residues are the
same positive odd least representative by XRS-R16. Conversely, equality of
those residues plus equality and integrality of the two reconstructed states
recreates the exact prefix and suffix affine equations, hence the original
fixed-word endpoint. This proves the `FR-12` equivalence.

The equivalence is a nontrivial coordinate interface but not an independent
obstruction: XRS-R13's Smith form still has cokernel order $D$. It also does
not duplicate `APS-R23`. That theorem treats a same-row inverse-top clipped
parent, snap/parity mismatch, and contracted seam-charge order. XRS-R17
splits one word across two different determinant-one Farey-parent rows and
matches ordinary least representatives in their coprime moduli.

No theorem here proves that the two least lifts cannot match, that a legal
parent completion preserving the defect exists or fails, or that one bridge
cannot satisfy a hierarchy of ancestor defects. Those are proposals for the
later computation-design and strategy groups.
