# Integer Admissibility - State Packet 14

## 1. Fast Orientation

The positive coprime integer-admissibility problem is the zero-fiber exclusion
problem

```math
\boxed{
\{L\ne0:L\in\mathcal L_{u,z},\ w(L)\text{ primitive},\
D\mid\rho(w(L))\}=\varnothing}
\tag{IA-SP14.1}
```

under

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{IA-SP14.2}
```

Every retained legal model below is another coordinate system for the same
distinguished zero fiber. None is an independent obstruction unless a theorem
adds a target-sensitive exclusion, a proper legal descent, or an exact
nonexistence statement in the declared domain.

The current theorem state gives strong reconstruction, saturation, and
negative information:

```math
\boxed{
\begin{array}{c}
\text{legal bridges, canonical words, positive mass, carries,}\\
\text{phase carriers, boundary jets, completion lattices, and}\\
\text{standard categorical presentations all describe the same target.}
\end{array}}
\tag{IA-SP14.3}
```

The strongest current endpoint is not positive-cycle exclusion. It is the
combination of exact zero-fiber equivalences, local and displayed-row
exclusion certificates, carrier alias and reconstruction criteria, and an
explicit list of still-open target-sensitive interfaces.

## 2. Exact Setting And Dictionary

For a rooted binary word $W=W_0\cdots W_{N-1}$ put

```math
|W|_1:=\sum_{i=0}^{N-1}W_i,\qquad
T_W(x):=\frac{3^{|W|_1}x+\rho(W)}{2^N},
\tag{IA-SP14.4}
```

where

```math
\rho(W):=
\sum_{\substack{0\le i<N\\W_i=1}}
2^i3^{|W[i+1:N]|_1}.
\tag{IA-SP14.5}
```

The cycle equation in row $(n,u)$ is

```math
T_w(x)=x
\iff
\rho(w)=xD.
\tag{IA-SP14.6}
```

For an integer $m>0$, $[a]_m$ is the least nonnegative residue of $a$ modulo
$m$, and $\operatorname{cent}_m(a)$ is the representative in $(-m/2,m/2]$.
The zero predicate is

```math
\operatorname{EndRes}_D(L):=[\rho(w(L))]_D,\qquad
\operatorname{Zero}_D(L):=\mathbf1_{\{\operatorname{EndRes}_D(L)=0\}}.
\tag{IA-SP14.7}
```

Let

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor,\qquad
a_t:=U_{t+1}-U_t,\qquad
m_t:=t+U_t=\left\lfloor\frac{tn}{u}\right\rfloor.
\tag{IA-SP14.8}
```

A legal bridge is a height profile $L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ in
$\mathcal L_{u,z}$ with canonical word $w(L)$ whose one-positions are

```math
p_t=m_t-L_t.
\tag{IA-SP14.9}
```

The mechanical word is $w_{\mathrm{mech}}:=w(0)$, with one-positions
$m_0,\ldots,m_{u-1}$ and endpoint numerator
$\rho_{\mathrm{mech}}:=\rho(w_{\mathrm{mech}})$. Its quotient scale is

```math
X_{\mathrm{mech}}:=\rho_{\mathrm{mech}}/D.
\tag{IA-SP14.10}
```

For a rooted word $w$, define the cofactor denominator and rational cyclic
carry by

```math
\operatorname{Cof}_D(w):=\frac D{\gcd(D,\rho(w))},
\tag{IA-SP14.11}
```

```math
\operatorname{Car}^{\mathbb Q}_w(X)
:=\sum_{t=0}^{n-1}c_t^{\mathrm{orb}}X^t(X+1)^{r_t(w)},
\tag{IA-SP14.12}
```

where $r_t(w):=|w[t+1:n]|_1$ and the cyclic orbit states obey

```math
x_{t+1}=\frac{3^{w_t}x_t+w_t}{2},\qquad
c_t^{\mathrm{orb}}:=
\begin{cases}
x_{t+1},&w_t=0,\\
x_{t+1}-x_t=(x_t+1)/2,&w_t=1.
\end{cases}
\tag{IA-SP14.13}
```

