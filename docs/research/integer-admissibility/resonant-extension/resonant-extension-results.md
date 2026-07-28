# Resonant-Extension Results

Status: canonical exact-results note for the audited IA master-module package  
Date: 2026-07-18

This note promotes the exact class-level content of IA-F1--IA-F5.  It imports
the cyclic Smith theorem ML-R4, the complete lattice obstruction ML-R5, the
canonical carry recurrence, the legal-bridge reconstruction, CRF-R35, CRF-R38, CRF-R47,
and CRF-R50 under their stated hypotheses.  These results organize existing
integer-admissibility coordinates; they do not exclude a new cycle family.

Fix a rooted binary word $w=(w_0,\ldots,w_{n-1})$ with

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

Use the branch maps

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2},
```

and define the rooted translation numerator by

```math
\rho(w)
=\sum_{j=0}^{n-1}
w_j2^j3^{\sum_{m=j+1}^{n-1}w_m},
\qquad
2^nT_w(x)=3^ux+\rho(w).
```

Physical phase indices are cyclic modulo $n$.  When odd-step coordinates are
used, root at an odd step and write $j_i$ for the physical position of odd
step $i$ and $\boldsymbol\gamma=(\gamma_i)_{i=0}^{u-1}$ for the following
zero-gap word.

## RE-R1 — Cyclic obstruction and canonical carry class

**Status: Proved for every positive-$D$ rooted word in the common
$1\le u<n$ domain.**  Define the physical cyclic branch operator

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j
```

and the branch-source vector

```math
\mathbf w=(w_0,\ldots,w_{n-1})^{\mathsf T}.
```

The **cyclic obstruction class** is

```math
\boxed{
\mathfrak o(w):=[\mathbf w]\in\operatorname{coker}A_w.}
```

It satisfies

```math
\boxed{
\mathfrak o(w)=0
\Longleftrightarrow
D\mid\rho(w).}
```

Let $R=(R_0,\ldots,R_{n-1})^{\mathsf T}$ be the vector of canonical least
parity-cylinder residues, and let $\kappa=(\kappa_j)_j$ be the canonical carry
representative defined by

```math
R_{j+1}=T_{w_j}(R_j)+\kappa_j2^{n-1}.
```

Then

```math
\boxed{
A_wR=\mathbf w+2^n\kappa.}
```

Consequently the lift-independent **carry class**

```math
\mathfrak c(w):=[\kappa]\in\operatorname{coker}A_w
```

obeys

```math
\boxed{
\mathfrak o(w)=-2^n\mathfrak c(w).}
```

Since $D$ is odd and ML-R4 gives
$\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z$, multiplication by $2^n$
is an automorphism.  Hence

```math
\boxed{
\mathfrak o(w)=0
\Longleftrightarrow
\mathfrak c(w)=0.}
```

The class is invariant under the natural cokernel isomorphism induced by
cyclic rotation.  The bounded alphabet and threshold geometry of the
canonical $\kappa$ are properties of its distinguished $2$-adic
representative, not of the abstract class alone.

**Proof.**  The rational profile $X=(X_j)_j$ is the unique rational solution
of

```math
A_wX=\mathbf w.
```

The determinant is nonzero, so this solution is unique.  The class
$[\mathbf w]$ vanishes exactly when an integral solution exists, which is
ML-R5's criterion $D\mid\rho(w)$.  Multiplying the carry recurrence by $2$
gives

```math
2R_{j+1}-3^{w_j}R_j=w_j+2^n\kappa_j,
```

and hence the vector identity and class relation.  Replacing $R$ by
$R+2^nz$ replaces $\kappa$ by $\kappa+A_wz$, proving lift independence.
Cyclic rotation permutes the equations and their source vector. $\square$

There is also an explicit cokernel coordinate.  For $b\in\mathbb Z^n$, put

```math
\lambda_w(b)
=
\sum_{j=0}^{n-1}
2^j3^{\sum_{m=j+1}^{n-1}w_m}b_j.
```

Then reduction modulo $D$ induces an isomorphism

```math
\overline\lambda_w:
\operatorname{coker}A_w
\overset{\sim}{\longrightarrow}
\mathbb Z/D\mathbb Z,
```

under which

```math
\boxed{
\overline\lambda_w(\mathfrak o(w))=\rho(w),
\qquad
\overline\lambda_w(\mathfrak c(w))=-2^{-n}\rho(w)
\pmod D.}
```

