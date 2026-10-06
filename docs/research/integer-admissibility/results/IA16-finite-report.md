# IA 16 Finite Compute Report

Date: 2026-09-04

Status: current consolidated theory-handoff report; exact only on the stated
finite domains

[`Packet 14`](../state-packets/ia-state-packet-14.md) and
[`Theory Delta 02`](../state-packets/ia-state-delta-14-02.md) supply
$n,u,z,D$, the legal bridge set
$\mathcal L_{u,z}$, $w(L)$, $I(L)$, boundary carriers, $P$, $J(P)$, $E_D$,
$\rho^\pm$, $W_{u,z}$, $N_{\mathrm{env}}$, $\operatorname{Var}$, $t_D$,
$r_D$, $\mathcal H_{\mathrm{root}}$, $\mathcal C_q^{(h)}$, $d_g$, $u_g$,
and $M_h^\pm$. Definitions introduced below are local to their named
section. Each section's displayed row or row set is its complete parameter
scope. The notation $[x]_m$ means the representative in
$\{0,\ldots,m-1\}$. For any displayed row and
$A\subseteq\mathcal L_{u,z}$, use the bridge-image shorthand

```math
E_D(A):=\{E_D(I(L)):L\in A\}.
```

Write `SPRP16` for the conjunction of the strong probable-prime tests at all
bases in

```math
\{2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53\}.
```

## XRS-E1. Full Phase Versus Proper Marginals

**Status: Empirical — exhaustive on the stated finite domain.**

**Result Statement.** On

```math
(n,u,z,D)=(27,17,10,5{,}077{,}565),\qquad
|\mathcal L_{17,10}|=312{,}455,
```

the occupied low-, middle-, and high-numerator controls have endpoint residues

```math
(a_{\mathrm{low}},a_{\mathrm{middle}},a_{\mathrm{high}})
=(2{,}069{,}966,343{,}122,63{,}251).
\tag{XRS-E1.1}
```

Put

```math
\operatorname{TargetPanel}_{\mathrm{XRS1}}
:=\{0,a_{\mathrm{low}},a_{\mathrm{middle}},a_{\mathrm{high}}\}.
```

At the boundary cut $(b,c)=(2,1)$, use retained-variable threshold $3$ and
the proper unitary splits

```math
\operatorname{UnitDiv}(D)
:=\{Q\in\mathbb Z:1<Q<D,\ Q\mid D,\ \gcd(Q,D/Q)=1\}
=\{5,71,355,14{,}303,71{,}515,1{,}015{,}513\}.
\tag{XRS-E1.2}
```

Let $\mathscr B_{2,1}$ be the nonempty physical partition of
$\mathcal L_{17,10}$ by length-$2$ prefix and final-$1$ suffix; its carrier
modulus is $12$. Let $\mathscr T_{2,1}$ contain $\mathscr B_{2,1}$ and every
carrier reached from it by prefix or suffix refinement. For
$C\in\mathscr T_{2,1}$, let
$b(C)$ and $c(C)$ be its prefix and suffix depths, and define

```math
\begin{aligned}
\mathcal A(C)
&:=\{\mathrm{prefix}:b(C)<n\}
\cup\{\mathrm{suffix}:c(C)<u\},\\
(b_\alpha,c_\alpha)
&:=
\begin{cases}
(b(C)+1,c(C)),&\alpha=\mathrm{prefix},\\
(b(C),c(C)+1),&\alpha=\mathrm{suffix},
\end{cases}\\
\operatorname{Child}_\alpha(C)
&:=\{\text{nonempty classes of }C
\text{ with equal boundary data at }(b_\alpha,c_\alpha)\}.
\end{aligned}
```

Set $M(C):=2^{b(C)}3^{c(C)}$ and

```math
W(C):=\frac{\rho^+(C)-\rho^-(C)}{M(C)},\qquad
\phi_K(C;a):=[M(C)^{-1}(a-\rho^-(C))]_K
\qquad(K\in\{D\}\cup\operatorname{UnitDiv}(D)).
```

For $a\in\operatorname{TargetPanel}_{\mathrm{XRS1}}$, the false-hard roots are

```math
\mathcal R_a:=
\{C\in\mathscr B_{2,1}:
N_{\mathrm{env}}(\phi_D(C;a);W(C))>0,\ a\notin E_D(C)\}.
```

For $C\in\mathscr T_{2,1}$,
$a\in\operatorname{TargetPanel}_{\mathrm{XRS1}}$, and
$\mu\in\{D,\mathrm{marg}\}$, the terminal predicates are

