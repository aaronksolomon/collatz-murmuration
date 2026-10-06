# Borel–Hall Categorification Results

Date: 2026-08-24

Status: active theoretical results

This file follows the canonical
[`results-file standard`](../../../../results-file-standard.md), including its
stable-label, status, scope, derivation, and reusable-named-subresult rules.
It records only exact representation-theoretic lifts and a verified geometric
index crosswalk. The broader Langlands/Hall architecture is not a result.

Theory-return provenance:
[`BHC return audit`](../archive/audits/BHC-return-audit.md) and
[`post-returns theory audit`](../../../archive/intake-through-2026-09-09/IA-post-returns-theory-audit.md), and
[`final-push return audit`](../archive/audits/BHC-final-return-audit.md).

External sources and attribution boundaries:
[`sources.md`](../references/sources.md).

## Common Result Context

Assume

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1,\qquad \Gamma_{u,z}:=\langle u,z\rangle.
\tag{BHC-C.1}
```

Let

```math
\mathcal L_{u,z}:=
\{\text{canonical legal profiles of type }(u,z)\}.
\tag{BHC-C.2}
```

For a rooted word $w=w_0\cdots w_{n-1}\in\{0,1\}^n$ of weight $u$, put

```math
r_i(w):=\#\{j>i:w_j=1\},\qquad
\operatorname{Num}_w(X):=
\sum_{\substack{0\le i<n\\w_i=1}}X^i(X+1)^{r_i(w)},
\qquad
\rho(w):=\operatorname{Num}_w(2).
\tag{BHC-C.3}
```

Let

```math
\mathscr A_u^{\mathrm{Pas}}
:=\{(a,b)\in\mathbb Z\times\mathbb Z_{\ge0}:u+a-b\ge0\},
```

and let $\mathscr G_u^{\mathrm{Pas}}$ be its free abelian group with basis
$\mathbf e_{a,b}$. The established ambient Pascal map is

```math
\operatorname{Pas}_u(\mathbf e_{a,b})
:=X^{u+a-b}(X+1)^b.
\tag{BHC-C.4}
```

## Imported Foundations

1. `RE-R2` identifies $\rho(w)\bmod D$ with the integral extension class of
   the full triangular monodromy.
2. `EIS-R18` proves the exact kernel and normal form of (BHC-C.4).
3. `EIS-R28` constructs the positive cyclic carry current
   $\Xi_w^{\mathrm{car}}$ and proves its integrality exactly on the zero
   fiber.
4. `SDP-R18` identifies legal profiles with normalized
   $\Gamma_{u,z}$-semimodules.
5. Gorsky–Mazin §2 records Piontkowski’s Jacobi-factor cells indexed by the
   same normalized semimodules; see [`sources.md`](../references/sources.md).

## BHC-R1. Exact Affine-Borel Categorification Of The Pascal Presentation

**Status: Proved over an algebraically closed field $k$ of characteristic
zero.**

Let

```math
B^{\mathrm{aff}}(k)
:=\left\{
\begin{pmatrix}\lambda&\mu\\0&1\end{pmatrix}:
\lambda\in k^\times,\ \mu\in k
\right\}
\cong\mathbb G_a(k)\rtimes\mathbb G_m(k).
\tag{BHC-R1.1}
```

Let $L$ be its one-dimensional character of weight $X$, and let $V$ be the
standard representation. Then

```math
0\longrightarrow L\longrightarrow V\longrightarrow\mathbf1
\longrightarrow0
\tag{BHC-R1.2}
```

is exact. For $(a,b)\in\mathscr A_u^{\mathrm{Pas}}$, define

```math
\operatorname{PasRep}_{a,b}:=L^{\otimes(u+a-b)}\otimes V^{\otimes b}.
\tag{BHC-R1.3}
```

For $b\ge1$, tensoring (BHC-R1.2) gives

```math
\boxed{
0\longrightarrow \operatorname{PasRep}_{a,b-1}
\longrightarrow \operatorname{PasRep}_{a,b}
\longrightarrow \operatorname{PasRep}_{a-1,b-1}
\longrightarrow0.}
\tag{BHC-R1.4}
```

Let $\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})$ be the exact category of
finite-dimensional rational $B^{\mathrm{aff}}$-representations whose
$\mathbb G_m$ weights are nonnegative. Its character map satisfies

```math
\operatorname{ch}:K_0(\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}))
\xrightarrow{\sim}\mathbb Z[X],\qquad
\operatorname{ch}[\operatorname{PasRep}_{a,b}]
=X^{u+a-b}(X+1)^b.
\tag{BHC-R1.5}
```

Consequently the map $\mathbf e_{a,b}\mapsto[\operatorname{PasRep}_{a,b}]$ induces

```math
\boxed{
\mathscr G_u^{\mathrm{Pas}}/\ker\operatorname{Pas}_u
\xrightarrow{\sim}K_0(\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})),}
\tag{BHC-R1.6}
```

and the Pascal relation is exactly the Grothendieck shadow of
(BHC-R1.4).

**Proof.** The invariant first coordinate of $V$ is $L$ and the quotient is
trivial, proving (BHC-R1.2); tensoring proves (BHC-R1.4). Every object of
$\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})$ has a filtration with one-dimensional factors
$L^{\otimes m}$, $m\ge0$, so its Grothendieck class is determined by its
weight character. Conversely every $L^{\otimes m}$ occurs as
$\operatorname{PasRep}_{m-u,0}$, proving (BHC-R1.5). The composite
$\mathscr G_u^{\mathrm{Pas}}\to K_0\xrightarrow{\operatorname{ch}}
\mathbb Z[X]$ is (BHC-C.4). The kernel theorem `EIS-R18.2` therefore proves
(BHC-R1.6). $\square$

**Discussion.** The theorem categorifies the ambient Pascal quotient only.
$K_0$ forgets extension objects and does not retain legal support,
positivity, filtration direction, or boundary leakage.

## BHC-R2. Integral Local-System Coefficient Firewall

**Status: Proved for every binary word.**

Put

```math
B_0:=\begin{pmatrix}1&0\\0&2\end{pmatrix},qquad
B_1:=\begin{pmatrix}3&1\\0&2\end{pmatrix},qquad
A:=\mathbb Z[1/6].
\tag{BHC-R2.1}
```

Then

```math
B_b\notin\operatorname{GL}_2(\mathbb Z),qquad
B_b\in\operatorname{GL}_2(A)\quad(b\in\{0,1\}).
\tag{BHC-R2.2}
```

Thus the branch system is not a $\mathbb Z$-local system in the standard
invertible-edge sense. It is an integral cyclic lattice correspondence, or a
genuine upper-triangular local system only after base change to $A$.

Since $\gcd(D,6)=1$, let $A_c$ denote the rank-one $A[T]$-module $A$ on
which $T$ acts by multiplication by $c$. Then

```math
\boxed{
A/DA\cong\mathbb Z/D\mathbb Z,qquad
\operatorname{Ext}^1_{A[T]}(A_{2^n},A_{3^u})
\cong A/DA.}
\tag{BHC-R2.3}
```

Moreover,

```math
\boxed{
\rho(w)/D\in A
\iff D\mid\rho(w)
\iff \rho(w)/D\in\mathbb Z.}
\tag{BHC-R2.4}
```

Hence inverting the branch determinants makes the graph-local-system
language valid without erasing the full-$D$ extension obstruction or
enlarging the splitting fiber.

**Proof.** The determinants of $B_0,B_1$ are $2,6$, proving
(BHC-R2.2). The integer $D=2^n-3^u$ is divisible by neither $2$ nor $3$;
localization therefore gives $A/DA\cong\mathbb Z/D\mathbb Z$. The standard
one-relation resolution of $A_{2^n}$ gives the Ext group. Finally, if
$\rho/D\in\mathbb Z[1/6]$, then $D\mid6^k\rho$ for some $k$; coprimality
forces $D\mid\rho$, proving (BHC-R2.4). $\square$

**Discussion.** The global filtered $\mathbb Z[T]$-module of `RE-R2` remains
valid. The firewall concerns only the stronger branchwise term “local
system.”

## BHC-R3. Rational-Catalan Geometric Index Crosswalk

**Status: Imported proved at the indexing-set level for the coprime plane
branch with $u,z>1$; no geometric incidence or endpoint map is claimed.**

Assume $z>1$. Let $\overline J_{u,z}^{\mathrm{loc}}$ be the Jacobi factor of the plane
branch with completed local ring $\mathbb C[[t^u,t^z]]$. Its Piontkowski
cells $\mathcal C_\Delta$ are indexed by normalized
$\Gamma_{u,z}$-semimodules

```math
\Delta\subseteq\mathbb Z_{\ge0},\qquad
0\in\Delta,\qquad
\Delta+\Gamma_{u,z}\subseteq\Delta.
\tag{BHC-R3.1}
```

Combining this literature theorem with
`SDP-R18` gives the canonical index bijection

```math
\boxed{
\mathcal L_{u,z}
\longleftrightarrow
\{\text{normalized }\Gamma_{u,z}\text{-semimodules }\Delta\}
\longleftrightarrow
\{\mathcal C_\Delta\subset\overline J_{u,z}^{\mathrm{loc}}\}.}
\tag{BHC-R3.2}
```

**Proof.** The first bijection is `SDP-R18`. Gorsky–Mazin §2, importing
Piontkowski’s decomposition, supplies the second. Composition proves
(BHC-R3.2). $\square$

**Discussion.** Equation (BHC-R3.2) identifies labels only. It does not show
that ideal inclusion is geometric closure order, that legal Hasse moves are
geometric correspondences, that endpoint mass is a tautological class, or
that the carry object extends to a sheaf on the Jacobi factor. Laumon’s
affine-Springer/compactified-Jacobian relationship supplies context, not any
of these missing IA identifications.

## BHC-R4. Positive Categorical Carry Object

**Status: Proved for a rooted full-$D$ zero word.**

For $D\mid\rho(w)$, set $x_0:=\rho(w)/D$ and define cyclic states and their
positive orbit carry coefficients by

```math
x_{j+1}:=\frac{3^{w_j}x_j+w_j}{2},\qquad x_n=x_0,\qquad
c_j^{\mathrm{orb}}:=
\begin{cases}
x_{j+1},&w_j=0,\\
x_{j+1}-x_j,&w_j=1.
\end{cases}
\tag{BHC-R4.1}
```

By `EIS-R28a`, $c_j^{\mathrm{orb}}\in\mathbb Z_{>0}$. Put

```math
a_j:=j-u+r_j(w),\qquad b_j:=r_j(w).
\tag{BHC-R4.2}
```

Define

```math
\operatorname{CarObj}_w
:=\bigoplus_{j=0}^{n-1}
\operatorname{PasRep}_{a_j,b_j}^{\oplus c_j^{\mathrm{orb}}}
\in\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}).
\tag{BHC-R4.3}
```

Then

```math
\boxed{
\operatorname{ch}[\operatorname{CarObj}_w]
=\frac{\operatorname{Num}_w(X)-x_0\bigl(X^n-(X+1)^u\bigr)}{2-X}
=\operatorname{Car}^{\mathbb Q}_w(X)
=\operatorname{Car}_{w,\rho(w)/D}(X)
\in\mathbb Z_{>0}[X].}
\tag{BHC-R4.4}
```

**Proof.** The indices $(a_j,b_j)$ lie in
$\mathscr A_u^{\mathrm{Pas}}$ by `EIS-R28a`. Apply (BHC-R1.5) termwise to
(BHC-R4.3), then use `EIS-R28a.1` and zero-fiber integrality. $\square$

**Discussion.** The object is an exact positive lift of the carry character.
The established polynomial rerooting and arc identities do not yet lift to
isomorphisms, filtrations, triangles, or Hall correspondences among the
$\operatorname{CarObj}_{w^{(t)}}$.

## BHC-R5. Affine-Borel Quiver Model And Pascal Interval Decomposition

**Status: Proved over the field and category of `BHC-R1`.**

Let $\overrightarrow A_\infty$ be the linearly oriented quiver

```math
0\longrightarrow1\longrightarrow2\longrightarrow\cdots,
\tag{BHC-R5.1}
```

and let $\operatorname{Rep}_{\mathrm{fin}}(\overrightarrow A_\infty)$ denote its finite-
dimensional finite-support representations. There is an exact equivalence

```math
\boxed{
\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})
\simeq
\operatorname{Rep}_{\mathrm{fin}}(\overrightarrow A_\infty).}
\tag{BHC-R5.2}
```

For $0\le p\le q$, let $\operatorname{Int}[p,q]$ be the quiver
representation that is one-dimensional on vertices $p,\ldots,q$, has
identity arrows between them, and vanishes elsewhere. With
$\binom b{-1}:=0$, every ambient Pascal object has the exact decomposition

```math
\boxed{
\operatorname{PasRep}_{a,b}
\cong
\bigoplus_{j=0}^{\lfloor b/2\rfloor}
\operatorname{Int}
[u+a-b+j,u+a-j]^{\oplus
\left(\binom bj-\binom b{j-1}\right)}.}
\tag{BHC-R5.3}
```

In particular, isomorphism, direct-summand, $\operatorname{Hom}$, and
$\operatorname{Ext}^1$ questions for finite families of Pascal objects are
finite exact quiver calculations.

**Proof.** Restriction to $\mathbb G_m$ decomposes any object $M$ as
$M=\bigoplus_{d\ge0}M_d$. The differential $N$ of the unipotent
$\mathbb G_a$ action satisfies

```math
N(M_d)\subseteq M_{d+1}
```

because conjugation by $\lambda\in\mathbb G_m$ multiplies the unipotent
parameter by $\lambda$. Thus $M$ gives the finite-support quiver
representation $(M_d,N|_{M_d})_d$. Conversely, a finite-support quiver
representation has nilpotent total arrow operator $N$; in characteristic
zero, $\exp(\mu N)$ defines its rational $\mathbb G_a$ action and the grading
defines the compatible $\mathbb G_m$ action. These constructions are inverse
on objects and morphisms and preserve kernels and cokernels, proving
(BHC-R5.2).

The standard object $V$ corresponds to $\operatorname{Int}[0,1]$, while

```math
L^{\otimes p}\otimes\operatorname{Sym}^dV
\longleftrightarrow
\operatorname{Int}[p,p+d].
\tag{BHC-R5.4}
```

Indeed the infinitesimal unipotent map has nonzero consecutive arrows on the
usual symmetric-power weight basis, which may be rescaled to identity.
The characteristic-zero Clebsch--Gordan decomposition, obtained by
symmetrization and alternating contraction, gives

```math
V^{\otimes b}
\cong
\bigoplus_{j=0}^{\lfloor b/2\rfloor}
\left(
L^{\otimes j}\otimes\operatorname{Sym}^{b-2j}V
\right)^{\oplus
\left(\binom bj-\binom b{j-1}\right)}.
```

Tensoring by $L^{\otimes(u+a-b)}$ and applying (BHC-R5.4) proves
(BHC-R5.3). The final assertion follows from the elementary interval
classification of finite representations of a linearly oriented type-$A$
quiver. $\square$

## BHC-R6. Exact Legal Additive Closure And Serre-Band Collapse

**Status: Proved in the common result context with $z>1$.**

Put, theorem-locally,

```math
\mathcal T_{u,z}
:=\{(a,b)\in\mathbb Z_{>0}^2:
a<z,\ b<u,\ au+bz<uz\},
\qquad
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor,
\tag{BHC-R6.0}
```

and define

```math
\operatorname{Gen}^{\mathrm{leg}}_{u,z}
:=\{
\operatorname{PasRep}_{a,b}:(a,b)\in\mathcal T_{u,z}
\}.
\tag{BHC-R6.1}
```

Its idempotent-complete additive closure consists exactly of finite direct
sums of the interval objects

```math
\boxed{
\operatorname{Int}[u+a-b+j,u+a-j],
\quad
(a,b)\in\mathcal T_{u,z},
\quad0\le j\le\left\lfloor\frac b2\right\rfloor.}
\tag{BHC-R6.2}
```

Let $\operatorname{Rep}_{[k_{\mathrm{leg}},n-1]}(B^{\mathrm{aff}})$ be the
full subcategory of representations whose weights lie in
$[k_{\mathrm{leg}},n-1]$. Then

```math
\boxed{
\operatorname{Serre}
\left(\operatorname{Gen}^{\mathrm{leg}}_{u,z}\right)
=
\operatorname{Rep}_{[k_{\mathrm{leg}},n-1]}
(B^{\mathrm{aff}}).}
\tag{BHC-R6.3}
```

This Serre closure strictly exceeds the additive legal closure; in
particular,

```math
\boxed{
L^{\otimes k_{\mathrm{leg}}}
\in
\operatorname{Serre}
(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
\setminus
\operatorname{add}
(\operatorname{Gen}^{\mathrm{leg}}_{u,z}).}
\tag{BHC-R6.4}
```

**Proof.** Equation (BHC-R6.2) follows from (BHC-R5.3), Krull--Schmidt
uniqueness for finite type-$A$ quiver representations, and closure under
finite sums and direct summands.

The exponent estimate in `EIS-R31` shows that every legal generator has
weights in $[k_{\mathrm{leg}},n-1]$, so its Serre closure is contained in the
right side of (BHC-R6.3). Put

```math
b_{\max}:=u-\left\lfloor\frac uz\right\rfloor-1.
```

The cell $(1,b_{\max})$ is legal and its character has a nonzero coefficient
at every weight from $k_{\mathrm{leg}}$ through $u+1$. The legal cells
$(a,1)$, $1\le a<z$, cover all weights from $u$ through $n-1$. Hence every
simple object $L^{\otimes d}$ with
$k_{\mathrm{leg}}\le d\le n-1$ is a composition factor of a legal
generator. A Serre subcategory contains these simples and all their finite
extensions, which are exactly the objects supported on the displayed weight
band. This proves (BHC-R6.3).

The simple $L^{\otimes k_{\mathrm{leg}}}$ occurs as a composition factor of
$\operatorname{PasRep}_{1,b_{\max}}$. It cannot occur in (BHC-R6.2): an
interval there can equal $\operatorname{Int}[k_{\mathrm{leg}},
k_{\mathrm{leg}}]$ only if its lower endpoint is $k_{\mathrm{leg}}$ and
$b-2j=0$; the lower-endpoint bound then forces $j=0$ and $b=0$, contrary to
$b>0$ on $\mathcal T_{u,z}$. This proves (BHC-R6.4). $\square$

**Discussion.** The Serre branch of the proposed legal categorical lift
forgets the Catalan legal family and expands to the entire finite weight-band
category. The additive/Karoubi closure remains exact and selective. Its
extension and derived closures are determined in `BHC-R8`--`BHC-R9`;
geometric incidence, rerooting, and Hall/Hecke transport remain open.

## BHC-R7. Raw Carry Object Lies Outside Every Legal Weight-Band Lift

**Status: Proved for a rooted full-$D$ zero word in the common result context
with $z>1$.**

For the positive carry object of `BHC-R4`,

```math
\boxed{
\operatorname{CarObj}_w
\notin
\operatorname{Serre}
(\operatorname{Gen}^{\mathrm{leg}}_{u,z}).}
\tag{BHC-R7.1}
```

Consequently it lies in neither the additive nor the extension-closed legal
subcategory, and its degree-zero complex does not lie in the derived thick
subcategory generated by the legal objects.

**Proof.** By `BHC-R4.4` and `EIS-R26b`,

```math
\dim(\operatorname{CarObj}_w)_0
=[X^0]\operatorname{Car}_w>0.
\tag{BHC-R7.2}
```

By `BHC-R6.3`, every object in the legal Serre closure is supported on
weights $[k_{\mathrm{leg}},n-1]$, where
$k_{\mathrm{leg}}=2+\lfloor u/z\rfloor>0$. This proves (BHC-R7.1).
Additive and extension closures are contained in the Serre closure. In the
quiver model, cones, shifts, and direct summands of complexes supported on
that band remain supported there, proving the derived statement. $\square$

**Discussion.** The obstruction is already visible in the character and
therefore supplies no beyond-$K_0$ gain. A viable categorical source must
first replace the raw carry object by a separately proved relative or
boundary construction; shared semimodule labels alone cannot do so.

## BHC-R8. Exact Legal Extension Closure And Hall Wedge

**Status: Proved in the common result context with $z>1$.**

Put

```math
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor,
\qquad
\operatorname{Wall}_{u,z}:=u+k_{\mathrm{leg}}+1,
\tag{BHC-R8.1}
```

and define

```math
\operatorname{Add}^{\mathrm{leg}}_{u,z}
:=\operatorname{add}
(\operatorname{Gen}^{\mathrm{leg}}_{u,z}).
```

Let $\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}$ be its smallest full
subcategory closed under extensions, finite direct sums, and direct
summands. Then

```math
\boxed{
\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}
=
\operatorname{add}
\left\{
\operatorname{Int}[\ell_-,\ell_+]:
\begin{array}{c}
k_{\mathrm{leg}}\le\ell_-\le\ell_+\le n-1,\\
\ell_-+\ell_+\ge\operatorname{Wall}_{u,z},\\
(\ell_-,\ell_+)\ne(n-1,n-1)
\end{array}
\right\}.}
\tag{BHC-R8.2}
```

**Proof.** Put $q_{\mathrm{leg}}:=\lfloor u/z\rfloor$. Coprimality gives
$q_{\mathrm{leg}}z<u<(q_{\mathrm{leg}}+1)z$. A legal cell satisfies

```math
b\le u-aq_{\mathrm{leg}}-1.
\tag{BHC-R8.3}
```

By `BHC-R5`, each of its interval summands has

```math
\ell_-=u+a-b+\iota,
\qquad
\ell_+=u+a-\iota.
```

Hence

```math
\ell_-\ge a(q_{\mathrm{leg}}+1)+1
\ge q_{\mathrm{leg}}+2=k_{\mathrm{leg}},
\qquad
\ell_-+\ell_+\ge u+a(q_{\mathrm{leg}}+2)+1
\ge\operatorname{Wall}_{u,z},
\tag{BHC-R8.4}
```

and $\ell_+\le n-1$. The singleton $\operatorname{Int}[n-1,n-1]$ would require
$b=0$, which no legal cell has.

For the linearly oriented type-$A$ quiver, a non-split extension of two
intervals has middle term

```math
\operatorname{Int}[\ell_1^-,\ell_2^+]
\oplus
\operatorname{Int}[\ell_2^-,\ell_1^+]
\quad\text{when}\quad
\ell_1^-<\ell_2^-\le\ell_1^++1\le\ell_2^+.
\tag{BHC-R8.5}
```

The second interval is omitted when empty. If both input intervals satisfy
(BHC-R8.2), so do the nonempty middle intervals:
$\ell_1^-+\ell_2^+>\ell_1^-+\ell_1^+$ and
$\ell_2^-+\ell_1^+>\ell_1^-+\ell_1^+$. The support band and exclusion of the top singleton are also
preserved. Filtering extensions of direct sums by their indecomposable
summands proves necessity.

For sufficiency, put

```math
b_{\max}:=u-q_{\mathrm{leg}}-1=u-k_{\mathrm{leg}}+1.
```

The legal cell $(1,b_{\max})$ supplies exactly the wall intervals

```math
\operatorname{Int}
[k_{\mathrm{leg}}+\iota,u+1-\iota],
\qquad
0\le\iota\le\left\lfloor\frac{b_{\max}}2\right\rfloor.
\tag{BHC-R8.6}
```

Legal cells supply every singleton

```math
\operatorname{Int}[d_{\mathrm{wt}},d_{\mathrm{wt}}],
\qquad
\left\lceil\frac{\operatorname{Wall}_{u,z}}2\right\rceil
\le d_{\mathrm{wt}}\le n-2.
\tag{BHC-R8.7}
```

For $d_{\mathrm{wt}}\le u$, use
$(a,b)=(1,2(u+1-d_{\mathrm{wt}}))$; for
$u+1\le d_{\mathrm{wt}}\le n-3$, use
$(a,b)=(d_{\mathrm{wt}}-u+1,2)$. If $z\ge3$, the two legal top
edges produce $\operatorname{Int}[n-2,n-2]$ by (BHC-R8.5). If $z=2$ and
$u\ge5$, the cell $(1,2)$ supplies it directly. The remaining row
$(u,z)=(3,2)$ has only $\operatorname{Int}[3,4]$, exactly as
(BHC-R8.2) states.

Finally, the legal $b=1$ cells supply all adjacent intervals
$\operatorname{Int}[d_{\mathrm{wt}},d_{\mathrm{wt}}+1]$ for
$u\le d_{\mathrm{wt}}\le n-2$. Starting from a wall
interval, or from a high singleton when
$\ell_->\lfloor\operatorname{Wall}_{u,z}/2\rfloor$, successive extensions by
the next singleton grow the right endpoint. The legal top edge and
(BHC-R8.5) give the intervals ending at $n-1$. Thus every interval in
(BHC-R8.2) is generated. $\square$

**Discussion.** The Hall wedge is selective but depends only on interval
endpoints. It does not retain which legal Pascal object supplied an interval,
the distinguished Pascal filtration, positivity, or legal-cell incidence.

## BHC-R9. Exact Thick Closure And Relative Derived Quotient

**Status: Proved in the common result context with $z>1$.**

If $(u,z)\ne(3,2)$, then

```math
\boxed{
\operatorname{thick}
(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
=D^b\!\left(
\operatorname{Rep}_{[k_{\mathrm{leg}},n-1]}(B^{\mathrm{aff}})
\right).}
\tag{BHC-R9.1}
```

For $(u,z)=(3,2)$,

```math
\boxed{
\operatorname{thick}
(\operatorname{Gen}^{\mathrm{leg}}_{3,2})
=\operatorname{thick}(\operatorname{Int}[3,4])
\subsetneq D^b(\operatorname{Rep}_{[3,4]}(B^{\mathrm{aff}})).}
\tag{BHC-R9.2}
```

**Proof.** Put
$b_{\max}:=u-\lfloor u/z\rfloor-1=u-k_{\mathrm{leg}}+1$.
For $1\le b\le b_{\max}$, the outer summand of the legal cell
$(1,b)$ is $\operatorname{Int}[u+1-b,u+1]$. Cones of consecutive nested
intervals give the simples of weights $k_{\mathrm{leg}},\ldots,u-1$.
Except on $(3,2)$, the legal cell $(1,2)$ contains the weight-$u$ simple.
The legal $b=1$ cells are the adjacent intervals from weights $u$ through
$n-1$; their successive cones give the remaining simples. Thus every simple
in the support band belongs to the thick closure. The reverse inclusion is
`BHC-R6.3`. On $(3,2)$ the only legal indecomposable is
$\operatorname{Int}[3,4]$. It is exceptional, so its thick category has
Grothendieck rank one, whereas the two-vertex derived category has rank two.
This proves (BHC-R9.2), including strictness. $\square$

### BHC-R9a. Relative Derived Quotient

For every nonexceptional row,

```math
\boxed{
D^b(\operatorname{Rep}_{[0,n-1]}(B^{\mathrm{aff}}))
\big/
\operatorname{thick}(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
\simeq
D^b(\operatorname{Rep}_{[0,k_{\mathrm{leg}}-1]}(B^{\mathrm{aff}})).}
\tag{BHC-R9a.1}
```

This is the standard Verdier quotient by the derived category of the full
terminal support subquiver. In particular,

```math
1<\frac uz<2
\Longrightarrow
k_{\mathrm{leg}}=3,
\tag{BHC-R9a.2}
```

so the ordinary relative derived category retains only weights $0,1,2$.

**Discussion.** The conclusion applies to invariants factoring through this
ordinary quotient. It does not rule out a filtered, positive, cyclic, or
rerooting-compatible enhancement.

## BHC-R10. Hall-Legal Interior Of The Zero-Fiber Carry

**Status: Proved for a rooted full-$D$ zero word in the common result context
with $z>1$.**

Use physical phase $0\le j<n$ and put

```math
\operatorname{ones}_{\le j}(w)
:=\#\{0\le i\le j:w_i=1\}
=u-r_j(w).
\tag{BHC-R10.1}
```

Define the $j$-th summand block of `BHC-R4.3` by

```math
\operatorname{CarBlk}_w(j)
:=\operatorname{PasRep}_{j-u+r_j(w),r_j(w)}^{\oplus c_j^{\mathrm{orb}}}.
\tag{BHC-R10.2}
```

Its interval indecomposables are

```math
\operatorname{Int}[j+\iota,j+r_j(w)-\iota],
\qquad
0\le\iota\le\left\lfloor\frac{r_j(w)}2\right\rfloor,
\tag{BHC-R10.3}
```

and every one has endpoint sum

```math
\ell_-+\ell_+=2j+r_j(w)
=u+2j-\operatorname{ones}_{\le j}(w).
\tag{BHC-R10.4}
```

For $j\le n-2$,

```math
\boxed{
\operatorname{CarBlk}_w(j)
\in\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}
\iff
j\ge k_{\mathrm{leg}}
\ \land\ 
2j-\operatorname{ones}_{\le j}(w)\ge k_{\mathrm{leg}}+1.}
\tag{BHC-R10.5}
```

Consequently,

```math
\boxed{
k_{\mathrm{leg}}+2\le j\le n-2
\Longrightarrow
\operatorname{CarBlk}_w(j)
\in\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}.}
\tag{BHC-R10.6}
```

Thus

```math
\operatorname{Bd}^{-}_w
:=\bigoplus_{j=0}^{k_{\mathrm{leg}}+1}\operatorname{CarBlk}_w(j),
\qquad
\operatorname{Bd}^{+}_w:=\operatorname{CarBlk}_w(n-1),
```

and

```math
\operatorname{CarObj}_w
=\operatorname{Bd}^{-}_w
\oplus\operatorname{Mid}_w
\oplus\operatorname{Bd}^{+}_w,
\qquad
\operatorname{Mid}_w
:=\bigoplus_{j=k_{\mathrm{leg}}+2}^{n-2}
\operatorname{CarBlk}_w(j)
\in\operatorname{ExtKar}^{\mathrm{leg}}_{u,z},
\tag{BHC-R10.7}
```

where possible Hall-wedge failure is confined to
$j\in\{0,\ldots,k_{\mathrm{leg}}+1,n-1\}$.

**Proof.** Equation (BHC-R10.3) is `BHC-R5.3` applied to `BHC-R4.2`.
Its least left endpoint is $j$, and (BHC-R10.4) is independent of
$\iota$. For $j\le n-2$, no interval can be the excluded top singleton, so
`BHC-R8.2` gives (BHC-R10.5). Since
$\operatorname{ones}_{\le j}(w)\le j+1$,

```math
2j-\operatorname{ones}_{\le j}(w)\ge j-1\ge k_{\mathrm{leg}}+1
```

when $j\ge k_{\mathrm{leg}}+2$, proving (BHC-R10.6)--(BHC-R10.7).
$\square$

**Discussion.** This localizes failure only for the audited affine-quiver
extension-membership test. It does not prove that the global zero obstruction
is exhausted by the boundary blocks or that those blocks fail to glue.

## BHC-R11. Denominator-Cleared Phase Carry And Split Rerooting

**Status: Proved for every rooted word in the common result context, over the
field $k$ of `BHC-R1`. The filtration statement retains absolute cyclic
channel labels, equivalently the root-relative phase filtration transported
by the root shift.**

Let $w^{(t)}$ be the rotation beginning at $t$, with indices read modulo $n$,
and let $x_t,c_t^{\mathrm{orb}}$ be the cyclic states and positive orbit
coefficients of `EIS-R28`. Put

```math
c:=\operatorname{Cof}_D(w),
\qquad
\operatorname{CarRank}_t(w):=c\,c_t^{\mathrm{orb}}
=c\frac{x_t+w_t}{2}\in\mathbb Z_{>0},
\tag{BHC-R11.1}
```

and choose multiplicity spaces $E_t^{\mathrm{car}}$ with
$\dim E_t^{\mathrm{car}}=\operatorname{CarRank}_t(w)$. Define

```math
\mathsf P(j,r):=\operatorname{PasRep}_{j-u+r,r}
=L^{\otimes j}\otimes V^{\otimes r},
\tag{BHC-R11.2}
```

and the denominator-cleared phase presentation

```math
\operatorname{PhCar}^{\mathrm{clr}}_t(w)
:=\bigoplus_{j=0}^{n-1}
\mathsf P\!\left(j,r_j(w^{(t)})\right)
\otimes E_{t+j}^{\mathrm{car}}.
\tag{BHC-R11.3}
```

Label the $V$ factors by their future one-occurrences and each summand by its
absolute channel $t+j$. Then (BHC-R11.3) carries the corresponding standard
tensor multifiltration, and

```math
\boxed{
\operatorname{ch}\operatorname{PhCar}^{\mathrm{clr}}_t(w)
=c\operatorname{Car}^{\mathbb Q}_{w^{(t)}}.}
\tag{BHC-R11.4}
```

In particular,

```math
c=1
\iff D\mid\rho(w),
\qquad
\operatorname{PhCar}^{\mathrm{clr}}_t(w)
\cong\operatorname{CarObj}_{w^{(t)}}\quad(c=1).
\tag{BHC-R11.5}
```

### BHC-R11a. Canonical Split Rerooting

For $1\le j<n$,

```math
r_{j-1}(w^{(t+1)})=r_j(w^{(t)})+w_t,
\tag{BHC-R11a.1}
```

so symmetric reordering of the labeled tensor factors gives

```math
L\otimes\mathsf P\!\left(j-1,r_{j-1}(w^{(t+1)})\right)
\cong
V^{\otimes w_t}\otimes
\mathsf P\!\left(j,r_j(w^{(t)})\right).
\tag{BHC-R11a.2}
```

Together with

```math
V^{\otimes w_t}\otimes\mathsf P(0,u-w_t)=\mathsf P(0,u),
\qquad
L\otimes\mathsf P(n-1,0)=\mathsf P(n,0),
\tag{BHC-R11a.3}
```

this yields the canonical stable isomorphism

```math
\boxed{
L\otimes\operatorname{PhCar}^{\mathrm{clr}}_{t+1}(w)
\oplus\mathsf P(0,u)\otimes E_t^{\mathrm{car}}
\cong
V^{\otimes w_t}\otimes\operatorname{PhCar}^{\mathrm{clr}}_t(w)
\oplus\mathsf P(n,0)\otimes E_t^{\mathrm{car}}.}
\tag{BHC-R11a.4}
```

It preserves the tensor multifiltration and absolute cyclic channel labels.
Equivalently, it preserves the root-relative phase filtration after transport
by the root shift; it is not strict for two unshifted linear phase flags.
Taking characters gives exactly the denominator-cleared form of
`EIS-R28b.1`:

```math
XcC_{t+1}+\operatorname{CarRank}_t(w)(X+1)^u
=(X+1)^{w_t}cC_t+\operatorname{CarRank}_t(w)X^n,
\qquad C_t:=\operatorname{Car}^{\mathbb Q}_{w^{(t)}}.
\tag{BHC-R11a.5}
```

### BHC-R11b. Labeled Full Return

The isomorphism (BHC-R11a.4) is blockwise reindexing and does not use any
relation among the dimensions of the $E_t^{\mathrm{car}}$. Iterating it
through $n$ root shifts returns every absolute channel and every labeled
tensor factor to itself. The same matching lifts under the blockwise Rees
construction for the stated tensor multifiltration.

**Proof.** Integrality and (BHC-R11.4) are `EIS-R28a` and `EIS-R28c.4`
multiplied by $c$. Equations (BHC-R11a.1)--(BHC-R11a.3) match every interior
block and the two endpoint blocks, proving (BHC-R11a.4). The matching retains
the absolute labels, so one circuit gives the asserted return. $\square$

**Discussion.** This is a coherent split phase presentation for every word
after denominator clearing. It does not construct a legal incidence map, a
non-split gluing class, or a universal Hall, derived, or torsion no-go
theorem.

## BHC-R12. Cyclic Carry-Rank Reconstruction

**Status: Proved for every rooted word in the common result context.**

Write $R_t:=\operatorname{CarRank}_t(w)$ and
$c:=\operatorname{Cof}_D(w)$. Since only the $j=0$ block of
(BHC-R11.3) has weight zero and
$\dim(V^{\otimes r})_{\mathrm{wt}=0}=1$,

```math
\boxed{
R_t
=\dim\left(\operatorname{PhCar}^{\mathrm{clr}}_t(w)\right)_{\mathrm{wt}=0}.}
\tag{BHC-R12.0}
```

These ranks satisfy

```math
\boxed{
2R_{t+1}=(1+2w_t)R_t+c(w_{t+1}-w_t),}
\tag{BHC-R12.1}
```

or, branchwise,

```math
\begin{array}{c|c}
(w_t,w_{t+1})&\text{rank identity}\\ \hline
(0,0)&R_t=2R_{t+1},\\
(0,1)&2R_{t+1}-R_t=c,\\
(1,0)&3R_t-2R_{t+1}=c,\\
(1,1)&3R_t=2R_{t+1}.
\end{array}
\tag{BHC-R12.2}
```

Since $c$ is odd,

```math
\boxed{R_t\equiv w_t\oplus w_{t+1}\pmod2.}
\tag{BHC-R12.3}
```

### BHC-R12a. Exact Reconstruction And Zero Defect

The cyclic vector $(R_t)_{t\in\mathbb Z/n\mathbb Z}$ uniquely determines
$w$, $c$, and every $x_t$. Explicitly, its parity pattern gives the change
edges; the two compatible cyclic words are complements, and their weights
$u>z$ select $w$. At any transition,

```math
c=
\begin{cases}
2R_{t+1}-R_t,&(w_t,w_{t+1})=(0,1),\\
3R_t-2R_{t+1},&(w_t,w_{t+1})=(1,0),
\end{cases}
\qquad
x_t=\frac{2R_t-cw_t}{c}.
\tag{BHC-R12a.1}
```

Consequently,

```math
\boxed{
D\mid\rho(w)
\iff c=1
\iff
\begin{cases}
2R_{t+1}-R_t=1&\text{at every }0\to1,\\
3R_t-2R_{t+1}=1&\text{at every }1\to0.
\end{cases}}
\tag{BHC-R12a.2}
```

The rank vector also recovers every root displacement:

```math
\boxed{
c(x_t-x_0)=2(R_t-R_0)-c(w_t-w_0).}
\tag{BHC-R12a.3}
```

### BHC-R12b. Legal-Language Information Bound

**Bound Result.** The map $w\mapsto(R_t)_t$ is injective on all weight-$u$
words and hence on the canonical words $w(L)$ associated to
$L\in\mathcal L_{u,z}$. Therefore

```math
\left|\{(R_t(w(L)))_t:L\in\mathcal L_{u,z}\}\right|
=\frac1n\binom nu,
\tag{BHC-R12b.1}
```

and every lossless encoding of the complete cyclic rank family requires at
least

```math
\boxed{
\log_2\!\left(\frac1n\binom nu\right)
=nH_2(u/n)-O(\log n)}
\tag{BHC-R12b.2}
```

bits in the cardinality sense. If $u/n\to1/\lambda_3$ with
$\lambda_3:=\log_2 3$, then the leading coefficient is

```math
H_2(p):=-p\log_2p-(1-p)\log_2(1-p),
\qquad
H_2(1/\lambda_3)=0.9499555271\ldots.
\tag{BHC-R12b.3}
```

**Proof.** Equation (BHC-R12.1) follows by substituting
$cx_t=2R_t-cw_t$ into the branch recurrence `EIS-R28.1`; reduction modulo
two proves (BHC-R12.3). Because $0<z<u$, the word is nonconstant, so both
transition types occur and (BHC-R12a.1) completes the reconstruction.
The exact legal count in (BHC-R12b.1) and Stirling's formula give
(BHC-R12b.2)--(BHC-R12b.3). $\square$

**Discussion.** Equations (BHC-R12a.2)--(BHC-R12a.3) re-express the known
cofactor and seam data; they are not a new zero obstruction. The entropy
statement is a cardinality lower bound, not a time or space lower bound for
an arbitrary proof.

## BHC-R13. Multiplicity-Symmetry Firewall For A Second Quiver

**Status: Proved for constructions natural under independent full
automorphism groups of adjacent multiplicity spaces.**

Let $E,F$ be finite-dimensional $k$-vector spaces and $p,q>0$. Every linear
map

```math
f:E^{\oplus p}\longrightarrow F^{\oplus q}
```

natural under $\operatorname{GL}(E)\times\operatorname{GL}(F)$ is zero.
Likewise, no nonzero proper subspace, quotient, line, or hyperplane of $E$ is
natural under $\operatorname{GL}(E)$.

**Proof.** Naturality under the scalar $\lambda I_F$, $\lambda\ne1$, gives
$\lambda f=f$, hence $f=0$. A subspace invariant under every element of
$\operatorname{GL}(E)$ is $0$ or $E$; the quotient statements are dual.
$\square$

For (BHC-R11.3), the tensor filtration lies on the $\mathsf P(j,r)$ factor
and leaves
$\operatorname{id}_{\mathsf P(j,r)}\otimes\operatorname{GL}(E_t^{\mathrm{car}})$
acting independently on each channel. Thus the numerical identities
(BHC-R12.2) alone canonically provide none of the adjacent-channel maps,
kernels, cokernels, lines, or hyperplanes required for a second quiver.

Hence the standard phasewise layer has the exact firewall

```math
\boxed{
\begin{array}{l}
\text{forget cyclic channels}\Longrightarrow
\text{underlying Pascal/interval data},\\
\text{retain cyclic channel ranks}\Longrightarrow
\text{the complete word, cofactor, and orbit by BHC-R12},\\
\text{rank laws alone}\not\Longrightarrow
\text{canonical adjacent-channel incidence maps}.
\end{array}}
\tag{BHC-R13.1}
```

**Discussion.** This does not classify arbitrary Hall, derived, geometric,
or incidence-enriched constructions. An independently supplied canonical
legal incidence correspondence escapes the symmetry hypothesis.

## Exact Open Boundary

The results above do not establish:

1. a non-split or incidence-enriched filtered enhancement beyond the standard
   phase presentation and split rerooting of `BHC-R11`;
2. a relative categorical quotient whose vanishing is equivalent to legal
   rectification of a transformed source; the raw carry is already excluded
   by `BHC-R7`;
3. a universal map from the Jacobi factor or affine Springer geometry to the
   cyclic extension/carry system;
4. geometric rerooting, legal Hall/Hecke correspondences, or split-point
   propagation;
5. a Galois or shtuka object, a literal Selmer group, an automorphic
   parameter, or a Langlands correspondence; or
6. cycle exclusion.

## Source Map

- [BHC source register](../references/sources.md)
- [RE results](../../../shared-research/resonant-extension/results/resonant-extension-results.md)
- [EIS results](../../endpoint-image-tractability/results/endpoint-image-results.md)
- [SDP results](../../../descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md)
- [BHC return audit](../archive/audits/BHC-return-audit.md)
- [BHC final-push return audit](../archive/audits/BHC-final-return-audit.md)
- [BHC final-push return snapshot](../snapshots/BHC-final-return-20260824.txt)
- [Post-returns theory audit](../../../archive/intake-through-2026-09-09/IA-post-returns-theory-audit.md)
