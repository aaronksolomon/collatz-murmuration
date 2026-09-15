# Tractable Row Atlas — Root Observations And Policy Boundaries

Date: 2026-09-06; maintained through 2026-09-10

Status: proved observation decoders, exact state-window parametrizations,
nonreconstructive carrier families and scoped proper-policy obstructions.
No uniform zero-state feasibility or exclusion theorem is claimed.

This file follows the [Research Results File Standard](../../../../results-file-standard.md),
including stable labels, explicit status and scope, derivations, and reusable
named subresults. History belongs in the
[work ledger](../work/tractable-row-atlas-work.md).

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

- **Imported proved:** [EIS-R1](../../../certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md#eis-r1-canonical-necklace-section-and-rotation-coverage)
  gives primitive necklaces of exactly $n$ rooted words and their canonical
  legal section. [EIS-R6](../../../certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md#eis-r6-positive-mass-endpoint-coordinate-and-injective-lift)
  gives $E_D(I)=1+\kappa_D S_+(I)$ with $\kappa_D$ a unit,
  injectivity of the integer mass, and
  $\rho_{\mathrm{mech}}-\rho(I)=4S_+(I)$.
- **Imported proved:** [EIS-R22a](../../../certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md#eis-r22a-first-critical-cylinder-uniqueness)
  gives $N+U\le\log_2D$ and at most one zero word in each fixed critical
  prefix cylinder. Under $\log_2D>z+2$ and $u-z>2$, `EIS-R22b` forces
  a common-type triple in a hypothetical zero necklace.
- **Imported proved:** [EIS-R20](../../../certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md#eis-r20-prefix-cylinder-capacity-and-target-quotient-pinning)
  gives injectivity of $P\mapsto\rho(P)\pmod{2^{|P|}}$ for fixed-length,
  fixed-weight words, and hence injectivity of exact numerators. The
  necessary-zero interpretation of (TRA-SC.5), corresponding to `EIS-R23b`,
  is derived directly in `TRA-S2` on the present common domain.
- **Imported proved:** [XRS-R39](../../../certificate-closure/cross-row-structure/results/cross-row-structure-results.md#xrs-r39-two-root-determinant-and-slack-coupling)
  gives $2^j\rho(w^{(j)})-3^v\rho(w)=D\rho(w_{[0,j)})$.
  [EIS-R29](../../../certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md#eis-r29-exact-ternary-genealogy-and-bi-adic-pair-budget)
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
notation of [TFT-R6 and TFT-R14](../../../certificate-closure/target-fiber-testing/results/target-fiber-testing-results.md#tft-r6-root-excluded-target-family),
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
[CRF-R6–R6a](../../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md#crf-r6--exact-legal-maximum-rooted-bridge-language).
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

## TRA-S27. Exact Forward Entrance Sieve And Extension Budget

**Status: Proved.** Retain the singleton one-component context of
`TRA-S12`, without assuming properness, and put
$M_{\mathrm{in}}=3^{B_Q-A}$. Define the local operators

```math
\begin{aligned}
\operatorname{EntLow}_\tau
&:=\max\left\{1,\left\lceil
\frac{2^Nx_*-2^{N-U}(3^U-2^U)}{3^U}\right\rceil\right\},\\
\operatorname{EntHigh}_\tau
&:=\left\lfloor\frac{2^Nx_*-(3^U-2^U)}{3^U}\right\rfloor,\\
\operatorname{EntCand}_\tau
&:=[\operatorname{EntLow}_\tau,\operatorname{EntHigh}_\tau]
\cap(y_*+M_{\mathrm{in}}\mathbb Z).
\end{aligned}
\tag{TRA-S27.1}
```

Then the exact physical hidden language is

```math
\operatorname{Hidden}_\tau
=\left\{\operatorname{Word}_N(v):
\begin{array}{l}
v\in\operatorname{EntCand}_\tau,\quad T^N(v)=x_*,\\
|\operatorname{Word}_N(v)|_1=U,\quad
Q\operatorname{Word}_N(v)\in\Omega_{j_0}
\end{array}\right\}.
\tag{TRA-S27.2}
```

**Bound Result.** Put
$\operatorname{EntBudget}_\tau:=2^Nx_*/(3^UM_{\mathrm{in}})
=2^{n-q}x_*/3^{u-A}$. For $U>0$,

```math
\begin{gathered}
|\operatorname{EntCand}_\tau|
=\max\left\{0,
\left\lfloor\frac{\operatorname{EntHigh}_\tau-y_*}{M_{\mathrm{in}}}\right\rfloor
-\left\lceil\frac{\operatorname{EntLow}_\tau-y_*}{M_{\mathrm{in}}}\right\rceil+1
\right\},\\
|\mathcal C_\tau|=|\operatorname{Hidden}_\tau|
\le|\operatorname{EntCand}_\tau|
\le\left\lceil\operatorname{EntBudget}_\tau\right\rceil,\\
\operatorname{EntBudget}_\tau\le1
\Longrightarrow |\mathcal C_\tau|\le1.
\end{gathered}
\tag{TRA-S27.3}
```

If a second singleton component context $\tau'$ on the same row extends
$Q$ to $QH_{\mathrm{ext}}$ at the same earliest root, retaining the same
$A$ and $x_*$, then

```math
\operatorname{EntBudget}_{\tau'}
=2^{-|H_{\mathrm{ext}}|}\operatorname{EntBudget}_\tau.
\tag{TRA-S27.4}
```

For $U=0$, the sole possible word and entrance are $0^N$ and $2^Nx_*$;
the congruence and prior tests in (TRA-S27.2) decide whether it belongs.

**Proof.** The numerator extrema in (TRA-S14.2), substituted into
$v=(2^Nx_*-\rho(H))/3^U$, give (TRA-S27.1). The remaining tests are
exactly (TRA-S13.3), proving (TRA-S27.2). Distinct accepted entrances give
distinct words by determinism. The displayed floor/ceiling count enumerates
the progression even when the interval is empty. For $U>0$ its points lie
in $0<v<2^Nx_*/3^U$. After division by $M_{\mathrm{in}}$, an interval of
length $\operatorname{EntBudget}_\tau$ contains at most
$\lceil\operatorname{EntBudget}_\tau\rceil$
points of the translated integer lattice. Finally $q$ increases by
$|H_{\mathrm{ext}}|$
while $u-A$ and $x_*$ remain fixed, proving (TRA-S27.4).

**Discussion.** No hidden-state window is imposed in the physical sieve.
Window filtering follows exact membership and cannot replace physical
properness. The extension identity scales an unrounded enumeration budget,
not actual family sizes, rerooted budgets, or computation time; no generic
polynomial bound or target exclusion follows.

## TRA-S28. Upper-Window Invariance Of Incoming Upper Cones

**Status: Proved.** In the incoming-order context, write
$\mathcal H=\operatorname{Hidden}_\tau$ and
$\mathcal H^V=\{H\in\mathcal H:
\operatorname{PreState}_{H,j}(x_*)\le V\ (0\le j\le N)\}$ locally.
Then

```math
\begin{gathered}
H\in\mathcal H^V,\quad H\preceq_{\mathrm{in}}K\in\mathcal H
\Longrightarrow K\in\mathcal H^V,\\
\{K\in\mathcal H^V:H\prec_{\mathrm{in}}K\}
=\{K\in\mathcal H:H\prec_{\mathrm{in}}K\}\quad(H\in\mathcal H^V),\\
\operatorname{Max}_{\preceq_{\mathrm{in}}}(\mathcal H^V)
=\operatorname{Max}_{\preceq_{\mathrm{in}}}(\mathcal H)\cap\mathcal H^V.
\end{gathered}
\tag{TRA-S28.1}
```

Let $\operatorname{Exc}(H,K)$ denote the balanced excursions of `TRA-S23`.
For $H$ in a finite hidden sublanguage $\mathcal F$, define

```math
\operatorname{UpArity}_{\mathcal F}(H)
:=\min_{\substack{K\in\mathcal F\\H\prec_{\mathrm{in}}K}}
\#\operatorname{Exc}(H,K),\qquad \min\varnothing:=\infty.
\tag{TRA-S28.2}
```

For $H\in\mathcal H^V$,

```math
\operatorname{UpArity}_{\mathcal H^V}(H)
=\operatorname{UpArity}_{\mathcal H}(H).
\tag{TRA-S28.3}
```

Thus every nonmaximal word of $\mathcal H^V$ has a one- or two-excursion
strict upper neighbour if and only if

```math
\{H\in\mathcal H:
2<\operatorname{UpArity}_{\mathcal H}(H)<\infty\}
\cap\mathcal H^V=\varnothing.
\tag{TRA-S28.4}
```

**Proof.** `TRA-S15` lowers every state when the ones move right, proving
upper closure and equality of strict upper cones. A surviving word is
therefore maximal in one language exactly when it is maximal in the other.
Taking the same minimum over the identical cones proves the remaining
statements.

**Discussion.** Upper windows can delete a failing starting word, but
cannot add a monotone bypass above one that survives. A nontrivial lower
window need not preserve this property. No frontier-size or search-cost
bound is implied.

## Cover And Escape Context

`TRA-S28`–`TRA-S28a` retain the singleton-component incoming context. `TRA-S29`–
`TRA-S32` also state word-combinatorial conclusions outside the common row
and observed-carrier hypotheses; their unrestricted domains are explicit.
Throughout, $\operatorname{Surp}\in\mathbb Z_{\ge0}$ is either the actual
$B_Q-A$ or a declared surplus exponent on an unrestricted residue fiber.
For words of length $N$ and weight $U$, use the fixed-cut order
$\preceq_{\mathrm{in}}$ of `TRA-S15`. Define

```math
\operatorname{Fib}(H^-)
:=\{H\in\{0,1\}^N:|H|_1=U,\quad
\rho(H)\equiv\rho(H^-)\pmod{3^{U+\operatorname{Surp}}}\}.
\tag{TRA-SC.12}
```

This is a complete arithmetic fiber, not an asserted proper physical
carrier. `Exc` denotes the balanced excursions defined by (TRA-S23.1).

## TRA-S28a. Upper-Window Invariance Of Monotone Reachability

**Status: Proved from TRA-S28.** Retain its exact hidden language
$\mathcal H$ and upper-window sublanguage $\mathcal H^V$. For an integer
$k\ge1$, let $\operatorname{Reach}_k^{\mathcal F}(H)$ be the vertices
reachable in $\mathcal F$ by increasing edges having at most $k$ balanced
excursions. Then

```math
H\in\mathcal H^V\Longrightarrow
\operatorname{Reach}_k^{\mathcal H^V}(H)
=\operatorname{Reach}_k^{\mathcal H}(H).
\tag{TRA-S28a.1}
```

**Proof.** Every vertex on an increasing path beginning at $H$ belongs to
its upper cone. `TRA-S28` places that entire cone in $\mathcal H^V$, so
the admissible paths and reachable vertices are identical.

**Discussion.** The cone identity, maximality and minimum excursion arity
are already `TRA-S28`; only this explicit path consequence is added here.
Extra lower bounds above one or nonmonotone tests are outside the claim.

## TRA-S29. Thin Same-Residue Pairs Are Complete-Fiber Covers

**Status: Proved for unrestricted fixed-composition binary words.**
Call $H^-\prec_{\mathrm{in}}H^+$ thin if, for some last moving one-index
$k\in\{0,\ldots,U-1\}$, its changes in `OnePos` are in $\{0,1\}$
for indices below $k$, exactly $2$ at $k$, and zero above $k$.
If $H^+\in\operatorname{Fib}(H^-)$, then

```math
[H^-,H^+]_{\operatorname{Fib}(H^-)}=\{H^-,H^+\}.
\tag{TRA-S29.1}
```

Here the interval ranges over all binary words in the fiber. The same
cover identity holds after intersecting with any prior containing both
endpoints. Every strictly increasing path between them must therefore
contain the direct edge, with its full number of balanced excursions.

**Proof.** If two distinct words have corresponding one-positions differing
by at most one, let $i$ be their greatest differing index. Its contribution
to their numerator difference is a signed power of two times $3^{U-1-i}$;
all earlier contributions are divisible by $3^{U-i}$. Hence

```math
\nu_3(\rho(H)-\rho(\widetilde H))=U-1-i<U+\operatorname{Surp}.
\tag{TRA-S29.2}
```

For a word in the positional interval, the last moving position is its
lower endpoint, its middle position, or its upper endpoint. In the first
case, comparison with $H^-$ involves only unit shifts; residue equality
forces $H^-$. In the middle case, comparison with $H^-$ has the unique
lowest-valuation contribution at $k$, so residue equality is impossible.
In the last case, comparison with $H^+$ involves only unit shifts and
forces $H^+$. Intersecting with a prior cannot add intermediate words.
An increasing path with these endpoints cannot leave their order interval.

**Discussion.** This is resistance to monotone interpolation between the
specified endpoints. It neither blocks upward escapes outside their interval
nor excludes nonmonotone paths. No splice-closure hypothesis is needed.

## TRA-S30. Unbounded Excursion Arity In Complete-Fiber Covers

**Bound Result.** **Status: Proved for unrestricted complete residue
fibers and compatible positive integer histories.** For every integer
$m\ge3$ and $\operatorname{Surp}\ge0$ there are some $N$ and thin words
$H^-,H^+\in\{0,1\}^N$ of weight $U=m$ such that

```math
H^-\prec_{\mathrm{in}}H^+,\qquad
H^+\in\operatorname{Fib}(H^-),\qquad
[H^-,H^+]_{\operatorname{Fib}(H^-)}=\{H^-,H^+\},\qquad
\#\operatorname{Exc}(H^-,H^+)=m.
\tag{TRA-S30.1}
```

**Proof.** Use the local period
$\operatorname{Step}:=2\cdot3^{m+\operatorname{Surp}-2}$ and lower
one-positions $\ell_i=i\operatorname{Step}$ for $0\le i\le m-2$.
Choose $\ell_{m-1}\ge\ell_{m-2}+3$ with

```math
2^{\ell_{m-1}}\equiv-\frac{3^{m-1}-1}{2}
\pmod{3^{m+\operatorname{Surp}-1}}.
\tag{TRA-S30.2}
```

The right side is a unit. To prove existence, modulo $3^e$ every exponent
with $2^d\equiv1$ is even; writing $d=2b$, the identity from `TRA-S20`
gives $\nu_3(4^b-1)=1+\nu_3(b)$. Thus the order of two is
$2\cdot3^{e-1}$, the number of units, so its powers exhaust them.
Adding periods gives the required spacing. Let the upper positions be
$\ell_i+1$ for $i<m-1$ and $\ell_{m-1}+2$ for the last one; choose
$N\ge\ell_{m-1}+3$. Then

```math
\rho(H^+)-\rho(H^-)
=3\left(\sum_{i=0}^{m-2}2^{\ell_i}3^{m-2-i}
+2^{\ell_{m-1}}\right)
\equiv0\pmod{3^{m+\operatorname{Surp}}}.
\tag{TRA-S30.3}
```

Indeed every $2^{\ell_i}$ in the sum is one modulo
$3^{m+\operatorname{Surp}-1}$ and the geometric sum is
$(3^{m-1}-1)/2$. `TRA-S29` gives the cover; spacing separates its $m$
balanced excursions. For any positive terminal with
$2^Nx_*\equiv\rho(H^-)\pmod{3^m}$, both words have integral entrances.
Such terminals exist by invertibility of $2^N$. `TRA-S12`'s backward
induction gives positive integer histories for the entire fiber.
The contextual exchanges of these separate excursions are

```math
\operatorname{Exch}_i=\frac{2^{\ell_i}}{3^{i+1}}\quad(0\le i<m-1),
\qquad
\operatorname{Exch}_{m-1}=\frac{2^{\ell_{m-1}}}{3^{m-1}},
\qquad\operatorname{DenDepth}=m-1.
\tag{TRA-S30.4}
```

For a concrete symbolic specialization take

```math
\begin{gathered}
m=3,\quad\operatorname{Surp}=0,\quad N=14,\quad x_*=20,\\
\operatorname{OnePos}(H^-)=(0,6,11),\quad
\operatorname{OnePos}(H^+)=(1,7,13),\\
\rho(H^-)=2249,\quad\rho(H^+)=8594,\quad8594-2249=27\cdot235,\\
\operatorname{PreIn}_{H^-}(20)=12053,\qquad
\operatorname{PreIn}_{H^+}(20)=11818.
\end{gathered}
\tag{TRA-S30.5}
```

The unrestricted positional interval has $2\cdot2\cdot3=12$ words;
`TRA-S29` proves that only its endpoints have their common residue.

**Discussion.** This removes the chart restriction for prescribed-endpoint
monotone interpolation, strengthening the scope of the obstruction in
`TRA-S26` by a different construction. It does not supply a proper carrier
under the joint row, critical-prefix, canonical and cycle-window hypotheses,
and does not refute a small-upward-escape principle.

## TRA-S31. A One-Excursion Escape From The Constructed Covers

**Status: Proved in the complete fibers of `TRA-S30`; canonical transfer
is conditional on the stated embedding.** Put
$\ell_{\mathrm{esc}}=2\cdot3^{\operatorname{Surp}}$. From $H^-$ move
only its first one from zero to $\ell_{\mathrm{esc}}$, obtaining
$H^{\mathrm{esc}}$. Then

```math
H^-\prec_{\mathrm{in}}H^{\mathrm{esc}}\in\operatorname{Fib}(H^-),
\qquad\#\operatorname{Exc}(H^-,H^{\mathrm{esc}})=1,
\qquad H^{\mathrm{esc}}\npreceq_{\mathrm{in}}H^+.
\tag{TRA-S31.1}
```

**Proof.** The next one is at
$\ell_1=3^{m-2}\ell_{\mathrm{esc}}>\ell_{\mathrm{esc}}$, so the move
is a single valid excursion. Its numerator difference satisfies

```math
\rho(H^{\mathrm{esc}})-\rho(H^-)
=(2^{\ell_{\mathrm{esc}}}-1)3^{m-1},\qquad
\nu_3(2^{\ell_{\mathrm{esc}}}-1)=\operatorname{Surp}+1.
\tag{TRA-S31.2}
```

This proves residue membership. Its first position exceeds the first
upper endpoint position $1$, so it lies outside the endpoint interval.

For transfer, assume both $QH^-$ and $QH^+$ are admitted at the fixed
canonical maximum-walk root of the common coprime row with $1<n/u<2$,
with no extra nonlocal
prior restrictions. The remaining one-position ceilings are

```math
\operatorname{OneCeil}_i
:=\left\lfloor\frac{(B_Q+i)n}{u}\right\rfloor-q,
\qquad\operatorname{OnePos}_i(H)\le\operatorname{OneCeil}_i,
\qquad\operatorname{OneCeil}_{i+1}-\operatorname{OneCeil}_i\in\{1,2\}.
\tag{TRA-S31.3}
```

These inequalities are exactly the fixed-prefix specialization of
(TRA-S23a.1): before the one with global ordinal $B_Q+i$, the count is
$B_Q+i$. Admission of $H^+$ gives

```math
\operatorname{OneCeil}_0\ge\operatorname{OneCeil}_1-2
\ge\ell_1-1\ge\ell_{\mathrm{esc}}.
\tag{TRA-S31.4}
```

All other positions are those of $H^-$. Thus the escape is also canonical.
If these words inhabit an actual singleton-component carrier, residue
membership gives its full hidden membership. If $H^-$ survives its upper
windows, `TRA-S28a` gives survival of the escape.

**Discussion.** The construction proves a small escape for every lower
endpoint in this family, including each admitted ordinary canonical-cut
embedding. It asserts no such embedding exists under all hard-carrier
hypotheses. A separately retained nonlocal restriction may remove the
escape. The small witness of `TRA-S30` escapes to positions $(2,6,11)$,
changing its numerator by $27$ and its entrance by minus one.

## TRA-S32. Thin Collisions Under A Two-Spaced Upper Word

**Status: Proved for unrestricted thin equal-composition words.** Suppose
$H^-\prec_{\mathrm{in}}H^+$ is thin, belongs to one residue fiber, and

```math
\operatorname{OnePos}_{i+1}(H^+)-\operatorname{OnePos}_i(H^+)\le2
\quad(0\le i<U-1).
\tag{TRA-S32.1}
```

Then, for integers $\ell\ge0$, $m\ge1$ and a common binary suffix
$H_{\mathrm{tail}}$,

```math
\operatorname{Surp}=0,\qquad
H^-=0^\ell1^m00H_{\mathrm{tail}},\quad
H^+=0^\ell0\,1^{m-1}01H_{\mathrm{tail}},\qquad
\#\operatorname{Exc}(H^-,H^+)=1.
\tag{TRA-S32.2}
```

**Proof.** Write $k$ for the last moving one-index and locally set
$\operatorname{Pos}_i=\operatorname{OnePos}_i(H^+)$.
For $i<k$, let $\epsilon_i\in\{0,1\}$ be its shift. After factoring
$3^{U-k}$ from the numerator difference, residue equality requires

```math
3^{k+\operatorname{Surp}}\ \Bigm|\
2^{\operatorname{Pos}_k-2}
+\sum_{\substack{i<k\\\epsilon_i=1}}
2^{\operatorname{Pos}_i-1}3^{k-i-1}.
\tag{TRA-S32.3}
```

For $k=0$, the remaining expression is a power of two, giving zero
surplus and the conclusion with $m=1$. For $k\ge1$, cancellation modulo
three forces $\epsilon_{k-1}=1$. Distinct lower positions force
$\operatorname{Pos}_k-\operatorname{Pos}_{k-1}\ge2$; the upper gap
hypothesis forces equality. The last two terms combine into
$3\cdot2^{\operatorname{Pos}_{k-1}-1}$.
At each next level, cancellation forces the next $\epsilon_i=1$.
A gap one makes the two remaining unit terms add to three times a power
of two; a gap two makes their sum a power of two times five and cannot
cancel modulo three. Induction therefore forces every earlier one to move,
all earlier upper gaps to be one, and the last moving gap to be two.
The expression in (TRA-S32.3) becomes
$3^k2^{\operatorname{Pos}_0-1}$, forcing zero surplus. Reading the
positions gives (TRA-S32.2) with $\ell=\operatorname{Pos}_0-1$,
$m=k+1$. All positions after $k$ are unchanged.

**Discussion.** In particular, when the upper word is exactly the
mechanical suffix ceiling of (TRA-S31.3), no positive-surplus thin
collision exists, and at zero surplus every such pair has one excursion.
The hypothesis is spacing of the actual upper word, not merely existence
of a two-spaced ceiling above it. This does not classify general multi-step
position changes or prove a small escape from every nonmaximal history.
Canonical maximum-walk and minimum-state roots are not identified.

## TRA-S33. Physical Zero Budget For Exchange Arity

**Bound Result.** **Status: Proved for any binary block chart.** The row
and carrier hypotheses are unnecessary here. Let its common hidden word
have length $N$, weight $U$, and $m\ge1$ nontrivial disjoint blocks,
indexed by $i=1,\ldots,m$ in physical order. Put $b_i=|W_i^0|_1$,
$z_i=|W_i^0|-b_i$, and retain the exchange operators and
$\operatorname{DenDepth}$ of `TRA-S21`–`TRA-S25`. Then

```math
\begin{gathered}
0<|\operatorname{LocGap}_i|
\le(2^{z_i}-1)(1-(2/3)^{b_i})<2^{z_i},\\
z_i>\lambda_3\max\{0,\operatorname{Ones}_i+\operatorname{Eff}_i\},
\qquad \lambda_3:=\log_2 3.
\end{gathered}
\tag{TRA-S33.1}
```

Define the local integer
$\operatorname{ArityTail}:=\max\{0,m-\operatorname{DenDepth}-1\}$. Then

```math
\begin{gathered}
m\le\min\{U,N-U\},\qquad
N-U>\frac{\lambda_3}{2}
\operatorname{ArityTail}(\operatorname{ArityTail}+1),\\
m<\operatorname{DenDepth}+1+\sqrt{\frac{2(N-U)}{\lambda_3}}.
\end{gathered}
\tag{TRA-S33.2}
```

If the selected blocks constitute a circuit, its additional bound is
$m\le3^{\operatorname{DenDepth}+\operatorname{Surp}}$ by `TRA-S25`.
For a subset of blocks, retain their original physical contexts and compute
the denominator depth over that subset.

**Proof.** Each nontrivial equal-composition block has $b_i,z_i\ge1$
and nonzero numerator difference by fixed-composition numerator injectivity.
The numerator diameter (TRA-S1.3), divided by $3^{b_i}$, gives the
first line of (TRA-S33.1). If
$\operatorname{Ones}_i+\operatorname{Eff}_i\ge0$, the nonzero local gap
lies in $\mathbb Z[1/3]$ with this nonnegative valuation, hence is an
integer of absolute value at least
$3^{\operatorname{Ones}_i+\operatorname{Eff}_i}$. Otherwise $z_i>0$
suffices. This proves the second line. Disjointness gives
$\sum_i z_i\le N-U$, $m\le U$, and $\operatorname{Ones}_i\ge i-1$.
Since $\operatorname{Eff}_i\ge-\operatorname{DenDepth}$, summing
(TRA-S33.1) gives the triangular lower bound in (TRA-S33.2); its square
root implies the last inequality.

**Discussion.** At physical scale $N$, an arity proportional to $N$
requires denominator depth proportional to $N$. Deep contexts can make
the bound non-improving. This bounds disjoint exchange arity, not general
algorithmic complexity or the number of carrier words.

## TRA-S34. Critical-Length Obstructions To Unchanged Sparse Families

**Bound Result.** **Status: Proved.** In the singleton one-component
context, let $k_0,A$ be the length and weight of its earliest first-critical
prefix, and retain $\operatorname{Surp}=B_Q-A$, $U=u-B_Q$. Then

```math
\begin{gathered}
u+d_2\le k_0+A<u+d_2+2,\qquad k_0\ge A,\\
n<2u<4(U+\operatorname{Surp})+2d_2+4,\\
d_2<\log_2(1000)+13.3\log_2n.
\end{gathered}
\tag{TRA-S34.1}
```

The last line imports [CC-R11](../../../../cycle-bounds/cycle-bounds-results.md#cc-r11--explicit-two-log-denominator-lower-bound)
under its hypotheses $n,u>0$ and $2^n>3^u$.
For the exact, unpadded `TRA-S26` words with parameters
$k\ge1$, $\operatorname{Surp}\ge0$, their composition satisfies

```math
m=3^{k+\operatorname{Surp}},\qquad U=k+m,\qquad
N\ge k+m+3^m-1.
\tag{TRA-S34.2}
```

Consequently,

```math
\text{the unchanged TRA-S26 words fit this critical hidden context}
\quad\Longrightarrow\quad
(k,\operatorname{Surp},m)=(1,0,3).
\tag{TRA-S34.3}
```

For the explicit thin-cover construction of `TRA-S30`, its parameters
$m\ge3$, $\operatorname{Surp}\ge0$ instead satisfy

```math
\begin{gathered}
U=m,\qquad N\ge2(m-2)3^{m+\operatorname{Surp}-2}+6,\\
\text{these unchanged words fit this critical hidden context}
\quad\Longrightarrow\quad m+\operatorname{Surp}\le6.
\end{gathered}
\tag{TRA-S34.4}
```

**Proof.** Each prefix step increases length plus weight by one or two,
giving the first-critical overshoot bound. From $k_0\ge A$ and
$u=A+U+\operatorname{Surp}$ follows
$u<2(U+\operatorname{Surp})+d_2+2$. The standing $z<u$ gives $n<2u$.
Taking base-two logarithms of the denominator estimate in `CC-R11`
proves the last line of (TRA-S34.1).

In `TRA-S26`, each $\ell_i=2\cdot3^{i-1}b_i$ has $b_i\ge1$;
summing yields $\sum_i\ell_i\ge3^m-1$, proving (TRA-S34.2).
An embedding would have $n\ge3^m$ and, using the weaker
$d_2<10+14\log_2n$,

```math
n-28\log_2n
<4(m+\log_3m)+24\le8m+24.
\tag{TRA-S34.5}
```

For $m\ge9$, the function $v-28\log_2v$ increases on $v\ge3^m$,
so its value at $n$ exceeds $3^m-56m>8m+24$. The last strict inequality
follows from $3^9>64\cdot9+24$ and induction on integer $m\ge9$.
This contradicts (TRA-S34.5). Since $m$ is a positive power of three
and $k\ge1$, only the parameters in (TRA-S34.3) remain.

In `TRA-S30`, the penultimate lower one-position is
$2(m-2)3^{m+\operatorname{Surp}-2}$; the last lies at least three
later and the length at least three beyond it. This proves the new length
bound. Put $\ell=m+\operatorname{Surp}$ locally. If $\ell\ge7$, then
$n\ge2\cdot3^{\ell-2}$, and the same increasing function gives

```math
n-28\log_2n
>2\cdot3^{\ell-2}-56\ell+84>4\ell+24.
\tag{TRA-S34.6}
```

The final inequality follows from
$2\cdot3^5>60\cdot7-60$ and induction on $\ell\ge7$.
But (TRA-S34.1) with $U=m$ gives the opposite strict inequality,
proving (TRA-S34.4).

**Discussion.** No realization of the remaining small parameters is
asserted. These obstructions precede canonical and hidden-window tests
and are independent of determinant factorization. They exclude the two
unchanged constructions, not denser charts, additional hidden odd padding,
general thin covers, or arbitrary large circuits.

## TRA-S35. Coarse-Precision Singleton Gate And Properness Frontier

**Bound Result.** **Status: Proved for the complete full-rooted row
prior.** Retain the row hypotheses (TRA-SC.1), but impose no singleton
state or observed-component hypothesis. Put
$\Omega_{\mathrm{root}}=\{w\in\{0,1\}^n:|w|_1=u\}$.
For each $w=ps$, let $p$ be its first-critical prefix of type $(k,A)$,
and let $r_2,r_3$ be (TRA-S6.1). Define local operators for integers
$b,c\ge0$:

```math
\begin{aligned}
\operatorname{CoarseObs}_{b,c}(w)
&:=\left(k,A,[r_2]_{2^{\min(b,k)}},
[r_3]_{3^{\min(c,u-A)}}\right),\\
\operatorname{CoarseCar}_{b,c}(w)
&:=\{\widetilde w\in\Omega_{\mathrm{root}}:
\operatorname{CoarseObs}_{b,c}(\widetilde w)
=\operatorname{CoarseObs}_{b,c}(w)\},\\
\operatorname{AllProper}(b,c)
&\iff\forall w\in\Omega_{\mathrm{root}}:
\operatorname{Proper}(\operatorname{CoarseCar}_{b,c}(w)),\\
\operatorname{CritCharge}&:=n+u-\lfloor\log_2D\rfloor,\qquad
\operatorname{DyadGate}:=
\left\lfloor\frac{\operatorname{CritCharge}-z}{2}\right\rfloor.
\end{aligned}
\tag{TRA-S35.1}
```

Here `Proper` retains both necklace and canonical-phase multiplicity from
(TRA-SC.6). Then

```math
\begin{gathered}
1\le\operatorname{DyadGate}<u,\qquad
w_*=1^{\operatorname{DyadGate}}0^z1^{u-\operatorname{DyadGate}}
\in\Omega_{\mathrm{root}},\\
b\ge\operatorname{DyadGate},\quad c\ge0
\Longrightarrow
\operatorname{CoarseCar}_{b,c}(w_*)=\{w_*\},\\
\operatorname{AllProper}(b,c)\Longrightarrow b<\operatorname{DyadGate}.
\end{gathered}
\tag{TRA-S35.2}
```

Precision refinement gives

```math
\begin{gathered}
b'\ge b,\quad c'\ge c
\Longrightarrow
\operatorname{CoarseCar}_{b',c'}(w)
\subseteq\operatorname{CoarseCar}_{b,c}(w),\\
\operatorname{AllProper}(b',c')\Longrightarrow
\operatorname{AllProper}(b,c),\qquad
\operatorname{AllProper}(b,c)
\iff\operatorname{AllProper}(b,\min(c,u)).
\end{gathered}
\tag{TRA-S35.3}
```

Thus, for each $0\le b<\operatorname{DyadGate}$, the first nonproper
precision in $c=0,\ldots,u$, if any, excludes every larger $c$; if none
occurs, every $c\ge0$ is all-answer proper. This finite staircase and
(TRA-S35.2) determine all nonnegative precision pairs exactly.

**Proof.** First-criticality is first attainment of integer charge
$\operatorname{CritCharge}=\lceil u+d_2\rceil$. Since
$1\le\lfloor\log_2D\rfloor\le n-1$ and $z<u$,
$2\le2u-\lfloor\log_2D\rfloor\le2u-1$; hence the displayed range
for $\operatorname{DyadGate}$.

Write $\ell=\operatorname{DyadGate}$ locally. The word $w_*$ has

```math
(k,A)=
\begin{cases}
(\ell+z,\ell),&\operatorname{CritCharge}-z=2\ell,\\
(\ell+z+1,\ell+1),&\operatorname{CritCharge}-z=2\ell+1.
\end{cases}
\tag{TRA-S35.4}
```

Its dyadic residue satisfies $r_2\equiv-1\pmod{2^\ell}$, since
$\rho(1^\ell)=3^\ell-2^\ell$ and the concatenation identity reduces
the prefix residue to that of its first $\ell$ bits. Conversely, this
residue forces those bits to be ones: for a positive integer
$v\equiv-1\pmod{2^\ell}$, one odd step gives
$T(v)\equiv-1\pmod{2^{\ell-1}}$, and induction decodes all $\ell$
steps. The prefix parity-cylinder identity in `TRA-S5`–`TRA-S6` applies
to every physical word with this residue, without a zero hypothesis.

In the even case, type $(\ell+z,\ell)$ leaves exactly $z$ zeros after
the disclosed ones, followed by an all-one suffix. In the odd case,
$k+A=\operatorname{CritCharge}+1$ forces the last critical bit to be
one: a last zero would already leave charge $\operatorname{CritCharge}$
at the preceding prefix. The disclosed leading ones and this last one
exhaust the prefix weight, leaving exactly the intervening $z$ zeros and
again an all-one suffix. Thus each dyadic/type answer is singleton;
ternary refinement cannot enlarge it.

Higher precisions reduce to lower ones while preserving $(k,A)$, proving
the carrier inclusion. A nonempty subset of a nonproper carrier is still
nonproper, since either its necklace count or canonical-phase count is at
most one. Hence any nonproper attainable answer has nonproper descendants,
which proves the downset implication. Finally $u-A\le u$ makes all
$c\ge u$ identical observations, proving saturation and the finite
staircase conclusion.

**Discussion.** The gate concerns first queries on the complete rooted
prior. A canonical-only or adaptively restricted prior may omit $w_*$.
The staircase concerns physical properness, not integer-state feasibility,
rejection strength, or properness after additional adaptive queries.

## TRA-S36. One-Bit Root Query And Exact Endpoint Disclosure

**Status: Proved.** Retain the row and coarse-observation context of
`TRA-S35`, not the singleton-component context. For a rooted word $w$,
write $(k,A)$ and $(k_1,A_1)$ for the first-critical types at roots zero
and one, and $a=w_0$. Define local operators

```math
\operatorname{Over}(w):=k+A-\operatorname{CritCharge}\in\{0,1\},
\qquad
\operatorname{Need}(w):=1+a-\operatorname{Over}(w)\in\{0,1,2\}.
\tag{TRA-S36.1}
```

Let $\operatorname{EndBits}(w)$ be the shortest word beginning at physical
position $k$ whose length plus weight reaches $\operatorname{Need}(w)$;
use the periodic extension of $w$ if necessary. Then

```math
\begin{gathered}
\operatorname{EndBits}(w)\in
\begin{cases}
\{\varnothing\},&\operatorname{Need}(w)=0,\\
\{0,1\},&\operatorname{Need}(w)=1,\\
\{1,00,01\},&\operatorname{Need}(w)=2,
\end{cases}\\
k_1=k-1+|\operatorname{EndBits}(w)|,\qquad
A_1=A-a+|\operatorname{EndBits}(w)|_1.
\end{gathered}
\tag{TRA-S36.2}
```

Thus $(k,A,a,k_1,A_1)$ determines the entire word
$\operatorname{EndBits}(w)$, not merely its length and weight.

Specialize now to $(n,u,z)=(22,13,9)$, with
$\operatorname{CritCharge}=14$ and universal state ceiling $V=312$.
Every critical type has $A\le7$ and $u-A\ge6$, so none of the following
ternary precisions is clipped. Define

```math
\operatorname{JointObs}(w):=
\left(\operatorname{CoarseObs}_{1,4}(w),
\operatorname{CoarseObs}_{1,5+w_0}(\operatorname{rot}_1w)\right).
\tag{TRA-S36.3}
```

For all $w,\widetilde w\in\Omega_{\mathrm{root}}$,

```math
\operatorname{JointObs}(w)=\operatorname{JointObs}(\widetilde w)
\iff
\left(\operatorname{CoarseObs}_{2,5}(w),\operatorname{EndBits}(w)\right)
=
\left(\operatorname{CoarseObs}_{2,5}(\widetilde w),
\operatorname{EndBits}(\widetilde w)\right).
\tag{TRA-S36.4}
```

The two keys therefore define identical physical carriers, including after
intersection with any fixed prior.

For a coarse observation $o=(k_o,A_o,\bar r_2,\bar r_3)$ supplied with
its declared precisions $(b,c)$, define the local hypothetical-state gate

```math
G_1(o):=\left\{x\in\mathbb Z_{>0}:
\begin{array}{l}
x\equiv\bar r_2\pmod{2^{\min(b,k_o)}},\quad
x\equiv\bar r_3\pmod{3^{\min(c,u-A_o)}},\\
\text{the actual trajectory from }x\text{ has first-critical type }(k_o,A_o),\\
1\le T^i(x)\le V\quad(0\le i\le k_o)
\end{array}\right\}.
\tag{TRA-S36.5}
```

For an attained joint answer $(o_0,o_1)$, decode its equivalent root-zero
answer $\widehat o$ at $(2,5)$ and word $W=\operatorname{EndBits}(w)$.
Let $(k,A)$ be the type in $o_0$, and retain its first bit $a$. Then

```math
\begin{aligned}
J(o_0,o_1):=\{x\in G_1(o_0):T_a(x)\in G_1(o_1)\}
=\{x\in G_1(\widehat o):\ &\operatorname{Word}_{|W|}(T^k(x))=W,\\
&1\le T^{k+j}(x)\le V\quad(1\le j\le|W|)\}.
\end{aligned}
\tag{TRA-S36.6}
```

In particular $\operatorname{Need}=0$ gives exactly $G_1(\widehat o)$,
with no additional test.

**Bound Result.** Let $\operatorname{Child}(o_0)$ be the set of attained
second answers under a fixed first answer. The value of
$\operatorname{Need}$ is constant on that first answer. Then

```math
\begin{gathered}
|\operatorname{Child}(o_0)|\le6(\operatorname{Need}+1)\le18,\\
\#\{o_1\in\operatorname{Child}(o_0):J(o_0,o_1)\ne\varnothing\}\le2,
\qquad |J(o_0,o_1)|\le1.
\end{gathered}
\tag{TRA-S36.9}
```

**Proof.** At physical position $k$, removing the first bit leaves charge
$k+A-(1+a)=\operatorname{CritCharge}-\operatorname{Need}$. All earlier
prefixes at root one are still subcritical. The increments are one for a
zero and two for a one; their shortest completions give (TRA-S36.2).
Their length/weight pairs are distinct, proving the decoder.

On row 22, $k+A\in\{14,15\}$ and $A\le k$ imply $A\le7$ at
every root. Also $k\ge7$, so the dyadic budgets one and two are unclipped.
The first bit is physically disclosed by the first dyadic answer. Let
$t\in\{0,1\}$ be the second root's dyadic answer and let $r_{3,1}$
be its ternary answer modulo $3^{5+a}$. The refined first-root residues are

```math
\widehat r_2=a+2t,\qquad
\widehat r_3=
\left[\frac{2r_{3,1}-a}{3^a}\right]_{3^5}.
\tag{TRA-S36.7}
```

For the second formula, `TRA-S9` gives the rational-state identity
$2X_1=3^aX_0+a$, with denominator coprime to three. If $a=1$,
$r_{3,1}\equiv2\pmod3$, so the displayed division is integral.
Conversely, $a=[\widehat r_2]_2$, $t=\lfloor\widehat r_2/2\rfloor$,
the old ternary answer is $[\widehat r_3]_{3^4}$, and

```math
r_{3,1}=
\left[2^{-1}(3^a\widehat r_3+a)\right]_{3^{5+a}}.
\tag{TRA-S36.8}
```

The critical types and boundary word determine each other by (TRA-S36.2).
These inverse reconstructions prove (TRA-S36.4). They also identify the
integer congruences in the two gates. Under the first root's actual type,
the second type is equivalent to the actual boundary word being $W$.
The second prefix ends at $k+|W|$; all earlier states are already checked
by the first prefix gate. This proves (TRA-S36.6).

Relative to the first answer, refinement to $(2,5)$ adds at most two
dyadic choices and three ternary choices. The boundary word has at most
$\operatorname{Need}+1$ choices. This proves the child bound. The first
state progression has modulus $2\cdot3^4=162$, so its intersection with
$[1,312]$ has at most two integers. Each integer determines at most one
second answer by actual parity, critical type and ternary residue; only an
attained answer can survive. Each child progression has modulus
$4\cdot3^5=972>312$, so it contains at most one candidate.

**Discussion.** The only information beyond same-root $(2,5)$ refinement
is the physically disclosed boundary word and at most two new window
states. This is not an independent two-root arithmetic obstruction.
Candidate pinning is distinct from physical properness; every attained
child, including a rejected one, still needs its accumulated carrier
audited. These coarse carriers need not satisfy the decoded-component
hypotheses of `TRA-S12`.

## TRA-S36a. Marginal Absorption Of One-Bit Shared-State Transport

**Status: Proved in the row-22 query model of TRA-S36.** For every
attained joint answer $(o_0,o_1)$ and its equivalent refined first answer
$\widehat o$,

```math
J(o_0,o_1)\ne\varnothing
\iff G_1(\widehat o)\ne\varnothing\ \land\ G_1(o_1)\ne\varnothing.
\tag{TRA-S36a.1}
```

**Proof.** The forward implication follows from (TRA-S36.6). Conversely,
take $x\in G_1(\widehat o)$ and $y\in G_1(o_1)$, and let $a$ be the
physically disclosed first bit. The compatible dyadic and ternary residues
in (TRA-S36.7)–(TRA-S36.8) imply

```math
2y-3^a x-a\in4\cdot3^{5+a}\mathbb Z,\qquad
|2y-3^a x-a|\le935<972\le4\cdot3^{5+a}.
\tag{TRA-S36a.2}
```

The bound uses only $1\le x,y\le312$, $a\in\{0,1\}$. Thus the
residual is zero and $y=T_a(x)$. Refinement gives
$G_1(\widehat o)\subseteq G_1(o_0)$, so $x\in J(o_0,o_1)$.

**Discussion.** No shared-transport rejection beyond these two marginal
gates is possible in this model. Either marginal can be empty; the theorem
does not assert an implication between their separate emptiness events.

## TRA-S37. Dense Thin Covers With One Exceptional Upper Gap

**Bound Result.** **Status: Proved for unrestricted complete residue
fibers.** For a local integer $k\ge0$, put

```math
H_k^-=(101)^k1001100,\qquad H_k^+=(011)^k0100101,\qquad
N=3k+7,\quad U=2k+3.
\tag{TRA-S37.1}
```

Then

```math
\begin{gathered}
\rho(H_k^-)=189\cdot9^k-140\cdot8^k,\qquad
\rho(H_k^+)=270\cdot9^k-140\cdot8^k,\\
\rho(H_k^+)-\rho(H_k^-)=3^{U+1},\qquad
H_k^-\prec_{\mathrm{in}}H_k^+,\\
\#\operatorname{Exc}(H_k^-,H_k^+)=k+2=\frac{N-1}{3},\\
\left(\operatorname{OnePos}_{i+1}(H_k^+)
-\operatorname{OnePos}_{i}(H_k^+)\right)_{i=0}^{U-2}
=((1,2)^k,3,2).
\end{gathered}
\tag{TRA-S37.2}
```

The pair is thin. For each $\operatorname{Surp}\in\{0,1\}$,

```math
[H_k^-,H_k^+]_{\operatorname{Fib}(H_k^-)}=\{H_k^-,H_k^+\}.
\tag{TRA-S37.3}
```

For every positive integer terminal with
$2^Nx_*\equiv\rho(H_k^-)\pmod{3^U}$, both words are actual positive
integer prehistories and their entrance difference is three.

For every integer $\ell\ge0$, appending the same $0^\ell$ to both words
preserves their numerators, residue-fiber cover and excursion count; their
length becomes $N+\ell$. If both padded words occur after a common prefix
$Q$ at a fixed canonical maximum-walk root of the standing row, necessarily

```math
\ell\ge1,\qquad
\frac{2k+3}{3k+7+\ell}\le\frac un<\log_3 2,
\qquad
\ell>(\log_2 3)(2k+3)-(3k+7).
\tag{TRA-S37.4}
```

**Proof.** The base numerators are $49$ and $130$; the prefix-block
numerators are $\rho(101)=7$ and $\rho(011)=10$. Prepending either block
multiplies the old numerator by eight and adds respectively
$7\cdot3^{2k+3}$ or $10\cdot3^{2k+3}$. Induction gives (TRA-S37.2).
In each repeated block the first one shifts one place and the second stays
fixed. In the final seven bits the first two ones shift one place and the
last shifts two. Thus the pair is thin, with one excursion per repeated
block and two in the tail. The upper gaps follow directly from these
positions. The exact numerator difference gives common residue at surplus
zero or one; `TRA-S29` proves the cover in the complete fiber.
Terminal compatibility and `TRA-S12`'s backward-induction argument give
actual positive histories, whose entrance difference is $3^{U+1}/3^U=3$.

Appending zeros changes no one-position or numerator, so the same thin
cover proof applies at the new length. With no padding, $QH_k^+$ ends in
one and violates (TRA-S23a.1) at $j=n-1$, where its left side is $z>0$.
For padding length $\ell$, applying that canonical inequality at
$q=|Q|$ gives $u q\le n(u-U)$ and hence $U/(n-q)\le u/n$.
The determinant sign gives $u/n<\log_3 2$, proving (TRA-S37.4).

**Discussion.** Exactly one upper gap of three permits unbounded
prescribed-endpoint interpolation arity, despite all other gaps being at
most two. This does not refute a small upward escape outside that interval.
Padding changes the complete upper cone and compatible terminal states;
its necessary density condition is not a critical-window realization theorem.

## TRA-S37a. Matched Translation Under Block Iteration

**Status: Proved for binary words and their affine branch maps.** Let
$W^-,W^+$ have common length $\ell$ and weight $b$, and let
$K^-,K^+$ have common length $h$ and weight $c$. Suppose a local rational
$\operatorname{Shift}>0$ satisfies

```math
\rho(W^+)-\rho(W^-)=(3^b-2^\ell)\operatorname{Shift},\qquad
\rho(K^+)-\rho(K^-)=3^c\operatorname{Shift}.
\tag{TRA-S37a.1}
```

For every integer $k\ge0$,

```math
\begin{gathered}
\rho((W^+)^kK^+)-\rho((W^-)^kK^-)
=3^{kb+c}\operatorname{Shift},\\
T_{(W^+)^kK^+}(x-\operatorname{Shift})
=T_{(W^-)^kK^-}(x),\\
W^-\prec_{\mathrm{in}}W^+
\Longrightarrow 2^\ell-3^b<0.
\end{gathered}
\tag{TRA-S37a.2}
```

For `TRA-S37`, the parameters are $\ell=3$, $b=2$, $h=7$, $c=3$,
$\operatorname{Shift}=3$. Its repeating blocks are exactly two cuts of
a negative integer cycle:

```math
T_{101}(x)=\frac{9x+7}{8},\qquad
T_{011}(x)=\frac{9x+10}{8},\qquad
-7\longmapsto-10\longmapsto-5\longmapsto-7.
\tag{TRA-S37a.3}
```

**Proof.** At each induction step, concatenation multiplies the previous
numerator difference by $2^\ell$ and adds
$3^{kb+c}(3^b-2^\ell)\operatorname{Shift}$, proving the first identity.
The common composition gives the affine identity. Strict one-position
order makes the numerator difference positive, so the positive shift forces
$3^b>2^\ell$. The displayed block maps and cycle follow from their
numerators $7,10$ and the parity rule extended to negative integers.

**Discussion.** The affine identities do not assert actual parity for
arbitrary inputs. Negative determinant at the repeating block scale is
compatible with a positive determinant after other blocks or padding.

## TRA-S38. Exact Numerator-Progression Fiber Sieve

**Bound Result.** **Status: Proved for unrestricted binary words and
any retained word prior.** Let $N\ge0$, $0\le U\le N$ and
$\operatorname{Surp}\ge0$ be integers, and let $c\in\mathbb Z$.
Define local operators

```math
\begin{aligned}
\operatorname{NumCand}(N,U,\operatorname{Surp};c)
&:=[3^U-2^U,\ 2^{N-U}(3^U-2^U)]
\cap(c+3^{U+\operatorname{Surp}}\mathbb Z),\\
\operatorname{NumDec}_{N,U}(\rho_*)
&:=\operatorname{Word}_N\left([-3^{-U}\rho_*]_{2^N}\right).
\end{aligned}
\tag{TRA-S38.1}
```

For this decoder only, extend the actual map by $T(0)=0$ and allow its
nonnegative integer parity words. For any fixed prior
$\Omega_H\subseteq\{0,1\}^N$, its exact numerator fiber is

```math
\begin{aligned}
\{H\in\Omega_H:|H|_1=U,\ \rho(H)\equiv c
\pmod{3^{U+\operatorname{Surp}}}\}
=\{\operatorname{NumDec}_{N,U}(\rho_*):\ &
\rho_*\in\operatorname{NumCand}(N,U,\operatorname{Surp};c),\\
&|\operatorname{NumDec}_{N,U}(\rho_*)|_1=U,\\
&\rho(\operatorname{NumDec}_{N,U}(\rho_*))=\rho_*,\\
&\operatorname{NumDec}_{N,U}(\rho_*)\in\Omega_H\}.
\end{aligned}
\tag{TRA-S38.2}
```

The candidate budget is

```math
|\operatorname{NumCand}(N,U,\operatorname{Surp};c)|
\le\left\lceil\frac{2^{N-U}}{3^{\operatorname{Surp}}}\right\rceil.
\tag{TRA-S38.3}
```

For the unpadded family of `TRA-S37`, this becomes
$\lceil2^{k+4}/3^{\operatorname{Surp}}\rceil$.

**Proof.** Every length-$N$, weight-$U$ word has its numerator in the
displayed interval. Its least dyadic cylinder residue is
$[-3^{-U}\rho(H)]_{2^N}$; parity-cylinder uniqueness recovers exactly
$H$ from that residue, including the zero input for the all-zero word.
Thus every fiber word occurs on the right. Conversely, the explicit weight,
exact numerator and prior tests imply all left-side conditions. The
progression's interval diameter is
$(2^{N-U}-1)(3^U-2^U)<2^{N-U}3^U$. Points are spaced by
$3^{U+\operatorname{Surp}}$, so the closed interval contains at most the
ceiling in (TRA-S38.3), including the zero-weight and empty-word cases.

**Discussion.** The exact numerator check is essential: the dyadic code
alone fixes only a residue. Decoder state zero is not a positive cycle
candidate. This counts tested numerators, not the cost of an arbitrary
prior test, and is not a generic polynomial-time or zero-exclusion theorem.

## TRA-S39. Canonical Critical Covers With Empty Component States

**Bound Result.** **Status: Proved for the specified canonical physical
prior and two-root transcript.** For each local integer $k\ge3$, take
$H_k^\pm$ from `TRA-S37` and put

```math
\begin{gathered}
\widehat H_k^\pm=H_k^\pm0^{2k-4},\qquad
Q=1^{2k+1}0^4 1,\qquad w^\pm=Q\widehat H_k^\pm,\\
(n,u,z)=(7k+9,4k+5,3k+4),\qquad
(q,B_Q)=(2k+6,2k+2),\\
(N,U)=(5k+3,2k+3),\qquad
A=2k+1,\qquad k_0=2k+5,\\
\Omega_{\mathrm{can}}
=\{w\in\mathcal W_{n,u}:n|w_{[0,j)}|_1-u j\ge0
\text{ for }0\le j\le n\}.
\end{gathered}
\tag{TRA-S39.1}
```

Both words belong to $\Omega_{\mathrm{can}}$. They have the same full
critical observations at physical roots zero and one, both of type
$(k_0,A)$. Their transcript $\tau$ decodes exactly the component $Q$,
has surplus $B_Q-A=1$, and satisfies

```math
\begin{gathered}
\gcd(n,u)=1,\qquad 2^{n-1}<D<2^n,\qquad
\operatorname{Proper}(\mathcal C_\tau),\\
\mathcal H_\tau:=\{H:QH\in\mathcal C_\tau\},\qquad
[\widehat H_k^-,\widehat H_k^+]_{\mathcal H_\tau}
=\{\widehat H_k^-,\widehat H_k^+\},\\
\#\operatorname{Exc}(\widehat H_k^-,\widehat H_k^+)=k+2,\qquad
\operatorname{CompState}_\tau(Q)=\varnothing.
\end{gathered}
\tag{TRA-S39.2}
```

**Proof.** The identity $4n-7u=1$ gives coprimality, while
$3^u=243\cdot81^k<256\cdot128^k=2^{n-1}$ gives the determinant bounds.
Thus the first critical integer charge is $u+1$. The two critical prefixes
are respectively $1^A0^4$ and $1^{A-1}0^4 1$; each first reaches this
charge at length $k_0$, and their union is $Q$.

For canonicality, write
$\operatorname{Height}(j)=n|w^+_{[0,j)}|_1-u j$. Its height after
$1^A0^4$ is $6k^2-5k-16>0$, and after $Q$ it is
$6k^2-2k-12$. Each subsequent $011$ increases height by $2k+3$, with
within-block loss at most $u$; the initial margin is
$6k^2-6k-17>0$. Before $0100101$ the height is $8k^2+k-12$;
that tail's maximum loss is $10k+12$, leaving $8k^2-9k-24>0$.
Its final height is $(2k-4)u$, and the appended zeros decrease this
exactly to zero. All proper prefix heights are positive. The minus word
has every one no later than the plus word, so its heights are no smaller.
This proves both canonical memberships.

The root-zero suffix is $1\widehat H_k^\pm$, and the root-one suffix
is $\widehat H_k^\pm1$. Their numerator differences are respectively
$2\cdot3^{U+1}$ and $3\cdot3^{U+1}$. Their common suffix weight is
$U+1=u-A$, so the ternary observations agree; their decoded binary
prefixes already agree. Conversely, after fixing $Q$, these observations
impose precisely the hidden numerator residue modulo $3^{U+1}$.
`TRA-S29` and `TRA-S37` therefore preserve the cover after restriction
to the canonical prior.

For the two canonical words, the imported EIS-R6 identities give

```math
\rho(w^+)-\rho(w^-)=2^q3^{U+1},\qquad
\mathcal E(w^+)-\mathcal E(w^-)
\equiv-\kappa_D2^{q-2}3^{U+1}\pmod D.
\tag{TRA-S39.3}
```

The right side is a unit modulo $D$, so the canonical phases and
necklaces are distinct. Hence the carrier is proper.

Every positive integer compatible with the initial $1^A$ satisfies
$x\equiv-1\pmod{2^A}$ and therefore

```math
T^A(x)=\frac{3^A(x+1)}{2^A}-1\ge3^A-1,
\qquad
V=\left\lfloor\frac{2^z(3^u-2^u)}D\right\rfloor
<2(3/2)^{4k+5}<3^{2k+1}-1.
\tag{TRA-S39.4}
```

The last inequality holds at $k=3$, since
$2(3/2)^{17}<2^{11}<3^7-1$, and persists: its left side grows by
$81/16<9$, while its right side grows by a factor greater than nine.
Thus the observed prefix violates its universal upper window. Definition
(TRA-S11.1) gives the empty component state set.

**Discussion.** These are proper canonical critical observation carriers,
but none has a surviving necessary integer component state. Their covers
do not establish a large minimum escape outside the endpoint interval,
nor do they realize the pinned-terminal hard-carrier regime of `TRA-S12`.

## TRA-S40. Five-Bit Defect Reduction Of The Dense Fibers

**Status: Proved; finite-tail reduction only.** In this
result extend the actual parity map to $\mathbb Z$, and let
$\operatorname{Word}_m(x)$ denote its first $m$ parity bits. For the
unpadded parameters $(N,U)=(3k+7,2k+3)$, $k\ge0$, put

```math
\mathcal F_{k,\operatorname{Surp}}
:=\{H\in\{0,1\}^N:|H|_1=U,\
\rho(H)\equiv\rho(H_k^-)\pmod{3^{U+\operatorname{Surp}}}\},
\qquad \operatorname{Surp}\in\mathbb Z_{\ge0}.
\tag{TRA-S40.1}
```

Every $H\in\mathcal F_{k,\operatorname{Surp}}$ determines a positive
integer $\ell\equiv7\pmod{3^{\operatorname{Surp}}}$ such that

```math
\rho(H)=\ell3^U-140\cdot8^k,\qquad
T_H(-\ell)=-\frac{35}{32}.
\tag{TRA-S40.2}
```

Its first $3k+2$ prescribed bits are the actual negative-integer parity
trajectory from $-\ell$; the next prescribed bit is the first parity
mismatch. Define the finite tail data

```math
\operatorname{NegState}(W):=-\frac{35+\rho(W)}{3^{|W|_1}},\qquad
\mathcal T:=\{W\in\{0,1\}^5:
\operatorname{NegState}(W)\in\mathbb Z\}.
\tag{TRA-S40.3}
```

Then the entire fiber is exactly

```math
\begin{aligned}
\mathcal F_{k,\operatorname{Surp}}=\{PW:\quad&
\ell\in\mathbb Z_{>0},\quad
\ell\equiv7\pmod{3^{\operatorname{Surp}}},\\
&P=\operatorname{Word}_{3k+2}(-\ell),\quad W\in\mathcal T,\\
&|P|_1+|W|_1=2k+3,\quad
T^{3k+2}(-\ell)=\operatorname{NegState}(W)\}.
\end{aligned}
\tag{TRA-S40.4}
```

An additional explicit member at surplus zero, for $k\ge1$, is

```math
\begin{gathered}
K_k=11100(101)^{k-1}00101,\qquad
\rho(K_k)=9\cdot3^{2k+3}-140\cdot8^k,\\
K_k\in\mathcal F_{k,0}\setminus\mathcal F_{k,1},\qquad
K_k\not\preceq_{\mathrm{in}}H_k^-,\quad
H_k^-\not\preceq_{\mathrm{in}}K_k.
\end{gathered}
\tag{TRA-S40.5}
```

**Proof.** Formula (TRA-S37.2) is
$\rho(H_k^-)=7\cdot3^U-140\cdot8^k$. The congruence defines the
integer $\ell$; positive numerator forces $\ell>0$. The affine branch
formula gives (TRA-S40.2).

Starting from an integer, the first parity-mismatched branch produces a
rational with reduced denominator two. Every subsequent branch doubles
that denominator: its numerator remains odd. Thus a length-$N$ branch
word ending with reduced denominator $2^d$ first mismatches at position
$N-d$. Here $d=5$, proving the exact prefix length and mismatch claim.
Writing the last five bits as $W$ gives
$3^{|W|_1}T^{3k+2}(-\ell)+\rho(W)=-35$, which proves one inclusion
in (TRA-S40.4). Conversely, the displayed actual prefix and tail equation
give $T_{PW}(-\ell)=-35/32$; the weight and residue conditions then
recover (TRA-S40.2) and the required fiber membership.

For (TRA-S40.5), the actual prefix $11100$ sends $-9$ to $-7$,
$101$ fixes $-7$, and the affine tail $00101$ sends $-7$ to
$-35/32$. This proves the numerator formula. Its difference from the
minus numerator is $2\cdot3^U$, giving the two surplus assertions.
The second one of $K_k$ occurs earlier than in $H_k^-$, whereas its
last one occurs later, proving incomparability.

**Discussion.** This replaces a length-growing word-fiber question by
actual negative integer prehistories of a fixed finite tail set, with an
exact length, odd-count and entrance congruence. This reduction alone does
not prove that
only the displayed negative-cycle phases reach that set under these
constraints, or that the two or three displayed words exhaust the fiber.

## TRA-S41. Exact Dense Fibers And Unbounded Minimum Upward Escape

**Bound Result.** **Status: Proved for the unpadded unrestricted residue
fibers of TRA-S40.** For every local integer $k\ge1$,

```math
\mathcal F_{k,0}=\{H_k^-,K_k,H_k^+\},\qquad
\mathcal F_{k,1}=\{H_k^-,H_k^+\}.
\tag{TRA-S41.1}
```

At $k=0$,

```math
\mathcal F_{0,0}
=\{1001100,0011100,0100101,0001101\},\qquad
\mathcal F_{0,1}=\{1001100,0100101\}.
\tag{TRA-S41.2}
```

For every $k\ge0$ and $\operatorname{Surp}\ge2$,

```math
\mathcal F_{k,\operatorname{Surp}}=\{H_k^-\}.
\tag{TRA-S41.9}
```

Consequently, for $\operatorname{Surp}=0$, $k\ge1$, or
$\operatorname{Surp}=1$, $k\ge0$,

```math
\begin{gathered}
\{H\in\mathcal F_{k,\operatorname{Surp}}:
H_k^-\prec_{\mathrm{in}}H\}=\{H_k^+\},\\
\min_{\substack{H\in\mathcal F_{k,\operatorname{Surp}}\\
H_k^-\prec_{\mathrm{in}}H}}
\#\operatorname{Exc}(H_k^-,H)=k+2=\frac{N-1}{3}.
\end{gathered}
\tag{TRA-S41.3}
```

Thus no fixed bound on the number of balanced excursions suffices for
an upward escape from every nonmaximal word in these complete fibers.
The same claim holds for their actual positive integer prehistories at
any common compatible positive terminal, without a state-window filter.

**Proof.** Use the positive amplitude map for negative integer dynamics,
$\operatorname{Amp}(v)=v/2$ for even $v$ and
$\operatorname{Amp}(v)=(3v-1)/2$ for odd $v$. The finite tail condition
of `TRA-S40` gives exactly

```math
\begin{array}{c|c}
b=|W|_1&(W,-\operatorname{NegState}(W))\\ \hline
0&(00000,35)\\
1&(10000,12),(00100,13),(00001,17)\\
2&(01100,5),(10001,6),(00101,7)\\
3&(11100,2),(01101,3)\\
4,5&\varnothing
\end{array}
\tag{TRA-S41.4}
```

To check this table, for $b>0$ the congruence
$\rho(W)\equiv-35\pmod3$ forces the last one-position to be even.
Substitution of the remaining positions into
$3^b\mid35+\rho(W)$ gives the displayed cases.

If a trajectory of length $m$ has $a$ odd steps, terminal amplitude
$v'$ and initial amplitude $v$, and every odd pre-step amplitude is
at least seven, then

```math
\frac{v'}v\ge(10/7)^a2^{-(m-a)}
=(50/49)^{a/2}2^{-(2m-3a)/2}.
\tag{TRA-S41.5}
```

For the prefix in (TRA-S40.4),
$m=3k+2$, $a=2k+3-b$, and $2m-3a=3b-5$.
The amplitudes $35,12,13,17,6$ cannot be reached after visiting an odd
amplitude $1,3$ or $5$, since

```math
1\longmapsto1,\qquad
3\longmapsto4\longmapsto2\longmapsto1,\qquad
5\longmapsto7\longmapsto10\longmapsto5.
\tag{TRA-S41.6}
```

Hence (TRA-S41.5) applies. For $b=0$ it bounds the initial amplitude
$\ell$ by six; for $b=1$ it bounds $\ell$ by eight; for $b=2$ and
terminal six it also bounds $\ell$ by eight. None of the starts one
through eight reaches its indicated target at time $m\ge2$.

For $b=3$ and terminal three, (TRA-S41.5) gives
$\ell\le12(49/50)^k$. If $k\ge1$, only starts at most eleven need
consideration; among them only three and six reach three, at times zero
and one. They cannot do so at $m\ge5$. For terminal two without an
earlier three, the same bound gives $\ell\le8(49/50)^k<8$;
the eligible small starts reach two only at times zero or one. If three
is visited, remove the final $3\to4\to2$. The preceding path has
length $3k$, odd count $2k-1$, and terminal three. For $k\ge1$,
(TRA-S41.5) gives $\ell\le(60/7)(49/50)^k<9$, again impossible
at length $3k\ge3$. These finite start assertions follow from
(TRA-S41.6) together with

```math
6\to3,\qquad8\to4,\qquad
9\to13\to19\to28\to14\to7,\qquad
11\to16\to8.
\tag{TRA-S41.7}
```

Only $b=2$ and terminal five or seven remain. Put
$\mathcal A=\{5,7,10\}$. An initial amplitude in this cycle reaches
five or seven after $3k+2$ steps precisely when it is seven or ten,
respectively. These give $H_k^-$ and $H_k^+$.

An initial amplitude outside $\mathcal A$ first enters it through
$14\to7$ or $20\to10$. Let $v_0\in\{7,10\}$ be that entry
amplitude, let the pre-entry segment include the entering edge, and let
$d$ be its length times two minus its odd count times three. The whole
prefix has this defect equal to one. Cycle segments have zero defect
per complete revolution, so their possible remainders give

```math
\begin{array}{c|c|c|c}
\text{terminal}&v_0&d&\text{bound on }\ell\\ \hline
5&7&0&\ell\le7\\
5&10&-1&\ell\le7\\
7&7&1&\ell\le9\\
7&10&0&\ell\le10
\end{array}
\tag{TRA-S41.8}
```

The last column follows from (TRA-S41.5) on the pre-entry segment,
whose odd amplitudes are all at least seven. Among these bounded starts
outside $\mathcal A$, only nine enters it, by (TRA-S41.7). Its entry
prefix is $11100$, of length five and odd count three. It must then make
$k-1$ complete $101$ revolutions and end at seven, followed by the
unique tail $00101$. This is $K_k$, requiring $k\ge1$.

At $k=0$, the $b=3$ cases additionally allow the even-only prefixes
$8\to4\to2$ and $12\to6\to3$, producing $0011100$ and
$0001101$. All earlier exclusions still apply. This proves the
surplus-zero classifications. Surplus one retains only
$\ell\equiv7\pmod3$; among the obtained amplitudes, precisely seven
and ten qualify. At surplus at least two, the nested fiber requires
$\ell\equiv7\pmod9$; among all obtained amplitudes only seven
qualifies, proving (TRA-S41.9). Finally, `TRA-S40` makes $K_k$ incomparable with
$H_k^-$, and `TRA-S37` gives the endpoint excursion count. This proves
(TRA-S41.3). Compatible positive terminals preserve the entire fiber as
actual positive integer prehistories by `TRA-S12`'s backward argument.

**Discussion.** The unbounded escape obstruction concerns complete
arithmetic fibers, not an isolated interpolation interval. It does not
apply automatically after padding, changing the prior, imposing the
universal state window, or demanding a surviving canonical critical
component state. Unbounded move arity is not description or computational
complexity: the fibers here have a fixed number of explicit word templates.
The theorem excludes uniformly bounded-excursion escape, not analytic
classification or efficient computation generally.

## TRA-S42. Six-Zero Padding Restores A One-Excursion Escape

**Bound Result.** **Status: Proved for the specified complete padded
fibers; canonical specialization stated separately.** For local integers
$k\ge2$, $\ell\ge6$, put

```math
\begin{gathered}
\widehat H_{k,\ell}^-=H_k^-0^\ell,\qquad
W=1001101010101,\qquad
B_{k,\ell}=0^6(101)^{k-2}W0^{\ell-6},\\
N=3k+7+\ell,\qquad U=2k+3,\qquad
\widehat{\mathcal F}_{k,\ell,\operatorname{Surp}}
=\{H\in\{0,1\}^N:|H|_1=U,\
\rho(H)\equiv\rho(H_k^-)\pmod{3^{U+\operatorname{Surp}}}\}.
\end{gathered}
\tag{TRA-S42.1}
```

Then

```math
\begin{gathered}
\rho(W)=15169=7\cdot3^7-140,\qquad
\rho(B_{k,\ell})=448\cdot3^U-140\cdot8^k,\\
\rho(B_{k,\ell})-\rho(\widehat H_{k,\ell}^-)
=49\cdot3^{U+2},\qquad
\widehat H_{k,\ell}^-\prec_{\mathrm{in}}B_{k,\ell},\\
\#\operatorname{Exc}(\widehat H_{k,\ell}^-,B_{k,\ell})=1,\\
\min_{\substack{H\in\widehat{\mathcal F}_{k,\ell,\operatorname{Surp}}\\
\widehat H_{k,\ell}^-\prec_{\mathrm{in}}H}}
\#\operatorname{Exc}(\widehat H_{k,\ell}^-,H)=1
\qquad(\operatorname{Surp}\in\{0,1,2\}).
\end{gathered}
\tag{TRA-S42.2}
```

In the canonical family and transcript of `TRA-S39`, take
$\ell=2k-4$. For every $k\ge6$,

```math
QB_{k,2k-4}\in\mathcal C_\tau,\qquad
\min_{\substack{H\in\mathcal H_\tau\\
\widehat H_k^-\prec_{\mathrm{in}}H}}
\#\operatorname{Exc}(\widehat H_k^-,H)=1.
\tag{TRA-S42.3}
```

The bypass and the lower endpoint have distinct canonical phases; the
common component state set remains empty as in (TRA-S39.2).

**Proof.** The branch $101$ fixes $-7$. Consequently the numerator of
$(101)^{k-2}W$ is $7\cdot3^U-140\cdot8^{k-2}$. Its six leading
zeros multiply this by $64$, and trailing zeros do not change it.
This proves the numerator identities and membership at all three stated
surpluses. Every one-position of $B_{k,\ell}$ lies at least six places
after the corresponding position in $\widehat H_{k,\ell}^-$. Consecutive
lower one-position gaps are at most three. Thus, at every upper one except
the last, the lower word has already placed a further one: the cumulative
one-count deficit stays positive from the first lower one until the last
upper one. There is exactly one balanced excursion. Its existence and
nontriviality prove the minimum in (TRA-S42.2).

For the canonical specialization, use the height from `TRA-S39`. After
$Q0^6$ it is $6k^2-26k-42$. Each $101$ has net height gain $2k+3$
and maximum within-block loss $k+1$, so all repeated blocks have height
at least $6k^2-27k-43>0$ for $k\ge6$. Before $W$ the height is
$8k^2-27k-48$; its largest loss is $6k+6$, leaving
$8k^2-33k-54>0$. Its final height is $(2k-10)u$, and the remaining
zeros decrease this exactly to zero. Hence $QB_{k,2k-4}$ is canonical.
The hidden numerator congruence modulo $3^{U+1}$ retains precisely the
same two physical observations, proving (TRA-S42.3).

Finally, $D\equiv2^k(1-5\cdot2^k)\not\equiv0\pmod7$ because
$2^k\pmod7\in\{1,2,4\}$. Thus EIS-R6 gives

```math
\mathcal E(QB_{k,2k-4})-\mathcal E(Q\widehat H_k^-)
\equiv-\kappa_D2^{q-2}\,49\,3^{U+2}\pmod D,
\tag{TRA-S42.4}
```

a unit modulo $D$. The component word is unchanged, so its state-window
rejection in `TRA-S39` is unchanged too.

**Discussion.** Six common trailing zeros suffice to collapse the
unbounded unpadded minimum escape to one, independently of $k$, and to
restore a nontrivial surplus-two fiber. Six is not asserted to be minimal.
At $k=5$ the particular canonical specialization fails: its height after
$Q0^6$ is $-22$; this does not exclude a different canonical bypass.

## TRA-S43. Positive Cost Of A Negative-Cycle Shadow

**Bound Result.** **Status: Proved for actual integer parity histories;
no row or carrier hypothesis is required.** Extend $T$ to $\mathbb Z$
by the same parity rule. Let a binary word $W$ of length
$m\in\mathbb Z_{>0}$ and weight $b$ be the actual parity word of a
negative integer periodic point $-a$, where $a\in\mathbb Z_{>0}$ and
$T_W(-a)=-a$. If a positive integer $v$ follows $W^k$,
$k\in\mathbb Z_{>0}$, then

```math
v=2^{mk}j-a,\qquad T^{mk}(v)=3^{bk}j-a,
\qquad j\in\mathbb Z_{>0}.
\tag{TRA-S43.1}
```

For any real ceiling $V\ge1$,

```math
\bigl(1\le T^i(v)\le V\quad(0\le i\le mk)\bigr)
\Longrightarrow V\ge\max(2^{mk},3^{bk})-a.
\tag{TRA-S43.4}
```

For the dense lower word $H_k^-=(101)^k1001100$, $k\ge1$,
with $\ell\ge0$ appended zeros, a sharper necessary condition is

```math
v=2^{3k+2}j-7,\qquad
T^{3k+1}(v)=6\cdot9^k j-10,\qquad
\max_{0\le i\le3k+7+\ell}T^i(v)=6\cdot9^k j-10,\qquad
V\ge6\cdot9^k-10>4\cdot9^k.
\tag{TRA-S43.2}
```

For padding $\ell\ge0$, the compatible positive terminals are parametrized
exactly by

```math
x=\frac{3^{2k+3}j-35}{2^{\ell+5}},\qquad
j\equiv35\,3^{-(2k+3)}\pmod{2^{\ell+5}},\qquad j\ge1.
\tag{TRA-S43.3}
```

**Proof.** Parity-cylinder uniqueness, valid for negative as well as
positive integer inputs, gives $v\equiv-a\pmod{2^{mk}}$.
The fixed-point branch formula gives (TRA-S43.1); positivity of $v+a$
forces $j>0$. The prefix $(101)^k10$ is the actual negative parity word
from $-7$, so its cylinder gives the first identity of (TRA-S43.2).
Iterating $T_{101}(v)=(9v+7)/8$ and taking the next odd step gives
the second identity. The maximum in the $i$th repeated block is
$6\cdot9^i8^{k-i}j-10$, increasing with $i$. Starting the final
$1001100$ from $4\cdot9^k j-7$ gives no state larger than its first
odd-step exit $6\cdot9^k j-10$; subsequent zero padding decreases states.
This proves the maximum over the entire padded hidden word.
For $k\ge1$, $2\cdot9^k>10$, proving its last
inequality. Substitute the numerator formula from `TRA-S37` into the
hidden affine terminal equation to obtain (TRA-S43.3). Conversely, its
positive integer terminal and the exact numerator divisibility give the
entire actual positive prehistory by the backward argument of `TRA-S12`.

## TRA-S44. Finite Critical-Window Domain For The Dense Lower Family

**Bound Result.** **Status: Proved, using the imported CC-R11 denominator
bound.** Retain the standing positive coprime row, with
$V=\lfloor2^z(3^u-2^u)/D\rfloor$ and $d_2=n-\log_2D$.
Suppose a decoded
component $Q$ contains its earliest first-critical prefix of length $k_0$
and weight $A$. Write $B_Q=|Q|_1$, and suppose its hidden word is
$H_k^-0^\ell$, with

```math
k\ge1,\quad \ell\ge0,\quad U=u-B_Q=2k+3,\quad
\operatorname{Surp}=B_Q-A\in\{0,1\}.
\tag{TRA-S44.0}
```

If this hidden word has an actual positive integer prehistory whose every
state is at most the row-universal $V$, then

```math
n\le4095,\qquad k\le376.
\tag{TRA-S44.1}
```

Neither canonicality, properness, an integer state on $Q$, nor closure is
required for this necessary bound. Thus it applies to any narrower such
prior, including prime determinants.

**Proof.** The first-critical overshoot and $k_0\ge A$ give, by the
geometric argument of `TRA-S34` (which needs no singleton state here),

```math
u<4k+2\operatorname{Surp}+d_2+8,\qquad
n<8k+4\operatorname{Surp}+2d_2+16.
\tag{TRA-S44.2}
```

The universal window satisfies $V<2^{d_2}(3/2)^u$. The exact integer
inequalities $9^6>2^{19}$ and $(3/2)^5<2^3$, together with
(TRA-S43.2), therefore imply

```math
\frac{19k}{6}+2<\log_2V<d_2+\frac{3u}{5},\qquad
23k<48d_2+36\operatorname{Surp}+84.
\tag{TRA-S44.3}
```

Import `CC-R11`, $d_2<\log_2(1000)+13.3\log_2n
<10+14\log_2n$. Since $\operatorname{Surp}\le1$,

```math
k<\frac{600+672\log_2n}{23},\qquad
n<\frac{5720+6020\log_2n}{23}.
\tag{TRA-S44.4}
```

At $n=4096$, the second right side is $77960/23<4096$.
The function $n-(5720+6020\log_2n)/23$ is strictly increasing for
$n\ge4096$ (use $\log2>1/2$ in its derivative). Hence $n<4096$.
Then $k<(600+672\cdot12)/23=8664/23<377$, proving the assertion.

**Discussion.** This is a finite search reduction for one explicit family
and surpluses zero or one, not a general bound on window-conditioned
escape arity. No factorization or prime-distribution assumption is used.

## TRA-S45. Negative-Shadow Mass Requires Additional Odd Mass

**Bound Result.** **Status: Proved, with the finite-scale consequence
using CC-R11.** Retain the standing positive coprime row and
$V=\lfloor2^z(3^u-2^u)/D\rfloor$. In a first-critical component context let
$U=u-B_Q$, $\operatorname{Surp}=B_Q-A\ge0$. Suppose an actual hidden
prehistory stays in $[1,V]$ and its hidden word contains $W^k$, where
$W$ is a fixed negative integer period as in `TRA-S43`, with weight
$b\ge1$ and fixed point $-a$. Define local quantities

```math
\operatorname{ShOdd}=bk,\qquad
\operatorname{RestOdd}=U-bk\ge0,\qquad
\lambda_3=\log_2 3.
```

If $3^{\operatorname{ShOdd}}\ge2a$, then

```math
(2-\lambda_3)\operatorname{ShOdd}
<\lambda_3d_2
+2(\lambda_3-1)(\operatorname{RestOdd}+\operatorname{Surp}+1)+1.
\tag{TRA-S45.1}
```

Thus any macroscopic negative-period shadow requires additional odd mass
or surplus proportional to its own odd mass, up to logarithmic row terms:

```math
\operatorname{RestOdd}+\operatorname{Surp}
>\frac{(2-\lambda_3)\operatorname{ShOdd}
-\lambda_3d_2-1}{2(\lambda_3-1)}-1,
\qquad d_2<10+14\log_2n.
\tag{TRA-S45.2}
```

More precisely, fix a constant $C\ge0$ and suppose
$\operatorname{RestOdd}+\operatorname{Surp}\le C$. Put locally
$c(n)=10+14\log_2n$. Then

```math
n<4C+4+2c(n)+4\max\left\{
\log_3(2a),\
\frac{\lambda_3c(n)+2(\lambda_3-1)(C+1)+1}{2-\lambda_3}
\right\}.
\tag{TRA-S45.3}
```

For fixed $a,C$, this gives an effective finite upper bound on $n$,
even with arbitrary numbers of zeros outside the repeated block.

**Proof.** Apply (TRA-S43.1) at the beginning of the repeated block,
not necessarily at the hidden entrance. Its terminal is at least
$3^{\operatorname{ShOdd}}-a\ge3^{\operatorname{ShOdd}}/2$.
First-critical geometry gives
$u<2(U+\operatorname{Surp})+d_2+2$, while
$V<2^{d_2}(3/2)^u$. Comparing their logarithms gives (TRA-S45.1)
and its rearrangement (TRA-S45.2).

If $3^{\operatorname{ShOdd}}<2a$, then
$\operatorname{ShOdd}<\log_3(2a)$; otherwise (TRA-S45.1) bounds it
by the second term in the maximum. Combine either bound with
$n<4(U+\operatorname{Surp})+2d_2+4$ and `CC-R11` to obtain
(TRA-S45.3). Its right side grows only logarithmically, proving the
effective finite-scale assertion.

**Discussion.** This excludes a fixed negative-period construction with
bounded additional odd mass and bounded surplus from unbounded-row
window survival. It does not exclude distributed or nonperiodic sources
of large escape arity, growing additional odd mass, or growing surplus;
it is not a general computational lower bound or a zero-fiber theorem.

## TRA-S46. Dense Lower Histories Do Not Survive The Critical Window

**Status: Proved with an analytic finite reduction and an exact finite
certificate.** Retain the standing positive coprime row and let

```math
H=H_k^-0^\ell,\quad k\ge1,\quad\ell\ge0,\quad
N=3k+7+\ell<n,\quad U=2k+3,\quad q=n-N.
```

Use $V=\lfloor2^z(3^u-2^u)/D\rfloor$.

There are no positive integers $v,x$ and binary word $Q$ satisfying all of

```math
\begin{gathered}
T_H(v)=x\quad\text{with the actual parity word }H,\qquad
Q=\operatorname{Word}_q(x),\quad |Q|_1=u-U,\\
Q\text{ contains its earliest first-critical prefix }(k_0,A),\qquad
|Q|_1-A\in\{0,1\},\\
1\le T^i(v)\le V\ (0\le i\le N),\qquad
1\le T^i(x)\le V\ (0\le i\le q).
\end{gathered}
\tag{TRA-S46.1}
```

In particular, this entire lower-history family, with arbitrary common
trailing-zero padding, is absent from the window-surviving proper canonical
critical domain at surplus zero or one. No zero-fiber hypothesis is used.

**Derivation.** A putative history satisfies `TRA-S44`, so
$n\le4095$, $k\le376$; $N<n$ also gives $n\ge11$.
Put $L=n+u-\lfloor\log_2D\rfloor$ and
$s=|Q|_1-A\in\{0,1\}$. Necessarily

```math
A=u-(2k+3)-s\ge1,\qquad
k_0\in\{L-A,L+1-A\},\qquad
k_0\ge A,\qquad q\ge k_0+s.
\tag{TRA-S46.2}
```

The inequality $A\ge1$ follows because an all-zero critical prefix would
need more than $u$ zeros, whereas the whole row has $z<u$.
Equations (TRA-S43.2)–(TRA-S43.3) give every possible hidden history by
the finite progression

```math
1\le j\le\left\lfloor\frac{V+10}{6\cdot9^k}\right\rfloor,
\qquad j\equiv35\,3^{-(2k+3)}\pmod{2^{\ell+5}}.
\tag{TRA-S46.3}
```

For each such $j$, $Q$ is forced by actual iteration from its terminal
$x$; hence no component word can be omitted by using this progression.
The finite obligation **TW-DENSE-WINDOW** is that no tuple in
(TRA-S46.2)–(TRA-S46.3), on the full reduced row domain, gives both the
required component weight/critical type and its upper window. Its exact
certificate therefore proves (TRA-S46.1). No observed-union, canonicality,
properness or extra ternary-residue filter is needed for the exclusion.

**Compute Support.** TW-DENSE-WINDOW is exhausted on every positive
coprime row $5\le n\le4095$, all $1\le k\le376$, $s=0,1$, and
every permitted padding and terminal. Independent coverage by critical
weight and replay by terminal progressions agrees with the shadow-parameter
enumeration. The certificate has 85 row/rank/surplus cases, 595 padding
contexts and 105 hidden-window histories; every forced component fails
weight, first-critical type or its window. Exact domain and counts are in
[the finite report](../../../../../../working_data/tractable-row-atlas/compute-returns/TRA-finite-01.md#dense-window-exhaustion).
The [row certificate](../../../../../../working_data/tractable-row-atlas/TRA-window-01-rows.csv),
[padding certificate](../../../../../../working_data/tractable-row-atlas/TRA-window-01-contexts.csv),
[trajectory certificates](../../../../../../working_data/tractable-row-atlas/TRA-window-01-tests.jsonl)
and [independent verification](../../../../../../working_data/tractable-row-atlas/TRA-wcheck-01-events.jsonl)
are pinned in the [operational manifest](../../../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md).

**Discussion.** This discharges a named finite obligation in a uniform
family-exclusion argument, rather than inferring exclusion from sampled
absence. It does not bound escape arity for other hidden histories,
surplus at least two, or other negative-period constructions.

## Odd-Suffix Context

`TRA-S47`–`TRA-S50` concern unrestricted binary words; no standing row,
canonical prior or observed-component realization is assumed. Let
$H_{\mathrm{head}}$ have length $N_0\ge0$ and weight $U_0$, and let
$W=H_{\mathrm{head}}1^m0^\ell$, $m\ge1$, $\ell\ge0$. Here $N_0,U_0$
are explicitly head-local quantities, not the first-critical residual counts.
For a declared integer $\operatorname{Surp}\ge0$, define

```math
\operatorname{UpFib}_{\operatorname{Surp}}(W)
:=\{\widetilde W\in\{0,1\}^{|W|}:|\widetilde W|_1=|W|_1,\quad
W\preceq_{\mathrm{in}}\widetilde W,\quad
\rho(\widetilde W)\equiv\rho(W)\pmod{3^{|W|_1+\operatorname{Surp}}}\}.
\tag{TRA-SC.13}
```

This cone includes its baseline. A physical prior is imposed separately by
intersection. Actual carrier interpretations retain `TRA-S12`, including
positive terminal-compatible histories and the exact closing entrance
$\operatorname{PreIn}_W(x_*)=y_*$.

## TRA-S47. Exact Odd-Suffix Carry Interface

**Status: Proved.** For any same-composition $\widetilde W\succeq_{\mathrm{in}}W$,
its last $m$ one-positions have the form

```math
N_0+i+\operatorname{Shift}_i\quad(0\le i<m),\qquad
0\le\operatorname{Shift}_0\le\cdots\le\operatorname{Shift}_{m-1}\le\ell.
\tag{TRA-S47.1}
```

Set $\operatorname{Room}=\operatorname{Shift}_0$. Its first $U_0$ ones
define a head $\widetilde H_{\mathrm{head}}$ of length
$N_0+\operatorname{Room}$, weight $U_0$, with
$H_{\mathrm{head}}0^{\operatorname{Room}}\preceq_{\mathrm{in}}
\widetilde H_{\mathrm{head}}$. Define rational carries by

```math
\operatorname{SufCarry}_0=0,\qquad
\operatorname{SufCarry}_{j+1}
=\frac{2\operatorname{SufCarry}_j+2^{\operatorname{Shift}_{m-1-j}}-1}{3}
\quad(0\le j<m).
\tag{TRA-S47.2}
```

Then

```math
\widetilde W\in\operatorname{UpFib}_{\operatorname{Surp}}(W)
\iff
\left\{
\begin{aligned}
&\operatorname{SufCarry}_j\in\mathbb Z\quad(0\le j\le m),\\
&\rho(\widetilde H_{\mathrm{head}})
\equiv\rho(H_{\mathrm{head}})-2^{N_0}\operatorname{SufCarry}_m
\pmod{3^{U_0+\operatorname{Surp}}}.
\end{aligned}\right.
\tag{TRA-S47.3}
```

**Bound Result.** The interface range depends only on $\ell$:

```math
\ell\ge1\Longrightarrow
0\le\operatorname{Room}\le\ell,\qquad
0\le\operatorname{SufCarry}_j<2^\ell-1.
\tag{TRA-S47.4}
```

For $\ell=0$, every displacement and carry is zero.

**Proof.** Strict ordering of the final one-positions gives the monotone
displacements and the final available position gives their upper bound.
Splitting the numerator by one ordinal gives

```math
\begin{aligned}
\rho(\widetilde W)-\rho(W)
&=3^m\bigl(\rho(\widetilde H_{\mathrm{head}})-\rho(H_{\mathrm{head}})\bigr)
+2^{N_0}\sum_{i=0}^{m-1}2^i(2^{\operatorname{Shift}_i}-1)3^{m-1-i}\\
&=3^m\bigl(\rho(\widetilde H_{\mathrm{head}})-\rho(H_{\mathrm{head}})
+2^{N_0}\operatorname{SufCarry}_m\bigr).
\end{aligned}
\tag{TRA-S47.5}
```

The second equality follows by iterating (TRA-S47.2). A nonintegral
carry has denominator a positive power of three in lowest terms; multiplying
by two, adding an integer and dividing by three cannot restore integrality.
Residue equality forces the final carry integral, since its denominator
is a power of three and $2^{N_0}$ is a unit there. Divide the numerator
identity by $3^m$ to obtain (TRA-S47.3). Finally the recurrence preserves
$[0,2^\ell-1)$ by contraction, starting at zero.

**Discussion.** A fixed-size interface does not decide the head congruence,
physical-prior membership or exact target equality. The decomposition is
whole-cone and requires no splice-closure hypothesis.

## TRA-S48. Two Recurrent Modes And Fixed-Slack Stabilization

**Status: Proved.** For each $\ell\ge0$, the language of monotone
displacement words with integral carries in `TRA-S47` is

```math
\{0^m:m\ge1\}\ \cup\
\begin{cases}
\{1^{m-1}2:m\ge1\},&\ell\ge2,\\
\varnothing,&\ell<2
\end{cases}
\ \cup\operatorname{SufExceptions}_\ell,
\qquad |\operatorname{SufExceptions}_\ell|<\infty.
\tag{TRA-S48.1}
```

Here the displacement alphabet is $\{0,\ldots,\ell\}$, not binary bits.
**Bound Result.** There is an effective $\operatorname{StabLen}(\ell)\ge2$ such that for
$m\ge\operatorname{StabLen}(\ell)$ the only interfaces are

```math
0^m:\ (\operatorname{Room},\operatorname{SufCarry}_m)=(0,0),\qquad
1^{m-1}2:\ (\operatorname{Room},\operatorname{SufCarry}_m)=(1,1),
\qquad
\operatorname{StabLen}(\ell)=2\text{ suffices for }0\le\ell\le5.
\tag{TRA-S48.2}
```

The second mode is present only for $\ell\ge2$.

**Proof.** Handle $\ell=0$ directly. Otherwise use the finite graph with
states $(\operatorname{Shift},\operatorname{Carry})$, displacement between
zero and $\ell$, and integral carry in $[0,2^\ell-1)$. From initial
$(\ell,0)$, read displacements right-to-left. Each transition lowers or
preserves its displacement and applies (TRA-S47.2). A cycle has constant
displacement $d$, and its affine contraction forces the fixed carry
$2^d-1$.

No recurrent state $(d,2^d-1)$ for $d\ge2$ is reachable. Along a path
to such a state, consider the first arrival at that carry. Every displacement
up to that arrival is at least $d$. At the arrival,
a transition of displacement $d$ would require that same previous carry;
a smaller displacement would prevent subsequent return to label $d$.
Thus every input up to first arrival is at least $d+1$. If the arrival
takes $b$ steps, iterating the recurrence modulo $2^{d+1}$ gives

```math
3^b(\operatorname{Carry}+1)\equiv2^b\pmod{2^{d+1}},\qquad
\operatorname{Carry}=2^d-1\Longrightarrow b=d.
\tag{TRA-S48.3}
```

But $d$ such steps give carry at least
$(2^{d+1}-1)(1-(2/3)^d)>2^d-1$, since $2^{d+1}-1<3^d$ for $d\ge2$.
This is a contradiction. The same first-arrival congruence for $d=1$
forces one step and displacement two; it gives carry one. From there the
only integral nonincreasing continuation is displacement one, retaining
carry one. Carry zero with label zero admits only further zeros.
Thus paths reaching recurrent states are precisely the two displayed
modes, and cannot leave them for exceptional paths. Every other path lies
in the remaining finite acyclic graph, so its length is effectively bounded.
Take one plus the largest exceptional length, or two if larger, for
$\operatorname{StabLen}(\ell)$.

For $\ell\le5$, the first reverse displacement must be $0,2$ or $4$.
The first two give the recurrent modes. Four produces carry five; every
next numerator is $9+2^{\operatorname{Shift}}$, never divisible by three.
Thus every exceptional word has length one, proving the final claim.

**Discussion.** The graph and exceptional language vary with $\ell$.
No uniform finite state bound, efficient search or fixed stabilization
length for unbounded slack is established.

## TRA-S49. The Dense One-Slot Head Barrier

**Status: Proved.** For $k\ge1$, put
$H_{\mathrm{head}}=H_k^-=(101)^k1001100$, $N_0=3k+7$, $U_0=2k+3$.
There is no binary word $\widetilde H_{\mathrm{head}}$ satisfying

```math
|\widetilde H_{\mathrm{head}}|=N_0+1,\quad
|\widetilde H_{\mathrm{head}}|_1=U_0,\quad
H_k^-0\preceq_{\mathrm{in}}\widetilde H_{\mathrm{head}},\quad
\rho(\widetilde H_{\mathrm{head}})
\equiv\rho(H_k^-)-2^{N_0}\pmod{3^{U_0}}.
\tag{TRA-S49.1}
```

**Proof.** The required residue is
$7\cdot3^{U_0}-67\cdot2^{3k+2}$. Split the proposed head as
$PW_6$ with $|P|=3k+2$, $|W_6|=6$, and let $b=|W_6|_1$.
Order permits at most $2k+1$ ones in $P$, so $b\ge2$.
Concatenation requires $3^b\mid67+\rho(W_6)$. The exact six-bit solutions are

```math
\begin{array}{c|c|c}
W_6&b&(67+\rho(W_6))/3^b\\\hline
000000&0&67\\
000001&1&33\\
000100&1&25\\
010000&1&23\\
010100&2&9\\
110000&2&8
\end{array}
\tag{TRA-S49.2}
```

For completeness, read bits from position five down to zero, starting at
67; a zero leaves the value unchanged, and a one at position $j$ requires
and replaces the value by $(\text{value}+2^j)/3$. The first chosen one
can only be at positions five, three or one. These give respectively
33, 25 and 23. From 33 no further one is allowed; from 25 only position
one is allowed, giving nine with no further one; from 23 only position
zero is allowed, giving eight. Together with the all-zero word this proves
the whole table symbolically. The word $110000$ puts the penultimate one
at $3k+2$, earlier than the lower word's $3k+3$, so violates order.
Only $W_6=010100$ remains. Its numerator is 14, and concatenation gives

```math
\rho(P)\equiv-9\cdot2^{3k+2}\pmod{3^{2k+1}}.
\tag{TRA-S49.3}
```

But $P$ has $2k+1>0$ ones and its last-one contribution makes $\rho(P)$
a unit modulo three, a contradiction.

## TRA-S50. Odd Suffixes Preserve The Complete Dense Upward Cone

**Bound Result.** **Status: Proved for unrestricted residue cones.** For
$k\ge1$, $\ell\ge0$, $m\ge\operatorname{StabLen}(\ell)$,

```math
\operatorname{UpFib}_{\operatorname{Surp}}(H_k^-1^m0^\ell)
=\begin{cases}
\{H_k^-1^m0^\ell,H_k^+1^m0^\ell\},&\operatorname{Surp}=0,1,\\
\{H_k^-1^m0^\ell\},&\operatorname{Surp}\ge2.
\end{cases}
\tag{TRA-S50.1}
```

At surplus zero or one its minimum strict upward escape arity is $k+2$.
For $0\le\ell\le5$ all these conclusions hold for every $m\ge2$.

**Proof.** `TRA-S48` leaves only the frozen suffix and the shifted
interface $(1,1)$. `TRA-S49` excludes the latter even modulo $3^{U_0}$.
The frozen interface retains exactly the original head cone.
`TRA-S41` classifies that cone: two endpoints at surplus zero or one,
and only the baseline at larger surplus. A common suffix adds no new
balanced excursions between the two endpoints, proving the arity statement.

**Discussion.** Any retained prior admitting both endpoints inherits the
complete obstruction. If the lower word is a genuine window-surviving
history, `TRA-S28` makes its upward partner survive too. Neither prior
admission nor integer-window realization is supplied by this theorem.
New suffix-created words outside the inherited cone must use exceptional
transient carry paths; the only nontrivial recurrent interface is excluded.

## Critical Two-Shadow Context

`TRA-S51`–`TRA-S52a` retain the standing positive coprime row and use
$V=\lfloor2^{n-u}(3^u-2^u)/D\rfloor$, $d_2=n-\log_2D$ and
$\lambda_3=\log_2 3$. A component $Q$ begins at the actual positive
integer $x_*$ and contains its earliest first-critical prefix $P_0$ of
length $q_0$, weight $A$. Put $B_Q=|Q|_1$, $U=u-B_Q$,
$\operatorname{Surp}=B_Q-A\ge0$. First-critical stopping gives

```math
q_0=U+\operatorname{Surp}+d_2+\theta,\qquad 0\le\theta<2.
\tag{TRA-SC.14}
```

The local rate operators below replace unrelated reserved glyphs:

```math
\begin{aligned}
\operatorname{RootRate}&:=\lambda_3-\lambda_3^{-1},&
\operatorname{DefRate}&:=2-\lambda_3^{-1},\\
\operatorname{TermRate}&:=\frac{\lambda_3^2}{\lambda_3+1},&
\operatorname{RateGap}&:=\operatorname{TermRate}-\operatorname{RootRate}
=\frac{\lambda_3+1-\lambda_3^2}{\lambda_3(\lambda_3+1)}>0.
\end{aligned}
\tag{TRA-SC.15}
```

Positivity follows from $1<\lambda_3<8/5$ (since $3^5<2^8$) and
$(8/5)^2<8/5+1$.

## TRA-S51. Critical-Root Capacity From Root And Exit Windows

**Bound Result.** **Status: Proved.** If $x_*$ and the actual exit
$T_{P_0}(x_*)$ both lie in $[1,V]$, then

```math
\log_2x_*<\operatorname{RootRate}(U+\operatorname{Surp})
+\operatorname{DefRate}d_2+(1-\lambda_3^{-1})\theta.
\tag{TRA-S51.1}
```

**Proof.** The two windows and the nonnegative translation numerator imply
$x_*\le V\min(1,2^{q_0}/3^A)$. Since
$V<2^{d_2}(3/2)^u$ and $u=A+U+\operatorname{Surp}$,

```math
\log_2x_*<d_2+(\lambda_3-1)(A+U+\operatorname{Surp})
+\min(0,q_0-\lambda_3 A).
\tag{TRA-S51.2}
```

As a function of real $A$ with $q_0$ fixed, the variable part increases
up to $A=q_0/\lambda_3$ and decreases thereafter. Evaluating there and
using (TRA-SC.14) gives the result. This relaxation requires no assumption
that the maximizing $A$ is an attainable integer.

## TRA-S52. Two Growing Shadows Require Slack Or Deficit

**Bound Result.** **Status: Proved.** Suppose the actual hidden history
$H_k^-1^m0^\ell$, $k,m\ge1$, $\ell\ge0$, ends at the component root
$x_*$, and all its states and the actual component states lie in $[1,V]$.
Here $U=2k+m+3$ and $\operatorname{Surp}\ge0$. Then

```math
\operatorname{RateGap}(2k+m)
<\ell+\operatorname{DefRate}d_2+\operatorname{OddConst}(\operatorname{Surp}),
\qquad
\operatorname{OddConst}(\operatorname{Surp})
:=9+\lambda_3\operatorname{Surp}
-\frac{5+\operatorname{Surp}}{\lambda_3}.
\tag{TRA-S52.1}
```

**Proof.** `TRA-S43` gives the core entrance parameter $j\ge1$ and
core exit $(3^{2k+3}j-35)/32$. Following $m$ actual odd bits requires
this exit plus one to be divisible by $2^m$. It is also divisible by three.
Consequently some integer $b\ge1$ satisfies

```math
3^{2k+2}j-2^{m+5}b=1,\qquad
x_*=\frac{3^{m+1}b-1}{2^\ell},\qquad j,b\in\mathbb Z_{>0}.
\tag{TRA-S52.2}
```

From $b\ge1$ and $j\ge1$, respectively, weakening positive differences
by a factor two gives

```math
x_*\ge\frac{3^{m+1}}{2^{\ell+1}},\qquad
x_*\ge\frac{3^{2k+m+3}}{2^{m+\ell+7}},\qquad
\max\{\lambda_3m,\ 2\lambda_3k+(\lambda_3-1)m\}
\le\log_2x_*+\ell+7-3\lambda_3.
\tag{TRA-S52.3}
```

The final inequality is a weakening of these two bounds, not an equivalence.
Take a convex combination of the two terms in the maximum with weights
$1/(\lambda_3+1)$ and $\lambda_3/(\lambda_3+1)$ to obtain
$\operatorname{TermRate}(2k+m)$. Combine with `TRA-S51`,
$U=2k+m+3$ and $\theta<2$. The remaining constant is
$\operatorname{RootRate}(3+\operatorname{Surp})
+2(1-\lambda_3^{-1})+7-3\lambda_3
=\operatorname{OddConst}(\operatorname{Surp})$, proving (TRA-S52.1).

The full component window also controls its extension beyond $P_0$.
If this extension has length $\operatorname{ExtLen}$, its weight is
$\operatorname{Surp}$. Each positive odd step multiplies the state by
at most two and each even step divides it by two. Its endpoint is at least
one, whereas its entrance is at most $V$. Therefore

```math
\begin{aligned}
\operatorname{ExtLen}&\le\log_2V+2\operatorname{Surp},\\
n&<\left(2\lambda_3+\frac12\right)(2k+m)+\ell
+(\lambda_3+1)d_2+4+8\lambda_3+(2\lambda_3+1)\operatorname{Surp}.
\end{aligned}
\tag{TRA-S52.4}
```

For the second line substitute $n=q_0+\operatorname{ExtLen}+3k+7+m+\ell$,
$A\le q_0$, $u=A+U+\operatorname{Surp}$,
$\log_2V<d_2+(\lambda_3-1)u$ and (TRA-SC.14).
The resulting coefficient of $k$ is $4\lambda_3+1$ and of $m$ is
$2\lambda_3$; increasing the latter to $2\lambda_3+1/2$ yields the stated
bound. Thus the full component window, beyond the two endpoint windows
of `TRA-S51`, is an explicit hypothesis of this finite-scale step.

**Discussion.** The rate gap handles simultaneous growth of the repeated
core and odd suffix; it is not the bounded-other-odd-mass hypothesis of
`TRA-S45`. No numerical cutoff or finite-domain exclusion is claimed here.

## TRA-S52a. Effective Finiteness At Fixed Trailing Slack

**Bound Result.** **Status: Proved using TRA-S52 and imported CC-R11.**
For every fixed $\ell\ge0$ there are only finitely many standing-row
joint critical-component/hidden-window realizations of
$H_k^-1^m0^\ell$, $k,m\ge1$, $\operatorname{Surp}\in\{0,1\}$.
An explicit necessary row inequality is

```math
\begin{aligned}
n<&\left(1+\frac{2\lambda_3+1/2}{\operatorname{RateGap}}\right)\ell\\
&+\left(\lambda_3+1+
\frac{(2\lambda_3+1/2)\operatorname{DefRate}}{\operatorname{RateGap}}\right)d_2\\
&+4+8\lambda_3+(2\lambda_3+1)\operatorname{Surp}
+\frac{(2\lambda_3+1/2)\operatorname{OddConst}(\operatorname{Surp})}
{\operatorname{RateGap}},\\
d_2<&\log_2(1000)+13.3\log_2n.
\end{aligned}
\tag{TRA-S52a.1}
```

**Proof.** Substitute (TRA-S52.1) into (TRA-S52.4); import the denominator
estimate `CC-R11` exactly as in `TRA-S44`–`TRA-S45`. For fixed slack and
either surplus, the right side is a fixed constant plus a fixed multiple
of $\log_2n$, so an effective finite row cutoff exists. Equation
(TRA-S52.1) bounds $k,m$. On each remaining row, $x_*\le V$ and
(TRA-S52.2) bound $b$ and determine $j$; the actual component of the
specified length is forced by $x_*$. Thus only finitely many histories
and components remain.

**Discussion.** Finiteness is not emptiness. No certificate for this
odd-suffix family is supplied by the earlier zero-padding certificate
`TRA-S46`. No bound uniform over growing $\ell$ is proved. A future empty
audit would exclude only its fully declared slack, suffix and prior domain.

## Signed Suffix Interface Context

`TRA-S53`–`TRA-S56` are algebraic results for the unrestricted incoming
word cones of `TRA-S47`; physical positive-$D$ applications retain all
standing row and prior hypotheses separately. Negative integer dynamics
below are an auxiliary encoding of nonnegative suffix carries, not a
negative-$D$ row domain or an asserted negative cycle completion.

Let $W=H_{\mathrm{head}}1^m0^\ell$, with head-local dimensions $N_0,U_0$,
$m\ge2$, $\ell\ge1$, and
$\widetilde W\in\operatorname{UpFib}_{\operatorname{Surp}}(W)$.
Abbreviate $\operatorname{Carry}:=\operatorname{SufCarry}_m$ and retain
$\operatorname{Room}$ from `TRA-S47`. Write
$\widetilde W=\widetilde H_{\mathrm{head}}H_{\mathrm{suf}}$, where the
extended head contains its first $U_0$ ones and has length
$N_0+\operatorname{Room}$. The isolated code is

```math
\operatorname{IsoSuffix}:=0^{\operatorname{Room}}H_{\mathrm{suf}},\qquad
|\operatorname{IsoSuffix}|=m+\ell,\quad
|\operatorname{IsoSuffix}|_1=m,\qquad
\rho(\operatorname{IsoSuffix})=3^m(\operatorname{Carry}+1)-2^m.
\tag{TRA-SC.16}
```

Its prefixed zeros are formal; they need not be physical zeros in
$\widetilde W$. Equation (TRA-SC.16) is (TRA-S47.5) restricted to suffix
one-positions, using $\rho(1^m0^\ell)=3^m-2^m$. Head admission still
requires (TRA-S47.3), not just the isolated suffix identity.

## TRA-S53. Signed-Shadow And Exact Defect-Tail Correspondence

**Status: Proved for isolated suffix codes.** Extend $T$ to integers by
the same parity rule. For any integer $\operatorname{Carry}\ge0$, let

```math
\operatorname{ShMag}_j:=-T^j(-(\operatorname{Carry}+1))>0,\quad
\operatorname{ShWord}_m:=\operatorname{Word}_m(-(\operatorname{Carry}+1)),\quad
\operatorname{ShEven}_m:=m-|\operatorname{ShWord}_m|_1.
\tag{TRA-S53.1}
```

The carry is admitted by some suffix code of dimensions $(m+\ell,m)$
if and only if there is a binary $H_{\mathrm{def}}$ with

```math
|H_{\mathrm{def}}|=\ell,\quad
|H_{\mathrm{def}}|_1=\operatorname{ShEven}_m,\quad
\rho(H_{\mathrm{def}})=3^{\operatorname{ShEven}_m}\operatorname{ShMag}_m-1.
\tag{TRA-S53.2}
```

In that case the tail and code are unique, and

```math
\operatorname{IsoSuffix}=\operatorname{ShWord}_mH_{\mathrm{def}},\qquad
(\operatorname{IsoSuffix})_m=1-(\operatorname{ShMag}_m\bmod2).
\tag{TRA-S53.3}
```

**Proof.** The code identity gives
$3^m(-(\operatorname{Carry}+1))+\rho(\operatorname{IsoSuffix})=-2^m$.
At any prefix length $j\le m$, concatenation and invertibility of the
remaining power of three modulo $2^j$ imply that its affine numerator at
this negative seed is divisible by $2^j$. Thus the first $m$ bits are its
actual integer parity itinerary. Finite parity-cylinder uniqueness applies
to negative integers as well: at each step integrality of the next branch
forces precisely the input parity. The negative states remain negative.
The remaining tail has weight $\operatorname{ShEven}_m$. Cutting the
identity at length $m$ gives
$2^m(\rho(H_{\mathrm{def}})-3^{\operatorname{ShEven}_m}
\operatorname{ShMag}_m)=-2^m$, proving (TRA-S53.2).
Conversely that equation reconstructs a word of length $m+\ell$, weight
$m$, with the required numerator. Every such word lies above $1^m0^\ell$,
so `TRA-S47` gives its admissible carry. Reducing (TRA-S53.2) modulo two
proves the next-bit disagreement, since numerator parity is the first bit.
For fixed length and weight, the numerator determines the initial parity
cylinder modulo the length's power of two, hence the word; this proves
uniqueness of the tail and code.

**Discussion.** Admission here is suffix admission only. The head residue,
retained physical prior and positive terminal/window hypotheses remain
separate. Even-step count in the signed prefix equals odd-symbol count in
the defect tail, but that count alone does not ensure the exact numerator.

## TRA-S54. Formal Room And The Physical Positive Lift

**Status: Proved for admissible suffix carries; positive lift conditional
on the stated actual history.** Put $e=\nu_2(\operatorname{Carry}+1)$.
Then

```math
\operatorname{Room}=
\begin{cases}
e,&e<m,\\
m,&e>m,\\
m+\nu_2\bigl(3^m(\operatorname{Carry}+1)/2^m-1\bigr),&e=m.
\end{cases}
\tag{TRA-S54.1}
```

If $\operatorname{Room}<m$, define the odd integer
$\operatorname{OddSeed}:=(\operatorname{Carry}+1)/2^{\operatorname{Room}}$.
For a positive baseline history $H_k^-1^m0^\ell$ with the actual terminal
parametrization (TRA-S52.2), the same-terminal incoming state of an admitted
upward word at its extended-head cut is

```math
\operatorname{PreState}_{\widetilde W,N_0+\operatorname{Room}}(x_*)
=3\cdot2^{m-\operatorname{Room}}b-\operatorname{OddSeed},\qquad
\nu_2\bigl(3\cdot2^{m-\operatorname{Room}}b\bigr)
=m-\operatorname{Room}.
\tag{TRA-S54.2}
```

Here $b\ge1$ is the parameter with
$x_*=(3^{m+1}b-1)/2^\ell$. This positive trajectory agrees with the signed
trajectory from $-\operatorname{OddSeed}$ for exactly
$m-\operatorname{Room}$ parity bits, then takes the opposite bit.

**Proof.** The first one-position of a nonzero word equals the dyadic
valuation of its numerator. Apply this to (TRA-SC.16) and compare $e$ with
$m$ to prove (TRA-S54.1). When room is less than $m$, removing its formal
zeros gives
$\rho(H_{\mathrm{suf}})=3^m\operatorname{OddSeed}-2^{m-\operatorname{Room}}$.
Backward evaluation from $x_*$ over the suffix length
$m+\ell-\operatorname{Room}$ proves (TRA-S54.2). Since $\ell\ge1$,
terminal integrality forces $b$ odd, giving the exact valuation. Each common
parity step multiplies the difference of the two states by an odd numerator
and divides it by two; the valuation decreases by one until their parities
differ. Equivalently use exact finite parity-cylinder uniqueness.

**Discussion.** When $\operatorname{Room}\ge m$, the entire signed
prefix in `TRA-S53` lies inside formal padding. No corresponding physical
signed prefix of the positive history is implied. Even for smaller room,
the positive and negative states are different; only their parity prefixes
and the displayed dyadic lift are related.

## TRA-S55. Slack-Uniform Fixed-Point Capture Barrier

**Status: Proved for admissible suffix carries.** For $m\ge2$, $\ell\ge1$,

```math
\exists j\in\{0,\ldots,m\}:T^j(-(\operatorname{Carry}+1))=-1
\Longrightarrow
\begin{cases}
\operatorname{Carry}=0,\quad\operatorname{IsoSuffix}=1^m0^\ell,\quad
\operatorname{Room}=0;\quad\text{or}\\
\operatorname{Carry}=1,\quad
\operatorname{IsoSuffix}=0\,1^{m-1}01\,0^{\ell-2},\quad
\operatorname{Room}=1,\quad\ell\ge2.
\end{cases}
\tag{TRA-S55.1}
```

**Proof.** First classify a binary word of weight $b$ with numerator
$3^b-1$. At $b=0$ it is all zeros. For $b\ge1$ its even numerator puts
the first one at position at least one, giving
$\rho\ge2(3^b-2^b)>3^b-1$ for $b\ge2$; the last strict inequality
follows from $3^b>2^{b+1}-1$ (true at two and preserved on increasing $b$).
Thus the only nonzero-weight case is $b=1$ and word $01$ followed by zeros.

Since $-1$ is fixed, capture gives $\operatorname{ShMag}_m=1$.
`TRA-S53` and that classification force zero or one even step in the signed
prefix. With no even steps, backward odd iteration from $-1$ stays at $-1$.
With exactly one even step, its preceding state must be $-2$, followed by
$-1$. An all-odd prefix of positive length $j$ arriving at $-2$ would start
at $-1-(2/3)^j$, which is not integral. Thus it starts at $-2$, immediately
halves, then stays at $-1$. The unique tails just classified give the two
codes in (TRA-S55.1).

**Discussion.** This barrier is independent of trailing slack and needs
no assertion that every negative trajectory reaches $-1$. It strengthens
fixed-slack stabilization only for carries whose capture is established.

## TRA-S55a. Small Escape Requires Signed Noncapture

**Status: Proved for the complete unrestricted dense-head cones and any
retained-prior intersection.** For $k\ge1$, $m\ge2$, $\ell\ge1$,
$\operatorname{Surp}\in\{0,1\}$, set $W=H_k^-1^m0^\ell$. Then

```math
\widetilde W\in\operatorname{UpFib}_{\operatorname{Surp}}(W),\quad
W\prec_{\mathrm{in}}\widetilde W,\quad
\#\operatorname{Exc}(W,\widetilde W)<k+2
\Longrightarrow
T^j(-(\operatorname{SufCarry}_m+1))\ne-1\quad(0\le j\le m).
\tag{TRA-S55a.1}
```

**Proof.** A hit would force one of `TRA-S55`'s two interfaces.
`TRA-S49` excludes the shifted head interface $(1,1)$. The frozen interface
$(0,0)$ retains the original upward head cone, whose only strict member
is $H_k^+$ by `TRA-S41`. Its common suffix preserves excursion count
$k+2$, a contradiction. Prior intersection cannot add other words.

**Discussion.** Noncapture is necessary, not sufficient, for a small
escape. This is a constraint on positive-carrier escape candidates when
its physical hypotheses hold, not a negative-$D$ theorem or a row exclusion.

## TRA-S56. Carry-55 Head Lift And A One-Excursion Bypass

**Bound Result.** **Status: Proved in unrestricted residue cones;
physical admission and window inheritance are conditional.** For $k\ge2$,
put $N_0=3k+7$, $U_0=2k+3$, and
$\widetilde H_{\mathrm{head}}=0^6(101)^{k-2}1001101111$. Then

```math
|\widetilde H_{\mathrm{head}}|=N_0+3,\quad
|\widetilde H_{\mathrm{head}}|_1=U_0,\quad
\rho(\widetilde H_{\mathrm{head}})-\rho(H_k^-)+55\cdot2^{N_0}
=441\cdot3^{U_0}.
\tag{TRA-S56.1}
```

Suppose $m\ge4$ and a binary word $H_{\mathrm{tail},m}$ ends in one,
has weight $m$, length $\operatorname{TailLen}_m$, and satisfies

```math
\rho(H_{\mathrm{tail},m})=7\cdot3^m-2^{m-3},\qquad
\ell\ge\operatorname{TailLen}_m+3-m.
\tag{TRA-S56.2}
```

Define
$\widetilde W=\widetilde H_{\mathrm{head}}H_{\mathrm{tail},m}
0^{\ell-(\operatorname{TailLen}_m+3-m)}$ and $W=H_k^-1^m0^\ell$.
Then

```math
\begin{gathered}
W\prec_{\mathrm{in}}\widetilde W,\qquad
\#\operatorname{Exc}(W,\widetilde W)=1,\\
\rho(\widetilde W)-\rho(W)=441\cdot3^{U_0+m}
=49\cdot3^{U_0+m+2},\\
\widetilde W\in\operatorname{UpFib}_{\operatorname{Surp}}(W)
\quad(\operatorname{Surp}=0,1,2),\qquad
\operatorname{PreIn}_{\widetilde W}(x_*)=\operatorname{PreIn}_W(x_*)-441.
\end{gathered}
\tag{TRA-S56.3}
```

The final formula is the affine entrance identity; it describes actual
positive histories whenever the baseline has a compatible positive terminal.
In a physical carrier the new word must additionally satisfy the full prior.

**Proof.** The connector $1001101111$ has numerator 8129. Concatenation
with $0^6(101)^{k-2}$ and the `TRA-S37` dense numerator gives (TRA-S56.1).
Equation (TRA-S56.2) gives
$\rho(0^3H_{\mathrm{tail},m})=56\cdot3^m-2^m$; hence its carry is 55
and its room is three (also `TRA-S54`). Combining the head and suffix
identities by `TRA-S47` gives the numerator change.

For order, replacing the first two lower $101$ blocks by six zeros creates
a positive prefix-one deficit reaching four. The following $k-2$ blocks
agree. In the next ten positions compare $1001100111$ with $1001101111$:
the deficit falls from four to three and never vanishes. This comparison
uses the first three suffix ones of the lower word. Its remaining $m-3$
consecutive ones cannot reduce the deficit below three. Afterwards only
the upper suffix can add ones, closing the deficit for the first time at
its final one. Thus there is exactly one balanced excursion. The count,
length and residue identities prove cone membership. Entrance subtraction
and `TRA-S12` give actual histories when applicable; `TRA-S15` gives
upper-window inheritance from the baseline.

In particular $H_{\mathrm{tail},5}=1000110101$ has numerator
$1697=7\cdot3^5-4$, so

```math
H_k^-1^5 0^\ell\prec_{\mathrm{in}}
0^6(101)^{k-2}1001101111\,1000110101\,0^{\ell-8}
\quad(k\ge2,\ \ell\ge8)
\tag{TRA-S56.4}
```

is a one-excursion escape at surpluses zero, one and two. At minimal slack
eight its isolated code is $0001000110101$. Its signed prefix is $00010$,
from $-56$ through $-28,-14,-7,-10$ to $-5$; its tail $00110101$ has
weight four and numerator $404=5\cdot3^4-1$. Larger slack appends zeros.

More generally the carry 55 yields the following exact defect requirements,
with local integer $b\ge0$ and only rows having $m\ge4$ included:

```math
\begin{array}{c|c|c|c}
m&\operatorname{ShMag}_m&\operatorname{ShEven}_m&\rho(H_{\mathrm{def}})\\\hline
3b+3&7&b+3&7\cdot3^{b+3}-1\\
3b+4&10&b+3&10\cdot3^{b+3}-1\\
3b+5&5&b+4&5\cdot3^{b+4}-1
\end{array}
\tag{TRA-S56.5}
```

These follow from three initial halvings and the explicit period
$-7\mapsto-10\mapsto-5\mapsto-7$. Existence of a length-$\ell$ defect
tail with that weight and exact numerator is still required. Conversely,
such a tail gives the isolated code by `TRA-S53`; remove its first three
zeros and trailing zeros to obtain (TRA-S56.2), so the head lift applies.

**Discussion.** Signed periodicity alone proves no defect-tail existence
for other lengths, no canonical admission and no critical-window survivor.
The explicit bypass is not target-preserving. These arithmetic constructions
use no determinant factorization and apply conditionally to prime or composite
positive-$D$ carriers; they do not establish generic row exclusion.

## Arithmetic Defect Context

`TRA-S57`–`TRA-S64` override the standing row context: their arithmetic
domain is binary words and rationals with odd denominator. Only the stated
physical applications impose positive-$D$ row, canonical-prior, integer,
critical-component and closing-entrance conditions. All new operators below
are local to this family; $b$ is defect weight, not row zero count $z$.

Let $\mathbb Z_{(2)}=\{a/d:a\in\mathbb Z,\ d\in2\mathbb Z+1\}$.
Parity is reduction modulo two, and

```math
T(x)=\begin{cases}x/2,&x\equiv0\pmod2,\\
(3x+1)/2,&x\equiv1\pmod2,
\end{cases}\qquad x\in\mathbb Z_{(2)}.
\tag{TRA-SC.17}
```

For a binary word $H$ the formal affine action is
$T_H(x)=(3^{|H|_1}x+\rho(H))/2^{|H|}$, with $\rho$ as in (TRA-SC.2).
It equals actual iteration only when $H$ is the parity itinerary.
For integers $\operatorname{Mag},b\ge1$, define

```math
\begin{aligned}
\operatorname{DefWeights}(\operatorname{Mag})
&:=\{b\ge1:\exists H_{\mathrm{def}}\text{ ending in }1,
\ |H_{\mathrm{def}}|_1=b,
\ \rho(H_{\mathrm{def}})=\operatorname{Mag}3^b-1\},\\
x_{\mathrm{def}}(\operatorname{Mag},b)&:=-\operatorname{Mag}+3^{-b},\\
\operatorname{AP}(b_0,q)&:=\{b_0+qj:j\in\mathbb Z_{\ge0}\},
\qquad b_0,q\in\mathbb Z_{\ge1}.
\end{aligned}
\tag{TRA-SC.18}
```

## TRA-S57. Defect Tails Are Actual First-Arrival Words

**Status: Proved.** For a word $H_{\mathrm{def}}$ ending in one, with
weight $b\ge1$ and length $\operatorname{DefLen}$,

```math
\begin{aligned}
\rho(H_{\mathrm{def}})=\operatorname{Mag}3^b-1
\iff\ &H_{\mathrm{def}}=\operatorname{Word}_{\operatorname{DefLen}}
       (x_{\mathrm{def}}(\operatorname{Mag},b)),\\
&T^{\operatorname{DefLen}}(x_{\mathrm{def}}(\operatorname{Mag},b))=0,\\
&T^j(x_{\mathrm{def}}(\operatorname{Mag},b))\ne0
       \quad(0\le j<\operatorname{DefLen}).
\end{aligned}
\tag{TRA-S57.1}
```

For each $(\operatorname{Mag},b)$ the ending-in-one tail, if it exists,
is unique, even when its length is unspecified.

**Proof.** The numerator identity makes the formal endpoint zero. For
a prefix $P$ and remaining suffix $S$, concatenation gives
$3^{|S|_1}(3^{|P|_1}x_{\mathrm{def}}+\rho(P))
=-2^{|P|}\rho(S)$. Thus every prescribed prefix has endpoint in
$\mathbb Z_{(2)}$. At each step exactly the parity-matching branch stays
in that domain, proving actual itinerary agreement. Zero is fixed;
arrival before the last bit would force that last bit to be zero.
Conversely, the endpoint equation gives the displayed numerator. A
deterministic orbit has at most one first-arrival word. Appending zeros
preserves numerator and weight but is excluded by the ending-in-one rule.

## TRA-S57a. Rational Sign Barrier To Zero

**Status: Proved.**

```math
x\in\mathbb Z_{(2)}\cap\bigl((-1/3,0)\cup(0,\infty)\bigr)
\Longrightarrow T^j(x)\ne0\quad(j\in\mathbb Z_{\ge0}).
\tag{TRA-S57a.1}
```

**Proof.** Positive inputs stay positive under either branch. An even
step on $(-1/3,0)$ stays there; the first odd step, if any, enters the
positive half-line. If every step is even, successive halvings are nonzero.

## TRA-S58. Successful Defect Exponents Are Arithmetically Isolated

**Bound Result.** **Status: Proved.** Suppose
$b\in\operatorname{DefWeights}(\operatorname{Mag})$, with its unique
tail of length $\operatorname{DefLen}$. Then

```math
\begin{gathered}
\operatorname{DefLen}\ge2,\qquad
\operatorname{IsoStep}(\operatorname{DefLen})
:=2^{\max\{1,\operatorname{DefLen}-2\}},\\
b'\in\mathbb Z_{\ge1},\quad b'\ne b,\quad
3^{b'-b}\equiv1\pmod{2^{\operatorname{DefLen}}}
\Longrightarrow b'\notin\operatorname{DefWeights}(\operatorname{Mag}),\\
\operatorname{DefWeights}(\operatorname{Mag})\cap
\bigl(b+\operatorname{IsoStep}(\operatorname{DefLen})\mathbb Z\bigr)
=\{b\}.
\end{gathered}
\tag{TRA-S58.1}
```

Negative powers of three use its inverse modulo the displayed power of two.

**Proof.** A length-one ending-in-one tail has weight one and numerator
one, requiring $3\operatorname{Mag}-1=1$, impossible for integer magnitude.
The congruence gives
$x_{\mathrm{def}}(\operatorname{Mag},b')\equiv
x_{\mathrm{def}}(\operatorname{Mag},b)\pmod{2^{\operatorname{DefLen}}}$.
At a common parity step the state difference is multiplied by an odd
number and divided by two. Induction forces all
$\operatorname{DefLen}$ prefix bits to agree. By `TRA-S57`, replay ends at

```math
T^{\operatorname{DefLen}}(x_{\mathrm{def}}(\operatorname{Mag},b'))
=\frac{3^{b-b'}-1}{2^{\operatorname{DefLen}}}
\in\begin{cases}(-1/3,0),&b'>b,\\(0,\infty),&b'<b.
\end{cases}
\tag{TRA-S58.2}
```

`TRA-S57a` excludes later zero arrival. Earlier arrival is impossible
because the replayed word ends in one. `TRA-S57` therefore excludes a
defect tail of any length at weight $b'$. Finally $3^2=1+8$ and
successive squaring give
$3^{2^{d-2}}\equiv1\pmod{2^d}$ for every $d\ge3$; $d=2$ also admits
exponent two. This proves the last line of (TRA-S58.1).

## TRA-S59. Carry-55 Has An All-Slack Failure Progression

**Status: Proved.** For every integer $j\ge1$,

```math
\begin{gathered}
4+64j\notin\operatorname{DefWeights}(5),\qquad m=5+192j,\\
\nexists H_{\mathrm{tail}}:\quad
|H_{\mathrm{tail}}|_1=m,\qquad
\rho(H_{\mathrm{tail}})=7\cdot3^m-2^{m-3}.
\end{gathered}
\tag{TRA-S59.1}
```

Nonexistence ranges over every finite binary word length and hence every
slack $\ell\ge1$ in the carry-55 interface.

**Proof.** The word $00110101$ has four ones, length eight and numerator
$4\cdot27+8\cdot9+32\cdot3+128=404=5\cdot3^4-1$.
Apply `TRA-S58`, whose step is $2^6=64$. By (TRA-S56.5), at
$m=5+192j$ the signed magnitude is five and even count is $4+64j$.
A proposed tail gives the isolated code $0^3H_{\mathrm{tail}}$, padded
with zeros if necessary. `TRA-S53` then requires the excluded defect
weight. Trailing zeros never change numerator, so dropping a proposed
tail's ending-in-one condition cannot avoid the exclusion.

**Discussion.** This is an analytic consequence of the displayed word
identity, not extrapolation from a finite search. It excludes only carry
55; it asserts neither eventual absence of all successes nor critical-row
realization of any member of this progression.

## TRA-S60. Every Defect-Weight Progression Has A Failure Subprogression

**Status: Proved.** For every $\operatorname{Mag},b_0,q\ge1$ there exist
$b_1,q_1\ge1$ such that

```math
\operatorname{AP}(b_1,q_1)\subseteq
\operatorname{AP}(b_0,q)\setminus\operatorname{DefWeights}(\operatorname{Mag}).
\tag{TRA-S60.1}
```

**Proof.** If the original progression has no successful weight, retain
it. Otherwise choose a successful weight $b_*$ there with tail length
$\operatorname{DefLen}$. Set
$q_1=\operatorname{lcm}(q,\operatorname{IsoStep}(\operatorname{DefLen}))$
and $b_1=b_*+q_1$. Every point of the new progression is in the original
one and is excluded by `TRA-S58`.

**Discussion.** The existence argument assumes no procedure for deciding
whether the original progression contains a success. It gives no density
estimate or search-time bound.

## TRA-S60a. Simultaneous Avoidance Of Finite Affine Defect Families

**Status: Proved.** Let a finite indexed family have integer parameters
$\operatorname{Mag}_i,\alpha_i\ge1$, $\beta_i\in\mathbb Z$.
On every positive-integer arithmetic progression of $t$ where
$\alpha_i t+\beta_i\ge1$ for all indices, there is an infinite arithmetic
subprogression on which

```math
\alpha_i t+\beta_i\notin\operatorname{DefWeights}(\operatorname{Mag}_i)
\qquad\text{for every index }i.
\tag{TRA-S60a.1}
```

**Proof.** On a current progression $t=t_0+qj$, its image for index $i$
is an arithmetic progression with step $\alpha_i q$. The construction
in `TRA-S60` either retains it or selects a subprogression with step a
multiple of $\alpha_i q$. Pulling this subprogression back therefore
gives an integer arithmetic subprogression of the current $t$ domain.
Apply this finitely many times. Each refinement preserves prior failures.

## TRA-S61. Finite Periodic Carry Sets Fail Simultaneously

**Status: Proved conditional on the stated eventual periodicity.** Let
$\operatorname{CarrySet}\subset\mathbb Z_{\ge2}$ be finite. Assume for
each of its members that the actual signed integer orbit
$T^m(-(\operatorname{Carry}+1))$ has a certified finite transient and
eventual period. Define isolated suffix admission by

```math
\operatorname{SuffixLengths}(\operatorname{Carry})
:=\{m\ge2:\exists\ell\ge1,\ H\in\{0,1\}^{m+\ell},\quad
|H|_1=m,\ \rho(H)=3^m(\operatorname{Carry}+1)-2^m\}.
\tag{TRA-S61.1}
```

Then every infinite arithmetic progression of integers $m\ge2$ contains
an infinite arithmetic subprogression $\operatorname{FailAP}$ with

```math
m\in\operatorname{FailAP}\Longrightarrow
m\notin\bigcup_{\operatorname{Carry}\in\operatorname{CarrySet}}
\operatorname{SuffixLengths}(\operatorname{Carry}).
\tag{TRA-S61.2}
```

**Proof.** Move beyond all certified transients. If an orbit reaches
$-1$, `TRA-S55` excludes its carry, since every carry here is at least two.
If no carries remain, retain that tail of the original progression.
Every other eventual period has an even step: an all-odd period of length
$d$ would satisfy $x+1=(3/2)^d(x+1)$, forcing $x=-1$.
Refine the input progression to step $Q$ divisible by every remaining
period, with starting point $m_0$. On $m=m_0+Qt$, the corresponding
magnitudes are constant positive integers and even counts are
$\alpha_{\operatorname{Carry}}t+\beta_{\operatorname{Carry}}$ with
$\alpha_{\operatorname{Carry}}\ge1$. Advance $m_0$ if needed to make
every even count positive. By `TRA-S53`, stripping or appending zeros
on the defect tail gives the exact equivalence

```math
\operatorname{ShEven}_m\ge1\Longrightarrow
\left(m\in\operatorname{SuffixLengths}(\operatorname{Carry})
\iff\operatorname{ShEven}_m\in
\operatorname{DefWeights}(\operatorname{ShMag}_m)\right).
\tag{TRA-S61.3}
```

`TRA-S60a` simultaneously excludes all the affine defect weights on a
subprogression of $t$; mapping back to $m$ proves (TRA-S61.2).

**Discussion.** This is suffix admission, not admission of a head or
physical carrier. The periodicity hypothesis concerns only the supplied
finite carry set, not all negative integer orbits. Arbitrary adaptive
selection from that set cannot authorize a suffix on the failure
subprogression; introducing new carries is outside this conclusion.

## TRA-S61a. Finite-State Authorization With Periodic Inputs

**Bound Result.** **Status: Proved under the stated machine model.**
Under `TRA-S61`, let a deterministic scanner have a finite state space,
a fixed initial state, time-homogeneous transition/output maps, and an
eventually periodic input sequence. At time $m$ it outputs either no
authorization or a member of $\operatorname{CarrySet}$. If soundness means

```math
\text{output at }m=\operatorname{Carry}\Longrightarrow
m\in\operatorname{SuffixLengths}(\operatorname{Carry}),
\quad\text{then}\quad
\#\{m:\text{output at }m\text{ is a carry}\}<\infty.
\tag{TRA-S61a.1}
```

**Proof.** Beyond the input transient, adjoining the input-period phase
to the scanner state gives a deterministic map of a finite set. The output
is eventually periodic. An infinite authorization set would contain an
infinite arithmetic progression, contradicted by (TRA-S61.2).

**Discussion.** The model includes scanning the certified periodic shadows
and their even counts modulo fixed integers. Bounded inputs alone need
not be eventually periodic. An arbitrary external input stream, unbounded
arithmetic registers or a defect-tail oracle is not covered.

## TRA-S62. Complete-Cone Limit For A Fixed Periodic Carry Repertoire

**Bound Result.** **Status: Proved under the finite-periodicity hypothesis
of TRA-S61, for unrestricted residue cones.** Fix an integer excursion
budget $b_{\mathrm{exc}}\ge1$ and its finite $\operatorname{CarrySet}$.
There is an infinite arithmetic progression $\operatorname{FailAP}$ such
that, for every

```math
m\in\operatorname{FailAP},\quad k\ge2,\quad k+2>b_{\mathrm{exc}},
\quad\ell\ge1,\quad\operatorname{Surp}\in\{0,1\},
\quad W=H_k^-1^m0^\ell,
\tag{TRA-S62.1}
```

there is no word $\widetilde W$ satisfying

```math
\begin{gathered}
\widetilde W\in\operatorname{UpFib}_{\operatorname{Surp}}(W),\qquad
W\prec_{\mathrm{in}}\widetilde W,\\
\#\operatorname{Exc}(W,\widetilde W)\le b_{\mathrm{exc}},\qquad
\operatorname{SufCarry}_m(\widetilde W)
\in\operatorname{CarrySet}\cup\{0,1\}.
\end{gathered}
\tag{TRA-S62.2}
```

The unrestricted cone nevertheless contains

```math
H_k^+1^m0^\ell\in\operatorname{UpFib}_{\operatorname{Surp}}(W),\qquad
\#\operatorname{Exc}(W,H_k^+1^m0^\ell)=k+2,
\quad H_k^+=(011)^k0100101.
\tag{TRA-S62.3}
```

**Proof.** `TRA-S47` applies to every word in the cone; `TRA-S61` excludes
its terminal carry if it belongs to $\operatorname{CarrySet}$. Carry zero
has the frozen suffix and carry one the shifted suffix by `TRA-S55`.
`TRA-S49` excludes carry one's ordered head. For carry zero, `TRA-S41`
leaves only the baseline head and $H_k^+$; the strict partner has $k+2$
excursions. Common odd suffixes and trailing zeros preserve that count
and multiply numerator difference by $3^m$, proving (TRA-S62.3).

**Discussion.** Intersecting with any prior cannot create a missing
escape, but it can remove the baseline or its displayed partner. No
canonical admission, positive-integer critical-window realization, target
closure or exclusion of carries outside the repertoire follows. The
statement is a limit on a specified escape method, not a row-exclusion
theorem or a runtime lower bound.

## TRA-S63. Exact Valuation Ladder And Minimal Defect Slack

**Bound Result.** **Status: Proved.** For integers
$\operatorname{Mag},b\ge1$, start with
$\operatorname{DefRem}_0=\operatorname{Mag}3^b-1$.
For $0\le i<b$, proceed only while $\operatorname{DefRem}_i>0$, defining

```math
\operatorname{OnePos}_i:=\nu_2(\operatorname{DefRem}_i),\qquad
\operatorname{DefRem}_{i+1}:=\operatorname{DefRem}_i
-2^{\operatorname{OnePos}_i}3^{b-1-i}.
\tag{TRA-S63.1}
```

Then

```math
b\in\operatorname{DefWeights}(\operatorname{Mag})
\iff
\left(\operatorname{DefRem}_i>0\quad(0\le i<b),\qquad
\operatorname{DefRem}_b=0\right).
\tag{TRA-S63.2}
```

In the successful case, the unique ending-in-one word
$H_{\mathrm{def}}(\operatorname{Mag},b)$ has one-positions
$\operatorname{OnePos}_0<\cdots<\operatorname{OnePos}_{b-1}$, and

```math
\begin{gathered}
\operatorname{DefLen}(\operatorname{Mag},b)
=\operatorname{OnePos}_{b-1}+1,\\
\{H:|H|_1=b,\ \rho(H)=\operatorname{Mag}3^b-1\}
=\{H_{\mathrm{def}}(\operatorname{Mag},b)0^j:j\in\mathbb Z_{\ge0}\}.
\end{gathered}
\tag{TRA-S63.3}
```

For any nonnegative carry, let $b=\operatorname{ShEven}_m\ge1$ and
$\operatorname{Mag}=\operatorname{ShMag}_m$, with $m\ge2$ and
$\ell\ge1$. Isolated suffix admission at this particular slack is exactly

```math
\begin{aligned}
&\exists H\in\{0,1\}^{m+\ell}:\quad |H|_1=m,\quad
\rho(H)=3^m(\operatorname{Carry}+1)-2^m\\
&\qquad\iff
b\in\operatorname{DefWeights}(\operatorname{Mag})
\ \land\ \ell\ge\operatorname{DefLen}(\operatorname{Mag},b).
\end{aligned}
\tag{TRA-S63.4}
```

The length on the right is evaluated only in the successful case.
If $\operatorname{ShEven}_m=0$, admission instead requires
$\operatorname{ShMag}_m=1$ and the defect tail is $0^\ell$.

**Proof.** For any solution with one-positions
$\operatorname{OnePos}_0<\cdots<\operatorname{OnePos}_{b-1}$, the residual
after its first $i$ one-contributions is

```math
\operatorname{DefRem}_i
=\sum_{j=i}^{b-1}2^{\operatorname{OnePos}_j}3^{b-1-j}.
\tag{TRA-S63.5}
```

The first term has uniquely smallest dyadic valuation, so the recursion
must recover its position. Residuals are positive until the last
contribution is removed. Conversely, write a positive residual as
$2^{\operatorname{OnePos}_i}v$ with $v$ odd. Its successor is
$2^{\operatorname{OnePos}_i}(v-3^{b-1-i})$; if positive, its valuation
is strictly larger. Successful positions therefore strictly increase,
and telescoping (TRA-S63.1) gives the required numerator. Determinism
proves uniqueness; all greater lengths append only zeros, proving
(TRA-S63.3). `TRA-S53` now gives (TRA-S63.4), since its defect word has
exactly length $\ell$. At zero even count the only weight-zero defect
word has numerator zero, so its required numerator is zero exactly at
magnitude one.

**Discussion.** This is an explicit valuation form of the existing exact
numerator decoder (`TRA-S38`), consistent with all-length uniqueness in
`TRA-S57`. It removes any length search for a fixed magnitude and weight.
It does not bound the growing-weight arithmetic, decide ordered-head
admission or discharge canonical, integer, critical-window or closing
conditions. Slack must still meet the exact minimum even before those
physical conditions are imposed.

## TRA-S64. A Late Carry-55 Tail And Uniform One-Excursion Bypass

**Bound Result.** **Status: Proved in unrestricted residue cones;
physical admission remains conditional.** Let $H_{\mathrm{def}}$ have
the following ordered one-position set and end at its last one:

```math
\begin{aligned}
\{&1,2,3,5,6,7,8,11,12,13,14,15,17,18,19,21,22,23,24,26,27,\\
&30,31,32,33,34,35,36,37,38,39,42,45,46,47,48,53,56,58,59,60,61,\\
&63,66,67,70,71,73,75,77,79\}.
\end{aligned}
\tag{TRA-S64.1}
```

Then

```math
\begin{gathered}
|H_{\mathrm{def}}|=80,\qquad |H_{\mathrm{def}}|_1=51,\\
\rho(H_{\mathrm{def}})=5\cdot3^{51}-1
=10768469815377788831553734,\\
H_{\mathrm{tail},146}:=(101)^{47}10\,H_{\mathrm{def}},\\
|H_{\mathrm{tail},146}|=223,\quad |H_{\mathrm{tail},146}|_1=146,\quad
\rho(H_{\mathrm{tail},146})=7\cdot3^{146}-2^{143},\\
\operatorname{TailLen}_{146}=223,\qquad \ell_{\min}=80.
\end{gathered}
\tag{TRA-S64.2}
```

Here $\ell_{\min}$ is the minimum slack for this isolated carry-55
suffix/head-lift construction, not for canonical or critical admission.
For every $k\ge2$, $\ell\ge80$ and
$\operatorname{Surp}\in\{0,1,2\}$, put

```math
\begin{aligned}
W&=H_k^-1^{146}0^\ell,\qquad H_k^-=(101)^k1001100,\\
\widetilde W
&=0^6(101)^{k-2}1001101111\,H_{\mathrm{tail},146}0^{\ell-80}.
\end{aligned}
\tag{TRA-S64.3}
```

These words satisfy

```math
\begin{gathered}
W\prec_{\mathrm{in}}\widetilde W,\qquad
\widetilde W\in\operatorname{UpFib}_{\operatorname{Surp}}(W),\qquad
\#\operatorname{Exc}(W,\widetilde W)=1,\\
\rho(\widetilde W)-\rho(W)=441\cdot3^{2k+149},\qquad
\operatorname{PreIn}_{\widetilde W}(x_*)
=\operatorname{PreIn}_{W}(x_*)-441.
\end{gathered}
\tag{TRA-S64.4}
```

**Proof.** Enumerate (TRA-S64.1) increasingly as
$\operatorname{OnePos}_0,\ldots,\operatorname{OnePos}_{50}$.
The defining finite sum
$\sum_{i=0}^{50}2^{\operatorname{OnePos}_i}3^{50-i}$ equals the integer
in (TRA-S64.2), which is $5\cdot3^{51}-1$. The last position is 79.
`TRA-S63` gives the unique minimal defect word and its length 80.
The signed prefix at length 146 is exactly $000(101)^{47}10$:
three halvings send $-56$ to $-7$, each $101$ returns to $-7$, and
$10$ sends it to $-5$. This prefix has 95 ones and 51 zeros.
`TRA-S53` joins it to the defect word to give an isolated code of
length 226, weight 146 and numerator $56\cdot3^{146}-2^{146}$.
Removing its first three zeros divides its numerator by eight and gives
the stated tail. It ends in one. Conversely every carry-55 code at this
length has this same signed prefix and the same minimal defect tail, so
the lengths and minimum slack are exact. Apply `TRA-S56` with
$U_0=2k+3$ and $m=146$ to obtain (TRA-S64.3)–(TRA-S64.4).

**Discussion.** This explicit algebraic witness rules out absence of all
carry-55 successes beyond $m=128$. It proves neither infinitely many
successful suffix lengths nor failure of eventual absence after some
larger threshold. It is compatible with the all-slack failure progression
$m=5+192j$, $j\ge1$, in `TRA-S59` and the finite-repertoire limit
`TRA-S62`. No canonical admission, critical-window survivor, closing
entrance match or whole-row exclusion is asserted.

## Canonical Dense-History Admission Context

`TRA-S65`–`TRA-S67` retain the positive coprime row (TRA-SC.1), and put

```math
\begin{gathered}
k\ge1,\quad m\ge2,\quad\ell\ge1,\quad
W=H_k^-1^m0^\ell,\quad H_k^-=(101)^k1001100,\\
N=3k+7+m+\ell<n,\quad U=2k+m+3,\quad q=n-N,\quad
V=\left\lfloor\frac{2^{n-u}(3^u-2^u)}D\right\rfloor.
\end{gathered}
\tag{TRA-SC.19}
```

The component $Q$ has length $q$ and weight $u-U$. A word prefix $P$
is canonical-legal on this row when
$n|P_{[0,t)}|_1-ut\ge0$ at every $0\le t\le|P|$.
For any nonzero-weight binary word $H$, let $p_i(H)$ be its zero-based
ordered one-positions and define the local geometric quantity

```math
\operatorname{Need}_H(n/u)
 :=\max\bigl(0,\max_{0\le i<|H|_1}\{p_i(H)-(n/u)i\}\bigr).
\tag{TRA-SC.20}
```

Trailing zeros do not change this quantity. Geometric canonical admission,
actual parity/integer histories, first-critical type, transcript properness
and exact closing equality remain separate conditions.

## TRA-S65. Exact Canonical Slack Of A Dense Odd-Suffix History

**Bound Result.** **Status: Proved.** If $Q$ is canonical-legal as a row
prefix, then

```math
\begin{gathered}
\operatorname{Need}_W(n/u)
=\max\{2-n/u,\ 3k+7-(2k+3)n/u\},\\
QW\text{ is canonical-legal}
\iff \ell\ge\operatorname{SlackNeed}_{n,u}(k,m),\\
\operatorname{SlackNeed}_{n,u}(k,m)
:=\left\lceil
(n/u-1)m+\max\{0,(2n/u-3)k+2n/u-5\}
\right\rceil.
\end{gathered}
\tag{TRA-S65.1}
```

This threshold is geometric only; it does not impose a defect-tail minimum.

**Proof.** Write $x=n/u$ locally, so $3/2<\lambda_3<x<2$.
At the start of $H$, the available normalized height is
$n|Q|_1/u-q=N-xU$. Between successive one-positions, the full-prefix
height is smallest immediately before the next one; after the last one
it decreases to zero. Therefore, for any same-composition hidden word $H$,

```math
QH\text{ is canonical-legal}
\iff N-xU\ge\operatorname{Need}_H(x).
\tag{TRA-S65.2}
```

In the repeated $101$ blocks, the two position contributions are
$i(3-2x)$ and $2-x+i(3-2x)$ for $0\le i<k$, maximized by $2-x$.
The connector's remaining ones are dominated by the first suffix one:
its value is $3k+7-(2k+3)x$, exceeding the connector's penultimate
candidate $3k+3-(2k+1)x$ by $4-2x>0$.
The successive suffix contributions decrease by $x-1>0$.
These exhaust all positions and prove the first formula. Substitute it
and $N=3k+7+m+\ell$ in (TRA-S65.2), then take the integer ceiling,
to obtain (TRA-S65.1).

## TRA-S66. Canonical Rooting Fixes Slack By Exact Valuation

**Status: Proved for actual positive dense histories.** Suppose $W$ is
the actual hidden parity word ending at $x_*>0$ and
$Q=\operatorname{Word}_q(x_*)$. Use the positive integers $j,b$ from
(TRA-S52.2). If $QW$ is canonical-legal, then

```math
\begin{gathered}
3^{2k+2}j-2^{m+5}b=1,\qquad
x_*=(3^{m+1}b-1)/2^\ell\in2\mathbb Z+1,\\
\ell=\nu_2(3^{m+1}b-1)
\ge\operatorname{SlackNeed}_{n,u}(k,m).
\end{gathered}
\tag{TRA-S66.1}
```

**Bound Result.** Define the integer peak caps

```math
\begin{aligned}
\operatorname{JCap}&:=\left\lfloor\frac{V+10}{6\cdot9^k}\right\rfloor,\\
\operatorname{BCap}&:=\min\left\{
\left\lfloor\frac{V+1}{3^{m+1}}\right\rfloor,
\left\lfloor\frac{3^{2k+2}\operatorname{JCap}-1}{2^{m+5}}\right\rfloor
\right\}.
\end{aligned}
\tag{TRA-S66.2}
```

For fixed $k,m,\ell,V$, actual positive hidden histories with an odd
terminal and all hidden states at most $V$ are exactly parametrized by

```math
\begin{gathered}
1\le b\le\operatorname{BCap},\\
b\equiv-2^{-(m+5)}\pmod{3^{2k+2}},\qquad
b\equiv(1+2^\ell)3^{-(m+1)}\pmod{2^{\ell+1}}.
\end{gathered}
\tag{TRA-S66.3}
```

Thus they form one possibly empty bounded progression of step
$3^{2k+2}2^{\ell+1}$. No fixed $(k,m,b)$ can represent two different
canonical-root slacks.

For fixed surplus zero or one, any unbounded sequence also satisfying the
joint critical/component windows of `TRA-S52a` consequently obeys

```math
\nu_2(3^{m+1}b-1)=\ell=\Omega(n).
\tag{TRA-S66.4}
```

**Proof.** A nonempty canonical word begins in one, since a first zero
would have prefix height $-u<0$. Because $q>0$ and $Q$ is actual, $x_*$
is odd. The terminal equation gives the exact valuation, and `TRA-S65`
gives the lower threshold. The first congruence in (TRA-S66.3) is exactly
integrality of positive $j$ in (TRA-S66.1). The second is equivalent to
$(3^{m+1}b-1)/2^\ell$ being an odd integer. CRT gives the displayed step.

Conversely those congruences produce positive integers $j,x_*$ and the
positive entrance $2^{3k+2}j-7$. Substituting the dense numerator in the
affine terminal equation, or using the backward argument of `TRA-S12`,
recovers the entire actual parity history. Its exact maximum is

```math
\max_{0\le i\le N}T^i(2^{3k+2}j-7)
=\max\{6\cdot9^k j-10,\ 3^{m+1}b-1\}.
\tag{TRA-S66.5}
```

The first term is the core maximum from `TRA-S43`; positive odd steps
then increase the state through the suffix, and trailing zeros decrease it.
The two peak inequalities are exactly (TRA-S66.2), proving the progression
claim. Finally `TRA-S52a` and `CC-R11` give
$n<C_1\ell+C_2\log_2n+C_3$ with fixed positive constants, uniformly for
the two surpluses. For sufficiently large $n$ its logarithmic term is at
most $n/2$, so $\ell>n/(2C_1)$, proving (TRA-S66.4).

**Discussion.** The progression and geometric threshold do not establish
canonical legality of $Q$, its required weight/critical type, component
windows, transcript properness or closure. The linear valuation is a
necessary arithmetic restriction, not a bound on its first positive CRT
representative or a claim of sparse density. Enumerating $b$ instead of
slack may cost more; no uniform speedup is asserted.

## TRA-S67. Uniform Canonical Penalty Of The Specified Carry-55 Head

**Bound Result.** **Status: Proved for the TRA-S56 replacement head.**
Let $k\ge2$, $m\ge4$, and suppose a tail satisfies (TRA-S56.2).
Use the resulting same-composition $\widetilde W$ with head
$0^6(101)^{k-2}1001101111$, and write $x=n/u$ locally. Then

```math
\operatorname{Need}_{\widetilde W}(x)-\operatorname{Need}_{W}(x)
\ge
\begin{cases}
\min\{7,6x-4\},&k=2,\\
\min\{6,6x-4\},&k\ge3
\end{cases}
>5.
\tag{TRA-S67.1}
```

In particular, if a compatible canonical prefix $Q$ makes
$Q\widetilde W$ canonical-legal, then

```math
\ell\ge\operatorname{SlackNeed}_{n,u}(k,m)+5.
\tag{TRA-S67.2}
```

Hence any admitted baseline with
$\operatorname{SlackNeed}_{n,u}(k,m)\le\ell
\le\operatorname{SlackNeed}_{n,u}(k,m)+4$ rejects this specified
replacement, regardless of its tail's arithmetic success.

**Proof.** For $k=2$, the replacement head has a one at position nine
of ordinal one, giving $9-x$ in its envelope. Compared with the baseline's
two terms $2-x$ and $13-7x$, the gains are respectively seven and $6x-4$.
For $k\ge3$, its one at position eight of ordinal one gives $8-x$;
its one at position $3k+3$ of ordinal $2k-3$ gives
$3k+3-(2k-3)x$. These exceed the paired baseline terms by six and
$6x-4$. The maximum of the two replacement contributions therefore
exceeds the baseline maximum by at least their smaller gain. Tail ones
can only increase that envelope. Since $x>\lambda_3>3/2$, both bounds
are strictly greater than five. Apply (TRA-S65.2) and
$\lceil a+d\rceil-\lceil a\rceil\ge5$ for $d>5$ to obtain (TRA-S67.2).

**Discussion.** The threshold is relative to the untruncated geometric
baseline threshold. If one additionally restricts baseline slack to be
at least the chosen tail's minimum, the difference between those clipped
thresholds can be less than five. This does not contradict the earlier
finite transfer counts. The statement neither produces such a physical
baseline nor excludes it, another head at carry 55, another carry, or
the rest of its incoming cone.

## Canonical Carry-Fiber Repair Context

`TRA-S68`–`TRA-S72` retain (TRA-SC.1), the numerator convention (TRA-SC.2),
and the canonical language of (TRA-SC.19)–(TRA-SC.20). They replace the
three-root setup (TRA-SC.3)–(TRA-SC.5) by one fixed component $Q$:

```math
\begin{gathered}
q=|Q|=n-N>0,\quad B_Q=|Q|_1=u-U,\quad
\operatorname{RowRatio}:=n/u\in(\lambda_3,2),\\
\operatorname{Headroom}(Q):=\operatorname{RowRatio}B_Q-q
=N-\operatorname{RowRatio}U,\quad
\operatorname{Surp}\in\mathbb Z_{\ge0}.
\end{gathered}
\tag{TRA-SC.21}
```

Assume $Q$ is canonical-legal whenever its canonical admission is invoked.
Write $p_i(H)$ for the zero-based one-positions from (TRA-SC.20).
The component carrier is the `TRA-S12` carrier, when applicable, with its
unchanged physical prior and hidden congruence

```math
\rho(H)\equiv\operatorname{HidRes}\pmod{3^{U+\operatorname{Surp}}},
\qquad |H|=N,\quad |H|_1=U.
\tag{TRA-SC.22}
```

**Imported proved:** (TRA-S65.2) gives canonical admission iff
$\operatorname{Need}_H(\operatorname{RowRatio})\le\operatorname{Headroom}(Q)$.
`TRA-S12` gives positive actual integer prehistories from a positive terminal
and the required divisibility; `TRA-S15` gives their pointwise incoming order.
`TRA-S56` supplies the carry-55 tail and audited head, and `TRA-S66` already
supplies odd-root valuation and its two CRT conditions. No minimum-state root,
properness, or closure is inferred from these imports. The full target is still

```math
\rho(QH)-Dx_*
=2^q3^U\bigl(T_Q(x_*)-\operatorname{PreIn}_H(x_*)\bigr).
\tag{TRA-SC.23}
```

All descriptive operators below are family-local. In particular, a block's
untransported exchange is $\operatorname{LocGap}$ from (TRA-SC.11), not its
context-dependent $\operatorname{Exch}$.

## TRA-S68. Canonically Cheaper Heads In The Carry-55 Fiber

**Bound Result.** **Status: Proved; physical admission is conditional.**
Let $k\ge3$, $m\ge4$, and let $H_{\mathrm{tail},m}$ satisfy (TRA-S56.2).
Put $U=2k+3+m$, $N=3k+7+m+\ell$, and
$\operatorname{Pad}:=\ell-(\operatorname{TailLen}_m+3-m)\ge0$. Define

```math
\begin{aligned}
W&=(101)^k1001100\,1^m0^\ell,\\
W^{[2]}&=0^6(101)^{k-2}1001101111\,H_{\mathrm{tail},m}0^{\operatorname{Pad}},\\
W^{[0]}&=101000000(101)^{k-3}1001101111\,H_{\mathrm{tail},m}0^{\operatorname{Pad}},\\
W^{[1]}&=010000100(101)^{k-3}1001101111\,H_{\mathrm{tail},m}0^{\operatorname{Pad}}.
\end{aligned}
\tag{TRA-S68.1}
```

The fixed labels $[0],[1],[2]$ denote maximal preserved surplus, not
observation or sheet indices. All words have length $N$ and weight $U$;
all replacements retain $(\operatorname{Room},\operatorname{SufCarry}_m)=(3,55)$.

```math
\begin{gathered}
\rho(W^{[0]})-\rho(W)=392\,3^U,\quad
\rho(W^{[1]})-\rho(W)=399\,3^U,\quad
\rho(W^{[2]})-\rho(W)=441\,3^U,\\
W\prec_{\mathrm{in}}W^{[0]}\prec_{\mathrm{in}}W^{[2]},\qquad
W\prec_{\mathrm{in}}W^{[1]}\prec_{\mathrm{in}}W^{[2]},\\
\#\operatorname{Exc}(W,W^{[0]})=1,\qquad
\#\operatorname{Exc}(W,W^{[1]})=2,\\
W^{[s]}\text{ preserves (TRA-SC.22)}
\iff \operatorname{Surp}\le s\qquad(s\in\{0,1,2\}).
\end{gathered}
\tag{TRA-S68.2}
```

Here the baseline is assumed to satisfy (TRA-SC.22). If it is an actual
positive integer history ending at $x_*>0$, each replacement is also such
a history (even before imposing the extra surplus digits), and

```math
\operatorname{PreIn}_{W^{[s]}}(x_*)
=\operatorname{PreIn}_W(x_*)-(392,399,441)_s,\qquad
1\le\operatorname{PreState}_{W^{[s]},j}(x_*)
\le\operatorname{PreState}_{W,j}(x_*)\quad(0\le j\le N).
\tag{TRA-S68.3}
```

**Proof.** Only the first two ones of $W^{[2]}$ move. Their pairs are
$(6,8)$, $(0,2)$ and $(1,6)$, respectively; all later positions agree.
The corresponding contributions are $3^{U-2}$ times $448$, $7$ and $70$.
Subtracting $49\,3^U$ and $42\,3^U$ from (TRA-S56.3) proves the increments.
Their exact ternary valuations after division by $3^U$ are $0,1,2$.
The final $m$ one-positions and their suffix carry are unchanged.

Every replacement one-position is at least its baseline position; the new
pairs are coordinatewise at most $(6,8)$, proving incoming order. For
$W^{[0]}$, the first three bits agree with the baseline, after which the
prefix-one deficit is positive until the inherited final reunion.
For $W^{[1]}$, the deficit is positive at prefix length one, zero at two,
and positive again at three. At length nine it equals the audited head's
deficit and thereafter follows that head's single unreunited excursion.
Thus the counts are one and two. Numerator divisibility modulo $3^U$ and
the backward positive-integer argument of `TRA-S12` give actual positive
histories; `TRA-S15` gives (TRA-S68.3). The observed $Q$ is unchanged.

**Discussion.** An inherited upper state window needs no further estimate.
Canonical admission and every other predicate in the retained physical prior
must still hold. The entrance decrement does not preserve (TRA-SC.23)'s zero.

## TRA-S69. Exact Removal Of The Initial Canonical Facet

**Bound Result.** **Status: Proved.** On the word family (TRA-S68.1), define
for the local real argument $x\in(3/2,2)$

```math
\operatorname{Need}_{\ge2}(x)
:=\max\bigl(0,\max_{2\le i<U}\{p_i(W^{[2]})-xi\}\bigr).
\tag{TRA-S69.1}
```

Then, uniformly over every admitted tail and $k\ge3$,

```math
\begin{aligned}
\operatorname{Need}_{W^{[2]}}(x)&=\max\{8-x,\operatorname{Need}_{\ge2}(x)\},\\
\operatorname{Need}_{W^{[0]}}(x)&=\operatorname{Need}_{\ge2}(x),\\
\operatorname{Need}_{W^{[1]}}(x)&=\operatorname{Need}_{\ge2}(x).
\end{aligned}
\tag{TRA-S69.2}
```

Consequently, at $x=\operatorname{RowRatio}$,

```math
\operatorname{Need}_{\ge2}(x)\le\operatorname{Headroom}(Q)<8-x
\Longrightarrow
QW^{[0]},QW^{[1]}\text{ canonical-legal},\quad
QW^{[2]}\text{ not canonical-legal}.
\tag{TRA-S69.3}
```

**Proof.** The first-two maxima are $8-x$, $\max(0,2-x)$ and
$\max(1,6-x)$. The common third position is nine, hence
$\operatorname{Need}_{\ge2}(x)\ge9-2x$, strictly greater than the latter
two maxima for $3/2<x<2$. Apply (TRA-S65.2).

**Discussion.** No realization of (TRA-S69.3)'s headroom interval is claimed.
Later head and tail facets remain. At minimum padding, the replacement ends
in one, so its final one contributes $N-1-x(U-1)=\operatorname{Headroom}(Q)+x-1$;
for $U>2$ this is retained in $\operatorname{Need}_{\ge2}$ and rejects it.
This does not contradict `TRA-S67`, which concerns the specified old head.

## TRA-S69a. Exact Two-Position Ternary Precision Frontier

**Bound Result.** **Status: Proved by finite modular identities.** Keep all
positions after the first two in (TRA-S68.1) fixed. In the rectangle
$0\le p_0\le6$, $2\le p_1\le8$, $p_0<p_1$, preserving the residue of
$W^{[2]}$ at surplus $\operatorname{Surp}\in\{0,1,2\}$ is equivalent to

```math
3\,2^{p_0}+2^{p_1}\equiv448\pmod{3^{\operatorname{Surp}+2}}.
\tag{TRA-S69a.1}
```

The complete solution sets are

```math
\begin{array}{c|l}
\operatorname{Surp}& (p_0,p_1)\\\hline
0&(0,2),(0,8),(1,6),(2,8),(3,6),(4,8),(5,6),(6,8)\\
1&(0,8),(1,6),(6,8)\\
2&(6,8).
\end{array}
\tag{TRA-S69a.2}
```

**Proof.** Cancelling $3^{U-2}$ proves (TRA-S69a.1).
Modulo nine, even $p_0$ requires $p_1\in\{2,8\}$ and odd $p_0$
requires $p_1=6$; strict ordering gives the first row. The eight exact
values in its displayed order are $7,259,70,268,88,304,160,448$.
Their residues modulo 27 retain precisely $259,70,448$; modulo 81 only
$448$ agrees with the target. This proves completeness without a search.
At surplus one, $(0,8)$ retains the $8-x$ facet, while $(1,6)$ removes
it by `TRA-S69`. At surplus two no nontrivial correction in this rectangle
exists. This is not a classification of the complete head fiber.

## TRA-S70. Integral Padding Rotation And Full-Determinant Transport

**Status: Proved.** This result requires no carry-55 tail and overrides the
fixed-$Q$ assumption. Fix $n,u,k,m$ in the dense-history domain, and positive
integer lifts $\operatorname{CoreLift},\operatorname{TailLift}$ satisfying

```math
\begin{gathered}
3^{2k+2}\operatorname{CoreLift}-2^{m+5}\operatorname{TailLift}=1,\\
\operatorname{TailNum}:=3^{m+1}\operatorname{TailLift}-1,\quad
\ell_{\mathrm{odd}}:=\nu_2(\operatorname{TailNum})\ge1,\quad
N_*:=3k+7+m,\quad U:=2k+3+m<u,\\
x_\ell:=\operatorname{TailNum}/2^\ell,\quad
q_\ell:=n-N_*-\ell,\quad
Q_\ell:=\operatorname{Word}_{q_\ell}(x_\ell)\quad(q_\ell\ge0).
\end{gathered}
\tag{TRA-S70.1}
```

Only paddings $1\le\ell\le\ell_{\mathrm{odd}}$ with $q_\ell\ge0$ are
available. If $q_{\ell_{\mathrm{odd}}}\le0$, each available $Q_\ell$
has weight zero and cannot have required weight $u-U>0$.
If $q_{\ell_{\mathrm{odd}}}>0$, all these paddings satisfy

```math
\begin{gathered}
x_\ell=2^{\ell_{\mathrm{odd}}-\ell}x_{\ell_{\mathrm{odd}}},\qquad
Q_\ell=0^{\ell_{\mathrm{odd}}-\ell}Q_{\ell_{\mathrm{odd}}},\\
|Q_\ell|_1=|Q_{\ell_{\mathrm{odd}}}|_1,\qquad
T_{Q_\ell}(x_\ell)=T_{Q_{\ell_{\mathrm{odd}}}}(x_{\ell_{\mathrm{odd}}}),\\
w_\ell:=Q_\ell H_k^-1^m0^\ell,\qquad
w_\ell\text{ canonical-legal}\Longrightarrow\ell=\ell_{\mathrm{odd}},\\
\rho(w_\ell)=2^{\ell_{\mathrm{odd}}-\ell}\rho(w_{\ell_{\mathrm{odd}}}),\\
\rho(w_\ell)-Dx_\ell
=2^{\ell_{\mathrm{odd}}-\ell}
\bigl(\rho(w_{\ell_{\mathrm{odd}}})-Dx_{\ell_{\mathrm{odd}}}\bigr).
\end{gathered}
\tag{TRA-S70.2}
```

The union of component and incoming-hidden states is the same for every
padding, hence its test against any common window $[1,V]$ is identical.
Canonicality is asserted only as a necessary condition, not a converse.

**Proof.** The terminal at $\ell_{\mathrm{odd}}$ is odd. Its earlier
terminals have exactly $\ell_{\mathrm{odd}}-\ell$ forced initial halvings,
and $q_\ell=q_{\ell_{\mathrm{odd}}}+\ell_{\mathrm{odd}}-\ell$.
If the first summand is nonpositive, each available prefix ends within that
zero run. Otherwise the prefix identity and equal exits follow. The incoming
history has entrance $2^{3k+2}\operatorname{CoreLift}-7$ independent of
padding; the longer hidden history adds exactly those same halvings. Moving
that segment across the cut preserves the union of tested states. A nonempty
canonical word cannot begin with zero, proving the necessary padding choice.
Finally, if $w_\ell=0^dZ$, then $w_{\ell_{\mathrm{odd}}}=Z0^d$ and
(TRA-SC.2) gives $\rho(0^dZ)=2^d\rho(Z)$, $\rho(Z0^d)=\rho(Z)$.
The final identity follows from the terminal scaling.

**Discussion.** This does not preserve first-critical observation type or a
fixed physical prior across paddings. The exact-padding arithmetic conditions
are already (TRA-S66.3), with $b=\operatorname{TailLift}$:
$b\equiv(1+2^\ell)3^{-(m+1)}\pmod{2^{\ell+1}}$ and
$b\equiv-2^{-(m+5)}\pmod{3^{2k+2}}$. Increasing canonical padding changes
the required lift class; it is not a change to the same integer history.

## TRA-S71. Headroom And Precision Budget For A Translated Splice

**Bound Result.** **Status: Proved for a fixed equal-composition splice.**
Let $B\prec_{\mathrm{in}}B'$ have equal length and weight
$\operatorname{BlockOnes}>0$. In hidden words $PBC$ and $PB'C$, with a
common exterior, put

```math
\begin{gathered}
\operatorname{LocGap}(B,B'):=
\frac{\rho(B')-\rho(B)}{3^{\operatorname{BlockOnes}}}>0,\\
\operatorname{Exch}(P;B,B'):=2^{|P|}3^{-|P|_1}\operatorname{LocGap}(B,B'),\\
\operatorname{Prec}(P):=\nu_3(\operatorname{LocGap}(B,B'))
-\operatorname{Surp}-|P|_1,\\
\operatorname{Headroom}(Q;P):=\operatorname{Headroom}(Q)
+\operatorname{RowRatio}|P|_1-|P|.
\end{gathered}
\tag{TRA-S71.1}
```

The valuation is the usual rational valuation. Carrier-residue preservation
is equivalent to $\operatorname{Prec}(P)\ge0$, and

```math
\begin{aligned}
\operatorname{Headroom}(Q;P)
+(\operatorname{RowRatio}-1)\operatorname{Prec}(P)
={}&\operatorname{Headroom}(Q)\\
&+(\operatorname{RowRatio}-1)
\bigl(\nu_3(\operatorname{LocGap}(B,B'))-\operatorname{Surp}\bigr)-|P|_0.
\end{aligned}
\tag{TRA-S71.2}
```

Consequently a necessary condition for any canonical, carrier-preserving
placement of this fixed splice is

```math
\operatorname{Need}_{B'}(\operatorname{RowRatio})
\le\operatorname{Headroom}(Q)
+(\operatorname{RowRatio}-1)
\bigl(\nu_3(\operatorname{LocGap}(B,B'))-\operatorname{Surp}\bigr).
\tag{TRA-S71.3}
```

For the audited block exchange with $\operatorname{LocGap}=441$, a prefix
$P=(101)^{\ell_P}$, $\ell_P\in\mathbb Z_{\ge0}$, therefore requires

```math
2\ell_P+\operatorname{Surp}\le2.
\tag{TRA-S71.4}
```

**Proof.** Concatenation cancels the weight of $C$ in the normalized
numerator difference, giving $\operatorname{Exch}$ exactly as in `TRA-S21`.
Its ternary valuation gives the precision criterion. Substitute (TRA-S71.1)
and use $|P|=|P|_1+|P|_0$ to prove the identity. Canonicality requires both
nonnegative splice-entry height and its one-position demands to fit within
$\operatorname{Headroom}(Q;P)$. Dropping the nonnegative precision and
zero-count terms proves (TRA-S71.3), since $\operatorname{RowRatio}>1$.
Finally $\nu_3(441)=2$ and $|(101)^{\ell_P}|_1=2\ell_P$.

**Discussion.** A one-bit odd extension gains $\operatorname{RowRatio}-1$
headroom and spends one precision unit; a zero extension loses one headroom
unit. The exclusion covers translation of the same splice through arbitrary
common contexts, not head redesign, compensated exchanges or rerooting.
In particular $(8/9)441=392$, whereas the redesigned surplus-one head has
$392+7=399$; the translation obstruction cannot exclude that redesign.

## TRA-S72. Conditional Canonical Escape And Proper Ambiguity

**Bound Result.** **Status: Proved conditional on the declared physical prior.**
In (TRA-S68.1), assume $QW$ belongs to the `TRA-S12` carrier, is
canonical-legal, and its actual positive hidden and component histories
satisfy $[1,V]$. If

```math
\operatorname{Surp}\le1,\qquad
\operatorname{Need}_{\ge2}(\operatorname{RowRatio})
\le\operatorname{Headroom}(Q),\qquad
QW^{[1]}\in\Omega_{j_0},
\tag{TRA-S72.1}
```

then $QW^{[1]}$ is in the same physical carrier, is canonical-legal, has
exactly two excursions above $W$, and inherits the whole upper window.
Moreover,

```math
\rho(QW^{[1]})-\rho(QW)=2^q399\,3^U,\qquad
D\nmid399\Longrightarrow
\operatorname{Proper}(\mathcal C_\tau).
\tag{TRA-S72.2}
```

**Proof.** `TRA-S68` supplies the residue and ordered integer histories;
`TRA-S69` supplies canonicality. The stated prior then gives exact carrier
membership by `TRA-S12`. Concatenation proves the numerator increment.
Since $\gcd(D,6)=1$, the nondivisibility condition separates the two rooted
phases. Both words are canonical, so uniqueness of the coprime canonical
section also separates their necklaces and their canonical phases. They
therefore witness both clauses of (TRA-SC.6).

**Discussion.** Neither a baseline satisfying these hypotheses nor a zero
completion is established. The increment changes the closing equation
(TRA-SC.23). These corrections retain carry 55 and cannot repair its
all-slack failure lengths from `TRA-S59`, including $m=197$.

## TRA-S73. Four-Position Repair At Surplus Two

**Bound Result.** **Status: Proved; physical admission is conditional.**
In the canonical carry-fiber context (TRA-SC.21)–(TRA-SC.23), retain the
tail and padding hypotheses of `TRA-S68`, now with $k\ge4$. Set

```math
\begin{gathered}
W^{\mathrm c}:=000101001100(101)^{k-4}1001101111
H_{\mathrm{tail},m}0^{\operatorname{Pad}},\\
\operatorname{Need}_{\ge4}(x):=
\max\bigl(0,\max_{4\le i<U}\{p_i(W^{[2]})-xi\}\bigr),
\qquad 3/2<x<2.
\end{gathered}
\tag{TRA-S73.1}
```

Then $|W^{\mathrm c}|=N$, $|W^{\mathrm c}|_1=U$, its suffix interface
remains $(3,55)$, and

```math
\begin{gathered}
W\prec_{\mathrm{in}}W^{\mathrm c}\prec_{\mathrm{in}}W^{[2]},
\qquad \#\operatorname{Exc}(W,W^{\mathrm c})=1,\\
\rho(W^{\mathrm c})-\rho(W)=369\,3^U,
\qquad \nu_3(369)=2,\\
W^{\mathrm c}\text{ preserves (TRA-SC.22)}
\iff\operatorname{Surp}\le2,\\
\operatorname{Need}_{W^{[2]}}(x)
=\max\{8-x,\operatorname{Need}_{\ge4}(x)\},\qquad
\operatorname{Need}_{W^{\mathrm c}}(x)
=\max\{8-2x,\operatorname{Need}_{\ge4}(x)\}.
\end{gathered}
\tag{TRA-S73.2}
```

Residue preservation assumes the baseline satisfies (TRA-SC.22). For an
actual positive integer baseline ending at $x_*>0$,

```math
\operatorname{PreIn}_{W^{\mathrm c}}(x_*)
=\operatorname{PreIn}_{W}(x_*)-369,\qquad
1\le\operatorname{PreState}_{W^{\mathrm c},j}(x_*)
\le\operatorname{PreState}_{W,j}(x_*)\quad(0\le j\le N).
\tag{TRA-S73.3}
```

**Proof.** The first four one-positions change from $(6,8,9,11)$ to
$(3,5,8,9)$; all later positions agree. Their numerator contributions are
$3^{U-4}$ times

```math
\begin{aligned}
27\cdot64+9\cdot256+3\cdot512+2048&=7616,\\
27\cdot8+9\cdot32+3\cdot256+512&=1784,\\
1784-7616&=-72\cdot3^4,\qquad441-72=369=9\cdot41.
\end{aligned}
\tag{TRA-S73.4}
```

Use (TRA-S68.2). Each new position lies between its baseline and old
position. On prefix lengths one through twelve the baseline's one-count
exceeds the new word's; at length twelve the new and old counts agree.
Thereafter their words coincide, so the old single excursion gives the
stated excursion count. `TRA-S12` and `TRA-S15` give (TRA-S73.3).

The first-four demand maxima, including zero, are respectively $8-x$ and
$8-2x$ for $3/2<x<2$. Combining them with the unchanged later positions
proves the two envelope identities.

**Discussion.** This does not contradict the two-position rigidity of
`TRA-S69a`. Canonicality still requires the full envelope to fit
$\operatorname{Headroom}(Q)$; original-prior membership remains separate.
No optimum over larger head domains, physical baseline realization, closure,
or repair of the forbidden carry-55 tails is claimed.

## TRA-S74. Complete Fixed-Carry Head Reduction

**Bound Result.** **Status: Proved.** This result is word-arithmetic and
does not require a realized row. Let $k\ge2$, $N_0=3k+7$, $U_0=2k+3$,
and define the family-local target and head class

```math
\begin{gathered}
\operatorname{HeadTarget}_k:=\rho(H_k^-)-55\,2^{N_0}
=189\,9^k-7180\,8^k,\\
\mathscr H_{k,\operatorname{Surp}}:=
\left\{P\in\{0,1\}^{N_0+3}: |P|_1=U_0,\quad
p_i(P)\ge p_i(H_k^-)\ (0\le i<U_0),\quad
\rho(P)\equiv\operatorname{HeadTarget}_k
\pmod{3^{U_0+\operatorname{Surp}}}\right\},\qquad
\operatorname{Surp}\in\mathbb Z_{\ge0}.
\end{gathered}
\tag{TRA-S74.1}
```

For any tail and padding satisfying (TRA-S56.2), set
$W(P)=PH_{\mathrm{tail},m}0^{\ell-(\operatorname{TailLen}_m+3-m)}$ and
$W=H_k^-1^m0^\ell$. Then

```math
\begin{gathered}
P\in\mathscr H_{k,\operatorname{Surp}}
\iff W\prec_{\mathrm{in}}W(P),\quad
\rho(W(P))\equiv\rho(W)\pmod{3^{U_0+m+\operatorname{Surp}}},\\
\rho(W(P))-\rho(W)=3^{U_0+m}\operatorname{Gap}(P),\qquad
\operatorname{Gap}(P):=
\frac{\rho(P)-\operatorname{HeadTarget}_k}{3^{U_0}}
\in3^{\operatorname{Surp}}\mathbb Z_{>0}.
\end{gathered}
\tag{TRA-S74.2}
```

The equivalence ranges over heads of the stated length and weight. The
class is independent of $m$ and the chosen admitted tail. It is exhausted
by decoding the progression

```math
\begin{gathered}
v\equiv\operatorname{HeadTarget}_k\pmod{3^{U_0+\operatorname{Surp}}},\qquad
\rho(H_k^-)\le v\le 2^{k+7}(3^{U_0}-2^{U_0}),\\
\#\{\text{candidate }v\}\le
\left\lceil\frac{2^{k+7}}{3^{\operatorname{Surp}}}\right\rceil.
\end{gathered}
\tag{TRA-S74.3}
```

Each candidate decodes to at most one head; retain only exact length/weight,
numerator and one-position matches.

**Proof.** Concatenation and the tail identity give
$\rho(W(P))-\rho(W)=3^m(\rho(P)-\rho(H_k^-)+55\,2^{N_0})$.
The replacement tail's $i$th one is at least $N_0+3+i$, whereas the
baseline's is at $N_0+i$. Hence incoming order is equivalent to the stated
head inequalities and is strict. They also give
$\rho(P)\ge\rho(H_k^-)$, proving positivity of the gap. This proves
(TRA-S74.2).

The largest head numerator occurs at the last $U_0$ positions and equals
the upper endpoint in (TRA-S74.3). The interval width is strictly smaller
than $2^{k+7}3^{U_0}$, giving the candidate bound. To decode a numerator
with remaining weight $v_1>0$, its parity forces the next bit: if odd,
subtract $3^{v_1-1}$, decrement the weight, and divide by two; if even,
divide by two without decrementing. Negative residuals, excess length or
nonzero final residual/weight reject. This deterministic recursion proves
uniqueness; a successful word is padded with zeros to length $N_0+3$.

**Discussion.** Completeness concerns every head at this fixed room and
fixed suffix, not the whole incoming cone or all carries. The candidate
bound is an enumeration upper bound, not an intractability lower bound.
Actual integer windows inherit by `TRA-S12`/`S15` when applicable; canonical
and original-prior admission, and closure, are still separate.

## TRA-S75. Exact Head–Tail Canonical Cost Separation

**Bound Result.** **Status: Proved.** Retain `TRA-S74` and one tail from
(TRA-S56.2), with $\ell_0=\operatorname{TailLen}_m+3-m$. For the local
real argument $3/2<x<2$, put

```math
\begin{gathered}
\operatorname{HeadNeed}_{k,\operatorname{Surp}}(x):=
\min_{P\in\mathscr H_{k,\operatorname{Surp}}}\operatorname{Need}_P(x),
\qquad \min\varnothing:=+\infty,\\
\ell_{\mathrm{tail}}(x):=
\left\lceil(x-1)m+3+\operatorname{Need}_{H_{\mathrm{tail},m}}(x)\right\rceil,\\
\ell_{\mathrm{best}}(x):=
\max\left\{\ell_{\mathrm{tail}}(x),
\left\lceil x(U_0+m)-N_0-m+
\operatorname{HeadNeed}_{k,\operatorname{Surp}}(x)\right\rceil\right\}.
\end{gathered}
\tag{TRA-S75.1}
```

This is exactly the least slack for a head in the class to satisfy the full
canonical demand. More precisely, at $x=n/u$ with a canonical-legal
component prefix of the required composition, some $QW(P)$ is
canonical-legal iff $\ell\ge\ell_{\mathrm{best}}(x)$.

```math
\begin{gathered}
\ell_{\mathrm{tail}}(x)\ge\ell_0+1,\\
\ell_W(x):=\max\{\ell_0,\lceil x(U_0+m)-N_0-m+
\operatorname{Need}_{W}(x)\rceil\},\\
\ell_{\mathrm{floor}}(x):=\max\{\ell_W(x),\ell_{\mathrm{tail}}(x)\},
\qquad \ell_{\mathrm{best}}(x)\ge\ell_{\mathrm{floor}}(x).
\end{gathered}
\tag{TRA-S75.2}
```

Here $W$ may use any $\ell\ge\ell_0$ when evaluating its padding-invariant
demand. For a nonempty head class, the excess above
$\ell_{\mathrm{floor}}$ isolates the remaining cost beyond both the
baseline and the unavoidable fixed-tail demand.

**Proof.** One-position concatenation gives

```math
\operatorname{Need}_{W(P)}(x)=
\max\{\operatorname{Need}_P(x),\ N_0+3-xU_0+
\operatorname{Need}_{H_{\mathrm{tail},m}}(x)\}.
\tag{TRA-S75.3}
```

Apply (TRA-S65.2), minimize over the finite head class, and take ceilings.
The tail ends in one, so its last one contributes
$\operatorname{TailLen}_m-1-x(m-1)$; substitution gives
$\ell_{\mathrm{tail}}\ge\lceil\ell_0+x-1\rceil=\ell_0+1$.
Incoming order gives $\operatorname{Need}_{W(P)}\ge\operatorname{Need}_W$,
proving the second lower bound. Empty classes have infinite best cost.

**Discussion.** The tail floor is independent of $k$ and head redesign.
Its positivity is a theorem control, not new probe evidence. Reaching the
combined floor proves neither actual-prefix realization nor an affordable
slack at the unique odd integer cut of `TRA-S66`/`S70`.

## TRA-S76. Fixed-Connector Rank Extension And Demand Plateau

**Bound Result.** **Status: Proved.** In `TRA-S74`, suppose
$P=A1001101111\in\mathscr H_{k,\operatorname{Surp}}$. Necessarily
$|A|=3k$, $|A|_1=2k-4$. For every integer $j\ge0$, define

```math
P_j:=A(101)^j1001101111.
\tag{TRA-S76.1}
```

Then

```math
\begin{gathered}
P_j\in\mathscr H_{k+j,\operatorname{Surp}},\qquad
\operatorname{Gap}(P_j)=\operatorname{Gap}(P),\\
\#\operatorname{Exc}(H_{k+j}^-1^m0^\ell,
P_jH_{\mathrm{tail},m}0^{\ell-\ell_0})
=\#\operatorname{Exc}(H_k^-1^m0^\ell,
PH_{\mathrm{tail},m}0^{\ell-\ell_0}).
\end{gathered}
\tag{TRA-S76.2}
```

For $j\ge1$ and $3/2<x<2$, with $\operatorname{Need}_A=0$ when
$|A|_1=0$, the exact head demand is

```math
\operatorname{Need}_{P_j}(x)=\max\left\{
\operatorname{Need}_A(x),\quad3k+2-(2k-3)x,\quad
3(k+j)+3-(2(k+j)-3)x\right\}.
\tag{TRA-S76.3}
```

In particular, on the positive-$D$ slope interval,

```math
j\ge6,\quad\lambda_3<x<2
\Longrightarrow
\operatorname{Need}_{P_j}(x)=
\max\{\operatorname{Need}_A(x),\ 3k+2-(2k-3)x\}.
\tag{TRA-S76.4}
```

**Proof.** The connector has weight seven and numerator 8129, while
$\rho(101)=7$. Direct concatenation gives

```math
\rho(P_{j+1})=9\rho(P_j)+7180\,8^{k+j},\qquad
\operatorname{HeadTarget}_{k+j+1}
=9\operatorname{HeadTarget}_{k+j}+7180\,8^{k+j}.
\tag{TRA-S76.5}
```

Thus the normalized gap is unchanged. Insert the same $101$ block at
position $3(k+j)$ in the baseline and replacement. Their prefix-one
deficit there is four and stays four through the inserted block, preserving
incoming order and every balanced excursion. This proves (TRA-S76.2).

The inserted blocks' maximum demand is their first second-one contribution
$3k+2-(2k-3)x$, since later blocks decrease it by $2x-3>0$.
The connector demand is $3-x$ in its own coordinates. These and $A$ give
(TRA-S76.3). The connector term exceeds the inserted-block term by
$1-j(2x-3)$. Since $2^{19}<3^{12}$, $\lambda_3>19/12$; hence this
difference is negative for $j\ge6$ and $x>\lambda_3$.

**Discussion.** This stabilizes each specified template's demand, not the
complete head class or its optimum. Heads with a different connector may
appear at other ranks. Actual row length/composition and integer/prior
admission change with rank and are not supplied by this word extension.

## TRA-S77. Canonical Affordability Bounds The Numerator Search

**Bound Result.** **Status: Proved.** Retain `TRA-S74`, and let the local
canonical budget be $\operatorname{Budget}\ge0$, with $x>1$. Define

```math
\begin{gathered}
a_i:=p_i(H_k^-),\qquad
b_i:=\min\{k+7+i,\lfloor\operatorname{Budget}+xi\rfloor\}
\quad(0\le i<U_0),\\
\mathscr H_{k,\operatorname{Surp}}(x,\operatorname{Budget})
:=\{P\in\mathscr H_{k,\operatorname{Surp}}:
\operatorname{Need}_P(x)\le\operatorname{Budget}\}.
\end{gathered}
\tag{TRA-S77.1}
```

If any $b_i<a_i$, this class is empty. Otherwise the exact extremal
numerators before imposing the residue are

```math
v_{\min}=\rho(H_k^-),\qquad
v_{\max}=\sum_{i=0}^{U_0-1}3^{U_0-1-i}2^{b_i}.
\tag{TRA-S77.2}
```

Decode only $v\in[v_{\min},v_{\max}]$ in the progression of `TRA-S74`,
then check incoming order and $\operatorname{Need}_P(x)\le
\operatorname{Budget}$. This exhausts the affordable class. Its candidate
count obeys

```math
\#\{\text{candidate }v\}\le
1+\left\lfloor\frac{2^{\operatorname{Budget}}}{3^{\operatorname{Surp}+1}}
\sum_{i=0}^{U_0-1}\left(\frac{2^x}{3}\right)^i\right\rfloor.
\tag{TRA-S77.3}
```

Consequently, for fixed $B,C\ge0$,

```math
\operatorname{Budget}\le B,\quad
0\le x-\lambda_3\le C/U_0
\Longrightarrow
\#\{\text{candidate }v\}\le
1+\frac{2^{B+C}U_0}{3^{\operatorname{Surp}+1}}.
\tag{TRA-S77.4}
```

**Proof.** Fixed composition gives $p_i\le k+7+i$; canonical demand
gives $p_i\le\lfloor\operatorname{Budget}+xi\rfloor$. Since $x>1$,
both bounds increase by at least one between successive ordinals, so the
tuple $(b_i)$ is strictly increasing and is an attainable maximum whenever
it dominates $(a_i)$. Numerator monotonicity proves (TRA-S77.2).

An interval $[0,v_{\max}]$ contains at most
$1+\lfloor v_{\max}/3^{U_0+\operatorname{Surp}}\rfloor$ integers in
one residue class. Substitute $b_i\le\operatorname{Budget}+xi$ to obtain
(TRA-S77.3). Under (TRA-S77.4)'s hypotheses each geometric summand is at
most $2^C$, proving the last bound.

**Discussion.** This is an exact algorithmic upper bound for a declared
affordability budget; it does not bound the whole head class. A budget
growing with rank need not retain the linear bound. No physical prefix,
zero exclusion or general complexity lower bound follows.

## TRA-S78. Eventual Periodicity Of Fixed-Template Slack Costs

**Bound Result.** **Status: Proved for a declared finite template family.**
Fix a nonempty finite family of `TRA-S76` heads at a common rank $k_0$,
one admitted tail with weight $m$, and a reduced rational slope
$x=a/b\in(\lambda_3,2)$, $a,b\in\mathbb Z_{>0}$. Extend every head
to each $k\ge k_0$ by that result. Define the local quantities

```math
\begin{gathered}
\alpha:=2x-3>0,\quad \beta_W:=(x-1)m+2x-5,\\
\operatorname{Per}(x):=\frac b{\gcd(2a-3b,b)},\qquad
\operatorname{Rise}(x):=\frac{2a-3b}{\gcd(2a-3b,b)}.
\end{gathered}
\tag{TRA-S78.1}
```

For each template $P$, let $\eta_P(x)$ be its head-demand plateau from
(TRA-S76.4). At every integer rank satisfying

```math
k\ge k_0+6,\qquad
\alpha k\ge\max\{5-2x,\ \ell_{\mathrm{tail}}(x)-\beta_W\},
\tag{TRA-S78.2}
```

the combined floor and the template's full canonical slack are

```math
\begin{gathered}
\ell_{\mathrm{floor}}(k,x)=\lceil\alpha k+\beta_W\rceil,\\
\ell_P(k,x)=\left\lceil\alpha k+\beta_W+
\eta_P(x)-(2-x)\right\rceil,\\
\ell_P(k+\operatorname{Per}(x),x)
=\ell_P(k,x)+\operatorname{Rise}(x),\\
\ell_{\mathrm{floor}}(k+\operatorname{Per}(x),x)
=\ell_{\mathrm{floor}}(k,x)+\operatorname{Rise}(x).
\end{gathered}
\tag{TRA-S78.3}
```

Thus every template's excess over the combined floor, every nonempty
surplus/arity-restricted minimum, and the set of minimizing template labels
are eventually periodic with period dividing $\operatorname{Per}(x)$.
The minimum excursion count among minimizing templates is likewise periodic.

**Proof.** The first condition gives every fixed head plateau. The inequality
$\alpha k\ge5-2x$ makes (TRA-S65.1)'s baseline demand equal $2-x$.
The other inequality makes its unrounded slack at least the tail floor,
which already exceeds minimum padding. Every head's demand is at least
$2-x$ by incoming one-position order, so the tail no longer changes the
maximum in (TRA-S75.1). This gives the first two formulas. The product
$\alpha\operatorname{Per}(x)=\operatorname{Rise}(x)$ is an integer;
ceilings therefore shift by that integer. Gap precision and excursion
labels are rank-invariant by `TRA-S76`, proving all restrictions and ties.

**Discussion.** For $x=65/41$ and $485/306$ the stated periods are 41
and 153. These are periods for the declared repertoire after its explicit
threshold, not monotonicity or completeness claims for all affordable heads.
A late head outside the repertoire can change the optimum of the full class.

## Common Result Context: Negative Prehistories (`TRA-S79`–`S88`)

These are word-arithmetic statements in the head class of `TRA-S74`;
no positive physical realization or determinant hypothesis is needed unless
explicitly imposed in `TRA-S81`. Retain its $k\ge2$, $N_0=3k+7$,
$U_0=2k+3$, $\operatorname{Surp}\in\mathbb Z_{\ge0}$ and incoming
one-position bounds. All positions are zero-based. Define family-local
quantities

```math
\begin{gathered}
\operatorname{HeadMag}(P):=\operatorname{Gap}(P)+7,\qquad
\operatorname{MatchLen}_k:=3k+2=(N_0+3)-8,\\
T_0(y)=y/2,\qquad T_1(y)=(3y+1)/2,\qquad
T_V(y)=\frac{3^{|V|_1}y+\rho(V)}{2^{|V|}},\\
T(y)=\begin{cases}T_0(y),&y\in2\mathbb Z,\\
T_1(y),&y\in2\mathbb Z+1,\end{cases}\qquad
\lambda_3=\log_2 3,\\
\operatorname{Need}_V(x):=
\max\left(0,\max_{0\le i<|V|_1}(p_i(V)-xi)\right).
\end{gathered}
\tag{TRA-NC.1}
```

The maximum over no one-positions is omitted. The affine map $T_V$ is
always defined; it is an actual integer trajectory only while the prescribed
bits agree with parity. In this section $P=AB$ denotes the long compatible
prefix and its eight-bit terminal word, not an observed component cut.

## TRA-S79. Exact Negative-Integer Mismatch Depth

**Bound Result.** **Status: Proved.** For every
$P\in\mathscr H_{k,\operatorname{Surp}}$,

```math
\begin{gathered}
\rho(P)=\operatorname{HeadMag}(P)3^{U_0}-7180\,8^k,\\
T_P(-\operatorname{HeadMag}(P))=-1795/256,\\
\nu_2\!\left(3^{U_0}(-\operatorname{HeadMag}(P))+\rho(P)\right)
=\operatorname{MatchLen}_k.
\end{gathered}
\tag{TRA-S79.1}
```

Consequently, writing $P=AB$ with $|A|=\operatorname{MatchLen}_k$,
$|B|=8$, the bits of $A$ are exactly the actual itinerary from
$-\operatorname{HeadMag}(P)$; the first bit of $B$ is the first incorrect
branch. With $\operatorname{TermOnes}(B):=|B|_1$,

```math
\begin{gathered}
\operatorname{TermMag}(B):=
\frac{1795+\rho(B)}{3^{\operatorname{TermOnes}(B)}}\in\mathbb Z_{>0},\\
T^{\operatorname{MatchLen}_k}(-\operatorname{HeadMag}(P))
=T_A(-\operatorname{HeadMag}(P))=-\operatorname{TermMag}(B),\\
|A|_1=U_0-\operatorname{TermOnes}(B).
\end{gathered}
\tag{TRA-S79.2}
```

**Proof.** Substitute $189\,9^k=7\,3^{U_0}$ in `TRA-S74` and use
$7180\,8^k=1795\,2^{3k+2}$. To justify the itinerary assertion, start
any prescribed word at an integer. If its first wrong branch is at position
$t$, the next state has odd numerator over 2. Every later prescribed branch
leaves an odd numerator over the next power of 2. Thus the final affine
numerator has valuation exactly $t$. If no branch is wrong, that valuation
is at least the word length. Applying this dichotomy to (TRA-S79.1) gives
the exact mismatch position. Actual negative integer states stay negative.
Finally $T_B(T_A(-\operatorname{HeadMag}(P)))=-1795/256$ gives
(TRA-S79.2).

## TRA-S80. Seventeen-Block Negative-Prehistory Normal Form

**Bound Result.** **Status: Proved.** Define $\mathcal B_{17}$ by the
following exact table; the right column is $\operatorname{TermMag}(B)$.

| $B$ | $\operatorname{TermMag}(B)$ |
|---|---:|
| `00000011` | 235 |
| `00000111` | 89 |
| `00001001` | 219 |
| `00001111` | 35 |
| `00010011` | 81 |
| `00100001` | 215 |
| `00100111` | 31 |
| `00101111` | 13 |
| `01000011` | 79 |
| `01010000` | 201 |
| `01100111` | 11 |
| `01101111` | 5 |
| `10000111` | 30 |
| `10001111` | 12 |
| `10100001` | 72 |
| `11100111` | 4 |
| `11101111` | 2 |

Precisely,

```math
\begin{gathered}
\mathcal B_{17}=\{B\in\{0,1\}^8:
2\le |B|_1,\quad p_{|B|_1-2}(B)\ge1,\quad
p_{|B|_1-1}(B)\ge2,\quad 3^{|B|_1}\mid1795+\rho(B)\},\\
|\mathcal B_{17}|=17,\qquad
\bigl(\#\{B\in\mathcal B_{17}:|B|_1=e\}\bigr)_{e=2}^{8}
=(4,4,3,3,2,1,0).
\end{gathered}
\tag{TRA-S80.1}
```

There is a bijection between $\mathscr H_{k,\operatorname{Surp}}$ and
pairs $(\operatorname{HeadMag},B)$ satisfying

```math
\begin{gathered}
\operatorname{HeadMag}\in\mathbb Z_{>7},\qquad
\operatorname{HeadMag}\equiv7\pmod{3^{\operatorname{Surp}}},\qquad
B\in\mathcal B_{17},\\
A=\text{the actual length-}(3k+2)\text{ itinerary of }-\operatorname{HeadMag},\\
T_A(-\operatorname{HeadMag})=-\operatorname{TermMag}(B),\qquad
|A|_1=2k+3-|B|_1,\\
p_i(AB)\ge p_i(H_k^-)\quad(0\le i<2k+3).
\end{gathered}
\tag{TRA-S80.2}
```

The reconstruction and gap are

```math
P=AB,\qquad \operatorname{Gap}(P)=\operatorname{HeadMag}-7.
\tag{TRA-S80.3}
```

**Proof.** The baseline $H_k^-=(101)^k1001100$ has last three
one-positions $3k,3k+3,3k+4$. The last two must lie in $B$ under
incoming order. Their local lower bounds are 1 and 2; all earlier local
bounds in $B$ are nonpositive. Thus its order restrictions are precisely
those in (TRA-S80.1). The integrality restriction follows from `TRA-S79`.
For completeness of the finite table, for each $2\le e\le8$ use

```math
3^e-2^e\le\rho(B)\le2^{8-e}(3^e-2^e),\qquad
\rho(B)=3^e\operatorname{TermMag}(B)-1795.
\tag{TRA-S80.4}
```

Decode every integer in this interval and progression using the parity
recursion in `TRA-S74`, with exactly eight positions and weight $e$;
retain the two displayed position bounds. This finite arithmetic gives,
respectively, the seven counts in (TRA-S80.1) and the listed words.
Each table value also follows directly from the eight-bit numerator formula.
Necessity in (TRA-S80.2) now follows from `TRA-S79` and gap positivity.
Conversely, concatenate the stipulated itinerary and terminal block.
Their affine endpoint is $-1795/256$, so their numerator is
$\operatorname{HeadMag}3^{U_0}-7180\,8^k$. The congruence and incoming
bounds are exactly `TRA-S74`; hence $AB$ belongs to its class. Determinism
of the integer itinerary proves injectivity.

**Discussion.** The table classifies terminal interfaces, not their global
realizability at every rank. The prefix weight, endpoint and full incoming
bounds in (TRA-S80.2) remain necessary. No positive-window or closing
condition follows from this negative normal form.

## TRA-S81. Positive–Negative Prefix Coupling

**Bound Result.** **Status: Proved, conditional on the stated positive
history.** Let $m\ge4$, take a tail and padding satisfying
(TRA-S56.2), and retain the integral baseline parametrization of
`TRA-S70`. Assume an actual positive replacement history $W(P)$ with entrance
$v_{\mathrm{in}}-\operatorname{Gap}(P)$. Write the existing positive
integer lifts as $\operatorname{CoreLift},\operatorname{TailLift}$:

```math
\begin{gathered}
3^{2k+2}\operatorname{CoreLift}
-2^{m+5}\operatorname{TailLift}=1,\qquad
v_{\mathrm{in}}=2^{3k+2}\operatorname{CoreLift}-7,\\
(v_{\mathrm{in}}-\operatorname{Gap}(P))
-(-\operatorname{HeadMag}(P))
=v_{\mathrm{in}}+7=2^{3k+2}\operatorname{CoreLift},\\
\nu_2(v_{\mathrm{in}}+7)=3k+2,\\
\operatorname{PreState}_{W(P),\,3k+2}(x_*)
=3^{\,2k+3-|B|_1}\operatorname{CoreLift}
-\operatorname{TermMag}(B).
\end{gathered}
\tag{TRA-S81.1}
```

Here $x_*$ is the terminal state of that positive history and state index
zero is its entrance.

**Proof.** The progression forces $\operatorname{CoreLift}$ odd.
The two starts differ by $2^{3k+2}\operatorname{CoreLift}$ and follow
the same actual word $A$. Its affine multiplier is
$3^{2k+3-|B|_1}/2^{3k+2}$. Apply `TRA-S79` to its negative endpoint
and add the transported difference.

**Discussion.** The valuation equality is already forced by the baseline
lift relation. It supplies no independent integrality obstruction, positive
survivor, or zero-target completion.

## TRA-S82. Constant-Gap Insertions Are Negative Cycles

**Status: Proved for the declared insertion family.** Suppose, for every
$\ell\ge0$, heads
$P_\ell=P_{\mathrm{pre}}P_{\mathrm{rep}}^\ell P_{\mathrm{post}}$
belong to the corresponding classes of `TRA-S74`, have the same gap,
and insert $P_{\mathrm{rep}}$ within the actual compatible prefix of
`TRA-S79`. In particular, the prefix through one complete inserted block
is an actual integer itinerary. Put
$y=T_{P_{\mathrm{pre}}}(-\operatorname{HeadMag})$. Then

```math
 y\in\mathbb Z_{<0},\qquad T_{P_{\mathrm{rep}}}(y)=y.
\tag{TRA-S82.1}
```

For one-rank insertions,

```math
\begin{gathered}
|P_{\mathrm{rep}}|=3,\quad |P_{\mathrm{rep}}|_1=2
\quad\Longrightarrow\quad
(P_{\mathrm{rep}},y)\in\{(101,-7),(110,-5),(011,-10)\},\\
\operatorname{Cycle}_3^-:=\{-5,-7,-10\},\qquad
-7\xrightarrow{1}-10\xrightarrow{0}-5\xrightarrow{1}-7.
\end{gathered}
\tag{TRA-S82.2}
```

For any head in `TRA-S80`, capture in this cycle has the exact terminal
test

```math
\left[\exists\,0\le t\le3k+2:
T^t(-\operatorname{HeadMag}(P))\in\operatorname{Cycle}_3^-\right]
\iff \operatorname{TermMag}(B)=5
\iff B=01101111.
\tag{TRA-S82.3}
```

**Proof.** The common affine endpoint is $-1795/256$. Comparing
$\ell=0,1$ and using injectivity of $T_{P_{\mathrm{post}}}$ proves
(TRA-S82.1). The integer-itinerary hypothesis makes this an actual
negative cycle, rather than merely an affine rational fixed point.
The three length-three weight-two words have numerators 7, 5 and 10;
their fixed points are these numerators divided by $2^3-3^2=-1$.
Direct parity inspection gives the displayed cycle and its rotations.
Finally, the cycle is forward invariant. Among the terminal magnitudes
in `TRA-S80`, only 5 lies in $\{5,7,10\}$, and its block is unique.
This proves (TRA-S82.3), including capture at the final prefix state.

**Discussion.** `TRA-S76` inserts the $-7$ phase. Capture alone does not
assert that a full circuit occurs before the mismatch, that deleting it
preserves incoming bounds or the declared predecessor budget, or that the
predecessor belongs to a particular finite seed repertoire. Extension
closure is not extension completeness.

## TRA-S83. Uniform Disappearance of Terminal Canonical Demand

**Bound Result.** **Status: Proved.** For $P=AB$ as in `TRA-S80`, write
$e=|B|_1$ and define the signed terminal contribution

```math
\begin{gathered}
\operatorname{TermNeed}_B(k,x):=
 k(3-2x)+\max_{0\le h<e}\bigl(2+p_h(B)-x(3-e+h)\bigr),\\
\operatorname{Need}_P(x)
=\max\{\operatorname{Need}_A(x),\operatorname{TermNeed}_B(k,x)\}.
\end{gathered}
\tag{TRA-S83.1}
```

Uniformly over $B\in\mathcal B_{17}$ and $\lambda_3\le x<2$,

```math
\begin{gathered}
\operatorname{TermNeed}_B(k,x)\le17-k(2\lambda_3-3)
\longrightarrow-\infty,\\
k\ge102\quad\Longrightarrow\quad
\operatorname{Need}_P(x)=\operatorname{Need}_A(x).
\end{gathered}
\tag{TRA-S83.2}
```

**Proof.** The terminal one's global position is $3k+2+p_h(B)$ and
its global index is $2k+3-e+h$, giving (TRA-S83.1). The catalogue has
$e\le7$, $p_h(B)\le7$, and $3-e+h\ge-4$. Its bracket is therefore
at most $9+8=17$. Also $2^{19}<3^{12}$ gives
$\lambda_3>19/12$ and $2\lambda_3-3>1/6$. For $k\ge102$ the signed
terminal demand is strictly negative while $\operatorname{Need}_A\ge0$.
This deliberately coarse threshold also covers every near-critical slope
sequence within the stated interval.

## TRA-S84. Near-Critical Negative Starting-Magnitude Bound

**Bound Result.** **Status: Proved.** For $P\in\mathscr H_{k,\operatorname{Surp}}$,
$\operatorname{Budget}\ge0$, and $\lambda_3\le x<2$,

```math
\operatorname{Need}_P(x)\le\operatorname{Budget}
\quad\Longrightarrow\quad
\operatorname{HeadMag}(P)\le
\frac{2^{\operatorname{Budget}}}{3}
\sum_{i=0}^{U_0-1}\left(\frac{2^x}{3}\right)^i
+\frac{7180}{27}\left(\frac89\right)^k.
\tag{TRA-S84.1}
```

For fixed $C\ge0$ and $\operatorname{Budget}$,

```math
\begin{gathered}
0\le x-\lambda_3\le C/U_0
\quad\Longrightarrow\quad
\operatorname{HeadMag}(P)\le
\frac{2^{\operatorname{Budget}+C}}{3}U_0
+\frac{7180}{27}\left(\frac89\right)^k
=O_{\operatorname{Budget},C}(k).
\end{gathered}
\tag{TRA-S84.2}
```

**Proof.** Each $p_i(P)\le xi+\operatorname{Budget}$. Divide the
numerator sum by $3^{U_0}$ and apply this inequality termwise. By
(TRA-S79.1) the same normalized numerator is
$\operatorname{HeadMag}(P)-(7180/27)(8/9)^k$. This proves
(TRA-S84.1). In the specified regime every summand is at most $2^C$,
proving (TRA-S84.2).

**Discussion.** This is `TRA-S77`'s budget estimate expressed in the
negative-prehistory coordinate, not an independent exclusion. It bounds
starting magnitude, not capture time. Fixed slopes strictly above
$\lambda_3$ do not satisfy the shrinking regime for all ranks; bounded
head budget must also be imposed explicitly.

## TRA-S85. Captured-Head Deletion Has One Terminal Budget Gate

**Bound Result.** **Status: Proved.** Retain the negative-prehistory
context. Let $k\ge3$, $P=AB\in\mathscr H_{k,\operatorname{Surp}}$,
$|A|=3k+2$, and define the local first-capture time

```math
\operatorname{CaptureTime}(P):=
\min\{t\in\{0,\ldots,3k+2\}:
T^t(-\operatorname{HeadMag}(P))\in\{-5,-7,-10\}\},
\qquad \min\varnothing:=+\infty.
\tag{TRA-S85.1}
```

If $\operatorname{CaptureTime}(P)\le3k-1$, then $B=01101111$ and
every deletion of a complete three-step cycle within $A$ gives the same word

```math
\begin{gathered}
\operatorname{Del}_3(P):=A_{[0,3k-1)}01101111
\in\mathscr H_{k-1,\operatorname{Surp}},\\
\operatorname{Gap}(\operatorname{Del}_3(P))=\operatorname{Gap}(P),\\
\operatorname{Need}_{\operatorname{Del}_3(P)}(x')
=\max\{\operatorname{Need}_{A_{[0,3k-1)}}(x'),
(k-1)(3-2x')+3+3x'\},\quad 3/2<x'<2.
\end{gathered}
\tag{TRA-S85.2}
```

For a fixed nonnegative budget, consequently,

```math
\begin{gathered}
3/2<x\le x'<2,\quad
\operatorname{Need}_P(x)\le\operatorname{Budget}\\
\Longrightarrow\quad
\left[
\operatorname{Need}_{\operatorname{Del}_3(P)}(x')
\le\operatorname{Budget}
\iff
(k-1)(3-2x')+3+3x'\le\operatorname{Budget}
\right].
\end{gathered}
\tag{TRA-S85.3}
```

Under the same capture and source-affordability hypotheses, sufficient
rank/budget conditions at $x'\ge x\ge\lambda_3$ are

```math
\left[k\ge12,\ \operatorname{Budget}\ge6\right]
\quad\text{or}\quad
\left[k\ge3,\ \operatorname{Budget}\ge8\right].
\tag{TRA-S85.4}
```

**Proof.** Import TRA-S79–S82. After capture the actual bits are
three-periodic with two ones per period. The capture bound leaves a full
period before the mismatch; removing any such period truncates $A$ by
three bits without changing its negative start or endpoint $-5$.
Its weight drops by two. The unchanged terminal block therefore preserves
the normalized gap and its surplus divisibility.

Put $a_i^{(k)}=p_i(H_k^-)$. The repeated blocks and final baseline ones give
$a_{i+2}^{(k)}-3=a_i^{(k-1)}$ for $0\le i\le2k$.
The retained prefix has $2k-5$ ones, whose unchanged lower bounds coincide
at the two ranks. Each terminal one's position and ordinal decrease by
three and two, respectively; the displayed identity preserves its lower
bound. This proves complete incoming membership.

The terminal local one positions are $(1,2,4,5,6,7)$; their maximum
bracket in TRA-S83 is $3+3x'$ for $3/2<x'<2$, giving (TRA-S85.2).
The retained prefix is an initial segment of $P$, and increasing slope
cannot increase its demand. Its demand is therefore already at most the
source budget, proving (TRA-S85.3). The terminal expression decreases
in rank and, for $k\ge3$, in slope. At $k=12$ it is $36-19x'<6$,
using $\lambda_3>19/12$; at $k=3$ it is $9-x'<8$.

**Discussion.** Capture early enough for a full loop is still a hypothesis.
An independently smaller predecessor budget must also test the retained
prefix. No capture-time bound, seed exhaustion, physical admission or
zero-preserving descent follows.

## TRA-S86. Captured Heads Have Absolute Start And Entry Bounds

**Bound Result.** **Status: Proved.** Retain the fixed-room, carry-55
head class and negative normal form. Define family-local rational rates

```math
\operatorname{OddRate}:=\frac{26}{9},\qquad
\operatorname{RankGain}:=\frac{\operatorname{OddRate}^2}{8}
=\frac{169}{162}>1.
\tag{TRA-S86.1}
```

For every $P\in\mathscr H_{k,\operatorname{Surp}}$, $k\ge2$,

```math
\operatorname{CaptureTime}(P)<+\infty
\Longrightarrow
\left[
\operatorname{HeadMag}(P)\le448,\qquad
\operatorname{CaptureTime}(P)\le322
\right].
\tag{TRA-S86.2}
```

More precisely, if $t=\operatorname{CaptureTime}(P)$ and $a$ is the
number of odd steps before $t$, the first-entry alternatives are

```math
\begin{array}{c|c|c|c}
T^t(-\operatorname{HeadMag}(P))&t&a&
\operatorname{HeadMag}(P)\operatorname{RankGain}^{\ell}\\\hline
-7&3\ell&2\ell-4&\le7\operatorname{OddRate}^4\\
-10&3\ell+1&2\ell-3&\le20\operatorname{OddRate}^3
\end{array}
\qquad 2\le\ell\le107.
\tag{TRA-S86.3}
```

**Proof.** TRA-S82 gives terminal $-5$, so the compatible prefix has
length $3k+2$, weight $2k-3$, and density defect
$3(2k-3)-2(3k+2)=-13$. First entry cannot be $-5$: its only integer
predecessor is the already captured $-10$, and the start magnitude exceeds
seven. From $-7$ to the terminal $-5$, the residual length/weight are
$(3d+2,2d+1)$; from $-10$ they are $(3d+1,2d)$, $d\ge0$.
Subtracting these defects gives $3a-2t=-12$ or $-11$, respectively.
Thus $t,a$ have the displayed forms and $\ell\ge2$. This also excludes
starting inside the cycle at magnitude ten.

Before first entry, an odd magnitude cannot be one or three: their
trajectories stay at one or pass through $3,4,2,1$, never entering this
cycle. Nor can it be five or seven. Every odd magnitude is therefore at
least nine, and its one-step multiplier is
$(3-1/M)/2\ge\operatorname{OddRate}/2$; even multipliers equal $1/2$.
Multiplying along the pre-entry path proves (TRA-S86.3)'s inequalities.
Since $\ell\ge2$ and $\operatorname{OddRate}^4/
\operatorname{RankGain}^2=64$, the start bounds are respectively
$448$ and $1280/\operatorname{OddRate}=5760/13<448$.

For the time bound, $\operatorname{HeadMag}\ge8$ and
$\operatorname{OddRate}<3$ give
$\operatorname{RankGain}^{\ell}<81$ in both branches. The binomial bound

```math
\operatorname{RankGain}^{27}\ge
1+27\frac7{162}
+\binom{27}{2}\left(\frac7{162}\right)^2
+\binom{27}{3}\left(\frac7{162}\right)^3>3
\quad\Longrightarrow\quad
\operatorname{RankGain}^{108}>81
\tag{TRA-S86.4}
```

implies $\ell\le107$ and hence $t\le322$.

**Discussion.** No affordability, slope or positive-history hypothesis is
used. The fixed density defect and terminal cycle phase are essential;
this is not a capture-time theorem for arbitrary negative starts.

## TRA-S87. Avoiding Heads Have Bounded Rank And Magnitude

**Bound Result.** **Status: Proved.** For any actual negative-integer
path of length $L$, initial magnitude $M>0$, final magnitude $M'>0$,
and $a$ odd steps, if the path avoids $\{-5,-7,-10\}$ and $M'\ne1$, then

```math
M'\ge\frac{12}{13}M\,
\frac{\operatorname{OddRate}^{a}}{2^L}.
\tag{TRA-S87.1}
```

In the head class, this implies

```math
\begin{gathered}
\operatorname{CaptureTime}(P)=+\infty\\
\Longrightarrow\quad
\operatorname{HeadMag}(P)\operatorname{RankGain}^k
\le\frac{26}{3}\operatorname{OddRate}^4,\qquad
k\le107,\qquad\operatorname{HeadMag}(P)\le554.
\end{gathered}
\tag{TRA-S87.2}
```

Consequently, without a capture or affordability assumption,

```math
\begin{gathered}
P\in\mathscr H_{k,\operatorname{Surp}},\quad k\ge2
\Longrightarrow
8\le\operatorname{HeadMag}(P)\le554,\quad
1\le\operatorname{Gap}(P)\le547,\\
|\mathscr H_{k,\operatorname{Surp}}|
\le\left\lfloor\frac{547}{3^{\operatorname{Surp}}}\right\rfloor,\qquad
\operatorname{Surp}\ge6\Longrightarrow
\mathscr H_{k,\operatorname{Surp}}=\varnothing.
\end{gathered}
\tag{TRA-S87.3}
```

**Proof.** A path ending away from magnitude one cannot have visited one.
Avoidance excludes odd magnitudes five and seven. Magnitude three can
occur at most once, because $-3\to-4\to-2\to-1\to-1$.
All other odd magnitudes are at least nine. The exceptional odd multiplier
$4/3$ is $12/13$ times $\operatorname{OddRate}/2$, proving (TRA-S87.1).

For the head's terminal block $B$, put $e=|B|_1$.
TRA-S80's weight-wise terminal-magnitude maxima for $e=2,\ldots,7$
are $(235,89,35,13,5,2)$. Each is at most
$2\operatorname{OddRate}^{7-e}$. Substituting
$L=3k+2$, $a=2k+3-e$ into (TRA-S87.1) gives

```math
\operatorname{HeadMag}(P)\operatorname{RankGain}^{k}
\le\frac{13}{3}\operatorname{TermMag}(B)
\operatorname{OddRate}^{e-3}
\le\frac{26}{3}\operatorname{OddRate}^{4}.
\tag{TRA-S87.4}
```

Since $\operatorname{HeadMag}\ge8$,
$\operatorname{RankGain}^k\le(13/12)\operatorname{OddRate}^4<81$:
indeed $\operatorname{OddRate}^2<17/2$ gives an upper bound
$3757/48<81$. Apply (TRA-S86.4) to obtain $k\le107$.
For $k\ge2$, (TRA-S87.4) instead gives
$\operatorname{HeadMag}\le(26/3)\cdot64=1664/3$, hence the integer
bound 554. Combine with the captured bound 448 in TRA-S86.
The gap bound follows by subtracting seven. TRA-S74's numerator
injectivity and $3^{\operatorname{Surp}}\mid\operatorname{Gap}$ give
the cardinality and surplus bounds.

**Discussion.** The positive rate
$(26/9)^2/8>1$ and the fixed terminal catalogue force this finite bound.
For another length/weight ratio, (TRA-S87.1) need not grow; a varying
terminal interface can also change the bound. No general Collatz or
unrestricted repair-class conclusion follows.

## TRA-S88. Full Head-Class Stabilization And Finite Seed Reduction

**Bound Result.** **Status: Proved.** For every $k\ge108$ and surplus,

```math
P\in\mathscr H_{k,\operatorname{Surp}}
\Longrightarrow
\operatorname{CaptureTime}(P)\le322\le3k-1,\qquad
P\text{ ends in }1001101111.
\tag{TRA-S88.1}
```

For $P_0\in\mathscr H_{108,\operatorname{Surp}}$ and $\ell\ge0$, define

```math
\operatorname{Ext}_{\ell}(P_0):=
(P_0)_{[0,324)}(101)^\ell1001101111.
\tag{TRA-S88.2}
```

This is a bijection

```math
\begin{gathered}
\operatorname{Ext}_{k-108}:
\mathscr H_{108,\operatorname{Surp}}
\overset{\sim}{\longrightarrow}\mathscr H_{k,\operatorname{Surp}},
\quad k\ge108,\\
\operatorname{Gap}(\operatorname{Ext}_{k-108}(P_0))
=\operatorname{Gap}(P_0),\\
\operatorname{Need}_{\operatorname{Ext}_{k-108}(P_0)}(x)
=\operatorname{Need}_{P_0}(x),\qquad \lambda_3\le x<2.
\end{gathered}
\tag{TRA-S88.3}
```

The corresponding full replacement's excursion count is also preserved
under TRA-S76's admitted-tail hypotheses. Thus (TRA-S88.3) restricts to
a bijection at every fixed head-demand budget; the complete gap,
precision and head-demand data, not just a chosen repertoire, stabilize.

The complete seed class requires only the following finite arithmetic test:

```math
\begin{gathered}
1\le c\le441,\qquad 3^{\operatorname{Surp}}\mid c,\qquad
v_c=(c+7)3^{219}-7180\,8^{108},\\
\mathscr H_{108,\operatorname{Surp}}
=\{P\in\{0,1\}^{334}: |P|_1=219,\quad
\rho(P)=v_c\text{ for such a }c,\quad
p_i(P)\ge p_i(H_{108}^-)\}.
\end{gathered}
\tag{TRA-S88.4}
```

Each $v_c$ has at most one fixed-composition decoder. This reduction does
not assert the number of successful seeds.

**Proof.** TRA-S87 excludes avoidance when $k\ge108$; TRA-S86 then
bounds capture time by 322. A full circuit fits before the mismatch.
The compatible prefix ends at $-5$, so its last circuit is $110$.
Appending its fixed terminal $01101111$ gives the suffix
$11001101111$, which ends in the stated ten-bit connector.

TRA-S85 deletes one rank preserving the entire head class, gap and surplus.
Iterate to rank 108. Conversely TRA-S76 extends every rank-108 seed to
all later ranks. The equal gap fixes the numerator at any given rank;
TRA-S74's decoder injectivity proves both surjectivity and uniqueness.

Write $P_0=F1001101111$, $|F|=324$, $|F|_1=212$.
The connector contributes $327-213x$ to the seed demand.
For positive insertion count, TRA-S76's two additional terms are
$326-213x$ and $327-213x+\ell(3-2x)$.
All are negative for $x\ge\lambda_3>19/12$; consequently both seed
and every extension have demand $\operatorname{Need}_F(x)$.
This proves the full-budget equality. Finally every seed is captured,
so TRA-S86 gives $\operatorname{Gap}\le441$; substituting in TRA-S74
gives (TRA-S88.4).

**Discussion.** The finite seed test has not been executed here; the
observed 21-gap list is not imported as its answer. The complete fixed-carry
cost minima now satisfy TRA-S78's eventual rational-slope periodicity
whenever the declared surplus/arity class is nonempty. Other carries,
room changes, physical admission and zero-witness coverage remain outside
this stabilization theorem.

## Common Result Context: Negative Renewal (`TRA-S89`–`S94`)

These results concern actual negative integer trajectories, independently
of carry, room, incoming order, affordability, or any positive-$D$ row.
In positive magnitudes define

```math
\begin{gathered}
\operatorname{MagStep}(y):=-T(-y)=
\begin{cases}y/2,&y\in2\mathbb Z_{>0},\\
(3y-1)/2,&y\in2\mathbb Z_{\ge0}+1,\end{cases}\\
y_0,\ldots,y_N\in\mathbb Z_{>0},\qquad
y_{\ell+1}=\operatorname{MagStep}(y_\ell),\qquad
P_\ell=[y_\ell]_2,\qquad |P|=N,\quad |P|_1=U.
\end{gathered}
\tag{TRA-RNC.1}
```

A nonrepeating path has pairwise distinct states $y_0,\ldots,y_N$,
including its endpoint. The critical odd density is $1/\lambda_3$, with
$\lambda_3=\log_2 3$. For a periodic magnitude orbit $\mathcal O$, put

```math
\operatorname{CycleLen}(\mathcal O):=\text{least period},\qquad
\operatorname{CycleOnes}(\mathcal O):=\text{odd steps per period},\qquad
\operatorname{CycleDen}(\mathcal O):=
\frac{\operatorname{CycleOnes}(\mathcal O)}{\operatorname{CycleLen}(\mathcal O)}.
\tag{TRA-RNC.2}
```

For rank-indexed families, bounded affine errors mean fixed constants
$\operatorname{RankLen}>0$, $0<\operatorname{RankOnes}\le\operatorname{RankLen}$
and $E_N,E_U\ge0$ such that every history at every rank under consideration
satisfies

```math
\begin{gathered}
|N-\operatorname{RankLen}k|\le E_N,\qquad
|U-\operatorname{RankOnes}k|\le E_U,\qquad k\in\mathbb Z_{\ge0},\\
\operatorname{TargetDen}:=\operatorname{RankOnes}/\operatorname{RankLen}
>1/\lambda_3.
\end{gathered}
\tag{TRA-RNC.3}
```

All error bounds are uniform across histories as well as ranks. A finite
terminal set $\operatorname{TermSet}\subset\mathbb Z_{>0}$ specifies
$y_N\in\operatorname{TermSet}$. A terminal that eventually reaches a
cycle need not itself be periodic.

## TRA-S89. Nonrepeating Negative-Path Growth

**Bound Result.** **Status: Proved.** For an odd integer $K\ge3$, define

```math
\begin{gathered}
\operatorname{OddFloor}(K):=3-1/K,\\
\operatorname{SmallLoss}(K):=
\prod_{\substack{1\le m<K\\m\text{ odd}}}
\frac{3-1/m}{3-1/K}>0.
\end{gathered}
\tag{TRA-S89.1}
```

Every nonrepeating path in (TRA-RNC.1) satisfies

```math
y_N\ge\operatorname{SmallLoss}(K)y_0
\frac{\operatorname{OddFloor}(K)^U}{2^N}.
\tag{TRA-S89.2}
```

**Proof.** Each even step has ratio $1/2$ and each odd step from $m$
has ratio $(3-1/m)/2$. Above the cutoff the odd numerator factor is
at least $\operatorname{OddFloor}(K)$. Below it, each odd magnitude
occurs at most once. All listed correction factors are positive and less
than one; inserting those not visited can only lower the product. Multiplying
the step ratios proves the bound. The received minimum with one in each
factor is redundant for $m<K$.

## TRA-S90. Supercritical Capture With Controlled Terminals

**Bound Result.** **Status: Proved.** Under (TRA-RNC.3), suppose uniformly
at rank $k$ that $1\le y_N\le H_k$ and $\log H_k=o(k)$. Then

```math
\exists k_0\ \forall k\ge k_0\ \forall\text{ histories at rank }k:
\quad y_\ell=y_m\text{ for some }0\le\ell<m\le N,
\quad y_N\text{ is periodic}.
\tag{TRA-S90.1}
```

A finite terminal set is a special case. No upper bound on $y_0$ is needed.

**Proof.** Since $3^{\operatorname{RankOnes}}>2^{\operatorname{RankLen}}$,
choose one fixed odd $K$ sufficiently large that

```math
\begin{gathered}
G:=\frac{\operatorname{OddFloor}(K)^{\operatorname{RankOnes}}}
{2^{\operatorname{RankLen}}}>1,\qquad
c_0:=\operatorname{SmallLoss}(K)
\operatorname{OddFloor}(K)^{-E_U}2^{-E_N}>0,\\
\text{nonrepetition}\quad\Longrightarrow\quad y_N\ge c_0G^k.
\end{gathered}
\tag{TRA-S90.2}
```

Here $y_0\ge1$ and `TRA-S89` were used. This contradicts
$\log H_k=o(k)$ for all sufficiently large $k$. Once a deterministic
path repeats a state, its remaining states, including the endpoint, lie
on that cycle. Repetition is asserted by the endpoint, not necessarily
strictly before it.

**Discussion.** Subexponential terminal size forces capture, but by itself
provides neither finitely many periodic terminal types nor a bound on
transient length.

## TRA-S91. Terminal-Cycle Density Trichotomy

**Bound Result.** **Status: Proved.** Retain (TRA-RNC.3) and finite
$\operatorname{TermSet}$. For a history ending on a fixed periodic orbit
$\mathcal O$, let $\operatorname{PreLen}$ be its first-entry time into
that orbit and $\operatorname{PreOnes}$ the odd count before first entry.
Then:

```math
\begin{array}{c|l}
\operatorname{CycleDen}(\mathcal O)<\operatorname{TargetDen}
&\text{such histories have bounded rank;}\\
\operatorname{CycleDen}(\mathcal O)=\operatorname{TargetDen}
&\operatorname{PreLen}\text{ is uniformly bounded;}\\
\operatorname{CycleDen}(\mathcal O)>\operatorname{TargetDen}
&\text{the density argument permits an unbounded transient.}
\end{array}
\tag{TRA-S91.1}
```

The last line is a nonimplication, not an existence assertion for every
such cycle. The permitted compensation is the exact bounded-error relation

```math
\operatorname{PreOnes}-\operatorname{TargetDen}\operatorname{PreLen}
=\ell\operatorname{CycleLen}(\mathcal O)
\bigl(\operatorname{TargetDen}-\operatorname{CycleDen}(\mathcal O)\bigr)+O(1),
\qquad \ell\in\mathbb Z_{\ge0}.
\tag{TRA-S91.2}
```

**Proof.** A first-entry path is nonrepeating and ends in the fixed finite
orbit. For every fixed odd cutoff $K$, `TRA-S89` gives

```math
\operatorname{PreOnes}\log\operatorname{OddFloor}(K)
-\operatorname{PreLen}\log2\le O_K(1).
\tag{TRA-S91.3}
```

Along any sequence with $\operatorname{PreLen}\to\infty$, divide by
that length and then let $K\to\infty$ to obtain
$\limsup\operatorname{PreOnes}/\operatorname{PreLen}\le1/\lambda_3$.
After first entry, split the remaining path into $\ell$ full circuits
and a phase segment shorter than the fixed period. Subtracting
$\operatorname{TargetDen}$ times length from odd count gives (TRA-S91.2).
For a less dense cycle, unbounded ranks with bounded transient would force
its density to equal the target. An unbounded transient instead has
$\operatorname{PreOnes}/\operatorname{PreLen}\ge
\operatorname{TargetDen}-o(1)$, contradicting (TRA-S91.3).
For a matched cycle the defect in (TRA-S91.2) is bounded, so an unbounded
transient gives the same contradiction. For a denser cycle the defect may
be negative with unbounded magnitude, and no such contradiction follows.

## TRA-S92. Finite Renewal Containment And Exact Grading

**Bound Result.** **Status: Proved with the distinctions below.** Retain
(TRA-RNC.3), finite $\operatorname{TermSet}$, and assume every periodic
member of that set lies on a cycle of density at most
$\operatorname{TargetDen}$. For any family satisfying these hypotheses,
there are finitely many actual transient words $P_i$, matched cycle words
$V_i$, and terminal phase words $S_i$ such that

```math
\exists k_0\ \forall k\ge k_0:
\quad \mathcal F_k\subseteq
\bigcup_i\{P_iV_i^\ell S_i:\ell\in\mathbb Z_{\ge0}\},\qquad
\frac{|V_i|_1}{|V_i|}=\operatorname{TargetDen}.
\tag{TRA-S92.1}
```

Here $\mathcal F_k$ denotes the words of the histories in the declared
family. The inclusion does not assert closure under insertion or deletion.

For an exact semilinearity statement, additionally take
$\operatorname{RankLen},\operatorname{RankOnes}\in\mathbb Z_{>0}$,
fix a finite set of integer offset pairs $(b_N,b_U)$ independent of rank,
and let $\mathcal F_k$ be the **complete** set of all actual positive-magnitude
histories ending in $\operatorname{TermSet}$ with

```math
(N,U)=(\operatorname{RankLen}k+b_N,\operatorname{RankOnes}k+b_U)
\quad\text{for one of the fixed offset pairs}.
\tag{TRA-S92.2}
```

There are no additional rank-dependent filters in this assertion.
For each renewal template and offset pair the permitted ranks are either
empty or eventually one arithmetic progression. Specifically, put
$N_i=|P_iS_i|$, $U_i=|P_iS_i|_1$. The exact branch equations are

```math
\begin{gathered}
\operatorname{RankLen}k+b_N=N_i+\ell|V_i|,\qquad
\operatorname{RankOnes}k+b_U=U_i+\ell|V_i|_1,\\
|V_i|_1(b_N-N_i)=|V_i|(b_U-U_i),\qquad
\operatorname{RankLen}k\equiv N_i-b_N\pmod{|V_i|},\\
\operatorname{RankStep}_i=
\frac{|V_i|}{\gcd(|V_i|,\operatorname{RankLen})}.
\end{gathered}
\tag{TRA-S92.3}
```

Compatibility and a soluble congruence are necessary; density matching
alone does not guarantee a nonempty branch. Beyond the finite initial
part, the complete length/weight grading is a finite union of arithmetic
rays, hence semilinear. One-rank renewal for this primitive cycle occurs
exactly when

```math
\operatorname{RankStep}_i=1
\iff (\operatorname{RankLen},\operatorname{RankOnes})
=d(|V_i|,|V_i|_1)\text{ for some }d\in\mathbb Z_{>0}.
\tag{TRA-S92.4}
```

**Proof.** `TRA-S90` makes the endpoint periodic at large rank. The finite
terminal set meets only finitely many cycles. `TRA-S91` eliminates the
less dense cycles and bounds the transient for every matched one. An
integer magnitude has at most two predecessors, $2y$ and the admissible
odd integer $(2y+1)/3$. Bounded transient length and finitely many cycle
entry states therefore give finitely many actual transient words and starts.
The terminal phase segment has length below the cycle period. This proves
containment and bounds the starts without affordability.

Under (TRA-S92.2), every insertion of full circuits in an actual template
is still actual and ends at the same terminal; membership is decided solely
by the displayed grading. Eliminating $\ell$ gives (TRA-S92.3). A soluble
linear congruence has the stated rank step; the inequalities $k,\ell\ge0$
remove only an initial interval. Conversely every sufficiently large family
member has one of these templates. This proves exact eventual classification.
The divisibility condition for rank step one and matched densities gives
(TRA-S92.4).

**Discussion.** Incoming-order, canonical-budget, surplus or other retained
filters need their own preservation or eventual-periodicity theorem before
replacing containment by exact classification. In the present head class,
`TRA-S85`/`S76` supply deletion/extension preservation, and `TRA-S88`
already gives the stronger effective rank-one bijection. Its actual prefix
has rates $(3,2)$, eventually ends at magnitude five, and uses the matched
cycle of period three and weight two. That specialization does not classify
other terminal cycles from finite orbit observations, or establish the
unexecuted 21-seed inventory.

## TRA-S92a. Bounded Affine Errors Do Not Imply Semilinearity

**Status: Falsified as an unrestricted inference; counterexample proved.**
The implication from (TRA-RNC.3), finite terminals and matched cycle density
to semilinearity of an arbitrarily specified rank family is false. Let
$V=101$, starting at magnitude seven, and for each $k\ge1$ take the actual
word

```math
P_k=\begin{cases}
V^k1,&k\in\{2^m:m\in\mathbb Z_{\ge0}\},\\
V^k,&\text{otherwise}.
\end{cases}
\quad
(N_k,U_k)=\begin{cases}(3k+1,2k+1),&k\text{ a power of two},\\
(3k,2k),&\text{otherwise}.
\end{cases}
\tag{TRA-S92a.1}
```

Terminals are ten and seven, on the same matched density-$2/3$ cycle.
Nevertheless the length/weight grading of this family is not eventually
semilinear.

**Proof.** The circuit $101$ takes seven back to seven, and the extra odd
step takes seven to ten. All stated affine errors are bounded by one.
On the line $N=3k$, $U=2k$, the occurring ranks are precisely the
nonpowers of two. This set is not eventually periodic: for any proposed
positive period, a sufficiently large power of two plus that period lies
strictly between consecutive powers of two. An eventual finite union of
integer linear sets, intersected with this line and indexed by $k$, is
ultimately periodic (each one-dimensional finitely generated additive monoid
is eventually periodic). Thus the claimed semilinearity fails. The same
obstruction persists if all histories with these prescribed rank-dependent
gradings are included: the available gradings are unchanged.

## TRA-S93. Denser Terminal Cycles Permit Unbounded Transients

**Bound Result.** **Status: Proved counterfamily.** For every $k\ge1$,

```math
\begin{gathered}
y_0=2^k,\qquad P_k=0^k1^{2k},\qquad y_{3k}=1,\\
|P_k|=3k,\qquad |P_k|_1=2k,\qquad
\operatorname{TargetDen}=2/3>1/\lambda_3,\\
\operatorname{PreLen}=k,\qquad\operatorname{PreOnes}=0,\qquad
\operatorname{CycleDen}(\{1\})=1>2/3.
\end{gathered}
\tag{TRA-S93.1}
```

Thus finite terminals and supercritical total composition do not imply a
uniform transient bound or a finite collection of fixed transient seeds.

**Proof.** Exactly $k$ halvings take $2^k$ to one, where every subsequent
step is odd and fixed. The transient is unbounded and its zero odd density
compensates for the denser periodic tail. No current head corridor or
positive physical-admission condition is asserted for this counterfamily.

## TRA-S94. Corrected Drift Criterion And Positive-Row Boundary

**Bound Result.** **Status: Proved.** For a word $P$ in (TRA-RNC.1) define

```math
\begin{gathered}
\operatorname{Drift}(P):=U\lambda_3-N,\\
\operatorname{DriftLoss}(K,U):=
U\log_2\!\frac{3}{3-1/K}-\log_2\operatorname{SmallLoss}(K).
\end{gathered}
\tag{TRA-S94.1}
```

For any odd $K\ge3$,

```math
\begin{gathered}
\text{nonrepetition}\quad\Longrightarrow\quad
\log_2 y_N\ge\log_2 y_0+
\operatorname{Drift}(P)-\operatorname{DriftLoss}(K,U),\\
\operatorname{Drift}(P)-\operatorname{DriftLoss}(K,U)>
\log_2 y_N
\quad\Longrightarrow\quad\text{repetition by the endpoint}.
\end{gathered}
\tag{TRA-S94.2}
```

The cutoff may vary between paths. For a sequence, a sufficient recurrence
gate is that the left side minus $\log_2 y_N$ tends to $+\infty$.
The exact multiplicative correction, for arbitrary actual paths, is

```math
\log_2(y_N/y_0)=\operatorname{Drift}(P)
-\sum_{\substack{0\le\ell<N\\y_\ell\text{ odd}}}
\log_2\!\frac{3y_\ell}{3y_\ell-1}.
\tag{TRA-S94.3}
```

For a full positive-$D$ row, independently of this negative model,

```math
D=2^n-3^u>0\quad\Longrightarrow\quad
\frac un<\frac1{\lambda_3},\qquad
\operatorname{Drift}(w)=u\lambda_3-n=-\varepsilon_{n,u}<0.
\tag{TRA-S94.4}
```

**Proof.** Taking logarithms in `TRA-S89` proves (TRA-S94.2), using
$y_0\ge1$ for the implication. Multiplication of the exact odd and even
step ratios gives (TRA-S94.3). The determinant inequality is equivalent
to $n>u\lambda_3$, proving (TRA-S94.4).

**Discussion.** Uncorrected drift tending to infinity does not, from these
estimates alone, supply the recurrence gate: terminal growth and the loss
term must be controlled relative to it. A subexponential terminal bound
suffices for fixed supercritical density by `TRA-S90`, but need not be small
relative to a vanishing-density-gap drift. No necessity of a suitable
subsegment in a positive zero witness, or preservation of its full target
under a stabilized repair, is proved here.

## TRA-S95. Distinct Odd Departures Give A Cutoff-Free Bound

**Bound Result.** **Status: Proved.** Retain the actual magnitude path
of (TRA-RNC.1). For integers $0\le U\le N$ define

```math
\begin{gathered}
\operatorname{DistinctScore}(N,U):=
2^{-N}\prod_{j=1}^{U}\left(3-\frac1{2j+1}\right),\\
\operatorname{DistinctLoss}(U):=
\prod_{j=1}^{U}\left(1-\frac1{3(2j+1)}\right),\qquad
\operatorname{DistinctScore}(N,U)=
\frac{3^U}{2^N}\operatorname{DistinctLoss}(U).
\end{gathered}
\tag{TRA-S95.1}
```

Empty products equal one. Then

```math
\begin{gathered}
\text{nonrepetition}\Longrightarrow
y_N\ge y_0\operatorname{DistinctScore}(N,U),\\
\operatorname{DistinctScore}(N,U)\ge
2^{-N}\operatorname{SmallLoss}(K)(3-1/K)^U
\quad(K\ge3\text{ odd}),\\
0<\operatorname{DistinctLoss}(U)\le
\left(\frac3{2U+3}\right)^{1/6},\qquad
U\ge1\Longrightarrow\operatorname{DistinctLoss}(U)\le8/9.
\end{gathered}
\tag{TRA-S95.2}
```

**Proof.** Under nonrepetition, no departure can be from magnitude one,
which is fixed. The $U$ distinct odd departure magnitudes, sorted
increasingly, are at least $3,5,\ldots,2U+1$. The factor $3-1/y$
increases with $y$; multiplication proves the first inequality.

For the cutoff comparison put $q=(K-1)/2$ and $f(y)=3-1/y$.
The cutoff numerator product is
$\prod_{j=0}^{q-1}f(2j+1)\,f(K)^{U-q}$.
If $q\le U$, its first $q$ factors are at most the first $q$ factors
of $\prod_{j=1}^Uf(2j+1)$ and its remaining floor factors are at most
the remaining ones. If $q>U$, separate the first $U$ factors and the
remaining $q-U$ ratios $f(2j+1)/f(K)<1$; again it is no larger.
This proves dominance, including $U=0$.

Finally $\log(1-v)\le-v$ and
$\sum_{j=1}^U(2j+1)^{-1}\ge
\int_1^{U+1}(2t+1)^{-1}\,dt
=\frac12\log((2U+3)/3)$ give the power bound.
For $U\ge1$ the first loss factor is $8/9$ and all others are below one.

**Discussion.** This is a sufficient recurrence bound, not the exact
minimum over dynamically realizable distinct paths. It does not construct
a negative representation or bound its terminal. Retaining a larger
certified $y_0$ can strengthen the resulting terminal test.

## TRA-S96. Balanced Positive Rows Bound Every Segment Allowance

**Bound Result.** **Status: Proved.** Let $n,u\in\mathbb Z_{>0}$,
$u<n$, $2^n>3^u$, and define the periodic binary word

```math
w_j=\left\lceil\frac{(j+1)u}{n}\right\rceil
-\left\lceil\frac{ju}{n}\right\rceil,\qquad j\in\mathbb Z.
\tag{TRA-S96.1}
```

Its length-$n$ root is canonical. Every finite segment of length $N\ge1$
and weight $U$, including segments spanning multiple laps, satisfies

```math
\begin{gathered}
U\le\left\lceil Nu/n\right\rceil<Nu/n+1,\qquad
3^U/2^N<3,\\
\operatorname{DistinctScore}(N,U)
<3\left(\frac3{2U+3}\right)^{1/6},\qquad
\operatorname{DistinctScore}(N,U)<8/3.
\end{gathered}
\tag{TRA-S96.2}
```

More generally, for any segment family satisfying
$U\le\alpha N+C$ with fixed $0\le\alpha<1/\lambda_3$ and $C\ge0$,

```math
\operatorname{DistinctScore}(N,U)\le
3^C2^{-(1-\alpha\lambda_3)N}
\left(\frac3{2U+3}\right)^{1/6}.
\tag{TRA-S96.3}
```

**Proof.** Periodicity and the binary alphabet follow directly from
$0<u/n<1$. Prefix weight is $\lceil tu/n\rceil$, so
$n|w_{[0,t)}|_1-ut\ge0$. A segment weight is a difference of two
ceilings; it is at most $\lceil Nu/n\rceil$, which is strictly less
than $Nu/n+1$. Since $u\lambda_3/n<1$, its uncorrected multiplicative
drift is strictly below three. Apply TRA-S95 for the first score bound.
For $U\ge1$ use the loss bound $8/9$ to obtain the strict $8/3$
bound; for $U=0$ the score is $2^{-N}\le1/2$.
The same substitution with $U\le\alpha N+C$ proves (TRA-S96.3).

**Discussion.** These words exist on every positive-$D$ row, including
the coprime rows when that hypothesis is imposed. Thus canonical legality
alone cannot force an arbitrarily large allowance in this composition
gate; growing segment weight instead incurs polynomial loss even as the
density gap vanishes. No membership in a surviving observation class or
in the zero fiber is asserted. This is not a bound on actual terminal
magnitudes or a limitation of all state-sensitive recurrence tests.

## TRA-S97 — Fixed-Channel Composition And Reconstruction Boundary

**Status: Proved.** Use the row domain (TRA-SC.1); no observation,
critical-cut, state-window or zero hypothesis is imposed. Import the
legal-language correspondence `IA-R2.10`–`IA-R2.10a` and the temporal
channel length identity `XRS-R19`. Explicitly, put

```math
a_t=\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor,\qquad
L_0=L_u=0,\quad L_t\in\mathbb Z_{\ge0},\quad L_{t+1}\le L_t+a_t,
\qquad g_t(L)=a_t+L_t-L_{t+1},\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t(L)}.
\tag{TRA-S97.1}
```

For a fixed odd-phase block $B=[t_0,t_1)$,
$0\le t_0<t_1\le u$, define
$u(B)=t_1-t_0$, $A_B=\sum_{t\in B}a_t$,
$W_B(L)=\prod_{t\in B}10^{g_t(L)}$ and
$n(B;L)=|W_B(L)|$. Then

```math
\begin{aligned}
n(B;L)&=u(B)+A_B+L_{t_0}-L_{t_1},\\
\frac{3^{u(B)}}{2^{n(B;L)}}
&=2^{L_{t_1}-L_{t_0}}
\frac{3^{u(B)}}{2^{u(B)+A_B}},\\
\operatorname{DistinctScore}(n(B;L),u(B))
&=2^{L_{t_1}-L_{t_0}}
\operatorname{DistinctScore}(u(B)+A_B,u(B)).
\end{aligned}
\tag{TRA-S97.2}
```

Here $\operatorname{DistinctScore}(N,U)=
2^{-N}\prod_{j=1}^{U}(3-1/(2j+1))$ as in TRA-S95; the score
identity is algebraic and does not assert an actual negative itinerary.
For any function $F$ of length and weight,

```math
\bigl(L_{t_0},L_{t_1}\bigr)=\bigl(K_{t_0},K_{t_1}\bigr)
\Longrightarrow
F(n(B;L),u(B))=F(n(B;K),u(B)).
\tag{TRA-S97.3}
```

Such a fixed channel need not determine the numerator. On $(n,u)=(5,3)$,
with $B=[1,3)$ and displayed height arrays including their final zero,

```math
\begin{array}{c|c|c|c|c}
L&w(L)&W_B(L)&\rho(W_B(L))&[\rho(w(L))]_5\\\hline
(0,0,0,0)&11010&1010&7&3\\
(0,0,1,0)&11100&1100&5&4
\end{array}
\qquad
n(B;L)=4,\quad u(B)=2,\quad L_1=L_3=0.
\tag{TRA-S97.4}
```

In contrast, the complete indexed adjacent-channel length data reconstruct
$L$:

```math
L_t=\sum_{s=0}^{t-1}\bigl(1+a_s-n([s,s+1);L)\bigr),
\qquad 0\le t\le u.
\tag{TRA-S97.5}
```

**Proof.** Summing $1+g_t(L)$ over $B$ telescopes to the first identity
in (TRA-S97.2). Substitution into the two products proves the remaining
identities and (TRA-S97.3). In (TRA-S97.4), $a=(0,1,1)$, so both arrays
are legal. The local numerators are $3+4=7$ and $3+2=5$; the full
numerators are $23$ and $19$, and $D=5$. Finally,
$L_{s+1}-L_s=1+a_s-n([s,s+1);L)$; summation from $L_0=0$ proves
(TRA-S97.5).

**Discussion.** This is fixed-channel numerator nonresolution, not a
zero/nonzero collision theorem: both example words have nonzero residue.
A composition score may still reject an entire channel using an additional
necessary condition. Indexed adjacent lengths retain the full legal word;
no impossibility theorem for all segment-based methods follows. Blocks
here run from one odd-phase cut to another; arbitrary physical cuts require
their separate endpoint data.
