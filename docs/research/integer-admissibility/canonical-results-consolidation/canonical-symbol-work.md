# IA Canonical Symbol Work

Date opened: 2026-07-25

Status: accepted live symbol design assembled for external review; migration deferred

## Seed Context

This ledger records accepted notation strategy and unresolved symbol decisions for the IA canonical consolidation. It does not itself authorize edits to `ia-canonical-results.md`, source results files, the project-wide glossary, equation labels, or theorem numbers.

The presumptive canonical center is the established IA-R1--IA-R6 framework. The seven later family candidates, three standalones, and their 109 independently citable source results remain verified and fully inventoried, but most may ultimately remain historical results under their source labels. Symbols needed only by those historical families do not enter the core glossary merely because they appeared in the completed promotion audit.

Each symbol decision must record:

1. the canonical mathematical object and coordinate domain;
2. the proof structures in which it is used;
3. related realizations that should retain the same base;
4. unrelated historical meanings that must be separated;
5. the accepted canonical notation, if decided;
6. historical aliases to preserve in provenance; and
7. migration debts, without performing the migration in this ledger.

The active evidence files are:

- [`canonical-symbol-collision-audit.md`](./canonical-symbol-collision-audit.md);
- [`canonical-symbol-lexical-inventory.csv`](./canonical-symbol-lexical-inventory.csv);
- [`../ia-canonical-symbol-glossary.md`](../ia-canonical-symbol-glossary.md), which remains a draft until the core decisions close; and
- the supplied structural notation review summarized in Entry 1.

## Entry 1: Core-First Adoption Strategy

**Status: Accepted strategy 2026-07-25; implementation deferred.**

The canonical notation program is reorganized around IA-R1--IA-R6 rather than around automatic promotion of all sixteen top-level topology nodes. The completed family DAG remains consolidation provenance and a promotion analysis, not a commitment to assign every later family an `IA-R*` code.

The adopted design rules are:

1. fix the coordinate-index namespace before choosing object symbols;
2. reserve each base glyph for one semantic family;
3. retain a base under coordinate transport only when an explicit canonical map, reindexing, factorization, or specialization relates the forms;
4. use descriptive operators for secondary scalar invariants;
5. do not separate unrelated persistent objects only by font, capitalization, boldface, or semantic superscripts;
6. keep theorem-local variables local and prohibit reuse of a reserved persistent base in the same theorem or proof block; and
7. require source-text and rendered-form ambiguity checks before migration.

The provisional coordinate namespace is:

| Index | Canonical coordinate |
|---|---|
| $j$ | Physical phase in $\mathbb Z/n\mathbb Z$ |
| $t$ | Chronological odd-step or temporal bridge phase in $\mathbb Z/u\mathbb Z$ |
| $r$ | Knight rank in $\mathbb Z/u\mathbb Z$ |
| $s$ | Sheet index in $\mathbb Z/d\mathbb Z$ |
| $i$ | Contracted source or span index |
| $h$ | Bridge superlevel |
| $p$ | Rational prime |
| $e$ | Prime-power or valuation depth |
| $k,\ell,m$ | Theorem-local integers with declared domains |

This namespace remains provisional until the current transfer element $h$ is renamed; $h$ cannot simultaneously be a persistent transfer element and the canonical superlevel index.

No notation migration begins until the four first-order collision decisions close:

1. zero-gap word versus closure gap;
2. transfer element;
3. transfer and Green operators; and
4. Knight subgroup.

## Entry 2: Zero-Gap Word And Physical Lift Coordinate

**Status: Accepted semantic decision 2026-07-25; migration deferred.**

### Canonical object

The temporal zero-gap word is foundational. For odd-step phase $t\in\mathbb Z/u\mathbb Z$, its component is the number of zero steps following odd step $t$. It is used in:

- physical-to-odd-phase elimination;
- the odd-phase transfer operator;
- the exact bridge reconstruction identity;
- the bridge gauge relation;
- rooted translation numerators and their rotational minimum;
- legal bridge characterization; and
- gap-compressed carry formulas.

The accepted canonical notation is

```math
\boxed{\mathbf g=(g_t)_{t\in\mathbb Z/u\mathbb Z}.}
```

The bridge identity becomes

```math
\boxed{g_t=a_t+L_t-L_{t+1}.}
```

The symbols $\mathbf g$ and $g_t$ are reserved for this temporal zero-gap object. Historical source notation $\boldsymbol\gamma=(\gamma_t)_t$ is retained only in source files and provenance. Scalar $\gamma$ remains available exclusively for the coprime Knight unit.

### Derived representative object

The historical physical closure gap

```math
g_j^{\mathrm{old}}
=\frac{R_j-X_j}{2^{n-1}}
```

is not retained as a separate canonical object. It is a scalar multiple of the already established physical lift coordinate

```math
\boxed{
\upsilon_j
=\frac{X_j-R_j}{2^n},
\qquad
g_j^{\mathrm{old}}=-2\upsilon_j.}
```

The lift coordinate has the direct arithmetic meaning

```math
X_j=R_j+2^n\upsilon_j,
```

and the physical carry recurrence

```math
2\upsilon_{j+1}
=3^{w_j}\upsilon_j-\kappa_j.
```

It lives in the physical lift equation, least-residue versus fixed-profile comparison, integral-lift rigidity, carry and overflow arguments, and terminal lift-zero reductions. On an integral positive branch, $\upsilon_j\in\mathbb Z_{\ge0}$.

### Adoption boundary

Canonical prose will use:

- $\mathbf g=(g_t)_t$ for temporal zero-gap counts; and
- $\upsilon=(\upsilon_j)_j$ for the physical lift profile.

It will not introduce another persistent symbol for the closure gap, integral closure error, or normalized closure error when these are fixed scalar transforms of $\upsilon_j$. The historical translations involving $g_j^{\mathrm{old}}$, $E_j$, and $\mathfrak e_j$ belong in provenance.

No source result file is renamed. Later migration must update only the canonical layer and its glossary, then validate every transformed identity against the unchanged source statements.

## Active Decision Queue

1. Rename the transfer element currently denoted $h$.
2. Unify the related transfer operators and distinguish forward operators from genuine Green inverses.
3. Rename the Knight subgroup without colliding with Knight rings or the Green-operator family.
4. Complete the core-only glossary after those decisions.
5. Prepare, but do not yet execute, the exact old-to-new migration map for IA-R1--IA-R6.

## Entry 3: Transfer Factor, Principal Ideal, And The Reserved F-Family

**Status: Accepted semantic decision 2026-07-25; migration deferred.**

### Canonical object

The element historically denoted

```math
h=2S^cY^{z_0}-3
```

is the distinguished transfer factor in the sheet Knight ring. It is foundational to:

- representation of the mechanical transfer by ring multiplication;
- the cyclic obstruction quotient and Smith form;
- the exact cofactor identity;
- integral repayment and simultaneous boundary repayment; and
- the coprime polynomial quotient.

The accepted canonical notation is

```math
\boxed{
f_d:=2S^cY^{z_0}-3
\in\mathscr K_d.}
```

Its principal transfer ideal is

```math
\boxed{
\mathfrak f_d:=(f_d)\subseteq\mathscr K_d.}
```

These are related forms of one semantic family: $f_d$ is the ring element and $\mathfrak f_d$ is the principal ideal it generates. Multiplication by the element remains provisionally $m_{f_d}$ until the transfer/Green operator decision fixes the canonical operator family.

The core identities will eventually read

```math
f_dW=D,
\qquad
f_dU=V,
\qquad
\mathscr K_d/\mathfrak f_d
\cong\mathbb Z/D\mathbb Z.
```

The coprime specialization is

```math
\boxed{f_1=2Y^z-3.}
```

The historical transfer-element alias $h$ remains unchanged in source files and is recorded only in provenance after migration. This releases $h$ for the bridge-superlevel index required by the fixed coordinate namespace.

### F-family cleanup

The base $f$ is reserved for the transfer-factor family. The following conflicting uses must move during canonical migration:

1. The coprime modulus polynomial

   ```math
   f=Y^u-2
   ```

   becomes

   ```math
   P_2(Y):=Y^u-2.
   ```

2. A local sheet-defect polynomial

   ```math
   f(Y)=\sum_j\delta_jY^j
   ```

   becomes

   ```math
   \delta(Y):=\sum_j\delta_jY^j.
   ```

3. The uppercase quantity $F(L)$ and the rooted family $F_i(\mathbf g)$ are translation numerators. They must join the canonical $\rho$-family rather than remain unrelated objects distinguished from $f_d$ only by capitalization:

   ```math
   F(L)\longrightarrow\rho(L),
   \qquad
   F_i(\mathbf g)\longrightarrow\rho_i(\mathbf g).
   ```

The exact argument conventions for $\rho(L)$ and $\rho_i(\mathbf g)$ will be checked during the migration-map pass so that they remain visibly compatible with the physical translation numerators $\rho_j(w)$.

### Rejected alternatives

- $\digamma_d$ was source-text free but rejected because its spoken name is too close to the scalar Knight unit $\gamma$ and its renderer portability is less certain.
- $\mathfrak f_d$ alone was rejected for the element because fraktur is better used for the generated principal ideal.
- $\mathsf f_d$ and $\mathrm f_d$ were rejected because they distinguish the object only by font.
- $\phi_d$, $\varphi_d$, and $\mathcal F_d$ were rejected because their families already carry phase, cyclotomic, Fourier, or function-space meanings.

No canonical or source theorem file is changed by this strategy decision.

The first item in the earlier active decision queue is now closed. The remaining queue begins with transfer/Green operator reconciliation, followed by the Knight subgroup.

## Entry 4: Transfer Operators And Genuine Green Operators

**Status: Accepted semantic decision 2026-07-25; migration deferred.**

### Forward transfer family

The physical, odd-phase, mechanical-bridge, Knight-ring, and outer-sheet operators belong to one forward-transfer architecture. Their common canonical base is $\mathsf A$. Coordinate tags are legitimate here because the realizations are connected by proved integral elimination, gauge transport, a unimodular intertwiner, or an exact factorization; they are not unrelated objects separated only typographically.

The accepted canonical hierarchy is:

| Canonical notation | Domain | Historical notation | Mathematical role |
|---|---|---|---|
| $\mathsf A_w^{\mathrm{ph}}:\mathbb Z^n\to\mathbb Z^n$ | Physical phases $j\in\mathbb Z/n\mathbb Z$ | $A_w$ | Physical cyclic branch transfer |
| $\mathsf A_{\mathbf g}^{\mathrm{odd}}:\mathbb Z^u\to\mathbb Z^u$ | Temporal odd phases $t\in\mathbb Z/u\mathbb Z$ | $\mathcal B_{\boldsymbol\gamma}$ | Integral zero-gap elimination |
| $\mathsf A_a^{\mathrm{br}}:\mathbb Z^u\to\mathbb Z^u$ | Mechanical bridge coordinates; also preserves $\operatorname{Lat}(L)$ | $\mathcal G_a$ | Fixed mechanical bridge transfer |
| $\mathsf A_{f_d}^{\mathrm{ring}}:\mathscr K_d\to\mathscr K_d$ | Sheet Knight ring | $m_h$ | Multiplication by the transfer factor $f_d$ |
| $\mathsf A_d^{\mathrm{out}}:\mathbb Z^d\to\mathbb Z^d$ | Outer sheet coordinates $s\in\mathbb Z/d\mathbb Z$ | $\mathcal T_d$ | Reduced outer sheet transfer |

Their defining formulas are

```math
(\mathsf A_w^{\mathrm{ph}}v)_j
=2v_{j+1}-3^{w_j}v_j,
```

```math
(\mathsf A_{\mathbf g}^{\mathrm{odd}}x)_t
=2^{g_t+1}x_{t+1}-3x_t,
\qquad
(\mathsf A_a^{\mathrm{br}}y)_t
=2^{a_t+1}y_{t+1}-3y_t,
```

```math
\mathsf A_{f_d}^{\mathrm{ring}}=m_{f_d},
\qquad
(\mathsf A_d^{\mathrm{out}}\mathbf r)_s
=\mathsf U r_{s+1}-\mathsf V r_s.
```

The proved relations that justify the common base are:

```math
P\mathsf A_w^{\mathrm{ph}}Q
=I_z\oplus\mathsf A_{\mathbf g}^{\mathrm{odd}}
```

for unimodular integer matrices $P,Q$;

```math
\mathsf A_{\mathbf g}^{\mathrm{odd}}D_L
=D_L\mathsf A_a^{\mathrm{br}};
```