On the zero fiber, $\operatorname{Cof}_D(w)=1$ and
$\operatorname{Car}^{\mathbb Q}_w$ is integral.

For $b\in\{0,1\}$ set

```math
B_b:=\begin{pmatrix}3^b&b\\0&2\end{pmatrix},
\qquad
U_x:=\begin{pmatrix}1&x\\0&1\end{pmatrix}.
\tag{IA-SP14.13a}
```

With the composition order of $T_w$,

```math
M_w:=B_{w_{n-1}}\cdots B_{w_0}
=\begin{pmatrix}3^u&\rho(w)\\0&2^n\end{pmatrix},
\qquad
U_x^{-1}M_wU_x
=\begin{pmatrix}3^u&\rho(w)-Dx\\0&2^n\end{pmatrix}.
\tag{IA-SP14.13b}
```

Hence

```math
D\mid\rho(w)
\iff
M_w\text{ splits by integral unipotent conjugacy},
\qquad
U_{x_{t+1}}^{-1}B_{w_t}U_{x_t}
=\operatorname{diag}(3^{w_t},2)
\iff
2x_{t+1}=3^{w_t}x_t+w_t.
\tag{IA-SP14.13c}
```

The total monodromy split and the branchwise decoded genealogy are compatible
forms of one zero-fiber condition, not independent obstructions.

## 3. Inherited Theorem Spine

The inherited theorem spine is the reusable algebraic, legal, and
actual-orbit core that every interface below must respect. It is not the
entire theorem stack: endpoint/carry, rooted-ball, temporal/physical-cut,
phase-carrier, boundary-completion, and standard affine-Borel/Hall layers are
stated separately in §§4--10.

1. Cyclic obstruction and legal lattice. The row determinant $D$ and the
   cyclic translation numerator $\rho$ express the positive-cycle condition as
   exact divisibility by $D$ on canonical legal words. Primitive necklaces are
   represented once by the canonical legal language. For the cyclic
   bidiagonal operator

```math
(C\mathbf x)_i=A_ix_{i+1}-B_ix_i,\qquad
A:=\prod_iA_i\ne B:=\prod_iB_i,
\qquad
\operatorname{SNF}(C)=\operatorname{diag}(1,\ldots,1,|A-B|).
\tag{IA-SP14.13d}
```

   The legal-profile, ideal, and semimodule models are bijective, and

```math
|\operatorname{Legal}(a)|=\frac1n\binom nu,\qquad
N_\delta(u,z)
=\frac1\delta
\binom{u-1}{\delta-1}
\binom{z-1}{\delta-1}.
\tag{IA-SP14.13e}
```

2. Common zero-fiber equivalence. Fixed-row masks, residuals, Fourier
   transforms, flat-core data, positive-mass coordinates, and endpoint
   congruences are exact reformulations of the same zero fiber unless a
   theorem supplies additional target information.
3. Sign and noncoprime firewalls. The positive coprime branch uses the
   positive-mass order. In the signed branch $D<0$ that order is unavailable.
   In a noncoprime row, reduced-row vanishing is necessary but faithful
   closure remains a full-$D$ sheet condition.
4. Coarea and scale. In residue-Knight order, every nonzero legal bridge
   obeys

```math
\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)\le2z,\qquad
H\le\operatorname{rise}(L)\le z,
\tag{IA-SP14.13f}
```

   and every legal singleton bridge is excluded on every positive row:

```math
L=e_p\text{ legal}\Longrightarrow D\nmid\rho(w(L)).
\tag{IA-SP14.13g}
```

5. Actual-orbit first-hit backbone. Every positive integral solution of
   $T_w(x)=x+e$ is uniquely of the form

```math
e_q=\operatorname{Lift}_K(w)+qD_K,\qquad
x_q=x_{\max}^{\mathrm{FH}}(w)-q2^N,
\tag{IA-SP14.13h}
```

   over the inherited proper-first-hit range. The exact budget is