```math
\begin{aligned}
\operatorname{Miss}_D(C;a)
&:\iff W(C)<D\ \land\ \phi_D(C;a)>W(C),\\
\operatorname{Miss}_{\mathrm{marg}}(C;a)
&:\iff\exists Q\in\operatorname{UnitDiv}(D):\
W(C)<Q\ \land\ \phi_Q(C;a)>W(C).
\end{aligned}
```

For $C\in\mathscr T_{2,1}$,
$a\in\operatorname{TargetPanel}_{\mathrm{XRS1}}$, and
$\mu\in\{D,\mathrm{marg}\}$, define lexicographically

```math
V_\mu(C;a):=
\max_{\alpha\in\mathcal A(C)}
\min_{C'\in\operatorname{Child}_\alpha(C)}
\begin{cases}
(\operatorname{Var}(C'),|C'|),&\operatorname{Miss}_\mu(C';a),\\
V_\mu(C';a),&\text{otherwise},
\end{cases}
```

with exhausted surviving nodes assigned $(-1,0)$. Write $\nu_\mu(C;a)$ for
the first coordinate of $V_\mu(C;a)$ and set

```math
N_\mu(a):=|\{C\in\mathcal R_a:\nu_\mu(C;a)\ge3\}|.
```

The exact counts are:

```math
\begin{array}{c|r|r|r|r}
a&|\mathcal R_a|&N_D(a)&N_{\mathrm{marg}}(a)&N_D(a)-N_{\mathrm{marg}}(a)\\ \hline
0&2752&2119&2113&6\\
a_{\mathrm{low}}&2761&2142&2135&7\\
a_{\mathrm{middle}}&2750&2114&2098&16\\
a_{\mathrm{high}}&2746&2098&2091&7
\end{array}
\tag{XRS-E1.3}
```

Across $a\in\operatorname{TargetPanel}_{\mathrm{XRS1}}$, all $36$ roots satisfying
$\nu_D(C;a)\ge3>\nu_{\mathrm{marg}}(C;a)$ contain an optimal full-$D$ leaf
with no proper marginal miss. For
$a\in\operatorname{TargetPanel}_{\mathrm{XRS1}}$, with
$\operatorname{med}$ denoting the lower median, define

```math
\operatorname{GameSummary}_{\mathrm{XRS1}}(a):=
\left(
\min_{C\in\mathcal R_a}\nu_D(C;a),
\operatorname{med}_{C\in\mathcal R_a}\nu_D(C;a),
\max_{C\in\mathcal R_a}\nu_D(C;a),
\min_{C\in\mathcal R_a}\nu_{\mathrm{marg}}(C;a),
\operatorname{med}_{C\in\mathcal R_a}\nu_{\mathrm{marg}}(C;a),
\max_{C\in\mathcal R_a}\nu_{\mathrm{marg}}(C;a),
\max_{C\in\mathcal R_a}(\nu_D(C;a)-\nu_{\mathrm{marg}}(C;a))
\right),
```

The computed vectors satisfy

```math
\operatorname{GameSummary}_{\mathrm{XRS1}}(0)
=(1,4,12,1,4,10,5)
=\operatorname{GameSummary}_{\mathrm{XRS1}}(a_{\mathrm{low}})
\tag{XRS-E1.4}
```

Thus the zero-target summary is attained by an occupied control; $633$ zero
roots remain below threshold even for the full-$D$ oracle.

**Critical note.** Exact determinant carry changes this finite properness
class but is not zero-selective on the audited row.

## XRS-E2. Prime-Typed Local Phase Gaps

**Status: Empirical — exact on one finite neighborhood; primality conditional.**

**Result Statement.** On

```math
(n,u,z)=(116,73,43),\qquad
D=15491551101739718820967497643203613,
```

let $L_*=(L_i)_{i\in\mathbb Z/73\mathbb Z}$ be the legal seed. Display it as
the endpoint-marked path $(L_0,\ldots,L_{73})$ with $L_{73}=L_0=0$ and
nonzero coordinates

```math
\{(i,L_i):L_i\ne0\}
=\{(12,1),(13,1),(19,1),(20,1),(23,1),(24,2),(25,2),(28,1),
(33,1),(45,1),(46,2),(47,2),(53,1),(57,1),(62,1),(72,1)\}.
\tag{XRS-E2.1}
```

Two legal bridges are adjacent when they differ by $\pm1$ in exactly one
internal bridge coordinate. Let $B_r$ be the bridges at graph distance at
most $r$ from $L_*$, $0\le r\le3$. For
$a,p\in\mathbb Z/D\mathbb Z$, put

