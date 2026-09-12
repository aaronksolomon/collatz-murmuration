# IA-R1 — Cyclic Transfer And Obstruction

Date: 2026-07-26

Status: comparison-audited canonical-family draft; source files and monolithic canonical file remain unchanged

This file follows [`results-file-standard.md`](../../../results-file-standard.md), including its stable-label, status, scope, derivation, and reusable-named-subresult rules. It is the contained canonical draft for the `IA-R1` family and uses [`ia-canonical-symbol-glossary.md`](../../reference/ia-canonical-symbol-glossary.md).

## Definitions And Scope

Fix a rooted binary word

```math
w=(w_0,\ldots,w_{n-1}),
\qquad
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0,
```

where $u=\sum_jw_j$. Physical indices $j$ are cyclic modulo $n$. Use the branch maps

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2},
```

and define the rooted translation numerator by

```math
\rho(w)
:=
\sum_{j=0}^{n-1}
w_j2^j3^{\sum_{\ell=j+1}^{n-1}w_\ell},
\qquad
2^nT_w(x)=3^ux+\rho(w).
```

Put

```math
d=\gcd(n,u)=\gcd(z,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
\qquad
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0}.
```

Choose $c,k\in\mathbb Z$ with $cu_0+kz_0=1$. The twisted sheet Knight ring is

```math
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]
\big/
(S^d-1,\;Y^{u_0}-2S^k).
```

For $0\le t<u$, define

```math
\lambda_t
:=
\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
\qquad
\bar r_t
:=
tz_0-u_0\lambda_t,
\qquad
s_t
\equiv
-ct-k\lambda_t
\pmod d,
```

and

```math
e_t
:=
S^{s_t}Y^{u_0-1-\bar r_t}.
```

The $e_t$ permute the standard monomial basis, so

```math
\Psi_d:\mathbb Z^u\overset{\sim}{\longrightarrow}\mathscr K_d,
\qquad
\Psi_d(v)
:=
\sum_{t=0}^{u-1}v_te_t,
```

is unimodular. Define the mechanical increments, bridge transfer, sheet transfer factor, and ring transfer by

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor,
```

```math
\left(
\mathsf A_a^{\mathrm{br}}v
\right)_t
:=
2^{a_t+1}v_{t+1}-3v_t,
\qquad
f_d
:=
2S^cY^{z_0}-3,
\qquad
\mathsf A_{f_d}^{\mathrm{ring}}
:=
m_{f_d}.
```

When $d=1$, put

```math
\mathscr K_1
:=
\mathbb Z[Y,Y^{-1}]/(Y^u-2),
\qquad
f_1
:=
2Y^z-3,
```

and distinguish the finite arithmetic quotient

```math
\mathscr K_{n,u}
:=
\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)
\cong
\mathscr K_1/(f_1).
```

## IA-R1.0 — Master Cyclic Transfer Theorem

**Status: Proved.**

Let $m\ge1$, let $A_i$ be nonnegative powers of $2$, let $B_i$ be nonnegative powers of $3$, and consider

```math
A_iy_{i+1}-B_iy_i=q_i,
\qquad
i\pmod m.
\tag{IA-R1.1}
```

Write $A=\prod_iA_i$, $B=\prod_iB_i$, and assume $A\ne B$. For a directed interval $I=[r,s)$, put

```math
A_I
:=
\prod_{i=r}^{s-1}A_i,
\qquad
B_I
:=
\prod_{i=r}^{s-1}B_i,
```

and

```math
\Theta_I(q)
:=
\sum_{j=r}^{s-1}
\left(
\prod_{i=r}^{j-1}A_i
\right)
\left(
\prod_{i=j+1}^{s-1}B_i
\right)
q_j.
```

Then

```math
\boxed{
A_Iy_s-B_Iy_r
=
\Theta_I(q),}
\tag{IA-R1.2}
```

interval contraction is associative, and the cyclic matrix $C$ of (IA-R1.1) satisfies