```math
\Delta_K^{\mathrm{mech}}(w)
+(2^{\varepsilon_{N,K}}-1)x
+2^{\varepsilon_{N,K}}e
=\mathcal M_K,
\tag{IA-SP14.13i}
```

   with the retained verified lower-basin bound

```math
0<\frac NK-\lambda_3
<1.604202733164594\times10^{-22},
\qquad
K\ge72{,}057{,}431{,}991.
\tag{IA-SP14.13j}
```

6. Displayed-row restricted layer. For a nonempty proper full-$D$ neutral
   upper filter $F$ of a decoded displayed-row parent, the collision has
   positive odd primitive blocks:

```math
\mu D
=\sum_{i=1}^k
2^{\operatorname{disp}_i}
3^{\operatorname{tail}_i}
\mathcal P_i,
\qquad
0=\operatorname{disp}_1<\cdots<\operatorname{disp}_k<n,
\quad
u>\operatorname{tail}_1>\cdots>\operatorname{tail}_k=0.
\tag{IA-SP14.13k}
```

   Under its stated displayed-row hypotheses,

```math
F\ne\varnothing,\quad
F\text{ full-}D\text{ neutral},\quad
I(L')=I(L)\setminus F,\quad
I(L),I(L')\text{ decoded full-zero}
\Longrightarrow k(F)\ge4.
\tag{IA-SP14.13l}
```

   This implication is confined to the stated displayed-row decoded full-zero
   neutral-filter domain. It does not classify arbitrary positive primitive
   zeros, arbitrary legal descents, or the general phase, carrier, and
   boundary-completion mechanisms.
7. Actual-orbit and containment backbone. A second canonical zero, ballot
   comparability, and one-sided exchange-component zero-sum remain necessary
   for the retained containment route:

```math
\text{second canonical zero}
\Longrightarrow
\text{canonical ballot containment}
\Longrightarrow
0\in\operatorname{ExSubMass}_D(W\mid V).
\tag{IA-SP14.14}
```

No theorem currently forces either implication in general.

The standard affine-Borel/Hall layer is therefore not missing from the packet;
it is a separate exact categorical presentation of carry and legal closure,
recorded in §10 rather than folded into this older algebraic/legal/orbit
spine. Its current role is reconstructive and functorial, not a zero-fiber
exclusion.

## 4. Endpoint, Carry, And Signed Legal Projection

The rational carry layer gives the exact denominator:

```math
D\mid\rho(w)
\iff
\operatorname{Cof}_D(w)=1
\iff
\operatorname{Car}^{\mathbb Q}_w\in\mathbb Z[X].
\tag{IA-SP14.15}
```

For $z>1$, set

```math
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor.
\tag{IA-SP14.16}
```

The signed legal Pascal span is

```math
\boxed{
\operatorname{Span}^{\mathrm{leg}}_{u,z}
=X^{k_{\mathrm{leg}}}(X+1)
\mathbb Z[X]_{\le n-k_{\mathrm{leg}}-2}.}
\tag{IA-SP14.17}
```

Equivalently, for $F(X)=\sum_{j=0}^{n-1}c_jX^j$,

```math
\boxed{
\operatorname{RelPoly}_{u,z}(F)=0
\iff
c_0=\cdots=c_{k_{\mathrm{leg}}-1}=0
\ \land\ F(-1)=0.}
\tag{IA-SP14.18}
```

The denominator-cleared raw carry

```math
\widehat{\operatorname{Car}}_w
:=\operatorname{Cof}_D(w)\operatorname{Car}^{\mathbb Q}_w
\tag{IA-SP14.19}
```

never lies in the signed legal span:

```math
\boxed{
\operatorname{RelPoly}_{u,z}(\widehat{\operatorname{Car}}_w)\ne0.}
\tag{IA-SP14.20}
```

Thus raw cyclic carry is not a signed legal source. The canonical projection