Indeed, iterating $2x_{j+1}=3^{w_j}x_j+b_j$ around the cycle gives
$Dx_0=\lambda_w(b)$.  Therefore $\lambda_w(A_wx)=Dx_0$.  The coefficient
$2^{n-1}$ of $b_{n-1}$ is a unit modulo odd $D$, so the induced character is
surjective; ML-R4 supplies the equal finite orders.

## RE-R2 — Integral splitting of triangular monodromy

**Status: Proved for every positive-$D$ rooted word in the common
$1\le u<n$ domain.**  Put

```math
B_0=
\begin{pmatrix}1&0\\0&2\end{pmatrix},
\qquad
B_1=
\begin{pmatrix}3&1\\0&2\end{pmatrix},
```

and use the same composition convention as $T_w$.  The triangular monodromy
is

```math
M_w
=B_{w_{n-1}}\cdots B_{w_0}
=
\begin{pmatrix}
3^u&\rho(w)\\
0&2^n
\end{pmatrix}.
```

For $U_x=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)$ with
$x\in\mathbb Z$,

```math
U_x^{-1}M_wU_x
=
\begin{pmatrix}
3^u&\rho(w)-Dx\\
0&2^n
\end{pmatrix}.
```

Therefore

```math
\boxed{
D\mid\rho(w)
\Longleftrightarrow
M_w\text{ splits by an integral unipotent conjugacy}.}
```

The unique splitting parameter is $x=\rho(w)/D=X_0$.  Equivalently, the
given filtered integral extension

```math
0\longrightarrow\mathbb Z_{3^u}
\longrightarrow(\mathbb Z^2,M_w)
\longrightarrow\mathbb Z_{2^n}
\longrightarrow0
```

splits over its original lattice exactly on the integer-admissible branch.
Here $\mathbb Z_a$ denotes the rank-one $\mathbb Z[T]$-module on which $T$
acts by $a$.  Its extension class is $\rho(w)\bmod D$ in

```math
\operatorname{Ext}^1_{\mathbb Z[T]}
(\mathbb Z_{2^n},\mathbb Z_{3^u})
\cong\mathbb Z/D\mathbb Z.
```

**Proof.**  Direct multiplication gives the displayed conjugacy.  A filtered
section has the form $1\mapsto xe_1+e_2$ and is equivariant exactly when
$3^ux+\rho(w)=2^nx$, or $Dx=\rho(w)$.  The standard one-relation resolution
of $\mathbb Z_{2^n}$ gives the displayed Ext group. $\square$

The word “integral” is essential: rational diagonalization, splitting after
passing to a finite-index lattice, or conjugacy by a nonunimodular rational
matrix is weaker and does not imply integer admissibility.

## RE-R3 — Lifted determinant height and CRF-R47 character

**Status: Proved for every legal canonical bridge, with the arithmetic
criterion in coprime rows.**  Let $L$ be a legal bridge and let $j_t$ be the
physical position of odd step $t$.  The exact bridge reconstruction gives

```math
j_t
=t+P(t)
=\left\lfloor\frac{tn}{u}\right\rfloor-L_t.
```

Define the **lifted determinant height**

```math
\mathfrak h_t:=nt-uj_t.
```

If

```math
r_t
=zt-u\left\lfloor\frac{zt}{u}\right\rfloor,
```

then

```math
\boxed{
\mathfrak h_t=r_t+uL_t.}
```

Consequently CRF-R47's Laurent section is exactly the lifted-height character

```math
\boxed{
\mathcal P_L(Y)
=\sum_{t=0}^{u-1}Y^{-\mathfrak h_t}.}
```

When $\gcd(n,u)=1$, let $\gamma$ be the CRF-R38 Knight unit.  Then

```math
\boxed{
F(L)
\equiv
3^{u-1}\mathcal P_L(\gamma)
\equiv
\gamma^{n(u-1)}\mathcal P_L(\gamma)
\pmod D.}
```

Thus

```math
\boxed{
D\mid F(L)
\Longleftrightarrow
\mathcal P_L(\gamma)\equiv0\pmod D.}
```

The factor $3^{u-1}$ is a unit modulo $D$ and must be retained when values,
rather than only vanishing, are compared.

**Proof.**  Substitute the bridge reconstruction into $nt-uj_t$ and use
$n=u+z$ to obtain $r_t+uL_t$.  Since $\gamma^u=2$ and $\gamma^n=3$ modulo
$D$,