```math
\boxed{
\det C
=
(-1)^{m-1}(A-B),
\qquad
\operatorname{SNF}(C)
=
\operatorname{diag}(1,\ldots,1,|A-B|).}
\tag{IA-R1.3}
```

If $I$ and its complementary directed arc $J$ meet at $y_r,y_s$, then

```math
(A-B)y_r
=
B_J\Theta_I(q)+A_I\Theta_J(q),
```

```math
(A-B)y_s
=
A_J\Theta_I(q)+B_I\Theta_J(q).
```

Thus interval elimination, complementary-arc Green formulas, endpoint closure, and the associated CRT pins are operations on one integral cyclic transfer equation.

For the positive-$D$ Collatz row, the temporal mechanical circuit has $A=2^n$ and $B=3^u$. The unimodular temporal-to-sheet map satisfies

```math
\boxed{
f_d\Psi_d(v)
=
\Psi_d
\left(
\mathsf A_a^{\mathrm{br}}v
\right),}
\tag{IA-R1.4}
```

and

```math
\boxed{
\mathscr K_d/(f_d)
\cong
\mathbb Z/D\mathbb Z,
\qquad
\operatorname{SNF}
\left(
\mathsf A_{f_d}^{\mathrm{ring}}
\right)
=
\operatorname{diag}(1,\ldots,1,D).}
\tag{IA-R1.5}
```

When $d=1$, the quotient is exactly the finite Knight quotient:

```math
\boxed{
\mathscr K_1/(f_1)
\cong
\mathscr K_{n,u}.}
\tag{IA-R1.6}
```

### Proof

Multiply the equation at $j$ by the earlier $A_i$ and later $B_i$ products in $\Theta_I$. Every interior term cancels, proving (IA-R1.2) and associativity. Apply (IA-R1.2) to complementary arcs and eliminate either endpoint to obtain the two displayed closure formulas. The cyclic determinant has only the all-$A_i$ and all-$B_i$ permutations. Suitable proper minors are respectively powers of two and powers of three, so every proper determinantal divisor is one. This proves (IA-R1.3).

In the permutation monomial basis of $\mathscr K_d$, multiplication by $f_d$ is $\mathsf A_{f_d}^{\mathrm{ring}}$. The identities

```math
s_{t+1}
\equiv
s_t-c-ka_t
\pmod d,
\qquad
\bar r_{t+1}
=
\bar r_t+z_0-u_0a_t
```

give

```math
2S^cY^{z_0}e_{t+1}
=
2^{a_t+1}e_t.
```

Comparison of the $e_t$ coefficients proves (IA-R1.4).

Over $\mathbb C$, specialize $S=\zeta$ for $\zeta^d=1$. The determinant on that sheet character is

```math
\operatorname{Res}_Y
\left(
Y^{u_0}-2\zeta^k,\;
2\zeta^cY^{z_0}-3
\right)
=
\pm
\left(
\mathsf U\zeta-\mathsf V
\right).
```

Multiplying over all $d$ sheet characters gives

```math
\left|
\det
\left(
\mathsf A_{f_d}^{\mathrm{ring}}
\right)
\right|
=
\mathsf U^d-\mathsf V^d
=
D.
```

The assignments

```math
S
\longmapsto
\mathsf V\mathsf U^{-1},
\qquad
Y
\longmapsto
2^{c-k}3^k
\quad
\text{in }
\mathbb Z/D\mathbb Z
```

satisfy $S^d=1$, $Y^{u_0}=2S^k$, and $2S^cY^{z_0}=3$. They therefore define a surjection

```math
\mathscr K_d/(f_d)
\twoheadrightarrow
\mathbb Z/D\mathbb Z.
```

The source has order $D$ by the determinant calculation, so this map is an isomorphism and its cyclic cokernel gives the Smith form in (IA-R1.5).

If $d=1$, then $S=1$, $Y^u=2$, and

```math
Y^n-3
=
Y^{u+z}-3
\equiv
2Y^z-3
=
f_1
\pmod{Y^u-2}.
```