```math
\operatorname{Proj}^{\mathrm{leg}}_{u,z}(F)
:=F_{\ge k}-(-1)^kF_{\ge k}(-1)X^k
\tag{IA-SP14.21}
```

is an integral idempotent projection onto
$\operatorname{Span}^{\mathrm{leg}}_{u,z}$ with complement
$\mathbb Z[X]_{<k}\oplus\mathbb ZX^k$. It solves only signed linear
rectification. It does not produce nonnegative coefficients, $0/1$ incidence,
a legal filter, containment, neutrality, decoding, or compatible rerooting.

## 5. Rooted-Ball Endpoint Neighborhoods

For $0\le R\le(D-1)/2$ define

```math
\operatorname{Ball}_D(R)
:=\{y\in\mathbb Z/D\mathbb Z:|\operatorname{cent}_D(y)|\le R\},
\tag{IA-SP14.22}
```

and

```math
\operatorname{RotMul}_j(w):=3^{|w[0:j]|_1}2^{-j}\in(\mathbb Z/D\mathbb Z)^\times.
\tag{IA-SP14.23}
```

The covariant hit kernel is

```math
\operatorname{HitKer}_{w,R}(y)
:=\sum_{j=0}^{n-1}
\mathbf1_{\operatorname{Ball}_D(R)}
(\operatorname{RotMul}_j(w)y).
\tag{IA-SP14.24}
```

For every target $\zeta\bmod D$,

```math
\boxed{
\sum_{j=0}^{n-1}
\mathbf1_{\operatorname{Ball}_D(R)}
\left(\rho_j(w)-\operatorname{RotMul}_j(w)\zeta\right)
=\operatorname{HitKer}_{w,R}(\rho_0(w)-\zeta).}
\tag{IA-SP14.25}
```

For an oriented arc of length $\ell$ and weight $v$,

```math
\operatorname{ArcOv}_{\ell,v}(R)
:=\#\{(x,y)\in[-R,R]^2:3^vx\equiv2^\ell y\pmod D\}.
\tag{IA-SP14.26}
```

The no-wrap law is

```math
\boxed{
(3^v+2^\ell)R<D
\Longrightarrow
\operatorname{ArcOv}_{\ell,v}(R)
=2\left\lfloor\frac R{\max(2^\ell,3^v)}\right\rfloor+1.}
\tag{IA-SP14.27}
```

The exact target-average pair count is

```math
\boxed{
\frac1D\sum_{\zeta\bmod D}
\binom{\operatorname{HitKer}_{w,R}(\rho_0(w)-\zeta)}2
=\frac1D\sum_{j<k}\operatorname{ArcOv}_{\ell_{jk},v_{jk}}(R).}
\tag{IA-SP14.28}
```

Centered self- and pair-incidence residuals have target mean zero. Therefore
raw target-average small-ball multiplicity is determined by cyclic arc data;
no pointwise zero residual or zero-exclusion theorem follows.

## 6. Temporal And Physical-Cut State

For a physical cut $W=UV$ and integer target $x$, the exact defect

```math
\operatorname{Def}_x(W):=\rho(W)-x(2^{|W|}-3^{|W|_1})
\tag{IA-SP14.29}
```

factors across the cut. For $W=UV$, $n_{\mathrm L}:=|U|$, and
$u_{\mathrm R}:=|V|_1$,

```math
\operatorname{Def}_x(UV)
=3^{u_{\mathrm R}}\operatorname{Def}_x(U)
+2^{n_{\mathrm L}}\operatorname{Def}_x(V).
\tag{IA-SP14.29a}
```

Thus

```math
\operatorname{Def}_x(UV)=0
\iff
\frac{\operatorname{Def}_x(U)}{2^{n_{\mathrm L}}}
=-\frac{\operatorname{Def}_x(V)}{3^{u_{\mathrm R}}}
=\operatorname{Disp}_x(U)\in\mathbb Z.
\tag{IA-SP14.29b}
```

The one-sided trace is the coarsest exact summary against arbitrary partners;
fixed-length, fixed-weight dyadic traces are empty or singleton; and the exact
prefix/suffix displacement field is reconstructive for the target state.