```math
\begin{aligned}
P_r&:=\{E_D(I(L)):L\in B_r\},\\
d_D(a,p)&:=\min\{[a-p]_D,[p-a]_D\},\\
P_r^{(-a)}&:=
\begin{cases}
P_r\setminus\{a\},&a\in P_r,\\
P_r,&a\notin P_r,
\end{cases}\\
\mathcal A_r&:=\{a\in\mathbb Z/D\mathbb Z:P_r^{(-a)}\ne\varnothing\},\\
G_r(a)&:=\min_{p\in P_r^{(-a)}}d_D(a,p)
\qquad(a\in\mathcal A_r).
\end{aligned}
```

Then

```math
\begin{array}{c|r|r|r|r}
r&|B_r|&G_r(0)&\max_{a\in\mathcal A_r\setminus\{0\}}G_r(a)&
|\{a\in\mathcal A_r\setminus\{0\}:G_r(a)\ge G_r(0)\}|\\ \hline
0&1&5190868186007955613532969314307276&
7745775550869859410483748821601806&
5109814729723807593901559014589061\\
1&42&37104367909613386892501683006918&
664502539626537818366245311089783&
12520814996454476120728067454495641\\
2&900&373876861484147906987458200276&
66604142001731660371543716662517&
14835510988131160689149828290173944\\
3&13105&74721641708439704425322731463&
7416004045222398797385126293118&
13650469182010357566236919471762008
\end{array}
\tag{XRS-E2.2}
```

Every map $L\mapsto E_D(I(L))$ on $B_r$ is injective and omits zero.

**Critical note.** The scalar gap does not isolate zero. The displayed $D$
passes `SPRP16` but is not proved prime; the row is outside the proved
cycle-facing survivor strip.

## TFT-E1. Root-Excluded And Residual Hole Families

**Status: Empirical — exhaustive on the stated finite domains.**

**Result Statement.** For all coprime positive rows

```math
5\le n\le1000,\qquad n=u+z,\qquad 0<z<u,\qquad
\gcd(u,z)=1,\qquad D=2^n-3^u>1,
```

the inherited family $\mathcal H_{\mathrm{root}}(u,z)$ is nonempty on

```math
30{,}416\text{ of }39{,}826\text{ rows}.
\tag{TFT-E1.1}
```

Let $\mathscr S_{16}$ be the rows in this census with $100\le n\le1000$
whose $D$ passes `SPRP16`, ordered lexicographically by $(n,u)$, and write
its enumeration as
$((n_\ell,u_\ell,z_\ell))_{1\le\ell\le|\mathscr S_{16}|}$. Define
$\operatorname{RootZeroFlag}(u,z)
:=\mathbf1_{\{0\in\mathcal H_{\mathrm{root}}(u,z)\}}$. Then

```math
|\mathscr S_{16}|=392,\qquad
\sum_{(n,u,z)\in\mathscr S_{16}}\operatorname{RootZeroFlag}(u,z)=275,\qquad
\sum_{(n,u,z)\in\mathscr S_{16}}(1-\operatorname{RootZeroFlag}(u,z))=117,\\
|\{2\le\ell\le392:
\operatorname{RootZeroFlag}(u_\ell,z_\ell)
\ne\operatorname{RootZeroFlag}(u_{\ell-1},z_{\ell-1})\}|=164.
\tag{TFT-E1.2}
```

Both values of $\operatorname{RootZeroFlag}$ occur in every bin
$100k\le n<100(k+1)$, $1\le k\le9$. The first rows in $\mathscr S_{16}$
with flag $1$ and flag $0$ are

```math
(101,53,48),\qquad(103,63,40).
\tag{TFT-E1.3}
```

Let

```math
\mathscr S_{\mathrm{img}}
:=\{(n,u,z):5\le n\le23,\ 0<z<u,\ n=u+z,\ \gcd(u,z)=1,\ D>1\}
\cup\{(27,17,10)\}.
```

For each $(n,u,z)\in\mathscr S_{\mathrm{img}}$, define

```math
\begin{aligned}
H_{u,z}&:=(\mathbb Z/D\mathbb Z)\setminus E_D(\mathcal L_{u,z}),\\
H_{u,z}^{\mathrm{root}}
&:=H_{u,z}\cap\mathcal H_{\mathrm{root}}(u,z),\\
H_{u,z}^{\mathrm{res}}
&:=H_{u,z}\setminus\mathcal H_{\mathrm{root}}(u,z).
\end{aligned}
```

Then $|\mathscr S_{\mathrm{img}}|=23$, and complete endpoint enumeration gives