Therefore quotienting $\mathscr K_1$ by $(f_1)$ is exactly quotienting by $(Y^u-2,Y^n-3)$, proving (IA-R1.6). $\square$

Replacing the Bézout pair by

```math
c'=c+\ell z_0,
\qquad
k'=k-\ell u_0
```

and substituting $Y'=S^{-\ell}Y$ gives an explicit integral ring isomorphism between the two constructions. Thus IA-R1.0 is independent, up to this isomorphism, of the chosen pair $(c,k)$.

## IA-R1.7 — Cyclic Obstruction And Canonical Carry Class

**Status: Proved for every positive-$D$ rooted word in the declared domain.**

Define the physical cyclic branch transfer

```math
\left(
\mathsf A_w^{\mathrm{ph}}v
\right)_j
:=
2v_{j+1}-3^{w_j}v_j
```

and the branch-source vector

```math
\mathbf w
:=
(w_0,\ldots,w_{n-1})^{\mathsf T}.
```

The cyclic obstruction class is

```math
\mathfrak o(w)
:=
[\mathbf w]
\in
\operatorname{coker}
\mathsf A_w^{\mathrm{ph}}.
```

It satisfies

```math
\boxed{
\mathfrak o(w)=0
\Longleftrightarrow
D\mid\rho(w).}
```

Let $R=(R_j)_j$ be the canonical least parity-cylinder residue profile. Define the canonical carry representative $\kappa=(\kappa_j)_j$ by

```math
R_{j+1}
=
T_{w_j}(R_j)
+
\kappa_j2^{n-1}.
```

Then

```math
\boxed{
\mathsf A_w^{\mathrm{ph}}R
=
\mathbf w+2^n\kappa.}
```

Consequently the lift-independent carry class

```math
\mathfrak c(w)
:=
[\kappa]
\in
\operatorname{coker}
\mathsf A_w^{\mathrm{ph}}
```

obeys

```math
\boxed{
\mathfrak o(w)
=
-2^n\mathfrak c(w).}
```

Because $D$ is odd, multiplication by $2^n$ is an automorphism of the cyclic cokernel from IA-R1.0. Hence

```math
\boxed{
\mathfrak o(w)=0
\Longleftrightarrow
\mathfrak c(w)=0.}
```

Both classes are invariant under the natural cokernel isomorphism induced by cyclic rotation. The bounded alphabet and threshold geometry of $\kappa$ are properties of its distinguished $2$-adic representative, not of the abstract class alone.

For the rotation $w^{(j)}$ rooted at physical phase $j$, put

```math
\rho_j(w)
:=
\rho
\left(
w^{(j)}
\right).
```

The word has the unique rational cyclic profile

```math
\boxed{
X_j(w)
=
\frac{\rho_j(w)}D,
\qquad
0\le j<n.}
```

Its coordinates have odd reduced denominator. The profile is an integer cycle with the prescribed parities if and only if

```math
\boxed{
D\mid\rho_j(w)
}
```

for one, equivalently every, phase $j$.

For $\mathbf b=(b_j)_j\in\mathbb Z^n$, define the family-local cokernel character

```math
\operatorname{Char}_w(\mathbf b)
:=
\sum_{j=0}^{n-1}
2^j
3^{\sum_{\ell=j+1}^{n-1}w_\ell}
b_j.
```

Reduction modulo $D$ induces an isomorphism

```math
\overline{\operatorname{Char}}_w:
\operatorname{coker}
\mathsf A_w^{\mathrm{ph}}
\overset{\sim}{\longrightarrow}
\mathbb Z/D\mathbb Z,
```

under which

```math
\boxed{
\overline{\operatorname{Char}}_w
\left(
\mathfrak o(w)
\right)
=
\rho(w),
\qquad
\overline{\operatorname{Char}}_w
\left(
\mathfrak c(w)
\right)
\equiv
-2^{-n}\rho(w)
\pmod D.}
```

The same scalar obstruction has an integral triangular-monodromy realization. Define