```math
\mathsf A_{f_d}^{\mathrm{ring}}\Psi_d
=\Psi_d\mathsf A_a^{\mathrm{br}};
```

and

```math
f_dW_{\mathrm{in}}=\mathsf U S-\mathsf V.
```

The last identity makes $\mathsf A_d^{\mathrm{out}}$ an exact outer factor of the ring transfer after the established cyclic sheet orientation. It does not make the $d$-dimensional outer circuit another coordinate basis for the full $u$-dimensional operator, so the `out` tag must remain explicit.

The mechanical numerators historically denoted $A_t$ move to the accepted translation-numerator $\rho$-family under Entry 3. Generic circuit coefficients $A_i$ remain theorem-local. Consequently, reserving the persistent $\mathsf A$ base for forward transfer operators does not rely on font alone to distinguish unrelated canonical objects.

### Genuine Green family

The base $\mathsf G$ is reserved exclusively for genuine source-to-response inverse operators. The foundational bridge Green operator is

```math
\boxed{
\mathsf G_a^{\mathrm{br}}
:=
\left(\mathsf A_a^{\mathrm{br}}\otimes\mathbb Q\right)^{-1}.}
```

For nonnegative forcing it is the unique positive cyclic response operator. The historical expression

```math
\mathcal G_a^{-1}b
```

therefore becomes simply

```math
\mathsf G_a^{\mathrm{br}}b.
```

In particular, the exact bridge response and point-source column become

```math
Z
=\sum_{h\ge1}2^{-h}
\mathsf G_a^{\mathrm{br}}\mathbf1_{\{L\ge h\}},
\qquad
Z^{(p)}
=\frac12\mathsf G_a^{\mathrm{br}}e_p.
```

Transported inverses may be introduced only where a canonical statement uses them:

```math
\mathsf G_{f_d}^{\mathrm{ring}}
:=
\left(\mathsf A_{f_d}^{\mathrm{ring}}\otimes\mathbb Q\right)^{-1}
=\frac1D m_W,
```

```math
\mathsf G_d^{\mathrm{out}}
:=
\left(\mathsf A_d^{\mathrm{out}}\otimes\mathbb Q\right)^{-1}
=\frac1D m_{W_{\mathrm{out}}}.
```

The integral elements and polynomials $W$, $W_{\mathrm{in}}$, $W_{\mathrm{out}}$, $W_2$, and $W_3$ are cofactors or scaled Green numerators, not Green operators. Canonical prose must replace historical descriptions such as “exact Green inverse” for $W_2$ by “integral Green numerator” or “repayment cofactor.” For example, $f_1W_2=D$ means that $m_{W_2}/D$, not $W_2$ itself, is the rational inverse of multiplication by $f_1$.

No canonical theorem, source result, or project-wide glossary is changed by this decision. The next first-order collision decision is the Knight subgroup.

## Entry 5: Knight Subgroup And Multiplicative Order

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Canonical object

For a prime $p\mid D$ in the coprime positive-$D$ domain, let $\overline\gamma_p\in\mathbb F_p^\times$ be the reduction of the scalar Knight unit. The Knight subgroup is the cyclic subgroup it generates. It controls:

- resonance of finite-field Knight chords;
- the coset of each nonresonant chord value;
- solvability of anchored one-chord equations;
- relative-phase solvability for two homogeneous chords; and
- the prime-adic lifting formula at resonant chord lengths.

No new persistent base glyph is assigned to this subgroup. The accepted canonical notation is the standard generated-subgroup expression

```math
\boxed{
\langle\overline\gamma_p\rangle
=\langle2,3\rangle
\subseteq\mathbb F_p^\times.}
```

Its order is written descriptively:

```math
\boxed{
\operatorname{ord}_p(\overline\gamma_p)
=\operatorname{lcm}\!\left(
\operatorname{ord}_p(2),
\operatorname{ord}_p(3)
\right).}
```

Thus the canonical resonance condition is

```math
\operatorname{ord}_p(\overline\gamma_p)\mid \ell,
```

where $\ell$ denotes the theorem-local chord length, and the characteristic coset and membership statements have the forms

```math
(1-\overline\gamma_p^\ell)
\langle\overline\gamma_p\rangle,
```

```math
-\frac{A}
{w(1-\overline\gamma_p^\ell)}
\in\langle\overline\gamma_p\rangle,
```

and

```math
-1\in\langle\overline\gamma_p\rangle
\iff
\operatorname{ord}_p(\overline\gamma_p)
\text{ is even}.
```

Using $\ell$ for the local chord length also avoids colliding with the reserved row divisor $d=\gcd(n,u)$.

### Retired canonical candidates and historical aliases

The current draft notation

```math
\mathsf K_p,
\qquad
o_p^{\mathrm K}
```

must be removed during canonical migration. The base $K$ belongs to the Knight-ring/module family only when used as $\mathscr K$; it must not also denote a finite-field subgroup distinguished merely by font. The received source aliases $H_p,N_p$ remain provenance only.

The externally proposed $G_p^{\mathrm K}$ is rejected because Entry 4 reserves $\mathsf G$ exclusively for genuine Green inverse operators. A capital-gamma name such as $\Gamma_p$ is also unnecessary and would collide with persistent selector and historical run-multiplier notation elsewhere in the repository. Direct generated-subgroup notation is shorter than maintaining and explaining another alias and makes the relation to the scalar Knight unit explicit.

No canonical theorem, source result, project-wide glossary, or historical result file is changed by this decision.

All four first-order collision decisions in Entry 1 are now closed. The next resolution group is the canonical bridge family under temporal, Knight, and sheet organization, together with its height and plateau invariants.

## Entry 6: Canonical Bridge Coordinates, Height, And Plateau Structure

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### One bridge under coordinate organization

The canonical bridge retains the base $L$ under every proved reindexing or block decomposition. Its temporal realization is

```math
L=(L_t)_{t\in\mathbb Z/u\mathbb Z}.
```

On a coprime row, if

```math
r_t=tz\bmod u
```

and $\pi$ is the inverse of $t\mapsto r_t$, its Knight-ordered realization is

```math
\boxed{
L_r^{\mathrm K}:=L_{\pi(r)}
\qquad(0\le r<u).}
```

The historical change of base from $L_t$ to $H_r^{\mathrm K}$ is rejected because the values are the same bridge data under an explicit permutation. The coordinate tag is sufficient and legitimate precisely because this reindexing is canonical.

In the proved concatenated reduced-block domain, the bridge on sheet $s\in\mathbb Z/d\mathbb Z$ is

```math
\boxed{
L^{[s]}=(L_t^{[s]})_{0\le t<u_0}.}
```

This replaces the historical $K^{(j)}$. The notation is used only when the full bridge has explicitly been decomposed into, or constructed by concatenating, its reduced sheet blocks. It does not assert such a decomposition outside that domain.

### Height and exact linear plateau count

The coordinate-independent bridge height is the descriptive invariant

```math
\boxed{
\operatorname{ht}(L)
:=\max_tL_t
=\max_rL_r^{\mathrm K}.}
```

To define the plateau count without relying on an informal phrase, first define the **linear Knight jump set**

```math
\boxed{
\operatorname{Jump}_{\mathrm K}^{\mathrm{lin}}(L)
:=
\left\{
r\in\{1,\ldots,u-1\}:
L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}
\right\}.}
```

The canonical Knight plateau count is

```math
\boxed{
\operatorname{plat}_{\mathrm K}(L)
:=
1+
\#\operatorname{Jump}_{\mathrm K}^{\mathrm{lin}}(L).}
```

This formula is valid for every $u\ge1$. It counts the constant runs in the fixed linear order $0,1,\ldots,u-1$ and deliberately does not identify the endpoints. The linear qualifier prevents confusion with a cyclic jump set, while the Knight tag prevents confusion with temporal plateaux.

The intermediary jump set is mathematically active. For the canonical twisted boundary, the interior support sites are exactly $\operatorname{Jump}_{\mathrm K}^{\mathrm{lin}}(L)$ and the twisted closing coefficient is always nonzero. Hence the plateau-support identity has the exact form

```math
\#\operatorname{supp}Q_L^\partial
=1+
\#\operatorname{Jump}_{\mathrm K}^{\mathrm{lin}}(L)
=\operatorname{plat}_{\mathrm K}(L).
```

Under the established coprime positive-$D$ strip hypotheses, every nonzero legal bridge satisfies the height-rank inequality

```math
\boxed{
\operatorname{ht}(L)
\le
\operatorname{plat}_{\mathrm K}(L)-2.}
```

### Dyadic bridge profile

The persistent dyadic profile joins the same semantic family as its generating polynomial:

```math
\boxed{
v_r(L)
:=
2^{\operatorname{ht}(L)-L_r^{\mathrm K}},}
```

```math
\boxed{
\mathcal V_L(X)
:=
\sum_{r=0}^{u-1}
v_r(L)X^{u-1-r}.}
```

This replaces the historical $d_r(L)=2^{M(L)-H_r^{\mathrm K}(L)}$. The old base $d$ is unavailable because $d=\gcd(n,u)$ is a foundational row parameter. The coefficient base $v$ and polynomial base $\mathcal V$ are related forms of the same dyadic-profile family, not a typographic separation of unrelated objects.

### Manuscript-v2 aliases

The reader-facing manuscript deliberately works in a narrower symbol environment and may retain its explicitly scoped local choices. No manuscript migration is authorized by this canonical decision. The exact correspondence to preserve in provenance is:

| Manuscript-v2 notation | Canonical notation |
|---|---|
| $H_r$ | $L_r^{\mathrm K}$ |
| $M(L)$ or locally declared $M$ | $\operatorname{ht}(L)$ |
| $K(L)$ or locally declared $K$ | $\operatorname{plat}_{\mathrm K}(L)$ |
| $d_r$ | $v_r(L)$ |
| $\gamma_t$ | $g_t$ |
| $\xi$ | Scalar Knight unit $\gamma$ |
| $\mathfrak r_{n,u}$ | Coprime transfer factor $f_1$ |
| $F(L)$ | Translation numerator $\rho(L)$ |

These are publication-local aliases, not competing canonical definitions. Their use is acceptable because the manuscript declares them in a restricted context and does not import the broader all-row transfer, sheet, or collision-heavy notation.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 7: Diagonal Bridge Gauge And Weighted Lattice

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Mathematical structure

For a canonical bridge $L=(L_t)_t$, use the coordinatewise exponential vector

```math
2^L:=(2^{L_t})_{t\in\mathbb Z/u\mathbb Z}
```

and its standard diagonal operator

```math
\operatorname{diag}(2^L)
=\operatorname{diag}(2^{L_0},\ldots,2^{L_{u-1}}).
```

This object lies in

```math
\operatorname{Mat}_u(\mathbb Z)
\cap
\operatorname{GL}_u(\mathbb Q).
```

It is a $\mathbb Q$-linear automorphism and an injective $\mathbb Z$-module endomorphism. It is generally not a unimodular automorphism of $\mathbb Z^u$, because

```math
\det\operatorname{diag}(2^L)
=2^{\sum_tL_t}.
```

Unless $L$ is constant, it is anisotropic coordinate scaling rather than a scalar dilation. Its canonical role is as the diagonal gauge intertwining the odd-phase and mechanical bridge transfers:

```math
\boxed{
\mathsf A_{\mathbf g}^{\mathrm{odd}}
\operatorname{diag}(2^L)
=
\operatorname{diag}(2^L)
\mathsf A_a^{\mathrm{br}}.}
```

### Adoption decision

The gauge receives no separate persistent symbol. Canonical statements use $\operatorname{diag}(2^L)$ directly. The historical $D_L$ is retired because it is unrelated to the row determinant family, while $\mathscr D_L$ is rejected because script type alone would not repair that semantic collision. The proposed $\operatorname{Dil}(L)$ is also rejected: it is less precise than the standard diagonal-operator notation and does not justify another persistent name.

If the diagonal gauge becomes substantially more central in later theory, a standalone symbol may be reconsidered from its then-established mathematical role. No symbol is reserved speculatively now.

The weighted bridge lattice remains a named object:

```math
\boxed{
\operatorname{Lat}(L)
:=
\operatorname{diag}(2^{-L})\mathbb Z^u
=
\left\{
y\in\mathbb Q^u:
2^{L_t}y_t\in\mathbb Z
\text{ for every }t
\right\}.}
```

The diagonal gauge identifies $\operatorname{Lat}(L)$ with $\mathbb Z^u$. The mechanical bridge transfer preserves both lattices, and the exact cokernel comparison is therefore written