```math
\gamma^{-\mathfrak h_t}
=\gamma^{-nt+uj_t}
\equiv3^{-t}2^{j_t}\pmod D.
```

Multiplication by $3^{u-1}$ and summation gives the rooted numerator $F(L)$.
$\square$

CRF-R50 is the discrete boundary of this lifted-height occupation character:
multiplication by $1-Y^{-1}$ telescopes every maximal constant-height run to
its two endpoints.

## RE-R4 — Exact coprime arithmetic quotient and legal relation lattices

**Status: Proved for every coprime positive-$D$ row.**  Assume
$\gcd(n,u)=1$ and define

```math
\mathscr K_{n,u}
:=
\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3).
```

Choose integers $q_{\mathrm K},k_{\mathrm K}$ with
$q_{\mathrm K}u-k_{\mathrm K}n=1$, and let
$\gamma=2^{q_{\mathrm K}}3^{-k_{\mathrm K}}\pmod D$.  Then evaluation at
$\gamma$ gives

```math
\boxed{
\mathscr K_{n,u}\cong\mathbb Z/D\mathbb Z.}
```

For any integer representative $\widetilde\gamma$ of the unit $\gamma$, the
Laurent ideals agree exactly:

```math
\boxed{
(Y^u-2,Y^n-3)=(D,Y-\widetilde\gamma)
\quad\text{in }\mathbb Z[Y,Y^{-1}].}
```

Therefore every Laurent polynomial $Q$ satisfies

```math
\boxed{
Q\in(Y^u-2,Y^n-3)
\Longleftrightarrow
Q(\gamma)\equiv0\pmod D.}
```

In particular, RE-R3 gives

```math
\boxed{
D\mid F(L)
\Longleftrightarrow
\mathcal P_L\in(Y^u-2,Y^n-3).}
```

**Proof.**  In the quotient, $(Y^u)^n=(Y^n)^u$ gives $D=0$.  Both $2=Y^u$
and $3=Y^n$ are units, and Bézout gives

```math
Y=Y^{q_{\mathrm K}u-k_{\mathrm K}n}
=2^{q_{\mathrm K}}3^{-k_{\mathrm K}}.
```

Hence the natural map $\mathbb Z/D\mathbb Z\to\mathscr K_{n,u}$ is
surjective.  Evaluation $Y\mapsto\gamma$ is an inverse because
$\gamma^u=2$ and $\gamma^n=3$ modulo $D$.  Its kernel is
$(D,Y-\widetilde\gamma)$.  Since the original quotient map has kernel
$(Y^u-2,Y^n-3)$, the two kernels agree, proving the ideal identity and
membership test. $\square$

The quotient contains only the distinguished Knight fiber.  Circuit and
Graver language belongs to a finite integer relation lattice, not directly to
this Laurent ideal.  For a declared finite exponent set $S\subset\mathbb Z$,
define

```math
\Phi_{n,u,S}:\mathbb Z^S\longrightarrow\mathbb Z/D\mathbb Z,
\qquad
(c_s)_{s\in S}\longmapsto\sum_{s\in S}c_s\gamma^s,
```

and put $\mathcal L_{n,u,S}=\ker\Phi_{n,u,S}$.  Coefficient realization gives

```math
\boxed{
\mathcal L_{n,u,S}
\cong
(Y^u-2,Y^n-3)
\cap
\bigoplus_{s\in S}\mathbb ZY^s.}
```

Circuits and the Graver basis are well-defined for this finite-rank lattice.
Because $De_s\in\mathcal L_{n,u,S}$ and conformal decomposition need not
preserve interval legality, endpoint order, cap normalization, or bridge
realizability, this definition does not prove a legal inverse theorem.  An
alternative finite formulation uses coefficient matrices for bounded-support
integral syzygies

```math
Q=A(Y)(Y^u-2)+B(Y)(Y^n-3).
```

### RE-R4a — Axis collapse and the boxed Graver boundary

**Status: Proved for every finite exponent set in the RE-R4 coprime
quotient.**

Write $e_s$ for the coordinate vector at $s\in S$. For every $s$,

```math
\boxed{
\mathcal L_{n,u,S}\cap\mathbb Ze_s
=D\mathbb Ze_s.}
\tag{RE-R4a.1}
```

Consequently, no relation supported on at least two coordinates is
support-minimal: $De_s$ is a nonzero relation on a proper subset of its
support.