```math
\operatorname{Mon}(w)
:=
\begin{pmatrix}
3^{w_{n-1}}&w_{n-1}\\
0&2
\end{pmatrix}
\cdots
\begin{pmatrix}
3^{w_0}&w_0\\
0&2
\end{pmatrix}
=
\begin{pmatrix}
3^u&\rho(w)\\
0&2^n
\end{pmatrix}.
```

For

```math
\operatorname{Uni}(x)
:=
\begin{pmatrix}
1&x\\
0&1
\end{pmatrix},
\qquad
x\in\mathbb Z,
```

one has

```math
\operatorname{Uni}(x)^{-1}
\operatorname{Mon}(w)
\operatorname{Uni}(x)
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
\operatorname{Mon}(w)
\text{ splits by an integral unipotent conjugacy}.}
```

The unique splitting parameter is $x=\rho(w)/D=X_0(w)$. Equivalently, the corresponding filtered integral extension represents $\rho(w)\bmod D$ in

```math
\operatorname{Ext}^1_{\mathbb Z[T]}
\left(
\mathbb Z_{2^n},
\mathbb Z_{3^u}
\right)
\cong
\mathbb Z/D\mathbb Z,
```

where $\mathbb Z_a$ is the rank-one $\mathbb Z[T]$-module on which $T$ acts by $a$.

### Proof

The rational profile $X=(X_j)_j$ is the unique rational solution of

```math
\mathsf A_w^{\mathrm{ph}}X
=
\mathbf w.
```

By IA-R1.0, the determinant has absolute value $D$, so the solution is unique. Direct affine composition gives $X_0=\rho(w)/D$, and rotation gives $X_j=\rho_j(w)/D$. Because $D$ is odd, every reduced denominator is odd. The adjacent-root recurrence

```math
2\rho_{j+1}(w)
=
3^{w_j}\rho_j(w)+w_jD
```

propagates divisibility by $D$ through every phase. After division by $D$, it gives

```math
2X_{j+1}
=
3^{w_j}X_j+w_j.
```

If $w_j=0$, this forces an integral $X_j$ to be even; if $w_j=1$, it forces $X_j$ to be odd. Thus one integral root yields the complete integer cycle with exactly the prescribed parity word.

More generally, iterating the scalar equations around the cycle gives

```math
Dx_0
=
\operatorname{Char}_w(\mathbf b)
```

for $\mathsf A_w^{\mathrm{ph}}x=\mathbf b$. Thus the obstruction class vanishes exactly when $D\mid\rho(w)$.

Multiplying the carry recurrence by $2$ gives

```math
2R_{j+1}-3^{w_j}R_j
=
w_j+2^n\kappa_j,
```

which is the displayed vector identity and class relation. Replacing $R$ by $R+2^n\mathbf v$ replaces $\kappa$ by $\kappa+\mathsf A_w^{\mathrm{ph}}\mathbf v$, proving lift independence. Cyclic rotation permutes the equations and source vector.

Finally, $\operatorname{Char}_w(\mathsf A_w^{\mathrm{ph}}x)=Dx_0$. The coefficient $2^{n-1}$ of $b_{n-1}$ is a unit modulo odd $D$, so the induced character is surjective. IA-R1.0 gives equal finite orders, and the two displayed character values follow from the obstruction and carry definitions.

Direct multiplication of the branch matrices gives $\operatorname{Mon}(w)$ and its conjugacy formula. An integral filtered section exists exactly when $Dx=\rho(w)$, which proves the splitting criterion and uniqueness. The standard one-relation resolution of $\mathbb Z_{2^n}$ gives the displayed extension group. Rational diagonalization or splitting after a finite-index lattice change is weaker and does not imply the integral criterion. $\square$

## IA-R1.8 — Coprime Arithmetic Quotient And Finite Relation Lattices

**Status: Proved for every coprime positive-$D$ row.**

Assume $\gcd(n,u)=1$. Choose $q_{\mathrm K},k_{\mathrm K}\in\mathbb Z$ with

```math
q_{\mathrm K}u-k_{\mathrm K}n
=
1,
```

and let