```math
\operatorname{coker}
\left(
\mathsf A_a^{\mathrm{br}}:
\operatorname{Lat}(L)\to\operatorname{Lat}(L)
\right)
\cong
\operatorname{coker}\mathsf A_{\mathbf g}^{\mathrm{odd}}
\cong
\operatorname{coker}\mathsf A_w^{\mathrm{ph}}.
```

The historical alias $\Lambda_L$ is retired because it collides with the canonical row ratio $\Lambda_{n,u}$.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 8: Full, Reduced, And Cofactor Determinants

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Canonical determinant family

For

```math
n=dn_0,
\qquad
u=du_0,
\qquad
z=dz_0,
```

retain the reduced dyadic and ternary powers

```math
\boxed{
\mathsf U:=2^{n_0},
\qquad
\mathsf V:=3^{u_0}.}
```

They are a stable paired family throughout the outer-sheet theory. Unrelated persistent objects must not reuse bare $U,V$ in the same sheet-theory statement or proof block.

The full, reduced, and cofactor determinants belong to one semantic family:

```math
\boxed{
D:=2^n-3^u,}
```

```math
\boxed{
D_{\mathrm{red}}
:=
\mathsf U-\mathsf V,}
```

and

```math
\boxed{
D_{\mathrm{cof}}
:=
\frac{D}{D_{\mathrm{red}}}
=
\frac{\mathsf U^d-\mathsf V^d}
{\mathsf U-\mathsf V}
=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}.}
```

Thus the canonical factorization is

```math
\boxed{
D=D_{\mathrm{red}}D_{\mathrm{cof}}.}
```

The shared $D$ base is justified by this exact factorization, not by typography. The semantic subscripts state the mathematical roles:

- $D$ is the full row determinant and cyclic obstruction order;
- $D_{\mathrm{red}}$ is the determinant of the reduced coprime row and the scalar governing seam absorption and the augmentation target; and
- $D_{\mathrm{cof}}$ is the geometric determinant cofactor contributed by the $d$-sheet decomposition and the scalar governing the augmentation-zero sheet obstruction.

Canonical identities consequently take forms such as

```math
0\longrightarrow
\mathbb Z/D_{\mathrm{cof}}\mathbb Z
\longrightarrow
\mathbb Z/D\mathbb Z
\longrightarrow
\mathbb Z/D_{\mathrm{red}}\mathbb Z
\longrightarrow0,
```

```math
\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
=
\gcd(D_{\mathrm{red}},d),
```

and

```math
D_{\mathrm{cof}}
\mid
\Theta(\boldsymbol\delta)
```

for the established outer-sheet cofactor criterion.

### Historical and manuscript aliases

The historical notation maps exactly as follows:

```math
D_0
\longrightarrow
D_{\mathrm{red}},
\qquad
S_d
\longrightarrow
D_{\mathrm{cof}}.
```

The alias $D_0$ does not communicate what the zero signifies. The alias $S_d$ is retired canonically because it makes a scalar determinant factor appear to belong to the sheet-generator $S$ family.

Manuscript v2 may retain $D_0,S_d$ as explicitly scoped publication-local aliases. Source result files and historical provenance retain their existing notation until an authorized migration or source repair.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 9: Row Slope, Separation, And Expansion

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Foundational hierarchy

The foundational row data are the integer pair $(n,u)$ and the universal Collatz slope

```math
\boxed{
\lambda_3:=\log_2 3.}
```

The primary additive row-separation invariant is

```math
\boxed{
\varepsilon_{n,u}
:=
n-u\lambda_3.}
```

It is the signed vertical displacement of the lattice point $(u,n)$ from the critical line $n=u\lambda_3$. The persistent multiplicative and normalized realizations are

```math
\boxed{
\Lambda_{n,u}
:=
\frac{2^n}{3^u}
=2^{\varepsilon_{n,u}},}
```

and

```math
\boxed{
\bar\varepsilon_{n,u}
:=
\frac{\varepsilon_{n,u}}u
=\frac nu-\lambda_3.}
```

These four symbols are retained canonically because they represent distinct, repeatedly used interfaces:

- $\lambda_3$ is the universal target slope;
- $\varepsilon_{n,u}$ is the total additive or Diophantine separation;
- $\Lambda_{n,u}$ is the total multiplicative transfer expansion; and
- $\bar\varepsilon_{n,u}$ is the separation per odd step.

The lowercase and uppercase lambda forms are permitted because their roles are mathematically connected by the displayed row-separation identity, not because capitalization alone is being used to separate unrelated objects. The barred epsilon is likewise an exact normalization of the same epsilon family.

For positive-denominator rows,

```math
\boxed{
D>0
\iff
\varepsilon_{n,u}>0
\iff
\Lambda_{n,u}>1
\iff
\bar\varepsilon_{n,u}>0.}
```

### Explicit transforms and scoped aliases

The natural-log linear form is

```math
n\log2-u\log3
=
(\log2)\varepsilon_{n,u}
=
\log\Lambda_{n,u}.
```

It does not receive another persistent canonical symbol. Canonical statements use one of these explicit forms. The historical or manuscript notation $\mathcal L$ or $\mathcal L_{n,u}$ may remain a theorem-local abbreviation inside a logarithmic-form estimate after its definition and scope are stated.

The per-odd-step expansion is written explicitly as

```math
\boxed{
\Lambda_{n,u}^{1/u}
=
2^{\bar\varepsilon_{n,u}}.}
```

The historical bare $\eta$ is retired canonically because the expression is short and because the eta family is needed for terminal-residue notation elsewhere.

The normalized determinant gap is written explicitly as

```math
\boxed{
\frac D{2^n}
=
1-\Lambda_{n,u}^{-1}
=
1-2^{-\varepsilon_{n,u}}.}
```

The historical bare $\delta$ is retired for this row scalar because the delta family is reserved for defects and source discrepancies. Manuscript v2 may retain a locally declared $\delta=D/2^n$ within its narrow proof context.

Thus the canonical dependency chain is

```math
(n,u),\lambda_3
\longrightarrow
\varepsilon_{n,u}
\longrightarrow
\left(
\Lambda_{n,u},
\bar\varepsilon_{n,u}
\right),
```

with natural-log separation, per-step expansion, and normalized determinant gap written as explicit transforms.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 10: Knight And Sheet Boundary Architecture

**Status: Accepted strategy 2026-07-26; cap-family attachment audit pending; migration deferred.**

### Knight boundary

The canonical Knight boundary is the unimodular twisted-difference map

```math
\boxed{
\partial^{\mathrm K}:
\mathbb Z^u
\longrightarrow
\mathbb Z[X]_{<u},}
```

defined by

```math
\boxed{
\partial^{\mathrm K}v
=
(2v_0-v_{u-1})
+
\sum_{r=1}^{u-1}
(v_r-v_{r-1})X^{u-r}.}
```

The canonical bridge boundary polynomial is

```math
\boxed{
Q_L^{\mathrm K}
:=
\partial^{\mathrm K}\mathbf v(L),}
```

where

```math
\mathbf v(L)
=
(v_r(L))_{r=0}^{u-1},
\qquad
v_r(L)
=
2^{\operatorname{ht}(L)-L_r^{\mathrm K}}.
```

Its dense bridge polynomial remains

```math
\boxed{
\mathcal V_L(X)
:=
\sum_{r=0}^{u-1}
v_r(L)X^{u-1-r}.}
```

With the modulus polynomial $P_2(X)=X^u-2$, the boundary identity is

```math
\boxed{
Q_L^{\mathrm K}
=
(X-1)\mathcal V_L
-v_0(L)P_2(X).}
```

The coordinate tag $\mathrm K$ replaces the historical dimension label in $\partial_u$ and the construction label in $Q_L^\partial$. It records the actual organization in which the boundary is formed.

### Split sheet boundary complex

The sheet construction is a split exact two-map complex, not one isolated boundary operator. Its canonical maps are

```math
\boxed{
\partial_0^{\mathrm{sh}}:
\mathscr K_d
\longrightarrow
\mathscr K_d^2,}
```

```math
\boxed{
\partial_0^{\mathrm{sh}}V
:=
\bigl(
(Y-1)V,
(S-1)V
\bigr),}
```

and

```math
\boxed{
\partial_1^{\mathrm{sh}}:
\mathscr K_d^2
\longrightarrow
\mathscr K_d,}
```

```math
\boxed{
\partial_1^{\mathrm{sh}}(P,Q)
:=
(S-1)P-(Y-1)Q.}
```

The exact structural statement is

```math
\boxed{
0
\longrightarrow
\mathscr K_d
\mathrel{\mathop{\longrightarrow}^{\partial_0^{\mathrm{sh}}}}
\mathscr K_d^2
\mathrel{\mathop{\longrightarrow}^{\partial_1^{\mathrm{sh}}}}
\mathscr K_d
\longrightarrow
0.}
```

The subscripts $0,1$ record the stages of this complex; they are not row dimensions. The historical $\partial_d$ maps to $\partial_0^{\mathrm{sh}}$, while the historical compatibility map $\delta$ maps to $\partial_1^{\mathrm{sh}}$. This releases $\delta$ for the defect family.

For a local sheet source $V$, the components

```math
(Q_Y,Q_S)
:=
\partial_0^{\mathrm{sh}}V
```

remain legitimate local $Q$-family objects.

### Strict reservation of the Q-family

Persistent capital $Q$ is reserved strictly for source, boundary, or cap polynomials belonging to the canonical circuit-polynomial family. Lowercase $q$ may denote a local source coefficient or the coefficient vector of a declared $Q$.

The reservation admits:

- $Q_L^{\mathrm K}$, the canonical Knight boundary polynomial;
- $Q_Y,Q_S$, locally declared components of a sheet boundary;
- a generic polynomial $Q$ when it is the source of a repayment, boundary, content, or resultant statement; and
- a cap polynomial only after an explicit attachment, specialization, reversal, or canonical transform identifies it with this circuit family.

The reservation excludes unrelated persistent uses such as:

- return or lift-zero quality;
- dyadic or ternary mass;
- a comparison coordinate;
- a triangular quotient;
- a selector-inherited residue label; and
- a generic scalar merely called $Q$.

Those meanings must receive descriptive notation during migration. Calligraphic $\mathcal Q$ is not introduced merely to distinguish the polynomial family typographically; plain $Q$ is sufficient because the base is strictly reserved.

### Pending cap audit

The historical cap symbols $Q_J$ and $P_J$ are not yet renamed canonically. Before admitting $Q_J^{\mathrm K}$, the migration pass must prove and record whether each retained cap polynomial is:

1. a direct output of $\partial^{\mathrm K}$;
2. a specialization of $Q_L^{\mathrm K}$;
3. a reciprocal or reversal transform with an explicitly fixed convention; or
4. a distinct polynomial that must receive another base.

This audit prevents the $Q$ reservation from becoming mere collation.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this strategy decision.

## Entry 11: Cap Polynomials As Rerooted Knight Boundaries

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Exact attachment

Let

```math
J\subseteq\{1,\ldots,u-1\}
```

be a legal height-one cap support, and let $L_J$ be the associated bridge in Knight order:

```math
(L_J)_r^{\mathrm K}
=
\mathbf1_J(r).
```

Since $\operatorname{ht}(L_J)=1$, its dyadic profile is

```math
v_r(L_J)=2-\mathbf1_J(r),
```

and its canonical Knight boundary is

```math
\boxed{
Q_{L_J}^{\mathrm K}
=
2-\partial^{\mathrm K}\mathbf1_J.}
```

Put

```math
B:=1+\max J.
```

The canonical cap polynomial is the exact monomial rerooting of this boundary in the Knight quotient:

```math
\boxed{
Q_J^{\mathrm K}
:=
\left[
X^{B-u}Q_{L_J}^{\mathrm K}
\right]_{X^u=2}.}
```

Here the brackets denote the unique degree-$<u$ representative modulo the modulus polynomial

```math
P_2(X)=X^u-2.
```

For a two-interval cap

```math
J
=
[a,a+r-1]
\sqcup
[a+r+g,a+r+g+t-1],
```

this definition gives

```math
\boxed{
Q_J^{\mathrm K}(X)
=
1-X^t+X^{t+g}-X^{t+g+r}+X^B,}
```

which is exactly the historical cap polynomial. Thus $Q_J^{\mathrm K}$ is admitted to the strictly reserved $Q$-family by a proved canonical transform, not by coefficient-pattern similarity.

### Reciprocal representative

Define the cap support polynomial

```math
I_J(X)
:=
\sum_{r\in J}X^r.
```

