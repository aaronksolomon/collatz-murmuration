# Tractable Row Atlas — Root Observations And Policy Boundaries

Date: 2026-09-06; maintained through 2026-09-08

Status: proved observation decoders, exact state-window parametrizations,
nonreconstructive carrier families and scoped proper-policy obstructions.
No uniform zero-state feasibility or exclusion theorem is claimed.

This file follows the [Research Results File Standard](../../results-file-standard.md),
including stable labels, explicit status and scope, derivations, and reusable
named subresults. History belongs in the
[work ledger](./tractable-row-atlas-work.md).

## Common Result Context

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad D=2^n-3^u>1.
\tag{TRA-SC.1}
```

For a binary word $V$ of length $d$ and weight $v$, with one-positions
$0\le i_0<\cdots<i_{v-1}<d$, define

```math
\rho(V):=\sum_{t=0}^{v-1}2^{i_t}3^{v-1-t},\qquad
\rho(\varnothing)=0,\qquad
\rho(PV)=3^{|V|_1}\rho(P)+2^{|P|}\rho(V).
\tag{TRA-SC.2}
```

Put $d_2=n-\log_2D$. The first-critical prefix of a rooted word is its
first prefix whose length plus weight is at least $u+d_2$. Fix three
distinct cyclic cuts having the same first-critical type $(\sigma,k)$:

```math
A:=\sigma-k,\qquad N:=n-k,\qquad U:=u-A,\qquad
w^{(r_i)}=p_i s_i,\quad |p_i|=k,\quad |p_i|_1=A,
\quad |s_i|=N,\quad |s_i|_1=U.
\tag{TRA-SC.3}
```

Relabel cyclically so the two observed arcs are $B_1,B_2$ and the omitted
arc is $B_3$:

```math
w=B_1B_2B_3,\qquad
(r_0,r_1,r_2)=(0,\ell_1,\ell_1+\ell_2),\qquad
\ell_i:=|B_i|>0,\quad v_i:=|B_i|_1,
\quad m:=\ell_1+\ell_2=n-\ell_3.
\tag{TRA-SC.4}
```

The exact observation is the row, common critical type, all three arc
lengths and weights, the two integer numerators $\rho(B_1),\rho(B_2)$,
and the six residues

```math
r_{i,2}:=[-3^{-A}\rho(p_i)]_{2^k},\qquad
r_{i,3}:=[2^{k-n}\rho(s_i)]_{3^U},\qquad 0\le i\le2.
\tag{TRA-SC.5}
```

Here $[a]_q\in\{0,\ldots,q-1\}$; modulus $1$ carries its single residue.
The observation contains neither the hidden full word nor its zero status.
Let $\mathcal C$ be all length-$n$, weight-$u$ rooted words realizing one
such observation, assumed nonempty. Write $\mathfrak N(w)$ for the binary
necklace and $I(w)$ for its unique canonical maximum-walk legal ideal. Put

```math
\mathcal E(w):=E_D(I(w)),\qquad
\operatorname{Proper}(\mathcal C)
\iff
|\{\mathfrak N(w):w\in\mathcal C\}|\ge2
\ \land\
|\{\mathcal E(w):w\in\mathcal C\}|\ge2.
\tag{TRA-SC.6}
```

Thus $[\rho(w)]_D$ is a rooted phase, while $\mathcal E(w)$ is a
canonical phase. The three observed roots need not be canonical or
minimum-state roots.

## Imported Foundations

- **Imported proved:** [EIS-R1](../endpoint-image-tractability/endpoint-image-results.md#eis-r1-canonical-necklace-section-and-rotation-coverage)
  gives primitive necklaces of exactly $n$ rooted words and their canonical
  legal section. [EIS-R6](../endpoint-image-tractability/endpoint-image-results.md#eis-r6-positive-mass-endpoint-coordinate-and-injective-lift)
  gives $E_D(I)=1+\kappa_D S_+(I)$ with $\kappa_D$ a unit,
  injectivity of the integer mass, and
  $\rho_{\mathrm{mech}}-\rho(I)=4S_+(I)$.
- **Imported proved:** [EIS-R22a](../endpoint-image-tractability/endpoint-image-results.md#eis-r22a-first-critical-cylinder-uniqueness)
  gives $N+U\le\log_2D$ and at most one zero word in each fixed critical
  prefix cylinder. Under $\log_2D>z+2$ and $u-z>2$, `EIS-R22b` forces
  a common-type triple in a hypothetical zero necklace.
- **Imported proved:** [EIS-R20](../endpoint-image-tractability/endpoint-image-results.md#eis-r20-prefix-cylinder-capacity-and-target-quotient-pinning)
  gives injectivity of $P\mapsto\rho(P)\pmod{2^{|P|}}$ for fixed-length,
  fixed-weight words, and hence injectivity of exact numerators. The
  necessary-zero interpretation of (TRA-SC.5), corresponding to `EIS-R23b`,
  is derived directly in `TRA-S2` on the present common domain.
- **Imported proved:** [XRS-R39](../cross-row-structure/cross-row-structure-results.md#xrs-r39-two-root-determinant-and-slack-coupling)
  gives $2^j\rho(w^{(j)})-3^v\rho(w)=D\rho(w_{[0,j)})$.
  [EIS-R29](../endpoint-image-tractability/endpoint-image-results.md#eis-r29-exact-ternary-genealogy-and-bi-adic-pair-budget)
  supplies the capped genealogy conventions used below.

## TRA-S1. One Hidden Interval And The Reconstruction Gate

**Status: Proved.**

**Bound Result.** If $\ell_3\le k$, then $|\mathcal C|=1$. Otherwise
the observation determines a word $Q$ and integers $h,b$ such that

```math
|Q|=m+k,\qquad h:=\ell_3-k,\qquad b:=u-|Q|_1,
\qquad
\mathcal C=
\{QH: |H|=h,\ |H|_1=b,\ \rho(H)\equiv c\pmod{3^U}\}
\tag{TRA-S1.1}
```

for one determined residue $c$. Let $K$ be the length-$m$ word obtained
by deleting the first $k$ bits of $Q$. Explicitly,

```math
c=[2^{-m}(2^{n-k}r_{0,3}-3^b\rho(K))]_{3^U}.
\tag{TRA-S1.2}
```

Define the fixed-weight numerator diameter

```math
\Delta(h,b):=(2^{h-b}-1)(3^b-2^b).
\tag{TRA-S1.3}
```

Then

```math
\Delta(h,b)<3^U\ \Longrightarrow\ |\mathcal C|=1,
\qquad
h\le U\ \Longrightarrow\ \Delta(h,b)<3^U.
\tag{TRA-S1.4}
```

Consequently every proper two-edge observation satisfies

```math
\ell_3>k+U\ge u.
\qquad
\#\{\text{spanning trees with proper exact observations}\}\le1.
\tag{TRA-S1.5}
```

On a carrier of the form (TRA-S1.1), the rooted phase is injective:

```math
w,w'\in\mathcal C,\quad [\rho(w)]_D=[\rho(w')]_D
\quad\Longrightarrow\quad w=w'.
\tag{TRA-S1.6}
```

**Proof.** The two observed arc numerators decode $B_1,B_2$. Each $r_{i,2}$
decodes $p_i$, by dyadic injectivity. In particular $p_2$ decodes all of
$B_3$ when $\ell_3\le k$. Otherwise it decodes its first $k$ bits;
adjoining them to $B_1B_2$ gives $Q$. Every observed prefix lies in this
known length-$(m+k)$ segment, since its starting position is at most $m$.

The suffix at root $r_0$, immediately following the omitted arc, is
$s_0=KH$. Its concatenation identity is
$\rho(s_0)=3^b\rho(K)+2^m\rho(H)$, proving (TRA-S1.2). Each other
suffix has the form $K_iHR_i$ with known $K_i,R_i$. Its numerator is an
integer affine function of $\rho(H)$ with coefficient
$2^{|K_i|}3^{|R_i|_1}$. Thus fixing $\rho(H)$ modulo $3^U$ preserves
all three ternary observations. All prefixes, arc weights, and critical
types remain unchanged. This proves both directions of (TRA-S1.1).

The extreme numerators for length $h$, weight $b$ are
$3^b-2^b$ and $2^{h-b}(3^b-2^b)$; their difference is (TRA-S1.3).
This includes the one-word cases $b=0$ and $b=h$. Numerator injectivity
therefore proves the first implication in (TRA-S1.4). For $h\le U$,
$\Delta(h,b)<2^{h-b}3^b\le3^h\le3^U$. Since
$k+U=u+k-A\ge u$, properness requires the first inequality in
(TRA-S1.5). Two omitted arcs longer than $u$ would have total length
greater than $2u>n$, proving the tree bound.

Finally $h\le N$, $b\le U$, and criticality give
$\Delta(h,b)<2^{h+b}\le2^{N+U}\le D$. In $w=QH$ the coefficient
of $\rho(H)$ is $2^{m+k}$, a unit modulo $D$. Distinct hidden words
have distinct numerators with difference of absolute value below $D$,
proving (TRA-S1.6).

**Discussion.** The decoder uses the exact observations (TRA-SC.5) and
the two exact arc numerators. It is not a bound for coarser residue or
interval observations. Rooted-phase injectivity in (TRA-S1.6) alone does
not assert canonical-phase injectivity.

## TRA-S2. Exact Two-Edge State Progression

**Status: Proved.**

Set

```math
(j_0,j_1,j_2)=(0,\ell_1,m),\quad
(a_0,a_1,a_2)=(0,v_1,v_1+v_2),\quad
(c_0,c_1,c_2)=(0,\rho(B_1),\rho(B_1B_2)),
\qquad f_i(x):=\frac{3^{a_i}x+c_i}{2^{j_i}}.
\tag{TRA-S2.1}
```

Fix integer state windows $[L_i,V_i]$ with $1\le L_i\le V_i$. Let
$\mathcal S$ consist of pairwise-distinct integer triples in these
windows satisfying the two observed arc equations and
$x_i\equiv r_{i,2}\pmod{2^k}$, $x_i\equiv r_{i,3}\pmod{3^U}$.
Define

```math
M:=2^{m+k}3^U,\qquad
R\equiv3^{-a_2}(2^m r_{2,2}-c_2)\pmod{2^{m+k}},\qquad
R\equiv r_{0,3}\pmod{3^U},\qquad 0\le R<M.
\tag{TRA-S2.2}
```

Put

```math
L_*:=\max_i\left\lceil\frac{2^{j_i}L_i-c_i}{3^{a_i}}\right\rceil,
\qquad
V_*:=\min_i\left\lfloor\frac{2^{j_i}V_i-c_i}{3^{a_i}}\right\rfloor,
\qquad
F:=\{x\in\mathbb Z:f_i(x)=f_j(x)\text{ for some }i<j\}.
\tag{TRA-S2.3}
```

**Bound Result.** With
$T=(R+M\mathbb Z)\cap[L_*,V_*]$, one has

```math
\mathcal S=\{(f_0(x),f_1(x),f_2(x)):x\in T\setminus F\},
\qquad |F|\le3,
\qquad
|\mathcal S|=
\max\left\{0,
\left\lfloor\frac{V_*-R}{M}\right\rfloor
-\left\lceil\frac{L_*-R}{M}\right\rceil+1\right\}
-|F\cap T|.
\tag{TRA-S2.4}
```

**Proof.** The two arc equations give exactly (TRA-S2.1). Their root
congruences pull back to

```math
x\equiv3^{-a_i}(2^{j_i}r_{i,2}-c_i)\pmod{2^{j_i+k}},\qquad
3^{a_i}x\equiv2^{j_i}r_{i,3}-c_i\pmod{3^U}.
\tag{TRA-S2.5}
```

Compatibility here is guaranteed by the nonempty real-word carrier, not
assumed for arbitrary residue data. For a carrier word, put
$y_i=\rho(w^{(r_i)})/D$. Since $D$ is coprime to $6$, these rational
numbers have well-defined residues modulo every power of $2$ or $3$.
Indeed $\rho(w^{(r_i)})=3^U\rho(p_i)+2^k\rho(s_i)$,
$D\equiv-3^u\pmod{2^k}$, and $D\equiv2^n\pmod{3^U}$ give
their residues $r_{i,2},r_{i,3}$. `XRS-R39` gives $y_i=f_i(y_0)$.
Thus the dyadic conditions in (TRA-S2.5) are compatible
nested residue classes; the condition at $j_2=m$ implies all the others.
The condition $x\equiv r_{0,3}\pmod{3^U}$ implies the other ternary
conditions, since multiplication by $3^{a_i}$ and division by $2^{j_i}$
preserve congruence modulo $3^U$. This proves (TRA-S2.2), including
integrality of every $f_i(x)$ for $x$ in its progression.

The increasing affine maps $f_i$ pull the three windows back to
$[L_*,V_*]$. Their slopes are distinct: equality of two slopes would give
$3^{a_i-a_j}=2^{j_i-j_j}$, impossible for $j_i\ne j_j$. Every equality
$f_i(x)=f_j(x)$ therefore excludes at most one integer. Counting the
remaining progression points proves (TRA-S2.4).

If the prefixes are pairwise distinct, define
$\alpha_{ij}=\operatorname{lcp}(p_i,p_j)$ and let
$\beta_{ij}$ be the largest $q\le U$ for which
$\rho(s_i)\equiv\rho(s_j)\pmod{3^q}$, equivalently the `EIS-R29`
ternary depth. Every tuple in $\mathcal S$ satisfies

```math
\nu_2(x_i-x_j)=\alpha_{ij},\qquad
\min\{\nu_3(x_i-x_j),U\}=\beta_{ij}.
\tag{TRA-S2.6}
```

If also $0<x_i<C\le3^U$ for all $i$, then

```math
\nu_3(x_i-x_j)=\beta_{ij}<U,\qquad
2^{\alpha_{ij}}3^{\beta_{ij}}\le|x_i-x_j|<C.
\tag{TRA-S2.7}
```

For equal-weight distinct prefixes, removing their common prefix of length
$q$ factors their numerator difference by $2^q$; the remaining difference
is odd because the first remaining bits differ. Thus its dyadic valuation
is exactly $q<k$. Subtracting the two root congruences now proves
(TRA-S2.6), and $|x_i-x_j|<3^U$ removes the ternary cap. The two valuation
arrays automatically have their minimum attained at least twice. Thus the
licensed genealogies and pair budgets add no further condition to this
exact state set. Repeated critical prefixes instead violate the separate
zero-cylinder uniqueness condition of `EIS-R22a`.

**Discussion.** For any actual zero word in the carrier whose three states
lie in the declared windows, its state triple belongs to $\mathcal S$.
An empty $\mathcal S$ is therefore a sound exclusion for that carrier and
window. A nonempty $\mathcal S$ need not extend through the omitted arc.
Adding its exact equation for a specified carrier word composes to
$Dx_0=\rho(w)$. No actual-cycle lower window is imported here, and
properness of $\mathcal C$ does not assert nonemptiness of $\mathcal S$.

## TRA-S3. Canonical Phase Multiplicity From The Mechanical Numerator

**Status: Proved.**

**Bound Result.** Let

```math
\rho_{\mathrm{mech}}
:=\sum_{t=0}^{u-1}2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad B_{\mathrm{can}}:=\left\lceil\frac{\rho_{\mathrm{mech}}}{D}\right\rceil.
\tag{TRA-S3.1}
```

For every collection $\mathcal W$ of distinct rooted words on this row,

```math
\#\{w\in\mathcal W:\mathcal E(w)=q\}\le nB_{\mathrm{can}}
\quad(q\bmod D),\qquad
|\mathcal E(\mathcal W)|\ge
\left\lceil\frac{|\mathcal W|}{nB_{\mathrm{can}}}\right\rceil,
\qquad
\frac{\rho_{\mathrm{mech}}}{D}\le\frac1{2^{n/u}-3}.
\tag{TRA-S3.2}
```

**Proof.** For every canonical legal ideal,
$0<\rho(I)=\rho_{\mathrm{mech}}-4S_+(I)\le\rho_{\mathrm{mech}}$.
Distinct legal ideals have distinct integer numerators, by mass
injectivity. Equal canonical endpoints imply equal masses modulo $D$,
and therefore equal numerators modulo $D$. Each residue has at most
$B_{\mathrm{can}}$ integer representatives in this positive interval.
Each necklace supplies exactly $n$ rooted words, proving the first two
bounds.

For the last bound, use $t+\lfloor tz/u\rfloor\le tn/u$ and the
geometric sum, with $r=2^{n/u}/3>1$:

```math
\rho_{\mathrm{mech}}
\le3^{u-1}\sum_{t=0}^{u-1}r^t
=\frac{2^n-3^u}{2^{n/u}-3}.
\tag{TRA-S3.3}
```

This uses only the mechanical prefix positions; no canonical
minimum-state assertion is needed.

## TRA-S4. A Proper Long-Arc Carrier Family

**Status: Proved; observation-carrier nonreconstruction only.**

For integers $a\ge3$, set

```math
u=3a+2,\quad z=3a-1,\quad n=6a+1,\quad
k=2a+2,\quad A=a+1,\quad U=2a+1,\quad \sigma=u+1,
\tag{TRA-S4.1}
```

and consider

```math
Q=01\,1^a0^a01,\qquad
\mathcal W_a:=\{QH:|H|=4a-3,\ |H|_1=2a\},
\qquad(r_0,r_1,r_2)=(0,1,2).
\tag{TRA-S4.2}
```

The observed arcs are the one-bit words $B_1=0,B_2=1$. Every word in
$\mathcal W_a$ has three pairwise-distinct critical prefixes of type
$(\sigma,k)$, and the row satisfies the forced-triple hypotheses.

**Bound Result.** Some exact observation carrier $\mathcal C_a\subseteq
\mathcal W_a$ satisfies

```math
|\mathcal C_a|\ge
\left\lceil\frac{\binom{4a-3}{2a}}{3^{2a+1}}\right\rceil,
\qquad
|\mathcal E(\mathcal C_a)|\ge
\left\lceil\frac{|\mathcal C_a|}{6n}\right\rceil,
\qquad
\frac{\binom{4a-3}{2a}}{3^{2a+1}}
=\Theta\!\left(\frac{(16/9)^a}{\sqrt a}\right).
\tag{TRA-S4.3}
```

In particular,

```math
\binom{4a-3}{2a}>6(6a+1)3^{2a+1}
\quad\Longrightarrow\quad
\operatorname{Proper}(\mathcal C_a),
\tag{TRA-S4.4}
```

and this condition holds for all sufficiently large $a$.

**Proof.** The row is coprime since
$\gcd(u,z)=\gcd(3a+2,3)=1$. Also
$3^u/2^{n-1}=9(27/64)^a<1$ for $a\ge3$, giving
$0<d_2<1$. Therefore the critical depth lies strictly between $u$ and
$u+1$. The three prefixes are

```math
p_0=0\,1^{a+1}0^a,\qquad
p_1=1^{a+1}0^{a+1},\qquad
p_2=1^a0^{a+1}1.
\tag{TRA-S4.5}
```

They are distinct, each has length $k$ and weight $A$, and their preceding
prefix depths are at most $u$. Their first crossing thus has the asserted
common type. The forced-triple inequalities hold because $u-z=3>2$ and
$\log_2D>n-1=6a>z+2$.

The known initial word has length $k+2$ and weight $A+1$; hence its
complement has exactly the length and weight in (TRA-S4.2). By `TRA-S1`,
the observations partition $\mathcal W_a$ exactly according to
$\rho(H)\bmod3^U$. Pigeonhole proves the carrier-size bound. Further,
$n/u=2-3/(3a+2)>5/3$ and $2^{5/3}>19/6$, so `TRA-S3` gives
$\rho_{\mathrm{mech}}/D<6$ and $B_{\mathrm{can}}\le6$. This proves
the canonical-phase bound. Distinct canonical phases already require
distinct necklaces, proving (TRA-S4.4). Finally Stirling's factorial
formula gives the displayed asymptotic, which dominates the linear factor
$6n$.

**Discussion.** This family proves that the exact observation model is not
universally reconstructive, even on rows satisfying the forced-triple
gate. For $a\ge4$ these are already root-excluded rows. With the root-mass
notation of [TFT-R6 and TFT-R14](../target-fiber-testing/target-fiber-testing-results.md#tft-r6-root-excluded-target-family),
put $W=S_+(P_{u,z})$ and $t_0=[4^{-1}\rho_{\mathrm{mech}}]_D$; then

```math
a\ge4\Longrightarrow
0<\frac{\rho_{\mathrm{mech}}}{D}<3,\qquad
W=\frac{\rho_{\mathrm{mech}}-(3^u-2^u)}4
<t_0=\frac{\rho_{\mathrm{mech}}+D}4<D.
\tag{TRA-S4.6}
```

Indeed $n/u\ge25/14>7/4$ and $2^{7/4}>10/3$, so `TRA-S3` gives
the ratio bound. The mechanical numerator is $3^u\pmod4$, whereas
$D\equiv-3^u\pmod4$, proving the displayed integral representative.
Thus this is an observation-capacity control, not a residual-zero closure
family. It proves neither survival of the corresponding integer state
progression nor applicability of a stronger actual-cycle window, and makes
no claim that $D$ is prime.

## TRA-S5. Decoded-Prefix Window Strengthening

**Status: Proved.**

Assume $\ell_3>k$, so `TRA-S1` supplies a common observed prefix $Q$
of length $q=m+k<n$. Retain the progression $R+M\mathbb Z$, root-window
pullback $[L_*,V_*]$, and root-equality set $F$ from `TRA-S2`. Define,
for $0\le j\le q$,

```math
a_j^Q:=|Q_{[0,j)}|_1,\qquad
c_j^Q:=\rho(Q_{[0,j)}),\qquad
Y_j(x):=\frac{3^{a_j^Q}x+c_j^Q}{2^j}.
\tag{TRA-S5.1}
```

Every progression point follows the exact integral prefix itinerary:

```math
x\in R+M\mathbb Z\ \Longrightarrow\
Y_j(x)\in\mathbb Z\quad(0\le j\le q),\qquad
Y_{j+1}(x)=\frac{3^{Q_j}Y_j(x)+Q_j}{2},\quad
Y_j(x)\equiv Q_j\pmod2\quad(0\le j<q).
\tag{TRA-S5.2}
```

Fix positive integer windows
$[\underline y_j,\overline y_j]$, $0\le j\le q$, determined by the
row and observation. Put

```math
\widehat L:=\max\left\{L_*,
\max_{0\le j\le q}
\left\lceil\frac{2^j\underline y_j-c_j^Q}{3^{a_j^Q}}\right\rceil
\right\},\qquad
\widehat V:=\min\left\{V_*,
\min_{0\le j\le q}
\left\lfloor\frac{2^j\overline y_j-c_j^Q}{3^{a_j^Q}}\right\rfloor
\right\}.
\tag{TRA-S5.3}
```

**Bound Result.** The `TRA-S2` tuples obeying every additional prefix
window are exactly

```math
\widehat T:=(R+M\mathbb Z)\cap[\widehat L,\widehat V],\qquad
\widehat{\mathcal S}
=\{(f_0(x),f_1(x),f_2(x)):x\in\widehat T\setminus F\},
\tag{TRA-S5.4}
```

and their number is

```math
|\widehat{\mathcal S}|=
\max\left\{0,
\left\lfloor\frac{\widehat V-R}{M}\right\rfloor
-\left\lceil\frac{\widehat L-R}{M}\right\rceil+1\right\}
-|F\cap\widehat T|.
\tag{TRA-S5.5}
```

A row-universal choice, requiring no external verification window, is

```math
\underline y_j=1,\qquad
\overline y_j=
\left\lfloor\frac{2^z(3^u-2^u)}{D}\right\rfloor
\quad(0\le j\le q).
\tag{TRA-S5.6}
```

For this choice, or any other windows proved necessary for every zero word
in the carrier,

```math
\widehat{\mathcal S}=\varnothing
\quad\Longrightarrow\quad
\{w\in\mathcal C:D\mid\rho(w)\}=\varnothing.
\tag{TRA-S5.7}
```

**Proof.** Since $Q=B_1B_2p_2$, concatenation and (TRA-S2.2) give

```math
R\equiv-3^{-a_q^Q}c_q^Q\pmod{2^q}.
\tag{TRA-S5.8}
```

Indeed $a_q^Q=a_2+A$ and
$c_q^Q=3^A c_2+2^m\rho(p_2)$; substituting
$r_{2,2}\equiv-3^{-A}\rho(p_2)\pmod{2^k}$ in (TRA-S2.2) proves
the congruence. For $j\le q$, the concatenation identity also gives
$c_q^Q\equiv3^{a_q^Q-a_j^Q}c_j^Q\pmod{2^j}$. Reducing
(TRA-S5.8) modulo $2^j$ and cancelling the odd factor shows
$2^j\mid3^{a_j^Q}x+c_j^Q$ for every progression point. Thus all
$Y_j(x)$ are integral. Appending the next bit to the prefix gives the
recurrence in (TRA-S5.2); integrality of its two sides gives the displayed
parity condition.

Each $Y_j$ is increasing affine in $x$. Pulling its window back to the
initial state gives exactly its interval in (TRA-S5.3). Intersection with
the existing root-window interval proves (TRA-S5.4); counting progression
points after the same equality exclusions proves (TRA-S5.5).

The maximal rooted numerator on a length-$n$, weight-$u$ word is
$2^z(3^u-2^u)$, attained by $0^z1^u$. For any zero word, every rooted
state is a positive integer numerator divided by $D$, proving
(TRA-S5.6). Its states along $Q$ are precisely $Y_j(x_0)$, by the exact
prefix transfer, so its three selected root states would belong to
$\widehat{\mathcal S}$. This proves (TRA-S5.7).

**Discussion.** This strengthening evaluates only the decoded prefix
$Q$, including its exit state; it uses neither the hidden word $H$ nor the
omitted closing equation. All quantities and the rejection outcome are
functions of the original observation. Its compatible physical carrier
$\mathcal C$, and therefore properness in (TRA-SC.6), remain unchanged.
This carrier statement is separate from uniqueness of an integer state
candidate under the zero hypothesis. No reconstruction lower bound for
arbitrary subsequent algorithms is asserted.

## TRA-S6. Single-Root Projection And Window Certificates

**Status: Proved.** This statement retains the row context (TRA-SC.1),
but requires only one rooted word, not a common-type triple. All decorated
carrier and progression symbols below are local specializations.

Write $w=ps$ at its first-critical prefix, with
$|p|=k$, $|p|_1=A$, $N=n-k$, $U=u-A$, and observe only

```math
\left(k,A,r_2,r_3\right),\qquad
r_2=[-3^{-A}\rho(p)]_{2^k},\quad
r_3=[2^{k-n}\rho(s)]_{3^U}.
\tag{TRA-S6.1}
```

For a nonempty observation, $p$ is uniquely determined and its exact
physical carrier is

```math
\mathcal C^{\mathrm{root}}
=\{ps:|s|=N,\ |s|_1=U,\ \rho(s)\equiv2^N r_3\pmod{3^U}\}.
\tag{TRA-S6.2}
```

Put $M_{\mathrm{root}}=2^k3^U$ and let $R_{\mathrm{root}}$ be the least
CRT representative of $(r_2,r_3)$. For $0\le j\le k$, put
$a_j=|p_{[0,j)}|_1$, $c_j=\rho(p_{[0,j)})$, and
$Y_j(x)=(3^{a_j}x+c_j)/2^j$. With
$V=\lfloor2^z(3^u-2^u)/D\rfloor$, define

```math
\begin{aligned}
L_{\mathrm{root}}&=\max_{0\le j\le k}
 \left\lceil\frac{2^j-c_j}{3^{a_j}}\right\rceil,\qquad