Canonical physical cuts factor by prefix weight: for each cut $j$ and
canonical type $r$, the legal language decomposes into canonical prefix and
suffix languages whose endpoint alignment is

```math
[\alpha_{j,r}(P)+\beta_j(V)]_D=0.
\tag{IA-SP14.30}
```

This is exact target-state reconstruction, not a lossy obstruction.
Phase-blind scalar recutting and target-zero complexity do not create a
separate zero-facing mechanism.

For every physical cut $j$, the complete endpoint-count function is cut
invariant. At the distinguished target,

```math
\operatorname{Hit}_{u,z}(D)=0
\iff
\operatorname{CutCorr}_j(0)=0
\iff
\forall r,P,V,\quad
[\alpha_{j,r}(P)+\beta_j(V)]_D\ne0.
\tag{IA-SP14.30a}
```

The Fourier identity for $\operatorname{CutCorr}_j(0)$ is an exact
reformulation of the same labeled target correlation. Separate phase-blind
factor summaries do not decide it.

## 7. Mechanical Phase And Transport Cover

For $W\in\{0,1\}^n$ define the mechanical edit set and edit span by

```math
\operatorname{Edit}_{\mathrm{mech}}(W)
:=\{i\in\mathbb Z/n\mathbb Z:W_i\ne(w_{\mathrm{mech}})_i\},
\tag{IA-SP14.31}
```

```math
\operatorname{EditSpan}_{\mathrm{mech}}(W)
:=\min\{|J|:J\text{ is a cyclic interval containing }
\operatorname{Edit}_{\mathrm{mech}}(W)\}.
\tag{IA-SP14.32}
```

For the mechanical word,

```math
\boxed{p_{w_{\mathrm{mech}}}^{\mathrm{cyc}}(\ell)=\ell+1
\qquad(1\le\ell<n).}
\tag{IA-SP14.33}
```

If $s=\operatorname{EditSpan}_{\mathrm{mech}}(W)$, then

```math
\boxed{
s=0\Rightarrow p_W^{\mathrm{cyc}}(\ell)=\ell+1,\qquad
s\ge1,\ s+\ell-1\le n\Rightarrow
p_W^{\mathrm{cyc}}(\ell)\le s+2\ell.}
\tag{IA-SP14.34}
```

On the displayed first-surviving strict upper-record row

```math
(n,u,z)=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,80{,}448{,}749{,}305),
\qquad \ell_0=z+24,
\tag{IA-SP14.35}
```

an affine-identity word satisfies

```math
\operatorname{EditSpan}_{\mathrm{mech}}(W)
\ge u-z-48=57{,}079{,}295{,}959.
\tag{IA-SP14.36}
```

Let

```math
\operatorname{Shift}_{\mathrm{mech}}(n,u):=[u^{-1}]_n,
\qquad
\mathcal B_\ell^{\mathrm{mech}}:=\{n-\ell,\ldots,n-1,0\}.
\tag{IA-SP14.37}
```

The rooted mechanical factor graph $\mathcal G_\ell^{\mathrm{mech}}$ has an
edge from $s$ to $s+\operatorname{Shift}_{\mathrm{mech}}(n,u)$ exactly when
$s\notin\mathcal B_\ell^{\mathrm{mech}}$. Its components are exactly the
length-$\ell$ mechanical factor fibers and $\mathcal B_\ell^{\mathrm{mech}}$
is a contiguous transversal of them.

For $E\subseteq\mathbb Z/n\mathbb Z$ put

```math
\operatorname{Sh}_\ell(E)
:=\{s:\{s,\ldots,s+\ell-1\}\cap E\ne\varnothing\},
\qquad
\operatorname{Clean}_\ell(W)
:=\mathbb Z/n\mathbb Z\setminus
\operatorname{Sh}_\ell(\operatorname{Edit}_{\mathrm{mech}}(W)).
\tag{IA-SP14.38}
```

When maximal cyclic-factor complexity is supplied by the affine-identity
input, each mechanical path contains at most one clean start:

```math
\boxed{
|\mathcal C\cap\operatorname{Clean}_\ell(W)|\le1
\qquad(\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})).}
\tag{IA-SP14.39}
```

For a legal bridge, the support-derived transport bands
$\mathcal J_i^{\mathrm{tr}}(L)$ cover all mechanical edits. The displayed-row
proper-loss central-band defect therefore gives exact zero-free families, but
complete transport cover plus legality is not contradictory.

## 8. Canonical Cubes And Phase Carriers

For a canonical legal cube based at $L$, the additive cube coordinates satisfy

```math
L_t^\sigma:=L_t+\sigma_t,\qquad
\sigma\in\{0,1\}^{\mathcal A(L)},\qquad
|\mathcal A(L)|=\delta(L)-1.
\tag{IA-SP14.40}
```

The endpoint phase is

```math
\boxed{
\rho(w(L^\sigma))
=\rho(w(L))-\sum_{t\in\mathcal A(L)}
\sigma_t2^{t+U_t-L_t-1}3^{u-t-1}.}
\tag{IA-SP14.41}
```

Every increment is a unit modulo $D$, so the distinguished zero set is an
independent set in every canonical cube graph. For every nonprincipal
character on the cube, the unique multilinear representative has full degree
$\delta(L)-1$ and every coefficient is nonzero.

Any adaptive method that decides zero membership at every cube vertex and is
evaluated at a zero vertex must observe all cube coordinates on that vertex:

```math
\left|\bigcup_iR_i(\sigma^\star)\right|
\ge|\mathcal A(L)|=\delta(L)-1.
\tag{IA-SP14.42}
```

At the mechanical base $L=0$, the independent singleton swaps have
$|\mathcal A(0)|=z-1$ and occupy disjoint physical pairs. Exact endpoint
recovery, or exact decision uniformly in a supplied target label, requires
worst-case charged physical coverage at least $z-1$ on this cube.

For $1\le\ell<n$, define the support-enriched phase carrier

```math
\operatorname{SuppPhaseCov}_\ell(L)
:=\left(\operatorname{PhaseCov}_\ell(L),\operatorname{supp}(L)\right).
\tag{IA-SP14.43}
```

For every support $S$, the legal fixed-support fiber is connected by
support-preserving single-cell moves; each edge changes $\operatorname{EndRes}_D$
by a unit. A fixed-support fiber is singleton exactly when each support
component is a height-one monomer or dimer.

The exact distinguished-zero fork is

```math
\boxed{
\operatorname{Zero}_D\text{ factors through }\operatorname{SuppPhaseCov}_\ell
\iff
\text{every zero is a rigid height-one monomer--dimer bridge}.}
\tag{IA-SP14.44}
```

Equivalently,

```math
\boxed{
\begin{array}{ll}
\text{factorization:}&\text{every zero is a rigid height-one monomer--dimer},\\
\text{nonfactorization:}&\text{some deformable support fiber contains a zero}\\
&\text{and a same-carrier nonzero legal alias}.
\end{array}}
\tag{IA-SP14.45}
```

Neither branch is excluded in general. Complete-cover legal fibers exist on
the displayed row, including very large cubes and rigid aliases. Hence phase
cover plus legality is necessary information, not a contradiction.

## 9. Boundary Jets And Completion Lattices

For a word $W$, let $P_b(W)$ be its prefix of length $b$ and let $V_c(W)$ be
the suffix containing its final $c$ one-bits. The boundary-jet enrichment is

```math
\operatorname{BoundaryJet}_{\ell;b,c}(L)
:=
\left(\operatorname{SuppPhaseCov}_\ell(L),
P_b(w(L)),V_c(w(L))\right).
\tag{IA-SP14.46}
```

Define the prefix and suffix states

```math
\operatorname{PrefState}_b(P):=[-3^{-|P|_1}\rho(P)]_{2^b},
\qquad
\operatorname{SufState}_c(V):=[2^{-|V|}\rho(V)]_{3^c},
\tag{IA-SP14.47}
```

