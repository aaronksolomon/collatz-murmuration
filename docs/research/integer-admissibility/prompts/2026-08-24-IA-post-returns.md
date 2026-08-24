# Post–Affine-Cocycle / Borel–Hall Return Packet

Date: 2026-08-24

Purpose: return the repository-verified integration corrections, subsequent
theorem advances, and every completed computation since the two supplied
theory returns. Computational items below are finite probe outcomes and
supporting evidence unless explicitly labeled proved.

## Minimal Problem Context

Assume

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad D=2^n-3^u>1.
```

For a rooted binary word $w=w_0\cdots w_{n-1}$ of weight $u$, put

```math
r_i(w):=\#\{j>i:w_j=1\},
\qquad
\rho(w):=\sum_{w_i=1}2^i3^{r_i(w)}.
```

The positive-cycle condition requires a canonical legal profile with
$D\mid\rho(w)$. The legal-profile count is
$N_{u,z}=n^{-1}\binom nu$. The problem is to exclude this distinguished
full-$D$ zero fiber without replacing exact legality, rerooting, or
integrality by a lossy surrogate.

## Integrated Scope Corrections

### Affine cocycle, carry, valuation, and temporal scope

Put

```math
\operatorname{Det}_{n,u}(X):=X^n-(X+1)^u,
\qquad
\operatorname{Det}_{n,u}(2)=D.
```

General rerooted carry classes are defined in
$\mathbb Q[X]/(\operatorname{Det}_{n,u})$; membership in the integral
quotient is established only on the full-$D$ zero fiber.

For distinct same-fiber words of one critical type, write
$w_i=p_i s_i$, where the prefixes have common length $k$ and the suffixes
have common weight $U$, and put

```math
q_{ij}:=\frac{\rho(w_i)-\rho(w_j)}D\in\mathbb Z\setminus\{0\}.
```

The unconditional valuation identities are capped:

```math
\min\{\nu_2(q_{ij}),k\}
=\operatorname{lcp}(p_i,p_j),
\qquad
\min\{\nu_3(q_{ij}),U\}
=\operatorname{tdepth}_U(s_i,s_j).
```

Here $\operatorname{lcp}$ is longest-common-prefix length and
$\operatorname{tdepth}_U$ is terminal ternary-state agreement depth: if the
one-positions of $s$ are $i_1<\cdots<i_U$, then

```math
\operatorname{Ter}_m(s)
:=\sum_{h=0}^{m-1}2^{i_{U-h}}3^h\pmod{3^m},
\qquad
\operatorname{tdepth}_U(s,t)
:=\max\{0\le m\le U:\operatorname{Ter}_m(s)=
\operatorname{Ter}_m(t)\pmod{3^m}\},
```

with $\operatorname{Ter}_0=0$.
Uncapped dyadic equality requires $p_i\ne p_j$. For distinct zero-fiber
words, uncapped ternary equality is proved under

```math
\lambda_3U>B_{n,u},
\qquad
\lambda_3:=\log_2 3,
\qquad
B_{n,u}:=(\lambda_3-1)u+n-\log_2D.
```

The exact joint triple taxonomy includes tied-both and one-sided types as
well as aligned and transverse types. Pair carries retain differences but
erase the common affine carry coset, so they do not determine whether an
absolute carry is integral.

Exact attainable-set composition is proved for contiguous temporal blocks
only, with absolute cuts and endpoint heights retained; no arbitrary Farey-
seam composition theorem is imported. Likewise,
$\operatorname{RelPoly}_{u,z}(F)=0$ means signed integer-lattice membership
in the canonical legal Pascal image only. Nonnegativity, $0/1$ incidence,
filter closure, containment, and decoding remain separate layers. All later
sections use the established repository notation for these objects.

### Affine-Borel and geometric scope

The branch matrices have determinants $2$ and $6$ and are not invertible
over $\mathbb Z$. Thus the branchwise local system is taken over

```math
A:=\mathbb Z[1/6].
```

Since $\gcd(D,6)=1$,

```math
A/DA\cong\mathbb Z/D\mathbb Z,
\qquad
\operatorname{Ext}^1_{A[T]}(A_{2^n},A_{3^u})
\cong A/DA,
```

where $A_c$ is the rank-one $A[T]$-module on which $T$ acts by $c$.
Localization therefore preserves the extension obstruction and the exact
splitting condition $D\mid\rho(w)$.

The Pascal exact sequence belongs to the normalized affine group
$B^{\mathrm{aff}}=\mathbb G_a\rtimes\mathbb G_m$:

```math
0\longrightarrow\operatorname{PasRep}_{a,b-1}
\longrightarrow\operatorname{PasRep}_{a,b}
\longrightarrow\operatorname{PasRep}_{a-1,b-1}
\longrightarrow0.
```

The ambient exact category is
$\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})$. General carry classes remain
rational; the positive integral object $\operatorname{CarObj}_w$ is defined
only for a rooted full-$D$ zero word.

The compactified-Jacobian import is only a common indexing by normalized
$\langle u,z\rangle$-semimodules of legal profiles and Piontkowski cells.
Geometric closure order, endpoint or carry maps, Hall--Hecke
correspondences, Selmer interpretations, and any Langlands correspondence
remain open.

Notation is reconciled as

```math
E_{a,b}\rightsquigarrow\operatorname{PasRep}_{a,b},
\qquad
\mathcal C_w\rightsquigarrow\operatorname{CarObj}_w,
\qquad
(\Gamma_w,\delta_t)
\rightsquigarrow(\Xi_w^{\mathrm{car}},c_t^{\mathrm{orb}}).
```

The proposed $\Phi_{u,z}$ remains undefined and is not adopted because
$\Phi$ is reserved.

## Proved Local Advances Since The Returns

All statements in this section are proved, not computational extrapolations.

### Exact signed legal span and raw-carry obstruction

For $z>1$, set

```math
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor.
```

Then

```math
\operatorname{Span}^{\mathrm{leg}}_{u,z}
=X^{k_{\mathrm{leg}}}(X+1)
\mathbb Z[X]_{\le n-k_{\mathrm{leg}}-2},
```

and, for $F(X)=\sum_{j=0}^{n-1}c_jX^j$,

```math
\operatorname{RelPoly}_{u,z}(F)=0
\iff
c_0=\cdots=c_{k_{\mathrm{leg}}-1}=0
\ \land\ F(-1)=0.
```

The quotient is free of rank $k_{\mathrm{leg}}+1$. If
$\widehat{\operatorname{Car}}_w$ is the denominator-cleared positive cyclic
carry, then

```math
[X^0]\widehat{\operatorname{Car}}_w>0
\quad\Longrightarrow\quad
\operatorname{RelPoly}_{u,z}
(\widehat{\operatorname{Car}}_w)\ne0.
```

Thus the raw cyclic carry is outside the signed legal span for every rooted
word, including the full-$D$ zero fiber. This does not exclude a separately
defined transformed relative or boundary source. These are `EIS-R31` and
`EIS-R32`.

### Exact affine-Borel quiver model and legal closure

Over an algebraically closed field of characteristic zero,

```math
\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})
\simeq
\operatorname{Rep}_{\mathrm{fin}}
(0\longrightarrow1\longrightarrow2\longrightarrow\cdots).
```

Writing $\operatorname{Int}[p,q]$ for the interval indecomposable,

```math
\operatorname{PasRep}_{a,b}
\cong
\bigoplus_{j=0}^{\lfloor b/2\rfloor}
\operatorname{Int}[u+a-b+j,u+a-j]^{
\oplus(\binom bj-\binom b{j-1})}.
```

The idempotent-complete additive legal category is exactly the finite direct
sums of these legal interval summands, whereas

```math
\operatorname{Serre}
(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
=\operatorname{Rep}_{[k_{\mathrm{leg}},n-1]}(B^{\mathrm{aff}}).
```

This Serre closure strictly exceeds the additive legal category. Moreover,
for a rooted full-$D$ zero word,

```math
\operatorname{CarObj}_w
\notin
\operatorname{Serre}
(\operatorname{Gen}^{\mathrm{leg}}_{u,z}),
```

and its degree-zero complex is outside the derived thick closure, since its
weight-zero space is nonzero while all legal generators are supported in
$[k_{\mathrm{leg}},n-1]$. These are `BHC-R5`--`BHC-R7`. No BHC numerical
probe was run.

## Minimally Compact Computation Report

Each item gives the mathematical object, exact finite statistics, a selected
case, and its non-extrapolation boundary. Full artifact hashes and
reproduction commands are in the linked factual returns.

### C1. Joint valuation topology

Using the corrected same-fiber notation above, the $108$ dyadic and ternary
valuation trees from all $54$ stored same-critical-type triples were forks.
Dyadic/ternary close-pair labels
agreed in $10/54$ cases:

```math
\Pr(A\ge10)=0.9885879944\ldots
```

under exact row-stratified relabeling. The dyadic close pair minimized the
cyclic difference arc in $35/54$ cases
($p=0.0065535629\ldots$); the ternary count was $30/54$
($p=0.1657661877\ldots$). For all $162$ pairs,

```math
\operatorname{difference\_arc}
+\operatorname{longest\_common\_cyclic\_arc}=n.
```

Interesting row: $(18,11)$ had $0/6$ aligned valuation labels and $4/6$
dyadic arc coincidences. The population contains no zero target or
same-necklace triple.

Factual return: [EIS-valtop-01](../endpoint-image-tractability/compute-returns/2026-08-23-EIS-valtop-01.md).

### C2. Dyadic-prefix/arc confounder audit

On the same $54$ triples, every pair verified

```math
\min\{\nu_2(q_{ij}),k\}
=\min\{\operatorname{lcp}(w_i,w_j),k\},
```

and the dyadic close pair was always the unique capped-prefix maximizer. Its
raw cyclic-arc count $35/54$ fell to $18/54$
($p=0.9977161124\ldots$) after capped-prefix subtraction and $21/54$
($p=0.9390687297\ldots$) after full prefix/suffix subtraction. It minimized
Hamming support in $46/54$ cases
($p=1.16205\ldots\times10^{-10}$), while signed-difference period tied for
all labels in all triples. Interesting row: $(22,13)$ had raw count $3/4$,
prefix-residual count $0/4$, and Hamming-minimum count $1/4$. No zero-fiber
or same-necklace inference is made.

Factual return: [EIS-v2arc-01](../endpoint-image-tractability/compute-returns/2026-08-23-EIS-v2arc-01.md).

### C3. Conditional information spectrum

The exact domain was $3622$ nonzero collision pairs, $7244$ oriented
endpoints, seven rows, $35$ determinant/nearby-modulus panels, $16$ feature
subsets, all $24$ block orders, and $362530$ conditioning cells. For block
$B$ (critical, cyclic, jet-carry, or core), let $\Delta_{\mathrm{Col}}$ and
$\Delta_H$ be the reductions in conditional collision and conditional
Shannon entropy when $B$ is added. The observed-minus-shifted gains were

```math
\Gamma_{\mathrm{Col}}(B)
=\Delta_{\mathrm{Col}}^{\mathrm{obs}}(B)
-\Delta_{\mathrm{Col}}^{\mathrm{sh}}(B),
\qquad
\Gamma_H(B)
=\Delta_H^{\mathrm{obs}}(B)-\Delta_H^{\mathrm{sh}}(B).
```

Critical blocks had sign $(-,+)$ and jet-carry blocks $(+,-)$ for
$(\Gamma_{\mathrm{Col}},\Gamma_H)$ on all $35$ panels; core tied its shifted
control on $25/35$ panels; cyclic signs were mixed. For every panel/block,

```math
\min_{\pi\in S_4}\Delta_{\mathrm{Col}}^\pi(B)=0,
\qquad
\max_{\pi\in S_4}\Delta_{\mathrm{Col}}^\pi(B)>0.
```

The full partition had maximum conditional residue multiplicity $1$ on all
panels but entropy $0.0119760\ldots$--$0.4615734\ldots$ bits. Interesting
case: $(22,13)$ had $668$ endpoints, $664$ full cells, maximum cell size $2$,
and terminal entropy $0.0119760479042$ bits. No endpoint residue was zero.

Factual return: [EIS-condinfo-01](../endpoint-image-tractability/compute-returns/2026-08-23-EIS-condinfo-01.md).

### C4. Temporal attainable-defect relaxations

All $9$ normalized profiles of the determinant-one temporal children
$(5,3)$ and $(8,5)$ were exhausted; $20$ exact height-channel records passed
the temporal composition identity. Among nine positive target states there
were no exact zeros, nine false real-hull zeros, one false height-preserving
integer-box zero, and no seam-collapse-only zero.

The integer-box case is

```math
(n,u,x,h)=(8,5,20,0),\qquad
9(240)+16(-135)=0,
```

with exact left defects $\{239,243\}$, so $240$ is absent; the nearest exact
combined defect is $-9$. The audit covers contiguous temporal blocks only.

Factual return: [XRS-attdef-01](../cross-row-structure/compute-returns/2026-08-24-XRS-attdef-01.md).

### C5. Arithmetic-progression hull extension

For finite $S\subset\mathbb Z$, the probe used

```math
\operatorname{APH}(S)
=[\min S,\max S]\cap(s_0+g(S)\mathbb Z),
\qquad
g(S)=\gcd\{|s-s'|:s,s'\in S\},
```

with the singleton convention. The original nine target states had no false
$\operatorname{APH}$ zero. Across all nine cuts of $(5,3),(7,4),(8,5)$,
$14$ profiles and $37$ target/cut records produced two false zeros, both at
$(n,u,c,h)=(8,5,1,0)$:

```math
81(20)+2(-810)=0\quad(x=19),
\qquad
81(24)+2(-972)=0\quad(x=23),
```

where $-810$ and $-972$ are absent from their exact suffix channels; nearest
exact combined defects are $4$ and $-12$. No larger row was entered.

Factual return: [XRS-aphull-01](../cross-row-structure/compute-returns/2026-08-24-XRS-aphull-01.md).

### C6. Signed relative-polynomial calibration

For $(n,u,z)=(21,13,8)$, the $21\times42$ legal-generator matrix had

```math
\operatorname{rank}A=17,
\qquad
\operatorname{SNF}(A)_{\ne0}=(1,\ldots,1),
\qquad
\mathbb Z^{21}/\operatorname{im}A\cong\mathbb Z^4.
```

The computed lattice was

```math
\operatorname{Span}^{\mathrm{leg}}_{13,8}
=X^3(X+1)\mathbb Z[X]_{\le16}.
```

Two certified positive legal wraps gave the same polynomial with
$F(2)=24D=12067896$. All $40$ controls
$F+(X-2)X^k$, $0\le k\le19$, preserved $F(2)$ and failed membership through
one of four free functionals; no torsion obstruction occurred. The controls
are not rooted sources. The row calculation was subsequently superseded by
the proved all-row formula above.

Factual return: [EIS-relpoly-01](../endpoint-image-tractability/compute-returns/2026-08-24-EIS-relpoly-01.md).

### C7. Exact row-transition calibration

The exhaustive domain comprised $22$ positive coprime rows through $n=23$,
$216245$ canonical profiles, $4800821$ rooted rotations, and $178$ temporal
cuts. Let $N^{\mathrm{root}}_{\rho,D}(r)$ be rooted fiber multiplicity and
$\Delta_0^{\mathrm{root}}$ the least circular distance from zero to an
occupied rooted residue. On every row,

```math
N^{\mathrm{can}}_{\rho,D}(0)=N^{\mathrm{root}}_{\rho,D}(0)=0,
\qquad
\max_rN^{\mathrm{root}}_{\rho,D}(r)<n,
```

with $1\le\Delta_0^{\mathrm{root}}\le6$ and rooted maximum multiplicity
$2$--$7$; for $n\ge11$ the latter was $2$--$5$. Interesting cases:
$(8,5)$ attained maximum $7=n-1$; $(21,13)$ was the only noninjective
canonical row, with $9690$ profiles on $9688$ residues and multiplicity $2$.
The normalized gap

```math
G_0^{\mathrm{root}}
=\Delta_0^{\mathrm{root}}\frac{nN_{u,z}}D
```

ranged over $[0.217727\ldots,4.307692\ldots]$, or
$[0.217727\ldots,1.473271\ldots]$ for $n\ge11$. Among $443$ cut/target
states there were no exact zeros; AP hulls admitted $40$ false states through
$75$ channel/target records on six rows. This is exhaustive only on the
pinned finite panel.

Factual return: [EIS-rowtrans-01](../endpoint-image-tractability/compute-returns/2026-08-24-EIS-rowtrans-01.md).

### C8. Large-row full-$D$ small balls

On each of

```math
(n,u)=(65,41),(149,94),(233,147),(317,200),(401,253),(485,306),
```

the probe sampled $4000$ exact-uniform legal profiles and evaluated every
root, for $24000$ profiles, $6600000$ rooted residues, and $32$ labels per
row. With

```math
C^{\mathrm{root}}_{a,R}
:=\sum_L\#\{j:d_D(r_j(L),a)\le R\},
\qquad
C^{\mathrm{any}}_{a,R}
:=\#\{L:\min_j d_D(r_j(L),a)\le R\},
```

zero was the unique low-rank $C^{\mathrm{any}}$ label with
$p_{\mathrm{MC}}=1/32$ on all six rows at both
$R_8=\lfloor D/2^8\rfloor$ and $R_{12}=\lfloor D/2^{12}\rfloor$. The
zero/control-median union ratios were

```math
(0.6634,0.7370,0.7852,0.8482,0.8973,0.9239)
```

and

```math
(0.5669,0.6170,0.6362,0.5662,0.6299,0.6544),
```

while the $12$ fixed-radius rooted-total ratios lay in $[0.883,1.087]$.
Here $d_D$ is circular distance modulo $D$, $L$ ranges over the sampled legal
profiles, and $p_{\mathrm{MC}}$ is the two-sided 32-label deviation rank
around the nonzero-control median. Conditional hit-multiplicity
ratios were $(1.516,1.374,1.277,1.183,1.156,1.095)$ and
$(1.546,1.545,1.664,1.764,1.577,1.672)$. No resolvable cell reached the
preregistered factor-$2$ gate; the two held-out rows were not sampled.
Interesting cells: at $(65,41)$ and $R_8$, rooted totals were $2048/2044$
but profile unions $1078/1625$; at $(485,306)$ they were $15381/15177$ and
$3617/3915$.

Factual return: [EIS-smallball-01](../endpoint-image-tractability/compute-returns/2026-08-24-EIS-smallball-01.md).

### C9. Rooted-overlap decomposition

The C8 profiles were reprocessed without new sampling. If

```math
q_0=1,
\qquad
q_{j+1}\equiv3^{w_j}2^{-1}q_j\pmod D,
\qquad
r_j\equiv q_j r_0\pmod D,
```

the fixed and covariant hit fields were

```math
I^{\mathrm{fix}}_{L,j}(a,R)
=\mathbf1_{\{d_D(r_j,a)\le R\}},
\qquad
I^{\mathrm{cov}}_{L,j}(a,R)
=\mathbf1_{\{d_D(r_j,q_j a)\le R\}}.
```

For the eight-label topology panel, every nonsaturated covariant
zero/control-median profile-union ratio lay in $[0.920,1.111]$. The declared
cell counts were $11$ nonsaturated `covariant_absorption`, four `mixed`, and
zero `persistent_residual`, plus three saturated formal absorption cells.
At fixed-$k8$, zero/control pair-count ratios

```math
(4.473,2.218,1.806,1.571,1.552,1.451)
```

under fixed targets became

```math
(1.098,1.008,0.986,1.007,1.055,1.053)
```

under covariant targets. Except for one saturated cell, zero and the three
displayed covariant controls maximized observed/phase-shuffle overlap at
$\delta=1$. For every profile, $|\{q_j\}|=n$; the zero transported-target
orbit had size $1$ and each selected nonzero orbit size $n$. The held-out
rows and modulus ladder were not run. Interesting cell: at $(65,41)$ and
fixed-$k12$, the zero/control pair-count ratio was $29.000$ for fixed targets
and $0.624$ for covariant targets.

Factual return: [EIS-overlap-01](../endpoint-image-tractability/compute-returns/2026-08-24-EIS-overlap-01.md).

## Current Compute Boundary

The typed `IA12-CDIR-02` controls are complete at their recorded stops.
`IA12-CDIR-03` has completed exact RT-0, the six-row RT-1 discovery panel,
and C9; its held-out trigger did not fire and the modulus-to-row RT-2 ladder
remains gated. `BHC01-CDIR-01` has no numerical run: additive and Serre
closure were settled analytically, extension/thick closure remains an exact
finite-quiver question, and geometric incidence lacks an entry theorem. No
process is active, no compute outcome was promoted to an empirical result,
and State Packet 13.4 was not changed in this interval.

## Open-Ended Theory Directions

- Can the local maps $x\mapsto x/2$ and $x\mapsto3x/2\pmod D$ yield an exact
  covariant small-ball overlap law, including the dominant $\delta=1$ term,
  and a canonical residual in which zero-specific structure could still be
  meaningfully posed?
- Is there a row-uniform pointwise mechanism proving
  $\max_rN^{\mathrm{root}}_{\rho,D}(r)<n$, or a weaker zero-specific bound,
  after root dependence and determinant approximation are retained rather
  than modeled as independent mixing?
- What transformed relative or boundary carry source could evade the proved
  low-weight obstruction `EIS-R32`/`BHC-R7` while preserving integrality,
  rerooting, positivity or incidence as required, and a genuine legal
  interpretation?
- What is the smallest exact compositional state for temporal attainable
  defects beyond one interval, one integer box, or one bounded AP coset? Can
  internal holes be controlled without retaining the entire attainable set?
- In the affine-quiver model, what are the exact extension-closed and
  derived/thick closures of the legal interval family, and can any selective
  relative quotient or independently sourced geometric incidence survive
  after the Serre-band collapse?
- Is there an order-invariant information or valuation object on actual
  same-necklace zero-fiber data that separates critical, jet-carry, cyclic,
  and core dependence without relying on the closed nonzero-collision
  populations?

Please use these as possible entrances rather than a prescribed route. A
useful next response would identify common structure, prove or sharply narrow
one local statement where possible, and state any proposed computation by
its precise falsification target rather than by desired scale alone.