The reciprocal representative of the same cap boundary is

```math
\boxed{
\widetilde Q_J^{\mathrm K}(X)
:=
X^B Q_J^{\mathrm K}(X^{-1})
=
1-(1-X)I_J(X).}
```

The historical symbol $P_J$ is retired in favor of $\widetilde Q_J^{\mathrm K}$. The tilde is legitimate because the displayed reversal is an exact transform of the same polynomial object. This also leaves the persistent $P$-family available for modulus polynomials such as $P_2(X)$.

### Consequences for the Q reservation

The canonical $Q$-family now contains:

- the bridge boundary $Q_L^{\mathrm K}$;
- the rerooted legal-cap boundary $Q_J^{\mathrm K}$;
- its reciprocal representative $\widetilde Q_J^{\mathrm K}$;
- the local sheet-boundary components $Q_Y,Q_S$; and
- a generic source polynomial $Q$ in boundary, repayment, content, or resultant statements.

No unrelated quality, mass, comparison coordinate, quotient scalar, or selector label may use persistent capital $Q$.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 12: Repayment Green Maps, Cofactors, And Resultants

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Quotient rings and modulus family

In the coprime domain define

```math
\boxed{
\mathscr A_2
:=
\mathbb Z[X]/(P_2),
\qquad
P_2(X):=X^u-2,}
```

and

```math
\boxed{
\mathscr A_3
:=
\mathbb Z[X]/(P_3),
\qquad
P_3(X):=X^n-3.}
```

The shared $P$ base is reserved here for the related binomial modulus-polynomial family. The subscript records the distinguished constant term, not a coordinate dimension.

### Integral scaled-inverse cofactors

The dyadic and ternary repayment cofactors belong to one $W$-family:

```math
\boxed{
W^{(2)}(X)
:=
\sum_{t=0}^{u-1}
3^{u-1-t}(2X^z)^t,}
```

```math
\boxed{
W^{(3)}(X)
:=
\sum_{t=0}^{n-1}
2^{n-1-t}X^{ut}.}
```

They satisfy

```math
\boxed{
f_1W^{(2)}
\equiv
D
\pmod{P_2},}
```

and

```math
\boxed{
P_2W^{(3)}
\equiv
-D
\pmod{P_3}.}
```

The base $W$ is reserved for integral transfer cofactors or scaled-inverse numerators related by the established inner, outer, dyadic, or ternary factorizations. These polynomials are not themselves Green operators.

The historical aliases map as

```math
W_2
\longrightarrow
W^{(2)},
\qquad
W_3
\longrightarrow
W^{(3)}.
```

### Genuine repayment Green maps

The actual inverse operators on the rationalized quotient rings are

```math
\boxed{
\mathsf G_{f_1}^{(2)}
:=
\frac1D m_{W^{(2)}}
\quad\text{on }
\mathscr A_2\otimes\mathbb Q,}
```

and

```math
\boxed{
\mathsf G_{P_2}^{(3)}
:=
-\frac1D m_{W^{(3)}}
\quad\text{on }
\mathscr A_3\otimes\mathbb Q.}
```

These qualify for the reserved $\mathsf G$-family because they are genuine source-to-response inverses:

```math
m_{f_1}\mathsf G_{f_1}^{(2)}
=
\operatorname{id},
\qquad
m_{P_2}\mathsf G_{P_2}^{(3)}
=
\operatorname{id}
```

on the respective rationalized quotient rings.

### Repayment representatives and coefficient vectors

For a degree-bounded source polynomial $Q$, define its canonical rational repayment representatives

```math
\boxed{
\beta_Q^{(2)}
:=
\mathsf G_{f_1}^{(2)}Q
=
\frac1D
[QW^{(2)}]_{P_2},}
```

and

```math
\boxed{
\beta_Q^{(3)}
:=
\mathsf G_{P_2}^{(3)}Q
=
-\frac1D
[QW^{(3)}]_{P_3}.}
```

The brackets denote the canonical degree-bounded representatives in the displayed quotient rings. These repayments always exist rationally. Their exact simultaneous integrality criterion is

```math
\boxed{
Q(\gamma)\equiv0\pmod D
\iff
\beta_Q^{(2)}\in\mathscr A_2
\iff
\beta_Q^{(3)}\in\mathscr A_3.}
```

Their coefficient vectors are

```math
\boxed{
\boldsymbol\beta^{(2)}[Q],
\qquad
\boldsymbol\beta^{(3)}[Q].}
```

Component notation such as $\beta_t^{(2)}[Q]$ is permitted after the coefficient order is declared. The polynomial representative and its coefficient vector share the beta base because they are two typed forms of the same repayment output.

The historical aliases map as

```math
B_Q
\longrightarrow
\beta_Q^{(2)},
\qquad
C_Q
\longrightarrow
\beta_Q^{(3)}.
```

Historical rational-versus-integral variants such as $B_Q^{\mathbb Q}$ do not require separate canonical objects: $\beta_Q^{(2)}$ is rational by definition, and integrality is an explicit property.

### Standard resultant notation

The dyadic and ternary resultant invariants are written

```math
\boxed{
\operatorname{Res}_2(Q)
:=
\operatorname{Res}(Q,P_2),}
```

```math
\boxed{
\operatorname{Res}_3(Q)
:=
\operatorname{Res}(Q,P_3).}
```

This replaces the historical $R_2(Q),R_3(Q)$ and preserves the base $R$ for physical cylinder entrance residues. Under integral repayment,

```math
\operatorname{Res}_2(Q)
=
\pm D\operatorname{Res}(\beta_Q^{(2)},P_2),
```

```math
\operatorname{Res}_3(Q)
=
\pm D\operatorname{Res}(\beta_Q^{(3)},P_3).
```

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 13: Prime-Local Repayment And Resultant Depths

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Distinguished Knight depth

For $p^e\parallel D$, the capped distinguished Knight depth of a source polynomial $Q$ is

```math
\boxed{
\operatorname{depth}_p^{\mathrm K}(Q)
:=
\min\left\{
e,\,
v_p\bigl(Q(\gamma_p)\bigr)
\right\}.}
```

It has the exact repayment realizations

```math
\boxed{
\operatorname{depth}_p^{\mathrm K}(Q)
=
\min\left\{
e,\,
v_p\!\left(
\operatorname{cont}[QW^{(2)}]_{P_2}
\right)
\right\},}
```

and

```math
\boxed{
\operatorname{depth}_p^{\mathrm K}(Q)
=
\min\left\{
e,\,
v_p\!\left(
\operatorname{cont}[QW^{(3)}]_{P_3}
\right)
\right\}.}
```

In a contracted span realization, the same invariant may be computed as the minimum capped valuation of the reconstructed numerator coordinates. This is another realization of $\operatorname{depth}_p^{\mathrm K}(Q)$, not a new depth object.

### All-root resultant depths

The dyadic and ternary all-root depths are

```math
\boxed{
\operatorname{depth}_p^{(2)}(Q)
:=
\min\left\{
e,\,
v_p\bigl(\operatorname{Res}_2(Q)\bigr)
\right\},}
```

```math
\boxed{
\operatorname{depth}_p^{(3)}(Q)
:=
\min\left\{
e,\,
v_p\bigl(\operatorname{Res}_3(Q)\bigr)
\right\}.}
```

At tame primes, define the off-distinguished-root contributions descriptively as

```math
\operatorname{off}_p^{(2)}(Q),
\qquad
\operatorname{off}_p^{(3)}(Q).
```

They satisfy

```math
\boxed{
\operatorname{depth}_p^{(2)}(Q)
=
\min\left\{
e,\,
\operatorname{depth}_p^{\mathrm K}(Q)
+
\operatorname{off}_p^{(2)}(Q)
\right\},}
```

and

```math
\boxed{
\operatorname{depth}_p^{(3)}(Q)
=
\min\left\{
e,\,
\operatorname{depth}_p^{\mathrm K}(Q)
+
\operatorname{off}_p^{(3)}(Q)
\right\}.}
```

The tame-prime hypothesis and the corresponding distinguished $p$-adic lifts must be stated wherever these off-root decompositions are invoked.

The historical aliases map as

```math
d_p
\longrightarrow
\operatorname{depth}_p^{\mathrm K}(Q),
```

```math
a_p
\longrightarrow
\operatorname{depth}_p^{(2)}(Q),
\qquad
b_p
\longrightarrow
\operatorname{depth}_p^{(3)}(Q),
```

```math
s_{2,p}
\longrightarrow
\operatorname{off}_p^{(2)}(Q),
\qquad
s_{3,p}
\longrightarrow
\operatorname{off}_p^{(3)}(Q).
```

### Aggregate admissible divisor

The historical $G_D(Q)$ receives no replacement base symbol because $G$ is reserved for Green inverse operators and the aggregate has a short exact expression:

```math
\boxed{
\gcd\!\left(D,Q(\gamma)\right)
=
\prod_{p^e\parallel D}
p^{\operatorname{depth}_p^{\mathrm K}(Q)}.}
```

Equivalently,

```math
\boxed{
\gcd\!\left(D,Q(\gamma)\right)
=
\gcd\!\left(
D,\,
\operatorname{cont}[QW^{(2)}]_{P_2}
\right).}
```

Here $Q(\gamma)$ is interpreted in $\mathbb Z/D\mathbb Z$; the gcd is independent of the chosen integer representative. The explicit expression makes clear that this is the largest divisor of $D$ modulo which the distinguished source evaluation vanishes.

### Default review rule for the remaining symbol program

The supplied GPT structural recommendations are the default candidates for the remaining resolution groups. Each recommendation is adopted after checking:

1. the exact mathematical type, domain, and coordinate order;
2. whether decorated forms are related by a proved canonical map;
3. collision with decisions already accepted in this ledger;
4. theorem hypotheses and representative conventions; and
5. whether a descriptive expression eliminates the need for another persistent symbol.

A recommendation is modified only when one of these checks supplies an additional constraint, as occurred for the Green reservation, the two-stage sheet boundary complex, and the direct generated-subgroup notation.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 14: Knight-Chord Row Data And Determinant

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Residue convention

For an integer $x$ and positive modulus $u$, write

```math
[x]_u\in\{0,\ldots,u-1\},
\qquad
[x]_u\equiv x\pmod u
```

for the least nonnegative residue.

### Chord-level row data

On a coprime row, for $1\le k<u$, define

```math
\boxed{
u_k^{\mathrm{ch}}
:=
[kz^{-1}]_u.}
```

Because $k\not\equiv0\pmod u$ and $z$ is a unit modulo $u$,

```math
1\le u_k^{\mathrm{ch}}<u,
\qquad
zu_k^{\mathrm{ch}}\equiv k\pmod u.
```

Define the associated chord row length

```math
\boxed{
n_k^{\mathrm{ch}}
:=
\frac{
nu_k^{\mathrm{ch}}-k
}{u}.}
```

It is integral because $n=z+u$ and $zu_k^{\mathrm{ch}}\equiv k\pmod u$. The chord determinant is

```math
\boxed{
D_k^{\mathrm{ch}}
:=
2^{n_k^{\mathrm{ch}}}
-
3^{u_k^{\mathrm{ch}}}.}
```

Thus

```math
(n,u,D)
\longrightarrow
\left(
n_k^{\mathrm{ch}},
u_k^{\mathrm{ch}},
D_k^{\mathrm{ch}}
\right)
```

is a typed passage from full-row data to the row-length, odd-count, and determinant data of the chord with Knight-rank separation $k$. Reusing the bases $n,u,D$ is justified because these quantities have exactly the same mathematical types and binomial determinant construction as their full-row counterparts.

The core identities become

```math
\boxed{
2^{n_k^{\mathrm{ch}}}\gamma^k
\equiv
3^{u_k^{\mathrm{ch}}}
\pmod D,}
```

```math
\boxed{
1-\gamma^k
\equiv
2^{-n_k^{\mathrm{ch}}}
D_k^{\mathrm{ch}}
\pmod D,}
```

and

```math
\boxed{
\gcd(D,D_k^{\mathrm{ch}})
\mid
\gcd(2^k-1,3^k-1).}
```

### Historical aliases and reviewed GPT recommendation

The historical aliases map as

```math
j_k^{\mathrm{ch}}
\longrightarrow
u_k^{\mathrm{ch}},
```

```math
N_k^{\mathrm{ch}}
\longrightarrow
n_k^{\mathrm{ch}},
```

while $D_k^{\mathrm{ch}}$ is retained with its clarified determinant-family status.