```math
\begin{aligned}
\sum_{(n,u,z)\in\mathscr S_{\mathrm{img}}}|\mathcal L_{u,z}|&=528{,}700,\\
\sum_{(n,u,z)\in\mathscr S_{\mathrm{img}}}|E_D(\mathcal L_{u,z})|&=523{,}581,\\
\sum_{(n,u,z)\in\mathscr S_{\mathrm{img}}}|H_{u,z}|&=29{,}869{,}366,\\
\sum_{(n,u,z)\in\mathscr S_{\mathrm{img}}}|H_{u,z}^{\mathrm{root}}|
&=13{,}803{,}423,\\
\sum_{(n,u,z)\in\mathscr S_{\mathrm{img}}}|H_{u,z}^{\mathrm{res}}|
&=16{,}065{,}943.
\end{aligned}
\tag{TFT-E1.4}
```

Zero is absent on all $23$ complete rows. Interpreting integers as residues
modulo each row's $D$, no target in $\{\pm1,\ldots,\pm8\}$ is absent on all
$23$ rows.

**Critical note.** Large exact excluded families exist, but their finite zero
membership is nonuniform and does not supply a generic zero law.

## TFT-E2. Matched Missing-Target Decision Frontier

**Status: Empirical — exact on one complete finite row.**

**Result Statement.** On

```math
(n,u,z,D)=(22,13,9,2{,}599{,}981),\qquad
|P|=48,\qquad |J(P)|=22{,}610,
```

the selected targets satisfy

```math
\{0,D-228\}\subseteq
(\mathbb Z/D\mathbb Z)\setminus E_D(J(P)).
```

Their phases and deficits are

```math
\begin{array}{c|r|r}
a&t_D(a)&r_D(a)\\ \hline
0&96{,}274&1{,}553{,}453\\
D-228&1{,}246{,}898&402{,}829
\end{array}.
\tag{TFT-E2.1}
```

```math
\forall a\in\{0,D-228\},\ \forall h\in\{0,\ldots,6\}:\qquad
a\notin\mathcal C_1^{(h)}(\varnothing,P).
\tag{TFT-E2.2}
```

For the root state, define the root-allowed deficit image

```math
\widehat{\mathcal C}_q^{(h)}
:=\{r_D(a):a\in\mathcal C_q^{(h)}(\varnothing,P),\ t_D(a)\le W_{u,z}\}
\qquad(q\in\mathbb Z_{\ge1},\ h\in\mathbb Z_{\ge0}).
```

The exact proper depth-three deficit family is

```math
\widehat{\mathcal C}_2^{(3)}
=[1025,2559]\cup[2561,3071]\cup[4609,4863]\cup[6913,7167],
\tag{TFT-E2.3}
```

For integers $r,s$, put $[r,s]_{\mathbb Z}:=\{k\in\mathbb Z:r\le k\le s\}$,
with the set empty when $r>s$. For $g\in P$, set

```math
q_g:=\min\bigl(
|\{I\in J(P):g\in I\}|,
|\{I\in J(P):g\notin I\}|
\bigr),\qquad
\mathcal G_g:=[W_{u,z}-u_g+1,d_g-1]_{\mathbb Z}.
```

The proper one-cell gap family is empty:

```math
\bigcup_{g\in P:q_g\ge2}\mathcal G_g=\varnothing.
```

For $a\in\{0,D-228\}$ and $h\in\mathbb Z_{\ge0}$, define the fixed-pivot
survivor set using the inherited boundary-antichain maxima $M_h^\pm$:

```math
\operatorname{PivotSurvivors}_h(a):=
\{J\in J(P):M_h^+(J)\le t_D(a),\
M_h^-(J)\le W_{u,z}-t_D(a)\}.
```

Its exact cardinalities are

```math
\begin{array}{c|rrrrrrr}
a\backslash h&0&1&2&3&4&5&6\\ \hline
0&22610&32&6&6&6&6&6\\
D-228&22610&17836&7603&3364&1249&310&36
\end{array}.
\tag{TFT-E2.4}
```

Thus

```math
|\operatorname{PivotSurvivors}_7(D-228)|=0,\qquad
|\operatorname{PivotSurvivors}_7(0)|\le3,\qquad
|\operatorname{PivotSurvivors}_8(0)|=0.
```

**Critical note.** The declared certificate class treats zero and a nonzero
missing target alike through depth $6$. Fixed-pivot explanations end shallowly;
the adaptive outcome beyond depth $6$ is open.

## Scope Boundary

These statements are exact only on the displayed finite domains. They prove
no zero uniqueness, asymptotic row law, prime-value supply, actual-cycle
obstruction, or generic Collatz exclusion.