This conclusion is independent of circuit convention. Under the
lattice-primitive support-minimal convention, the only circuits are
$\pm De_s$. Under the ambient-gcd convention, when $D>1$ the saturation is

```math
\operatorname{sat}(\mathcal L_{n,u,S})=\mathbb Z^S,
```

so the normalized axis vectors $\pm e_s$ lie in the saturation but not in
$\mathcal L_{n,u,S}$; the modular lattice itself has no ambient-primitive
support-minimal element. In neither convention is there a multi-support
ordinary circuit to extract.

For the conformal order $\sqsubseteq$, let
$\mathcal G(\mathcal L_{n,u,S})$ be the Graver basis. Then

```math
\boxed{
\mathcal G(\mathcal L_{n,u,S})
=
\{\pm De_s:s\in S\}
\cup
\mathcal G_{\mathrm{mix}},}
\tag{RE-R4a.2}
```

where every $g\in\mathcal G_{\mathrm{mix}}$ satisfies

```math
|\operatorname{supp}g|\ge2,
\qquad
|g_s|<D
\quad(s\in S).
\tag{RE-R4a.3}
```

Every $c\in\mathcal L_{n,u,S}\setminus\{0\}$ decomposes conformally into
Graver elements $g^{(j)}\sqsubseteq c$. Hence coordinate signs, support
containment, and any coordinate box containing $c$ pass to the extracted
atoms. If $|c_s|<D$ for every $s$, none of those atoms is an axis relation.

On the positive cone, every
$c\in\mathcal L_{n,u,S}\cap\mathbb N^S$ is a sum of minimal positive
zero-sum vectors $h^{(j)}$, each obeying

```math
\sum_{s\in S}h_s^{(j)}\le D.
\tag{RE-R4a.4}
```

**Proof.** Since $\gamma^s$ is a unit modulo $D$,
$m\gamma^s\equiv0\pmod D$ exactly when $D\mid m$, proving
(RE-R4a.1) and the support-minimal conclusions. The same axis relations show
that the saturation is all of $\mathbb Z^S$.

If a non-axis Graver element had $|g_s|\ge D$, then
$\operatorname{sgn}(g_s)De_s\sqsubseteq g$ would be a proper nonzero
conformal lattice element, contradicting Graver minimality. This proves
(RE-R4a.2)--(RE-R4a.3). Repeatedly split any non-Graver relation into two
nonzero conformal relations; the $\ell^1$ norm strictly decreases, so the
process terminates in a conformal Graver decomposition.

For a positive relation, repeatedly remove a minimal nonempty positive
zero-sum subvector. In a minimal zero-sum sequence in
$\mathbb Z/D\mathbb Z$, the proper partial sums are distinct; otherwise
their difference is a proper zero-sum subsequence. There are only $D$
residues, so its length is at most $D$, proving (RE-R4a.4). $\square$

The preserved box data are not bridge legality. Cyclic endpoint order,
canonical rooting, nested caps, least period, and bridge realizability are
not conformally hereditary. A Hilbert-basis inverse would preserve them only
after an additive homogeneous encoding of those conditions is proved; no
such encoding is currently known.

## RE-R5 — Integral odd-phase elimination and weighted Green gauge

**Status: Proved for every legal canonical bridge rooted at an odd step.**
Let

```math
\gamma_i=j_{i+1}-j_i-1
```

be the number of zero steps following odd step $i$, and define the odd-phase
operator

```math
(\mathcal B_{\boldsymbol\gamma}x)_i
=2^{\gamma_i+1}x_{i+1}-3x_i.
```

For a physical source $b\in\mathbb Z^n$, define its gap elimination by

```math
(E_{\boldsymbol\gamma}b)_i
=\sum_{s=0}^{\gamma_i}2^sb_{j_i+s}.
```

Eliminating every zero-phase variable from $A_wv=b$ gives

```math
\boxed{
\mathcal B_{\boldsymbol\gamma}x
=E_{\boldsymbol\gamma}b,
\qquad x_i=v_{j_i}.}
```

The elimination is integral: there are unimodular integer matrices $P,Q$
such that, up to signs on the identity block,

```math
\boxed{
PA_wQ=I_z\oplus\mathcal B_{\boldsymbol\gamma}.}
```

For $b=\mathbf w$, one has $E_{\boldsymbol\gamma}\mathbf w=\mathbf1$, so

```math
\mathcal B_{\boldsymbol\gamma}x=\mathbf1
```