The proposed descriptive forms $\operatorname{step}_k^{\mathrm{ch}}$, $\operatorname{exp}_k^{\mathrm{ch}}$, and $\det_k^{\mathrm{ch}}$ are not adopted. Review supplied an additional structural constraint: the first two objects are precisely chord instances of the foundational row counts $u,n$, and the third is their corresponding $D$-family determinant. The symbolic family is shorter, mathematically more precise, and exposes that relationship directly.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 15: Contracted Source Set And Span Coordinates

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Exact occupied-source set

For a Knight-boundary source polynomial $Q$, with temporal coefficient order

```math
q_t=[X^{r_t}]Q,
\qquad
r_t=tz\bmod u,
```

define

```math
\boxed{
\operatorname{Src}(Q)
:=
\left\{
t\in\{0,\ldots,u-1\}:
q_t\ne0
\right\},}
```

and

```math
\boxed{
\operatorname{nsrc}(Q)
:=
\#\operatorname{Src}(Q).}
```

Enumerate this finite set uniquely in increasing temporal order:

```math
0\le
t_1^\star
<
\cdots
<
t_{\operatorname{nsrc}(Q)}^\star
<u,
```

and extend the enumeration cyclically by

```math
t_{\operatorname{nsrc}(Q)+1}^\star
:=
t_1^\star+u.
```

The star marks occupied source positions. It is used only for this typed subset of the corresponding coordinate space.

### Span counts and coordinate transport

For

```math
1\le i\le\operatorname{nsrc}(Q),
```

define the odd-step length, zero-step count, and physical span length by

```math
\boxed{
\ell_i
:=
t_{i+1}^\star-t_i^\star,}
```

```math
\boxed{
z_i
:=
\sum_{t=t_i^\star}^{t_{i+1}^\star-1}
a_t,}
```

```math
\boxed{
n_i^{\mathrm{sp}}
:=
\ell_i+z_i.}
```

The Knight coordinate of the same occupied source is

```math
\boxed{
r_i^\star
:=
[zt_i^\star]_u.}
```

Thus $t_i^\star$ and $r_i^\star$ are related realizations of one source position under the canonical temporal-to-Knight permutation.

The span counts satisfy

```math
\boxed{
\sum_i\ell_i=u,
\qquad
\sum_i z_i=z,
\qquad
\sum_i n_i^{\mathrm{sp}}=n.}
```

Reusing $z$ and $n$ is justified because $z_i$ and $n_i^{\mathrm{sp}}$ are exactly the zero-step and physical-length contributions of the $i$th contracted span. The local $\ell_i$ records its odd-step count without introducing another persistent $u$-decorated family.

### Primitive repayment amplitudes and contracted circuit

For the dyadic repayment coefficient vector $\boldsymbol\beta^{(2)}[Q]$, define

```math
\boxed{
y_i
:=
\frac{
\beta_{t_i^\star}^{(2)}[Q]
}{
3^{\ell_i-1}
}.}
```

Under integral repayment, $y_i$ is integral because the source-free portion of the span forces the displayed power of three. The exact contracted circuit is

```math
\boxed{
2^{n_i^{\mathrm{sp}}}y_i
-
3^{\ell_{i+1}}y_{i+1}
=
q_{t_{i+1}^\star},
\qquad
i\pmod{\operatorname{nsrc}(Q)}.}
```

### Historical aliases

The historical aliases map as

```math
s_i
\longrightarrow
t_i^\star,
\qquad
\sigma_i
\longrightarrow
r_i^\star,
```

```math
m_i
\longrightarrow
\ell_i,
\qquad
\nu_i
\longrightarrow
z_i,
```

```math
\alpha_i
\longrightarrow
n_i^{\mathrm{sp}}.
```

The historical prose instruction to “list the nonzero source positions cyclically” is replaced by the exact set, cardinality, ordered enumeration, and cyclic-extension definitions above.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 16: CRT Pin Moduli, Representatives, Corrections, And Defects

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Strict modulus family

The calligraphic base $\mathcal N$ is reserved strictly for positive CRT modulus generators in the contracted pin system. The competing historical $N$-uses have separate migrations:

```math
N_k^{\mathrm{ch}}
\longrightarrow
n_k^{\mathrm{ch}},
\qquad
\mathbf N^{\mathrm{span}}
\longrightarrow
\operatorname{Num}^{\mathrm{span}}(\mathbf q).
```

For the adjacent pins on $y_i$, define

```math
\boxed{
\mathcal N_i^{\mathrm{pin}}
:=
2^{n_{i-1}^{\mathrm{sp}}}
3^{\ell_{i+1}}.}
```

This is the positive generator of the product CRT modulus formed from the coprime incoming dyadic and outgoing ternary pin moduli.

More generally, the refined modulus for backward radius $b\ge1$ and forward radius $r\ge1$ is

```math
\boxed{
\mathcal N_i^{(b,r)}
:=
\left(
\prod_{j=1}^{b}
2^{n_{i-j}^{\mathrm{sp}}}
\right)
\left(
\prod_{j=0}^{r-1}
3^{\ell_{i+j+1}}
\right).}
```

Thus $\mathcal N$ denotes a genuine adjacent-to-window modulus family, not an isolated decorated integer. No unrelated persistent object may use calligraphic $\mathcal N$.

### Least positive CRT representative

The adjacent pins are

```math
y_i
\equiv
2^{-n_i^{\mathrm{sp}}}
q_{t_{i+1}^\star}
\pmod{3^{\ell_{i+1}}},
```

```math
y_i
\equiv
-3^{-\ell_i}
q_{t_i^\star}
\pmod{2^{n_{i-1}^{\mathrm{sp}}}}.
```

Define $\mu_i^{\mathrm{pin}}$ to be the unique integer satisfying

```math
\boxed{
1
\le
\mu_i^{\mathrm{pin}}
\le
\mathcal N_i^{\mathrm{pin}}}
```

and both displayed congruences. The base $\mu$ remains reserved for least positive CRT representatives; the superscript records the pin system.

### Lift correction

Every positive integral solution has the unique form

```math
\boxed{
y_i
=
\mu_i^{\mathrm{pin}}
+
\mathcal N_i^{\mathrm{pin}}
\tau_i^{\mathrm{pin}},
\qquad
\tau_i^{\mathrm{pin}}
\in
\mathbb Z_{\ge0}.}
```

The symbol $\tau_i^{\mathrm{pin}}$ is the nonnegative lift correction. Historical selector-offset uses of $\tau$ must move to descriptive offset notation and do not compete with this reserved pin meaning.

### Integral pin defect and exact correction circuit

Define

```math
\boxed{
\delta_i^{\mathrm{pin}}
:=
\frac{
q_{t_{i+1}^\star}
-
2^{n_i^{\mathrm{sp}}}
\mu_i^{\mathrm{pin}}
+
3^{\ell_{i+1}}
\mu_{i+1}^{\mathrm{pin}}
}{
2^{n_i^{\mathrm{sp}}}
3^{\ell_{i+1}}
}.}
```

The two adjacent CRT pins imply that $\delta_i^{\mathrm{pin}}\in\mathbb Z$. It belongs to the reserved delta family because it is exactly the defect of the least CRT representatives in the contracted edge equation.

Substitution into that equation gives

```math
\boxed{
2^{n_{i-1}^{\mathrm{sp}}}
\tau_i^{\mathrm{pin}}
-
3^{\ell_{i+2}}
\tau_{i+1}^{\mathrm{pin}}
=
\delta_i^{\mathrm{pin}}.}
```

The exponent $\ell_{i+2}$ is required because

```math
\mathcal N_{i+1}^{\mathrm{pin}}
=
2^{n_i^{\mathrm{sp}}}
3^{\ell_{i+2}}.
```

This corrects the $\ell_{i+1}$ index in the supplied GPT sample recurrence while retaining its semantic symbol strategy.

### Historical aliases

The historical aliases map as

```math
\mu_i
\longrightarrow
\mu_i^{\mathrm{pin}},
\qquad
t_i
\longrightarrow
\tau_i^{\mathrm{pin}},
```

```math
d_i^{\mathrm{pin}}
\longrightarrow
\delta_i^{\mathrm{pin}}.
```

The historical $\mathcal N_i^{\mathrm{pin}}$ is retained with a strict family reservation and a clarified mathematical type rather than replaced by the overloaded congruence keyword $\operatorname{mod}$.

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 17: Weighted Area, Span Costs, And The Pin-Lift Budget

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Weighted layer area

For a legal bridge $L$ and an explicitly declared scalar parameter $\theta$, define

```math
\boxed{
\operatorname{area}(L;\theta)
:=
\sum_{r=0}^{u-1}
\left(1-2^{-L_r^K}\right)
\theta^{u-1-r}.}
```

The arguments make the mathematical type explicit: this is a scalar-valued weighted area functional of the bridge, not another transfer operator or admissibility interval. The historical notation $\mathcal A_\alpha(L)$ is retired. Canonical statements substitute the required value $\theta=2^{1/u}$ directly rather than introducing a persistent overloaded symbol $\alpha$.

### Exact available budget

Define the exact bridge budget

```math
\boxed{
\operatorname{budget}(L)
:=
2^{\operatorname{ht}(L)}
\left[
1-
\left(2^{1/u}-1\right)
\operatorname{area}\!\left(L;2^{1/u}\right)
\right].}
```

This replaces the historical $R_L$, whose base conflicts with the cylinder-residue family. The budget is derived from the weighted layer area and is not a second foundational geometric object.

### Span and pin-lift costs

For the $i$th contracted span, define

```math
\boxed{
\operatorname{cost}_i^{\mathrm{sp}}
:=
2^{r_i^\star/u}
3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right).}
```

This is the positive scalar coefficient contributed by the span to the oriented area identity. Its one-unit pin-lift cost is

```math
\boxed{
\operatorname{cost}_i^{\mathrm{lift}}
:=
\mathcal N_i^{\mathrm{pin}}
\operatorname{cost}_i^{\mathrm{sp}}.}
```

The descriptive common base records that these are two derived forms of one cost family. The supplied GPT proposal $\omega_i^{\mathrm{span}},\omega_i^{\mathrm{lift}}$ is not adopted because $\omega$ is already centrally reserved for the mechanical rooted-loss weights, and the span and lift costs are not instances of that family. The historical $\Phi_i^{\mathrm{span}}$ is retired so that $\Phi$ remains exclusive to cyclotomic polynomials; the historical $W_i^{\mathrm{lift}}$ is retired so that $W$ remains exclusive to repayment cofactors.

### Pin-base gap and exact lift budget

Define

```math
\boxed{
\operatorname{gap}_0^{\mathrm{pin}}(L)
:=
\sum_i
\operatorname{cost}_i^{\mathrm{sp}}
\mu_i^{\mathrm{pin}}
-
\operatorname{budget}(L).}
```

Then the exact pin-lift budget takes the typed form

```math
\boxed{
\operatorname{gap}_0^{\mathrm{pin}}(L)
+
\sum_i
\operatorname{cost}_i^{\mathrm{lift}}
\tau_i^{\mathrm{pin}}
=0.}
```

The descriptive gap notation is retained from the supplied GPT strategy because this scalar is specifically the residual gap after the least positive CRT representatives are inserted into the exact budget. It does not compete with the indexed normalized lift coordinate $\upsilon_j$.

### Certified first-lift lower estimate

For each proper maximal zero-defect block $B$, let $\lambda_B$ be its established nonnegative boundary demand and let $\mathcal W_B$ be its primitive positive block cost. Define

```math
\boxed{
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L)
:=
\sum_B
\lambda_B\mathcal W_B.}
```

The underline is the classical lower-bound marker. This quantity is a certified lower estimate:

```math
\boxed{
\sum_i
\operatorname{cost}_i^{\mathrm{lift}}
\tau_i^{\mathrm{pin}}
\ge
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L).}
```

It is not presently asserted to be an attained minimum or the infimum of the globally admissible correction costs. Therefore neither $\min$ nor $\inf$ is built into its notation. If a later theorem proves attainment and exact minimality, that stronger object may be denoted $\operatorname{cost}_{\min}^{\mathrm{pin}}(L)$.

The corresponding sufficient exclusion criterion is

```math
\boxed{
\operatorname{gap}_0^{\mathrm{pin}}(L)
+
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L)
>0
\Longrightarrow
\text{exclusion}.}
```

The supplied abbreviation $\operatorname{lb}_1^{\mathrm{pin}}$ is rejected because it is opaque, linguistically overloaded, and less precise about the bounded quantity.

### Historical aliases

The historical notation maps as