V_{\mathrm{root}}=\min_{0\le j\le k}
 \left\lfloor\frac{2^jV-c_j}{3^{a_j}}\right\rfloor,\\
\widehat T_{\mathrm{root}}&=
(R_{\mathrm{root}}+M_{\mathrm{root}}\mathbb Z)
\cap[L_{\mathrm{root}},V_{\mathrm{root}}].
\end{aligned}
\tag{TRA-S6.3}
```

Then

```math
\widehat T_{\mathrm{root}}=\varnothing
\quad\Longrightarrow\quad
\{w\in\mathcal C^{\mathrm{root}}:D\mid\rho(w)\}=\varnothing.
\tag{TRA-S6.4}
```

Let $\mathcal C$ be a three-root carrier of (TRA-SC.5), and
$\operatorname{rot}_{r_i}\mathcal C$ its words rerooted at its selected
root $r_i$. Its single-root projection obeys

```math
\operatorname{rot}_{r_i}\mathcal C\subseteq\mathcal C_i^{\mathrm{root}},
\qquad
\operatorname{Proper}(\mathcal C)
\Longrightarrow\operatorname{Proper}(\mathcal C_i^{\mathrm{root}}).
\tag{TRA-S6.5}
```

In particular, every individual-root G2 miss on a proper three-root
carrier supplies a proper single-root certificate covering those same
necklaces. This assertion does not include rejection using the longer
decoded prefix or coupled arc equations.

**Proof.** Fixed-length, fixed-weight dyadic numerator injectivity
(imported EIS-R20) recovers $p$ from $r_2$. The observed $r_3$ is exactly
the suffix congruence in (TRA-S6.2). Every such suffix preserves the
first-critical prefix and all observations, proving equality of carriers.
The prefix cylinder congruence makes every $Y_j(x)$ integral with itinerary
$p$ for $x\equiv R_{\mathrm{root}}\pmod{M_{\mathrm{root}}}$, by the same
concatenation calculation as TRA-S5. Intersecting its increasing affine
state windows gives (TRA-S6.3). A zero word has the positive integral fixed
state $\rho(w)/D$, satisfies EIS-R23b's two congruences, and obeys the
universal numerator bound at every rotation. Hence it lies in the displayed
progression, proving (TRA-S6.4). Projection forgets observations and enlarges
the carrier. Rerooting preserves necklaces and their canonical phases,
proving (TRA-S6.5). A G2 miss empties the larger root-only state window
already, so also empties (TRA-S6.3).

**Discussion.** Neither a common triple nor an observable choice of a good
root is required for this conditional family certificate. Existential root
coverage and a transcript-measurable policy remain different claims.
Nonempty $\widehat T_{\mathrm{root}}$ does not impose the hidden suffix
equation and does not establish a zero word.

## TRA-S7. Pinned-Prefix Joins And Proper Policy Recursion

**Status: Proved conditional on the declared singleton-candidate regime.**
Use a fixed physical root gauge and queries $j\in\mathbb Z/n\mathbb Z$,
each revealing exactly the TRA-S6 observation at root $j$. A transcript
carrier $\mathcal C$ is the intersection of those physical observation
fibers. Assume every answer attainable from the initial carrier has
$|\widehat T_{\mathrm{root}}|\le1$. This is a hypothesis, not an all-row bound.

An answer with empty $\widehat T_{\mathrm{root}}$ rejects. Otherwise its
unique integer determines the state at every position of its observed
prefix, including its exit. Maintain their partial assignment
$\mathbf x_{\mathrm{obs}}$ on physical positions modulo $n$.
Reject if two observed assignments disagree at the same position or assign
the same integer to distinct positions. Do not evaluate transitions across
unobserved edges. These rejection rules are sound:

```math
\operatorname{Reject}(\text{transcript})
\Longrightarrow
\{w\in\mathcal C:D\mid\rho(w)\}=\varnothing.
\tag{TRA-S7.1}
```

For each query $j$ and realized answer $o$, let
$\mathcal C_{j,o}\subseteq\mathcal C$ be the exact physical child fiber,
and $\mathbf x_{j,o}$ the union assignment if it is consistent. A policy
is proper only if every answer path retains at least two necklaces and
canonical phases, including at rejection. Its exact finite feasibility is

```math
\begin{aligned}
\operatorname{Win}(\mathcal C,\mathbf x_{\mathrm{obs}})
\iff\exists j\ \forall o\text{ realized on }\mathcal C:\quad
&\operatorname{Proper}(\mathcal C_{j,o})\ \land\\
&\left(\operatorname{Reject}(j,o)\ \lor\
\operatorname{Win}(\mathcal C_{j,o},\mathbf x_{j,o})\right).
\end{aligned}
\tag{TRA-S7.2}
```

Discard a query whose consistent answer leaves both the carrier and the
assignment unchanged; with no winning query the value is false. The
initial carrier and its initial assignment are assumed proper and
nonrejecting.

**Proof.** TRA-S6 forces the observed prefix states for every hypothetical
zero. Such states agree at common physical positions. A repeated state at
distinct positions in an integer cycle gives a period strictly dividing
the displayed word length. Repetition of that period divides both $n$ and
$u$, contradicting $\gcd(n,u)=1$. Thus the assignment tests are necessary.
No missing-edge equation is used, proving (TRA-S7.1).

All future answer partitions depend only on the physical carrier, and all
previous state constraints in this model are retained in the partial
assignment. A no-change answer therefore supplies no future advantage.
For any informative query, every nonrejecting child either has smaller
carrier cardinality or, at equal carrier, more assigned positions. Recursion
on these finite quantities proves (TRA-S7.2) by the ordinary existential
choice of query and universal quantifier over its answers. A nonproper
child cannot become proper under further intersection, so it is losing
even if its arithmetic also rejects.

**Discussion.** Failure of (TRA-S7.2) is an exact limitation of these atomic
root queries and pinned-prefix rejection rules, conditional on the initial
transcript. It does not preclude another root chosen before that transcript,
coarser queries, full state evolution, or other analytic certificates.

## TRA-S8. Constant-Answer Cores And The Atomic First-Query Barrier

**Status: Proved.** Part A uses the TRA-S7 pinned-prefix model. Part B
uses only the row context and the TRA-S6 single-root observation.

### A. Constant-answer core criterion

For a proper nonrejecting transcript carrier $\mathcal C$, call a query
admissible if every realized answer fiber is proper. Suppose every
admissible query is constant on $\mathcal C$, and the union of all its
pinned-prefix assignments with the initial assignment is nonrejecting.
Then

```math
\operatorname{Win}(\mathcal C,\mathbf x_{\mathrm{obs}})=\mathrm{false}.
\tag{TRA-S8.1}
```

More generally, first join all constant admissible queries. If this union
is nonrejecting and every admissible splitting query has a nonrejecting
proper child satisfying the
constant-core criterion with this entire parent assignment retained, then
(TRA-S8.1) still holds.

**Proof.** Constant admissible queries leave the physical carrier unchanged.
Every subset of their consistent full state assignment is nonrejecting.
Any other query has a nonproper answer, so cannot be used by an all-proper
winning policy. This proves the first statement. In the second, constant
queries may precede the first splitting query, but their strongest joint
assignment is already included. Choose the supplied closed-core child at
that first split and apply the first statement. Neither argument resets
the hidden legal transcript or its state assignments.

### B. First-query obstruction on the full rooted language

Let $\mathcal W_{n,u}=\{w\in\{0,1\}^n:|w|_1=u\}$ be the full
rooted row language. For $w_*=0^z1^u$, its first-critical prefix has
length $k>z$, and

```math
\mathcal C^{\mathrm{root}}
\bigl(\text{single-root observation of }w_*\bigr)=\{w_*\}.
\tag{TRA-S8.2}
```

Consequently, on $\mathcal W_{n,u}$ every choice of first atomic critical
root query has a nonproper answer. No policy required to make such a query
and retain properness on every answer can succeed from this full prior.

**Proof.** The critical depth is $u+n-\log_2D>u>z$, so the prefix
contains all $z$ zeros of $w_*$ before crossing. TRA-S6 recovers that prefix
exactly; its remaining suffix must consist entirely of ones. This proves
(TRA-S8.2). For a query at any other physical root, rotate $w_*$ so that
the same prefix begins there. The full rooted prior contains that rotation,
and the answer still decodes one word.

**Discussion.** Part A concerns a restricted certificate/query model, not
an integer-cycle survivor. Part B is an information-overdisclosure boundary
already witnessed by an elementary extreme word; it is not intrinsic
intractability of the hard cycle regime. It need not survive restriction to
a prior excluding that word, and it does not apply to coarser queries or
independent analytic rejections before the first query. Neither part rules
out an existential cover by proper certificates selected at different roots.

## Accumulated Atomic Observation Context

`TRA-S9`–`TRA-S12` retain only the row hypotheses (TRA-SC.1), numerator
convention (TRA-SC.2), and properness definition (TRA-SC.6). They impose
neither common critical types nor a supplied three-root configuration.
Fix a prior $\Omega\subseteq\mathcal W_{n,u}$ of physically indexed words;
all restrictions on this prior remain in force. For a physical root
$j\in\mathbb Z/n\mathbb Z$, write $w^{(j)}=p_j s_j$, where $p_j$ first
reaches charge $u+d_2$ under the bit charges $1+w_i$. Put

```math
\begin{aligned}
k_j&=|p_j|,\quad A_j=|p_j|_1,\quad U_j=u-A_j,\\
\operatorname{CritObs}_j(w)
&=\left(k_j,A_j,[-3^{-A_j}\rho(p_j)]_{2^{k_j}},
[2^{-(n-k_j)}\rho(s_j)]_{3^{U_j}}\right),\\
\mathcal C_\tau
&=\{w\in\Omega:\operatorname{CritObs}_j(w)=o_j\text{ for }(j,o_j)\in\tau\},\\
\operatorname{PrefArc}_j&=[j,j+k_j),\qquad
\operatorname{ObsBits}(\tau)=\bigcup_{(j,o_j)\in\tau}\operatorname{PrefArc}_j.
\end{aligned}
\tag{TRA-SC.7}
```

$\tau$ is a finite compatible transcript, so $\mathcal C_\tau\ne\varnothing$;
its prefix words are exactly decoded by `TRA-S6`. Intervals here denote
cyclic physical bit sets; adjacent intervals belong to the same component.
$U_j$ is the local suffix one-count, not the temporal mechanical floor
$U_t$ used in bridge coordinates. All new descriptive operators below are
local to this result family. For denominators coprime to six, rational
residues modulo $2^b$ and $3^b$ use the inverse denominator; modulus one
has its unique residue.

## TRA-S9. Critical-Root Component And Interior Absorption

**Status: Proved.** Assume $\operatorname{ObsBits}(\tau)$ omits a bit,
and cut the circle there. In one observed component let $j_0$ be its
earliest root. For a later observed root $j$, put
$\ell=j-j_0$, $Q_{j_0,j}=w[j_0:j)$, $B=|Q_{j_0,j}|_1$ and write
$c_{j_0},c_j$ for their ternary observation residues. Then

```math
U_j\le U_{j_0}+B,\qquad
c_j=\left[2^{-\ell}\bigl(3^B c_{j_0}+\rho(Q_{j_0,j})\bigr)\right]_{3^{U_j}}.
\tag{TRA-S9.1}
```

The decoded component word and the earliest ternary residue determine
every observation in the component. Moreover, if a further root's critical
prefix is contained in the observed union for one carrier member, it is
the same prefix for every member, and

```math
\operatorname{PrefArc}_j\subseteq\operatorname{ObsBits}(\tau)
\Longrightarrow
\operatorname{CritObs}_j\text{ is constant on }\mathcal C_\tau.
\tag{TRA-S9.2}
```

**Proof.** For every physical word, including nonzeros, the canonical
rational fixed coordinate $X_j(w)=\rho(w^{(j)})/D$ satisfies

```math
[X_j(w)]_{3^{U_j}}=c_j,\qquad
2^\ell X_j(w)=3^B X_{j_0}(w)+\rho(Q_{j_0,j}).
\tag{TRA-S9.3}
```

The first identity follows by concatenation and
$D\equiv2^n\pmod{3^{U_j}}$; the second is the imported full-$D$
rotation identity `XRS-R39`, divided by $D$. Thus the earliest residue
transports to precision $3^{U_{j_0}+B}$.

For completeness, lift the positive-charge cumulative sum to the line.
Moving the starting point right increases the target cumulative sum by a
positive amount. The first endpoint reaching it cannot move left. Hence,
for critical endpoints $E(j)=j+k_j$, $j_0<j$ implies
$E(j_0)\le E(j)$. Consequently
$B+A_j=|w[j_0:E(j))|_1\ge A_{j_0}$, proving the precision inequality
and (TRA-S9.1). Changing the representative of $c_{j_0}$ changes its
transport by a multiple of $3^{U_{j_0}+B}$, so the reduction is well defined.
Lengths, prefix weights and dyadic residues are already fixed by the
component word. A contained additional prefix has the same first stopping
point for all carrier words, so the same argument proves (TRA-S9.2).

**Discussion.** A nonconstant atomic query must add an observed bit on
each realized answer. The converse fails in general because the prior may
already determine additional bits. This is data absorption, not a prohibition
of further deductions from the data already observed.

## TRA-S10. Four-Observation Basis For A Proper Carrier

**Bound Result.** **Status: Proved.** For every proper $\mathcal C_\tau$,

```math
\begin{gathered}
\#\pi_0(\operatorname{ObsBits}(\tau))\le2,\\
\exists\tau_0\subseteq\tau:\quad |\tau_0|\le4,\qquad
\operatorname{ObsBits}(\tau_0)=\operatorname{ObsBits}(\tau),\qquad
\mathcal C_{\tau_0}=\mathcal C_\tau.
\end{gathered}
\tag{TRA-S10.1}
```

**Proof.** Properness implies that not all physical bits are decoded:
otherwise the compatible carrier would be a singleton. Cut at an omitted
bit. For any word in the carrier, each observed critical interval has
charge at least $u+d_2>u$, whereas the whole row has charge
$n+u=2u+z<3u$. Therefore three disjoint observed critical intervals are
impossible. Selecting one interval from each component proves the component
bound (including the empty-transcript case).

Take an inclusion-minimal subcollection with the same union and list its
intervals $J_1,\ldots,J_m$ in increasing left-endpoint order. No selected
interval contains another, so the right endpoints increase strictly. If
$J_i$ meets $J_{i+2}$, their union contains $J_{i+1}$, contradicting
minimality. Thus $J_i$ and $J_{i+2}$ are disjoint. If $m\ge5$, then
$J_1,J_3,J_5$ are three disjoint critical intervals, a contradiction.

The selected intervals retain the earliest root of each component because
no later interval covers its leftmost bit. Their observations therefore
fix the same component words and earliest ternary residues. `TRA-S9`
recovers every omitted observation on every word in $\Omega$ satisfying
the selected observations. This gives both carrier inclusions and proves
(TRA-S10.1). Fixed root labels along a compatible adaptive branch give the
same argument branchwise.

**Discussion.** The conclusion is an existential representation of a
compatible transcript, not a four-query adaptive policy, a runtime bound,
a bound on independent side information, or a zero-exclusion theorem.
Other answers to the selected queries may have nonproper carriers.

## TRA-S11. Observed-Component State System And Certificate Compression

**Status: Proved for the observed-arc subsystem.** Use the context of
`TRA-S9`, and let an observed component begin at $j_0$ with decoded word
$Q$, length $q$, and weight $B_Q$. Put

```math
\begin{aligned}
\operatorname{PrefState}_q(Q)&=[-3^{-B_Q}\rho(Q)]_{2^q},\qquad
V=\left\lfloor\frac{2^z(3^u-2^u)}D\right\rfloor,\\
Y_i^Q(x)&=\frac{3^{|Q_{[0,i)}|_1}x+\rho(Q_{[0,i)})}{2^i}
\quad(0\le i\le q),\\
\operatorname{CompState}_\tau(Q)
&=\{x\in\mathbb Z:x\equiv\operatorname{PrefState}_q(Q)\pmod{2^q},
\ x\equiv c_{j_0}\pmod{3^{U_{j_0}}}\}
\cap\bigcap_{i=0}^{q}\{x:1\le Y_i^Q(x)\le V\}.
\end{aligned}
\tag{TRA-S11.1}
```

The compatible integer assignments on the component satisfying every
observed prefix itinerary, its root ternary congruence, and the common
window at every prefix position including exits are exactly

```math
\{(Y_i^Q(x))_{i=0}^{q}:x\in\operatorname{CompState}_\tau(Q)\}.
\tag{TRA-S11.2}
```

The basis $\tau_0$ of `TRA-S10` determines the same observed-component
systems and every omitted atomic observation. Consequently any rejection
certificate determined by that data has a same-carrier representation from
at most four original observations.

**Proof.** The binary congruence is precisely the parity-cylinder condition
for the entire $Q$ (`TRA-S5`–`TRA-S6`); it makes all $Y_i^Q(x)$ integral
and gives the specified itinerary. The earliest ternary congruence implies
all later ones by (TRA-S9.1), now applied to the integer prefix states.
Conversely, agreement at overlapping prefix states, including shared exits
of adjacent prefixes, joins the observed itineraries into the single path
$Q$ and retains its earliest ternary congruence. The constituent prefixes
cover every component bit and every path state from entrance through exit,
so their window conditions are exactly the intersection in (TRA-S11.1).

The retained basis gives the same $Q$ and earliest ternary data and can
reconstruct all omitted answers. Hence it preserves (TRA-S11.2) and any
certificate computed from the full specified observations. In the
singleton-candidate pinned-prefix regime of `TRA-S7`, all positions an
interior query could pin were already covered; it supplies no new physical
position or conflicting independently chosen state.

**Discussion.** This subsystem does not impose hidden connecting edges,
global closure, or primitive-state distinctness. Distinctness and overlap
tests, when licensed, are retained as tests on the same assignments. Two
components remain subject to one shared physical carrier and are not
independent hidden-word choices. Compression of certificate data does not
assert a successful adaptive policy or a bounded derivation cost.

## TRA-S12. Positive Integer Prehistories Of A Pinned Component

**Status: Proved conditional on a singleton component state set.** Assume
the observed union has one nonempty component $Q$ and
$\operatorname{CompState}_\tau(Q)=\{x_*\}$. Put
$y_*=Y_q^Q(x_*)$, let $A=A_{j_0}$, $U_0=u-A$, and set
$N=n-q$, $U=u-B_Q$. Rotate both the physical words and the retained
prior to the component start, writing that prior as $\Omega_{j_0}$.
Then the exact hidden-word set is

```math
\begin{aligned}
\operatorname{Hidden}_\tau=\{H:\ &|H|=N,\ |H|_1=U,\ QH\in\Omega_{j_0},\\
&\rho(H)\equiv2^{-q}\bigl(Dc_{j_0}-3^U\rho(Q)\bigr)
\pmod{3^{U_0}}\},\\
\operatorname{rot}_{j_0}\mathcal C_\tau&=\{QH:H\in\operatorname{Hidden}_\tau\}.
\end{aligned}
\tag{TRA-S12.1}
```

For each such $H$,

```math
\begin{gathered}
\operatorname{PreIn}_H(x_*):=\frac{2^Nx_*-\rho(H)}{3^U}\in\mathbb Z_{>0},
\qquad T_H(\operatorname{PreIn}_H(x_*))=x_*,\\
\operatorname{PreIn}_H(x_*)\equiv y_*\pmod{3^{B_Q-A}},\\
\rho(QH)-Dx_*=2^q3^U\bigl(y_*-\operatorname{PreIn}_H(x_*)\bigr),\\
\exists w\in\mathcal C_\tau:D\mid\rho(w)
\iff y_*\in\{\operatorname{PreIn}_H(x_*):H\in\operatorname{Hidden}_\tau\}.
\end{gathered}
\tag{TRA-S12.2}
```

$T_H$ is the composition of $T_0(v)=v/2$, $T_1(v)=(3v+1)/2$ in
the specified word order. The claimed prehistories follow the actual
integer parity itinerary, not just those affine formulas on rational inputs.

**Proof.** Component absorption leaves precisely the decoded $Q$ and
$[X_{j_0}(w)]_{3^{U_0}}=c_{j_0}$, together with the unchanged prior.
Substitute $\rho(QH)=3^U\rho(Q)+2^q\rho(H)$ to prove (TRA-S12.1).
Because $Q$ contains the earliest critical prefix, $B_Q\ge A$ and
$U_0\ge U$. Reducing the congruence modulo $3^U$, using
$D\equiv2^n\pmod{3^U}$ and $x_*\equiv c_{j_0}\pmod{3^{U_0}}$,
gives $3^U\mid2^Nx_*-\rho(H)$.

We verify positivity and actual parity by backward induction, rather than
inferring them from divisibility alone. For any positive integer terminal
$x$ and binary word $H$ with this divisibility, if its last bit is zero,
then $\rho(H)=\rho(H')$ and the predecessor is $2x>0$; the remaining
divisibility is unchanged. If its last bit is one, then
$\rho(H)=3\rho(H')+2^{N-1}$, so $3\mid2x-1$ and the predecessor is
$v=(2x-1)/3$. It is a positive odd integer: $x=1$ cannot satisfy this
congruence, and $x\ge2$ gives $v\ge1$. Further,

```math
2^Nx-\rho(H)=3\bigl(2^{N-1}v-\rho(H')\bigr),
\tag{TRA-S12.3}
```

so the remaining word has the required divisibility by $3^{U-1}$.
The empty word terminates the induction. Each inverse zero step has an
even entrance, each inverse one step an odd entrance, proving the first
line of (TRA-S12.2).

Define a scalar target numerator, without assuming a word realizes it:

```math
\operatorname{CloseNum}_Q(x_*)
:=2^Nx_*-3^Uy_*
=2^{-q}\bigl(Dx_*-3^U\rho(Q)\bigr)\in\mathbb Z.
\tag{TRA-S12.4}
```

It is congruent to every $\rho(H)$ modulo $3^{U_0}$ by (TRA-S12.1).
Their difference is $3^U(\operatorname{PreIn}_H(x_*)-y_*)$; divide
by $3^U$ to obtain the entrance congruence, including the vacuous modulus
one case $B_Q=A$. Concatenation gives the closure identity. Any zero word
has its component entrance in the singleton necessary set, hence equal
to $x_*$. Conversely, an entrance equal to $y_*$ gives exact integral
closure through $QH$, proving the final equivalence.

**Discussion.** Hidden prehistories need not obey the window $[1,V]$
away from the observed component, nor have distinct states. No separation
of $y_*$ from their entrances is proved. The congruence and genuine positive
prehistories do not themselves establish a cycle. The target numerator in
(TRA-S12.4) is not the numerator of an asserted word $H_*$.

## TRA-S13. Exact Backward Generation And Hidden-Window Filtering

**Status: Proved.** Retain the singleton one-component context of `TRA-S12`.
The following operators are local. Let $J$ be either $\mathbb Z_{>0}$ or
$[1,V]\cap\mathbb Z$, and let $T$ denote the actual integer Collatz map.
For $h\ge0$, $b\in\mathbb Z$ and $x\in\mathbb Z_{>0}$, define

```math
\begin{aligned}
\operatorname{Word}_h(v)&:=(T^i(v)\bmod2)_{i=0}^{h-1},\\
\operatorname{PreSet}_{h,b}^{J}(x)
&:=\{v\in\mathbb Z_{>0}:T^h(v)=x,\ |\operatorname{Word}_h(v)|_1=b,
\ T^i(v)\in J\ (0\le i\le h)\}.
\end{aligned}
\tag{TRA-S13.1}
```

Invalid weights $b<0$ or $b>h$ give the empty set. The exact finite recursion is

```math
\begin{aligned}
\operatorname{PreSet}_{0,0}^{J}(x)&=\{x\}\cap J,\\
\operatorname{PreSet}_{h,b}^{J}(x)
&=J\cap\left(
\{2v:v\in\operatorname{PreSet}_{h-1,b}^{J}(x)\}
\ \cup\
\{(2v-1)/3:v\in\operatorname{PreSet}_{h-1,b-1}^{J}(x),\ v\equiv2\pmod3\}
\right),\quad h\ge1.
\end{aligned}
\tag{TRA-S13.2}
```

Put $M_{\mathrm{in}}=3^{B_Q-A}$ and let $\operatorname{Hidden}_\tau^J$
consist of the `TRA-S12` hidden words whose integer prehistories lie in $J$
at every position, including entrance and terminal. Then

```math
\begin{aligned}
\operatorname{InSet}_\tau^J
&:=\{\operatorname{PreIn}_H(x_*):H\in\operatorname{Hidden}_\tau^J\}\\
&=\{v\in\operatorname{PreSet}_{N,U}^{J}(x_*):
v\equiv y_*\pmod{M_{\mathrm{in}}},\quad
Q\operatorname{Word}_N(v)\in\Omega_{j_0}\}.
\end{aligned}
\tag{TRA-S13.3}
```

The map $H\mapsto\operatorname{PreIn}_H(x_*)$ is a bijection from
$\operatorname{Hidden}_\tau^J$ to this entrance set. In particular,

```math
\begin{gathered}
|\mathcal C_\tau|=|\operatorname{InSet}_\tau^{\mathbb Z_{>0}}|,\\
\exists w\in\mathcal C_\tau:D\mid\rho(w)
\iff y_*\in\operatorname{InSet}_\tau^{[1,V]\cap\mathbb Z},\\
\operatorname{InSet}_\tau^{[1,V]\cap\mathbb Z}=\varnothing
\Longrightarrow \{w\in\mathcal C_\tau:D\mid\rho(w)\}=\varnothing.
\end{gathered}
\tag{TRA-S13.4}
```

**Proof.** Splitting a positive integer trajectory by its first parity bit
gives the two inverse branches in (TRA-S13.2). The odd branch is positive
and odd exactly for positive $v\equiv2\pmod3$. Intersecting with $J$
checks the new entrance; the shorter trajectory already checks every other
state. Induction proves the recursion, including all-zero and empty words.

For a generated prehistory $H=\operatorname{Word}_N(v)$ ending at $x_*$,
the affine identity gives $\rho(H)=2^Nx_*-3^Uv$. By `TRA-S12`,
$\operatorname{CloseNum}_Q(x_*)=2^Nx_*-3^Uy_*$ has the required hidden
numerator residue modulo $3^{U_0}$. Since $U_0-U=B_Q-A$, the full hidden
congruence is equivalent to $v\equiv y_*\pmod{M_{\mathrm{in}}}$.
The remaining condition is exactly the unchanged prior. This proves both
inclusions in (TRA-S13.3). A fixed entrance has a unique length-$N$ actual
parity word, proving injectivity and the bijection. Finally every zero cycle
obeys the universal window on its hidden segment, and the entrance equality
is exactly closure by `TRA-S12`, proving (TRA-S13.4).

**Discussion.** The unfiltered recursion generates the physical carrier;
the window-filtered recursion generates only a necessary zero-state family.
Its size must not replace physical necklace/phase counts in a properness
test. This is an exact enumerator, not a polynomial-size compression or a
separation theorem. An arbitrary prior must be checked on the generated
word or retained in a proved equivalent state. Additional distinctness
constraints require their own path information; merging only by length,
weight and integer state does not automatically preserve them.

## TRA-S14. Forward-Conditioned Hidden Numerator Envelope

**Status: Proved.** **Bound Result.** In the singleton context of `TRA-S12`,
write $N=n-|Q|$, $U=u-|Q|_1$, $x_*$ for the component entrance and
$y_*=T_Q(x_*)$. For $0\le r\le N$, let $P_r$ be the first $r$ actual parity
bits starting at $y_*$, $b_r=|P_r|_1$, $v_r=T^r(y_*)$, and put
$h=N-r$, $a=U-b_r$. These variables are local to this statement.

```math
\begin{gathered}
\exists w\in\mathcal C_\tau:D\mid\rho(w)
\quad\Longrightarrow\quad
0\le a\le h,\qquad
3^a-2^a\le2^h x_*-3^a v_r
\le2^{h-a}(3^a-2^a)
\quad(0\le r\le N).
\end{gathered}
\tag{TRA-S14.1}
```

**Proof.** A closing hidden word must start with $P_r$ by determinism.
Its remaining word $S$ has length $h$, weight $a$ and
$2^h x_*=3^a v_r+\rho(S)$. If its one-positions are
$i_0<\cdots<i_{a-1}$, then $t\le i_t\le h-a+t$, whence

```math
3^a-2^a
=\sum_{t=0}^{a-1}2^t3^{a-1-t}
\le\rho(S)
\le2^{h-a}\sum_{t=0}^{a-1}2^t3^{a-1-t}.
\tag{TRA-S14.2}
```

The empty sum covers $a=0$. No legal-prior relaxation can invalidate this
necessary bound. At $r=N$ it reduces to $a=0$, $v_N=x_*$.

**Discussion.** At $r=0$ this is the formula-only hidden envelope; at full
depth it is exact closure. Intermediate tests use forward hypothetical-state
evolution, not new physical observations or a proper carrier refinement.
No uniform early rejection horizon or policy lower bound is asserted.

## Incoming-Order Context

`TRA-S15`–`TRA-S20` use the singleton one-component context of `TRA-S12`:
one fixed physical prior $\operatorname{Prior}_\tau:=\Omega_{j_0}$, a proper carrier with decoded $Q$,
and $\operatorname{CompState}_\tau(Q)=\{x_*\}$. Retain

```math
q=|Q|,\quad B_Q=|Q|_1,\quad N=n-q>0,\quad U=u-B_Q,\quad
y_*=Y_q^Q(x_*),\quad M_{\mathrm{in}}=3^{B_Q-A}.
\tag{TRA-SC.8}
```

Here $A$ is the earliest critical prefix's weight. The exact language is
$\operatorname{Hidden}_\tau$ from (TRA-S12.1), with its full prior and
modulus $3^{u-A}$ retained. For $0\le j\le N$, define the local physical
offset state and one-position order by

```math
\begin{aligned}
\operatorname{PreState}_{H,j}(x_*)&:=
\frac{2^{N-j}x_*-\rho(H_{[j,N)})}{3^{|H_{[j,N)}|_1}}
=T^j(\operatorname{PreIn}_H(x_*)),\\
\operatorname{OnePos}_0(H)&<\cdots<\operatorname{OnePos}_{U-1}(H),\\
H\preceq_{\mathrm{in}}\widetilde H
&\iff\operatorname{OnePos}_i(H)\le\operatorname{OnePos}_i(\widetilde H)
\quad(0\le i<U).
\end{aligned}
\tag{TRA-SC.9}
```

All these histories are positive integers with their actual parity words
(`TRA-S12`–`TRA-S13`); their terminal is $x_*$. This order compares
hidden words at the same cut, without separately canonicalizing them.
It is not the order on canonical bridges or necklaces. The canonical
zero predicate for this physical carrier is

```math
\exists w\in\mathcal C_\tau:D\mid\rho(w)
\iff y_*\in\operatorname{InSet}_\tau^{\mathbb Z_{>0}},\qquad
\operatorname{PreIn}_H(x_*)\equiv y_*\pmod{M_{\mathrm{in}}}.
\tag{TRA-SC.10}
```

The operators in this context are local refinements of the established
prehistory notation, not new project-wide symbols.

## TRA-S15. Common-Terminal Pointwise Order And Exact Merger

**Bound Result.** **Status: Proved.** This statement also applies outside
the carrier to any two length-$N$, weight-$U$ actual positive integer
prehistories ending at one positive integer $x_*$. Then

```math
H\preceq_{\mathrm{in}}\widetilde H
\Longrightarrow
\operatorname{PreState}_{H,j}(x_*)\ge
\operatorname{PreState}_{\widetilde H,j}(x_*)\quad(0\le j\le N).
\tag{TRA-S15.1}
```

If $H\ne\widetilde H$, set
$\ell_*=1+\max\{j:H_j\ne\widetilde H_j\}$. Under the same order,

```math
\begin{cases}
\operatorname{PreState}_{H,j}(x_*)>
\operatorname{PreState}_{\widetilde H,j}(x_*),&0\le j<\ell_*,\\
\operatorname{PreState}_{H,j}(x_*)=
\operatorname{PreState}_{\widetilde H,j}(x_*),&\ell_*\le j\le N.
\end{cases}
\tag{TRA-S15.2}
```

**Proof.** One-position order is generated by adjacent replacements
$10\mapsto01$. One construction processes the ones from right to left,
moving each to its prescribed final position; the already placed later
ones leave that position free. At common state $x>0$ after one such block,
the backward affine states are

```math
\begin{array}{c|ccc}
&\text{entrance}&\text{middle}&\text{exit}\\\hline
10&(4x-1)/3&2x&x\\
01&(4x-2)/3&(2x-1)/3&x.
\end{array}
\tag{TRA-S15.3}
```

The entrance difference is $1/3>0$ and the middle difference is
$(4x+1)/3>0$. All common inverse-prefix affine maps have positive slope,
so inequalities propagate to earlier offsets. Intermediate comparison
words need not be integral or belong to the prior. Their numerators increase
monotonically between the endpoint numerators, so their entrances
$(2^Nx_*-\rho(\cdot))/3^U$ remain between two positive entrances.
Forward application of their prescribed positive affine branches makes
every intermediate state positive; hence each swap comparison is licensed.
This proves (TRA-S15.1).

The common suffix gives equality from $\ell_*$ onward by backward
uniqueness. Equality earlier would, for the two *actual integer* histories,
force identical future parity suffixes by determinism, contradicting the
last differing bit. This proves (TRA-S15.2).

**Discussion.** No dyadic rescaling is needed with a fixed terminal.
This differs from `RR-R6`, which compares cyclic profiles with different
terminal states. Integer determinism is used only for the strict-merger
claim, not for the nonintegral intermediate swap words.

## TRA-S16. Maximal Incoming Frontier And State-Window Convexity

**Status: Proved.** Define

```math
\operatorname{MaxIn}_\tau
:=\operatorname{Max}_{\preceq_{\mathrm{in}}}(\operatorname{Hidden}_\tau).
\tag{TRA-S16.1}
```

For any coordinatewise downward-closed
$\operatorname{Accept}\subseteq\mathbb R^{N+1}$,

```math
\exists H\in\operatorname{Hidden}_\tau:
\operatorname{PreState}_{H,\bullet}(x_*)\in\operatorname{Accept}
\iff
\exists H\in\operatorname{MaxIn}_\tau:
\operatorname{PreState}_{H,\bullet}(x_*)\in\operatorname{Accept}.
\tag{TRA-S16.2}
```

In particular, joint upper-window feasibility is tested on the same
maximal word at every coordinate:

```math
\exists H\in\operatorname{Hidden}_\tau\ \forall j:
\operatorname{PreState}_{H,j}(x_*)\le V
\iff
\exists H\in\operatorname{MaxIn}_\tau\ \forall j:
\operatorname{PreState}_{H,j}(x_*)\le V.
\tag{TRA-S16.3}
```

If these equivalent conditions fail, the carrier has no zero, by `TRA-S13`.
The same implication holds for any position-dependent upper windows proved
necessary for every closing cycle.

**Bound Result.** For $H^-,H,H^+\in\operatorname{Hidden}_\tau$ with
$H^-\preceq_{\mathrm{in}}H\preceq_{\mathrm{in}}H^+$ and specified real
windows $\operatorname{Low}_j\le\operatorname{High}_j$,

```math
\left.
\begin{aligned}
\operatorname{Low}_j&\le\operatorname{PreState}_{H^+,j}(x_*),\\
\operatorname{PreState}_{H^-,j}(x_*)&\le\operatorname{High}_j
\end{aligned}\right\}\ (\forall j)
\Longrightarrow
\operatorname{Low}_j\le\operatorname{PreState}_{H,j}(x_*)
\le\operatorname{High}_j\quad(\forall j).
\tag{TRA-S16.4}
```

**Proof.** Every word has a maximal extension in the finite exact hidden
language. `TRA-S15` lowers its entire state vector, proving (TRA-S16.2)
and its upper-window specialization. The same order theorem sandwiches
the middle vector between the two extremal vectors, proving (TRA-S16.4).

**Discussion.** Maxima are taken inside the residue-compatible retained
prior, not the unrestricted binary language. No cardinality or efficient
construction of this frontier is established. The equality
$\operatorname{PreIn}_H(x_*)=y_*$ is not downward closed, so testing it
only on maximal words is not justified.

## TRA-S17. Ancestral Certificates Reject The Whole Carrier

**Status: Proved conditional on the stated dynamical certificate.** Let
$\operatorname{Per}_n$ be the positive integer states of least period $n$
under $T$. Let a certified set $\operatorname{CertAnc}_n\subseteq\mathbb Z_{>0}$
satisfy

```math
\forall x\in\operatorname{CertAnc}_n\ \forall k\ge0:
T^k(x)\notin\operatorname{Per}_n.
\tag{TRA-S17.1}
```

Then

```math
\exists H\in\operatorname{Hidden}_\tau\ \exists j\in\{0,\ldots,N\}:
\operatorname{PreState}_{H,j}(x_*)\in\operatorname{CertAnc}_n
\Longrightarrow
\nexists w\in\mathcal C_\tau:D\mid\rho(w).
\tag{TRA-S17.2}
```

For an integer threshold $b\ge1$, irrespective of whether its basin
property has been certified,

```math
\exists H\in\operatorname{Hidden}_\tau,\ j:
\operatorname{PreState}_{H,j}(x_*)<b
\iff
\exists H\in\operatorname{MaxIn}_\tau,\ j:
\operatorname{PreState}_{H,j}(x_*)<b.
\tag{TRA-S17.3}
```

This is a rejection criterion only with the additional premise
$[1,b)\cap\mathbb Z\subseteq\operatorname{CertAnc}_n$.

**Proof.** Each displayed node reaches $x_*$ in exactly $N-j$ steps.
The certificate therefore excludes $x_*\in\operatorname{Per}_n$.
A zero in this carrier must start its component at $x_*$. Its period is
exactly $n$: a smaller least period divides $n$, and repeating that parity
period would give a nontrivial common divisor of $n$ and $u$. This contradicts
the row's coprimality. The existential small-node predicate is downward
closed on the full vector, so `TRA-S16` proves (TRA-S17.3).

**Discussion.** The witnessing alias need not be the closing word. This
changes the rejection quantifier from all possible closing histories to
one certified ancestor of their shared absolute state. A cycle-minimum
lower bound alone does not certify the transient basin premise (TRA-S17.1).
No numerical basin threshold is imported or enlarged here.

## TRA-S18. Unequal-Clock Returns And The Nonperiodic Boundary

**Status: Proved.** For any $H,\widetilde H\in\operatorname{Hidden}_\tau$,

```math
\operatorname{PreState}_{H,j}(x_*)=
\operatorname{PreState}_{\widetilde H,k}(x_*),\quad0\le j<k\le N
\Longrightarrow T^{k-j}(x_*)=x_*.
\tag{TRA-S18.1}
```

Because $0<k-j\le N<n$, this implies the carrier has no zero. For an
incoming node and an observed state,

```math
\operatorname{PreState}_{H,j}(x_*)=Y_i^Q(x_*),\quad
0\le j\le N,\ 0\le i\le q
\Longrightarrow T^{i+N-j}(x_*)=x_*.
\tag{TRA-S18.2}
```

Return times strictly between zero and $n$ reject the carrier. Time zero
is only $(i,j)=(0,N)$; time $n$ is only $(i,j)=(q,0)$, precisely the
closing entrance equality. If $x_*$ is nonperiodic, then

```math
\begin{gathered}
\operatorname{PreState}_{H,j}(x_*)=
\operatorname{PreState}_{\widetilde H,k}(x_*)\Longrightarrow j=k,\\
\operatorname{PreState}_{H,j}(x_*)=Y_i^Q(x_*)\Longrightarrow(i,j)=(0,N).
\end{gathered}
\tag{TRA-S18.3}
```

**Proof.** A shared incoming node reaches $x_*$ after both $N-j$ and
$N-k$ steps. Subtract the two forward travel times by applying the longer
iterate to the shorter arrival, giving (TRA-S18.1). An observed state is
$T^i(x_*)$, so continuing its incoming path for $N-j$ steps proves
(TRA-S18.2). The inequalities and endpoint cases follow from $n=q+N$
with $q,N>0$. The least-period argument of `TRA-S17` proves rejection
for a shorter positive return. Nonperiodicity rules out every positive
return, proving (TRA-S18.3).

**Discussion.** Different aliases can be combined here because they are
proved actual integer paths to one absolute terminal, not hypothetical
states selected from incompatible zero words. A policy using only these
wrong-clock equalities is non-firing when $x_*$ is nonperiodic, regardless
of its choice of incoming histories. This is not a way to certify
nonperiodicity or a limitation on other analytic tests.

## TRA-S19. Classification Of Ordered Unit-Entrance Switches

**Status: Proved.** As in `TRA-S15`, the algebraic classification applies
to any distinct ordered length-$N$, weight-$U$ actual positive integer
histories with common terminal $x_*$. Then

```math
\begin{gathered}
H\preceq_{\mathrm{in}}\widetilde H,\quad H\ne\widetilde H,\\
\operatorname{PreIn}_H(x_*)-\operatorname{PreIn}_{\widetilde H}(x_*)=1
\iff
\exists m\ge1,\ H_{\mathrm{tail}}:\quad
H=1^m00H_{\mathrm{tail}},\qquad\widetilde H=0\,1^{m-1}01H_{\mathrm{tail}}.
\end{gathered}
\tag{TRA-S19.1}
```

The common suffix $H_{\mathrm{tail}}$ is a binary word of the required
remaining composition. The states are strictly
ordered for $j<m+2$ and equal for $j\ge m+2$.

**Proof.** Set $\ell_i=\operatorname{OnePos}_i(H)$ and
$k_i=\operatorname{OnePos}_i(\widetilde H)$ locally. The entrance difference is

```math
\sum_{i=0}^{U-1}\frac{2^{k_i}-2^{\ell_i}}{3^{i+1}}.
\tag{TRA-S19.2}
```

If it equals one, reduction in $\mathbb Z[1/3]$ modulo two forces
$\ell_0=0<k_0$: otherwise every nonzero summand is even. Nonnegativity of
the summands gives $2^{k_0}-1\le3$, so $k_0=1$ or $2$.
For $k_0=2$ the first term is already one, so all later positions agree,
giving $100H_{\mathrm{tail}}$ and $001H_{\mathrm{tail}}$. For $k_0=1$, the remaining sum is $2/3$.
Delete the first positions and replace the others by $\ell_{i+1}-1,k_{i+1}-1$;
their sum in the form (TRA-S19.2) is again one. The shortened position
arrays are nonnegative, strictly increasing, and ordered. Iteration must
end in the $k_0=2$ case because an empty residual sum cannot equal one.
It forces exactly the two displayed prefixes. Conversely, direct numerator
evaluation gives

```math
\rho(0\,1^{m-1}01H_{\mathrm{tail}})-\rho(1^m00H_{\mathrm{tail}})=3^U.
\tag{TRA-S19.3}
```

This proves the entrance difference; `TRA-S15` gives its exact merger.

In the carrier context, if $B_Q=A$, a supplied $H=1^m00H_{\mathrm{tail}}$ in
$\operatorname{Hidden}_\tau$ has the switched word in the same hidden
language whenever $Q\widetilde H\in\operatorname{Prior}_\tau$. Both histories are
positive integral by `TRA-S12`, and the switched states are no larger.
If $QH$ is zero, then

```math
\rho(Q\widetilde H)-\rho(QH)=2^q3^U,\qquad [2^q3^U]_D\in(\mathbb Z/D\mathbb Z)^\times,
\qquad D\nmid\rho(Q\widetilde H).
\tag{TRA-S19.4}
```

Thus the two words have different necklaces and different canonical
endpoint phases. They are a conditional proper same-carrier pair, not
an assertion that any zero or permitted switch exists. For $B_Q>A$,
two entrances in the same hidden carrier are congruent modulo
$M_{\mathrm{in}}>1$, so a unit-entrance pair is impossible there.

**Discussion.** A permitted switch preserves upper-window survival; lower
windows need not be preserved. The conditional construction does not
by itself exhibit an actual window-surviving proper carrier, nor show that
every hypothetical zero admits this block or the retained-prior test.

## TRA-S20. Synchronized Delayed-One Switches At Surplus Precision

**Status: Proved.** Take local integers $k\ge0$, $\ell\ge1$ and a
binary suffix $H_{\mathrm{tail}}$, with

```math
H=0^k1\,0^\ell H_{\mathrm{tail}},\qquad\widetilde H=0^{k+\ell}1H_{\mathrm{tail}},
\qquad U=1+|H_{\mathrm{tail}}|_1.
\tag{TRA-S20.1}
```

Then, for the surplus $B_Q-A\ge0$ in the carrier context,

```math
\begin{gathered}
\rho(\widetilde H)-\rho(H)=2^k(2^\ell-1)3^{U-1},\\
\rho(\widetilde H)\equiv\rho(H)\pmod{3^{u-A}}
\iff 2\cdot3^{B_Q-A}\mid\ell,\\
\operatorname{PreIn}_H(x_*)-\operatorname{PreIn}_{\widetilde H}(x_*)
=\frac{2^k(2^\ell-1)}3.
\end{gathered}
\tag{TRA-S20.2}
```

If the composition is the required $(N,U)$, $H\in\operatorname{Hidden}_\tau$,
the divisibility holds, and $Q\widetilde H\in\operatorname{Prior}_\tau$, then
$\widetilde H\in\operatorname{Hidden}_\tau$. Both positive integer
histories satisfy `TRA-S15`: strict lowering through offset $k+\ell$,
and merger at offset $k+\ell+1$. No fixed row is asserted to have enough
hidden length or a permitted block for this switch at every surplus.

**Proof.** Only the first one-position moves; all suffix positions agree,
giving the numerator and entrance differences. As
$u-A=U+(B_Q-A)$, residue equality is equivalent to
$3^{B_Q-A+1}\mid2^\ell-1$. It forces $\ell$ even. For
$\ell=2m$, the elementary lifting identity
$\nu_3(4^m-1)=1+\nu_3(m)$ proves the criterion. To verify that identity,
write $m=3^e m_0$ with $3\nmid m_0$; the binomial expansion gives
$\nu_3(4^{m_0}-1)=1$, and
$(1+3^b c)^3-1=3^{b+1}c+3^{2b+1}c^2+3^{3b}c^3$
raises the valuation by exactly one for $b\ge1$, $3\nmid c$.
Iterate $e$ times. The hidden residue and prior tests then give membership;
`TRA-S12` gives integrality and positivity, and `TRA-S15` gives the merger.

**Discussion.** This is an exact synchronized mode when its block and prior
hypotheses hold. Failure of this particular switch neither proves rigidity
nor excludes other same-clock mergers. No universal ancestral obstruction
or incoming-state separation is established.

## Exchange Context

`TRA-S21`–`TRA-S25` retain the singleton-component incoming context and
use the local scalar $\operatorname{Surp}:=B_Q-A\ge0$. A binary block chart
has finitely many disjoint blocks with alternatives $W_i^0,W_i^1$ of equal
length and weight, and fixed intervening words. Let $H_J$ change precisely
blocks $i\in J$ from the baseline $H_\varnothing\in\operatorname{Hidden}_\tau$.
Before block $i$ let $\operatorname{Len}_i$ and $\operatorname{Ones}_i$ be
the physical length and one-count. Define local exchange operators

```math
\begin{aligned}
\operatorname{LocGap}_i
&:=\frac{\rho(W_i^1)-\rho(W_i^0)}{3^{|W_i^0|_1}},\\
\operatorname{Exch}_i
&:=2^{\operatorname{Len}_i}3^{-\operatorname{Ones}_i}
\operatorname{LocGap}_i\in\mathbb Z[1/3],\\
\operatorname{Eff}_i
&:=\nu_3(\operatorname{Exch}_i)
=\nu_3(\operatorname{LocGap}_i)-\operatorname{Ones}_i.
\end{aligned}
\tag{TRA-SC.11}
```

Discard identical alternatives; take $\operatorname{Exch}_i\ne0$.
An arithmetic fiber means equivalence under entrance difference in
$3^{\operatorname{Surp}}\mathbb Z$, before the retained-prior test. It is
not automatically a physical carrier. `TRA-S24` and `TRA-S26` explicitly
override the row/carrier hypotheses for their unrestricted binary charts.

## TRA-S21. Context Cost And Compensated Splicing

**Status: Proved.** For every subset $J$,

```math
\begin{aligned}
\operatorname{PreIn}_{H_J}(x_*)
&=\operatorname{PreIn}_{H_\varnothing}(x_*)-
\sum_{i\in J}\operatorname{Exch}_i,\\
H_J\in\operatorname{Hidden}_\tau
&\iff QH_J\in\operatorname{Prior}_\tau\ \land\
\sum_{i\in J}\operatorname{Exch}_i\in3^{\operatorname{Surp}}\mathbb Z,\\
\operatorname{PreIn}_{H_J}(x_*)=y_*
&\iff\sum_{i\in J}\operatorname{Exch}_i
=\operatorname{PreIn}_{H_\varnothing}(x_*)-y_*.
\end{aligned}
\tag{TRA-S21.1}
```

Outside the hidden language, $\operatorname{PreIn}$ in this formula denotes
only its rational affine expression. For an isolated block change whose
switched word satisfies the prior,

```math
H_{\{i\}}\in\operatorname{Hidden}_\tau
\iff\operatorname{LocGap}_i\in
3^{\operatorname{Ones}_i+\operatorname{Surp}}\mathbb Z.
\tag{TRA-S21.2}
```

**Proof.** Write one splice as $PW_i^0H_{\mathrm{tail}}\mapsto
PW_i^1H_{\mathrm{tail}}$. Concatenation changes its numerator by
$2^{|P|}3^{|H_{\mathrm{tail}}|_1}
(\rho(W_i^1)-\rho(W_i^0))$. Divide by $3^U$ and subtract in the entrance
formula. Equal block compositions make every contextual factor independent
of the other choices; hence the changes add without cross terms.
`TRA-S12` retains modulus $3^{U+\operatorname{Surp}}$ on numerators,
which is exactly the displayed entrance condition. All denominators are
powers of three, and $2^{\operatorname{Len}_i}$ is a unit at three, proving
(TRA-S21.2). Actual integrality and positivity follow only after the full
hidden-language test, by `TRA-S12`.

**Discussion.** A unit local gap is an isolated permitted splice only if
$\operatorname{Ones}_i=\operatorname{Surp}=0$. The leading switch of
`TRA-S19` cannot be transported past an arbitrary fixed odd past. Modular
admissibility still does not imply the exact closing equality.

## TRA-S22. Valuation Disclosure And Necessary Compensation

**Bound Result.** **Status: Proved.** Suppose the values
$\operatorname{Eff}_i<\operatorname{Surp}$ are pairwise distinct. Then
any nonempty arithmetic fiber of the full binary chart has exactly

```math
2^{\#\{i:\operatorname{Eff}_i\ge\operatorname{Surp}\}}
\tag{TRA-S22.1}
```

words: every lower-depth choice is fixed, and every remaining choice is
free. Retained-prior restrictions can only remove words from this fiber.
In particular, in a nonempty chart where every local gap has valuation zero,
each fiber has size

```math
\begin{cases}
1,&\operatorname{Surp}\ge1,\\
2,&\operatorname{Surp}=0\text{ and the first block has }\operatorname{Ones}_1=0,\\
1,&\operatorname{Surp}=0\text{ and }\operatorname{Ones}_1>0.
\end{cases}
\tag{TRA-S22.2}
```

For any residue-preserving comparison, let $J$ be its changed indices,
$\epsilon_i\in\{-1,1\}$ their orientations, and
$e=\min_{i\in J}\operatorname{Eff}_i$. If $e<\operatorname{Surp}$, then

```math
\#\{i\in J:\operatorname{Eff}_i=e\}\ge2,\qquad
\sum_{\substack{i\in J\\\operatorname{Eff}_i=e}}
\epsilon_i3^{-e}\operatorname{Exch}_i\equiv0\pmod3.
\tag{TRA-S22.3}
```

**Proof.** A unique least-valuation summand cannot cancel with higher
valuations. Thus two choices in one fiber cannot differ at a lower-depth
index when those depths are distinct. Changing only higher-depth indices
preserves the fiber, proving (TRA-S22.1). Every nontrivial equal-composition
block contains a one. Consequently preceding one-counts strictly increase
across disjoint blocks. For unit-valuation local gaps,
$\operatorname{Eff}_i=-\operatorname{Ones}_i$, giving (TRA-S22.2).
Divide a residue-preserving difference by $3^e$ and reduce modulo three:
only the lowest-depth summands remain, proving (TRA-S22.3).

**Discussion.** Compensation at the lowest depth is necessary, not
sufficient for the full residue condition. The cardinalities concern one
declared chart, not an arbitrary carrier or incoming frontier.

## TRA-S23. Excursion Circuits And Monotone Factorization

**Status: Proved conditional on the stated splice closure.** For
$H,\widetilde H\in\operatorname{Hidden}_\tau$, define

```math
\operatorname{Bal}_j(H,\widetilde H)
:=|H_{[0,j)}|_1-|\widetilde H_{[0,j)}|_1\quad(0\le j\le N).
\tag{TRA-S23.1}
```

Its nonzero excursions between successive returns to zero determine
nontrivial disjoint equal-composition blocks; between them the words agree.
Orient their coefficients from $H$ to $\widetilde H$. A circuit is a
nonempty inclusion-minimal set $J$ satisfying
$\sum_{i\in J}\operatorname{Exch}_i\in3^{\operatorname{Surp}}\mathbb Z$.
Assume every excursion splice satisfies $QH_J\in\operatorname{Prior}_\tau$.
Then the differing excursions partition into circuits and yield

```math
H=H^{(0)},H^{(1)},\ldots,H^{(m)}=\widetilde H,
\qquad H^{(k)}\in\operatorname{Hidden}_\tau.
\tag{TRA-S23.2}
```

If $H\preceq_{\mathrm{in}}\widetilde H$, the path satisfies

```math
H^{(0)}\preceq_{\mathrm{in}}H^{(1)}\preceq_{\mathrm{in}}\cdots
\preceq_{\mathrm{in}}H^{(m)},\qquad
\operatorname{PreState}_{H^{(k+1)},j}(x_*)
\le\operatorname{PreState}_{H^{(k)},j}(x_*).
\tag{TRA-S23.3}
```

If both endpoints obey common two-sided coordinate windows, so does the
whole path.

**Proof.** Equal prefix counts at an excursion's endpoints give equal
block weights. The total coefficient sum belongs to
$3^{\operatorname{Surp}}\mathbb Z$ by `TRA-S21`. Remove a minimal nonempty
subset with that property. Its complement retains that property; repeat
until empty. Splice closure and `TRA-S21` give actual hidden membership
at every step. Under one-position order, prefix-count differences are
nonnegative, so every excursion replacement delays its ones, with global
ordinals unchanged. This proves path monotonicity; `TRA-S15` and `TRA-S16`
give pointwise decrease and window preservation.

**TRA-S23a. Canonical-Prior Splice Closure. Status: Proved.** The full rooted-word prior is
excursion-splice closed. On a coprime row, so is the prior imposing only a
canonical maximum-walk cut at the fixed root of $QH$. Indeed this latter
prior is characterized by

```math
u j-n|(QH)_{[0,j)}|_1\le0\quad(0\le j\le n).
\tag{TRA-S23a.1}
```

This is the physical-prefix form of
[CRF-R6–R6a](../constrained-rho-families/constrained-rho-families-results.md#crf-r6--exact-legal-maximum-rooted-bridge-language).
At each physical offset a splice has the prefix count of one of its two
endpoints, because counts match at the block boundaries; hence it preserves
the inequalities. Coprimality gives the unique maximum cut. Additional
nonlocal restrictions or a different marked cut require a separate proof
of splice closure.

**Discussion.** These circuits preserve the hidden carrier, not full-$D$
closure. A circuit may change the entrance. Factorization alone gives no
bound on frontier size, no efficient search, and no exclusion of $y_*$.

## TRA-S24. An Inseparable Two-Excursion Arithmetic Trade

**Status: Proved in the declared binary chart.** Take successive block
alternatives $(100,001)$ and $(1000000,0000001)$. With surplus one, their
local gaps are $1,21$ and their contextual exchanges are $1,56$. Thus

```math
1,56\notin3\mathbb Z,\qquad1+56=57\in3\mathbb Z,
\qquad
\begin{array}{c|rrrr}
J&\varnothing&\{1\}&\{2\}&\{1,2\}\\\hline
\rho(H_J)&11&20&515&524\\
[\rho(H_J)]_{27}&11&20&2&11
\end{array}
\tag{TRA-S24.1}
```

The diagonal pair has two balanced excursions and is ordered. Neither
single change stays in its residue fiber; the pair does. Whenever the
baseline and switched word satisfy an actual carrier's length, weight,
residue and prior requirements, both are genuine integer histories, their
entrance difference is $57$, and upper-window survival passes from the
earlier-one word to the later-one word.

**Proof.** For each weight-one block the numerator is the power of two
at its one-position. The second block starts at length three after one
one, so its contextual multiplier is $8/3$, giving $21(8/3)=56$.
Concatenation gives the displayed numerators. Each block is one balanced
excursion; apply `TRA-S21` and `TRA-S15` for the conditional realization.

**Discussion.** This exact symbolic example disproves independent blockwise
residue admissibility. No proper hard carrier, critical window survival or
bypass resistance outside the chart is asserted.

## TRA-S25. Denominator Depth And Circuit Arity

**Bound Result.** **Status: Proved.** For a nonempty chart set

```math
\operatorname{DenDepth}:=\max(0,-\min_i\operatorname{Eff}_i),\qquad
\operatorname{Clr}_i:=3^{\operatorname{DenDepth}}\operatorname{Exch}_i
\in\mathbb Z.
\tag{TRA-S25.1}
```

Then

```math
\sum_{i\in J}\operatorname{Exch}_i\in3^{\operatorname{Surp}}\mathbb Z
\iff\sum_{i\in J}\operatorname{Clr}_i\equiv0
\pmod{3^{\operatorname{DenDepth}+\operatorname{Surp}}},
\qquad
J\text{ a circuit}\Longrightarrow
|J|\le3^{\operatorname{DenDepth}+\operatorname{Surp}}.
\tag{TRA-S25.2}
```

**Proof.** Clear denominators. For a circuit of size $m$, choose any order
of its coefficients. Its $m$ partial sums including the empty sum but
excluding the full sum must be distinct in the displayed cyclic group.
A repetition would give a nonempty proper zero-sum subset, contrary to
minimality. The group's order proves the bound, including modulus one.

**Discussion.** This is an exact finite-group arity theorem. It supplies no
numerical row exclusion and does not remove the context-depth dependence.

## TRA-S26. Sharp Fixed-Surplus Chart Counterfamily

**Bound Result.** **Status: Proved for unrestricted binary charts and
common-terminal positive integer histories.** This result does not assume
or establish the common row, observed-component or retained-prior context.
For every integer $\operatorname{Surp}\ge0$ and $k\ge1$ there is an
ordered equal-composition binary chart with

```math
\operatorname{DenDepth}=k,\qquad m=3^{k+\operatorname{Surp}}
\tag{TRA-S26.1}
```

balanced excursions such that the baseline's arithmetic fiber contains
exactly the baseline and all-changed word. The full set is one circuit
of size $m$. Write $N=|H_\varnothing|$, $U=|H_\varnothing|_1$. For every
positive integer terminal $x_*$ satisfying
$2^Nx_*\equiv\rho(H_\varnothing)\pmod{3^U}$, both endpoint words are genuine positive integer
prehistories. At $\operatorname{Surp}=0$ every other chart word has
nonintegral entrance.

**Proof.** Start with common prefix $1^k$. In block $i\in\{1,\ldots,m\}$
use $W_i^0=1\,0^{\ell_i}$ and $W_i^1=0^{\ell_i}1$, so
$\operatorname{Ones}_i=k+i-1$. Choose $\ell_i$ successively to satisfy

```math
\operatorname{Clr}_i
=2^{\operatorname{Len}_i}\frac{2^{\ell_i}-1}{3^i}
\equiv1\pmod{3^{k+\operatorname{Surp}+1}}.
\tag{TRA-S26.2}
```

Here is an elementary construction. For $e\ge0$ and integers $b\ge0$,
put $\operatorname{Lift}_e(b)=(4^{3^e b}-1)/3^{e+1}$. The valuation
identity proved in `TRA-S20` gives, for distinct $b,b'$,

```math
\nu_3\bigl(\operatorname{Lift}_e(b)-\operatorname{Lift}_e(b')\bigr)
=\nu_3(b-b').
\tag{TRA-S26.3}
```

Indeed factor off $4^{3^e\min(b,b')}$ and apply that identity to the
positive difference. Thus the map is well-defined and injective, hence
bijective, on residues modulo any power of three. Choose a positive
integer $b_i$ with
$\operatorname{Lift}_{i-1}(b_i)\equiv
2^{-\operatorname{Len}_i}\pmod{3^{k+\operatorname{Surp}+1}}$,
and set $\ell_i=2\cdot3^{i-1}b_i$. The target is a unit, so $3\nmid b_i$.
This proves (TRA-S26.2) and
$\nu_3(\operatorname{LocGap}_i)=i-1$,
$\operatorname{Eff}_i=-k$. Each block is one balanced excursion.
For every subset $J$,

```math
\sum_{i\in J}\operatorname{Clr}_i\equiv|J|\pmod{3^{k+\operatorname{Surp}}},
\qquad
\nu_3\left(\sum_{i=1}^{m}\operatorname{Exch}_i\right)
=\operatorname{Surp}.
\tag{TRA-S26.4}
```

Only $|J|=0,m$ gives the baseline residue. The stronger modulus in
(TRA-S26.2) makes the full cleared sum congruent to $m$ modulo $3m$,
proving its exact valuation. A positive terminal compatible with the
baseline exists because $2^N$ is invertible modulo $3^U$. The endpoint
entrances differ by an integer, so both satisfy terminal integrality.
The backward-induction proof of `TRA-S12` gives positive actual parity
histories. At zero surplus, integrality itself requires
$\sum_{i\in J}\operatorname{Clr}_i\equiv0\pmod{3^k}$; all proper nonempty
subsets fail this condition.

**Discussion.** No arity bound depending only on surplus holds inside
these charts. This does not exclude connecting paths through words outside
the chart. Nor does it construct a family satisfying the actual coprime
row, critical-prefix, canonical-prior and cycle-window conditions jointly.
No general computational hardness or target-exclusion conclusion follows.