and $\mathfrak o(w)$ corresponds to
$[\mathbf1]\in\operatorname{coker}\mathcal B_{\boldsymbol\gamma}$.

Now use the legal-bridge identity

```math
\gamma_i=a_i+L_i-L_{i+1},
```

put

```math
D_L=\operatorname{diag}(2^{L_0},\ldots,2^{L_{u-1}}),
\qquad
(\mathcal G_az)_i=2^{a_i+1}z_{i+1}-3z_i,
```

and define the weighted bridge lattice

```math
\Lambda_L:=D_L^{-1}\mathbb Z^u.
```

Then

```math
\boxed{
\mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a.}
```

Thus $\mathcal G_a$ preserves $\Lambda_L$, and $D_L$ induces

```math
\boxed{
\operatorname{coker}(\mathcal G_a:\Lambda_L\to\Lambda_L)
\cong
\operatorname{coker}\mathcal B_{\boldsymbol\gamma}
\cong
\operatorname{coker}A_w.}
```

Under this isomorphism the obstruction class is represented by

```math
\boxed{
[2^{-L}]
\in
\Lambda_L/\mathcal G_a\Lambda_L.}
```

Here $2^{-L}$ denotes $(2^{-L_i})_i$.  The bridge gauge is therefore exact on
$\Lambda_L$, but is generally not a unimodular conjugacy on the standard
lattice $\mathbb Z^u$.

The operator $\mathcal G_a$ preserves both $\mathbb Z^u$ and $\Lambda_L$.
For the inclusion $\mathbb Z^u\subseteq\Lambda_L$, the induced map is an
abstract isomorphism

```math
\boxed{
\operatorname{coker}(\mathcal G_a:\mathbb Z^u\to\mathbb Z^u)
\overset{\sim}{\longrightarrow}
\operatorname{coker}(\mathcal G_a:\Lambda_L\to\Lambda_L).}
```

Indeed, $\Lambda_L/\mathbb Z^u$ is a finite $2$-group, so the kernel and
cokernel induced by inclusion are $2$-primary.  Both displayed cokernels have
order $|\det\mathcal G_a|=D$, which is odd, so those kernel and cokernel groups
vanish.  This abstract isomorphism does not preserve simple representatives.

**Proof.**  A zero row has equation
$2v_{m+1}-v_m=b_m$ and hence a unit coefficient $-1$ at the eliminated
variable.  Successive unimodular elimination across the gap following $j_i$
produces

```math
2^{\gamma_i+1}v_{j_{i+1}}-3v_{j_i}
=\sum_{s=0}^{\gamma_i}2^sb_{j_i+s}.
```

For the bridge gauge, direct substitution gives
$\mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a$.  If
$y\in\Lambda_L$, then $D_Ly\in\mathbb Z^u$; the gauge identity implies
$D_L\mathcal G_ay\in\mathbb Z^u$, so $\mathcal G_a$ preserves the weighted
lattice.  The gauge gives the first cokernel isomorphism and transports
$[\mathbf1]$ to $[D_L^{-1}\mathbf1]=[2^{-L}]$.

For the inclusion of the standard lattice, apply the snake lemma to the
$\mathcal G_a$-equivariant sequence

```math
0\longrightarrow\mathbb Z^u
\longrightarrow\Lambda_L
\longrightarrow\Lambda_L/\mathbb Z^u
\longrightarrow0.
```

The kernel and cokernel of the induced map between the first two cokernels
are subquotients of groups on the finite $2$-group
$\Lambda_L/\mathbb Z^u$, hence are $2$-primary.  Both cokernels have order
$|\det\mathcal G_a|=D$, which is odd, so the induced map is an isomorphism.
$\square$

### Further Exact Consequences

For the candidate profile, $x=D_Ly$ gives

```math
\boxed{
\mathcal G_ay=2^{-L}.}
```

The mechanical profile $\alpha$ satisfies $\mathcal G_a\alpha=\mathbf1$.
Therefore $Z=\alpha-y$ satisfies exactly CRF-R35's equation

```math
\boxed{
\mathcal G_aZ=\mathbf1-2^{-L}.}
```

Define the mechanical cyclic source character, with dyadic values reduced
modulo odd $D$, by