```math
\mathcal A_\alpha(L)
\longrightarrow
\operatorname{area}(L;\theta),
\qquad
R_L
\longrightarrow
\operatorname{budget}(L),
```

```math
\Phi_i^{\mathrm{span}}
\longrightarrow
\operatorname{cost}_i^{\mathrm{sp}},
\qquad
W_i^{\mathrm{lift}}
\longrightarrow
\operatorname{cost}_i^{\mathrm{lift}},
```

```math
\mathfrak G_0(L)
\longrightarrow
\operatorname{gap}_0^{\mathrm{pin}}(L),
\qquad
\mathfrak L_1^{\mathrm{pin}}(L)
\longrightarrow
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L).
```

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 18: Mechanical Minimax Floor, Numerator, And Orbit Ceiling

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Mechanical minimax floor

Let $w_{\mathrm{mech}}$ denote the canonical mechanical necklace on the fixed positive-denominator row $(n,u)$. Define its floor by

```math
\boxed{
m_{\mathrm{mech}}(n,u)
:=
\min_j X_j(w_{\mathrm{mech}}).}
```

The fixed-row minimax theorem proves the identity

```math
\boxed{
m_{\mathrm{mech}}(n,u)
=
\max_w\min_jX_j(w).}
```

Thus the historical $M(n,u)$ and $m_A$ are not two persistent mathematical objects. They are respectively an extremal characterization and a local alias for the same canonical mechanical floor. The canonical notation names that object once; $\max_w\min_jX_j(w)$ remains an exact theorem formula rather than receiving another symbol.

### Mechanical translation numerator

Define the corresponding integral numerator by

```math
\boxed{
\rho_{\mathrm{mech}}(n,u)
:=
\rho_{\min}(w_{\mathrm{mech}})
=
D\,m_{\mathrm{mech}}(n,u).}
```

This is the historical mechanical trough numerator $M_{u,z}$. It belongs canonically to the $\rho$-family because it is exactly a minimum rooted translation numerator, not merely a generic objective value. The supplied GPT proposal $F_{\mathrm{mech}}(u,z):=F(0)$ is therefore superseded by the stronger semantic consolidation into $\rho_{\mathrm{mech}}$.

The row arguments $(n,u)$ are canonical. The equivalent parametrization by $(u,z)$, where $z=n-u$, may be used theorem-locally but does not create a second persistent form.

### Derived all-orbit ceiling

Define

```math
\boxed{
\overline X_{\mathrm{orb}}(n,u)
:=
\left(\frac32\right)^u
\left(m_{\mathrm{mech}}(n,u)+1\right)-1.}
```

Every phase $X_j$ of a hypothetical positive cycle on the row satisfies

```math
\boxed{
X_j
\le
\overline X_{\mathrm{orb}}(n,u).}
```

The overline is the classical upper-bound marker. This quantity is a proved ceiling obtained from the mechanical floor bound; it is not asserted to be an attained maximum over hypothetical cycles. The supplied name $X_{\max}^{\mathrm{orb}}$ is therefore not adopted because its subscript would overstate the result.

### Dependency order

The semantic order is

```math
w_{\mathrm{mech}}
\longmapsto
m_{\mathrm{mech}}(n,u)
\longmapsto
\rho_{\mathrm{mech}}(n,u)
=D\,m_{\mathrm{mech}}(n,u),
```

with $\overline X_{\mathrm{orb}}(n,u)$ derived separately from $m_{\mathrm{mech}}(n,u)$. The minimax equality characterizes the floor; it does not define an additional quantity.

### Historical aliases

The historical notation maps as

```math
M(n,u)
\longrightarrow
m_{\mathrm{mech}}(n,u),
\qquad
m_A
\longrightarrow
m_{\mathrm{mech}}(n,u),
```

```math
M_{u,z}
\longrightarrow
\rho_{\mathrm{mech}}(n,u),
\qquad
M_{n,u}^{\mathrm{orb}}
\longrightarrow
\overline X_{\mathrm{orb}}(n,u).
```

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 19: Polynomial Support, Height, And Ordered Zero Sets

**Status: Accepted semantic decision 2026-07-26; migration deferred.**

### Standard support and coefficient norm

For a reduced circuit

```math
Q(X)=\sum_r q_rX^r,
```

use the standard definitions

```math
\boxed{
\operatorname{supp}(Q)
:=
\{r:q_r\ne0\},}
```

```math
\boxed{
\lvert\operatorname{supp}(Q)\rvert
=
\#\{r:q_r\ne0\},
\qquad
\lVert Q\rVert_\infty
:=
\max_r|q_r|.}
```

The historical aliases $s_Q$ and $H_Q$ are retired. Support cardinality and coefficient height are standard derived diagnostics of $Q$ and do not require independent single-letter symbols.

### Ordered coefficient-zero sets

On the coprime positive-denominator row, define the Knight-ordered coefficient-zero set by

```math
\boxed{
\mathcal Z_3(Q)
:=
\left\{
t\in\mathbb Z/u\mathbb Z:
q_{\,tz\bmod u}=0
\right\}.}
```

For the dual dyadic ordering, define

```math
\boxed{
\mathcal Z_2(Q)
:=
\left\{
t\in\mathbb Z/n\mathbb Z:
q_{\,tu\bmod n}=0
\right\}.}
```

The subscript records the repayment recurrence whose divisibility grows across the corresponding zero run: ternary for $\mathcal Z_3(Q)$ and dyadic for $\mathcal Z_2(Q)$. The ambient cyclic group and ordering map remain explicit in each definition.

The calligraphic base $\mathcal Z$ is reserved exclusively for ordered coefficient-zero sets of canonical circuit polynomials.

### Longest cyclic-interval length

For a subset $S$ of a declared finite cyclic group, define

```math
\boxed{
\ell_\circ(S)
:=
\max\left\{
|I|:
I\text{ is a cyclic interval and }I\subseteq S
\right\}.}
```

Thus the two repayment zero-run lengths are

```math
\boxed{
\ell_\circ\!\left(\mathcal Z_3(Q)\right),
\qquad
\ell_\circ\!\left(\mathcal Z_2(Q)\right).}
```

This separates the underlying zero-position sets from the scalar statistic extracted from them. The circle on $\ell_\circ$ records cyclic interval length and distinguishes this functional from the contracted odd-step span lengths $\ell_i$ without making the distinction typographic only: both belong to the semantic length family.

The supplied descriptive names $\operatorname{gap}_p(Q)$ and $\operatorname{zrun}_p(Q)$ are not adopted. A zero-position set and the maximum cyclic interval it contains are mathematically more precise than the generic word “gap” or the compressed English abbreviation `zrun`.

### Freeing the Z base

The historical mechanical Green-response aliases

```math
Z
=
\sum_{h\ge1}
2^{-h}
\mathsf G_a^{\mathrm{br}}
\mathbf1_{\{L\ge h\}},
\qquad
Z^{(p)}
=
\frac12
\mathsf G_a^{\mathrm{br}}e_p
```

are retired as persistent canonical symbols. The right-hand expressions already identify the exact responses through the reserved genuine Green operator and may be used directly. This frees the $Z$ base semantically rather than distinguishing unrelated meanings by font.

A later focused audit may introduce a bold response-vector symbol only if repeated canonical use demonstrates that an alias materially improves the statements. Such a symbol must be chosen by mathematical role, audited across font variants, and related explicitly to the $\mathsf G$-family; the present decision does not reserve a replacement prematurely.

The standard integer-ring symbol $\mathbb Z$ is unaffected and does not compete with the reserved coefficient-zero-set family $\mathcal Z$.

### Historical aliases

The historical polynomial diagnostics map as

```math
s_Q
\longrightarrow
\lvert\operatorname{supp}(Q)\rvert,
\qquad
H_Q
\longrightarrow
\lVert Q\rVert_\infty,
```

```math
\ell_3(Q)
\longrightarrow
\ell_\circ\!\left(\mathcal Z_3(Q)\right),
\qquad
\ell_2(Q)
\longrightarrow
\ell_\circ\!\left(\mathcal Z_2(Q)\right).
```

No canonical theorem, source result, manuscript file, or project-wide glossary is changed by this decision.

## Entry 20: Binary Live/Historical Cutoff For Symbol Work

**Status: Accepted workflow decision 2026-07-26.**

The completed sixteen-node family topology is divided into exactly two canonical roles:

1. **Live:** included in the canonical symbol restructuring and eligible for the live `IA-R*` theorem spine.
2. **Historical:** excluded from the canonical symbol restructuring and routed to the `IAH` family register with source labels and artifact-local notation preserved.

IA-R1--IA-R6 are closed and remain live as complete families. Older results already attached to those families are not reconsidered individually.

The additional live nodes are:

- direct AB row-floor bounds;
- boundary complexity and exclusion; and
- the external positive-cycle length bound.

The historical nodes are:

- mixed-radix rho cylinders and Christoffel residuals;
- Sturmian determinant geometry;
- centered-damage and reset geometry;
- run-skeleton and endpoint-clearance geometry;
- selector and terminal arithmetic;
- the universal-loss counterfamily; and
- the span-pin counterexample certificate.

The resulting exact split is

```math
\boxed{
62\text{ live addressable results}
+
47\text{ historical addressable results}
=
109.}
```

Every child inherits its family role. No child-level reconsideration is required for this pass. A historical family may later return to live status if a new proved result imports it into a meaningful row-exclusion or conditioning chain.

Entries 1--19 remain within the live side of the cutoff. Further symbol work is restricted to the nine live nodes. In particular, selector-phase and other historical-family collisions retain their source-local notation and do not enter the canonical glossary.

Historical `IAH-R*` numbering remains deferred until the historical family order is fixed. The present register uses semantic `IAH` family keys and preserves original source labels.

No theorem statement, theorem status, source result code, or canonical symbol migration is changed by this workflow decision.

## Entry 21: Review-Facing Live Symbol Proposal

**Status: Complete 2026-07-26; external review pending and migration
deferred.**

The accepted decisions in Entries 1--20 are assembled in
`proposed-live-canonical-symbols.md`. The proposal is organized by
mathematical object and exact definition before notation, rather than by
historical glyph, so that review can test semantic fit, domain, and coordinate
scope directly.

The proposal covers the fixed index namespace; row and determinant data;
gap, lift, transfer, and Green architecture; Knight organization; bridge
geometry; boundary and cap polynomials; repayment and prime-local data;
Knight chords; contracted spans and CRT pins; lift budgets; mechanical row
bounds; and polynomial diagnostics. It also records explicit decisions not
to introduce a symbol when a standard expression is clearer.

The subsequent coverage audit exposed a residual live-core set that Entries
1--20 do not settle strongly enough for automatic migration: triangular
monodromy, lifted determinant height, the coprime Laurent section, sheet
potential and carries, reduced-block obstruction-code rooting, and the
contracted span matrix/numerator pair. They are marked review-needed rather
than resolved by inference. Entry 11 also closes the cap-family audit left
pending in Entry 10. The original four first-order collisions were already
closed by Entries 2--5.

The existing canonical glossary is now explicitly labeled a stale
pre-adoption draft, and the collision audit is retained as a problem
inventory rather than presented as the current namespace. No theorem,
source, equation-label, or result-number migration occurs before review.

## Entry 22: First Proposal Review Corrections

**Status: Accepted 2026-07-26; proposal updated and migration deferred.**

The rooted loss is renamed
$\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)$, matching the established
manuscript notation and naming its mechanical $L=0$ baseline rather than the
narrower AB presentation. The historical
$\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)$ remains a migration alias.

The contracted-source definition now makes the coordinate transport an
object:

```math
r_t:=[tz]_u,
\qquad
q_t:=[X^{r_t}]Q.
```

Here $r_t$ is the Knight rank corresponding to temporal phase $t$, and
$[X^{r_t}]Q$ is standard coefficient extraction. This replaces the
typographically ambiguous exponent `tz mod u`.

The occupied-source count receives no persistent alias. Canonical prose uses
$\#\operatorname{Src}(Q)$ directly; the proposed
$\operatorname{nsrc}(Q)$ is rejected because it does not improve the
cardinality expression.

The cyclic-interval functional is corrected to

```math
\ell_\circ(S)
:=
\max\left\{
\lvert I\rvert:
I\subseteq S\text{ is a cyclic interval}
\right\}.
```

Using `\lvert` and `\rvert` also prevents raw vertical bars from corrupting
the surrounding Markdown table.

## Entry 23: Global Versus Family-Local Admission Threshold

**Status: Accepted 2026-07-26; proposal narrowed and migration deferred.**

