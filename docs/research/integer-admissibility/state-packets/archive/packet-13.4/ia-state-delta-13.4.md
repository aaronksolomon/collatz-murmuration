# Integer Admissibility — Delta After State Packet 13.4

Date: 2026-08-26

Status: draft theory-register supplement; not a state packet or external
handoff

Baseline: State Packet 13.4, retained byte-unchanged

## 1. Boundary And Common Context

Packet 13.4 ends at `EIS-R30` and `XRS-R19` and contains no Borel--Hall
theorem layer. This delta records exactly the later theorem boundary

```math
\boxed{
\mathrm{EIS\!-!R31}\text{--}\mathrm{EIS\!-!R34},\qquad
\mathrm{XRS\!-!R20}\text{--}\mathrm{XRS\!-!R24},\qquad
\mathrm{BHC\!-!R1}\text{--}\mathrm{BHC\!-!R13}.}
\tag{D13.4.1}
```

Unless a statement says otherwise, assume

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{D13.4.2}
```

Let $w=w_0\cdots w_{n-1}\in\{0,1\}^n$ have weight $u$. Write
$|W|_1$ for the weight of a finite word $W$, $w^{(t)}$ for rotation by $t$,
and $[a]_D$ for the residue class of $a$ modulo $D$. Put

```math
T_W(x):=\frac{3^{|W|_1}x+\rho(W)}{2^{|W|}},\qquad
\rho(W):=\sum_{\substack{0\le i<|W|\\W_i=1}}
2^i3^{|W[i+1:|W|]|_1}.
\tag{D13.4.3}
```

Let $\mathcal L_{u,z}$ be the canonical legal-profile language and $w(L)$
its canonical rooted word. The number of legal profiles is
$|\mathcal L_{u,z}|=n^{-1}\binom nu$. Put

```math
\operatorname{Cof}_D(w):=\frac D{\gcd(D,\rho(w))},\qquad
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor.
\tag{D13.4.4}
```

For $r_t(w):=|w[t+1:n]|_1$, set $x_0:=\rho(w)/D$ and extend cyclically by

```math
x_{t+1}:=\frac{3^{w_t}x_t+w_t}{2},\qquad x_n=x_0,
\qquad
c_t^{\mathrm{orb}}:=
\begin{cases}
x_{t+1},&w_t=0,\\
x_{t+1}-x_t=(x_t+1)/2,&w_t=1.
\end{cases}
\tag{D13.4.4a}
```

The rational cyclic carry polynomial is

```math
\operatorname{Car}^{\mathbb Q}_w(X)
:=\sum_{t=0}^{n-1}c_t^{\mathrm{orb}}X^t(X+1)^{r_t(w)}.
\tag{D13.4.4b}
```

Also define

```math
\begin{aligned}
\operatorname{CanWord}_{u,z}
&:=\{w(L):L\in\mathcal L_{u,z}\},\\
\operatorname{Hit}_{u,z}(D)
&:=\#\{W\in\operatorname{CanWord}_{u,z}:D\mid\rho(W)\},\\
N_{\rho,D}^{\mathrm{root}}(0)
&:=\#\{w\in\{0,1\}^n:|w|_1=u,\ D\mid\rho(w)\}.
\end{aligned}
\tag{D13.4.4c}
```

All representation-category statements below use an algebraically closed
field of characteristic zero. Statements involving legal Pascal cells
additionally assume $z>1$.

## 2. Exact Legal Pascal Span And Carry Boundary

### 2.1 Signed legal image (`EIS-R31`)

For the established signed legal Pascal map
$\operatorname{RelPoly}_{u,z}:\mathbb Z[X]_{\le n-1}\to
\mathbb Z[X]_{\le n-1}/\operatorname{Span}^{\mathrm{leg}}_{u,z}$,

```math
\boxed{
\operatorname{Span}^{\mathrm{leg}}_{u,z}
=X^{k_{\mathrm{leg}}}(X+1)
\mathbb Z[X]_{\le n-k_{\mathrm{leg}}-2}.}
\tag{D13.4.5}
```

Thus, for $F=\sum_{j=0}^{n-1}c_jX^j$,

```math
\boxed{
\operatorname{RelPoly}_{u,z}(F)=0
\iff
c_0=\cdots=c_{k_{\mathrm{leg}}-1}=0
\ \land\ F(-1)=0.}
\tag{D13.4.6}
```

The image is saturated and

```math
\operatorname{rank}_{\mathbb Z}\operatorname{Span}^{\mathrm{leg}}_{u,z}
=n-k_{\mathrm{leg}}-1,\qquad
\mathbb Z[X]_{\le n-1}/\operatorname{Span}^{\mathrm{leg}}_{u,z}
\cong\mathbb Z^{k_{\mathrm{leg}}+1}.
\tag{D13.4.7}
```

### 2.2 Raw carry obstruction (`EIS-R32`)

Set

```math
\widehat{\operatorname{Car}}_w
:=\operatorname{Cof}_D(w)\operatorname{Car}^{\mathbb Q}_w
\in\mathbb Z_{>0}[X].
\tag{D13.4.8}
```

Its positive constant coefficient gives

```math
\boxed{
\operatorname{RelPoly}_{u,z}
(\widehat{\operatorname{Car}}_w)\ne0.}
\tag{D13.4.9}
```

On $D\mid\rho(w)$ the cofactor is one, so the raw integral carry is not in
the signed legal span. This excludes only the raw source; a transformed
source with proved integrality, rerooting, and legal meaning remains open.

### 2.3 Canonical signed projection (`EIS-R33`)

For $k=k_{\mathrm{leg}}$, define

```math
\operatorname{Low}_{<k}(F):=\sum_{j<k}[X^j]F\,X^j,\qquad
F_{\ge k}:=F-\operatorname{Low}_{<k}(F),
\tag{D13.4.10}
```

```math
\boxed{
\operatorname{Proj}^{\mathrm{leg}}_{u,z}(F)
:=F_{\ge k}-(-1)^kF_{\ge k}(-1)X^k.}
\tag{D13.4.11}
```

This is the integral idempotent projection in

```math
\boxed{
\mathbb Z[X]_{\le n-1}
=\operatorname{Span}^{\mathrm{leg}}_{u,z}
\oplus\bigl(\mathbb Z[X]_{<k}\oplus\mathbb ZX^k\bigr).}
\tag{D13.4.12}
```

It solves signed rectification only. Nonnegativity, $0/1$ incidence,
ideal/filter closure, containment, neutrality, decoding, and compatible
rerooting remain separate open layers.

### 2.4 Covariant rooted-ball kernel (`EIS-R34`)

For $0\le R\le(D-1)/2$, let

```math
\operatorname{Ball}_D(R)
:=\{y\bmod D:|\operatorname{cent}_D(y)|\le R\},
\qquad
\operatorname{RotMul}_j(w)
:=3^{|w[0:j]|_1}2^{-j}\pmod D,
\tag{D13.4.13}
```

where $\operatorname{cent}_D(y)\in(-D/2,D/2]$ is the centered
representative. Then

```math
\rho(w^{(j)})\equiv
\operatorname{RotMul}_j(w)\rho(w)\pmod D,\qquad
\operatorname{HitKer}_{w,R}(y)
:=\sum_{j=0}^{n-1}
\mathbf1_{\operatorname{Ball}_D(R)}
(\operatorname{RotMul}_j(w)y).
\tag{D13.4.14}
```

For target $\zeta\bmod D$,

```math
\sum_{j=0}^{n-1}
\mathbf1_{\operatorname{Ball}_D(R)}
\bigl(\rho(w^{(j)})-\operatorname{RotMul}_j(w)\zeta\bigr)
=\operatorname{HitKer}_{w,R}(\rho(w)-\zeta).
\tag{D13.4.15}
```

If the oriented arc between two roots has length $\ell$ and weight $v$, put

```math
\operatorname{ArcOv}_{\ell,v}(R)
:=\#\{(x,y)\in[-R,R]^2:3^vx\equiv2^\ell y\pmod D\}.
\tag{D13.4.16}
```

The exact no-wrap law is

```math
\boxed{
(3^v+2^\ell)R<D
\Longrightarrow
\operatorname{ArcOv}_{\ell,v}(R)
=2\left\lfloor\frac R{\max(2^\ell,3^v)}\right\rfloor+1.}
\tag{D13.4.17}
```

Writing $(\ell_{jk},v_{jk})$ for each rooted pair's arc type,

```math
\boxed{
\frac1D\sum_{\zeta\bmod D}
\binom{\operatorname{HitKer}_{w,R}(\rho(w)-\zeta)}2
=\frac1D\sum_{j<k}
\operatorname{ArcOv}_{\ell_{jk},v_{jk}}(R).}
\tag{D13.4.18}
```

Hence raw target-average pair multiplicity is determined by the cyclic arc
census. The centered self- and pair-incidence residuals both have target
mean zero. No pointwise zero residual or zero-exclusion theorem follows.

## 3. Exact Temporal And Physical-Cut State

### 3.1 Integral one-seam factorization (`XRS-R20`)

Define

```math
\operatorname{Def}_x(W)
:=\rho(W)-x(2^{|W|}-3^{|W|_1}).
\tag{D13.4.19}
```

For $W=UV$, $n_{\mathrm L}:=|U|$, and $u_{\mathrm R}:=|V|_1$,

```math
\boxed{
\operatorname{Def}_x(UV)
=3^{u_{\mathrm R}}\operatorname{Def}_x(U)
+2^{n_{\mathrm L}}\operatorname{Def}_x(V).}
\tag{D13.4.20}
```

For $x\in\mathbb Z$,

```math
\boxed{
\operatorname{Def}_x(UV)=0
\iff
\frac{\operatorname{Def}_x(U)}{2^{n_{\mathrm L}}}
=-\frac{\operatorname{Def}_x(V)}{3^{u_{\mathrm R}}}
=\operatorname{Disp}_x(U)\in\mathbb Z,}
\tag{D13.4.21}
```

where $\operatorname{Disp}_x(U):=T_U(x)-x$. For a typed contiguous temporal
block split through an absolute intermediate height $h$, let $\mathcal U_h$
and $\mathcal V_h$ be its attainable left and right word families, with
fixed $n_{\mathrm L}=|U|$ and $u_{\mathrm R}=|V|_1$. Define

```math
\begin{aligned}
\operatorname{FwdTrace}_h(x)
&:=\left\{\frac{\operatorname{Def}_x(U)}{2^{n_{\mathrm L}}}:
U\in\mathcal U_h,\ 2^{n_{\mathrm L}}\mid\operatorname{Def}_x(U)\right\},\\
\operatorname{BackTrace}_h(x)
&:=\left\{-\frac{\operatorname{Def}_x(V)}{3^{u_{\mathrm R}}}:
V\in\mathcal V_h,\ 3^{u_{\mathrm R}}\mid\operatorname{Def}_x(V)\right\}.
\end{aligned}
\tag{D13.4.21a}
```

Then closure through $h$ is equivalent to their nonempty intersection, and

```math
\boxed{|\operatorname{FwdTrace}_h(x)|\le1.}
\tag{D13.4.22}
```

For an integral cyclic word, with $P_j=w[0:j]$ and complementary suffix
$S_j$,

```math
\boxed{
\operatorname{Def}_x(P_j)=2^j\operatorname{Disp}_j(w;x),\qquad
\operatorname{Def}_x(S_j)
=-3^{u-|P_j|_1}\operatorname{Disp}_j(w;x),}
\tag{D13.4.23}
```

where $\operatorname{Disp}_j(w;x):=T_{P_j}(x)-x\in\mathbb Z$.
These statements apply to contiguous temporal blocks with absolute cuts and
endpoint heights retained, not arbitrary Farey seams.

### 3.2 Unbounded backward traces (`XRS-R21`)

For a two-phase suffix with mechanical increments
$a_s,a_{s+1}\in\{0,1\}$ and endpoint heights $(h,0)$, put

```math
Q:=\left\lfloor\frac{h+a_s}{6}\right\rfloor,\qquad
N:=2+a_s+a_{s+1}+h.
\tag{D13.4.24}
```

For $0\le q\le Q$, the legal suffixes

```math
V_q:=1\,0^{a_s+h-6q}\,1\,0^{a_{s+1}+6q},
\qquad
\rho(V_q)=3+2^{1+a_s+h-6q}
\tag{D13.4.25}
```

are distinct but congruent modulo $9$. Therefore

```math
\boxed{
x2^N\equiv3+2^{1+a_s+h}\pmod9
\Longrightarrow
|\operatorname{BackTrace}_h(x)|
\ge\left\lfloor\frac{h+a_s}{6}\right\rfloor+1.}
\tag{D13.4.26}
```

This multiplicity is unbounded on the positive coprime legal family, for
$H\in\mathbb Z_{\ge0}$,

```math
(n,u,z)=(2H+5,H+3,H+2).
\tag{D13.4.27}
```

The smallest displayed multiplicity-two witness is

```math
(n,u,z,h,x)=(15,8,7,5,4),\qquad
\{209,223\}\subseteq\operatorname{BackTrace}_5(4).
\tag{D13.4.28}
```

Thus universal singleton and height-independent bounded backward-state
models are false. The theorem does not activate these aliases on the zero
fiber or make them simultaneously compatible at several seams.

### 3.3 Canonical physical-cut product (`XRS-R22`)

Put

```math
m_t:=\left\lfloor\frac{tn}{u}\right\rfloor
=t+\left\lfloor\frac{tz}{u}\right\rfloor
\qquad(0\le t<u).
\tag{D13.4.28a}
```

A canonical legal word has one-positions
$0=p_0<\cdots<p_{u-1}<n$ with $p_t\le m_t$. For a physical cut
$1\le j<n$ and prefix weight $r$, define

```math
\begin{aligned}
\mathcal P_{j,r}^{\mathrm{can}}
&:=\left\{P\in\{0,1\}^j:
|P|_1=r,\ 0=p_0<\cdots<p_{r-1},\ p_t\le m_t\right\},\\
\mathcal S_{j,r}^{\mathrm{can}}
&:=\left\{V\in\{0,1\}^{n-j}:
|V|_1=u-r,\ q_0<\cdots<q_{u-r-1},\
j+q_s\le m_{r+s}\right\}.
\end{aligned}
\tag{D13.4.28b}
```

An empty one-position list makes its inequalities vacuous, and
$\mathcal P_{j,0}^{\mathrm{can}}:=\varnothing$. Then

```math
\boxed{
\operatorname{CanWord}_{u,z}
=\bigsqcup_{r=1}^{u}
\mathcal P_{j,r}^{\mathrm{can}}
\mathcal S_{j,r}^{\mathrm{can}},
\qquad
\tau_j(P)=|P|_1.}
\tag{D13.4.28c}
```

Thus every prefix of one nonempty type has exactly the continuation set
$\mathcal S_{j,r}^{\mathrm{can}}$. Define

```math
\begin{aligned}
\alpha_{j,r}(P)&:=[3^{u-r}\rho(P)]_D,
&A_{j,r}(a)&:=\#\{P\in\mathcal P_{j,r}^{\mathrm{can}}:
\alpha_{j,r}(P)=a\},\\
\beta_j(V)&:=[2^j\rho(V)]_D,
&B_{j,r}(b)&:=\#\{V\in\mathcal S_{j,r}^{\mathrm{can}}:
\beta_j(V)=b\},\\
N_{\mathrm{can},D}(\zeta)
&:=\#\{W\in\operatorname{CanWord}_{u,z}:[\rho(W)]_D=\zeta\}.
\end{aligned}
\tag{D13.4.28d}
```

The anchor satisfies the local recurrence

```math
\boxed{
\alpha_{j+1,r}(P0)=\alpha_{j,r}(P),\qquad
\alpha_{j+1,r+1}(P1)
=[\alpha_{j,r}(P)+2^j3^{u-r-1}]_D.}
\tag{D13.4.28e}
```

Affine concatenation gives

```math
\boxed{
N_{\mathrm{can},D}(\zeta)
=\sum_{r=1}^{u}\sum_{a=0}^{D-1}
A_{j,r}(a)B_{j,r}([\zeta-a]_D),
\qquad
\operatorname{Hit}_{u,z}(D)=N_{\mathrm{can},D}(0),
\qquad
N_{\rho,D}^{\mathrm{root}}(0)=nN_{\mathrm{can},D}(0).}
\tag{D13.4.28f}
```

For $\mathcal A_{j,r}:=\operatorname{supp}A_{j,r}$ and
$\mathcal B_{j,r}:=\operatorname{supp}B_{j,r}$, define over nonempty types

```math
\begin{aligned}
\operatorname{LangComp}(n,u)
&:=\max_{j,r}\log_2
\left|\{\mathbf1_{\mathcal S_{j,r}^{\mathrm{can}}}:
P\in\mathcal P_{j,r}^{\mathrm{can}}\}\right|,\\
\operatorname{AnchorAmb}(n,u)
&:=\max_{j,r}\log_2|\mathcal A_{j,r}|,\\
\operatorname{JointComp}(n,u)
&:=\max_{j,r}\log_2
\left|\{(\mathbf1_{\mathcal S_{j,r}^{\mathrm{can}}},
\alpha_{j,r}(P)):P\in\mathcal P_{j,r}^{\mathrm{can}}\}\right|.
\end{aligned}
\tag{D13.4.28g}
```

Then

```math
\boxed{
\operatorname{LangComp}(n,u)=0,\qquad
\operatorname{AnchorAmb}(n,u)
=\operatorname{JointComp}(n,u)
=\max_{j,r}\log_2|\mathcal A_{j,r}|.}
\tag{D13.4.28g1}
```

At target $\zeta$, the number of distinct target-relation rows at $(j,r)$ is

```math
\boxed{
|\mathcal A_{j,r}\cap(\zeta-\mathcal B_{j,r})|
+\mathbf1_{\{\mathcal A_{j,r}\not\subseteq
\zeta-\mathcal B_{j,r}\}}.}
\tag{D13.4.28h}
```

No zero-exclusion statement follows from the factorization alone.

### 3.4 Exact target-state reconstruction (`XRS-R23`)

If a binary block $B$ has length $m$, weight $k$, and integer endpoint states
$T_B(y)=y'$, then

```math
\boxed{\rho(B)=2^my'-3^ky.}
\tag{D13.4.28i}
```

For fixed $(m,k,y,y')$, at most one such block exists. For a full word $W$,
integer target $x$, prefix $P_j:=W[0:j]$, prefix weight $r_j$, and
$d_j:=T_{P_j}(x)-x$,

```math
\boxed{
\rho(P_j)=2^j(x+d_j)-3^{r_j}x
=2^jd_j+x(2^j-3^{r_j}).}
\tag{D13.4.28j}
```

Hence $(x,j,r_j,d_j)$ determines $P_j$, and exact seam endpoint states with
length/weight signatures determine every intervening block. For a positive
integral zero, put $y_j:=x+d_j$. Its complete displacement field is
equivalently

```math
\boxed{
\begin{gathered}
y_0=y_n=x>0,\qquad b_j:=[y_j]_2\in\{0,1\},\\
2y_{j+1}=3^{b_j}y_j+b_j\quad(0\le j<n),\qquad
\sum_{j=0}^{n-1}b_j=u,\qquad W=b_0\cdots b_{n-1}.
\end{gathered}}
\tag{D13.4.28k}
```

The word is the canonical legal root exactly when its one-positions satisfy
$p_t\le m_t$ with $m_t$ from (D13.4.28a). Thus exact displacement or endpoint
state is information-complete, not a smaller multiseam obstruction.

### 3.5 Cut correlation and target phase (`XRS-R24`)

For $1\le j<n$, define

```math
\operatorname{CutCorr}_j(\zeta)
:=\sum_{r=1}^{u}\sum_{a=0}^{D-1}
A_{j,r}(a)B_{j,r}([\zeta-a]_D).
\tag{D13.4.28l}
```

Every cut gives the same complete endpoint-count function:

```math
\boxed{
\operatorname{CutCorr}_j(\zeta)=N_{\mathrm{can},D}(\zeta),
\qquad
\operatorname{CutCorr}_j=\operatorname{CutCorr}_k.}
\tag{D13.4.28m}
```

At the distinguished target, for any one cut and hence every cut,

```math
\boxed{
N_{\rho,D}^{\mathrm{root}}(0)<n
\iff N_{\rho,D}^{\mathrm{root}}(0)=0
\iff\operatorname{Hit}_{u,z}(D)=0
\iff\operatorname{CutCorr}_j(0)=0
\iff
\forall r,P,V,\quad
[\alpha_{j,r}(P)+\beta_j(V)]_D\ne0,}
\tag{D13.4.28n}
```

where $P\in\mathcal P_{j,r}^{\mathrm{can}}$ and
$V\in\mathcal S_{j,r}^{\mathrm{can}}$. For
$P\in\mathcal P_{j,r}^{\mathrm{can}}$, define
$\mathcal R_{j,r}^{\zeta}(P):=\{V\in\mathcal S_{j,r}^{\mathrm{can}}:
[\alpha_{j,r}(P)+\beta_j(V)]_D=\zeta\}$. Over nonempty canonical types put

```math
\operatorname{TgtComp}_{\zeta}(n,u)
:=\max_{j,r}\log_2
\left|\{\mathcal R_{j,r}^{\zeta}(P):
P\in\mathcal P_{j,r}^{\mathrm{can}}\}\right|,
\qquad
\boxed{
\operatorname{Hit}_{u,z}(D)=0
\Longrightarrow
\operatorname{TgtComp}_{0}(n,u)=0.}
\tag{D13.4.28o}
```

The converse is not asserted. For nonzero functions
$f,g:\mathbb Z/D\mathbb Z\to\mathbb R_{\ge0}$, with
$(f*g)(\zeta):=\sum_a f(a)g(\zeta-a)$ and $g_\ell(b):=g(b-\ell)$,

```math
\boxed{
(f*g_\ell)(0)=(f*g)(-\ell),\qquad
(f*g)(0)=0
\Longrightarrow
\exists\ell:\ (f*g_\ell)(0)>0.}
\tag{D13.4.28p}
```

Yet translation preserves support size, value multiset, power sums, entropy,
and Fourier magnitudes. Separate phase-blind factor summaries therefore
cannot certify labeled zero correlation over the ambient translation orbit;
translated arrays need not be canonically realizable. Exactly,

```math
\boxed{
(f*g)(0)>0
\iff\operatorname{supp}f\cap(-\operatorname{supp}g)\ne\varnothing,
\qquad
|\operatorname{supp}f|+|\operatorname{supp}g|>D
\Longrightarrow(f*g)(0)>0.}
\tag{D13.4.28q}
```

For support sizes whose sum is at most $D$, ambient supports of those sizes
can be placed either to meet or to avoid at zero. Finally, with
$\omega:=e^{2\pi i/D}$ and
$\widehat f(k):=\sum_a f(a)\omega^{-ka}$,

```math
\boxed{
\operatorname{CutCorr}_j(0)
=\frac1D\sum_{r=1}^{u}\sum_{k=0}^{D-1}
\widehat A_{j,r}(k)\widehat B_{j,r}(k),
\qquad
\frac1D\sum_{r=1}^{u}
|\mathcal P_{j,r}^{\mathrm{can}}|
|\mathcal S_{j,r}^{\mathrm{can}}|
=\frac{|\operatorname{CanWord}_{u,z}|}{D}>0.}
\tag{D13.4.28r}
```

Thus exact zero requires the phase-sensitive cancellation

```math
\boxed{
\sum_{r=1}^{u}\sum_{k=1}^{D-1}
\widehat A_{j,r}(k)\widehat B_{j,r}(k)
=-|\operatorname{CanWord}_{u,z}|.}
\tag{D13.4.28s}
```

Re-evaluating $\operatorname{CutCorr}_j(0)$ at several cuts is therefore an
exact reformulation, and measuring target-zero row complexity only on
zero-free rows is empty. Neither operation supplies an independent
absolute-phase theorem.

## 4. Affine-Borel And Hall Layer

### 4.1 Ambient categorification and coefficient firewall (`BHC-R1`--`R4`)

Let

```math
B^{\mathrm{aff}}:=\mathbb G_a\rtimes\mathbb G_m.
\tag{D13.4.29}
```

Let $\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})$ be the exact category of
finite-dimensional rational representations with nonnegative
$\mathbb G_m$ weights. Write $\operatorname{Shift}_{\mathrm{wt}}$ for
tensoring by the weight-one character and
$\operatorname{Tensor}_{\mathrm{std}}$ for tensoring by the
standard affine-Borel representation; superscripts denote iterated
composition. Thus

```math
0\longrightarrow\operatorname{Shift}_{\mathrm{wt}}(\mathbf1)
\longrightarrow\operatorname{Tensor}_{\mathrm{std}}(\mathbf1)
\longrightarrow\mathbf1\longrightarrow0,
\qquad
\begin{cases}
\operatorname{ch}(\operatorname{Shift}_{\mathrm{wt}}(M))
=X\operatorname{ch}(M),\\
\operatorname{ch}(\operatorname{Tensor}_{\mathrm{std}}(M))
=(X+1)\operatorname{ch}(M).
\end{cases}
\tag{D13.4.29a}
```

For $u+a-b\ge0$, set

```math
\operatorname{PasRep}_{a,b}
:=\operatorname{Shift}_{\mathrm{wt}}^{u+a-b}
\left(\operatorname{Tensor}_{\mathrm{std}}^{b}(\mathbf1)\right).
\tag{D13.4.30}
```

Then

```math
0\to\operatorname{PasRep}_{a,b-1}
\to\operatorname{PasRep}_{a,b}
\to\operatorname{PasRep}_{a-1,b-1}\to0,
\qquad
K_0(\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}))\cong\mathbb Z[X].
\tag{D13.4.31}
```

The exact sequence in (D13.4.31) is asserted for $b\ge1$.

The branch matrices are not invertible over $\mathbb Z$. With
$A:=\mathbb Z[1/6]$ and $A_\alpha$ the rank-one $A[T]$-module on which $T$
acts by $\alpha$,

```math
\boxed{
A/DA\cong\mathbb Z/D\mathbb Z,\qquad
\operatorname{Ext}^1_{A[T]}(A_{2^n},A_{3^u})\cong A/DA,}
\tag{D13.4.32}
```

and

```math
\rho(w)/D\in A\iff D\mid\rho(w)\iff\rho(w)/D\in\mathbb Z.
\tag{D13.4.33}
```

Legal profiles and the Piontkowski cells of the local compactified Jacobian
for $\mathbb C[[t^u,t^z]]$ share the same normalized
$\langle u,z\rangle$-semimodule indexing. This is an index bijection only;
closure order, carry/endpoint maps, Hall--Hecke correspondences, and any
Langlands interpretation remain open.

On $D\mid\rho(w)$, the positive integral object

```math
\operatorname{CarObj}_w
:=\bigoplus_{j=0}^{n-1}
\operatorname{PasRep}_{j-u+r_j(w),r_j(w)}^{\oplus c_j^{\mathrm{orb}}},
\tag{D13.4.34}
```

has character $\operatorname{Car}^{\mathbb Q}_w$. Outside the zero fiber the
general carry remains rational and (D13.4.34) is not defined as a positive
integral object.

### 4.2 Exact quiver closures (`BHC-R5`--`R10`)

Let $\operatorname{Rep}_{\mathrm{fin}}(0\to1\to2\to\cdots)$ denote the
finite-dimensional, finite-support representations of the displayed
linearly oriented quiver. There is an exact equivalence

```math
\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})
\simeq\operatorname{Rep}_{\mathrm{fin}}(0\to1\to2\to\cdots).
\tag{D13.4.35}
```

Writing $\operatorname{Int}[p,q]$ for the type-$A$ interval supported on
$p,\ldots,q$,

```math
\operatorname{PasRep}_{a,b}
\cong
\bigoplus_{j=0}^{\lfloor b/2\rfloor}
\operatorname{Int}[u+a-b+j,u+a-j]^{
\oplus(\binom bj-\binom b{j-1})},
\qquad \binom b{-1}:=0.
\tag{D13.4.36}
```

Let

```math
\mathcal T_{u,z}
:=\{(a,b)\in\mathbb Z_{>0}^2:a<z,\ b<u,\ au+bz<uz\},
\qquad
\operatorname{Gen}^{\mathrm{leg}}_{u,z}
:=\{\operatorname{PasRep}_{a,b}:(a,b)\in\mathcal T_{u,z}\}.
\tag{D13.4.36a}
```

Let $\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}$ be the extension-, sum-,
and summand-closed subcategory generated by these objects. The exact Hall
wedge is

```math
\boxed{
\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}
=\operatorname{add}\!\left\{
\operatorname{Int}[\ell_-,\ell_+]:
\begin{array}{c}
k_{\mathrm{leg}}\le\ell_-\le\ell_+\le n-1,\\
\ell_-+\ell_+\ge u+k_{\mathrm{leg}}+1,\\
(\ell_-,\ell_+)\ne(n-1,n-1)
\end{array}\right\}.}
\tag{D13.4.37}
```

For $(u,z)\ne(3,2)$, the thick closure is the full derived category on
weights $[k_{\mathrm{leg}},n-1]$, and its relative quotient retains exactly
weights $[0,k_{\mathrm{leg}}-1]$. For $(u,z)=(3,2)$ the thick closure is the
rank-one exceptional category generated by $\operatorname{Int}[3,4]$.
In the near-critical band $1<u/z<2$, the ordinary quotient retains only
weights $0,1,2$.

For the zero-fiber carry block at physical phase $j\le n-2$,

```math
\operatorname{CarBlk}_w(j)
:=\operatorname{PasRep}_{j-u+r_j(w),r_j(w)}^{\oplus c_j^{\mathrm{orb}}},
\qquad
\operatorname{CarBlk}_w(j)
\in\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}
\iff
j\ge k_{\mathrm{leg}}
\ \land\
2j-\#\{0\le i\le j:w_i=1\}\ge k_{\mathrm{leg}}+1.
\tag{D13.4.38}
```

In particular, every block with
$k_{\mathrm{leg}}+2\le j\le n-2$ lies in the Hall wedge. This localizes only
the affine-quiver membership test; it neither closes the boundary blocks nor
proves cyclic gluing.

### 4.3 Denominator-cleared phase lift (`BHC-R11`)

For every rooted word, put

```math
c:=\operatorname{Cof}_D(w),\qquad
\operatorname{CarRank}_t(w)
:=c\,c_t^{\mathrm{orb}}
=c\frac{x_t+w_t}{2}\in\mathbb Z_{>0},
\tag{D13.4.39}
```

choose $\dim E_t^{\mathrm{car}}=\operatorname{CarRank}_t(w)$, and define

```math
\operatorname{PhCar}^{\mathrm{clr}}_t(w)
:=\bigoplus_{j=0}^{n-1}
\operatorname{PasRep}_{j-u+r_j(w^{(t)}),r_j(w^{(t)})}
\otimes E_{t+j}^{\mathrm{car}}.
\tag{D13.4.40}
```

Then

```math
\operatorname{ch}\operatorname{PhCar}^{\mathrm{clr}}_t(w)
=c\operatorname{Car}^{\mathbb Q}_{w^{(t)}},
\qquad
c=1\iff D\mid\rho(w).
\tag{D13.4.41}
```

With absolute channel labels and the transported tensor multifiltration,

```math
\boxed{
\operatorname{Shift}_{\mathrm{wt}}
\left(\operatorname{PhCar}^{\mathrm{clr}}_{t+1}(w)\right)
\oplus\operatorname{PasRep}_{0,u}\otimes E_t^{\mathrm{car}}
\cong
\operatorname{Tensor}_{\mathrm{std}}^{w_t}
\left(\operatorname{PhCar}^{\mathrm{clr}}_t(w)\right)
\oplus\operatorname{PasRep}_{z,0}\otimes E_t^{\mathrm{car}}.}
\tag{D13.4.42}
```

Iteration through all roots returns every labeled channel and tensor factor
to itself. This standard phasewise lift is split and exists after denominator
clearing for every word.

### 4.4 Rank reconstruction and symmetry firewall (`BHC-R12`--`R13`)

Writing $R_t:=\operatorname{CarRank}_t(w)$,

```math
\boxed{
2R_{t+1}=(1+2w_t)R_t+c(w_{t+1}-w_t),
\qquad
R_t\equiv w_t\oplus w_{t+1}\pmod2.}
\tag{D13.4.43}
```

The cyclic vector $(R_t)_t$ uniquely reconstructs $w$, $c$, every $x_t$,
and every rooted displacement. In particular,

```math
D\mid\rho(w)
\iff c=1
\iff
\begin{cases}
2R_{t+1}-R_t=1&\text{at every }0\to1,\\
3R_t-2R_{t+1}=1&\text{at every }1\to0.
\end{cases}
\tag{D13.4.44}
```

On the legal language the rank vectors have cardinality
$n^{-1}\binom nu$; hence any lossless encoding of the complete family needs

```math
\log_2\!\left(\frac1n\binom nu\right)
=nH_2(u/n)-O(\log n),
\qquad
H_2(p):=-p\log_2p-(1-p)\log_2(1-p).
\tag{D13.4.45}
```

This is an information-cardinality bound, not a general proof-complexity
lower bound. Moreover, any map $E^{\oplus p}\to F^{\oplus q}$ natural under
independent $\operatorname{GL}(E)\times\operatorname{GL}(F)$ is zero.
Consequently the standard multiplicity spaces and rank laws canonically
supply no adjacent-channel maps, kernels, cokernels, lines, or hyperplanes.
This firewall does not classify independently enriched incidence,
geometric, Hall, or derived constructions.

## 5. Exact Open Boundary

The new theorem layer proves neither positive legal realization of a
transformed carry source nor exclusion of the canonical full-$D$ zero
correlation. `XRS-R22` resolves canonical physical-cut typing and legal
continuation; `XRS-R23` shows that exact endpoint/displacement state is
reconstructive; `XRS-R24` closes scalar recutting and separate phase-blind
factor summaries as zero-facing mechanisms. What remains open is an
independently derived absolute-phase theorem for the actual canonical arrays,
an affine identity-return obstruction, or a genuinely lossy quotient with a
proved contradiction or descent.

The one-seam theorem applies only to typed contiguous temporal blocks with
absolute cuts and endpoint heights retained. The affine-Borel and Hall
statements establish the displayed standard objects and closure categories;
they do not supply canonical legal incidence, a non-split cyclic gluing
class, geometric endpoint/carry maps, Hall--Hecke transport, or a Langlands
correspondence. None of `EIS-R31`--`EIS-R34`, `XRS-R20`--`XRS-R24`, or
`BHC-R1`--`BHC-R13` excludes the full-$D$ zero fiber.