and let $\operatorname{JetState}_{b,c}(P,V)$ be the unique CRT representative
modulo $2^b3^c$ with these two residues.

If $L$ is a zero and $x_L:=\rho(w(L))/D$, then

```math
x_L\equiv\operatorname{PrefState}_b(P_b(w(L)))\pmod{2^b},\qquad
x_L\equiv\operatorname{SufState}_c(V_c(w(L)))\pmod{3^c},
\tag{IA-SP14.48}
```

with

```math
1\le x_L\le X_{\mathrm{mech}}.
\tag{IA-SP14.49}
```

On the full legal language, or on any zero-complete carrier-saturated domain,
if $2^b3^c>X_{\mathrm{mech}}$, every boundary-completion fiber contains at
most one zero. The exact decoder either reconstructs the unique aligned word
or rejects the carrier value:

```math
\boxed{
\left|
\operatorname{CompFib}_{b,c}(q)\cap\{L:\operatorname{Zero}_D(L)=1\}
\right|\le1.}
\tag{IA-SP14.50}
```

The completion fiber is a finite distributive lattice of middle one-position
completions, connected by single-cell moves whose endpoint changes are units
modulo $D$. Thus the zero predicate factors through a boundary jet exactly
when every zero has a unique legal completion from its support, prefix, and
suffix.

For a carrier value $q$, write $x(q)$ for its saturated CRT quotient state.
The completion envelope is

```math
\rho^-(q)\le\rho(w(L))\le\rho^+(q)
\qquad(L\in\operatorname{CompFib}_{b,c}(q)),
\tag{IA-SP14.51}
```

so

```math
\boxed{
x(q)D\notin[\rho^-(q),\rho^+(q)]
\Longrightarrow
\operatorname{CompFib}_{b,c}(q)\cap
\{L:\operatorname{Zero}_D(L)=1\}=\varnothing.}
\tag{IA-SP14.52}
```

The envelope is necessary only; no theorem says every interior integer is
attained or that (IA-SP14.52) holds for every hard carrier. In the saturated
boundary-carrier scope, any proper neutral legal descent between zeros must
change carrier while preserving legality, positivity, neutrality, and
decoding.

## 10. Standard Affine-Borel And Hall Layer

The standard affine-Borel/Pascal construction gives an exact categorification
of the Pascal presentation over the declared characteristic-zero field. It
also gives:

1. an integral local-system coefficient firewall;
2. a rational-Catalan geometric index crosswalk;
3. a positive categorical carry object on the zero fiber;
4. exact legal additive, Serre, extension, and thick-closure descriptions; and
5. a Hall-legal interior statement for all but bounded endpoint blocks of the
   zero-fiber carry.

After denominator clearing, every rooted word has a phase presentation
$\operatorname{PhCar}^{\mathrm{clr}}_t(w)$ whose character is the cleared
rational carry. Its cyclic rank vector $(R_t)_t$ satisfies branch laws

```math
\begin{array}{c|c}
(w_t,w_{t+1})&\text{rank identity}\\ \hline
(0,0)&R_t=2R_{t+1}\\
(0,1)&2R_{t+1}-R_t=c\\
(1,0)&3R_t-2R_{t+1}=c\\
(1,1)&3R_t=2R_{t+1}
\end{array}
\tag{IA-SP14.53}
```

where $c=\operatorname{Cof}_D(w)$. The full cyclic rank vector reconstructs
$w$, $c$, and every orbit state, so its zero criterion is

```math
\boxed{
D\mid\rho(w)
\iff c=1
\iff
\begin{cases}
2R_{t+1}-R_t=1&\text{at every }0\to1,\\
3R_t-2R_{t+1}=1&\text{at every }1\to0.
\end{cases}}
\tag{IA-SP14.54}
```

This is reconstructive. The standard phasewise categorical layer has no
canonical adjacent-channel incidence maps under the declared multiplicity
symmetry. It does not classify arbitrary Hall, derived, geometric, or
incidence-enriched constructions.