A notation becomes globally canonical only when it belongs to foundational
shared scope or is referenced across multiple live canonical result
families. Repeated use within one `IA-Rk` family justifies at most a
family-local definition.

The superlevel index $h$ and the historical lifted determinant height
$\mathfrak h_t$ are both related to height, but they are not two persistent
members of one height family:

- $h$ is a theorem-local positive integer indexing a threshold
  $\{t:L_t\ge h\}$; and
- $nt-uj_t=r_t+uL_t$ is a derived phase-indexed exponent coordinate in the
  IA-R2 Laurent representation.

Neither is admitted as a global canonical object. The superlevel index
remains local and conventional. The lifted-height identity is written
directly without assigning a replacement symbol.

The source trace places every other residual item inside one canonical
family: triangular monodromy in IA-R1; the Laurent section in IA-R2; sheet
potential, carries, and the reduced-block code in IA-R3; and the contracted
matrix, adjugate numerator, and scalar elimination numerator in IA-R6. The
proposal now records family-local treatments rather than requesting global
glyph reservations. Only the IA-R3-local potential base and exact
reduced-block rooting convention remain to be chosen during migration.

## Entry 24: IA-R3 Sheet Potential And Rooted Block Convention

**Status: Accepted 2026-07-26; proposal updated and migration deferred.**

The sheet potential is fundamentally the affine gauge class of pairs

```math
\boldsymbol\delta
=
q\mathbf1+\mathsf A_d^{\mathrm{out}}\mathbf r,
\qquad
(q,\mathbf r)
\sim
(q-D_{\mathrm{red}}k,\mathbf r+k\mathbf1).
```

No new base glyph is assigned to that class. When a representative is
required, IA-R3 uses
$\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)$ for the unique
representative anchored at sheet zero and
$\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta)$ for the unique
representative with minimum coordinate zero. Their common cyclic gradient is
the primary gauge-invariant object

```math
\mathbf c^{\mathrm{sh}}
:=
\nabla\operatorname{Pot}^{\mathrm{sh}}(\boldsymbol\delta).
```

In the proved concatenated reduced-block domain, the ordered rooted sheet
block is

```math
L_t^{[s]}:=L_{su_0+t},
\qquad
0\le t\le u_0,
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0.
```

Sheet zero and the local temporal root are inherited from the chosen full
bridge root. The forward successor $s\mapsto s+1$ matches
$\mathsf A_d^{\mathrm{out}}$ and the proved sheet-boundary derivative.
Individual blocks are not rerooted, reversed, or identified as necklaces.

The reduced code is evaluated on the corresponding rooted mechanical loss:

```math
\chi_{\mathrm{sh}}(L^{[s]})
:=
\left[
\mathsf U^{-1}
\Delta_{\mathrm{mech},0}^{\mathrm{root}}(L^{[s]})
\right]_{D_{\mathrm{red}}}.
```

This closes the remaining IA-R3-local symbol and rooting decisions without
promoting the potential or code into the global canonical glossary.

## Entry 25: Second External Review Evaluation

**Status: Evaluated 2026-07-26; dedicated review TODO opened and migration
remains blocked.**

The second external review judges the proposal architecturally ready but not
migration-ready. Its required fixes, refinements, mathematical checks,
coverage questions, and document-order recommendation are evaluated in
`canonical-symbol-review-todo.md`.

Most required fixes are accepted: restore the twisted ring and
$\Psi_d$; separate cyclic block coordinates from rooted paths; define or
eliminate ring cofactors; type the prime-power Knight root; type repayment
coefficients and their coordinate transport; remove the generic undeclared
`Pot`; standardize residue conventions; and perform exact cap-orientation and
pin-index checks.

Two literal recommendations are not adopted without modification:

1. the defect polynomial must move into the sheet coordinate, but the source
   evaluation at $\mathsf U/\mathsf V$ and the outer factor
   $\mathsf U S-\mathsf V$ use inverse orientations, so $S$ versus $S^{-1}$
   requires a proved translation check; and
2. replacing $\mathscr A_{2,3}$ by $\mathscr R_{2,3}$ would merely move a
   font-only collision onto the reserved physical-residue base $R$.

The review TODO also narrows the proposed reduced rooted loss to the same
$\Delta_{\mathrm{mech}}^{\mathrm{root}}$ functional evaluated on the declared
reduced row, rather than introducing another decorated loss family. The
proposal remains nonoperative until every migration blocker and the exact
62-result coverage table are closed.

## Entry 26: Ambient Knight Algebra And IA-R1 Classes Restored

**Status: Complete 2026-07-26; review item A1 closed.**

The proposal now defines the all-row twisted sheet Knight ring $\mathscr K_d$ from the Bézout data $cu_0+kz_0=1$ before using the transfer factor, and it gives the exact monomial-basis definition of the unimodular temporal-to-sheet transform $\Psi_d$.

The coprime ambient ring and arithmetic quotient remain distinct canonical objects:

```math
\mathscr K_1=\mathbb Z[Y,Y^{-1}]/(Y^u-2),
\qquad
\mathscr K_{n,u}
\cong
\mathscr K_1/(f_1)
\cong
\mathbb Z/D\mathbb Z.
```

Thus $\mathscr K_1$ is the rank-$u$ domain of the coprime ring transfer, while $\mathscr K_{n,u}$ is its finite cokernel realization. The foundational obstruction class $\mathfrak o(w)=[\mathbf w]$ and lift-independent carry class $\mathfrak c(w)=[\kappa]$ are also restored to the live proposal, with the concrete carry vector kept distinct from its cokernel class.

## Entry 27: Polynomial Coordinates And Sheet-Defect Orientation

**Status: Complete 2026-07-26; review item A2 closed.**

The live proposal now fixes $X$ as the coprime repayment indeterminate, $Y$ as the reduced Knight coordinate, and $S$ as the sheet coordinate. The dyadic repayment modulus is therefore unambiguously $P_2(X)=X^u-2$.

The sheet-defect orientation was checked against CRF-R48 and the RT outer factor. CRF-R48 evaluates

```math
\sum_{s=0}^{d-1}
\delta_s^{\mathrm{sh}}
\left(\frac{\mathsf U}{\mathsf V}\right)^s,
```

whereas $\mathsf U S-\mathsf V$ selects $S=\mathsf V/\mathsf U$. The faithful sheet-coordinate polynomial is therefore

```math
\delta^{\mathrm{sh}}(S)
=
\sum_{s=0}^{d-1}
\delta_s^{\mathrm{sh}}S^{-s}.
```

The negative exponent is intentional orientation data, not a stylistic choice. The sheet boundary maps now use a neutral ring element $\xi$ and are recorded with their full $\mathscr K_d\to\mathscr K_d^2\to\mathscr K_d$ types.

## Entry 28: Reduced-Block Path And Cyclic-Restriction Types

**Status: Complete 2026-07-26; review item A3 closed.**

The reduced-block notation now has one type:

```math
L^{[s]}
=
\left(L_t^{[s]}\right)_{0\le t\le u_0},
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0.
```

It is a rooted endpoint-marked path. Every cyclic operator, coefficient vector, maximum, and weighted sum uses the restriction $(L_t^{[s]})_{0\le t<u_0}$; the terminal value certifies closure and legal concatenation but is not another cyclic coordinate.

This supersedes the shorter coordinate-only definition recorded in the earlier design ledger without rewriting that append-only history. The path inherits sheet zero, its local temporal root, and forward orientation from the full bridge and may not be independently rerooted, reversed, or quotiented by necklace symmetry.

## Entry 29: IA-R3 Cofactor Scope And Rational Inverses

**Status: Complete 2026-07-26; review item A4 closed.**

The cofactor audit found that IA-R1 supplies the ring transfer and cokernel but does not name or use $W$, $W_{\mathrm{in}}$, or $W_{\mathrm{out}}$. Their actual canonical use is confined to IA-R3. They therefore remain family-local rather than entering the global glossary.

All three local names are justified by the cohesive exact factorization:

```math
f_dW_{\mathrm{in}}
=
\mathsf U S-\mathsf V,
\qquad
(\mathsf U S-\mathsf V)W_{\mathrm{out}}
=
D,
\qquad
W=W_{\mathrm{in}}W_{\mathrm{out}}.
```

Here $W_{\mathrm{in}}$ is the inner reduction cofactor, $W_{\mathrm{out}}$ is the outer sheet cofactor, and $W$ is the total repayment cofactor. They are integral Green numerators, not inverse operators.

Because the transported rational inverses have no demonstrated cross-family use, the proposal no longer assigns them global $\mathsf G$ aliases. It writes them directly as $D^{-1}m_W$ and $D^{-1}m_{W_{\mathrm{out}}}$.

## Entry 30: Prime-Power Knight Unit And Intrinsic Depth

**Status: Complete 2026-07-26; review item A5 closed.**

The Knight-root hierarchy is now typed by coefficient ring:

```math
\gamma\in(\mathbb Z/D\mathbb Z)^\times,
\qquad
\gamma_{p^e}\in(\mathbb Z/p^e\mathbb Z)^\times,
\qquad
\overline\gamma_p\in\mathbb F_p^\times.
```

The first is the unique global class with $\gamma^u=2$ and $\gamma^n=3$, the second is its prime-power image, and the third is its finite-field reduction. The uniqueness of $\gamma_{p^e}$ uses the coprime-row Bézout identity and does not require $p\nmid un$.

The distinguished depth is now intrinsically defined on the residue ring:

```math
\operatorname{depth}_p^{\mathrm K}(Q)
=
v_{p,e}(Q(\gamma_{p^e})),
\qquad
v_{p,e}(x)
=
\min\{e,v_p(\widetilde x)\}.
```

The cap makes the value independent of the integer lift $\widetilde x$.

RBN-R3's tame hypothesis is reserved for its two different Hensel branches. The proposal names the exact roots $\widetilde\gamma_p^{(2)}$ and $\widetilde\gamma_p^{(3)}$; they reduce to the same $\gamma_{p^e}$ but satisfy different exact equations and generally diverge beyond depth $e$. The finite-field notation $\overline\gamma_p$ is reserved for subgroup and chord statements.

## Entry 31: Repayment Coefficient Types And Knight Transport

**Status: Complete 2026-07-26; review item A6 closed.**

The dyadic and ternary repayment polynomials are now separated explicitly from their coefficient vectors:

```math
\boldsymbol\beta^{(2)}[Q]_r
=
[X^r]\beta_Q^{(2)}
\quad(0\le r<u),
\qquad
\boldsymbol\beta^{(3)}[Q]_j
=
[X^j]\beta_Q^{(3)}
\quad(0\le j<n).
```

The CBR-R9 audit confirms that its source order is temporal but its polynomial coefficient order is Knight order. Specifically, $\beta_t=[X^{r_t}]B_Q$ with $r_t=[zt]_u$. The contracted primitive amplitude is therefore

```math
y_i
=
\frac{
\boldsymbol\beta^{(2)}[Q]_{r_i^\star}
}{
3^{\ell_i-1}
},
\qquad
r_i^\star=[zt_i^\star]_u.
```

The undefined temporal component $\beta_{t_i^\star}^{(2)}[Q]$ has been removed. A temporal coefficient abbreviation is permitted only when its transport from the Knight coefficient vector is declared explicitly.

## Entry 32: Gauge-Independent Sheet Carries

**Status: Complete 2026-07-26; review item A7 closed.**

The sheet-potential object remains the unnamed affine gauge class

```math
(q,\mathbf r)
\sim
(q-D_{\mathrm{red}}k,\mathbf r+k\mathbf1).
```

Only its anchored and minimum-normalized representative operators are named. Since their potential vectors differ by a constant vector, the family-local carry vector is now defined without an undeclared generic representative:

```math
\mathbf c^{\mathrm{sh}}(\boldsymbol\delta)
:=
\nabla\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)
=
\nabla\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta).
```

This equality records gauge independence directly. Coordinate definitions use either displayed normalized representative and no generic $\operatorname{Pot}^{\mathrm{sh}}$ remains in the proposal.

## Entry 33: Cap Orientation And Pin-Index Checksums

**Status: Complete 2026-07-26; review item A8 closed.**

The cap rerooting was checked against every live historical orientation. For a one-interval support $J=[a,b]$ with $B=b+1$,

```math
Q_J^{\mathrm K}(X)
=
1-X^{B-a}+X^B,
\qquad
\widetilde Q_J^{\mathrm K}(X)
=
1-X^a+X^B.
```

The first expression is CRF-R52's polynomial, the general interval expansion is CRF-R51, the two-interval specialization is RBN-R10, and the reciprocal is RBN-R12b.