```math
\gamma
:=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}
\pmod D.
```

Evaluation at $\gamma$ gives

```math
\boxed{
\mathscr K_{n,u}
\cong
\mathbb Z/D\mathbb Z.}
```

For any integer representative $\widetilde\gamma$ of $\gamma$, the Laurent ideals agree:

```math
\boxed{
(Y^u-2,Y^n-3)
=
(D,Y-\widetilde\gamma)
\quad
\text{in }
\mathbb Z[Y,Y^{-1}].}
```

Therefore every Laurent polynomial $Q$ satisfies

```math
\boxed{
Q\in(Y^u-2,Y^n-3)
\Longleftrightarrow
Q(\gamma)\equiv0\pmod D.}
```

For a declared finite exponent set $\mathcal E\subset\mathbb Z$, define

```math
\operatorname{ev}_{\gamma,\mathcal E}:
\mathbb Z^{\mathcal E}
\longrightarrow
\mathbb Z/D\mathbb Z,
\qquad
(c_\ell)_{\ell\in\mathcal E}
\longmapsto
\sum_{\ell\in\mathcal E}
c_\ell\gamma^\ell.
```

Coefficient realization gives

```math
\boxed{
\ker
\operatorname{ev}_{\gamma,\mathcal E}
\cong
(Y^u-2,Y^n-3)
\cap
\bigoplus_{\ell\in\mathcal E}
\mathbb ZY^\ell.}
```

Circuits and the Graver basis are therefore well-defined for this finite-rank relation lattice.

### Proof

In $\mathscr K_{n,u}$,

```math
(Y^u)^n
=
(Y^n)^u
```

gives $D=0$. Both $2=Y^u$ and $3=Y^n$ are units, and Bézout gives

```math
Y
=
Y^{q_{\mathrm K}u-k_{\mathrm K}n}
=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}.
```

Hence the natural map $\mathbb Z/D\mathbb Z\to\mathscr K_{n,u}$ is surjective. Evaluation $Y\mapsto\gamma$ is an inverse because $\gamma^u=2$ and $\gamma^n=3$ modulo $D$. Its kernel is $(D,Y-\widetilde\gamma)$. Since the original quotient map has kernel $(Y^u-2,Y^n-3)$, the ideals agree, proving the quotient and membership statements.

Restricting Laurent coefficient realization to $\mathcal E$ identifies the kernel of $\operatorname{ev}_{\gamma,\mathcal E}$ with the displayed ideal intersection. This proves the finite relation-lattice statement. $\square$

### Scope Boundary

The finite relation lattice contains $D\mathbf e_\ell$ for every $\ell\in\mathcal E$. Conformal decomposition in this lattice need not preserve interval legality, endpoint order, cap normalization, or bridge realizability. Thus IA-R1.8 defines valid circuit and Graver objects but does not prove a legal inverse theorem.

The same lattice may equivalently be presented through bounded-support integral coefficient pairs multiplying $Y^u-2$ and $Y^n-3$; that presentation does not change the legality boundary.

The bridge specialization of the Laurent membership criterion follows once IA-R2 defines its family-local Laurent section and identifies its Knight evaluation with the rooted translation numerator. No bridge-local symbol is introduced in IA-R1.

## Family Boundary

IA-R1 establishes the cyclic transfer, obstruction, carry-class, sheet-ring, integral-monodromy, and coprime finite-lattice foundations. Its cokernel, scalar character, integral splitting class, and distinguished Knight evaluation are exact realizations of one cyclic obstruction.

That class-level equivalence does not erase representative information:

- $\kappa$ retains its bounded $2$-adic carry alphabet and threshold geometry;
- the physical and sheet transfer bases retain their coordinate meanings;
- finite relation-lattice decompositions need not preserve legality or endpoint order; and
- later legal bridge, Green, repayment, resultant, and pin objects retain positivity, support, norm, and locality information absent from the scalar quotient.

IA-R1 therefore does not by itself establish legal bridge geometry, representative positivity, Green-response bounds, repayment, pin descent, or prime-local exclusion.