```math
\lambda_a(b)=\sum_{t=0}^{u-1}\omega_tb_t,
\qquad
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

Iteration around the mechanical cycle gives $Dy_0=\lambda_a(b)$.  On the
three distinguished sources,

```math
\boxed{
\lambda_a(2^{-L})=F(L),
\qquad
\lambda_a(\mathbf1)=M_{u,z},
\qquad
\lambda_a(\mathbf1-2^{-L})
=M_{u,z}-F(L)
=\Delta_{\mathrm{AB}}^{\mathrm{root}}(L).}
```

Thus the candidate source $2^{-L}$ carries the physical obstruction class,
while CRF-R35's nonnegative comparison source is its affine complement relative
to the mechanical source.  The cokernel modulo $D$ does not retain the
canonical-root refinement modulo $2D$.

Finally, write the rational profile as
$X=R+2^n\upsilon$ and let $\widehat\upsilon$ be the restriction of
$\upsilon$ to odd phases.  Then the physical lift equation
$A_w\upsilon=-\kappa$ becomes

```math
\mathcal G_a(D_L^{-1}\widehat\upsilon)
=-D_L^{-1}E_{\boldsymbol\gamma}\kappa.
```

### Proof Of The Further Exact Consequences

The odd-phase candidate equation is
$\mathcal B_{\boldsymbol\gamma}x=\mathbf1$.  Substituting $x=D_Ly$ into the
gauge identity gives
$D_L\mathcal G_ay=\mathbf1$, hence
$\mathcal G_ay=2^{-L}$.  Subtracting this equation from
$\mathcal G_a\alpha=\mathbf1$ proves the equation for $Z$.

Iterating $\mathcal G_ay=b$ once around the mechanical cycle gives

```math
Dy_0=\sum_{t=0}^{u-1}\omega_tb_t=\lambda_a(b).
```

Substitution of $b=2^{-L}$, $\mathbf1$, and
$\mathbf1-2^{-L}$ gives the three displayed character identities.  Finally,
$A_wX=\mathbf w$ and $A_wR=\mathbf w+2^n\kappa$ imply
$A_w\upsilon=-\kappa$.  Integral gap elimination followed by the bridge
gauge gives the displayed carry equation. $\square$

The small physical carry alphabet is first aggregated by powers of two across
each gap and then rescaled by the bridge-dependent gauge.  Exact compression
therefore does not preserve small support, bounded coefficients, or a simple
sign pattern.

## RE-R6 — Master class-level unification and representative boundary

**Status: Proved from RE-R1--RE-R5 and CRF-R47.**  At a canonical odd-step root,
the following are exact realizations of the same obstruction class:

```math
\mathfrak o(w)=[\mathbf w]
\in\operatorname{coker}A_w,
```

```math
-2^n[\kappa]
\in\operatorname{coker}A_w,
```

```math
[\mathbf1]
\in\operatorname{coker}\mathcal B_{\boldsymbol\gamma},
```

```math
[2^{-L}]
\in\Lambda_L/\mathcal G_a\Lambda_L,
```

```math
\rho(w)=F(L)
\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D,
```

and the triangular monodromy extension class
$\rho(w)\bmod D$.  Under the displayed natural isomorphisms and scalar
coordinates, all these classes and residues vanish exactly when
$D\mid\rho(w)$.

The comparison source $\mathbf1-2^{-L}$ is not another independent
obstruction.  It is the affine difference between the mechanical and
candidate representatives and has arithmetic coordinate
$\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)=M_{u,z}-F(L)$.

Therefore the class-level unification is exact, but the representative-level
geometry remains nontrivial:

- $\kappa$ retains bounded $2$-adic carry and threshold information;
- $2^{-L}$ and $\mathbf1-2^{-L}$ retain positivity and bridge height;
- $\mathcal P_L$ retains sparse lifted-height support;
- the canonical rooted loss retains a modulo-$2D$ refinement;
- separate resultants retain norm information over roots other than the
  distinguished Knight point.

No argument may count these as independent random obstructions, but neither
may it discard their different representative constraints by collapsing
immediately to $\mathbb Z/D\mathbb Z$.

## Open Interfaces

The audited master package leaves the following claims open:

1. a legal Graver, Hilbert-basis, decorated-path, or sparse-syzygy inverse
   theorem after an exact legality encoding;
2. representative-level transfer of positivity, support, sign, or bounded
   carry complexity through the weighted bridge gauge;
3. the noncoprime cyclotomic synthesis IA-F6;
4. arithmetic nonvanishing for two Knight intervals and the remaining
   rank-two bridge families;
5. any theorem converting the class-level organization into a uniform cycle
   exclusion.