The correction-circuit indices were rederived from the contracted edge. With

```math
A_i=2^{n_i^{\mathrm{sp}}},
\qquad
B_i=3^{\ell_{i+1}},
\qquad
\mathcal N_i^{\mathrm{pin}}=A_{i-1}B_i,
```

substitution and division by $A_iB_i$ produce coefficients $A_{i-1}$ and $B_{i+1}$. Hence the correction edge uses $3^{\ell_{i+2}}$, while its defect numerator and denominator use the edge-$i$ exponent $3^{\ell_{i+1}}$. Both formerly suspicious shifts are correct.

## Entry 34: Principal Transfer Ideal Alias Removed

**Status: Complete 2026-07-26; review item B1 closed.**

The principal ideal generated by $f_d$ is not a separately reused live object. Its provisional alias $\mathfrak f_d$ has therefore been removed from the proposal.

Canonical quotient, cokernel, and membership statements will use

```math
(f_d)\subseteq\mathscr K_d
```

directly. The alternative $I_d^{\mathrm{tr}}$ is also rejected because it would replace one unnecessary name with another. Earlier append-only entries retain the superseded proposal as design provenance.

## Entry 35: Repayment Ring Aliases Removed

**Status: Complete 2026-07-26; review item B2 closed.**

The proposed aliases $\mathscr A_2,\mathscr A_3$ have no independent use, and replacing them by $\mathscr R_2,\mathscr R_3$ would collide with the reserved physical-residue base. The proposal now writes

```math
\mathbb Z[X]/(P_2),
\qquad
\mathbb Z[X]/(P_3)
```

directly and retains only the modulus-polynomial names.

The different Green subscripts and signs record different inverse equations:

```math
f_1W^{(2)}=D
\quad\text{modulo }P_2,
\qquad
P_2W^{(3)}=-D
\quad\text{modulo }P_3.
```

Consequently the dyadic map is $D^{-1}m_{W^{(2)}}$, while the ternary map is $-D^{-1}m_{W^{(3)}}$. Earlier append-only ring-alias proposals remain as superseded provenance.

## Entry 36: Ordered Zero Sets And Weighted Lattice Retained

**Status: Complete 2026-07-26; review item B3 closed.**

The weighted bridge lattice remains

```math
\operatorname{Lat}(L)
=
\operatorname{diag}(2^{-L})\mathbb Z^u.
```

This descriptive notation avoids another scripted $L$ or $\Lambda$ collision.

The ordered coefficient-zero sets remain $\mathcal Z_3(Q)$ and $\mathcal Z_2(Q)$. Their numeric tags identify the homogeneous repayment recurrences exposed by the two orderings: Knight-order zero runs force powers of $3$, while dual-order zero runs force powers of $2$. The proposed coordinate tags $\mathcal Z_{\mathrm K}$ and $\mathcal Z_{\mathrm{dual}}$ would hide that quantitative meaning and are not adopted.

## Entry 37: B3 Zero-Set Names Reopened

**Status: Reopened 2026-07-26 after user review; $\operatorname{Lat}(L)$ remains settled.**

The completed B3 decision over-weighted recurrence-base information and under-weighted immediate readability. The second external review correctly observed that $\mathcal Z_3$ and $\mathcal Z_2$ require a reader to reconstruct the Knight and dual orderings.

The preferred replacement is

```math
\mathcal Z_{\mathrm K}(Q),
\qquad
\mathcal Z_{\mathrm{dual}}(Q).
```

This preserves the semantically freed calligraphic $Z$ base for coefficient-zero sets and makes the ordering explicit. The power-of-$3$ and power-of-$2$ recurrence consequences remain stated in the defining prose and theorems. A more verbose alternative is $\operatorname{Zero}_{\mathrm K}$ and $\operatorname{Zero}_{\mathrm{dual}}$; a two-axis decoration carrying both order and recurrence base is available but likely too heavy.

No proposal notation is changed until this reopened choice is accepted.

## Entry 38: Semantic Zero-Set Names Adopted

**Status: Accepted 2026-07-26; reopened review item B3 closed.**

The user accepted the semantic ordering names

```math
\mathcal Z_{\mathrm K}(Q),
\qquad
\mathcal Z_{\mathrm{dual}}(Q)
```

in place of $\mathcal Z_3(Q),\mathcal Z_2(Q)$. Their exact domains and coefficient-ordering maps remain part of the definitions.

The scalar zero-run diagnostics are composed rather than separately named:

```math
\ell_\circ(\mathcal Z_{\mathrm K}(Q)),
\qquad
\ell_\circ(\mathcal Z_{\mathrm{dual}}(Q)).
```

The Knight recurrence still supplies the power-of-$3$ bound and the dual recurrence the power-of-$2$ bound, but those consequences now live in theorem prose rather than opaque numeric subscripts.

## Entry 39: Reduced Rooted Loss Consolidated

**Status: Complete 2026-07-26; review item B4 closed.**

The full-row and reduced-row losses are evaluations of one functional:

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}
(L;n_\ast,u_\ast)
:=
\sum_{t=0}^{u_\ast-1}
2^{t+\lfloor t(n_\ast-u_\ast)/u_\ast\rfloor}
3^{u_\ast-1-t}
(1-2^{-L_t}).
```

Row arguments are suppressed in a single-row context. The reduced sheet code therefore uses

```math
\chi_{\mathrm{sh}}(L^{[s]})
=
\left[
\mathsf U^{-1}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
\right]_{D_{\mathrm{red}}},
```

under the declared reduced row $(n_0,u_0)$. The overdecorated alias $\Delta_{\mathrm{mech},0}^{\mathrm{root}}$ is retired.

## Entry 40: Global Residue Conventions Fixed

**Status: Complete 2026-07-26; review item B5 closed.**

Scalar residue notation now has one global meaning:

```math
[x]_m
\in
\{0,\ldots,m-1\}.
```

The centered representative is separately defined by

```math
-\frac m2
<
\operatorname{cent}_m(x)
\le
\frac m2,
\qquad
\operatorname{cent}_m(x)\equiv x\pmod m.
```

For even $m$, the tie class uses $+m/2$. The live short sheet decoder uses the odd modulus $D_{\mathrm{red}}$, so this endpoint convention is future-facing rather than a change to its values.

The proposal also distinguishes scalar residues from degree-bounded polynomial reduction and coefficient extraction. Every bracketed expression was audited by type.

## Entry 41: Zero-Gap Off-By-One Guard Fixed

**Status: Complete 2026-07-26; review item C1 closed.**

The temporal zero gap $g_t=a_t+L_t-L_{t+1}$ counts only the zero steps following temporal odd step $t$. If $j_t$ is the corresponding physical odd position, then

```math
j_{t+1}-j_t
=
1+a_t+L_t-L_{t+1}
=
g_t+1.
```

The physical odd-to-odd segment therefore has length $g_t+1$. In the boundary case $g_t=0$, the two odd phases are consecutive, $j_{t+1}=j_t+1$, and the segment length is $1$. This identity and example now sit beside the proposed zero-gap definition.

## Entry 42: Carry, Cylinder, And Radius Coverage Resolved

**Status: Complete 2026-07-26; the two named-object audits in C2 and all of C3 are closed.**

The physical carry $\kappa_j$ and its exact odd-gap compression

```math
\widehat\kappa_t
:=
\kappa_{j_t}
+
\sum_{r=1}^{g_t}
2^r\kappa_{j_t+r}
```

remain global canonical objects because they connect the RE-R1, WU-R1, WU-R4, WU-R5, WU-R10, WU-R19, and RT-R5 live chains. The concrete vector $\kappa$ remains distinct from its lift-independent class $\mathfrak c(w)=[\kappa]$.

The exact binary cylinder pair survives in live RBN-R1 but does not cross canonical-family boundaries. It is therefore retained only as the family-local interface $\operatorname{Cyl}(W)=(\operatorname{ent}(W),\operatorname{end}(W))$; the historical form $\mathcal C(W)=(R(W),H(W))$ is not migrated. Phase-indexed $R_j$ remains the established cylinder-residue coordinate.

The window radii $b_-,b_+$ remain theorem-local. They do not share their current proposal scope with a ternary coefficient family $b_i$ and must be reconsidered only if a later proof migration puts those meanings in the same block.

## Entry 43: Live Symbol Coverage Matrix Completed

**Status: Complete 2026-07-26; C2 and the object-coverage promotion gate are closed.**

The new `canonical-live-symbol-coverage.csv` contains one row for each of the 62 live source results in the exact live subsequence of `canonical-child-topology.csv`. The companion Markdown file defines closed global and family-local bundle dictionaries and classifies every remaining persistent name as theorem-local/explicit or historical-only.

Mechanical reconciliation verifies 62 distinct labels, exact source order, exact global child-order values, exact role targets, valid bundle codes, and the expected family counts

```math
2+32+9+5+3+5+5+1=62.
```

The audit corrected one stale scope decision from Entry 23. The contracted matrix $\mathcal C_{\mathrm{span}}$ is shared: IA-R5 establishes its determinant and Smith form, while IA-R6 imports it for the prime-depth obstruction. It is therefore global canonical under the accepted admission threshold. The adjugate numerator vector and $\Theta_0^{\mathrm{span}}$ remain IA-R6-local. This entry supersedes only that scope assignment; it does not rewrite the earlier ledger.

No additional global base glyph is needed. The proposal is definitionally migration-ready, but structural reordering and glossary promotion remain separate pending steps.

## Entry 44: Proposal Reordered For Final Review

**Status: Complete 2026-07-26; final user review is the only remaining pre-promotion gate.**

The proposal now follows the accepted fifteen-part dependency order from scope through migration checklist. The former mixed gap/transfer block was split so that concrete word, cylinder, gap, lift, and carry data stand before bridge realizations, while transfer elements occur only after the twisted Knight/sheet rings and $\Psi_d$ are defined.

The physical carry representative is now defined with the parity-cylinder data; its cokernel class remains after the typed physical transfer. The RBN-R1 cylinder pair occurs once and remains family-local. Contracted spans, pins, and costs are contiguous, as are the Knight unit, prime-local, and chord blocks.

A focused dependency check confirms

```math
\mathscr K_d,\Psi_d
\quad\longrightarrow\quad
f_d,f_1
\quad\longrightarrow\quad
\mathsf A_{f_d}^{\mathrm{ring}}
```

in document order. The pass also repaired one missing slash in the displayed sheet-potential equation. No theorem statement, result scope, result number, or canonical glossary entry was changed.

## Entry 45: Final Review Cleanup And Orientation Checksum

**Status: Complete 2026-07-26; proposal is promotion-ready.**

The final external review raised one mathematical question and ten mechanical or explanatory refinements. The orientation audit retains

```math
\delta^{\mathrm{sh}}(S)
=
\sum_s
\delta_s^{\mathrm{sh}}S^{-s}.
```

CRF-R48 weights sheet $s$ by $\mathsf U^s\mathsf V^{d-1-s}$. Because the outer factor $\mathsf U S-\mathsf V$ selects $S=\mathsf V/\mathsf U$,

```math
\Theta
\left(
\boldsymbol\delta^{\mathrm{sh}}
\right)
=
\mathsf V^{d-1}
\delta^{\mathrm{sh}}
\left(
\frac{\mathsf V}{\mathsf U}
\right).
```

The proposal now displays this checksum for general $d$ and expands it at $d=3$. Thus inverse exponents are correct in the twisted sheet coordinate; no coefficient reversal is present.

All namespace cleanups were adopted: $\ell$ compresses a physical zero gap, $r$ indexes the reduced Knight cofactor, $k$ indexes pin-window products, and the dyadic/ternary cofactors use $r/j$ according to coefficient type. The local $A$ abbreviation was expanded. The boundary sequence is identified as split exact with its contracting identity. The bridge-profile vector, rooted meaning of $\rho(L)$, sheet-defect vector, and suppressed reduced-row scope are explicit.

No new persistent base symbol, theorem-scope change, or source migration was introduced.

## Entry 46: Reviewed Namespace Promoted

**Status: Complete 2026-07-26; exact source replacement mapping is next.**

The approved object-definition-first proposal has been promoted into `ia-canonical-symbol-glossary.md` as the live canonical registry. All 62 live source-result dispositions remain covered, while the 47 historical results remain outside the namespace and retain source-local notation.

Promotion changes the registry only. The theorem sources still use their existing symbols until an exact historical-to-canonical replacement map verifies mathematical type, coordinate order, rooting, hypotheses, and equation references. New family drafts use the canonical glossary immediately and remain separated one file per live family.