## 11. Comprehensive Open Boundary

The central positive coprime problem remains (IA-SP14.1).

The open absolute-phase interface is a row-uniform theorem converting the
actual rooted placement, legal support geometry, or cyclic genealogy of a
zero-facing word into failure of the anchored partial-transversal condition.

The open carrier fork is either an exclusion of the anchored monomer-dimer
congruence in the factorization branch, or a target-sensitive theorem inside a
deformable same-carrier fiber in the nonfactorization branch.

The open boundary-completion interface is a non-tautological structural
theorem proving saturated decoder rejection for every zero-complete hard
carrier, for example by forcing (IA-SP14.52) or by proving incompatibility
with legal cyclic genealogy.

The open carry-rectification interface is a theorem coupling the absolute
integral carry section to positive one-sided legal structure. Signed legal
membership alone does not give positivity, $0/1$ incidence, neutrality,
containment, or decoding.

The open rooted-ball interface is a pointwise target-sensitive centered
residual theorem. Current covariant averages and no-wrap arc counts do not
show that the distinguished zero has nonzero residual.

The signed and noncoprime branches remain separate: signed all-rank exclusion
does not inherit the positive-mass order, and noncoprime closure requires
faithful full-$D$ sheet cancellation rather than reduced-row vanishing alone.

## 12. Explored-Route Register

| Route or information class | Exact disposition |
|---|---|
| Fixed-row masks, residuals, Fourier data, flat cores, and positive mass | Equivalent descriptions of one target fiber; insufficient without a new coercive theorem. |
| Fixed-modulus mixing and small-divisor saturation | Proved at fixed modulus; not uniform at the growing modulus $D$. |
| Pair carries and centered pair cores | Exact for differences inside an affine torsor; lose the absolute denominator coset and cannot decide the zero fiber. |
| Scalar recutting and phase-blind prefix/suffix summaries | Closed as independent mechanisms; only internally controlled absolute phase can add information. |
| Edit span alone | Gives an exact one-band displayed-row exclusion; noncoercive for dispersed multi-band edits. |
| Factor-cardinality counting without absolute placement | Sharp at the abstract start-set level by the mechanical transversal; cannot strengthen the pathwise condition alone. |
| Phase/transport cover plus legality | False as a contradiction; legal complete-cover fibers and rigid complete-cover aliases exist. |
| Support-enriched phase factorization | Equivalent to all zeros being singleton rigid monomer-dimer bridges; conditional, not established. |
| Bounded boundary jets after state saturation | Reconstruct or reject each target-conditioned word; without an independent rejection theorem the decoder is an endpoint reformulation. |
| Connected completion lattices and unit endpoint edges | Prove zero isolation and a factorization criterion, but do not exclude an isolated zero vertex. |
| Same-boundary-carrier neutral descent | Closed inside one saturated completion fiber by zero uniqueness; carrier-changing descent remains open. |
| Full displacement state or complete cyclic carry-rank data | Reconstructive at the proved scope; not a lossy obstruction. |
| Standard affine-Borel/Hall categorification | Supplies standard closures and rank recovery but no canonical legal gluing or zero obstruction. |
| Rotation multiplicity | Produces many roots of one necklace but only one canonical zero ideal; does not force a second zero or containment. |
| Ambient signed polynomial realization | Does not imply positive one-sided legal realization. |
| Rooted-ball target averages and raw arc overlap | Exact covariant averages are governed by cyclic arc data; without a pointwise centered residual theorem they do not exclude the distinguished target. |
| Numerical row bounds and finite family exclusions | Retained only when they certify an exact theorem obligation or expose a general mechanism; not general row exclusion by themselves. |

## 13. Finite And Computational Retention Boundary

Finite and computational material enters the theorem state only when it is a
theorem-level exact certificate, an empirical constraint with a stated
non-extrapolation boundary, or a finite witness closing a reusable false
implication. Routine probe outcomes and diagnostic censuses are not
theorem-state inputs.
