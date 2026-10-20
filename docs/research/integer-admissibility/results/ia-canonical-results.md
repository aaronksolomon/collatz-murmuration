# Integer Admissibility Canonical Results
2026-10-19 supplement: [reviewed CR15/FR05/RP02 adoption](../coordination/rounds/cr15/2026-10-19-cr15-CPR1-11-int.md). Earlier statements and source domains are preserved.

Date: 2026-07-27

Status: complete proved nine-family canonical consolidation through the frozen 311-result survey and named 2026-07-24 low-rank delta

This file follows [`results-file-standard.md`](../../results-file-standard.md). It contains the dependency-ordered `IA-R1`--`IA-R9` theorem families with exact hypotheses, derivations, and mathematical boundaries. Only proved, imported-proved, and computer-assisted-proved statements are admitted. Unproved positive claims are not theorem premises.

## Canonical Scope

The nine families consolidate the reviewed 62-result live set. Each family defines its own domain and notation before use; no coordinate-order change, cyclic reversal, root change, legality implication, or positivity implication is implicit across family boundaries.

The source theorem files remain authoritative for their original statements. The integration baseline predates `RE-R4a`, `RT-R14a`, and the post-Packet-06 `CTF-R1`--`CTF-R4` family and refinements. Those results remain proved in their source files and repository theorem index, but are not silently added to this frozen nine-family consolidation.

Direction-shaping negative, closed, and reusable historical statements are canonicalized separately in [`ia-canonical-historical-results.md`](ia-canonical-historical-results.md). Historical origin is provenance metadata rather than a theorem-admission decision.

## IA-R1 — Cyclic Transfer And Obstruction

### Definitions And Scope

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

### IA-R1.0 — Master Cyclic Transfer Theorem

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

#### Proof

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

### IA-R1.7 — Cyclic Obstruction And Canonical Carry Class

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

#### Proof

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

### IA-R1.8 — Coprime Arithmetic Quotient And Finite Relation Lattices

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

#### Proof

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

#### Scope Boundary

The finite relation lattice contains $D\mathbf e_\ell$ for every $\ell\in\mathcal E$. Conformal decomposition in this lattice need not preserve interval legality, endpoint order, cap normalization, or bridge realizability. Thus IA-R1.8 defines valid circuit and Graver objects but does not prove a legal inverse theorem.

The same lattice may equivalently be presented through bounded-support integral coefficient pairs multiplying $Y^u-2$ and $Y^n-3$; that presentation does not change the legality boundary.

The bridge specialization of the Laurent membership criterion follows once IA-R2 defines its family-local Laurent section and identifies its Knight evaluation with the rooted translation numerator. No bridge-local symbol is introduced in IA-R1.

### Family Boundary

IA-R1 establishes the cyclic transfer, obstruction, carry-class, sheet-ring, integral-monodromy, and coprime finite-lattice foundations. Its cokernel, scalar character, integral splitting class, and distinguished Knight evaluation are exact realizations of one cyclic obstruction.

That class-level equivalence does not erase representative information:

- $\kappa$ retains its bounded $2$-adic carry alphabet and threshold geometry;
- the physical and sheet transfer bases retain their coordinate meanings;
- finite relation-lattice decompositions need not preserve legality or endpoint order; and
- later legal bridge, Green, repayment, resultant, and pin objects retain positivity, support, norm, and locality information absent from the scalar quotient.

IA-R1 therefore does not by itself establish legal bridge geometry, representative positivity, Green-response bounds, repayment, pin descent, or prime-local exclusion.

## IA-R2 — Legal Transfer, Boundary, And Green Geometry

### Definitions And Scope

Fix a positive-determinant row

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

Temporal indices $t$ are cyclic modulo $u$. Define the lower mechanical increments by

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

A maximum-rooted legal bridge is a height vector $L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ with displayed endpoint convention $L_0=L_u=0$ such that

```math
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t.
```

Its temporal zero-gap word and odd-phase physical positions are

```math
g_t
:=
a_t+L_t-L_{t+1},
\qquad
j_t
:=
t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t.
```

Thus

```math
j_{t+1}-j_t=g_t+1.
```

The rooted translation numerator of the reconstructed word is denoted $\rho(L)$. Define the mechanical rooted-loss weights and rooted mechanical loss by

```math
\omega_t
:=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
:=
\sum_{t=0}^{u-1}
\omega_t\left(1-2^{-L_t}\right).
```

The odd-phase and mechanical bridge transfers are

```math
\left(
\mathsf A_{\mathbf g}^{\mathrm{odd}}x
\right)_t
:=
2^{g_t+1}x_{t+1}-3x_t,
```

```math
\left(
\mathsf A_a^{\mathrm{br}}y
\right)_t
:=
2^{a_t+1}y_{t+1}-3y_t.
```

For the physical word $w$ reconstructed from $L$, the physical branch transfer is

```math
\left(
\mathsf A_w^{\mathrm{ph}}v
\right)_j
:=
2v_{j+1}-3^{w_j}v_j.
```

Their determinants have absolute value $D$, so both become invertible over $\mathbb Q$. The mechanical Green operator is

```math
\mathsf G_a^{\mathrm{br}}
:=
\left(
\mathsf A_a^{\mathrm{br}}\otimes\mathbb Q
\right)^{-1}.
```

For the all-row sheet statements, put

```math
d=\gcd(n,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
\qquad
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0}.
```

Choose $c,k\in\mathbb Z$ with $cu_0+kz_0=1$, and use the twisted sheet Knight ring, transfer factor, and temporal-to-sheet transform

```math
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]
\big/
(S^d-1,\;Y^{u_0}-2S^k),
```

```math
f_d
:=
2S^cY^{z_0}-3,
\qquad
\Psi_d:\mathbb Z^u\overset{\sim}{\longrightarrow}\mathscr K_d.
```

The transform is the unimodular intertwiner established in IA-R1:

```math
f_d\Psi_d(v)
=
\Psi_d
\left(
\mathsf A_a^{\mathrm{br}}v
\right).
```

The sheet boundary maps are

```math
\partial_0^{\mathrm{sh}}\xi
:=
\bigl((Y-1)\xi,(S-1)\xi\bigr),
```

```math
\partial_1^{\mathrm{sh}}(Q_Y,Q_S)
:=
(S-1)Q_Y-(Y-1)Q_S.
```

### IA-R2.0 — Master Legal Transfer, Boundary, And Green Theorem

**Status: Proved.**

#### Gauge And Green Response

For a physical source $b\in\mathbb Z^n$, define its exact gap elimination by

```math
\left(
\operatorname{Elim}_{\mathbf g}b
\right)_t
:=
\sum_{\ell=0}^{g_t}
2^\ell b_{j_t+\ell}.
```

Eliminating the zero-phase variables from

```math
\mathsf A_w^{\mathrm{ph}}v=b
```

gives

```math
\boxed{
\mathsf A_{\mathbf g}^{\mathrm{odd}}x
=
\operatorname{Elim}_{\mathbf g}b,
\qquad
x_t=v_{j_t}.
}
```

The elimination is integral. With $\sim_{\mathbb Z}$ denoting equivalence under unimodular changes of basis on source and target, one has, up to signs on the identity block,

```math
\boxed{
\mathsf A_w^{\mathrm{ph}}
\sim_{\mathbb Z}
I_z\oplus
\mathsf A_{\mathbf g}^{\mathrm{odd}}.
}
```

The bridge gauge is exact:

```math
\boxed{
\mathsf A_{\mathbf g}^{\mathrm{odd}}
\operatorname{diag}(2^L)
=
\operatorname{diag}(2^L)
\mathsf A_a^{\mathrm{br}}.
}
\tag{IA-R2.1}
```

Define the weighted bridge lattice

```math
\operatorname{Lat}(L)
:=
\operatorname{diag}(2^{-L})\mathbb Z^u.
```

The mechanical transfer preserves both $\mathbb Z^u$ and $\operatorname{Lat}(L)$, and the gauge induces

```math
\boxed{
\operatorname{coker}
\left(
\mathsf A_a^{\mathrm{br}}:
\operatorname{Lat}(L)
\to
\operatorname{Lat}(L)
\right)
\cong
\operatorname{coker}
\mathsf A_{\mathbf g}^{\mathrm{odd}}
\cong
\operatorname{coker}
\mathsf A_w^{\mathrm{ph}}.
}
```

Under this isomorphism the physical obstruction class is represented by

```math
\boxed{
[2^{-L}]
\in
\operatorname{Lat}(L)
/
\mathsf A_a^{\mathrm{br}}
\operatorname{Lat}(L).
}
```

The inclusion $\mathbb Z^u\subseteq\operatorname{Lat}(L)$ also induces an abstract isomorphism

```math
\boxed{
\operatorname{coker}
\left(
\mathsf A_a^{\mathrm{br}}:\mathbb Z^u\to\mathbb Z^u
\right)
\overset{\sim}{\longrightarrow}
\operatorname{coker}
\left(
\mathsf A_a^{\mathrm{br}}:
\operatorname{Lat}(L)
\to
\operatorname{Lat}(L)
\right).
}
```

This last isomorphism need not preserve simple representatives.

If $x$ is the rational odd-phase profile, so that $\mathsf A_{\mathbf g}^{\mathrm{odd}}x=\mathbf1$, and

```math
y
:=
\operatorname{diag}(2^{-L})x,
```

then

```math
\boxed{
\mathsf A_a^{\mathrm{br}}y
=
2^{-L}.
}
```

Put

```math
\alpha
:=
\mathsf G_a^{\mathrm{br}}\mathbf1.
```

The difference between the mechanical profile and the gauged bridge profile satisfies

```math
\boxed{
\mathsf A_a^{\mathrm{br}}(\alpha-y)
=
\mathbf1-2^{-L},
\qquad
\alpha-y
=
\sum_{h\ge1}
2^{-h}
\mathsf G_a^{\mathrm{br}}
\mathbf1_{\{L\ge h\}}.
}
\tag{IA-R2.2}
```

Each bridge superlevel set is a disjoint union of ordinary intervals, so its Green response is the exact sum of its interval responses.

Define the mechanical source character by

```math
\operatorname{Char}_a(b)
:=
\sum_{t=0}^{u-1}\omega_tb_t.
```

Iteration around the mechanical circuit gives $Dy_0=\operatorname{Char}_a(b)$ whenever $\mathsf A_a^{\mathrm{br}}y=b$. In particular,

```math
\boxed{
\operatorname{Char}_a(2^{-L})
=
\rho(L),
}
```

```math
\boxed{
\operatorname{Char}_a(\mathbf1)
=
\rho_{\mathrm{mech}}(n,u),
}
```

and

```math
\boxed{
\operatorname{Char}_a(\mathbf1-2^{-L})
=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L).
}
```

Thus the nonnegative Green comparison source is the affine difference between the mechanical and candidate representatives, not a second obstruction class.

#### Coprime Laurent Realization

Assume in this subsection that $d=1$. Put

```math
r_t
:=
[tz]_u,
```

and let $L_r^{\mathrm K}:=L_{\pi(r)}$, where $\pi$ is the inverse of $t\mapsto r_t$. The bridge reconstruction identity is

```math
\boxed{
nt-uj_t
=
r_t+uL_t.
}
\tag{IA-R2.3}
```

Define the family-local Laurent section

```math
\operatorname{Laur}(L;Y)
:=
\sum_{t=0}^{u-1}
Y^{-(r_t+uL_t)}
=
\sum_{r=0}^{u-1}
Y^{-(r+uL_r^{\mathrm K})}.
```

For the global Knight unit $\gamma\in(\mathbb Z/D\mathbb Z)^\times$, characterized by $\gamma^u=2$ and $\gamma^n=3$, one has

```math
\boxed{
\rho(L)
\equiv
3^{u-1}
\operatorname{Laur}(L;\gamma)
\pmod D.
}
\tag{IA-R2.4}
```

If $[\ell_\nu,m_\nu]$ are the maximal linear constant-height runs of $L^{\mathrm K}$, with common heights $h_\nu$, then

```math
\boxed{
(1-Y^{-1})
\operatorname{Laur}(L;Y)
=
\sum_\nu
\left(
Y^{-\ell_\nu-uh_\nu}
-
Y^{-(m_\nu+1)-uh_\nu}
\right).
}
\tag{IA-R2.5}
```

The closing endpoint is included before equal Laurent exponents are collected.

#### All-Row Split Boundary And Coprime Bridge Boundary

Return to arbitrary $d$. For any $\xi\in\mathscr K_d$, write

```math
(Q_Y,Q_S)
:=
\partial_0^{\mathrm{sh}}\xi.
```

With

```math
J_Y
:=
1+Y+\cdots+Y^{u_0-1},
\qquad
J_S
:=
\frac{S^k-1}{S-1},
```

where the latter is interpreted as a Laurent polynomial for every integer $k$, the ring relation gives

```math
J_Y(Y-1)-2J_S(S-1)=1.
```

Consequently

```math
\boxed{
\xi
=
J_YQ_Y-2J_SQ_S.
}
\tag{IA-R2.6}
```

The sheet boundary complex is split exact:

```math
\boxed{
0
\longrightarrow
\mathscr K_d
\xrightarrow{\partial_0^{\mathrm{sh}}}
\mathscr K_d^2
\xrightarrow{\partial_1^{\mathrm{sh}}}
\mathscr K_d
\longrightarrow
0.
}
\tag{IA-R2.7}
```

Equivalently, $(Q_Y',Q_S')$ is a sheet boundary pair exactly when

```math
(S-1)Q_Y'
=
(Y-1)Q_S'.
```

For the coprime bridge specialization, assume again that $d=1$. For a bridge $L$, put

```math
M
:=
\operatorname{ht}(L),
\qquad
v_r(L)
:=
2^{M-L_r^{\mathrm K}},
```

```math
\mathbf v(L)
:=
\bigl(v_0(L),\ldots,v_{u-1}(L)\bigr),
\qquad
\mathcal V_L(X)
:=
\sum_{r=0}^{u-1}
v_r(L)X^{u-1-r}.
```

The twisted Knight boundary and canonical bridge boundary are

```math
\partial^{\mathrm K}v
:=
(2v_0-v_{u-1})
+
\sum_{r=1}^{u-1}
(v_r-v_{r-1})X^{u-r},
```

```math
Q_L^{\mathrm K}
:=
\partial^{\mathrm K}\mathbf v(L).
```

They satisfy the exact polynomial identity

```math
\boxed{
Q_L^{\mathrm K}(X)
=
(X-1)\mathcal V_L(X)
-
v_0(L)(X^u-2).
}
\tag{IA-R2.8}
```

Thus, in $\mathbb Z[X]/(X^u-2)$, the canonical boundary is precisely the $(X-1)$ boundary of the dense bridge profile.

#### Noncoprime Sheet Derivative

Assume that endpoint-zero legal reduced bridges

```math
L^{[0]},\ldots,L^{[d-1]}
```

on $(n_0,u_0)$ are concatenated in sheet order. Put

```math
M
:=
\max_{s,t}L_t^{[s]},
\qquad
v_{s,t}
:=
2^{M-L_t^{[s]}},
```

and let the sheet component of

```math
\partial_0^{\mathrm{sh}}
\Psi_d
\left(
(v_{s,t})_{s,t}
\right)
```

have temporal coefficients $q_{s,t}$. Then

```math
\boxed{
q_{s,t}
=
v_{s+1,t}-v_{s,t},
}
```

with sheet indices cyclic modulo $d$. For the reduced mechanical weights

```math
\omega_t^{(0)}
:=
2^{t+\lfloor tz_0/u_0\rfloor}
3^{u_0-1-t},
```

one has

```math
\boxed{
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}q_{s,t}
=
-2^M
\left(
\Delta_{\mathrm{mech}}^{\mathrm{root}}
(L^{[s+1]};n_0,u_0)
-
\Delta_{\mathrm{mech}}^{\mathrm{root}}
(L^{[s]};n_0,u_0)
\right).
}
\tag{IA-R2.9}
```

Thus the weighted sheet boundary is exactly the cyclic derivative of the reduced rooted-loss vector.

#### Exact Legal Language And Coarea

A displayed endpoint-zero height array is a maximum-rooted legal bridge exactly when

```math
\boxed{
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t.
}
\tag{IA-R2.10}
```

The corresponding zero-gap word is recovered by

```math
\boxed{
g_t
=
a_t+L_t-L_{t+1}.
}
\tag{IA-R2.10a}
```

The rooted mechanical loss has the exact layer-cake expansion

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=
\sum_{h\ge1}
2^{-h}
\sum_{t:L_t\ge h}
\omega_t.
}
\tag{IA-R2.11}
```

Every superlevel set is a disjoint union of ordinary intervals. A unit interval changes the mechanical gap word only at its two endpoints, so (IA-R2.11) is an exact additive syndrome of legal laminar interval tokens.

#### Proof

Every zero-phase equation has a unit coefficient on the eliminated variable. Successive unimodular elimination across the $g_t$ zero steps following odd phase $t$ gives the displayed eliminated source and the block decomposition of $\mathsf A_w^{\mathrm{ph}}$.

Substitute $g_t=a_t+L_t-L_{t+1}$ into the two odd-phase transfer operators. The powers of two agree coordinatewise after conjugation by $\operatorname{diag}(2^L)$, proving (IA-R2.1). If $y\in\operatorname{Lat}(L)$, then $\operatorname{diag}(2^L)y\in\mathbb Z^u$, so the gauge shows that $\mathsf A_a^{\mathrm{br}}$ preserves the weighted lattice and gives the first two cokernel isomorphisms. The quotient $\operatorname{Lat}(L)/\mathbb Z^u$ is a finite $2$-group, while both mechanical cokernels have odd order $D$. The kernel and cokernel induced by lattice inclusion are therefore simultaneously $2$-primary and of odd order, hence vanish. This proves the standard-to-weighted lattice isomorphism.

Applying the gauge identity to the bridge profile gives $\mathsf A_a^{\mathrm{br}}y=2^{-L}$. Subtraction from $\mathsf A_a^{\mathrm{br}}\alpha=\mathbf1$, followed by the finite expansion $1-2^{-L_t}=\sum_{h=1}^{L_t}2^{-h}$, proves (IA-R2.2). Iteration of $\mathsf A_a^{\mathrm{br}}y=b$ around the cycle gives $Dy_0=\sum_t\omega_tb_t$. Substitution of $2^{-L}$, $\mathbf1$, and their difference gives the three source-character identities.

Bridge reconstruction gives $j_t=t+\lfloor tz/u\rfloor-L_t$. Since $n=u+z$, direct rearrangement gives $nt-uj_t=[tz]_u+uL_t$, proving (IA-R2.3). Evaluation at $\gamma$, using $\gamma^u=2$ and $\gamma^n=3$, gives (IA-R2.4). Multiplying each constant-height Knight run by $1-Y^{-1}$ telescopes to its two endpoints, proving (IA-R2.5).

The relation $Y^{u_0}=2S^k$ gives $J_Y(Y-1)-2J_S(S-1)=1$. This reconstructs $\xi$ from its two boundaries and splits the two-term complex, proving (IA-R2.6)--(IA-R2.7). Direct expansion of $(X-1)\mathcal V_L(X)$ gives (IA-R2.8).

Multiplication by $S-1$ is the cyclic sheet difference under $\Psi_d$, so its temporal coefficient is $v_{s+1,t}-v_{s,t}$. Since

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}
(L^{[s]};n_0,u_0)
=
\sum_t\omega_t^{(0)}
-
2^{-M}\sum_t\omega_t^{(0)}v_{s,t},
```

subtracting adjacent sheet identities proves (IA-R2.9).

Finally, first differences of $j_t=t+\lfloor tz/u\rfloor-L_t$ show that nonnegative zero gaps are equivalent to the step inequality in (IA-R2.10), while nonnegative $L$ is the maximum-root condition. This proves (IA-R2.10)--(IA-R2.10a). Expanding each $1-2^{-L_t}$ into its dyadic levels and interchanging the finite sums proves (IA-R2.11). $\square$

#### Scope Boundary

The signed sheet boundary reconstructs its source but does not make either component a positive or legal source independently. Likewise, Green superposition is linear only after the bridge gauge; inverse gauging, cyclic minimization, and integer admissibility remain nonlinear constraints.

### IA-R2.12 — Universal First-Defect Valuation

**Status: Proved for every nonzero legal maximum-rooted bridge.**

Let

```math
t_*
:=
\min\{t\in\{0,\ldots,u-1\}:L_t>0\}.
```

```math
\boxed{
v_2
\left(
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
\right)
=
j_{t_*}
=
t_*+
\left\lfloor\frac{t_*z}{u}\right\rfloor
-
L_{t_*}.
}
```

In the binary-increment strip $0<z\le u$, legality further forces

```math
L_{t_*}=1,
\qquad
a_{t_*-1}=1,
```

and hence

```math
\boxed{
v_2
\left(
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
\right)
=
\left\lfloor\frac{t_*n}{u}\right\rfloor-1.
}
```

#### Proof

Rewrite the loss as

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=
\sum_{t:L_t>0}
(2^{L_t}-1)
2^{j_t}
3^{u-1-t}.
```

Each factor $2^{L_t}-1$ is odd. The positions satisfy $j_{t+1}-j_t=g_t+1\ge1$, so the $t=t_*$ summand is the unique summand of least dyadic valuation. Cancellation at that valuation is impossible, proving the general identity.

If $0<z\le u$, then every $a_t\in\{0,1\}$. Since $L_{t_*-1}=0$ and $L_{t_*}\le L_{t_*-1}+a_{t_*-1}$, the first positive height is $1$ and the preceding mechanical increment is $1$. Therefore

```math
j_{t_*}
=
t_*+\left\lfloor\frac{t_*z}{u}\right\rfloor-1
=
\left\lfloor\frac{t_*n}{u}\right\rfloor-1.
```

$\square$

This theorem requires no singleton, interval, support, token-rank, cylinder, or admissibility hypothesis.

### IA-R2.13 — Universal Integral-Lift Gap

**Status: Proved.**

Let $w=(w_j)_{j\in\mathbb Z/n\mathbb Z}$ be any rooted row word. Let $R_j$ be its canonical parity-cylinder residue profile, $X_j$ its rational fixed-point profile, and $\kappa_j$ its canonical physical carry representative. Define

```math
\upsilon_j
:=
\frac{X_j-R_j}{2^n}.
```

Then

```math
2\upsilon_{j+1}
=
3^{w_j}\upsilon_j-\kappa_j.
```

The fixed profile is a positive integer cycle at one, hence every, phase exactly when $\upsilon_j\in\mathbb Z_{\ge0}$. If it is not integral, then

```math
\boxed{
\max_j
\operatorname{dist}
\left(
\upsilon_j,\mathbb Z_{\ge0}
\right)
\ge
\frac15.
}
```

Equivalently, for the derived closure-gap value $-2\upsilon_j$,

```math
\boxed{
\max_j
\operatorname{dist}
\left(
-2\upsilon_j,2\mathbb Z_{\le0}
\right)
\ge
\frac25.
}
```

#### Proof

If every distance were below $1/5$, write $\upsilon_j=k_j+\xi_j$ with $k_j\in\mathbb Z_{\ge0}$ nearest and $|\xi_j|<1/5$. Then

```math
3^{w_j}k_j-\kappa_j-2k_{j+1}
=
2\xi_{j+1}-3^{w_j}\xi_j
```

is an integer of absolute value below $1$, so it vanishes. Hence $2\xi_{j+1}=3^{w_j}\xi_j$, and one period gives

```math
\xi_0
=
\frac{3^u}{2^n}\xi_0.
```

Since $D>0$, the multiplier is not $1$, so every $\xi_j=0$. This would make the profile integral, a contradiction. $\square$

Because $-1<\upsilon_j$ at every phase and every nonnegative real lies within $1/2$ of $\mathbb Z_{\ge0}$, one also has the exact equivalence

```math
\max_j
\operatorname{dist}
\left(
\upsilon_j,\mathbb Z_{\ge0}
\right)
>
\frac12
\quad\Longleftrightarrow\quad
\exists j:\ R_j-X_j>2^{n-1}.
```

This last equivalence does not prove a universal half-cylinder gap.

### IA-R2.14 — Arbitrary Same-Row Green Response

**Status: Proved.**

Fix two aligned rooted words $w,w^{\mathrm{ref}}\in\{0,1\}^n$ in the same row $(n,u)$, with cyclic rational profiles $X^w$ and $X^{\mathrm{ref}}$. Put

```math
b_j^w
:=
\frac{1+2w_j}{2},
\qquad
b_j^{\mathrm{ref}}
:=
\frac{1+2w_j^{\mathrm{ref}}}{2}.
```

Then

```math
X_{j+1}^w-X_{j+1}^{\mathrm{ref}}
=
b_j^w
\left(
X_j^w-X_j^{\mathrm{ref}}
\right)
+
(w_j-w_j^{\mathrm{ref}})
\left(
X_j^{\mathrm{ref}}+\frac12
\right).
```

For the forward cyclic transport product

```math
\operatorname{Tr}_{r\to s}^{\,w}
:=
\prod_{i\in(r\to s)}b_i^w,
```

the unique cyclic solution is

```math
\boxed{
X_j^w-X_j^{\mathrm{ref}}
=
\frac1{1-3^u/2^n}
\sum_{\ell=0}^{n-1}
\operatorname{Tr}_{\ell+1\to j}^{\,w}
(w_\ell-w_\ell^{\mathrm{ref}})
\left(
X_\ell^{\mathrm{ref}}+\frac12
\right).
}
```

The homogeneous transport is supplied by the candidate word $w$, while the mismatch forcing uses only the reference profile $X^{\mathrm{ref}}$. The identity holds for every aligned pair of same-row words; in particular, $w^{\mathrm{ref}}$ may be a rooted rotation of the row's mechanical necklace.

#### Proof

Subtract the two branch recurrences. Since

```math
b_j^w-b_j^{\mathrm{ref}}
=
w_j-w_j^{\mathrm{ref}},
```

the displayed inhomogeneous recurrence follows. Iterating once around the cycle gives

```math
X_j^w-X_j^{\mathrm{ref}}
=
\frac{3^u}{2^n}
\left(
X_j^w-X_j^{\mathrm{ref}}
\right)
+
\sum_\ell
\operatorname{Tr}_{\ell+1\to j}^{\,w}
(w_\ell-w_\ell^{\mathrm{ref}})
\left(
X_\ell^{\mathrm{ref}}+\frac12
\right).
```

Now $3^u/2^n\ne1$, so division by $1-3^u/2^n$ proves the result. $\square$

### IA-R2.15 — Carry-Completed Representative Transfer

**Status: Proved.**

Let $L$ be a legal bridge, put $M=\operatorname{ht}(L)$, and let $R_t$ and $X_t$ be respectively the parity-cylinder residue and rational profile at temporal odd phase $t$. Let

```math
\widehat\kappa_t
:=
\kappa_{j_t}
+
\sum_{\ell=1}^{g_t}
2^\ell\kappa_{j_t+\ell}
```

be the exact gap-compressed carry. Then

```math
\boxed{
f_d
\Psi_d
\left(
(2^{M-L_t}R_t)_t
\right)
=
\Psi_d
\left(
(2^{M-L_t})_t
\right)
+
2^n
\Psi_d
\left(
(2^{M-L_t}\widehat\kappa_t)_t
\right),
}
```

```math
\boxed{
f_d
\Psi_d
\left(
(2^{M-L_t}X_t)_t
\right)
=
\Psi_d
\left(
(2^{M-L_t})_t
\right).
}
```

Applying the split sheet boundary gives

```math
\boxed{
f_d
\partial_0^{\mathrm{sh}}
\Psi_d
\left(
(2^{M-L_t}R_t)_t
\right)
=
\partial_0^{\mathrm{sh}}
\Psi_d
\left(
(2^{M-L_t})_t
\right)
+
2^n
\partial_0^{\mathrm{sh}}
\Psi_d
\left(
(2^{M-L_t}\widehat\kappa_t)_t
\right).
}
```

When $d=1$, $S=1$ and the sheet component vanishes. The remaining $Y$-boundary is the coprime carry-completed canonical-boundary square.

#### Proof

IA-R2.10a and the exact compressed-carry recurrence give

```math
2^{a_t+1}2^{M-L_{t+1}}R_{t+1}
-
3\cdot2^{M-L_t}R_t
=
2^{M-L_t}
\left(
1+2^n\widehat\kappa_t
\right).
```

The rational profile obeys the same equation without the carry term. Apply $\Psi_d$ and the IA-R1 intertwining identity to obtain the first two equations. Multiplication by $f_d$ commutes with both components of $\partial_0^{\mathrm{sh}}$, proving the boundary equation. At $d=1$, $\Psi_1((2^{M-L_t})_t)$ is the dense bridge profile in Knight order, and multiplication by $Y-1$ is its canonical boundary. $\square$

The theorem preserves the representative sign, support, locality, and weighted-carry data before scalar evaluation. It does not transfer positivity through either signed sheet-boundary component separately.

### IA-R2.16 — All-Root Reciprocal-Cut Band

**Status: Proved for hypothetical positive integer cycles in positive-$D$ rows.**

Let $w$ be the primitive parity word of a hypothetical positive integer cycle with positive integral phase coordinates $(X_j)_j$. This result imports the established mechanical minimax bound and its explicit estimate

```math
\min_jX_j
\le
m_{\mathrm{mech}}(n,u)
<
0.211n^{14.3}.
```

Then

```math
\boxed{
X_j
\le
\overline X_{\mathrm{orb}}(n,u)
:=
\left(
\frac32
\right)^u
\left(
m_{\mathrm{mech}}(n,u)+1
\right)
-1
}
```

at every phase.

For a binary block $W$ of length $N$, let

```math
\operatorname{Cyl}(W)
:=
\bigl(
\operatorname{ent}(W),
\operatorname{end}(W)
\bigr)
```

be its least binary-cylinder entrance and corresponding endpoint. Let $1\le B<n$, let $U_j$ be the length-$B$ block rooted at phase $j$, and let $V_j$ be its length-$(n-B)$ complement. If

```math
\overline X_{\mathrm{orb}}(n,u)<2^B,
\qquad
\overline X_{\mathrm{orb}}(n,u)<2^{n-B},
```

then

```math
\boxed{
\operatorname{Cyl}(U_j)
=
(X_j,X_{j+B}),
\qquad
\operatorname{Cyl}(V_j)
=
(X_{j+B},X_j)
}
```

for every $j\pmod n$.

Put

```math
\vartheta_{\mathrm{rec}}
:=
1-\frac1{\lambda_3}
\approx
0.369070246.
```

For every fixed cut margin

```math
0<\delta_{\mathrm{cut}}
<
\frac{1-2\vartheta_{\mathrm{rec}}}{2},
```

all sufficiently large $n$ satisfy the two cylinder bounds for every integer $B$ in

```math
\left(
\vartheta_{\mathrm{rec}}+\delta_{\mathrm{cut}}
\right)n
\le
B
\le
\left(
1-\vartheta_{\mathrm{rec}}-\delta_{\mathrm{cut}}
\right)n.
```

The asymptotic normalized width approaches

```math
1-2\vartheta_{\mathrm{rec}}
\approx
0.261859507
```

as $\delta_{\mathrm{cut}}\downarrow0$.

#### Proof

For $x\ge0$,

```math
T_1(x)+1
=
\frac32(x+1),
\qquad
T_0(x)+1
\le
x+1.
```

Starting at a phase attaining the cycle minimum and moving to any other phase crosses at most all $u$ odd steps. The defining minimax property of the mechanical floor gives

```math
X_j+1
\le
\left(
\frac32
\right)^u
\left(
\min_\ell X_\ell+1
\right)
\le
\left(
\frac32
\right)^u
\left(
m_{\mathrm{mech}}(n,u)+1
\right).
```

This proves the orbit ceiling. Under the two cut bounds, $X_j<2^B$ and $X_{j+B}<2^{n-B}$. Each is an integral entrance with the prescribed parity block, so uniqueness of the least binary-cylinder representative gives the two cylinder pairs.

Finally, $D>0$ gives $u<n/\lambda_3$, while the imported mechanical-floor estimate is polynomial in $n$. Hence

```math
\log_2
\left(
\overline X_{\mathrm{orb}}(n,u)+1
\right)
<
\vartheta_{\mathrm{rec}}n
+
O(\log n).
```

The fixed margin makes both cut lengths exceed this bound for all sufficiently large $n$. $\square$

### IA-R2.17 — Sliding Positive Closure Measure

**Status: Proved for hypothetical positive integer cycles.**

For each physical phase, define the nonnegative local closure mass

```math
\operatorname{cl}_j(w)
:=
\begin{cases}
\displaystyle
\log_2
\left(
1+\frac1{3X_j}
\right),
&
w_j=1,
\\[6pt]
0,
&
w_j=0.
\end{cases}
```

For a cyclic window of length $B$, put

```math
k_j(B)
:=
\sum_{\ell=0}^{B-1}w_{j+\ell},
```

```math
\operatorname{Cl}_j(B)
:=
\log_2
\left(
\frac{2^BX_{j+B}}
{3^{k_j(B)}X_j}
\right).
```

Then

```math
\boxed{
\operatorname{Cl}_j(B)
=
\sum_{\ell=0}^{B-1}
\operatorname{cl}_{j+\ell}(w).
}
```

Consequently,

```math
\boxed{
\operatorname{Cl}_j(B)
+
\operatorname{Cl}_{j+B}(n-B)
=
\varepsilon_{n,u},
}
```

```math
\boxed{
\sum_{j=0}^{n-1}
\operatorname{Cl}_j(B)
=
B\varepsilon_{n,u},
}
```

and

```math
\boxed{
\operatorname{Cl}_{j+1}(B)
-
\operatorname{Cl}_j(B)
=
\operatorname{cl}_{j+B}(w)
-
\operatorname{cl}_j(w).
}
```

If the cut $(j,B)$ satisfies the two cylinder bounds in IA-R2.16, then

```math
\boxed{
\operatorname{Cl}_j(B)
=
\log_2
\left(
1+
\frac{\rho(U_j)}
{3^{k_j(B)}X_j}
\right).
}
```

#### Proof

At one phase,

```math
\frac{2X_{j+1}}
{3^{w_j}X_j}
=
\begin{cases}
1,
&
w_j=0,
\\[4pt]
\displaystyle
1+\frac1{3X_j},
&
w_j=1.
\end{cases}
```

Multiplication over the window proves the first identity. Multiplication over the full cycle gives total logarithmic mass

```math
n-u\log_2 3
=
\varepsilon_{n,u},
```

which proves the complementary-window identity. Each phase mass occurs in exactly $B$ cyclic windows, proving the total-window identity; subtracting adjacent window sums proves the difference law.

Under the reciprocal-cut hypotheses, $U_j$ maps $X_j$ to $X_{j+B}$ and

```math
2^BX_{j+B}
=
3^{k_j(B)}X_j+\rho(U_j).
```

Substitution proves the final formula. $\square$

### IA-R2.18 — Unique Coprime Maximum Root

**Status: Proved.**

Assume $\gcd(u,z)=1$. Let $\mathbf g=(g_t)_{t\in\mathbb Z/u\mathbb Z}$ be a cyclic nonnegative zero-gap word of total weight $z$. Exactly one odd-step rotation satisfies

```math
\sum_{\ell=0}^{t-1}g_\ell
\le
\left\lfloor\frac{tz}{u}\right\rfloor
\qquad
(0\le t\le u).
```

Consequently, cyclic zero-gap words of weight $z$ are in bijection with legal bridges after the unique maximum-walk odd rooting.

#### Proof

For the displayed provisional root define the accumulated-zero and centered-balance operators

```math
\operatorname{pref}_{\mathbf g}(t)
:=
\sum_{\ell=0}^{t-1}g_\ell,
\qquad
\operatorname{bal}_{\mathbf g}(t)
:=
u\operatorname{pref}_{\mathbf g}(t)-tz.
```

If $\operatorname{bal}_{\mathbf g}(k)=\operatorname{bal}_{\mathbf g}(\ell)$ for $0\le k<\ell<u$, then

```math
u\left(
\operatorname{pref}_{\mathbf g}(\ell)
-
\operatorname{pref}_{\mathbf g}(k)
\right)
=
(\ell-k)z.
```

Coprimality forces $u\mid\ell-k$, a contradiction. Thus the $u$ centered-balance values are pairwise distinct and have a unique maximum, say at $\ell_*$. Rotate the word to $\ell_*$ and extend the accumulated-zero operator periodically. For $1\le t<u$,

```math
u\operatorname{pref}_{\operatorname{rot}_{\ell_*}\mathbf g}(t)-tz
=
\operatorname{bal}_{\mathbf g}(\ell_*+t)
-
\operatorname{bal}_{\mathbf g}(\ell_*)
<
0.
```

Because $tz/u$ is nonintegral for every proper prefix, this is equivalent to the displayed floor inequality. Conversely, any root satisfying that inequality is a strict maximum of the centered-balance values and hence is $\ell_*$. The exact legal-language correspondence in IA-R2.10--IA-R2.10a supplies the unique bridge and its inverse zero-gap word. $\square$

### IA-R2.19 — Injectivity Of Canonical Rooted Mechanical Loss

**Status: Proved.**

At fixed $(n,u)$, the map from canonically rooted words to

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
```

is injective.

#### Proof

The mechanical translation numerator

```math
\rho_{\mathrm{mech}}(n,u)
:=
\sum_{t=0}^{u-1}\omega_t
```

depends only on the row, and IA-R2.0 gives

```math
\rho(L)
=
\rho_{\mathrm{mech}}(n,u)
-
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L).
```

Thus the rooted loss determines the rational starting coordinate $X_0=\rho(L)/D$. The rational Collatz map has a deterministic parity itinerary, so $X_0$ determines the entire rooted parity word and hence its rooted zero-gap word. Canonicalization then determines the necklace. Therefore two distinct canonical rooted words in the same row cannot have equal rooted mechanical loss. $\square$

The loss spectrum is therefore a lossless coordinate on canonical rooted words, not a quotient obtained by identifying equal loss values.

### IA-R2.20 — Exact Arithmetic-Band Selection And Mechanical Prefix Pinning

**Status: Proved in the IA strip $0<z\le u$ under the integer-admissibility criterion.**

Let $L$ be a nonzero admissible legal bridge. Define

```math
\operatorname{base}_{\mathrm{band}}(n,u)
:=
\left[
\rho_{\mathrm{mech}}(n,u)-D
\right]_{2D}
=
2\operatorname{half}_{\mathrm{band}}(n,u),
\qquad
0
\le
\operatorname{half}_{\mathrm{band}}(n,u)
<
D.
```

Every admissible rooted mechanical loss has the form

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=
\operatorname{base}_{\mathrm{band}}(n,u)+2qD
=
2\left(
\operatorname{half}_{\mathrm{band}}(n,u)+qD
\right),
\qquad
q\in\mathbb Z_{\ge0}.
```

Let

```math
t_*
:=
\min\{t:L_t>0\},
\qquad
e_*
:=
\left\lfloor\frac{t_*n}{u}\right\rfloor-1.
```

If $e_*\ge1$, define the least residue

```math
\eta_*^{\mathrm{band}}
:=
\left[
-\operatorname{half}_{\mathrm{band}}(n,u)D^{-1}
\right]_{2^{e_*}}.
```

Then exact admissibility and IA-R2.12 require

```math
\boxed{
q
\equiv
\eta_*^{\mathrm{band}}+2^{e_*-1}
\pmod{2^{e_*}}.
}
```

The added $2^{e_*-1}$ selects valuation exactly $e_*-1$ for $\operatorname{half}_{\mathrm{band}}(n,u)+qD$ rather than divisibility by $2^{e_*}$.

The case $t_*=1$ gives $e_*=0$, so the rooted loss would be odd, whereas admissibility requires it to be even. Hence

```math
\boxed{
t_*=1
\Longrightarrow
\text{inadmissible}.
}
```

The same theorem has an exact cylinder form. IA-R2.12 gives

```math
\rho(L)
\equiv
\rho_{\mathrm{mech}}(n,u)
\pmod{2^{e_*}}.
```

For an integer candidate $X_0=\rho(L)/D$, oddness of $D$ yields

```math
\boxed{
X_0
\equiv
D^{-1}\rho_{\mathrm{mech}}(n,u)
\pmod{2^{e_*}}.
}
```

Thus retention of the first $e_*$ mechanical bits places the candidate in the same dyadic prefix cylinder as the mechanical word.

#### Proof

The exact integer-admissibility congruence gives

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
\equiv
\rho_{\mathrm{mech}}(n,u)-D
\pmod{2D},
```

which yields the displayed arithmetic band. By IA-R2.12,

```math
v_2
\left(
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
\right)
=
e_*.
```

After removing the factor $2$, this becomes

```math
v_2
\left(
\operatorname{half}_{\mathrm{band}}(n,u)+qD
\right)
=
e_*-1.
```

Since $D$ is odd, $q=\eta_*^{\mathrm{band}}$ is the unique class modulo $2^{e_*}$ for which $\operatorname{half}_{\mathrm{band}}(n,u)+qD$ is divisible by $2^{e_*}$. The other lift of its class modulo $2^{e_*-1}$ is $\eta_*^{\mathrm{band}}+2^{e_*-1}$, and that lift has valuation exactly $e_*-1$. The $t_*=1$ conclusion and the prefix congruence follow as stated. $\square$

### IA-R2.21 — Local Gap-Carry Recurrence And Alphabet

**Status: Proved.**

For every temporal odd phase $t$, define the gap-compressed carry

```math
\widehat\kappa_t
:=
\kappa_{j_t}
+
\sum_{\ell=1}^{g_t}
2^\ell\kappa_{j_t+\ell}.
```

Then

```math
\boxed{
2^{g_t+1}R_{j_{t+1}}
=
3R_{j_t}+1+2^n\widehat\kappa_t.
}
```

Moreover,

```math
-2
\le
\widehat\kappa_t
\le
2^{g_t+1}-1.
```

If $\widehat\kappa_t<0$, then

```math
\widehat\kappa_t\in\{-2,-1\},
```

and every zero-step carry in that gap vanishes.

#### Proof

Iterate the physical cylinder recurrence

```math
2R_{j+1}
=
3^{w_j}R_j+w_j+2^n\kappa_j
```

across the odd step at $j_t$ and its following $g_t$ zero steps. This gives the displayed compressed recurrence. The physical carry alphabets

```math
\kappa_j\in
\begin{cases}
\{0,1\},&w_j=0,\\
\{-2,-1,0,1\},&w_j=1
\end{cases}
```

give the stated range. Any positive zero-step carry contributes at least $2$ to $\widehat\kappa_t$, so a negative compressed carry can only be the odd-step carry $-2$ or $-1$, with every following zero-step carry equal to zero. $\square$

### IA-R2.22 — Exact Minimum-Root Locking Threshold

**Status: Proved for a hypothetical positive integer cycle with $u\ge2$.**

Let $x_{\min}$ be the least cycle coordinate and put

```math
\mu_{n,u}
:=
\min_{1\le t<u}
\frac{
\lfloor tn/u\rfloor+1-t\lambda_3
}{t}.
```

If

```math
\boxed{
x_{\min}
>
X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)
:=
\frac1{3(2^{\mu_{n,u}}-1)},
}
```

then the minimum-coordinate root is the canonical minimum-numerator maximum-walk root.

The exact row separation satisfies

```math
\mu_{n,u}
\ge
\frac{\varepsilon_{n,u}}u
+
\frac{d}{u(u-1)}.
```

Consequently, the simpler condition

```math
\boxed{
x_{\min}
>
\frac1{
3\left(
2^{\varepsilon_{n,u}/u+d/[u(u-1)]}-1
\right)
}
}
```

also locks the minimum root. Dropping the positive term $\varepsilon_{n,u}/u$ gives the weaker sufficient threshold

```math
x_{\min}
>
\frac1{
3\left(
2^{d/[u(u-1)]}-1
\right)
}.
```

#### Proof

Root the hypothetical cycle at $x_{\min}$. It begins with an odd step. Before temporal odd step $t$, exact orbit multiplication and the inequalities $X_j\ge x_{\min}$ give

```math
j_t-t\lambda_3
\le
t\log_2
\left(
1+\frac1{3x_{\min}}
\right).
```

If the maximum-walk inequality fails, then $j_t\ge\lfloor tn/u\rfloor+1$. The definition of $\mu_{n,u}$ contradicts the preceding upper bound under the exact threshold. The reduced denominator of $n/u$ is $u/d$, so

```math
\left\lfloor\frac{tn}{u}\right\rfloor
+1-\frac{tn}{u}
\ge
\frac du.
```

Adding

```math
\frac{tn}{u}-t\lambda_3
=
\frac{t\varepsilon_{n,u}}u
```

and dividing by $t\le u-1$ proves the simpler lower bound for $\mu_{n,u}$. The minimum root has globally least translation numerator $DX_j$, so once it is a maximum-walk root it is the canonical minimum-numerator maximum-walk root. $\square$

With the canonical mechanical floor

```math
m_{\mathrm{mech}}(n,u)
:=
\min_jX_j(w_{\mathrm{mech}}),
```

define the theorem-local locking ratio

```math
\theta_{\mathrm{lock}}(n,u)
:=
\frac{
X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)
}{
m_{\mathrm{mech}}(n,u)
}.
```

Then

```math
\frac{x_{\min}}{m_{\mathrm{mech}}(n,u)}
>
\theta_{\mathrm{lock}}(n,u)
```

forces the minimum-coordinate root into the canonical maximum-walk channel.

### IA-R2.23 — First Lift-Overflow Rigidity

**Status: Proved on the positive integral branch.**

If

```math
\upsilon_j=0,
\qquad
\upsilon_{j+1}>0,
```

then

```math
\boxed{
w_j=1,
\qquad
\kappa_j=-2,
\qquad
\upsilon_{j+1}=1,
\qquad
R_j=X_j
\ge
\frac{2^{n+1}-1}{3}.
}
```

#### Proof

In the exact lift recurrence

```math
2\upsilon_{j+1}
=
3^{w_j}\upsilon_j-\kappa_j,
```

a zero step cannot take an integral nonnegative lift from zero to a positive value. The odd-step carry alphabet leaves only $\kappa_j=-2$, which gives $\upsilon_{j+1}=1$. Substitution into the cylinder recurrence, together with $R_{j+1}\ge0$, gives the threshold for $R_j=X_j$. $\square$

More generally, the integral lift-cylinder skew product is exactly quantized. On a zero step,

```math
\boxed{
\kappa_j
=
[\upsilon_j]_2,
\qquad
\upsilon_{j+1}
=
\left\lfloor\frac{\upsilon_j}{2}\right\rfloor.
}
```

On an odd step,

```math
\kappa_j
=
\begin{cases}
0,
&
\upsilon_j\equiv0\pmod2,
\quad
R_j<(2^{n+1}-1)/3,
\\
-2,
&
\upsilon_j\equiv0\pmod2,
\quad
R_j\ge(2^{n+1}-1)/3,
\\
1,
&
\upsilon_j\equiv1\pmod2,
\quad
R_j<(2^n-1)/3,
\\
-1,
&
\upsilon_j\equiv1\pmod2,
\quad
R_j\ge(2^n-1)/3.
\end{cases}
```

These formulas follow from the lift recurrence, the parity of $\upsilon_j$, the physical carry alphabet, and the requirement $0\le R_{j+1}<2^n$.

### IA-R2.24 — Positive-Defect Cyclic Green Response

**Status: Proved.**

Compare an aligned baseline profile $X^0$ in row $(n,u)$ with an aligned positive-defect profile $X^\Delta$ in row

```math
(n,u_\Delta),
\qquad
u_\Delta=u-\Delta.
```

Let $w^0,w^\Delta\in\{0,1\}^n$ be their respective branch words and define

```math
\zeta_j
:=
X_j^\Delta-X_j^0,
\qquad
b_j^\Delta
:=
\frac{1+2w_j^\Delta}{2}.
```

Then

```math
\zeta_{j+1}
=
b_j^\Delta\zeta_j
+
\varphi_j^\Delta,
```

where

```math
\varphi_j^\Delta
:=
\left(
w_j^\Delta-w_j^0
\right)
\left(
X_j^0+\frac12
\right).
```

The forcing is supported exactly on the word-flip set

```math
\operatorname{Flip}(w^\Delta,w^0)
:=
\{j:w_j^\Delta\ne w_j^0\}.
```

For the forward cyclic transport product

```math
\operatorname{Tr}_{k\to j}^{\,\Delta}
:=
\prod_{\ell\in(k\to j)}b_\ell^\Delta
```

and monodromy

```math
\vartheta_\Delta
:=
\prod_{j=0}^{n-1}b_j^\Delta
=
\frac{3^{u_\Delta}}{2^n}
<
1,
```

the unique cyclic solution is

```math
\boxed{
\zeta_j
=
\frac1{1-\vartheta_\Delta}
\sum_{k=0}^{n-1}
\operatorname{Tr}_{k+1\to j}^{\,\Delta}
\varphi_k^\Delta.
}
```

Writing $\mathsf G_\Delta^{\mathrm{cyc}}$ for this rational source-to-response operator, every pairwise response satisfies

```math
\boxed{
\left(
X_{j_1}^\Delta-X_{j_2}^\Delta
\right)
-
\left(
X_{j_1}^0-X_{j_2}^0
\right)
=
\sum_k
\left(
\mathsf G_\Delta^{\mathrm{cyc}}(j_1,k)
-
\mathsf G_\Delta^{\mathrm{cyc}}(j_2,k)
\right)
\varphi_k^\Delta.
}
```

#### Proof

Subtract

```math
X_{j+1}^\Delta
=
b_j^\Delta X_j^\Delta+\frac{w_j^\Delta}{2}
```

and

```math
X_{j+1}^0
=
b_j^0X_j^0+\frac{w_j^0}{2}.
```

Since $b_j^\Delta-b_j^0=w_j^\Delta-w_j^0$, the inhomogeneous recurrence follows. Iterating it once around the cycle gives

```math
\zeta_j
=
\vartheta_\Delta\zeta_j
+
\sum_k
\operatorname{Tr}_{k+1\to j}^{\,\Delta}
\varphi_k^\Delta.
```

Because $\vartheta_\Delta<1$, cyclic inversion gives the unique solution. Subtracting the response at two phases gives the pairwise formula. $\square$

### IA-R2.25 — Green-Column Partition And Singleton Floor Bounds

**Status: Proved.**

Let

```math
\alpha
:=
\mathsf G_a^{\mathrm{br}}\mathbf1
```

be the positive mechanical profile from IA-R2.0. For every target phase $t$ and source phase $\ell$, define

```math
\pi_t(\ell)
:=
\frac{
\left(
\mathsf G_a^{\mathrm{br}}e_\ell
\right)_t
}{
\alpha_t
}.
```

Then $\pi_t(\ell)>0$ and

```math
\boxed{
\sum_{\ell=0}^{u-1}\pi_t(\ell)=1.
}
```

This algebraic probability partition is defined for every source phase; the phase need not itself support a legal singleton bridge.

If the height-one singleton $L=e_\ell$ is legal, let $X_t(e_\ell)$ be its rational odd-phase profile. Then

```math
\frac{X_t(e_\ell)}{\alpha_t}
=
1-\frac{\pi_t(\ell)}2
\qquad
(t\ne\ell),
```

whereas

```math
\frac{X_\ell(e_\ell)}{\alpha_\ell}
=
2-\pi_\ell(\ell)
>
1.
```

Consequently, with

```math
m(e_\ell)
:=
\min_t X_t(e_\ell),
```

one has

```math
\boxed{
m(e_\ell)
>
\frac{
m_{\mathrm{mech}}(n,u)
}{2}.
}
```

There is also a row-uniform balanced-weight sharpening. Put

```math
\operatorname{Geom}_u(\Lambda)
:=
\sum_{q=0}^{u-1}\Lambda^{q/u}.
```

Then

```math
\boxed{
\pi_t(\ell)
<
\frac{
4\Lambda_{n,u}
}{
\operatorname{Geom}_u(\Lambda_{n,u})
}.
}
```

Every legal singleton therefore satisfies

```math
\boxed{
m(e_\ell)
>
m_{\mathrm{mech}}(n,u)
\left(
1
-
\frac{
2\Lambda_{n,u}
}{
\operatorname{Geom}_u(\Lambda_{n,u})
}
\right).
}
```

At the canonical root, $X_0(e_\ell)<m_{\mathrm{mech}}(n,u)$, so

```math
0
<
\frac{
m_{\mathrm{mech}}(n,u)-m(e_\ell)
}{
m_{\mathrm{mech}}(n,u)
}
<
\frac{
2\Lambda_{n,u}
}{
\operatorname{Geom}_u(\Lambda_{n,u})
}.
```

Along any near-critical family with $u\to\infty$ and $\Lambda_{n,u}\to1^+$, the relative singleton floor loss is $O(1/u)$.

#### Proof

Since $\mathbf1=\sum_\ell e_\ell$, linearity gives

```math
\alpha_t
=
\sum_\ell
\left(
\mathsf G_a^{\mathrm{br}}e_\ell
\right)_t.
```

The inverse $\mathsf G_a^{\mathrm{br}}$ is strictly positive, proving the probability partition. The inverse gauge in IA-R2.0, applied to $L=e_\ell$, gives the two normalized singleton formulas and hence the half-floor bound.

For the sharpening, let $z_t^{\mathrm{mech}}(q)$ be the accumulated mechanical zero count across the first $q$ temporal odd steps after root $t$, and put

```math
\omega_{t,q}^{\mathrm{mech}}
:=
2^{q+z_t^{\mathrm{mech}}(q)}
3^{u-1-q}.
```

Under $q=[\ell-t]_u$, direct Green transport gives

```math
\pi_t(\ell)
=
\frac{\omega_{t,q}^{\mathrm{mech}}}{D\alpha_t}.
```

Every rotation of the mechanical word is balanced, so

```math
-1
<
z_t^{\mathrm{mech}}(q)
-
\frac{qz}{u}
<
1.
```

Therefore

```math
\frac12
3^{u-1}
\Lambda_{n,u}^{q/u}
<
\omega_{t,q}^{\mathrm{mech}}
<
2
3^{u-1}
\Lambda_{n,u}^{q/u}.
```

Summing the lower bound in the denominator and using $\Lambda^{q/u}<\Lambda$ in the numerator proves the displayed bound on $\pi_t(\ell)$. The floor and relative-loss inequalities follow from the normalized singleton formulas and $\alpha_t\ge m_{\mathrm{mech}}(n,u)$. Finally, $\operatorname{Geom}_u(\Lambda_{n,u})\sim u$ along the stated near-critical family. $\square$

This result does not exclude singleton cycles. It proves that exact singleton Green response alone cannot force entry into a fixed finite basin along a family with $m_{\mathrm{mech}}(n,u)\to\infty$.

### IA-R2.26 — Canonical Boundary Reconstruction And Legality

**Status: Proved for coprime positive-$D$ rows in the strip $0<z<u$.**

Assume

```math
\gcd(n,u)=1,
\qquad
z=n-u,
\qquad
0<z<u,
\qquad
D=2^n-3^u>0,
```

and let $L$ be a legal bridge. Thus the mechanical increments $a_t$ are binary. Put

```math
r_t=[tz]_u,
\qquad
M=\operatorname{ht}(L),
\qquad
v_r(L)=2^{M-L_r^{\mathrm K}}.
```

For $v=(v_0,\ldots,v_{u-1})\in\mathbb Z^u$, recall

```math
\partial^{\mathrm K}v
=
(2v_0-v_{u-1})
+
\sum_{r=1}^{u-1}
(v_r-v_{r-1})X^{u-r},
```

and

```math
Q_L^{\mathrm K}
=
\partial^{\mathrm K}\mathbf v(L).
```

If $[\ell_\nu,m_\nu]$, $1\le\nu\le\operatorname{plat}_{\mathrm K}(L)$, are the maximal linear constant-height intervals of $L^{\mathrm K}$ in increasing order, then

```math
Q_L^{\mathrm K}(X)
=
\left(
2v_{\ell_1}(L)-v_{\ell_{\operatorname{plat}_{\mathrm K}(L)}}(L)
\right)
+
\sum_{\nu=2}^{\operatorname{plat}_{\mathrm K}(L)}
\left(
v_{\ell_\nu}(L)-v_{\ell_{\nu-1}}(L)
\right)
X^{u-\ell_\nu}.
```

The exact boundary criterion is

```math
\boxed{
D\mid\rho(L)
\quad\Longleftrightarrow\quad
Q_L^{\mathrm K}(\gamma)\equiv0\pmod D.
}
```

The map $\partial^{\mathrm K}:\mathbb Z^u\to\mathbb Z^u$ is unimodular. More precisely, if

```math
Q(X)
=
q_0+\sum_{r=1}^{u-1}q_rX^{u-r},
```

then its unique preimage is

```math
v_0=Q(1),
\qquad
v_r=Q(1)+\sum_{\ell=1}^rq_\ell.
```

Consequently, a degree-$<u$ polynomial $Q$ equals $Q_L^{\mathrm K}$ for a legal bridge on the fixed row exactly when:

1. $Q(1)=2^M$ for an integer $M\ge0$;
2. every value $v_r=Q(1)+\sum_{\ell=1}^rq_\ell$ is a power of two satisfying $1\le v_r\le2^M$;
3. $\min_rv_r=1$; and
4. after setting $L_r^{\mathrm K}=M-\log_2v_r$, the fixed row's mechanical increments satisfy

   ```math
   2^{a_t}v_{r_{t+1}}\ge v_{r_t}
   \qquad
   (0\le t<u).
   ```

For every nonzero bridge,

```math
\left|
\operatorname{supp}
\left(
Q_L^{\mathrm K}
\right)
\right|
=
\operatorname{plat}_{\mathrm K}(L),
\qquad
Q_L^{\mathrm K}(1)=2^M,
```

and

```math
2^M
\le
Q_L^{\mathrm K}(0)
\le
2^{M+1}-1.
```

At an internal boundary,

```math
q_r
=
v_r(L)-v_{r-1}(L),
\qquad
\operatorname{sgn}(q_r)
=
-\operatorname{sgn}
\left(
L_r^{\mathrm K}-L_{r-1}^{\mathrm K}
\right),
```

and

```math
v_2(q_r)
=
M-\max
\left(
L_r^{\mathrm K},
L_{r-1}^{\mathrm K}
\right).
```

The constant coefficient satisfies

```math
v_2(q_0)
=
M-L_{u-1}^{\mathrm K}.
```

For an odd prime $p$, if an internal height jump has magnitude

```math
e_r
:=
\left|
L_r^{\mathrm K}-L_{r-1}^{\mathrm K}
\right|,
```

then

```math
v_p(q_r)=0
\quad\text{unless}\quad
\operatorname{ord}_p(2)\mid e_r,
```

and, when $\operatorname{ord}_p(2)\mid e_r$,

```math
v_p(q_r)
=
v_p
\left(
2^{\operatorname{ord}_p(2)}-1
\right)
+
v_p
\left(
\frac{e_r}{\operatorname{ord}_p(2)}
\right).
```

For $q_0$, use the effective jump

```math
e_0=L_{u-1}^{\mathrm K}+1.
```

In particular,

```math
v_3(q_r)
=
\begin{cases}
0,
&
e_r\text{ odd},
\\[4pt]
1+v_3(e_r/2),
&
e_r\text{ even}.
\end{cases}
```

If

```math
J_M
:=
\left\{
r:L_r^{\mathrm K}=M
\right\},
```

then the odd coefficients of $Q_L^{\mathrm K}$ are exactly the endpoints of $J_M$. Hence every nonzero bridge has at least two odd coefficients and

```math
\operatorname{cont}
\left(
Q_L^{\mathrm K}
\right)
=
1.
```

The number of coefficients not divisible by $3$ is odd.

#### Proof

For

```math
\mathcal V_v(X)
:=
\sum_{r=0}^{u-1}v_rX^{u-1-r},
```

direct expansion gives

```math
\partial^{\mathrm K}v
=
(X-1)\mathcal V_v
-
v_0(X^u-2).
```

In $\mathbb Z[X]/(X^u-2)$, multiplication by $X-1$ has inverse $1+X+\cdots+X^{u-1}$ because their product is $X^u-1\equiv1$. This proves unimodularity. Evaluation at $X=1$ gives $Q(1)=v_0$, and coefficient partial sums give $v_r=v_0+\sum_{\ell=1}^rq_\ell$. Applied to a candidate boundary, these formulas recover $v_r=2^{M-L_r^{\mathrm K}}$. Conditions 1--3 say precisely that $L_0^{\mathrm K}=0$, $L_r^{\mathrm K}\in\mathbb Z_{\ge0}$, and $\max_rL_r^{\mathrm K}=M$. Condition 4 is equivalent to bridge legality after undoing the Knight permutation.

For the canonical bridge profile,

```math
\mathcal V_L(\gamma)
=
2^M\gamma^{u-1}
\operatorname{Laur}(L;\gamma).
```

Therefore the displayed boundary identity gives

```math
Q_L^{\mathrm K}(\gamma)
\equiv
2^M\gamma^u
\left(
1-\gamma^{-1}
\right)
\operatorname{Laur}(L;\gamma)
\pmod D.
```

The factors $2^M$, $\gamma^u$, and $1-\gamma^{-1}$ are units modulo $D$, while IA-R2.4 identifies divisibility of $\rho(L)$ with vanishing of $\operatorname{Laur}(L;\gamma)$. This proves the boundary criterion. Collecting the endpoint tokens in IA-R2.5 by maximal plateau gives the displayed plateau formula.

Adjacent maximal plateaux have distinct dyadic values. Every internal plateau transition therefore contributes one nonzero coefficient, and the closing coefficient is

```math
q_0
=
2^{M+1}
-
2^{M-L_{u-1}^{\mathrm K}}
>
0.
```

Thus the support has size $\operatorname{plat}_{\mathrm K}(L)$. Telescoping gives $Q_L^{\mathrm K}(1)=v_0(L)=2^M$, while $0\le L_{u-1}^{\mathrm K}\le M$ gives the constant-coefficient bounds.

At an internal transition,

```math
|q_r|
=
2^{M-\max(L_r^{\mathrm K},L_{r-1}^{\mathrm K})}
\left(
2^{e_r}-1
\right).
```

This proves the sign and $2$-adic formulas. The closing coefficient factors as

```math
q_0
=
2^{M-L_{u-1}^{\mathrm K}}
\left(
2^{L_{u-1}^{\mathrm K}+1}-1
\right),
```

which proves the constant-coefficient formula and identifies $e_0$. The multiplicative-order criterion and lifting the exponent applied to $2^{e_r}-1$ prove the odd-prime and $3$-adic formulas, including the closing coefficient.

An internal coefficient is odd exactly when its transition crosses an endpoint of $J_M$. The same holds at cyclic closure because $L_0^{\mathrm K}=0<M$ and $q_0$ is odd exactly when $L_{u-1}^{\mathrm K}=M$. Thus the odd coefficients are exactly the endpoints of the nonempty set $J_M$, which has at least two endpoints.

Finally, a coefficient is not divisible by $3$ exactly when its effective jump is odd. Modulo $2$, the sum of the internal jump magnitudes equals the sum of the signed internal jumps, namely $L_{u-1}^{\mathrm K}$; adding the closing jump $L_{u-1}^{\mathrm K}+1$ gives $1$. Hence the number of coefficients not divisible by $3$ is odd. $\square$

### IA-R2.27 — Nested Legal Layers, Coarea, And Green Pairing

**Status: Proved for every nonzero legal bridge under the IA-R2.26 row hypotheses.**

Put

```math
M=\operatorname{ht}(L),
\qquad
E_t^{(h)}
:=
\mathbf1_{\{L_t\ge h\}},
\qquad
J_h
:=
\left\{
r:L_r^{\mathrm K}\ge h
\right\}
```

for $1\le h\le M$. Each $E^{(h)}$ is a legal height-one bridge, and

```math
J_1
\supsetneq
J_2
\supsetneq
\cdots
\supsetneq
J_M.
```

Every nonzero legal bridge satisfies

```math
\boxed{
\operatorname{ht}(L)
\le
\operatorname{plat}_{\mathrm K}(L)-2.
}
```

Each $J_h$ is a union of at most

```math
\left\lfloor
\frac{\operatorname{plat}_{\mathrm K}(L)}2
\right\rfloor
```

linear Knight intervals. If $J_h=[\ell,m]$, then

```math
1\le \ell\le m\le z-1.
```

Thus a one-interval layer is exactly a legal one-cap support.

For $J\subseteq\{0,\ldots,u-1\}$ with $0\notin J$, use $\partial^{\mathrm K}\mathbf1_J$ directly for its layer boundary. If $J$ is a union of $k$ linear intervals, this boundary has exactly $2k$ coefficients, all in $\{-1,1\}$. The exact nested-layer decomposition is

```math
\boxed{
Q_L^{\mathrm K}(X)
=
2^M
-
\sum_{h=1}^M
2^{M-h}
\partial^{\mathrm K}\mathbf1_{J_h}(X).
}
```

Put

```math
\nu_h
:=
\left|
\operatorname{supp}
\left(
\partial^{\mathrm K}\mathbf1_{J_h}
\right)
\right|.
```

There is no cancellation in coefficient $\ell^1$ norm, and

```math
\left\|
Q_L^{\mathrm K}
\right\|_1
=
2^M
+
\sum_{h=1}^M
2^{M-h}\nu_h.
```

Consequently, writing

```math
k_{\mathrm{plat}}
:=
\operatorname{plat}_{\mathrm K}(L),
```

```math
3\cdot2^M-2
\le
\left\|
Q_L^{\mathrm K}
\right\|_1
\le
(k_{\mathrm{plat}}+1)2^M-k_{\mathrm{plat}}
\le
(k_{\mathrm{plat}}+1)2^{k_{\mathrm{plat}}-2}
-
k_{\mathrm{plat}}.
```

The unweighted coarea identity is

```math
\sum_{h=1}^M\nu_h
=
L_{u-1}^{\mathrm K}
+
\sum_{r=1}^{u-1}
\left|
L_r^{\mathrm K}-L_{r-1}^{\mathrm K}
\right|.
```

Let $\pi$ be the inverse Knight permutation, put $\varpi_r=\omega_{\pi(r)}$, and define

```math
\operatorname{wt}_\omega(J)
:=
\sum_{r\in J}\varpi_r,
\qquad
\operatorname{tail}_\omega(r)
:=
\sum_{\ell=r}^{u-1}\varpi_\ell.
```

Then the same nested atoms control rooted mechanical loss:

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=
\sum_{h=1}^M
2^{-h}
\operatorname{wt}_\omega(J_h).
}
```

Moreover,

```math
\begin{aligned}
Q_L^{\mathrm K}-2^M
&=
-\sum_{h=1}^M
2^{M-h}
\partial^{\mathrm K}\mathbf1_{J_h},
\\
2^M
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
&=
\sum_{h=1}^M
2^{M-h}
\operatorname{wt}_\omega(J_h).
\end{aligned}
```

If $q_r=[X^{u-r}]Q_L^{\mathrm K}$ for $1\le r<u$, then

```math
\boxed{
2^M
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=
-\sum_{r=1}^{u-1}
q_r\operatorname{tail}_\omega(r).
}
```

The mechanical weights obey

```math
2^{[tz]_u/u}\omega_t
=
3^{u-1}\Lambda_{n,u}^{t/u},
```

so

```math
\frac{\omega_{\max}}{\omega_{\min}}
<
\frac2{1-D/2^n}.
```

Since

```math
\rho_{\mathrm{mech}}(n,u)
=
\sum_t\omega_t,
```

one obtains

```math
\frac{1-D/2^n}{2u}
\sum_t
\left(
1-2^{-L_t}
\right)
\le
\frac{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
}{
\rho_{\mathrm{mech}}(n,u)
}
\le
\frac2{(1-D/2^n)u}
\sum_t
\left(
1-2^{-L_t}
\right),
```

and

```math
\boxed{
\frac{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
}{
\rho_{\mathrm{mech}}(n,u)
}
\ge
\frac{1-D/2^n}{4u}
\left(
2^{-M}
\left\|
Q_L^{\mathrm K}
\right\|_1
-1
\right).
}
```

Finally, define $|\partial_gJ|$ as the number of residues $r$ for which $\mathbf1_J(r+g)\ne\mathbf1_J(r)$, with residues taken modulo $u$, and put

```math
\operatorname{rise}(L)
:=
\sum_t
\left(
L_{t+1}-L_t
\right)_+.
```

Then

```math
\sum_{h=1}^M
|\partial_zJ_h|
=
2\operatorname{rise}(L)
\le
2z,
```

whereas

```math
\sum_{h=1}^M
|\partial_1J_h|
=
\sum_{h=1}^M\nu_h.
```

With the unnormalized discrete Fourier transform,

```math
|\partial_gJ|
=
\frac1u
\sum_{k=0}^{u-1}
4\sin^2
\left(
\frac{\pi kg}{u}
\right)
\left|
\widehat{\mathbf1_J}(k)
\right|^2,
\qquad
g\in\{1,z\}.
```

#### Proof

A rise of $E^{(h)}$ forces $L_t=h-1$, $L_{t+1}=h$, and $a_t=1$, proving layer legality. A legal path reaching height $M$ visits every intermediate height, so the layer inclusions are strict.

The positive Knight support cannot be a suffix $[\ell,u-1]$. If $\ell\le z$, the temporal edge $0\mapsto z$ is an illegal zero-phase rise; if $\ell>z$, the edge $\ell-z\mapsto\ell$ is one. Thus there are at least $M$ positive plateaux and at least two zero plateaux, proving the height-rank inequality. Every linear component of $J_h$ has two cyclic threshold boundaries, each at a Knight plateau boundary, so it has at most $\lfloor k_{\mathrm{plat}}/2\rfloor$ components.

If $J_h=[\ell,m]$, then $\ell\ge1$ because $L_0^{\mathrm K}=0$. Knight translation is $r\mapsto r+z\pmod u$, and a rise is legal only when the translation wraps, so every entry residue lies in $\{1,\ldots,z-1\}$. If $\ell\ge z$, the edge $\ell-z\mapsto\ell$ enters without wrapping. If $\ell<z\le m$, the edge $0\mapsto z$ does the same. Both are impossible.

The scalar identity

```math
2^{M-L_r^{\mathrm K}}
=
2^M
-
\sum_{h=1}^{L_r^{\mathrm K}}
2^{M-h}
```

and linearity of $\partial^{\mathrm K}$ give the nested-layer decomposition. At any boundary, all active layer impulses have the same sign; at the constant coefficient they also have the sign of $2^M$. Hence there is no cancellation. Each nonempty layer has $2\le\nu_h\le k_{\mathrm{plat}}$, which gives the norm bounds. Applying scalar coarea to every internal transition and to the closing transition from $L_{u-1}^{\mathrm K}$ to $L_0^{\mathrm K}=0$ gives the unweighted coarea identity.

The identity $1-2^{-L_t}=\sum_{h=1}^{L_t}2^{-h}$ gives the two layer ledgers. For $e=\mathbf1_J$, one has $e_0=0$, and finite summation by parts gives

```math
\operatorname{wt}_\omega(J)
=
\sum_{r=1}^{u-1}
(e_r-e_{r-1})
\operatorname{tail}_\omega(r).
```

The internal coefficients in the boundary ledger are the negatives of the weighted layer differences. Summing this identity over $h$ proves the Green-pairing formula.

The weight identity follows from $[tz]_u=tz-u\lfloor tz/u\rfloor$. Since

```math
1
\le
2^{[tz]_u/u}
<
2
```

and $\Lambda_{n,u}=(1-D/2^n)^{-1}$, it gives the weight-ratio bound. Bounding a positive weighted average by its smallest and largest weights proves the two-sided loss estimate. Moreover,

```math
2^{-M}
\left\|
Q_L^{\mathrm K}
\right\|_1
-1
=
\sum_{h=1}^M2^{-h}\nu_h,
\qquad
\nu_h\le2|J_h|.
```

Combining these identities with the lower loss estimate proves the boundary-perimeter consequence.

Knight shift by $z$ is temporal shift by one phase. Entries and exits balance on each cyclic layer, while every positive bridge increment equals one and occurs at one of the $z$ mechanical rises. This proves the $z$-boundary ledger. Parseval applied to $\mathbf1_J(\cdot+g)-\mathbf1_J$ proves the Fourier identity. $\square$

### IA-R2.28 — Mechanical Scaling, Arithmetic-Band Depth, And Support

**Status: Proved in the binary-increment strip $0<z\le u$.**

Define the family-local geometric sum

```math
\operatorname{Geom}_m(\Lambda)
:=
\sum_{t=0}^{m-1}\Lambda^{t/m}.
```

The mechanical-weight bounds imply

```math
\frac{3^{u-1}}2
\operatorname{Geom}_u(\Lambda_{n,u})
<
\rho_{\mathrm{mech}}(n,u)
\le
3^{u-1}
\operatorname{Geom}_u(\Lambda_{n,u}),
```

and therefore

```math
\boxed{
\frac1{
6\left(
\Lambda_{n,u}^{1/u}-1
\right)
}
<
m_{\mathrm{mech}}(n,u)
\le
\frac1{
3\left(
\Lambda_{n,u}^{1/u}-1
\right)
}.
}
```

For the crude normalized wall

```math
\frac1{12(\Lambda_{n,u}-1)},
```

one has

```math
\boxed{
\frac1{
4\operatorname{Geom}_u(\Lambda_{n,u})
}
\le
\frac{
1
}{
12(\Lambda_{n,u}-1)m_{\mathrm{mech}}(n,u)
}
<
\frac1{
2\operatorname{Geom}_u(\Lambda_{n,u})
}.
}
```

Thus the wall-to-mechanical-floor ratio is asymptotic to $1/u$ as $\Lambda_{n,u}\to1^+$. The unrestricted wall is large in absolute integer units near criticality but does not by itself span the full interval from $m_{\mathrm{mech}}(n,u)$ to a fixed verified-basin threshold.

Put

```math
\operatorname{base}_{\mathrm{band}}(n,u)
:=
\left[
\rho_{\mathrm{mech}}(n,u)-D
\right]_{2D}.
```

Every integer-admissible rooted mechanical loss satisfies

```math
\frac{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
}{D}
=
\frac{
\operatorname{base}_{\mathrm{band}}(n,u)
}{D}
+2q
```

for some $q\in\mathbb Z_{\ge0}$. Then

```math
\boxed{
\left|
\left\{
t:L_t>0
\right\}
\right|
<
12(\Lambda_{n,u}-1)
\left(
\frac{
\operatorname{base}_{\mathrm{band}}(n,u)
}{D}
+2q
\right).
}
```

This is a necessary complexity bound at each arithmetic band, not a claim that any band is attained.

#### Proof

The identity

```math
D
=
3^u(\Lambda_{n,u}-1)
```

and

```math
\operatorname{Geom}_u(\Lambda)
=
\frac{\Lambda-1}{\Lambda^{1/u}-1}
```

convert the displayed mechanical-numerator bounds into the floor bounds. Division by the two floor bounds gives the normalized-wall inequalities. The exact rooted-loss congruence supplies the arithmetic-band representation, and the universal support wall

```math
\left|
\left\{
t:L_t>0
\right\}
\right|
<
12(\Lambda_{n,u}-1)
\frac{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
}{D}
```

then gives the final inequality. $\square$

### IA-R2.29 — Exact One-Interval And Two-Token Syndromes

**Status: Proved for legal maximum-rooted bridges in the binary-increment strip $0<z\le u$.**

For $1\le\ell<m\le u$, put

```math
\omega[\ell,m)
:=
\sum_{t=\ell}^{m-1}\omega_t.
```

The unit-interval bridge $L=\mathbf1_{[\ell,m)}$ is legal exactly when $a_{\ell-1}=1$. Its gap perturbation, loss, and integer-admissibility condition are

```math
g_{\ell-1}=a_{\ell-1}-1,
\qquad
g_{m-1}=a_{m-1}+1,
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=
\frac12\omega[\ell,m),
```

and

```math
\boxed{
\omega[\ell,m)
\equiv
2\left(
\rho_{\mathrm{mech}}(n,u)-D
\right)
\pmod{4D}.
}
```

The interval weight has the exact mechanical-factor form

```math
\omega[\ell,m)
=
2^{\lfloor \ell n/u\rfloor}
3^{u-m}
\sum_{k=0}^{m-\ell-1}
2^{
\lfloor(\ell+k)n/u\rfloor-\lfloor \ell n/u\rfloor
}
3^{m-\ell-1-k}.
```

Define the token rank of a bridge to be the number of connected interval components across all positive superlevel sets. Every rank-two legal bridge has exactly one of the following forms.

1. Two disjoint level-one intervals,

   ```math
   L
   =
   \mathbf1_{[\ell_1,m_1)}
   +
   \mathbf1_{[\ell_2,m_2)},
   ```

where $1\le\ell_1<m_1<\ell_2<m_2\le u$ and $a_{\ell_1-1}=a_{\ell_2-1}=1$. Then

   ```math
   \Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
   =
   \frac12
   \left(
   \omega[\ell_1,m_1)+\omega[\ell_2,m_2)
   \right),
   ```

and integer admissibility is equivalent to

   ```math
   \omega[\ell_1,m_1)+\omega[\ell_2,m_2)
   \equiv
   2\left(
   \rho_{\mathrm{mech}}(n,u)-D
   \right)
   \pmod{4D}.
   ```

2. One level-two interval nested in a level-one interval,

   ```math
   L
   =
   \mathbf1_{[\ell_1,m_1)}
   +
   \mathbf1_{[\ell_2,m_2)},
   ```

where $1\le\ell_1<\ell_2<m_2\le m_1\le u$ and $a_{\ell_1-1}=a_{\ell_2-1}=1$. Then

   ```math
   \Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
   =
   \frac12\omega[\ell_1,m_1)
   +
   \frac14\omega[\ell_2,m_2),
   ```

and integer admissibility is equivalent to

   ```math
   2\omega[\ell_1,m_1)+\omega[\ell_2,m_2)
   \equiv
   4\left(
   \rho_{\mathrm{mech}}(n,u)-D
   \right)
   \pmod{8D}.
   ```

#### Proof

For a unit interval, every legal-step inequality is automatic except the rise from $L_{\ell-1}=0$ to $L_\ell=1$, which is equivalent to $a_{\ell-1}=1$. The bridge-to-gap formula gives the two boundary perturbations, and the layer-cake identity gives the loss. Multiplying the exact rooted-loss congruence by two gives the modulus-$4D$ condition. Factoring the weights and using

```math
t+\left\lfloor\frac{tz}{u}\right\rfloor
=
\left\lfloor\frac{tn}{u}\right\rfloor
```

proves the mechanical-factor formula.

For token rank two, the two components are either distinct components of the first level set or one component at each of the first two levels. In the first case they are strictly disjoint; touching intervals would form one component. In the second they are nested, and their left endpoints are strictly separated because the binary-increment strip forbids a rise of two in one step. Conversely, the stated endpoint and rise conditions satisfy bridge legality. The layer-cake identity gives the two loss formulas. Multiplication of the rooted-loss congruence by two or four gives the stated congruences. $\square$

Meeting one of the displayed congruences does not assert that the corresponding syndrome is attained by the canonical maximum-root tie-break.

### IA-R2.30 — Cyclic Block-Count Ceiling

**Status: Proved.**

Let $w$ have $k\ge1$ cyclic one-runs, and write it from any `01` boundary as

```math
w
=
\left[
1^{\ell_0^{(1)}}0^{\ell_0^{(0)}}
\cdots
1^{\ell_{k-1}^{(1)}}0^{\ell_{k-1}^{(0)}}
\right],
```

where all $\ell_i^{(1)},\ell_i^{(0)}$ are positive,

```math
\sum_i \ell_i^{(1)}=u,
\qquad
\sum_i \ell_i^{(0)}=z.
```

Put

```math
m(w)
:=
\frac{\rho_{\min}(w)}D.
```

Then

```math
\boxed{
\rho_{\min}(w)
\le
3^u
\operatorname{Geom}_k(\Lambda_{n,u}).
}
```

In the strip $0<z\le u$, this implies

```math
\boxed{
m(w)
\le
\frac{
\operatorname{Geom}_k(\Lambda_{n,u})
}{
\Lambda_{n,u}-1
},
\qquad
\frac{
m(w)
}{
m_{\mathrm{mech}}(n,u)
}
<
\frac{
6\operatorname{Geom}_k(\Lambda_{n,u})
}{
\operatorname{Geom}_u(\Lambda_{n,u})
}.
}
```

Thus every necklace with exactly $k$ one-runs is excluded by the imported verified basin whenever

```math
\frac{
\operatorname{Geom}_k(\Lambda_{n,u})
}{
\Lambda_{n,u}-1
}
<
X_{\mathrm{known}}.
```

#### Proof

Index the ordered run pairs by $i\in\mathbb Z/k\mathbb Z$ and define the positive multiplier

```math
\chi_i
:=
2^{\ell_i^{(0)}}
\left(
\frac23
\right)^{\ell_i^{(1)}}.
```

The row totals give

```math
\prod_i\chi_i
=
2^z
\left(
\frac23
\right)^u
=
\Lambda_{n,u}.
```

At block boundary $i_0$, geometric summation within each one-run gives

```math
\frac{\rho_{i_0}(w)}{3^u}
=
\sum_{m=0}^{k-1}
\left(
\prod_{\ell=0}^{m-1}
\chi_{i_0+\ell}
\right)
\left(
1-
\left(
\frac23
\right)^{\ell_{i_0+m}^{(1)}}
\right),
```

where indices are cyclic and the empty product is $1$.

Put

```math
q_i
:=
\log\chi_i
-
\frac1k\log\Lambda_{n,u},
```

so $\sum_iq_i=0$. Choose $i_0$ immediately after a maximum of the cyclic cumulative sums of the $q_i$. Every cyclic prefix from $i_0$ then has nonpositive sum. Therefore, for $0\le m<k$,

```math
\prod_{\ell=0}^{m-1}\chi_{i_0+\ell}
\le
\Lambda_{n,u}^{m/k}.
```

Since

```math
0
<
1-
\left(
\frac23
\right)^{\ell_{i_0+m}^{(1)}}
<
1,
```

the selected boundary has

```math
\rho_{i_0}(w)
<
3^u
\operatorname{Geom}_k(\Lambda_{n,u}),
```

and the stated weak bound follows. Divide first by $D=3^u(\Lambda_{n,u}-1)$ and then use IA-R2.28's mechanical lower bound to obtain the two consequences. $\square$

For bounded $\Lambda_{n,u}$ and $k=o(u)$,

```math
\frac{
\operatorname{Geom}_k(\Lambda_{n,u})
}{
\operatorname{Geom}_u(\Lambda_{n,u})
}
=
O(k/u)
=
o(1).
```

### IA-R2.31 — Exact Canonical Green Measure And Dyadic-Mass Ceiling

**Status: Proved in the binary-increment strip $0<z\le u$.**

Put $d=\gcd(u,z)$, and let $\pi_t(\ell)$ denote the IA-R2.25 family-local Green-column probability at response phase $t$ from point-source phase $\ell$. At the canonical mechanical trough, the source distribution is exactly

```math
\boxed{
\pi_0(t)
=
\frac{
\omega_t
}{
\rho_{\mathrm{mech}}(n,u)
}.
}
```

For a legal canonical bridge, define the family-local dyadic masses

```math
\operatorname{mass}_2(L)
:=
\sum_{t=0}^{u-1}
2^{-L_t},
```

```math
\operatorname{mass}_{2,\pi_0}(L)
:=
\sum_{t=0}^{u-1}
\pi_0(t)2^{-L_t}.
```

Writing

```math
m(L)
:=
\frac{
\rho_{\min}(w(L))
}{D},
```

one has

```math
\frac{
m(L)
}{
m_{\mathrm{mech}}(n,u)
}
\le
\operatorname{mass}_{2,\pi_0}(L).
```

Moreover,

```math
\boxed{
\max_t\pi_0(t)
\le
c_{u,z}
:=
2^{1-d/u}
\frac{
\Lambda_{n,u}^{(u-1)/u}
}{
\operatorname{Geom}_u(\Lambda_{n,u})
}.
}
```

Hence

```math
\boxed{
\frac{
m(L)
}{
m_{\mathrm{mech}}(n,u)
}
\le
\operatorname{mass}_{2,\pi_0}(L)
\le
c_{u,z}\operatorname{mass}_2(L)
<
\frac{
4\Lambda_{n,u}
}{n}
\operatorname{mass}_2(L).
}
```

#### Proof

The IA-R2.25 Green-column formula gives

```math
\pi_t(\ell)
=
\frac{
\omega_{t,k}^{\mathrm{mech}}
}{
D\alpha_t
},
\qquad
k=[\ell-t]_u,
```

where

```math
\omega_{t,k}^{\mathrm{mech}}
=
2^{k+z_t^{\mathrm{mech}}(k)}3^{u-1-k}.
```

Here $z_t^{\mathrm{mech}}(k)$ is the accumulated mechanical zero count across the first $k$ odd steps from phase $t$. At response phase $t=0$,

```math
z_0^{\mathrm{mech}}(k)
=
\left\lfloor
\frac{kz}{u}
\right\rfloor,
```

so $\omega_{0,k}^{\mathrm{mech}}=\omega_k$ and $D\alpha_0=\rho_{\mathrm{mech}}(n,u)$. Renaming the source phase $k$ to $t$ proves the exact measure identity. The Green floor comparison gives the first inequality.

The mechanical weights satisfy

```math
\frac{\omega_t}{3^{u-1}}
=
\Lambda_{n,u}^{t/u}
2^{-\{tz/u\}}.
```

The fractional parts are multiples of $d/u$, and therefore

```math
0
\le
\left\{
\frac{tz}{u}
\right\}
\le
1-\frac du.
```

The numerator of $\pi_0(t)$ is at most $3^{u-1}\Lambda_{n,u}^{(u-1)/u}$, while

```math
\rho_{\mathrm{mech}}(n,u)
\ge
3^{u-1}
2^{-1+d/u}
\operatorname{Geom}_u(\Lambda_{n,u}).
```

This proves the $c_{u,z}$ bound. Finally,

```math
c_{u,z}
<
\frac{
2\Lambda_{n,u}
}{
\operatorname{Geom}_u(\Lambda_{n,u})
},
```

$\operatorname{Geom}_u(\Lambda_{n,u})>u$, and $n\le2u$, giving the last strict inequality. $\square$

### IA-R2.32 — Exact Weighted Low-Height Localization

**Status: Proved in the binary-increment strip $0<z\le u$.**

For a phase set $E$, define

```math
\mu_0(E)
:=
\sum_{t\in E}\pi_0(t),
```

and put

```math
E_h(L)
:=
\left\{
t:L_t<h
\right\}.
```

Then

```math
\boxed{
\operatorname{mass}_{2,\pi_0}(L)
=
\sum_{h\ge1}
2^{-h}
\mu_0(E_h(L)).
}
```

For every $H\ge1$ and $0\le\eta\le1$,

```math
\mu_0(E_H(L))
\le
\eta
\quad\Longrightarrow\quad
\boxed{
\frac{
m(L)
}{
m_{\mathrm{mech}}(n,u)
}
\le
\eta+(1-\eta)2^{-H}.
}
```

Conversely, if

```math
\operatorname{mass}_{2,\pi_0}(L)
\ge
\tau
>
2^{-H},
```

then

```math
\boxed{
\mu_0(E_H(L))
\ge
\frac{
\tau-2^{-H}
}{
1-2^{-H}
}.
}
```

Let $\operatorname{topmass}_{N_{\mathrm{low}}}(\pi_0)$ be the sum of the $N_{\mathrm{low}}$ largest atoms $\pi_0(t)$. If

```math
\left|
E_H(L)
\right|
\le
N_{\mathrm{low}},
```

then

```math
\boxed{
\frac{
m(L)
}{
m_{\mathrm{mech}}(n,u)
}
\le
\operatorname{topmass}_{N_{\mathrm{low}}}(\pi_0)
+
\left(
1-\operatorname{topmass}_{N_{\mathrm{low}}}(\pi_0)
\right)
2^{-H},
}
```

and

```math
\operatorname{topmass}_{N_{\mathrm{low}}}(\pi_0)
\le
\min
\left(
1,
N_{\mathrm{low}}c_{u,z}
\right).
```

#### Proof

For every integer $\ell\ge0$,

```math
2^{-\ell}
=
\sum_{h>\ell}2^{-h}.
```

Multiply by $\pi_0(t)$, sum over phases, and exchange the nonnegative sums. If $L_t<H$, its contribution to $\operatorname{mass}_{2,\pi_0}(L)$ is at most $1$; otherwise it is at most $2^{-H}$. This gives the forward implication. Solving the same inequality for $\mu_0(E_H(L))$ gives the converse. Among sets of at most $N_{\mathrm{low}}$ phases, $\mu_0$ is maximized by the $N_{\mathrm{low}}$ largest atoms, proving the final statements. $\square$

### IA-R2.33 — Plateau Compression And The Block-To-Dyadic Bridge

**Status: Proved in the binary-increment strip $0<z\le u$.**

Define the staircase

```math
\operatorname{stair}_t(L)
:=
\left\lfloor
\frac{tz}{u}
\right\rfloor
-
L_t
=
\sum_{\ell=0}^{t-1}g_\ell.
```

Let

```math
k
:=
\left|
\left\{
t:g_t>0
\right\}
\right|,
```

equivalently the cyclic one-run count. Since $g_{u-1}=1+L_{u-1}>0$, the phases $0,\ldots,u-1$ split into exactly $k$ constant plateaux of $\operatorname{stair}(L)$. Index these ordered plateaux by $i$, let plateau $i$ begin at temporal phase $t_i$ and have length $\ell_i$, and write

```math
\operatorname{stair}_{t_i}(L)
=
h_i^{\mathrm{stair}}.
```

Then

```math
\boxed{
\operatorname{mass}_{2,\pi_0}(L)
=
3
\sum_{i=1}^k
\pi_0(t_i)
2^{-L_{t_i}}
\left(
1-\left(\frac23\right)^{\ell_i}
\right).
}
```

In particular,

```math
\boxed{
\operatorname{mass}_{2,\pi_0}(L)
<
3k\max_t\pi_0(t),
\qquad
\operatorname{mass}_2(L)
<
4k.
}
```

Thus IA-R2.30's bit-block coordinate and IA-R2.31's dyadic bridge-mass coordinate are not independent: every $k$-block word automatically lies in the deterministic $\operatorname{mass}_2(L)<4k$ class.

#### Proof

On a plateau,

```math
\operatorname{stair}_{t_i+m}(L)
=
h_i^{\mathrm{stair}},
```

so

```math
\sum_{m=0}^{\ell_i-1}
2^{t_i+m+h_i^{\mathrm{stair}}}
3^{u-1-t_i-m}
=
3\omega_{t_i}
2^{-L_{t_i}}
\left(
1-\left(\frac23\right)^{\ell_i}
\right).
```

Divide the sum over all plateaux by $\rho_{\mathrm{mech}}(n,u)$ and apply IA-R2.31. This gives the exact formula and the weighted bound.

For the unweighted bound, on plateau $i$,

```math
L_t
=
\left\lfloor
\frac{tz}{u}
\right\rfloor
-
h_i^{\mathrm{stair}}.
```

The strip has $z/u>1/2$, so every integer value of $\lfloor tz/u\rfloor$ occurs at most twice. The plateau therefore contributes strictly less than

```math
2\sum_{h\ge0}2^{-h}
=
4
```

to $\operatorname{mass}_2(L)$. Sum over the $k$ plateaux. $\square$

### IA-R2.34 — Primitivity Of Every Legal Singleton

**Status: Proved.**

Suppose the legal bridge is the singleton

```math
1\le t_0<u,
\qquad
L_t=\mathbf1_{\{t=t_0\}}.
```

Then its temporal zero-gap word $\mathbf g$ is primitive. Consequently, the reconstructed cyclic parity word is primitive.

#### Proof

The bridge-to-gap identity gives

```math
g_t-a_t
=
-\mathbf1_{\{t=t_0-1\}}
+
\mathbf1_{\{t=t_0\}},
```

with indices understood cyclically modulo $u$. Put

```math
d=\gcd(u,z),
\qquad
u=du_0,
\qquad
z=dz_0.
```

The mechanical increment word $a$ has period $u_0$.

Suppose $\mathbf g$ had a nontrivial repetition number $m>1$. Then $m$ would divide both the number $u$ of gap slots and their total sum $z$, so $m\mid d$. Its period length $\ell_{\mathrm{per}}=u/m$ would therefore be a multiple of $u_0$, making $a$ also $\ell_{\mathrm{per}}$-periodic. It would follow that $\mathbf g-a$ is $\ell_{\mathrm{per}}$-periodic. But a nonzero $\ell_{\mathrm{per}}$-periodic vector repeats each signed entry $m$ times, whereas the displayed difference contains exactly one $-1$ and one $+1$. This is impossible.

Thus $\mathbf g$ is primitive. A repetition of the cyclic binary parity word would induce the same repetition of its odd-step zero-gap word, so the parity word is primitive as well. $\square$

### IA-R2.35 — Exact Canonical Rerooting Of Singleton Bridges

**Status: Proved.**

Put

```math
d=\gcd(u,z),
\qquad
u_0=\frac ud.
```

If

```math
1\le t_0<u,
\qquad
L_t=\mathbf1_{\{t=t_0\}}
```

is a legal singleton bridge at one maximum-walk root, then every maximum-walk rerooting of its necklace is also a singleton. Its possible singleton phases are

```math
\operatorname{SingPhase}(t_0)
:=
\left\{
t':
1\le t'<u,
\quad
t'\equiv t_0\pmod{u_0}
\right\}.
```

The canonical root minimizing the rooted translation numerator is unique and has singleton phase

```math
\boxed{
t_{\mathrm{can}}
=
\max\operatorname{SingPhase}(t_0).
}
```

Thus canonical rerooting preserves the singleton family and moves its defect to the final occurrence of its phase class in the primitive mechanical period.

#### Proof

At the displayed singleton root, let

```math
\operatorname{pref}_{\mathbf g}(\ell)
:=
\sum_{t=0}^{\ell-1}g_t
```

be the gap prefix and define the integer-scaled centered walk

```math
\operatorname{bal}_{\mathbf g}(\ell)
:=
u\operatorname{pref}_{\mathbf g}(\ell)-\ell z.
```

Since

```math
\operatorname{pref}_{\mathbf g}(\ell)
=
\left\lfloor\frac{\ell z}{u}\right\rfloor-L_\ell,
```

the least-residue convention gives

```math
\operatorname{bal}_{\mathbf g}(\ell)
=
-[\ell z]_u-uL_\ell.
```

Hence $\ell$ is another maximum root exactly when $u\mid \ell z$ and $L_\ell=0$. The first condition is $u_0\mid\ell$; the second removes only the shift that would send the singleton phase to $0$. Because $a$ has period $u_0$, rotation by any such $\ell$ preserves $a$ and sends the adjacent signed defect in IA-R2.34 to the singleton phase

```math
t'=[t_0-\ell]_u.
```

This gives exactly $\operatorname{SingPhase}(t_0)$.

For successive phases in this class,

```math
\frac{\omega_{t'+u_0}}{\omega_{t'}}
=
\frac{2^{(u+z)/d}}{3^{u/d}}
>
1,
```

where the strict inequality is $D>0$. At a maximum root with singleton phase $t'$,

```math
\rho(L)
=
\rho_{\mathrm{mech}}(n,u)
-
\frac{\omega_{t'}}{2}.
```

Minimizing $\rho(L)$ therefore uniquely maximizes $t'$, giving $t_{\mathrm{can}}=\max\operatorname{SingPhase}(t_0)$. $\square$

This theorem does not assert that the minimum positive canonical loss among all legal bridge families is attained by a singleton.

### IA-R2.36 — Explicit Canonical Lift-Zero And Weighted Carry Balance

**Status: Proved from the imported explicit two-logarithm estimate and the mechanical envelope.**

On every positive-determinant row,

```math
m_{\mathrm{mech}}(n,u)
<
\frac{
e^{13.3\cdot0.46057}
}{
3(\log_2 3)^{14.3}
}
n^{14.3}
<
0.211n^{14.3}.
```

Consequently,

```math
m_{\mathrm{mech}}(n,u)<2^n
\qquad
(n\ge91).
```

If an integer-cycle candidate has $n\ge91$, then at its canonical maximum-walk root

```math
\boxed{
0<X_0=R_0<2^n,
\qquad
\upsilon_0=0.
}
```

The same candidate satisfies the exact weighted compressed-carry balance

```math
\boxed{
\sum_{t=0}^{u-1}
\frac{
\omega_t2^{-L_t}
}{
\rho(L)
}
\widehat\kappa_t
=
0.
}
```

The imported estimate also gives

```math
m_{\mathrm{mech}}(n,u)
<
2^{\lceil n/4\rceil}
\qquad
(n\ge505).
```

#### Proof

The explicit two-logarithm estimate gives

```math
m_{\mathrm{mech}}(n,u)
<
\frac{
e^{13.3\cdot0.46057}
}{
3
}
u^{14.3}.
```

Since $u<n/\lambda_3$, the displayed polynomial envelope follows. Direct logarithmic evaluation at $n=91$ and $n=505$, followed by monotonicity, gives the two stated onsets.

At the canonical root,

```math
X_0
=
\frac{\rho(L)}D
\le
m_{\mathrm{mech}}(n,u).
```

For an integer candidate,

```math
X_0
=
R_0+2^n\upsilon_0,
\qquad
\upsilon_0\in\mathbb Z_{\ge0}.
```

Thus $X_0<2^n$ forces $\upsilon_0=0$ and $X_0=R_0$. The exact compressed-carry source identity then has zero left side:

```math
0
=
\sum_{t=0}^{u-1}
\widehat\kappa_t\omega_t2^{-L_t}.
```

Division by the positive numerator $\rho(L)$ proves the weighted balance. $\square$

### IA-R2.37 — Terminal Overflow Forces Macroscopic Bridge Loss

**Status: Proved for a hypothetical nontrivial positive integer cycle with $0<z\le u$ and $n\ge505$.**

Work at the canonical bridge root and put

```math
B_{\mathrm{tail}}
:=
\left\lceil\frac n4\right\rceil,
```

```math
h_{\mathrm{tail}}
:=
\left\lfloor
B_{\mathrm{tail}}
-\log_2 3
-\varepsilon_{n,u}
+\log_2(1-2^{-n-1})
\right\rfloor
+1.
```

If $\upsilon_j>0$ at some physical phase $j>B_{\mathrm{tail}}$, then there are temporal odd-step indices $t_-<t_+$ such that

```math
\boxed{
L_{t_+}-L_{t_-}
\ge
h_{\mathrm{tail}}.
}
```

Consequently,

```math
\boxed{
\frac{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
}{
\rho_{\mathrm{mech}}(n,u)
}
\ge
\left(
\min_t
\frac{\omega_t}{\rho_{\mathrm{mech}}(n,u)}
\right)
\left(
h_{\mathrm{tail}}-1+2^{-h_{\mathrm{tail}}}
\right).
}
```

Since

```math
\min_t
\frac{\omega_t}{\rho_{\mathrm{mech}}(n,u)}
>
\frac1{2\Lambda_{n,u}u},
```

one also has

```math
\boxed{
\frac{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
}{
\rho_{\mathrm{mech}}(n,u)
}
>
\frac{
h_{\mathrm{tail}}-1+2^{-h_{\mathrm{tail}}}
}{
2\Lambda_{n,u}u
}.
}
```

Equivalently,

```math
\boxed{
\frac{\rho(L)}{\rho_{\mathrm{mech}}(n,u)}
\le
1
-
\frac{
h_{\mathrm{tail}}-1+2^{-h_{\mathrm{tail}}}
}{
2\Lambda_{n,u}u
}.
}
```

Along near-critical rows with $\Lambda_{n,u}\to1$ and $u/n\to1/\lambda_3$, the forced loss fraction tends to

```math
\frac{\lambda_3}{8}
=
0.19812\ldots.
```

#### Proof

The canonical low-entry theorem gives

```math
\upsilon_{B_{\mathrm{tail}}}=0,
\qquad
X_{B_{\mathrm{tail}}}<2^{n-B_{\mathrm{tail}}}.
```

Let $j_{t_-}$ be the first odd phase at or after $B_{\mathrm{tail}}$, and let $j_{t_+}$ be the odd phase immediately before the first later overflow. The exact lift automaton gives

```math
X_{j_{t_+}}
\ge
\frac{2^{n+1}-1}{3},
```

while the preceding zero steps give

```math
X_{j_{t_-}}
\le
X_{B_{\mathrm{tail}}}.
```

For temporal odd-step indices,

```math
j_t
=
\left\lfloor\frac{tn}{u}\right\rfloor-L_t.
```

Multiplying the exact odd-step ratios from $t_-$ to $t_+$ and using torus closure gives

```math
\log_2
\frac{X_{j_{t_+}}}{X_{j_{t_-}}}
<
L_{t_+}-L_{t_-}+1+\varepsilon_{n,u}.
```

The endpoint bounds give the strict lower bound

```math
B_{\mathrm{tail}}
+1
-\log_2 3
+\log_2(1-2^{-n-1}).
```

Therefore

```math
L_{t_+}-L_{t_-}
>
B_{\mathrm{tail}}
-\log_2 3
-\varepsilon_{n,u}
+\log_2(1-2^{-n-1}),
```

which proves the integer rise.

Furthermore,

```math
\frac{\omega_r}{\rho_{\mathrm{mech}}(n,u)}
>
\frac1{2\Lambda_{n,u}u}
```

because

```math
\frac12\,3^{u-1}
<
\omega_r
\le
2^{\varepsilon_{n,u}}3^{u-1}.
```

The one-sided bridge rule supplies distinct first arrivals at heights at least $1,\ldots,h_{\mathrm{tail}}$. Summing their loss contributions proves the two loss bounds. $\square$

### IA-R2.38 — Ascent-Weighted Terminal Overflow Wall

**Status: Proved under the hypotheses of IA-R2.37.**

Put

```math
d=\gcd(n,u),
\qquad
r_t=[tz]_u,
```

and define

```math
\underline{\omega}_{\mathrm{asc}}(n,u)
:=
\frac{
2^{1-(z-d)/u}
\left(
1-2^{-d/u}
\right)
}{
\Lambda_{n,u}d
}.
```

Every bridge ascent phase satisfying $L_t=L_{t-1}+1$ obeys

```math
\boxed{
\frac{\omega_t}{\rho_{\mathrm{mech}}(n,u)}
>
\underline{\omega}_{\mathrm{asc}}(n,u).
}
```

Consequently, a bridge rise of height $h$ forces

```math
\boxed{
\frac{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
}{
\rho_{\mathrm{mech}}(n,u)
}
>
\underline{\omega}_{\mathrm{asc}}(n,u)
\left(
h-1+2^{-h}
\right).
}
```

In particular, terminal lift overflow forces the same bound with $h=h_{\mathrm{tail}}$. Along near-critical coprime rows with $\Lambda_{n,u}\to1$,

```math
\underline{\omega}_{\mathrm{asc}}(n,u)
\left(
h_{\mathrm{tail}}-1+2^{-h_{\mathrm{tail}}}
\right)
\longrightarrow
\frac{\ln3}{3}
=
0.366204\ldots.
```

#### Proof

The mechanical weights have the exact form

```math
\omega_t
=
3^{u-1}
2^{t\varepsilon_{n,u}/u-r_t/u}.
```

An ascent crosses an edge with $a_{t-1}=1$. Hence

```math
r_{t-1}+z\ge u,
\qquad
r_t=r_{t-1}+z-u.
```

Every $r_t$ is a multiple of $d$, so an ascent has

```math
0\le r_t\le z-d.
```

Therefore

```math
\omega_t
\ge
3^{u-1}2^{-(z-d)/u}.
```

The residues $r_t$ run through $0,d,\ldots,u-d$, each $d$ times, and hence

```math
\sum_{t=0}^{u-1}2^{-r_t/u}
=
\frac{d}{2(1-2^{-d/u})}.
```

Since $2^{t\varepsilon_{n,u}/u}<\Lambda_{n,u}$,

```math
\rho_{\mathrm{mech}}(n,u)
<
\Lambda_{n,u}3^{u-1}
\frac{d}{2(1-2^{-d/u})}.
```

Division proves the ascent-weight bound. Distinct first arrivals at heights $1,\ldots,h$ contribute at least

```math
\underline{\omega}_{\mathrm{asc}}(n,u)
\sum_{\ell=1}^{h}
\left(
1-2^{-\ell}
\right),
```

which is the stated loss. The limit follows from $u/n\to1/\lambda_3$ and $h_{\mathrm{tail}}/n\to1/4$. $\square$

Thus the strict bound

```math
\frac{\rho(L)}{\rho_{\mathrm{mech}}(n,u)}
>
1
-
\underline{\omega}_{\mathrm{asc}}(n,u)
\left(
h_{\mathrm{tail}}-1+2^{-h_{\mathrm{tail}}}
\right)
```

excludes terminal overflow. Under the imported verified-basin conclusion $X_{\mathrm{known}}=2^{71}$, overflow is excluded whenever

```math
\underline{\omega}_{\mathrm{asc}}(n,u)
\left(
h_{\mathrm{tail}}-1+2^{-h_{\mathrm{tail}}}
\right)
>
1
-
\frac{
X_{\mathrm{known}}
}{
m_{\mathrm{mech}}(n,u)
}.
```

This conclusion supplies no row-uniform high-floor premise in the deep terminal regime.

### IA-R2.39 — Exact Clearance Decomposition

**Status: Proved.**

Let $X^0$ be a baseline mechanical profile and $X^\Delta$ its declared positive-defect comparison profile. Put

```math
\zeta_j
:=
X_j^\Delta-X_j^0,
\qquad
m^0
:=
\min_jX_j^0,
\qquad
m^\Delta
:=
\min_jX_j^\Delta.
```

Choose

```math
j_0\in\arg\min_jX_j^0
```

and define the exact new-minimum drop below the transported old witness by

```math
\sigma_\Delta
:=
X_{j_0}^\Delta-m^\Delta
\ge
0.
```

For the parent-anchor clearance data, let

```math
\operatorname{Clr}_\bullet
:=
\mu_\bullet m^\bullet
-X_2^\bullet
-\chi_\bullet,
\qquad
\bullet\in\{0,\Delta\}.
```

Then

```math
m^\Delta
=
m^0+\zeta_{j_0}-\sigma_\Delta,
\qquad
X_2^\Delta
=
X_2^0+\zeta_2,
```

and the clearance has the exact decomposition

```math
\boxed{
\begin{aligned}
\operatorname{Clr}_\Delta
={}&
\operatorname{Clr}_0
+
(\mu_\Delta-\mu_0)m^0
-
\left(
\zeta_2-\mu_\Delta\zeta_{j_0}
\right)
\\
&-
\mu_\Delta\sigma_\Delta
-
(\chi_\Delta-\chi_0).
\end{aligned}
}
```

Equivalently, define the transport-corrected closure contribution

```math
\operatorname{Corr}_\Delta
:=
\left(
\zeta_2-\mu_\Delta\zeta_{j_0}
\right)
+
\mu_\Delta\sigma_\Delta
+
(\chi_\Delta-\chi_0)
-
(\mu_\Delta-\mu_0)m^0.
```

Then

```math
\boxed{
\operatorname{Clr}_\Delta
=
\operatorname{Clr}_0-\operatorname{Corr}_\Delta,
\qquad
\operatorname{Clr}_\Delta<0
\Longleftrightarrow
\operatorname{Corr}_\Delta>\operatorname{Clr}_0.
}
```

#### Proof

Because $X_{j_0}^0=m^0$,

```math
m^\Delta
=
X_{j_0}^\Delta-\sigma_\Delta
=
m^0+\zeta_{j_0}-\sigma_\Delta.
```

Substitute this identity and $X_2^\Delta=X_2^0+\zeta_2$ into

```math
\operatorname{Clr}_\Delta
=
\mu_\Delta m^\Delta-X_2^\Delta-\chi_\Delta,
```

then subtract the baseline identity

```math
\operatorname{Clr}_0
=
\mu_0m^0-X_2^0-\chi_0.
```

This gives the displayed decomposition. Grouping the non-$\operatorname{Clr}_0$ terms defines $\operatorname{Corr}_\Delta$, and rearrangement gives the equivalence. $\square$

### IA-R2.40 — Moving Two-Arc Green Kernel

**Status: Proved.**

In the positive-defect comparison of IA-R2.39, the full-cycle multiplier satisfies

```math
\frac{3^{u_\Delta}}{2^n}
=
\Lambda_{n,u_\Delta}^{-1}
<
1.
```

Write the flip-supported response source as

```math
\phi_k^\Delta
:=
\left(
w_k^\Delta-w_k^0
\right)
\left(
X_k^0+\frac12
\right).
```

Let

```math
\operatorname{Tr}_{j\to j'}^{\Delta}
```

denote the forward cyclic product of the positive-defect branch multipliers from physical phase $j$ to physical phase $j'$. For any target physical phase $j_\star$, the repointed Green contrast is

```math
\boxed{
\zeta_2-\mu_\Delta\zeta_{j_\star}
=
\frac1{1-\Lambda_{n,u_\Delta}^{-1}}
\sum_k
\operatorname{Ker}_\star(k)\phi_k^\Delta,
}
```

where

```math
\operatorname{Ker}_\star(k)
:=
\operatorname{Tr}_{k+1\to2}^{\Delta}
-
\mu_\Delta
\operatorname{Tr}_{k+1\to j_\star}^{\Delta}.
```

The cut phases $2$ and $j_\star$ split the cycle into two arcs. Put

```math
\tau_\star
:=
\operatorname{Tr}_{2\to j_\star}^{\Delta}.
```

If $k+1$ lies on the arc from $j_\star$ to $2$, then

```math
\boxed{
\operatorname{Ker}_\star(k)
=
\operatorname{Tr}_{k+1\to2}^{\Delta}
\left(
1-\mu_\Delta\tau_\star
\right).
}
```

If $k+1$ lies on the arc from $2$ to $j_\star$, then

```math
\boxed{
\operatorname{Ker}_\star(k)
=
\operatorname{Tr}_{k+1\to j_\star}^{\Delta}
\left(
\frac{\Lambda_{n,u_\Delta}^{-1}}{\tau_\star}
-\mu_\Delta
\right).
}
```

Thus $\operatorname{Ker}_\star(k)$ has constant sign on each arc.

#### Proof

The cyclic Green response gives

```math
\zeta_j
=
\frac1{1-\Lambda_{n,u_\Delta}^{-1}}
\sum_k
\operatorname{Tr}_{k+1\to j}^{\Delta}
\phi_k^\Delta.
```

The source at phase $k$ enters at $\zeta_{k+1}$, so arc membership is decided by the landing phase $k+1$. Subtracting $\mu_\Delta\zeta_{j_\star}$ from $\zeta_2$ gives the displayed kernel.

If $k+1$ lies on the arc from $j_\star$ to $2$, transport to $j_\star$ factors through $2$:

```math
\operatorname{Tr}_{k+1\to j_\star}^{\Delta}
=
\operatorname{Tr}_{k+1\to2}^{\Delta}
\tau_\star.
```

This gives the first factorization. If $k+1$ lies on the arc from $2$ to $j_\star$, then

```math
\operatorname{Tr}_{k+1\to2}^{\Delta}
=
\operatorname{Tr}_{k+1\to j_\star}^{\Delta}
\frac{\Lambda_{n,u_\Delta}^{-1}}{\tau_\star},
```

which gives the second. Every transport product is positive, so the sign on each arc is the sign of its scalar factor. $\square$

### IA-R2.41 — Two-Arc Factorization In The Good-Sign Regime

**Status: Proved conditional.**

Use the notation of IA-R2.40 and define the arc scalar

```math
b_\star
:=
\mu_\Delta\tau_\star.
```

The two arc-sign factors are

```math
1-b_\star,
\qquad
\mu_\Delta
\left(
\frac{\Lambda_{n,u_\Delta}^{-1}}{b_\star}-1
\right).
```

The good-sign condition

```math
\Lambda_{n,u_\Delta}^{-1}<b_\star<1
```

is exactly the sign pattern

```math
1-b_\star>0,
\qquad
\mu_\Delta
\left(
\frac{\Lambda_{n,u_\Delta}^{-1}}{b_\star}-1
\right)
<0.
```

Define the transported source masses

```math
\Sigma_I^\star
:=
\sum_{k+1\in(j_\star\to2)}
\operatorname{Tr}_{k+1\to2}^{\Delta}
\phi_k^\Delta,
```

```math
\Sigma_{II}^\star
:=
\sum_{k+1\in(2\to j_\star)}
\operatorname{Tr}_{k+1\to j_\star}^{\Delta}
\phi_k^\Delta,
\qquad
\Sigma_{II}^{-,\star}
:=
-\Sigma_{II}^\star.
```

If

```math
\Sigma_I^\star\ge0,
\qquad
\Sigma_{II}^{-,\star}\ge0,
```

then the repointed contrast has the positive two-mass factorization

```math
\boxed{
\begin{aligned}
(1-\Lambda_{n,u_\Delta}^{-1})
\left(
\zeta_2-\mu_\Delta\zeta_{j_\star}
\right)
={}&
(1-b_\star)\Sigma_I^\star
\\
&+
\mu_\Delta
\left(
1-\frac{\Lambda_{n,u_\Delta}^{-1}}{b_\star}
\right)
\Sigma_{II}^{-,\star}.
\end{aligned}
}
```

Let

```math
h^0(j)
:=
X_j^0-m^0
```

be the centered baseline height, and put

```math
\operatorname{Drift}_\Delta
:=
(\chi_\Delta-\chi_0)
-
(\mu_\Delta-\mu_0)m^0.
```

Under the same hypotheses, the exact arc-form sufficient closure inequality is

```math
\boxed{
\begin{aligned}
&(1-b_\star)\Sigma_I^\star
+
\mu_\Delta
\left(
1-\frac{\Lambda_{n,u_\Delta}^{-1}}{b_\star}
\right)
\Sigma_{II}^{-,\star}
\\
&\qquad>
(1-\Lambda_{n,u_\Delta}^{-1})
\left(
\operatorname{Clr}_0
+
\mu_\Delta h^0(j_\star)
-
\operatorname{Drift}_\Delta
\right).
\end{aligned}
}
```

#### Proof

IA-R2.40 gives the two scalar arc factors. Since $b_\star=\mu_\Delta\tau_\star$,

```math
\frac{\Lambda_{n,u_\Delta}^{-1}}{\tau_\star}
-\mu_\Delta
=
\mu_\Delta
\left(
\frac{\Lambda_{n,u_\Delta}^{-1}}{b_\star}-1
\right).
```

Thus $\Lambda_{n,u_\Delta}^{-1}<b_\star<1$ gives the displayed opposite-sign pattern. Split the IA-R2.40 kernel sum by arc, factor out the constant scalar on each arc, and substitute $\Sigma_{II}^{-,\star}=-\Sigma_{II}^\star$. This proves the positive two-mass identity.

The closure inequality is the exact repointed sufficient inequality obtained from IA-R2.39, multiplied by the positive factor $1-\Lambda_{n,u_\Delta}^{-1}$. $\square$

The theorem assumes the displayed signs of the transported source masses; it does not prove those signs from raw flip counts or from the good-sign condition alone.

### IA-R2.42 — Cycle-Facing Weighted-Support Budget

**Status: Proved conditional on the imported verified-basin conclusion.**

Put

```math
X_{\mathrm{known}}
:=
2^{71},
\qquad
\beta_{\mathrm{basin}}
:=
1
-
\frac{
X_{\mathrm{known}}
}{
m_{\mathrm{mech}}(n,u)
}.
```

If $w_L$ is the parity word reconstructed from the displayed canonical bridge, define its nonnegative root-competition loss by

```math
\Delta_{\mathrm{rot}}(L)
:=
\rho(L)-\rho_{\min}([w_L])
\ge
0.
```

For a hypothetical least-period nontrivial positive integer cycle,

```math
m_{\mathrm{mech}}(n,u)
\ge
X_{\mathrm{known}},
```

and its canonical bridge satisfies

```math
\boxed{
\sum_{t:L_t>0}\omega_t
\le
2\rho_{\mathrm{mech}}(n,u)
\beta_{\mathrm{basin}}.
}
```

Consequently,

```math
\boxed{
\#\{t:L_t>0\}
<
4
\left(
\sum_{t=0}^{u-1}
\Lambda_{n,u}^{t/u}
\right)
\beta_{\mathrm{basin}}.
}
```

In particular, for every $m\in\mathbb Z_{\ge0}$,

```math
4
\left(
\sum_{t=0}^{u-1}
\Lambda_{n,u}^{t/u}
\right)
\beta_{\mathrm{basin}}
\le
m+1
\quad\Longrightarrow\quad
\#\{t:L_t>0\}
\le
m.
```

Thus upper thresholds $1$, $2$, and $3$ respectively force empty support, support size at most one, and support size at most two.

#### Proof

The imported verified-basin theorem and the exact total-loss decomposition give

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
+
\Delta_{\mathrm{rot}}(L)
\le
D
\left(
m_{\mathrm{mech}}(n,u)
-
X_{\mathrm{known}}
\right)
=
\rho_{\mathrm{mech}}(n,u)
\beta_{\mathrm{basin}},
```

where the root-competition loss $\Delta_{\mathrm{rot}}(L)$ is nonnegative. Hence

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
\le
\rho_{\mathrm{mech}}(n,u)
\beta_{\mathrm{basin}}.
```

Every positive bridge coordinate contributes at least half its mechanical weight, so

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
\ge
\frac12
\sum_{t:L_t>0}\omega_t.
```

This proves the weighted-support bound. Finally,

```math
\omega_t
>
\frac12\,3^{u-1}
```

and the exact mechanical-weight sum obeys

```math
\rho_{\mathrm{mech}}(n,u)
\le
3^{u-1}
\sum_{t=0}^{u-1}
\Lambda_{n,u}^{t/u}.
```

Combining these inequalities gives the strict support-cardinality bound. The integer consequences follow immediately. $\square$

Empty support is incompatible with a nontrivial cycle by the established zero-bridge exclusion. The size-one and size-two support families are described by the exact low-rank bridge formulas; this theorem alone does not exclude them.

### IA-R2.43 — Global Phasewise Lift-Zero And Carry-Free Reduction

**Status: Proved for every hypothetical positive integer cycle with $n\ge505$.**

Work at the canonical maximum-walk root supplied by the canonical low-entry theorem and put

```math
B
:=
\left\lceil\frac n4\right\rceil.
```

Then every physical phase satisfies

```math
\boxed{
0<X_j=R_j<2^n,
\qquad
\upsilon_j=0,
\qquad
\kappa_j=0.
}
```

Consequently, every gap-compressed carry $\widehat\kappa_t$ vanishes. This is phasewise: no rerooting is required to locate a lift-zero representative on the final positive-cycle branch.

#### Proof

The canonical low-entry theorem gives the positive integer

```math
X_0<2^B,
```

so $X_0+1\le2^B$. For every $y\ge0$, the two accelerated branches obey

```math
T_0(y)+1
\le
\frac32(y+1),
\qquad
T_1(y)+1
=
\frac32(y+1).
```

The elementary comparison

```math
2^{\lceil n/4\rceil}
<
\left(
\frac43
\right)^n
```

holds for every $n\ge3$. Iteration from the canonical root therefore gives, for $0\le j<n$,

```math
X_j+1
\le
\left(
\frac32
\right)^j
(X_0+1)
\le
\left(
\frac32
\right)^n
2^B
<
2^n.
```

On the positive integral branch,

```math
X_j
=
R_j+2^n\upsilon_j,
\qquad
R_j\in[0,2^n),
\qquad
\upsilon_j\in\mathbb Z_{\ge0}.
```

Hence $\upsilon_j=0$ and $X_j=R_j$ at every phase. The exact lift recurrence

```math
2\upsilon_{j+1}
=
3^{w_j}\upsilon_j-\kappa_j
```

then forces $\kappa_j=0$, and every gap compression of the carry vector is zero. $\square$

This result does not force the canonical bridge $L$ to vanish. It removes positive phase lifts and signed carry cancellation from the final positive-cycle branch while leaving the bridge/Green, cylinder-contact, and Knight-arithmetic constraints intact.

### Current Family Boundary

IA-R2 establishes the exact legal bridge language, integral gap elimination, weighted-lattice gauge, Green layer-cake response, coprime Laurent and boundary realizations, noncoprime sheet derivative, all-row first-defect valuation, universal lift gap, same-row and positive-defect responses, representative carry transfer, reciprocal-cut and sliding-closure geometry, canonical-root and rooted-loss rigidity, exact boundary decoding, nested coarea geometry, low-height localization, singleton structure, and the proved lift/overflow walls.

These results do not make either signed sheet-boundary component positive, turn scalar divisibility into a legal integral repayment, reduce every bridge to bounded rank, supply the hypotheses of the conditional cycle-facing walls, or prove nonexistence of nontrivial positive integer cycles.

## IA-R3 — Integral Repayment And Noncoprime Sheets

### Definitions And Imported Foundations

Fix a positive-determinant row

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

Its mechanical increments are

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

For every rooted legal bridge $L$, let $w(L)$ be its reconstructed rooted binary word and put $\rho(L):=\rho(w(L))$.

Write

```math
d=\gcd(n,u)=\gcd(z,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
```

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_{\mathrm{red}}=\mathsf U-\mathsf V,
```

and

```math
D_{\mathrm{cof}}
:=
\frac{D}{D_{\mathrm{red}}}
=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}.
```

Choose $c,k\in\mathbb Z$ with $cu_0+kz_0=1$. The twisted sheet Knight ring, transfer factor, and outer sheet transfer are

```math
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]
\big/
(S^d-1,\;Y^{u_0}-2S^k),
```

```math
f_d:=2S^cY^{z_0}-3,
\qquad
(\mathsf A_d^{\mathrm{out}}\mathbf r)_s
:=
\mathsf U r_{s+1}-\mathsf V r_s.
```

The ring is free of rank $du_0=u$ over $\mathbb Z$, hence torsion-free. Put

```math
W_{\mathrm{in}}
:=
\sum_{r=0}^{u_0-1}
3^{u_0-1-r}(2S^cY^{z_0})^r,
```

```math
W_{\mathrm{out}}
:=
\sum_{\ell=0}^{d-1}
(\mathsf U S)^\ell\mathsf V^{d-1-\ell},
\qquad
W:=W_{\mathrm{in}}W_{\mathrm{out}}.
```

For the coprime repayment interface, use

```math
P_2(X):=X^u-2,
\qquad
P_3(X):=X^n-3,
\qquad
f_1(X):=2X^z-3,
```

```math
W^{(2)}
:=
\sum_{r=0}^{u-1}3^{u-1-r}(2X^z)^r.
```

Let $\gamma\in\mathbb Z/D\mathbb Z$ be the canonical Knight unit satisfying $\gamma^u=2$ and $\gamma^n=3$.

For a source polynomial $Q$ of degree less than $u$, define

```math
\beta_Q^{(2)}
:=
\frac1D[QW^{(2)}]_{P_2},
\qquad
\boldsymbol\beta^{(2)}[Q]_r
:=
[X^r]\beta_Q^{(2)}.
```

The following proved results are imported at their exact scopes.

- `IA-R1` supplies the Smith form and cyclic quotient $\mathscr K_d/(f_d)\cong\mathbb Z/D\mathbb Z$ and, for $d=1$, the coprime quotient criterion.
- `IA-R2` supplies the exact legal bridge language, sheet boundary complex, Green response, coarea decomposition, and the concatenated reduced-block derivative identity.
- `CBR-R2`--`CBR-R3` supply, on coprime positive-$D$ rows, the canonical Knight boundary $Q_L^{\mathrm K}$, dense profile $\mathcal V_L$, legality, layer decomposition, and boundary norm bounds used below.
- `RBN-R7` supplies the exact coprime integral repayment quotient and content test. Its use below is always restricted to coprime positive-$D$ rows.
- The external positive-cycle basin through $2^{71}$ and Laurent's two-logarithm estimate are imported only where explicitly stated.

For the sheet statements, let $\boldsymbol\delta=(\delta_s)_{s\in\mathbb Z/d\mathbb Z}\in\mathbb Z^d$ and define the orientation-fixed cofactor functional

```math
\Theta(\boldsymbol\delta)
:=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}\delta_s.
```

When reduced legal blocks occur, they are rooted endpoint-marked paths

```math
L^{[s]}
=
(L_t^{[s]})_{0\le t\le u_0},
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0,
```

and every cyclic sum uses only $0\le t<u_0$. Put

```math
\omega_t^{(0)}
:=
2^{t+\lfloor tz_0/u_0\rfloor}3^{u_0-1-t},
```

while the full-row mechanical weight is

```math
\omega_t
:=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
:=
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}
\left(1-2^{-L_t^{[s]}}\right),
```

and

```math
\chi_{\mathrm{sh}}(L^{[s]})
:=
\left[
\mathsf U^{-1}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
\right]_{D_{\mathrm{red}}}.
```

Individual reduced blocks are never rerooted or reversed.

### IA-R3.0 — Master Integral Repayment And Noncoprime-Sheet Theorem

**Status: Proved.** Statements invoking the verified $2^{71}$ basin are `Proved conditional` on that imported finite verification. All other components have the hypotheses displayed beside them.

#### Integral Inner–Outer Repayment

The integral cofactors satisfy

```math
\boxed{
f_dW_{\mathrm{in}}=\mathsf U S-\mathsf V,
\qquad
(\mathsf U S-\mathsf V)W_{\mathrm{out}}=D,
\qquad
f_dW=D.}
\tag{IA-R3.1}
```

Consequently, for $V\in\mathscr K_d$,

```math
\boxed{
f_dU=V\text{ for some }U\in\mathscr K_d
\iff
WV\in D\mathscr K_d,
\qquad
U=WV/D.}
\tag{IA-R3.2}
```

Repayment is equivalent to compatible repayment of both sheet-boundary components:

```math
\boxed{
f_dU=V
\iff
\begin{cases}
f_dB_Y=(Y-1)V,\\
f_dB_S=(S-1)V,
\end{cases}
\qquad
U=J_YB_Y-2J_SB_S,}
\tag{IA-R3.3}
```

where

```math
J_Y=1+Y+\cdots+Y^{u_0-1},
\qquad
J_S=\frac{S^k-1}{S-1},
```

and $J_Y(Y-1)-2J_S(S-1)=1$ in $\mathscr K_d$.

The outer sheet quotient has the exact cyclic extension

```math
\boxed{
0
\longrightarrow
\mathbb Z/D_{\mathrm{cof}}\mathbb Z
\longrightarrow
\mathbb Z/D\mathbb Z
\longrightarrow
\mathbb Z/D_{\mathrm{red}}\mathbb Z
\longrightarrow0,}
\tag{IA-R3.4}
```

which splits exactly when

```math
\boxed{
\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
=
\gcd(D_{\mathrm{red}},d)
=1.}
\tag{IA-R3.5}
```

When $d=1$, for every $Q\in\mathbb Z[X]_{<u}$,

```math
\boxed{
Q(\gamma)\equiv0\pmod D
\iff
\beta_Q^{(2)}\in\mathbb Z[X]_{<u}
\text{ and }
Q=f_1\beta_Q^{(2)}
\text{ in }\mathbb Z[X]/(P_2),}
\tag{IA-R3.6}
```

and the quotient is unique, with

```math
\boxed{
D\beta_Q^{(2)}=[QW^{(2)}]_{P_2}.}
\tag{IA-R3.7}
```

#### Integral Sheet Potentials, Work, And Decoder

For every integral defect vector,

```math
\boxed{
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
\iff
\boldsymbol\delta
=
q\mathbf1+\mathsf A_d^{\mathrm{out}}\mathbf r
\quad
(q\in\mathbb Z,\ \mathbf r\in\mathbb Z^d).}
\tag{IA-R3.8}
```

The only ambiguity is

```math
(q,\mathbf r)
\sim
(q-D_{\mathrm{red}}m,\mathbf r+m\mathbf1),
\qquad m\in\mathbb Z.
```

Thus the anchored and minimum-normalized representatives $\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)$ and $\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta)$ have the common cyclic gradient

```math
\mathbf c^{\mathrm{sh}}(\boldsymbol\delta)
:=
\nabla\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)
=
\nabla\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta).
```

Every potential representative satisfies

```math
\boxed{
\langle\boldsymbol\delta,\nabla\mathbf r\rangle
=
\frac{\mathsf U+\mathsf V}{2}
\|\nabla\mathbf r\|_2^2.}
\tag{IA-R3.9}
```

If $\mathbf r$ is nonconstant, then

```math
\boxed{
\operatorname{osc}(\boldsymbol\delta)
\ge
\mathsf U+\mathsf V.}
\tag{IA-R3.10}
```

Equality holds exactly when a gauge shift makes $\mathbf r=\mathbf1_A$ for a nonempty proper cyclic sheet set $A$; the nonconstant defect values are $\mathsf U$ at entrances, $D_{\mathrm{red}}$ inside, $-\mathsf V$ at exits, and $0$ outside.

In the concatenated legal-block domain of `IA-R2`, put

```math
M:=\operatorname{ht}(L),
```

and

```math
B_s:=-2^M(\delta_{s+1}-\delta_s).
```

Let $S$ also denote the forward cyclic shift on sheet vectors:

```math
(S\mathbf r)_s:=r_{s+1}.
```

Then

```math
\boxed{
\mathbf B
=
-2^M\mathsf A_d^{\mathrm{out}}\nabla\mathbf r,
\qquad
\langle S\mathbf r,\mathbf B\rangle
=
2^{M-1}(\mathsf U+\mathsf V)
\|\nabla\mathbf r\|_2^2.}
\tag{IA-R3.11}
```

If $\mathbf r$ is nonconstant, an integral superlevel set contains a cyclic component $[a,b)$ with

```math
\boxed{
\delta_{a-1}-\delta_{b-1}
\ge
\mathsf U+\mathsf V.}
\tag{IA-R3.12}
```

For blocks of height at most $H$, define

```math
\mathcal M_0:=\sum_{t=0}^{u_0-1}\omega_t^{(0)},
\qquad
B_H:=(1-2^{-H})\mathcal M_0,
\qquad
C_H^{\mathrm{sh}}:=\left\lfloor B_H/\mathsf U\right\rfloor.
```

Every cofactor-admissible legal loss vector satisfies

```math
\boxed{
|c_s^{\mathrm{sh}}(\boldsymbol\delta)|
\le C_H^{\mathrm{sh}}
<u_0/3.}
\tag{IA-R3.13}
```

Assume $4C_H^{\mathrm{sh}}<D_{\mathrm{red}}$ and put

```math
h_s
:=
\operatorname{cent}_{D_{\mathrm{red}}}
\left(
\chi_{\mathrm{sh}}(L^{[s]})
-
\chi_{\mathrm{sh}}(L^{[0]})
\right).
```

Cofactor closure is equivalent to the exact decoded carries

```math
\boxed{
d\mid\sum_sh_s,
\quad
c_0^{\mathrm{sh}}=-\frac1d\sum_sh_s,
\quad
c_s^{\mathrm{sh}}=c_0^{\mathrm{sh}}+h_s,
\quad
|c_s^{\mathrm{sh}}|\le C_H^{\mathrm{sh}},}
\tag{IA-R3.14}
```

the anchored potential integration

```math
\boxed{
r_0=0,
\qquad
r_{s+1}=r_s+c_s^{\mathrm{sh}},
\qquad
r_d=0,}
\tag{IA-R3.15}
```

and constancy in $s$ of

```math
\boxed{
q_s
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
-
(\mathsf U r_{s+1}-\mathsf V r_s).}
\tag{IA-R3.16}
```

Let $w^{[s]}:=w(L^{[s]})$ be the rooted binary reduced block reconstructed from the rooted bridge $L^{[s]}$, and abbreviate its least cylinder pair by

```math
\operatorname{ent}_s:=\operatorname{ent}(w^{[s]}),
\qquad
\operatorname{end}_s:=\operatorname{end}(w^{[s]}),
```

and put $\tau_s:=\operatorname{end}_s-\operatorname{ent}_s$. Then

```math
\boxed{
\chi_{\mathrm{sh}}(L^{[s]})
-
\chi_{\mathrm{sh}}(L^{[s']})
\equiv
\tau_{s'}-\tau_s
\pmod{D_{\mathrm{red}}}.}
\tag{IA-R3.17}
```

#### Integral Seams And Legal Consequences

Write every integral lift of a least cylinder pair uniquely as

```math
\widehat R_s
=
\operatorname{ent}_s+\mathsf U k_s,
\qquad
\widehat H_s
=
\operatorname{end}_s+\mathsf V k_s.
```

The cofactor class vanishes exactly when some $a\in\mathbb Z$ gives constant seams

```math
\boxed{
\widehat H_s-\widehat R_{s+1}=a
\qquad(s\bmod d).}
\tag{IA-R3.18}
```

A common lift shift changes $a$ by $-D_{\mathrm{red}}m$. The full integral obstruction vanishes exactly when

```math
\boxed{
a\equiv0\pmod{D_{\mathrm{red}}},}
\tag{IA-R3.19}
```

in which case a common gauge gives exact cyclic gluing $\widehat H_s=\widehat R_{s+1}$.

For `IA-R3.20`--`IA-R3.23`, assume $z_0<u_0$. Every maximum-rooted legal reduced block begins with parity bits `11`; therefore

```math
\boxed{
\operatorname{ent}_s\equiv3\pmod4,
\qquad
\widehat R_s-\widehat R_{s+1}\in4\mathbb Z.}
\tag{IA-R3.20}
```

For a cofactor-closed tuple this gives

```math
\boxed{
\begin{array}{ll}
\text{either}
&
L^{[0]}=\cdots=L^{[d-1]}
\text{ and the concatenated word is a proper power},\\[1mm]
\text{or}
&
\operatorname{osc}(\boldsymbol\delta)
\ge4(\mathsf U+\mathsf V).
\end{array}}
\tag{IA-R3.21}
```

Every height-$H$ legal reduced bridge satisfies

```math
L_t^{[s]}
\le
\min\left\{
H,
\left\lfloor\frac{tz_0}{u_0}\right\rfloor
\right\},
```

so the exact legal loss envelope is

```math
\boxed{
B_H^{\mathrm{leg}}
:=
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}
\left(
1-
2^{-\min\{H,\lfloor tz_0/u_0\rfloor\}}
\right).}
\tag{IA-R3.22}
```

Hence

```math
\boxed{
B_H^{\mathrm{leg}}<4(\mathsf U+\mathsf V)
\Longrightarrow
\text{no least-period noncoprime integer-admissible bridge of height }\le H.}
\tag{IA-R3.23}
```

Exact formula evaluation on the reduced closest positive rows gives first survivors $(78,49)$ for $H=2$, $(73,46)$ for $H=3$, and $(65,41)$ for $H=4$ or unrestricted height. At $(78,49)$ the sheet-carry alphabet is $\{-4,0,4\}$.

Under full positive integral gluing,

```math
\boxed{
\max_s k_s
\le
\left\lfloor\frac{\mathsf V-1}{D_{\mathrm{red}}}\right\rfloor,
\qquad
\widehat R_s
<
\frac{\mathsf U^2}{D_{\mathrm{red}}}.}
\tag{IA-R3.24}
```

Conditional on the imported verified basin through $2^{71}$,

```math
\boxed{
\frac{\mathsf U^2}{D_{\mathrm{red}}}\le2^{71}
\Longrightarrow
\text{no nontrivial positive cycle on the reduced row}.}
\tag{IA-R3.25}
```

The first reduced closest row where this ceiling exceeds that basin is $(65,41)$, with $\log_2(\mathsf U^2/D_{\mathrm{red}})=71.4551448\ldots$.

If distinct legal blocks first differ at temporal phase $t$, then

```math
\boxed{
v_2
\left(
\operatorname{ent}_s
-
\operatorname{ent}_{s'}
\right)
=
\left\lfloor\frac{tn_0}{u_0}\right\rfloor
-
\max\{L_t^{[s]},L_t^{[s']}\}.}
\tag{IA-R3.26}
```

Adjacent distinct height-$H$ blocks in a constant-seam tuple obey

```math
\boxed{
t
<
\frac{u_0}{n_0}
\left(
H+\log_2\frac{u_0}{3}+1
\right).}
\tag{IA-R3.27}
```

Under full gluing, the finite states $(L^{[s]},k_s)$ satisfy

```math
\boxed{
\operatorname{end}_s+\mathsf V k_s
=
\operatorname{ent}_{s+1}+\mathsf U k_{s+1},
\qquad
k_{s+1}
=
\left\lfloor
\frac{\operatorname{end}_s+\mathsf V k_s}{\mathsf U}
\right\rfloor.}
\tag{IA-R3.28}
```

The next entrance residue modulo $\mathsf U$ is forced, and cylinder uniqueness makes this a deterministic finite partial map. This statement does not exclude nontrivial directed cycles in that map.

#### Universal Cofactor And Cyclotomic Gates

Let $\rho_{\mathrm{mech}}(n,u)$ be the rooted mechanical translation numerator. Then

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
:=
\rho_{\mathrm{mech}}(n,u)-\rho(L)
\in\mathbb Z_{\ge0}.
```

The factorization $\rho_{\mathrm{mech}}(n,u) =D_{\mathrm{cof}}\rho_{\mathrm{mech}}(n_0,u_0)$ gives

```math
\boxed{
D\mid\rho(L)
\Longrightarrow
D_{\mathrm{cof}}
\mid
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u).}
\tag{IA-R3.29}
```

For a legal singleton bridge $e_t$, $\Delta_{\mathrm{mech}}^{\mathrm{root}}(e_t;n,u)=\omega_t/2$. Since $D_{\mathrm{cof}}>1$ and $\gcd(D_{\mathrm{cof}},6)=1$,

```math
\boxed{
d>1
\Longrightarrow
D\nmid\rho(e_t)
\quad\text{for every legal singleton }e_t.}
\tag{IA-R3.30}
```

On the concatenated reduced-block domain, let $K$ be any legal reduced bridge for which $K+e_t$ is legal. Form $L$ by using $K+e_t$ in the sheets of a nonempty proper set $E\subsetneq\{0,\ldots,d-1\}$ and $K$ elsewhere. With

```math
\delta
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(K+e_t)
-
\Delta_{\mathrm{mech}}^{\mathrm{root}}(K)
=
\omega_t^{(0)}2^{-K_t-1},
```

one has

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
D_{\mathrm{cof}}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(K)
+
\delta
\sum_{s\in E}
\mathsf U^s\mathsf V^{d-1-s},
\qquad
D_{\mathrm{cof}}
\nmid
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u).}
\tag{IA-R3.31}
```

Thus $D\nmid\rho(L)$. The repeated background and number of defective sheets are unrestricted; the proper-subset and common-unit-defect hypotheses are essential.

For the canonical inverse-power sheet defect

```math
\delta^{\mathrm{sh}}(S)
:=
\sum_{s=0}^{d-1}\delta_sS^{-s},
```

use its ordinary polynomial reversal $S^{d-1}\delta^{\mathrm{sh}}(S)$. Write

```math
\Phi_e(\mathsf U,\mathsf V)
:=
\mathsf V^{\varphi(e)}\Phi_e(\mathsf U/\mathsf V).
```

Cofactor closure implies, for every $e\mid d$ with $e>1$,

```math
\boxed{
\Phi_e(\mathsf U,\mathsf V)
\mid
\operatorname{Res}_S
\left(
S^{d-1}\delta^{\mathrm{sh}}(S),\Phi_e(S)
\right).}
\tag{IA-R3.32}
```

If exactly two defect coefficients $\delta_i,\delta_j$ are nonzero units modulo $D_{\mathrm{cof}}$, with $i<j$ and $q=d/\gcd(d,j-i)$, then closure also implies

```math
\boxed{
D_{\mathrm{cof}}
\mid
\delta_j^q-(-1)^q\delta_i^q.}
\tag{IA-R3.33}
```

These are necessary gates only. A zero component resultant is an exact cyclotomic cancellation pattern, and divisibility of a nonzero resultant is not sufficient for legal admissibility.

#### Proof Of IA-R3.0

The two geometric-series identities in `IA-R3.1` are direct telescoping. If $f_dU=V$, then $WV=DU$. Conversely, $WV=DZ$ implies $D(V-f_dZ)=0$; torsion-freeness of $\mathscr K_d$ proves `IA-R3.2`. Commutativity gives the forward boundary repayment, while injectivity of multiplication by $f_d$, the curl-free relation, and the displayed Bézout identity reconstruct $U$, proving `IA-R3.3`.

Augmentation $S\mapsto1$ in the outer sheet circuit has cyclic kernel of order $D_{\mathrm{cof}}$ and cyclic target of order $D_{\mathrm{red}}$. This proves `IA-R3.4`; the cyclic extension splits precisely when the two orders are coprime, and $D_{\mathrm{cof}}\equiv d\mathsf V^{d-1}\pmod{D_{\mathrm{red}}}$ proves `IA-R3.5`. The coprime quotient theorem and `IA-R3.1` at $d=1$ prove `IA-R3.6`--`IA-R3.7`.

Solving the outer cyclic recurrence and imposing closure yields `IA-R3.8` and its gauge ambiguity. Expanding $\langle\mathsf A_d^{\mathrm{out}}\mathbf r,\nabla\mathbf r\rangle$ cyclically gives `IA-R3.9`. Integer coarea yields the oscillation bound, its equality case, and the chord `IA-R3.10`--`IA-R3.12`; the sheet derivative from `IA-R2` and cyclic summation by parts give `IA-R3.11`. The legal loss envelope bounds the weighted averages, giving `IA-R3.13`. Reduction modulo $D_{\mathrm{red}}$, centered lifting under $4C_H^{\mathrm{sh}}<D_{\mathrm{red}}$, zero-sum integration, and the constant-intercept test prove `IA-R3.14`--`IA-R3.17`.

The potential equations translate in both directions to constant seams. A common lift absorbs the seam exactly modulo $D_{\mathrm{red}}$, proving `IA-R3.18`--`IA-R3.19`. Legality forces initial bits `11` when $z_0<u_0$; reduction modulo four, followed by `IA-R3.9`, proves `IA-R3.20`--`IA-R3.21`. Coordinatewise monotonicity proves the exact envelope and exclusion `IA-R3.22`--`IA-R3.23`. A maximal-lift seam gives `IA-R3.24`; the imported basin gives `IA-R3.25`. Cylinder uniqueness at the first differing bit proves `IA-R3.26`, the carry bound yields `IA-R3.27`, and Euclidean division plus cylinder uniqueness proves `IA-R3.28`.

Finally, split the mechanical sum into $d$ reduced periods to obtain `IA-R3.29`. The singleton loss is a $2$-$3$ monomial and the cofactor is coprime to six, proving `IA-R3.30`. In `IA-R3.31`, the proper geometric subsum is strictly between $0$ and $D_{\mathrm{cof}}$ and $\delta$ is a unit modulo the cofactor. Factoring $D_{\mathrm{cof}}$ into homogeneous cyclotomic factors and applying the resultant Bézout identity proves `IA-R3.32`; the order of $S^{j-i}$ proves `IA-R3.33`.

### IA-R3.34 — Legal Reduced-Block Loss And Fourier Congruence

Source code: `CRF-R48`.

**Status: Proved** for concatenated endpoint-zero legal reduced bridges on a noncoprime row.

Let $d>1$ and concatenate arbitrary rooted legal reduced blocks by

```math
L_{su_0+t}:=L_t^{[s]}.
```

Then $L$ is legal, and

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}
\Delta_{\mathrm{mech}}^{\mathrm{root}}
(L^{[s]};n_0,u_0).}
```

Fix a baseline reduced bridge $K$ and put

```math
\delta_s
:=
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
-
\Delta_{\mathrm{mech}}^{\mathrm{root}}(K),
\qquad
\vartheta:=\mathsf U\mathsf V^{-1}
\pmod{D_{\mathrm{cof}}}.
```

Equivalently, the canonical inverse-power sheet polynomial satisfies

```math
\delta^{\mathrm{sh}}(\mathsf V/\mathsf U)
=
\sum_{s=0}^{d-1}\vartheta^s\delta_s
\pmod{D_{\mathrm{cof}}}.
```

Then

```math
\boxed{
D_{\mathrm{cof}}
\mid
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
\iff
\sum_{s=0}^{d-1}\vartheta^s\delta_s
\equiv0\pmod{D_{\mathrm{cof}}}.}
```

Indeed,

```math
\left\lfloor
\frac{(su_0+t)z}{u}
\right\rfloor
=
sz_0+
\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
```

so the full weight is $\mathsf U^s\mathsf V^{d-1-s}\omega_t^{(0)}$. Endpoint zeros preserve legality at each block junction. Splitting the sum proves the decomposition; subtracting the baseline contribution and dividing by the unit $\mathsf V^{d-1}$ proves the Fourier congruence.

### IA-R3.35 — Positive Primitive Repayment And Exact Orbit Recovery

Source code: `CBR-R4`.

**Status: Proved** under the coprime positive-$D$ `CBR-R2` row hypotheses. Orbit recovery assumes integer admissibility; full support additionally assumes that the word is written with least period.

Let $M=\operatorname{ht}(L)$ and

```math
\mathcal V_L(X)
=
\sum_{r=0}^{u-1}v_r(L)X^{u-1-r},
\qquad
v_r(L)=2^{M-L_r^{\mathrm K}}.
```

Here $r_t=[tz]_u$ is the Knight rank of temporal phase $t$.

The canonical boundary identity is

```math
Q_L^{\mathrm K}
=
(X-1)\mathcal V_L-2^MP_2.
```

Therefore $Q_L^{\mathrm K}$ is admissible exactly when $\mathcal V_L$ is, they have the same common factor with $P_2$ over every residue field, and

```math
\operatorname{Res}_2(Q_L^{\mathrm K})
=
\pm\operatorname{Res}_2(\mathcal V_L).
```

Under admissibility, $\beta_{\mathcal V_L}^{(2)}$ is coefficientwise positive and primitive. If

```math
\beta_{\mathcal V_L}^{(2)}
=
\sum_{r=0}^{u-1}
\boldsymbol\beta^{(2)}[\mathcal V_L]_rX^r,
\qquad
\eta_t
:=
\boldsymbol\beta^{(2)}[\mathcal V_L]_{u-1-r_t},
```

then

```math
2^{1+a_t}\eta_{t+1}-3\eta_t=2^{M-L_t},
\qquad
v_2(\eta_t)=M-L_t.
```

Thus $x_t:=\eta_t/2^{M-L_t}$ is a positive odd integer satisfying

```math
2^{g_t+1}x_{t+1}-3x_t=1,
\qquad
g_t=a_t+L_t-L_{t+1},
```

and is exactly the odd-phase orbit represented by $L$. Moreover,

```math
\beta_{Q_L^{\mathrm K}}^{(2)}
=
(X-1)\beta_{\mathcal V_L}^{(2)}
```

in $\mathbb Z[X]/(P_2)$. If the word has least period, every one of the $u$ coefficients of $\beta_{Q_L^{\mathrm K}}^{(2)}$ is nonzero.

The exact resultant quotient can be computed from either repayment representative:

```math
\boxed{
\operatorname{Res}_2(Q_L^{\mathrm K})
=
\pm D\operatorname{Res}_2
\left(\beta_{Q_L^{\mathrm K}}^{(2)}\right)
=
\pm D\operatorname{Res}_2
\left(\beta_{\mathcal V_L}^{(2)}\right).}
```

The two representatives have the same common factor with $P_2$ over every residue field.

For the proof, $X-1$ is a unit modulo $P_2$, since $(X-1)(1+\cdots+X^{u-1})\equiv1$. Positivity follows from the positive coefficients of $\mathcal V_L$ and $W^{(2)}$; primitivity follows from a maximum-height coefficient $v_r=1$. Backward propagation from such a phase in the coefficient recurrence proves the exact valuations. A zero internal boundary coefficient would repeat both a height and an odd orbit coordinate, contradicting least period; the wrapped coefficient is nonzero by its unequal dyadic valuations.

### IA-R3.36 — All-Gap Packing And Plateau-Rank Complexity

Source code: `CBR-R5`.

**Status: Proved** for least-period integer-admissible legal bridges under the coprime positive-$D$ `CBR-R2` hypotheses. The final cycle-sequence corollary additionally imports Laurent's estimate.

Write the source and repayment coefficients in temporal Knight order as

```math
q_t=[X^{r_t}]Q_L^{\mathrm K},
\qquad
\beta_t=
\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]_{r_t}.
```

Put

```math
M:=\operatorname{ht}(L),
\qquad
K:=\operatorname{plat}_{\mathrm K}(L).
```

They obey

```math
q_{t+1}=2^{1+a_t}\beta_t-3\beta_{t+1}.
```

Across $\ell$ consecutive zero sources,

```math
3^\ell\mid\beta_t,
\qquad
|\beta_t|\ge3^\ell.
```

The $K$ nonzero source positions divide the cycle into gaps of lengths $m_1,\ldots,m_K$, with $\sum_i m_i=u$. For every real $p\ge1$,

```math
\boxed{
\|\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]\|_p^p
\ge
\sum_{i=1}^K\frac{3^{pm_i}-1}{3^p-1}
\ge
\frac{K}{3^p-1}
\left(3^{pu/K}-1\right).}
```

In particular, with $\delta_{\mathrm{row}}:=D/2^n$,

```math
3^{\lceil u/K\rceil-1}
<
\frac{2}{3\delta_{\mathrm{row}}}
\|Q_L^{\mathrm K}\|_1
\le
\frac{2K\|Q_L^{\mathrm K}\|_\infty}
{3\delta_{\mathrm{row}}},
```

and the `CBR-R3` envelope gives

```math
3^{\lceil u/K\rceil-1}
<
\frac{2}{3\delta_{\mathrm{row}}}
\left((K+1)2^M-K\right)
\le
\frac{2}{3\delta_{\mathrm{row}}}
\left((K+1)2^{K-2}-K\right).
```

For any sequence with $u_j\to\infty$ and $\log(1/\delta_{\mathrm{row},j})=o(\sqrt{u_j})$,

```math
K_j
\ge
\left(\sqrt{\log_2 3}-o(1)\right)\sqrt{u_j}.
```

For a sequence of hypothetical nontrivial positive integer cycles, Laurent's Corollary 2 with $m=10$ and $C_2(10)=25.2$ gives, with $\mathcal L_j=n_j\log2-u_j\log3$ and $c=1+2/\log3$,

```math
\log\mathcal L_j
\ge
-25.2\log3
\left[
\max\{\log(cu_j)+0.38,10\}
\right]^2.
```

It follows that $\log(1/\delta_{\mathrm{row},j})=O((\log u_j)^2) =o(\sqrt{u_j})$ and therefore

```math
K_j
\ge
\left(\sqrt{\log_2 3}-o(1)\right)\sqrt{u_j}.
```

The recurrence iterated across a zero gap proves the divisibility. Full support from `IA-R3.35` makes the divisible endpoint nonzero. Summing the resulting geometric lower bounds and applying convexity proves the norm packing. The Green cofactor formula bounds the largest repayment coefficient by $2\|Q_L^{\mathrm K}\|_1/(3\delta_{\mathrm{row}})$; the longest gap and the boundary envelope give the finite inequalities. Taking logarithms yields the sequence bound. This is not a statement about an isolated row with unquantified asymptotics.

### IA-R3.37 — Constant-Coefficient Repayment Energy

Source code: `CBR-R6`.

**Status: Proved** for every integer-admissible canonical boundary polynomial under the coprime positive-$D$ `CBR-R2` hypotheses.

Put

```math
\alpha:=2^{1/u},
\qquad
\mathfrak a:=2^{n/u},
\qquad
\bar q_t:=\alpha^{r_t}q_t,
\qquad
\bar\beta_t:=\alpha^{r_t}\beta_t.
```

Then

```math
\bar q_{t+1}
=
\mathfrak a\bar\beta_t-3\bar\beta_{t+1}.
```

The Fourier eigenvalues are, up to phase,

```math
\lambda_k=\mathfrak a-3e^{2\pi ik/u},
\qquad
|\lambda_k|^2
=
(\mathfrak a-3)^2
+
12\mathfrak a\sin^2(\pi k/u).
```

Hence the exact energy and boundary-work identities are

```math
\boxed{
\sum_t\bar q_t^2
=
(\mathfrak a-3)^2\sum_t\bar\beta_t^2
+
3\mathfrak a
\sum_t(\bar\beta_{t+1}-\bar\beta_t)^2,}
```

```math
\boxed{
\sum_t\bar q_{t+1}\bar\beta_t
=
(\mathfrak a-3)\sum_t\bar\beta_t^2
+
\frac32
\sum_t(\bar\beta_{t+1}-\bar\beta_t)^2.}
```

Since $\bar q$ has exactly $\operatorname{plat}_{\mathrm K}(L)$ nonzero terms, at least one boundary term is at least the second displayed total divided by $\operatorname{plat}_{\mathrm K}(L)$.

The identity $\alpha^{r_{t+1}}2^{1+a_t}=\mathfrak a\alpha^{r_t}$ removes the floor fluctuation. Fourier diagonalization proves the energy. Multiplication by $\bar\beta_t$, cyclic summation, and

```math
\sum_t\bar\beta_t(\bar\beta_t-\bar\beta_{t+1})
=
\frac12\sum_t(\bar\beta_{t+1}-\bar\beta_t)^2
```

prove the work identity and its localized average consequence.

### IA-R3.38 — Folded Two-Wall Repayment

Source code: `RBN-R12a`.

**Status: Proved** on coprime positive-$D$ rows with $z<u$, for an integrally repayable source $Q$; the sign restrictions additionally assume that $Q$ is a cap polynomial and use its positivity on the positive real axis.

Put $m=u-z$ and split the unique dyadic repayment quotient as

```math
\beta_Q^{(2)}=\beta_0+X^m\beta_1,
\qquad
\deg\beta_0<m,
\qquad
\deg\beta_1<z.
```

Then

```math
\boxed{
Q=(2X^z-3)\beta_0+(4-3X^{u-z})\beta_1.}
```

Moreover,

```math
\operatorname{Res}(2X^z-3,4-3X^{u-z})=\pm D,
```

and the associated rank-$u$ two-wall map has Smith form $\operatorname{diag}(1,\ldots,1,D)$.

For a cap source $Q_J^{\mathrm K}$, put

```math
\alpha_{\mathrm{wall}}:=(3/2)^{1/z},
\qquad
\beta_{\mathrm{wall}}:=(4/3)^{1/(u-z)}.
```

Then $D>0$ is equivalent to $\alpha_{\mathrm{wall}}<\beta_{\mathrm{wall}}$, and

```math
\beta_1(\alpha_{\mathrm{wall}})>0,
\qquad
\beta_0(\beta_{\mathrm{wall}})>0.
```

Comparing wrapped coefficients in $Q=f_1\beta_Q^{(2)}$ gives the folded identity. The binomial resultant and the cyclic cokernel give the Smith form. Cap positivity follows directly from its interval representation for $0<x\le1$ and from its reciprocal representation for $x\ge1$; evaluation at the two positive wall roots proves the signs.

### IA-R3.39 — Reciprocal Positive Cap Representatives

Source code: `RBN-R12b`.

**Status: Proved** for every admissible cap $J$ on a coprime positive-$D$ row.

Let $B=1+\max J$ and use the canonical reciprocal boundary

```math
\widetilde Q_J^{\mathrm K}(X)
=
1-(1-X)\sum_{r\in J}X^r.
```

For $y=\gamma^{-1}$ in the finite row quotient, admissibility gives

```math
(1-y)\sum_{r\in J}y^r=1,
```

```math
\sum_{r\in J}y^r
=
2\sum_{r=0}^{u-1}y^r,
\qquad
2\sum_{r\in J}y^r
=
3\sum_{r=0}^{n-1}y^r.
```

Define the positive-coefficient polynomials

```math
H_{2,J}
:=
2\sum_{r=0}^{u-1}X^r-\sum_{r\in J}X^r,
```

```math
H_{3,J}
:=
3\sum_{r=0}^{n-1}X^r-2\sum_{r\in J}X^r.
```

Then

```math
\widetilde Q_J^{\mathrm K}
=(1-X)H_{2,J}+(2X^u-1),
```

```math
2\widetilde Q_J^{\mathrm K}
=(1-X)H_{3,J}+(3X^n-1),
```

and

```math
\boxed{
2^{u-B}|\operatorname{Res}_2(Q_J^{\mathrm K})|
=
|\operatorname{Res}(2X^u-1,H_{2,J})|,}
```

```math
\boxed{
2^{n-1}3^{n-B}|\operatorname{Res}_3(Q_J^{\mathrm K})|
=
|\operatorname{Res}(3X^n-1,H_{3,J})|.}
```

The geometric identities use $y^u=1/2$, $y^n=1/3$, and the fact that $1-y$ is a unit at every prime dividing $D$. The polynomial identities are their cleared forms. Reciprocal-root substitution in the resultant products gives the exact powers of $2$ and $3$.

### IA-R3.40 — Reduced Folded-Operator Cokernel Boundary

Source code: `RBN-R12d`.

**Status: Proved** for every noncoprime positive-$D$ row.

Multiplication by the explicit polynomial $2X^z-3$ on $\mathbb Z[X]/(P_2)$ preserves the decomposition by exponent classes modulo $d$. On each class it is the reduced coprime operator. Therefore

```math
\boxed{
\operatorname{coker}(m_{2X^z-3})
\cong
(\mathbb Z/D_{\mathrm{red}}\mathbb Z)^d,
\qquad
\det(m_{2X^z-3})
=
\pm D_{\mathrm{red}}^d.}
```

Indeed, writing $Y=X^d$ makes each residue-class summand free of rank $u_0$, and the coprime Smith-form calculation applies independently to all $d$ summands.

This is a negative boundary: the folded operator sees $d$ reduced moduli, not the full modulus $D=D_{\mathrm{red}}D_{\mathrm{cof}}$. It cannot replace the sheet cofactor layer in `IA-R3.0`.

### IA-R3.41 — Exact Finite Height-Two Wall Crossing

Source code: `RT-R11`.

**Status: Computer-assisted proved** on every reduced closest positive row with $2\le u_0\le306$, with exhaustive short-code classification at $(23,14)$.

Here a reduced closest positive row means

```math
n_0=\lceil u_0\lambda_3\rceil,
\qquad
\gcd(n_0,u_0)=1,
\qquad
D_{\mathrm{red}}>0.
```

The declared domain contains 187 such rows. For a reduced row define

```math
a_t^{(0)}
:=
\left\lfloor\frac{(t+1)z_0}{u_0}\right\rfloor
-
\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
```

and

```math
\Delta_{\max}^{(2)}(n_0,u_0)
:=
\max_{\substack{
L_0=L_{u_0}=0\\
0\le L_t\le2\\
L_{t+1}\le L_t+a_t^{(0)}
}}
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}(1-2^{-L_t}).
```

An exact three-state dynamic program gives

```math
\Delta_{\max}^{(2)}(21,13)
=3{,}492{,}780
<
2^{21}+3^{13}
=3{,}691{,}475,
```

but

```math
\boxed{
\Delta_{\max}^{(2)}(23,14)
=13{,}682{,}436
>
2^{23}+3^{14}
=13{,}171{,}577.}
```

Thus $(23,14)$ is the first wall crossing in the declared finite domain. Its complete height-two language has 11,169 bridges, with 11,169 distinct losses and 11,169 distinct translated codes. Here $C_2^{\mathrm{sh}}=1$. Exactly 12 unordered pairs enter the short-decoder range. For a rooted bridge in this paragraph, abbreviate

```math
\tau(L)
:=
\operatorname{end}(w(L))-\operatorname{ent}(w(L)),
```

where $w(L)$ is its reconstructed rooted binary block. Each retained pair has

```math
\chi_{\mathrm{sh}}(L')-\chi_{\mathrm{sh}}(L)=2,
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L')
-
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=2{,}354{,}660,
\qquad
\tau(L')-\tau(L)=-2,
```

decoded carry $(-1,1)$, and intercept oscillation

```math
(2^{23}+3^{14})-2{,}354{,}660
=10{,}816{,}917>0.
```

Hence none has constant intercept.

The dynamic program retains the exact maximum partial loss for every terminal height in $\{0,1,2\}$ after each phase. At $(23,14)$ independent exhaustive enumeration checks every legal transition, hashes every code pair in the decoder range, and applies the exact carry/intercept test. The raw certificate and command are recorded in [`rt_legal_loss_wall_20260722_summary.md`](../../../../working_data/resonant_transfer/rt_legal_loss_wall_20260722_summary.md). Nothing beyond the stated finite row range or height cap is claimed.

### IA-R3.42 — Positive Top-Layer Peel

Source code: `RT-R15`.

**Status: Proved** as an identity under the `IA-R3.35` positive dense repayment and its exact dyadic valuations.

Let

```math
(\mathsf A_a^{\mathrm{br}}U)_t
=
2^{a_t+1}U_{t+1}-3U_t
=
d_t,
\qquad
d_t=2^{M-L_t},
```

where $M=\operatorname{ht}(L)$, $U_t>0$, and $v_2(U_t)=M-L_t$. Put

```math
J:=\{t:L_t=M\},
\qquad
e_t:=\mathbf1_J(t).
```

Then

```math
U_t':=\frac{U_t-e_t}{2}\in\mathbb Z_{\ge0}.
```

With

```math
L_t^-:=\min\{L_t,M-1\},
\qquad
d_t^-:=2^{M-1-L_t^-},
```

direct substitution gives

```math
\boxed{
(\mathsf A_a^{\mathrm{br}}U')_t
=
d_t^-+b_t^J,
\qquad
b_t^J=e_t-2^{a_t}e_{t+1}.}
```

Because $a_t\in\{0,1\}$ in this reduced mechanical setting,

```math
\boxed{
b_t^J\in\{-2,-1,0,1\}.}
```

Thus removing the top binary digit lowers the bridge height by one and creates a bounded signed legal-boundary debt.

**Explicit non-result boundary.** It is not proved that the debt $b^J$ can always be excluded by interval transfer or absorbed while preserving positive integral repayment. That peel-absorption claim remains conjectural and is not part of `IA-R3.42`.

<a id="ia-r3-43"></a>

### IA-R3.43 — Nearcritical Rational Canonical Repayment And Its Integer-Lattice Cost

**Status: Proved conditional.** **Bound Result.** Source: RP02
DENALI2/02 Entry 20 (independently reviewed as assembled and additionally
accepted by FUJI2/17); EIGER2/04 QK1–QK2 (independently accepted at their
specified scope by DENALI2/03). The integer-lattice corollary below is
**dependent** on the existing RBN-R7/IA-R6.14 full-$D$ quotient criterion.

Take coprime integers $u>1$, $0<z<u$, $n=u+z$ with
$D=2^n-3^u>1$. Put
$\alpha=\log_2(3/2)$, $\tau=z/u-\alpha>0$,
$\Lambda=2^{u\tau}$, $\theta=2^{1/u}$, and let
$\iota\in\{1,\ldots,u-1\}$ satisfy $\iota z\equiv1\pmod u$.
Assume

```math
0<\tau\le\frac1{u\iota}.
\tag{IA-R3.43a}
```

Let $L$ be any original maximum-walk-rooted legal bridge of finite
height $M$, with Knight heights $H_s=L_{\pi(s)}$.
Retain the **reversed** canonical polynomial

```math
\mathcal V_L(X)=\sum_{s=0}^{u-1}2^{M-H_s}X^{u-1-s},\qquad
Q=[(X-1)\mathcal V_L]_{X^u=2}.
```

Writing $f=2X^z-3$, let $G_f=f^{-1}$ and
$\beta_Q=[G_fQ]_{X^u=2}$ in $\mathbb Q[X]/(X^u-2)$.
For $t(r)=[\iota r]_u$ its inverse coefficient is

```math
g_r=[X^r]G_f
=\frac{\Lambda^{t(r)/u}\theta^{-r}}{3(\Lambda-1)}>0.
\tag{IA-R3.43b}
```

Then **before any integrality assumption**,

```math
\boxed{
g_r\le[X^r]\beta_Q\le2^Mg_r,\qquad
\frac1{6(\Lambda-1)}<[X^r]\beta_Q
<\frac{2^M\Lambda}{3(\Lambda-1)}.
}
\tag{IA-R3.43c}
```

In particular the original rational canonical repayment is
coefficientwise strictly positive on the **closed** row interval
(IA-R3.43a), at arbitrary finite legal height.

**Proof.** Set $\mathcal K=[(X-1)G_f]_{X^u=2}$.
Its coefficients are $2g_{u-1}-g_0$ at zero and
$g_{r-1}-g_r$ elsewhere. For $r\ge1$,

```math
g_{r-1}/g_r\in
\{2^{1/u-\iota\tau},
\theta\Lambda^{(u-\iota)/u}\},
```

while $2g_{u-1}/g_0>1$. Therefore $\mathcal K$ is
coefficientwise nonnegative under (IA-R3.43a), strictly
positive in the open interval. With
$S=1+\cdots+X^{u-1}$, $(X-1)S\equiv1\bmod(X^u-2)$,
so $\mathcal KS=G_f$. The coefficientwise bounds
$S\le\mathcal V_L\le2^MS$ survive multiplication by
$\mathcal K$ and reduction modulo $X^u-2$, since each
wrap factor is a positive power of two.
Thus $G_f\le\beta_Q\le2^MG_f$. Finally
$1/2<\theta^{-r}\le1$ and
$1\le\Lambda^{t(r)/u}<\Lambda$ give (IA-R3.43c). $\square$

There is one *strict-interior* full-$D$ consequence. Suppose
$\tau<1/(u\iota)$ and $L\ne0$. Define

```math
d_s=2^M-2^{M-H_s}\ge0,\quad
T_{rs}=[X^r][\mathcal K X^{u-1-s}]_{X^u=2}>0.
```

The wrap factors are retained; $\sum_sT_{rs}=g_r$.
Let $\varpi_s$ be the original Knight-order Green
weights, $\rho_{\rm mech}=\sum_s\varpi_s$, and
$\delta_L=\Delta_{\rm mech}^{\rm root}(L)/\rho_{\rm mech}$.
On the same bridge,

```math
\beta_r=2^Mg_r-\sum_sT_{rs}d_s,\qquad
2^M\rho_{\rm mech}\delta_L=\sum_s\varpi_sd_s.
\tag{IA-R3.43d}
```

If the bridge is **full-$D$ integer-admitted**, then
$\beta_r\in\mathbb Z_{>0}$ by the already adopted RBN-R7
quotient theorem. Since $\beta_r<2^Mg_r$, put

```math
b_r=2^Mg_r,\quad
\zeta_r=
\begin{cases}
b_r-\lfloor b_r\rfloor,&b_r\notin\mathbb Z,\\
1,&b_r\in\mathbb Z.
\end{cases}
```

Then, for every coefficient $r$,

```math
\boxed{
\delta_L\ge
\frac{\zeta_r}{
2^M\rho_{\rm mech}
\max_s(T_{rs}/\varpi_s)}.}
\tag{IA-R3.43e}
```

If the interval
$[\lceil g_r\rceil,\ \lceil2^Mg_r\rceil-1]$
contains no integer for even one $r$, the corresponding
nonzero height-$M$ original legal bridge cannot be
full-$D$ admitted on this row. The upper endpoint is
the largest integer *strictly* below $2^Mg_r$.

For completeness, this particular **nonnegative scalar
first-moment method** has a uniform ceiling.
For nonzero $a=(a_r)\in\mathbb Z_{\ge0}^u$, define
$G_a=\sum_ra_rg_r$, $U_{as}=\sum_ra_rT_{rs}$,
$C_a=\max_sU_{as}/\varpi_s$ and the strict
nearest-integer gap $\zeta_a\in(0,1]$ below $2^MG_a$.
Its certificate is
$F_a=\zeta_a/(2^M\rho_{\rm mech}C_a)$, and

```math
\boxed{
0<F_a<\frac{12\Lambda(\Lambda-1)}{2^M}.}
\tag{IA-R3.43f}
```

Indeed $\sum_sU_{as}=G_a$ gives
$C_a\ge G_a/(u\omega_{\max})$, while
$u\omega_{\max}/\rho_{\rm mech}<2\Lambda$
and $G_a>1/[6(\Lambda-1)]$.
On G1 upper-convergent rows the right side is
$O(u^{-1})$ for fixed $M=2$, while the accepted
legal/rational G1 loss tends to $1/24$.
This ceiling limits **only** scalar nonnegative
integer aggregates converted through the
largest one-site Green-price ratio; it does not
limit correlated integer-repayment methods.

**Boundary.** The kernel-sign proof does not apply outside
(IA-R3.43a); the quantization corollary requires its
strict interior. The inequality is a lower bound on
the *same* original loss, not a second physical ledger.
One coefficient's integrality already reconstructs
the entire full-$D$ quotient by IA-R6.14/RBN-R7.
No nontrivial cycle exclusion, universal upper allowance,
noncoprime transfer or numerical onset is claimed.


### Current Family Boundary

The family proves exact all-row integral cofactor repayment, coprime quotient repayment, the noncoprime sheet extension and decoder, legal reduced-block loss/Fourier decomposition, positive primitive repayment and orbit recovery, gap packing, repayment energy, two-wall and reciprocal realizations, the reduced-operator negative boundary, one exact finite height-two certificate, and the positive top-layer peel identity.

It does not prove that an arbitrary integral repayment has a positive legal representative, that signed sheet repayments are separately positive, that the folded reduced operator contains the missing sheet cofactor, that every high bridge admits positivity-preserving peel absorption, or that the deterministic finite lifted-cylinder map has no nontrivial cycle. In particular, the family does not exclude all nontrivial positive integer cycles.

## IA-R4 — Positive Circuits And Finite Pin Descent

### Definitions And Scope

All indices in the abstract circuit below are cyclic modulo a fixed integer $m\ge1$. Consider

```math
A_iv_i-B_iv_{i+1}=q_i,
\qquad
0\le v_i\le Y_i,
\tag{IA-R4.1}
```

where every $A_i\ge2$ is a power of two and every $B_i\ge3$ is a power of three. In particular, every dyadic coefficient is coprime to every ternary coefficient. Assume throughout that

```math
\prod_iA_i\ne\prod_iB_i.
```

The variables in this abstract circuit are theorem-local. The canonical contracted-span specialization is stated separately below, where the persistent pin-lift notation of the IA glossary applies.

### IA-R4.0 — Positive Circuit And Finite Pin-Descent Theorem

**Status: Proved.**

#### Adjacent CRT descent

Let $\bar\mu_i$ be the least nonnegative simultaneous solution of

```math
v_i\equiv A_i^{-1}q_i\pmod{B_i},
\qquad
v_i\equiv-B_{i-1}^{-1}q_{i-1}\pmod{A_{i-1}},
```

and put

```math
\mathcal N_i:=A_{i-1}B_i.
```

Every nonnegative integral solution has the unique form

```math
\boxed{
v_i=\bar\mu_i+\mathcal N_iv_i',
\qquad
v_i'\in\mathbb Z_{\ge0},}
\tag{IA-R4.2}
```

where

```math
\boxed{
A_{i-1}v_i'-B_{i+1}v_{i+1}'
=
\frac{q_i-A_i\bar\mu_i+B_i\bar\mu_{i+1}}{A_iB_i}.}
\tag{IA-R4.3}
```

The right side is integral, and the residual circuit has the same dyadic and ternary coefficient products as the original circuit. Its coordinate caps are

```math
0\le v_i'
\le
\left\lfloor
\frac{Y_i-\bar\mu_i}{\mathcal N_i}
\right\rfloor.
```

Iteration therefore decides bounded nonnegative solvability after at most

```math
\boxed{
R:=
\left\lceil
\log_6\left(1+\max_iY_i\right)
\right\rceil}
\tag{IA-R4.4}
```

levels.

More precisely, suppose descent level $a$ has the exact budget

```math
\operatorname{gap}^{(a)}
+
\sum_i\operatorname{basewt}_i^{(a)}v_i^{(a)}
=0,
\qquad
\operatorname{basewt}_i^{(a)}>0,
```

and write

```math
v_i^{(a)}
=
\bar\mu_i^{(a)}
+
\mathcal N_i^{(a)}v_i^{(a+1)}.
```

Define

```math
\operatorname{gap}^{(a+1)}
:=
\operatorname{gap}^{(a)}
+
\sum_i
\operatorname{basewt}_i^{(a)}
\bar\mu_i^{(a)},
\qquad
\operatorname{basewt}_i^{(a+1)}
:=
\operatorname{basewt}_i^{(a)}
\mathcal N_i^{(a)}.
```

Every accepted solution obeys the exact monotone chain

```math
\operatorname{gap}^{(0)}
\le
\operatorname{gap}^{(1)}
\le\cdots\le
\operatorname{gap}^{(R)}
=0
```

at the terminal zero vector.

#### Positive normalization and exact budget

For strictly positive solutions, define

```math
\epsilon_i:=\mathbf1_{\{\bar\mu_i=0\}},
\qquad
\mu_i^+:=\bar\mu_i+\epsilon_i\mathcal N_i.
```

Then every positive integral solution has the unique form

```math
\boxed{
v_i=\mu_i^++\mathcal N_it_i,
\qquad
t_i\in\mathbb Z_{\ge0}.}
\tag{IA-R4.5}
```

Define the nonnegative and positive defect sources by

```math
\delta_i^0
:=
\frac{q_i-A_i\bar\mu_i+B_i\bar\mu_{i+1}}{A_iB_i},
\qquad
\delta_i^+
:=
\frac{q_i-A_i\mu_i^++B_i\mu_{i+1}^+}{A_iB_i}.
```

They satisfy

```math
\boxed{
\delta_i^+
=
\delta_i^0
-A_{i-1}\epsilon_i
+B_{i+1}\epsilon_{i+1}.}
\tag{IA-R4.6}
```

The two digit systems are affinely conjugate:

```math
v_i'=t_i+\epsilon_i,
```

```math
A_{i-1}t_i-B_{i+1}t_{i+1}=\delta_i^+
\iff
A_{i-1}v_i'-B_{i+1}v_{i+1}'=\delta_i^0.
```

Suppose an exact affine budget

```math
\operatorname{gap}_{\mathrm{raw}}
+
\sum_i\operatorname{basewt}_iv_i
=0,
\qquad
\operatorname{basewt}_i>0,
```

is imposed. Put

```math
\operatorname{wt}_i
:=
\operatorname{basewt}_i\mathcal N_i,
```

```math
\operatorname{gap}^0
:=
\operatorname{gap}_{\mathrm{raw}}
+
\sum_i\operatorname{basewt}_i\bar\mu_i,
\qquad
\operatorname{gap}^+
:=
\operatorname{gap}_{\mathrm{raw}}
+
\sum_i\operatorname{basewt}_i\mu_i^+.
```

Then

```math
\boxed{
\operatorname{gap}^+
=
\operatorname{gap}^0
+
\sum_i\operatorname{wt}_i\epsilon_i,
\qquad
0
=
\operatorname{gap}^0
+
\sum_i\operatorname{wt}_iv_i'
=
\operatorname{gap}^+
+
\sum_i\operatorname{wt}_it_i.}
\tag{IA-R4.7}
```

The positive correction circuit is

```math
A_{i-1}t_i-B_{i+1}t_{i+1}=\delta_i^+.
\tag{IA-R4.8}
```

It satisfies

```math
\boxed{
\delta_i^+=0\ \text{for every }i
\iff
(\mu_i^+)_i
\text{ is the exact positive integral solution}.}
\tag{IA-R4.8a}
```

Every nonzero defect gives the signed demand

```math
\boxed{
\begin{aligned}
\delta_i^+>0
&\Longrightarrow
t_i\ge
\left\lceil\frac{\delta_i^+}{A_{i-1}}\right\rceil,\\
\delta_i^+<0
&\Longrightarrow
t_{i+1}\ge
\left\lceil\frac{-\delta_i^+}{B_{i+1}}\right\rceil.
\end{aligned}}
\tag{IA-R4.9}
```

Assume the defect vector is nonzero. For a proper maximal zero-defect block $\mathcal I=(i_0,\ldots,i_\ell)$, define its primitive profile by

```math
\pi_{i_j}
:=
\left(
\prod_{h=0}^{j-1}A_{i_h-1}
\right)
\left(
\prod_{h=j}^{\ell-1}B_{i_h+1}
\right).
```

The correction on $\mathcal I$ is either zero or has the unique form

```math
t_i=c_{\mathcal I}\pi_i
\qquad
(i\in\mathcal I)
```

for an integer $c_{\mathcal I}\ge1$. Let $\lambda_{\mathcal I}$ be the maximum of zero and all applicable boundary demands

```math
\left\lceil
\frac{\delta_i^+}{A_{i-1}\pi_i}
\right\rceil
\quad
(\delta_i^+>0,\ i\in\mathcal I),
```

```math
\left\lceil
\frac{-\delta_i^+}{B_{i+1}\pi_{i+1}}
\right\rceil
\quad
(\delta_i^+<0,\ i+1\in\mathcal I).
```

Put

```math
\operatorname{blockcost}(\mathcal I)
:=
\sum_{i\in\mathcal I}\operatorname{wt}_i\pi_i,
\qquad
\operatorname{lb}_1
:=
\sum_{\mathcal I}
\lambda_{\mathcal I}\operatorname{blockcost}(\mathcal I).
```

Then

```math
\boxed{
\sum_i\operatorname{wt}_it_i\ge\operatorname{lb}_1,
\qquad
\operatorname{gap}^++\operatorname{lb}_1>0
\Longrightarrow
\text{no positive integral solution}.}
\tag{IA-R4.10}
```

If $\operatorname{wt}_i\ge\operatorname{wt}_{\min}>0$ for every $i$, then

```math
\boxed{
\operatorname{gap}^+=0
\quad\text{or}\quad
\operatorname{gap}^+\le-\operatorname{wt}_{\min}.}
\tag{IA-R4.10a}
```

#### Two-sided window pins

For an integer $b\ge1$, define

```math
\operatorname{comp}_i^{(b)}
:=
\sum_{j=0}^{b-1}
q_{i+j}
\left(
\prod_{\ell=0}^{j-1}B_{i+\ell}
\right)
\left(
\prod_{\ell=j+1}^{b-1}A_{i+\ell}
\right).
```

Eliminating the $b$ consecutive edges beginning at $i$ gives

```math
\boxed{
\left(
\prod_{j=0}^{b-1}A_{i+j}
\right)v_i
-
\left(
\prod_{j=0}^{b-1}B_{i+j}
\right)v_{i+b}
=\operatorname{comp}_i^{(b)}.}
\tag{IA-R4.11}
```

A forward radius $b_+\ge1$ and backward radius $b_-\ge1$ pin $v_i$ to one CRT class modulo

```math
\boxed{
\mathcal N_i^{(b_-,b_+)}
:=
\left(
\prod_{j=1}^{b_-}A_{i-j}
\right)
\left(
\prod_{j=0}^{b_+-1}B_{i+j}
\right).}
\tag{IA-R4.12}
```

Refining either radius gives a subclass of the preceding class, so its least nonnegative and least positive representatives cannot decrease. A symmetric radius-$b$ window uniquely determines $v_i$ whenever

```math
6^b>Y_i.
```

#### All-radius positive-cost hull

The positive-cost principle extends to arbitrary positive integral coefficients. Consider

```math
A_it_i-B_it_{i+1}=\delta_i,
\qquad
t_i\in\mathbb Z_{\ge0}.
\tag{IA-R4.13}
```

For a directed interval $I=[r,s)$, put

```math
A_I:=\prod_{i=r}^{s-1}A_i,
\qquad
B_I:=\prod_{i=r}^{s-1}B_i,
```

```math
\Theta_I(\boldsymbol\delta)
:=
\sum_{j=r}^{s-1}
\delta_j
\left(
\prod_{h=r}^{j-1}B_h
\right)
\left(
\prod_{h=j+1}^{s-1}A_h
\right).
```

Exact interval elimination gives

```math
\boxed{
A_It_r-B_It_s
=
\Theta_I(\boldsymbol\delta).}
\tag{IA-R4.14}
```

Consequently,

```math
\boxed{
\begin{aligned}
\Theta_I(\boldsymbol\delta)>0
&\Longrightarrow
t_r\ge
\left\lceil
\frac{\Theta_I(\boldsymbol\delta)}{A_I}
\right\rceil,\\
\Theta_I(\boldsymbol\delta)<0
&\Longrightarrow
t_s\ge
\left\lceil
\frac{-\Theta_I(\boldsymbol\delta)}{B_I}
\right\rceil.
\end{aligned}}
\tag{IA-R4.15}
```

For $b\ge1$, let $\ell_i^{[b]}$ be the maximum of zero and every bound in (IA-R4.15) forced at endpoint $i$ by an interval of length at most $b$. If

```math
\operatorname{gap}_0
+
\sum_i\operatorname{wt}_it_i
=0,
\qquad
\operatorname{wt}_i>0,
```

then

```math
\boxed{
\operatorname{gap}_0
+
\sum_i\operatorname{wt}_i\ell_i^{[b]}
>0
\Longrightarrow
\text{no nonnegative integral solution}.}
\tag{IA-R4.16}
```

For $b=1$, (IA-R4.15) recovers (IA-R4.9). For $b=2$,

```math
\boxed{
\Theta_{[i,i+2)}(\boldsymbol\delta)
=
A_{i+1}\delta_i+B_i\delta_{i+1}.}
\tag{IA-R4.17}
```

#### Proof

The two equations adjacent to $v_i$ give the displayed coprime ternary and dyadic congruences. CRT gives (IA-R4.2). Substitution into (IA-R4.1), followed by division by $A_iB_i$, gives (IA-R4.3); the two pin congruences prove integrality. The new dyadic coefficients and the new ternary coefficients are cyclic reindexings of the old ones, so both coefficient products and the nonzero determinant are preserved. Every $\mathcal N_i\ge6$, so the largest cap decreases by at least a factor of six per level. This proves (IA-R4.4). Substitution at every level gives the displayed recurrences for $\operatorname{gap}^{(a+1)}$ and $\operatorname{basewt}_i^{(a+1)}$; nonnegative representatives make the gap sequence monotone, and an accepted terminal zero vector gives $\operatorname{gap}^{(R)}=0$.

If $\bar\mu_i>0$, positivity permits exactly the nonnegative digits $v_i'\ge0$. If $\bar\mu_i=0$, positivity forces $v_i=\mathcal N_i(1+t_i)$, so $v_i'=1+t_i$. This proves (IA-R4.5). Substitution of $\mu_i^+=\bar\mu_i+\epsilon_iA_{i-1}B_i$ into the defect numerator proves (IA-R4.6). Substitution of $v_i'=t_i+\epsilon_i$ proves the displayed correction-circuit conjugacy, and the same affine substitution in the exact budget proves (IA-R4.7).

The definition of $\delta_i^+$ proves (IA-R4.8a) in one direction. In the other, a homogeneous correction satisfies

```math
\left(\prod_iA_i-\prod_iB_i\right)t_j=0
```

after one turn around the circuit, and hence vanishes. Rearranging (IA-R4.8) and discarding the remaining nonnegative term proves (IA-R4.9). On a zero-defect edge, $A_{i-1}t_i=B_{i+1}t_{i+1}$. Coprimality propagates the displayed primitive profile through every proper maximal zero block, and its entries have gcd one. The boundary demands therefore force $c_{\mathcal I}\ge\lambda_{\mathcal I}$. Summing the resulting positive costs and applying (IA-R4.7) proves (IA-R4.10). If some correction digit is positive, its budget cost is at least $\operatorname{wt}_{\min}$; otherwise every digit vanishes. This proves (IA-R4.10a).

Repeated substitution eliminates the interior coordinates and proves (IA-R4.11). Reduction modulo the coprime endpoint products gives the forward and backward congruences and hence (IA-R4.12). A refined window gives a subclass of the preceding CRT class. The symmetric modulus is at least $2^b3^b=6^b$, so a modulus larger than the coordinate cap contains at most one allowed value.

The same elimination applied to (IA-R4.13) proves (IA-R4.14). Nonnegativity gives (IA-R4.15). Every solution satisfies all endpoint lower bounds simultaneously, hence $t_i\ge\ell_i^{[b]}$. Multiplication by the positive weights and comparison with the exact budget proves (IA-R4.16). Direct substitution at length two proves (IA-R4.17). $\square$

### Canonical Contracted-Span Specialization

The following specialization preserves the named CBR-R16.1--CBR-R17.6 corollaries in the canonical pin-lift notation. Retain the displayed CBR-R2 row and legality hypotheses under which CBR-R9 constructs the contracted system. Assume that $Q$ has a coefficientwise-positive rational repayment; where integrality or a positive lift is asserted below, assume that repayment is positive integral. The latter follows from the source least-period admissibility hypotheses in the low-height domain where CBR-R7 is invoked. Let

```math
A_i:=2^{n_i^{\mathrm{sp}}},
\qquad
B_i:=3^{\ell_{i+1}},
\qquad
q_i:=q_{t_{i+1}^\star},
```

so that

```math
A_iy_i-B_iy_{i+1}=q_i.
```

Define

```math
\mathcal N_i^{\mathrm{pin}}
:=
A_{i-1}B_i
=
2^{n_{i-1}^{\mathrm{sp}}}3^{\ell_{i+1}},
```

and let $\mu_i^{\mathrm{pin}}$ be the least positive representative of the adjacent CRT class. IA-R4.5 gives the exact pin lift

```math
\boxed{
y_i
=
\mu_i^{\mathrm{pin}}
+
\mathcal N_i^{\mathrm{pin}}\tau_i^{\mathrm{pin}},
\qquad
\tau_i^{\mathrm{pin}}\in\mathbb Z_{\ge0}.}
```

The canonical pin defect is

```math
\delta_i^{\mathrm{pin}}
:=
\frac{
q_{t_{i+1}^\star}
-2^{n_i^{\mathrm{sp}}}\mu_i^{\mathrm{pin}}
+3^{\ell_{i+1}}\mu_{i+1}^{\mathrm{pin}}
}{
2^{n_i^{\mathrm{sp}}}3^{\ell_{i+1}}
},
```

and IA-R4.8 becomes

```math
\boxed{
2^{n_{i-1}^{\mathrm{sp}}}\tau_i^{\mathrm{pin}}
-3^{\ell_{i+2}}\tau_{i+1}^{\mathrm{pin}}
=
\delta_i^{\mathrm{pin}}.}
```

The shifted ternary exponent is $\ell_{i+2}$: the defining defect on edge $i$ uses $B_i=3^{\ell_{i+1}}$, while the correction coefficient is $B_{i+1}=3^{\ell_{i+2}}$.

For a legal bridge $L$, the exact span identity is

```math
\sum_i
\operatorname{cost}_i^{\mathrm{sp}}y_i
=
\operatorname{budget}(L),
```

where

```math
\operatorname{cost}_i^{\mathrm{sp}}
:=
2^{r_i^\star/u}
3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right),
```

```math
\operatorname{budget}(L)
:=
2^{\operatorname{ht}(L)}
\left[
1-
\left(2^{1/u}-1\right)
\operatorname{area}\left(L;2^{1/u}\right)
\right].
```

Thus the one-unit lift cost and pin-base budget gap are

```math
\operatorname{cost}_i^{\mathrm{lift}}
:=
\mathcal N_i^{\mathrm{pin}}
\operatorname{cost}_i^{\mathrm{sp}},
```

```math
\operatorname{gap}_0^{\mathrm{pin}}(L)
:=
\sum_i
\operatorname{cost}_i^{\mathrm{sp}}
\mu_i^{\mathrm{pin}}
-
\operatorname{budget}(L),
```

and the exact budget is

```math
\boxed{
\operatorname{gap}_0^{\mathrm{pin}}(L)
+
\sum_i
\operatorname{cost}_i^{\mathrm{lift}}
\tau_i^{\mathrm{pin}}
=0.}
```

This is CBR-R16.1--CBR-R16.3 in canonical notation, and it gives the pin-perfect equivalence CBR-R17.4:

```math
\boxed{
\delta_i^{\mathrm{pin}}=0\ \text{for every }i
\iff
(\mu_i^{\mathrm{pin}})_i
\text{ is the exact positive integral contracted solution}.}
```

The same exact budget gives

```math
\operatorname{gap}_0^{\mathrm{pin}}(L)>0
\Longrightarrow
\text{no positive integral repayment},
```

whereas

```math
\operatorname{gap}_0^{\mathrm{pin}}(L)=0
\Longrightarrow
\tau_i^{\mathrm{pin}}=0
\quad\text{for every }i.
```

In the pin-perfect case the gap is zero, and the nonzero circuit determinant also makes the homogeneous correction unique.

Since

```math
\mathcal N_i^{\mathrm{pin}}\ge6,
\qquad
\operatorname{cost}_i^{\mathrm{sp}}
\ge
3\left(\Lambda_{n,u}^{1/u}-1\right),
```

every one-unit lift costs at least $18(\Lambda_{n,u}^{1/u}-1)$. Hence CBR-R16.4 becomes

```math
\boxed{
\operatorname{gap}_0^{\mathrm{pin}}(L)=0
\quad\text{or}\quad
\operatorname{gap}_0^{\mathrm{pin}}(L)
\le
-18\left(\Lambda_{n,u}^{1/u}-1\right).}
```

Thus no positive integral contracted solution has pin-base budget gap in

```math
\left(
-18\left(\Lambda_{n,u}^{1/u}-1\right),
0
\right).
```

The signed demands CBR-R17.1 are

```math
\boxed{
\begin{aligned}
\delta_i^{\mathrm{pin}}>0
&\Longrightarrow
\tau_i^{\mathrm{pin}}
\ge
\left\lceil
\frac{\delta_i^{\mathrm{pin}}}
{2^{n_{i-1}^{\mathrm{sp}}}}
\right\rceil,\\
\delta_i^{\mathrm{pin}}<0
&\Longrightarrow
\tau_{i+1}^{\mathrm{pin}}
\ge
\left\lceil
\frac{-\delta_i^{\mathrm{pin}}}
{3^{\ell_{i+2}}}
\right\rceil.
\end{aligned}}
```

On each proper maximal zero-defect block $B$, IA-R4.10 gives the primitive block profile $(\pi_i)_{i\in B}$ and a certified lower cost. Define the theorem-local block cost by

```math
\operatorname{blockcost}^{\mathrm{pin}}(B)
:=
\sum_{i\in B}
\operatorname{cost}_i^{\mathrm{lift}}\pi_i.
```

With the canonical source definition

```math
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L)
:=
\sum_B
\lambda_B
\operatorname{blockcost}^{\mathrm{pin}}(B),
```

CBR-R17.2--CBR-R17.3 become

```math
\boxed{
\sum_i
\operatorname{cost}_i^{\mathrm{lift}}
\tau_i^{\mathrm{pin}}
\ge
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L),
}
```

```math
\boxed{
\operatorname{gap}_0^{\mathrm{pin}}(L)
+
\underline{\operatorname{cost}}_1^{\mathrm{pin}}(L)
>0
\Longrightarrow
\text{no positive integral repayment}.}
```

For backward and forward radii $b_-,b_+\ge1$, the refined canonical modulus is

```math
\boxed{
\mathcal N_i^{(b_-,b_+)}
=
\left(
\prod_{k=1}^{b_-}
2^{n_{i-k}^{\mathrm{sp}}}
\right)
\left(
\prod_{k=0}^{b_+-1}
3^{\ell_{i+k+1}}
\right).}
```

This is the CRT refinement in CBR-R17.5. The CBR span budget also gives

```math
y_i
\le
\frac{
2^{\operatorname{ht}(L)}
}{
3\left(\Lambda_{n,u}^{1/u}-1\right)
}.
```

Therefore CBR-R17.6 reads

```math
\boxed{
6^b
>
\frac{
2^{\operatorname{ht}(L)}
}{
3\left(\Lambda_{n,u}^{1/u}-1\right)
}
\Longrightarrow
y_i
\text{ is uniquely determined by its symmetric radius-}b
\text{ window}.}
```

The least positive representative of the refined class cannot decrease when either $b_-$ or $b_+$ increases. One explicit valid symmetric radius is

```math
1+
\left\lfloor
\log_6
\left(
\frac{
2^{\operatorname{ht}(L)}
}{
3\left(\Lambda_{n,u}^{1/u}-1\right)
}
\right)
\right\rfloor.
```

These quantitative statements use the CBR-R13.5 span identity and its positive coefficient bounds; they are not consequences of the abstract circuit theorem without that imported geometric budget.

<a id="ia-r4-18"></a>

### IA-R4.18 — Actual-Footprint Pinned Integer Paths Below One Positive Rational Repayment

**Status: Proved conditional.** **Bound Result.** Source: RP02
DENALI2/02 Entry 20 (independently reviewed as assembled and
independently accepted by FUJI2/17), building on IA-R4.10–16
and IA-R3.43.

Retain the original coprime positive row, root and **closed**
positive-kernel condition (IA-R3.43a) with arbitrary finite bridge
height. Enumerate the nonzero canonical boundary coefficients
in actual temporal Knight order by $t_i^\star$ and
source spans $\ell_i=t_{i+1}^\star-t_i^\star$.
The canonical contracted equations have the unique positive
rational solution

```math
A_iY_i^*-B_iY_{i+1}^*=q_i^\star,\quad
A_i=2^{n_i^{\rm sp}},\quad B_i=3^{\ell_{i+1}},
```

and the **one original** positive budget

```math
\mathcal B_L
=\sum_i c_iY_i^*,\qquad
c_i=\theta^{r_i}3^{\ell_i}
\bigl(\Lambda^{\ell_i/u}-1\bigr)>0.
\tag{IA-R4.18a}
```

Here $r_i=[zt_i^\star]_u$; every indexed span/product
is taken on the original cyclic source circuit.

Choose integers $b_-,b_+\ge1$, and its actual two-sided
CRT modulus and least positive pin

```math
N_i=\prod_{j=1}^{b_-}A_{i-j}
     \prod_{j=0}^{b_+-1}B_{i+j},\qquad
\mu_i\in\{1,\ldots,N_i\},\qquad Y_i^*\equiv\mu_i\pmod{N_i}.
```

The pin congruence is reduction in $\mathbb Z[1/D]$. Since $\gcd(D,6)=1$, it is the original two-sided CRT pin and makes the correction defects ordinary integers.

With $y_i=\mu_i+N_it_i$, exact elimination gives

```math
U_it_i-V_it_{i+1}=\delta_i\in\mathbb Z,\qquad
U_i=A_{i-b_-},\quad V_i=B_{i+b_+}.
\tag{IA-R4.18b}
```

No coefficientwise nonnegative correction vector is
asserted for the unique rational cyclic solution.

Take a directed path $I$ consisting of vertices
$p,\ldots,p+k$, $k\ge0$, and define its primitive
positive integer homogeneous direction

```math
h_i^I=
\prod_{l=p}^{i-1}U_l\,
\prod_{l=i}^{p+k-1}V_l,\qquad
H_i^I=N_ih_i^I.
```

Its expanded endpoints and **entire** temporal footprint are

```math
\lambda=p-b_-,\quad \varrho=p+k+b_+,\quad
T_I=t_{\varrho+1}^\star-t_\lambda^\star.
```

This includes the final source span, and the following
criterion requires **$0<T_I<u$**, not merely the
formal correction-path length $k<m$.
If

```math
\boxed{4\Lambda(\Lambda-1)3^{T_I}\le1,}
\tag{IA-R4.18c}
```

then this whole path admits one componentwise least
positive **integer pinned repayment** vector
$y^I$ satisfying every retained contracted equation,
with

```math
\boxed{0<y_i^I<Y_i^*
\quad(i\in I).}
\tag{IA-R4.18d}
```


**Proof and explicit construction.** For a path of $k\ge1$
correction edges, relabel its vertices $0,\ldots,k$ and put

```math
P_j=\prod_{\ell<j}U_\ell,\quad
R_j=\prod_{\ell<j}V_\ell,\quad
\Theta_j=\sum_{\ell<j}
\delta_\ell R_\ell\,P_j/P_{\ell+1}.
```

The elimination identity is
$P_jt_0-R_jt_j=\Theta_j$.
Since $\gcd(P_k,R_k)=1$, choose the unique
$r\in\{0,\ldots,R_k-1\}$ such that
$P_kr\equiv\Theta_k\pmod{R_k}$. Then

```math
\pi_j=(P_jr-\Theta_j)/R_j\in\mathbb Z,
\quad h_j=P_jR_k/R_j,
\quad t_j=\pi_j+qh_j\ \ (q\in\mathbb Z).
```

Intermediate integrality follows by reduction of the
terminal congruence modulo each $R_j$ and cancellation
of the dyadic unit. The least nonnegative integer vector is

```math
q_{\min}=\left\lceil\max_j(-\pi_j/h_j)\right\rceil,
\qquad t_j^{\min}=\pi_j+q_{\min}h_j.
```

For $k=0$, take $t_p^{\min}=0$.
All homogeneous coordinates are positive, so this is
componentwise least for the whole path.

Write $d_i=t_i^\star-t_\lambda^\star$.
Exact telescope of the **uncontracted** source products,
including the closing footprint span, gives

```math
3^{\ell_i-1}H_i^I
=3^{T_I-1}\Lambda^{d_i/u}
\theta^{r_\lambda-r_i}.
\tag{IA-R4.18e}
```

By the positive Green formula in IA-R3.43,

```math
\frac{3^{\ell_i-1}H_i^I}{g_{r_i}}
<2\Lambda(\Lambda-1)3^{T_I}\le1/2.
```

Consequently $Y_i^*>2H_i^I\ge\mu_i+H_i^I$.
The rational correction solution has the form
$t_i^*=\pi_i+\sigma_Ih_i^I$ on this path;
the displayed strict inequality makes
$\sigma_I-\max_i(-\pi_i/h_i^I)>1$.
Thus $\sigma_I>q_{\min}$, and
$\mu_i+N_it_i^{\min}<Y_i^*$, proving
(IA-R4.18d). $\square$

There is a simultaneous, still **one-budget** conclusion.
Take any collection of such admissible proper paths
containing a zero-edge admissible path at every vertex,
and define its coordinatewise minimum-floor envelope

```math
\mathfrak l_i=\max_{I\ni i}t_i^{\min,I}.
```

Every floor lies strictly below the same rational correction
coordinate, so

```math
\boxed{
\sum_i c_i(\mu_i+N_i\mathfrak l_i)
<\sum_i c_iY_i^*=\mathcal B_L.}
\tag{IA-R4.18f}
```

This envelope is a **necessary lower-bound test** for
full-$D$ integral repayment; it is not claimed to be
one solution of all path equations.

For **every permitted forest** $\mathcal F$ of disjoint
admissible proper correction paths (isolated vertices
treated as zero-edge components), combine the least
vector on each component. This produces its one vector
$y^{\mathcal F}\in\mathbb Z_{>0}^m$ such that

```math
\boxed{
\forall\mathcal F\ \exists y^{\mathcal F}:
\quad y_i^{\mathcal F}<Y_i^*,\quad
\sum_i c_i y_i^{\mathcal F}<\mathcal B_L.}
\tag{IA-R4.18g}
```

It satisfies the original CRT pins, every retained
contracted source equation and the reconstructed
zero-source repayment equations. Different forests
may require **different vectors**; the omitted
cut equations are not silently restored.

At height two on G1, the actual coefficient footprint
allowed by (IA-R4.18c) reaches mechanical physical length
$\log_2H_2-\log_2u-O(1)$, one logarithm of $u$
below the physical cap scale. This is an eventual
row-dependent comparison, not an effective onset.

**Boundary.** The constructed integer variables are
*contracted repayment coefficients*, not physical integer
states. The strict scalar budget inequality is not
the exact algebraic budget equality that would reconstruct
all cyclic equations. Thus these proper integer forests,
even on the same low-loss G1 word, do not establish full-$D$
or physical parity admission.


### Family Boundary

IA-R4 gives an exact finite algorithm for bounded nonnegative circuit solvability, the affine conversion to positive digits, signed defect and zero-block lower costs, two-sided CRT determination, and the all-radius positive-cost hull. In the contracted-span specialization, it recovers the named CBR pin-lift, budget-gap, first-lift, and bounded-window statements with their canonical symbols.

Finite descent is an algorithmic equivalence, not a no-acceptance theorem. This family proves neither universal pin-perfectness, a row-uniform determining radius, positive repayment for an arbitrary legal bridge, nor nonexistence of nontrivial positive integer cycles.

## IA-R5 — Low-Height Span Circuits And Closest-Row Localization

### Definitions And Scope

Fix a coprime positive-determinant row

```math
\gcd(n,u)=1,
\qquad
0<z=n-u<u,
\qquad
D=2^n-3^u>0.
```

Put

```math
\lambda_3:=\log_2 3,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\Lambda_{n,u}:=\frac{2^n}{3^u}=2^{\varepsilon_{n,u}}.
```

Let $L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ be a least-period, integer-admissible nonzero legal bridge. Write

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
L_r^{\mathrm K}:=L_{\pi(r)},
```

where $\pi$ inverts $t\mapsto[tz]_u$. Its bridge height and Knight boundary polynomial are

```math
\operatorname{ht}(L)
:=
\max_tL_t
=
\max_rL_r^{\mathrm K},
```

```math
v_r(L)
:=
2^{\operatorname{ht}(L)-L_r^{\mathrm K}},
\qquad
\mathbf v(L)
:=
\bigl(v_0(L),\ldots,v_{u-1}(L)\bigr),
```

```math
\partial^{\mathrm K}v
:=
(2v_0-v_{u-1})
+
\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r},
\qquad
Q_L^{\mathrm K}
:=
\partial^{\mathrm K}\mathbf v(L).
```

Define the canonical span cost

```math
P_2(X):=X^u-2,
\qquad
f_1(X):=2X^z-3,
```

and the dyadic repayment representative

```math
\beta_Q^{(2)}
:=
\mathsf G_{f_1}^{(2)}Q
=
\frac1D[QW^{(2)}]_{P_2}.
```

Integer admissibility means that $\beta_{Q_L^{\mathrm K}}^{(2)}$ has integral coefficients. For temporal phase $t$, put

```math
r_t:=[tz]_u,
\qquad
q_t:=[X^{r_t}]Q_L^{\mathrm K},
\qquad
\beta_t^{\mathrm{temp}}
:=
\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]_{r_t}.
```

Assume throughout the core theorem that

```math
\operatorname{ht}(L)\le2.
```

Let

```math
\operatorname{Src}(Q_L^{\mathrm K})
:=
\{t\in\{0,\ldots,u-1\}:q_t\ne0\}.
```

Enumerate this set in cyclic order as

```math
0\le
t_1^\star<\cdots<t_m^\star<u,
\qquad
t_{m+1}^\star:=t_1^\star+u,
\qquad
m:=\#\operatorname{Src}(Q_L^{\mathrm K}),
```

and define

```math
r_i^\star:=[zt_i^\star]_u,
\qquad
\ell_i:=t_{i+1}^\star-t_i^\star,
```

```math
z_i
:=
\sum_{t=t_i^\star}^{t_{i+1}^\star-1}a_t,
\qquad
n_i^{\mathrm{sp}}
:=
\ell_i+z_i,
```

```math
y_i
:=
\frac{
\boldsymbol\beta^{(2)}[Q_L^{\mathrm K}]_{r_i^\star}
}{
3^{\ell_i-1}
}.
```

Thus

```math
\sum_i\ell_i=u,
\qquad
\sum_i z_i=z,
\qquad
\sum_i n_i^{\mathrm{sp}}=n.
```

The contracted span transfer matrix is the cyclic matrix

```math
\left(
\mathcal C_{\mathrm{span}}\mathbf y
\right)_i
:=
2^{n_i^{\mathrm{sp}}}y_i
-
3^{\ell_{i+1}}y_{i+1}.
```

All contracted indices are cyclic modulo $m$.

### Imported Foundations

The family uses the following proved inputs.

1. The IA-R2 legal-boundary construction gives $Q_L^{\mathrm K}$ and the coefficient bounds for bridges of height at most two.
2. The IA-R3 integral-repayment criterion identifies integer admissibility with integrality of $\beta_{Q_L^{\mathrm K}}^{(2)}$; least-period admissibility supplies full coefficient support.
3. The IA-R4 positive-circuit and pin framework supplies exact positive CRT representatives and finite correction circuits once positivity has been established.
4. The row-locality conclusion uses the explicit linear-forms estimate imported in RBN-R9.3 from Gouillon.

The proofs below restate every additional low-height argument used in this family.

### IA-R5.0 — Low-Height Span-Circuit And Closest-Row Theorem

**Status: Proved under the displayed family hypotheses.**

The temporal repayment recurrence is

```math
\boxed{
q_{t+1}
=
2^{1+a_t}\beta_t^{\mathrm{temp}}
-
3\beta_{t+1}^{\mathrm{temp}}.}
\tag{IA-R5.1}
```

If

```math
q_{t+1}=\cdots=q_{t+\ell}=0,
```

then the source-free temporal run of length $\ell$ forces

```math
\boxed{
3^\ell\mid\beta_t^{\mathrm{temp}},
\qquad
\left|\beta_t^{\mathrm{temp}}\right|\ge3^\ell.}
\tag{IA-R5.2}
```

Every sign-changing edge satisfies $\lvert q_{t+1}\rvert\ge5$. More generally, if at most one source coefficient has magnitude at least five, then all coefficients of $\beta_{Q_L^{\mathrm K}}^{(2)}$ are positive. The height-at-most-two boundary alphabet satisfies this hypothesis. Let $x_t$ be the positive odd-phase orbit coordinates and put $x_{\min}:=\min_t x_t$. If the theorem-local scaled coordinates are

```math
\widetilde x_r
:=
2^{\operatorname{ht}(L)-L_r^{\mathrm K}}x_{\pi(r)},
```

then positivity is equivalent to

```math
\boxed{
\widetilde x_0
<
\widetilde x_1
<
\cdots
<
\widetilde x_{u-1}
<
2\widetilde x_0.}
\tag{IA-R5.3}
```

Every $y_i$ is a positive integer, and the integral repayment contracts exactly to

```math
\boxed{
2^{n_i^{\mathrm{sp}}}y_i
-
3^{\ell_{i+1}}y_{i+1}
=
q_{t_{i+1}^\star},
\qquad
i\pmod m.}
\tag{IA-R5.4}
```

The contracted circuit satisfies

```math
\boxed{
\det\mathcal C_{\mathrm{span}}=D,
\qquad
\operatorname{SNF}(\mathcal C_{\mathrm{span}})
=
\operatorname{diag}(1,\ldots,1,D).}
\tag{IA-R5.5}
```

Its adjacent pins are

```math
\boxed{
\begin{aligned}
y_i
&\equiv
2^{-n_i^{\mathrm{sp}}}q_{t_{i+1}^\star}
&&\pmod{3^{\ell_{i+1}}},\\
y_i
&\equiv
-3^{-\ell_i}q_{t_i^\star}
&&\pmod{2^{n_{i-1}^{\mathrm{sp}}}}.
\end{aligned}}
\tag{IA-R5.6}
```

Define the weighted bridge area and exact available budget by

```math
\operatorname{area}(L;\theta)
:=
\sum_{r=0}^{u-1}
\left(
1-2^{-L_r^{\mathrm K}}
\right)
\theta^{u-1-r},
```

```math
\operatorname{budget}(L)
:=
2^{\operatorname{ht}(L)}
\left[
1-
\left(2^{1/u}-1\right)
\operatorname{area}\left(L;2^{1/u}\right)
\right].
```

The exact positive span-area budget is

```math
\boxed{
\sum_{i=1}^m
2^{r_i^\star/u}
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
=
\operatorname{budget}(L).}
\tag{IA-R5.7}
```

It implies the repayment-mass coordinate floor

```math
\boxed{
\widetilde x_0\ge u,
\qquad
x_{\min}\ge
\frac{u}{2^{\operatorname{ht}(L)}}.}
\tag{IA-R5.8}
```

The low-height closest-row conclusion is

```math
\boxed{
0<\varepsilon_{n,u}<1,
\qquad
n=\lceil u\lambda_3\rceil.}
\tag{IA-R5.9}
```

At height one, the stronger quantitative estimate is

```math
\boxed{
\varepsilon_{n,u}
\le
u\log_2\left(1+\frac{2}{3u}\right)
<
\frac{2}{3\log2}
<
1.}
```

For $u\ge67$,

```math
\boxed{
\frac zu
=
\lambda_3-1+\frac{\varepsilon_{n,u}}u,
\qquad
\frac12<\frac zu<\frac35.}
```

Consequently, the lower-mechanical increment word contains neither `00` nor `111`. Every contracted span satisfies

```math
\boxed{
\ell_i3^{\ell_i}
\left(
\Lambda_{n,u}^{1/u}-1
\right)
\le
3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\le
Q_L^{\mathrm K}(2^{1/u})
\le
2^{\operatorname{ht}(L)}
\le4,
\qquad
y_i
\le
\frac{4}{
3\left(\Lambda_{n,u}^{1/u}-1\right)
}.}
\tag{IA-R5.10}
```

If the reduced fraction $n/u$ is not a continued-fraction convergent of $\lambda_3$, then

```math
\boxed{
\Lambda_{n,u}^{1/u}-1
\ge
\frac{\log2}{2u^2},
\qquad
\ell_i3^{\ell_i}
\le
\frac{8u^2}{\log2}.}
\tag{IA-R5.11}
```

Hence

```math
\max_i\ell_i
\le
2\log_3u+O(1),
\qquad
\#\operatorname{Src}(Q_L^{\mathrm K})
\ge
\frac{u}{2\log_3u+O(1)}.
```

Put

```math
c_G:=1+\frac2{\log3},
\qquad
C_G:=7200(3.409+1.705)\log3,
```

```math
\mathcal L_G(u)
:=
C_G
\max\{\log(c_Gu)+3.1,1000\}.
```

For every closest row, including upper convergents, the imported Gouillon estimate gives

```math
\boxed{
\Lambda_{n,u}^{1/u}-1
\ge
\frac{e^{-\mathcal L_G(u)}}u,
\qquad
\ell_i3^{\ell_i}
\le
4u e^{\mathcal L_G(u)}.}
\tag{IA-R5.12}
```

Consequently the largest span has length $O(\log u)$ and

```math
\#\operatorname{Src}(Q_L^{\mathrm K})
=
\Omega\left(\frac{u}{\log u}\right)
```

along every sequence in this low-height closest-row domain.

#### Proof

The identity

```math
f_1\beta_{Q_L^{\mathrm K}}^{(2)}
=
Q_L^{\mathrm K}
\quad\text{in }\mathbb Z[X]/(P_2)
```

and coefficient comparison in temporal order give (IA-R5.1). Iteration across a zero-source run gives

```math
2^{\ell+\sum a_t}\beta_t^{\mathrm{temp}}
=
3^\ell\beta_{t+\ell}^{\mathrm{temp}}.
```

Coprimality of two and three gives the divisibility in (IA-R5.2), while full support and integrality give its size bound.

Across a zero source, (IA-R5.1) shows that adjacent repayment coefficients have the same sign. Across a sign-changing edge,

```math
\left|q_{t+1}\right|
=
2^{1+a_t}
\left|\beta_t^{\mathrm{temp}}\right|
+
3
\left|\beta_{t+1}^{\mathrm{temp}}\right|
\ge5.
```

The height-at-most-two boundary alphabet has at most one coefficient of magnitude at least five. A zero-free cyclic sequence has an even number of sign changes, so none occurs. Since

```math
\beta_{Q_L^{\mathrm K}}^{(2)}(1)
=
\widetilde x_0
>
0,
```

all coefficients are positive. Applying the definition of $\partial^{\mathrm K}$ to the scaled orbit coordinates gives

```math
[X^{u-r}]\beta_{Q_L^{\mathrm K}}^{(2)}
=
\widetilde x_r-\widetilde x_{r-1}
\quad(1\le r<u),
```

and

```math
[X^0]\beta_{Q_L^{\mathrm K}}^{(2)}
=
2\widetilde x_0-\widetilde x_{u-1}.
```

This proves (IA-R5.3).

Iterating (IA-R5.1) from $t_i^\star$ to $t_{i+1}^\star$ gives

```math
2^{n_i^{\mathrm{sp}}}
\beta_{t_i^\star}^{\mathrm{temp}}
-
3^{\ell_i}
\beta_{t_{i+1}^\star}^{\mathrm{temp}}
=
3^{\ell_i-1}q_{t_{i+1}^\star}.
```

The divisibility in (IA-R5.2) and the definition of $y_i$ give (IA-R5.4). In the determinant expansion of $\mathcal C_{\mathrm{span}}$, the diagonal permutation contributes $2^n$ and the cyclic permutation contributes $-3^u$. A proper minor supported on the diagonal is a power of two, while a complementary proper minor supported on the cyclic off-diagonal is a power of three. Their gcd is one, so the Smith divisibility chain proves (IA-R5.5). Reduction of (IA-R5.4) modulo its two coprime edge coefficients proves (IA-R5.6).

At $2^{1/u}$, the source-free response on each span is a geometric progression. Summing those progressions gives the left side of (IA-R5.7). Direct evaluation of $Q_L^{\mathrm K}=\partial^{\mathrm K}\mathbf v(L)$ gives

```math
Q_L^{\mathrm K}(2^{1/u})
=
\operatorname{budget}(L),
```

which proves the identity. Positivity and integrality make all $u$ repayment coefficients at least one, so their sum is $\widetilde x_0\ge u$. The factor-two ordering and the definition of $\widetilde x_r$ then give (IA-R5.8).

For height one, torus closure and (IA-R5.8) give

```math
\varepsilon_{n,u}
\le
u\log_2\left(1+\frac{2}{3u}\right)
<
\frac{2}{3\log2}
<
1.
```

For height two, suppose $\varepsilon_{n,u}>1$. Set, within this paragraph only,

```math
\theta:=2^{1/u},
\qquad
\eta:=\Lambda_{n,u}^{1/u}.
```

Then $\eta-1>\theta-1$. The budget identity, the pointwise bound

```math
\operatorname{area}(L;\theta)
\ge
\operatorname{area}(L;1),
```

IA-R5.16, and IA-R5.17 give

```math
4
\ge
Q_L^{\mathrm K}(\theta)
+
4(\theta-1)\operatorname{area}(L;1)
>
3
+
6(\eta-1)(u-m)
+
\frac52(\theta-1)(m-1).
```

Because $6(\eta-1)>(5/2)(\theta-1)$, the right side is minimized at $m=u$. Hence

```math
4
>
3
+
\frac52
\left(2^{1/u}-1\right)
(u-1).
```

The added term exceeds one for $u=2$ directly and for $u\ge3$ from

```math
2^{1/u}-1>\frac{\log2}{u}.
```

The case $u=1$ is immediate, so this is a contradiction. Irrationality of $\lambda_3$ rules out $\varepsilon_{n,u}=1$. Since $D>0$ already gives $\varepsilon_{n,u}>0$, this proves (IA-R5.9).

The identity

```math
\frac zu
=
\lambda_3-1+\frac{\varepsilon_{n,u}}u
```

and $u\ge67$ give $1/2<z/u<3/5$. Balancedness of the lower-mechanical word therefore forbids `00` and `111`. Each positive summand in (IA-R5.7) is at most $\operatorname{budget}(L)\le2^{\operatorname{ht}(L)}\le4$. Dropping positive factors and using

```math
\Lambda_{n,u}^{\ell_i/u}-1
\ge
\ell_i
\left(
\Lambda_{n,u}^{1/u}-1
\right)
```

proves (IA-R5.10).

Off the continued-fraction convergents, Legendre's theorem gives

```math
\frac{\varepsilon_{n,u}}u
\ge
\frac1{2u^2}.
```

Since $e^x-1\ge x$, this and (IA-R5.10) prove (IA-R5.11). The imported Gouillon estimate gives

```math
\varepsilon_{n,u}\log2
\ge
e^{-\mathcal L_G(u)}.
```

Applying $e^x-1\ge x$ again and then (IA-R5.10) proves (IA-R5.12). Taking logarithms bounds every $\ell_i$ by $O(\log u)$; because $\sum_i\ell_i=u$, the source-count lower bound follows. $\square$

### IA-R5.13 — Low-Height Normal Forms And Exact Span Reconstruction

**Status: Proved under the displayed row and bridge hypotheses; the normal forms require only legality, the integral reconstruction requires integer admissibility, and positivity requires least period and height at most two.**

If $\operatorname{ht}(L)=1$, put

```math
J:=\{r:L_r^{\mathrm K}=1\}.
```

If $\operatorname{ht}(L)=2$, put

```math
J_1:=\{r:L_r^{\mathrm K}\ge1\},
\qquad
J_2:=\{r:L_r^{\mathrm K}=2\}\subseteq J_1.
```

Then

```math
\operatorname{ht}(L)=1:
\qquad
Q_L^{\mathrm K}
=
2-\partial^{\mathrm K}\mathbf1_J,
\tag{IA-R5.13a}
```

and

```math
\operatorname{ht}(L)=2:
\qquad
Q_L^{\mathrm K}
=
4
-
2\partial^{\mathrm K}\mathbf1_{J_1}
-
\partial^{\mathrm K}\mathbf1_{J_2}.
\tag{IA-R5.13b}
```

At height one, the constant coefficient is $2$ or $3$, every internal nonzero coefficient belongs to $\{\pm1\}$, and the internal signs alternate across the endpoints of the linear intervals of $J$. At height two, the constant coefficient is $4$, $6$, or $7$, and every internal nonzero coefficient belongs to

```math
\{\pm1,\pm2,\pm3\}.
```

In both cases,

```math
\left|\operatorname{supp}(Q_L^{\mathrm K})\right|
=
\#\operatorname{Src}(Q_L^{\mathrm K}),
\qquad
Q_L^{\mathrm K}(1)
=
2^{\operatorname{ht}(L)}.
```

The contracted system (IA-R5.4) is equivalent to the full integral repayment problem: every integral solution $\mathbf y$ reconstructs each omitted coefficient of $\beta_{Q_L^{\mathrm K}}^{(2)}$ integrally by the zero-source recurrence, and every integral repayment contracts to that $\mathbf y$.

Each edge also satisfies

```math
\boxed{
\gcd(y_i,y_{i+1})
\mid
q_{t_{i+1}^\star}.}
\tag{IA-R5.13c}
```

Under the least-period low-height hypotheses, every $y_i>0$ and the signed compressed closure is

```math
\boxed{
\Lambda_{n,u}
=
\prod_{i=1}^m
\left(
1+
\frac{q_{t_i^\star}}{3^{\ell_i}y_i}
\right),}
\tag{IA-R5.13d}
```

equivalently

```math
\boxed{
\varepsilon_{n,u}
=
\sum_{i=1}^m
\log_2
\left(
1+
\frac{q_{t_i^\star}}{3^{\ell_i}y_i}
\right).}
\tag{IA-R5.13e}
```

#### Proof

At height one,

```math
v_r(L)=2-\mathbf1_J(r),
```

and at height two,

```math
v_r(L)
=
4-2\mathbf1_{J_1}(r)-\mathbf1_{J_2}(r).
```

Apply the linear boundary map $\partial^{\mathrm K}$ to obtain (IA-R5.13a)--(IA-R5.13b); coefficient comparison gives the alphabets and endpoint claims. The contraction and zero-source divisibility were proved in IA-R5.0. Iterating the zero-source recurrence in the reverse direction reconstructs all omitted coefficients without division by a nonunit, proving equivalence. Reducing one contracted edge modulo common divisors proves (IA-R5.13c). Finally divide (IA-R5.4) by $3^{\ell_{i+1}}y_{i+1}$ and multiply cyclically. The amplitude ratios telescope, proving (IA-R5.13d), and base-two logarithms give (IA-R5.13e). $\square$

### IA-R5.14 — Exact Span-Area Rearrangement Bounds

**Status: Proved whenever the dyadic repayment is coefficientwise positive; the amplitude-free bounds additionally require integrality.**

For every positive rational repayment,

```math
\boxed{
Q_L^{\mathrm K}(2^{1/u})
=
\sum_{i=1}^m
2^{r_i^\star/u}
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
=
\operatorname{budget}(L).}
\tag{IA-R5.14a}
```

Every term is positive, and

```math
\operatorname{area}\left(L;2^{1/u}\right)
\ge
\frac{
\#\operatorname{Src}(Q_L^{\mathrm K})-1
}{
2^{\operatorname{ht}(L)+1}
},
\tag{IA-R5.14b}
```

```math
Q_L^{\mathrm K}(2^{1/u})
\le
2^{\operatorname{ht}(L)}
-
\frac{
\#\operatorname{Src}(Q_L^{\mathrm K})-1
}{2}
\left(2^{1/u}-1\right).
\tag{IA-R5.14c}
```

Order the explicit positive quantities

```math
\left[
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(1)}^\downarrow
\ge\cdots\ge
\left[
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(m)}^\downarrow.
```

The distinct exponents $r_i^\star$ give

```math
\boxed{
Q_L^{\mathrm K}(2^{1/u})
\ge
\sum_{j=1}^m
2^{(j-1)/u}
\left[
y_i3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(j)}^\downarrow.}
\tag{IA-R5.14d}
```

If the repayment is integral, then $y_i\ge1$, so

```math
\boxed{
\sum_{j=1}^m
2^{(j-1)/u}
\left[
3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(j)}^\downarrow
\le
2^{\operatorname{ht}(L)}
-
\frac{m-1}{2}
\left(2^{1/u}-1\right),}
\tag{IA-R5.14e}
```

and

```math
\boxed{
u3^{u/m}
\left(
2^{\varepsilon_{n,u}/u}-1
\right)
\le
2^{\operatorname{ht}(L)}
-
\frac{m-1}{2}
\left(2^{1/u}-1\right).}
\tag{IA-R5.14f}
```

#### Proof

The geometric span decomposition and direct boundary evaluation in IA-R5.0 prove (IA-R5.14a). Scalar coarea gives

```math
\sum_r
\left(
1-2^{-L_r^{\mathrm K}}
\right)
=
\sum_{h\ge1}2^{-h}
\left|\{r:L_r^{\mathrm K}\ge h\}\right|.
```

Every nonempty linear component contributes an endpoint to the boundary. The closing coefficient has magnitude at least $2^{\operatorname{ht}(L)}$, while each of the other $m-1$ supported coefficients has magnitude at least one. This gives (IA-R5.14b), and substituting it into the budget identity gives (IA-R5.14c).

The $r_i^\star$ are distinct residues in $\{0,\ldots,u-1\}$. Rearrangement minimizes their weighted sum by pairing the largest explicit unweighted span quantities with $1,2^{1/u},\ldots,2^{(m-1)/u}$, proving (IA-R5.14d). Integrality gives $y_i\ge1$, proving (IA-R5.14e). Finally,

```math
\Lambda_{n,u}^{\ell/u}-1
\ge
\ell
\left(
\Lambda_{n,u}^{1/u}-1
\right),
```

and convexity gives

```math
\sum_i\ell_i3^{\ell_i}
\ge
u3^{u/m}.
```

These inequalities prove (IA-R5.14f). $\square$

### IA-R5.15 — CRT Amplitude Floors And Neutral-Segment Restrictions

**Status: Proved for every positive integral contracted system in the declared low-height domain.**

The adjacent pin modulus is

```math
\mathcal N_i^{\mathrm{pin}}
:=
2^{n_{i-1}^{\mathrm{sp}}}3^{\ell_{i+1}}.
```

Let $\mu_i^{\mathrm{pin}}\in[1,\mathcal N_i^{\mathrm{pin}}]$ be the least positive representative satisfying the two congruences in (IA-R5.6). Then

```math
\boxed{
y_i\ge\mu_i^{\mathrm{pin}}.}
\tag{IA-R5.15a}
```

With decreasing rearrangement denoted by a down arrow,

```math
\boxed{
\sum_{j=1}^m
2^{(j-1)/u}
\left[
\mu_i^{\mathrm{pin}}3^{\ell_i}
\left(
\Lambda_{n,u}^{\ell_i/u}-1
\right)
\right]_{(j)}^\downarrow
\le
\operatorname{budget}(L)
\le
2^{\operatorname{ht}(L)}
-
\frac{m-1}{2}
\left(2^{1/u}-1\right).}
\tag{IA-R5.15b}
```

If $y_i=y_{i+1}=1$, then

```math
\boxed{
\left(
n_i^{\mathrm{sp}},
\ell_{i+1},
q_{t_{i+1}^\star}
\right)
\in
\{(2,1,1),(1,1,-1),(3,2,-1)\}.}
\tag{IA-R5.15c}
```

A height-one contracted cycle cannot have every amplitude equal to one. More generally,

```math
\boxed{
2\mid q_{t_{i+1}^\star}
\Longrightarrow
2\mid y_{i+1},
\qquad
3\mid q_{t_{i+1}^\star}
\Longrightarrow
3\mid y_i.}
\tag{IA-R5.15d}
```

For every nonempty segment $I$ of consecutive contracted edges, repeated elimination gives

```math
2^{n(I)}y_{\mathrm{in}}
-
3^{\ell(I)}y_{\mathrm{out}}
=
\operatorname{source}(I),
\tag{IA-R5.15e}
```

where $n(I)$ and $\ell(I)$ are the summed physical and odd-step lengths and $\operatorname{source}(I)$ is the corresponding integral contracted source sum. If $\operatorname{source}(I)=0$, the first source of $I$ is divisible by three and its last source is even.

No nonempty proper segment of a height-one contracted circuit is neutral. At height two, the only neutral two-source motif using two internal sources is

```math
\boxed{
\left(
n(I),\ell(I),q_{\mathrm{first}},q_{\mathrm{last}}
\right)
=
(1,1,3,-2)}
\tag{IA-R5.15f}
```

or its simultaneous sign reverse.

#### Proof

The two pin moduli in (IA-R5.6) are coprime, so the Chinese remainder theorem gives a unique class modulo $\mathcal N_i^{\mathrm{pin}}$. Positivity proves (IA-R5.15a). Substitute this lower bound into IA-R5.14d and use IA-R5.14a--IA-R5.14c to prove (IA-R5.15b).

If two adjacent amplitudes are one, (IA-R5.4) becomes

```math
q_{t_{i+1}^\star}
=
2^{n_i^{\mathrm{sp}}}-3^{\ell_{i+1}}.
```

The positive solutions of $2^A-3^\ell=1$ and $3^\ell-2^A=1$ are respectively $(A,\ell)=(2,1)$ and $(1,1),(3,2)$, proving (IA-R5.15c). The height-one anchor is two or three and cannot equal such a difference, which proves the all-unit exclusion. Reduction of (IA-R5.4) modulo two and three proves (IA-R5.15d).

Successive substitution proves (IA-R5.15e). In its explicit source sum, only the first term need not contain a factor of three and only the last need not contain a factor of two. Neutrality therefore forces the endpoint divisibilities. The height-one alphabet has either anchor three and no even source, or anchor two and no source divisible by three, so no proper neutral segment exists. For two internal height-two sources, neutrality has the form

```math
2^Aq_{\mathrm{first}}
+
3^\ell q_{\mathrm{last}}
=
0,
\qquad
q_{\mathrm{first}},q_{\mathrm{last}}
\in
\{\pm1,\pm2,\pm3\}.
```

Unique factorization gives $A=\ell=1$ and the motif in (IA-R5.15f). $\square$

### IA-R5.16 — Baseline Span And Divisibility Cost

**Status: Proved under the family hypotheses with $\operatorname{ht}(L)=2$.**

Let $E_2$ and $E_3$ count occupied sources whose coefficients are divisible by two and three, respectively.

Then

```math
\boxed{
\sum_i
2^{r_i^\star/u}
3^{\ell_i-1}
\sum_{k=0}^{\ell_i-1}
\Lambda_{n,u}^{k/u}
\ge
\frac1{2^{1/u}-1}
+
2
\left(
u-\#\operatorname{Src}(Q_L^{\mathrm K})
\right),}
\tag{IA-R5.16a}
```

```math
\boxed{
\sum_i(y_i-1)
\ge
E_2+2E_3,}
\tag{IA-R5.16b}
```

and

```math
\boxed{
Q_L^{\mathrm K}(2^{1/u})
\ge
3
\left(
\Lambda_{n,u}^{1/u}-1
\right)
\left[
\frac1{2^{1/u}-1}
+
2
\left(
u-\#\operatorname{Src}(Q_L^{\mathrm K})
\right)
+
E_2+2E_3
\right].}
\tag{IA-R5.16c}
```

#### Proof

The spans partition all Knight exponent residues. A unit span pays its one $2^{1/u}$-weight exactly. For $\ell_i\ge2$, the quantity $\ell_i3^{\ell_i-1}$ exceeds the sum of its fewer than $2\ell_i$ assigned $2^{1/u}$-weights by at least $2(\ell_i-1)$. Summing and using

```math
\sum_{r=0}^{u-1}2^{r/u}
=
\frac1{2^{1/u}-1}
```

proves (IA-R5.16a). The divisibility implications in IA-R5.15d force one unit of amplitude cost for each even source and two for each source divisible by three; a joint hit costs at least five. This proves (IA-R5.16b). Substitution into the span identity IA-R5.14a proves (IA-R5.16c). $\square$

### IA-R5.17 — Three-Level Area–Pin Incidence

**Status: Proved under the family hypotheses with $\operatorname{ht}(L)=2$.**

Let $N_{01},N_{02},N_{12}$ count the $\#\operatorname{Src}(Q_L^{\mathrm K})-1$ ordinary internal transitions between the three Knight-height levels $0,1,2$.

Then

```math
\boxed{
3(E_2+2E_3)+4\operatorname{area}(L;1)
\ge
\frac52
\left(
\#\operatorname{Src}(Q_L^{\mathrm K})-1
\right).}
\tag{IA-R5.17}
```

#### Proof

The source alphabet gives

```math
E_2\ge N_{01},
\qquad
E_3\ge N_{02}.
```

If $N_h$ counts Knight residues at height $h$, then

```math
4\operatorname{area}(L;1)=2N_1+3N_2.
```

Charge half of each vertex weight to each of its at most two incident transition edges. This gives

```math
4\operatorname{area}(L;1)
\ge
N_{01}
+
\frac32N_{02}
+
\frac52N_{12}.
```

Add the pin costs and use

```math
N_{01}+N_{02}+N_{12}
=
\#\operatorname{Src}(Q_L^{\mathrm K})-1
```

to obtain (IA-R5.17). $\square$

### Consequences And Interfaces

The shared output to IA-R6 is the exact integral contracted circuit

```math
\mathcal C_{\mathrm{span}}\mathbf y=\mathbf q,
\qquad
\det\mathcal C_{\mathrm{span}}=D,
\qquad
\operatorname{SNF}(\mathcal C_{\mathrm{span}})
=
\operatorname{diag}(1,\ldots,1,D).
```

IA-R6 may apply prime-depth and chord-resonance arguments to this matrix. Its adjugate numerator vector and scalar elimination numerator are IA-R6-local objects and are not defined here.

### Open Boundary

Closest-row localization is not a cycle exclusion. This family does not prove a pin-perfect obstruction, a row-uniform determining radius, high-rank sign control, or nonexistence of nontrivial positive integer cycles. General sparse-boundary complexity beyond height two belongs to IA-R8.

## IA-R6 — Chord Resonance And Prime-Depth Arithmetic

### Definitions And Scope

Fix a coprime positive-determinant row

```math
1\le u<n,
\qquad
z=n-u,
\qquad
\gcd(n,u)=1,
\qquad
D=2^n-3^u>0.
```

The row excess is

```math
\varepsilon_{n,u}
:=
n-u\log_2 3
=
\log_2
\frac{2^n}{3^u}
>0.
```

Use the branch maps

```math
T_0(x):=\frac x2,
\qquad
T_1(x):=\frac{3x+1}{2}.
```

Choose $q_{\mathrm K},k_{\mathrm K}\in\mathbb Z$ with

```math
q_{\mathrm K}u-k_{\mathrm K}n=1.
```

The global Knight unit is

```math
\gamma
:=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}
\in
(\mathbb Z/D\mathbb Z)^\times.
```

It is the unique class satisfying

```math
\gamma^u=2,
\qquad
\gamma^n=3
\quad\text{in}\quad
\mathbb Z/D\mathbb Z.
```

For $p^e\parallel D$, write $\gamma_{p^e}$ for its image in $(\mathbb Z/p^e\mathbb Z)^\times$ and $\overline\gamma_p$ for its reduction in $\mathbb F_p^\times$. Define

```math
P_2(X):=X^u-2,
\qquad
P_3(X):=X^n-3,
\qquad
f_1(X):=2X^z-3.
```

The dyadic scaled-inverse cofactor is

```math
W^{(2)}
:=
\sum_{r=0}^{u-1}
3^{u-1-r}
\left(
2X^z
\right)^r,
\qquad
f_1W^{(2)}=D
\quad
\text{in }\mathbb Z[X]/(P_2).
```

For $Q\in\mathbb Z[X]$, put

```math
\operatorname{Res}_2(Q)
:=
\operatorname{Res}(Q,P_2),
\qquad
\operatorname{Res}_3(Q)
:=
\operatorname{Res}(Q,P_3).
```

When $p^e\parallel D$, the intrinsic capped valuation on $\mathbb Z/p^e\mathbb Z$ is

```math
v_{p,e}(x)
:=
\min\{e,v_p(\widetilde x)\},
```

where $\widetilde x$ is any integer lift. The distinguished Knight depth is

```math
\operatorname{depth}_p^{\mathrm K}(Q)
:=
v_{p,e}
\left(
Q(\gamma_{p^e})
\right).
```

The four branches of IA-R6.0 have distinct domains. Coprime row chord arithmetic uses only the row above. Rational chord geometry additionally uses a legal bridge with coefficientwise positive rational repayment. Contracted prime-depth rigidity uses a contracted span circuit arising from a bridge boundary, but does not assume repayment integrality. The finite-field chord criteria concern only the explicitly displayed low-cardinality chord equations.

### IA-R6.0 — Chord Resonance And Prime-Depth Span Theorem

**Status: Proved.**

For this master result, assume additionally that the row lies in the CBR strip $0<z<u$.

The mechanical increments used below are

```math
a_t
:=
\left\lfloor
\frac{(t+1)z}{u}
\right\rfloor
-
\left\lfloor
\frac{tz}{u}
\right\rfloor,
\qquad
t\in\mathbb Z/u\mathbb Z.
```

#### Coprime Row Chord Arithmetic

For $1\le k<u$, define the chord odd-step count, physical length, and determinant by

```math
u_k^{\mathrm{ch}}
:=
[kz^{-1}]_u
\in
\{1,\ldots,u-1\},
```

```math
n_k^{\mathrm{ch}}
:=
\frac{nu_k^{\mathrm{ch}}-k}{u},
\qquad
D_k^{\mathrm{ch}}
:=
2^{n_k^{\mathrm{ch}}}
-
3^{u_k^{\mathrm{ch}}}.
\tag{IA-R6.1}
```

Then

```math
\boxed{
2^{n_k^{\mathrm{ch}}}\gamma^k
\equiv
3^{u_k^{\mathrm{ch}}}
\pmod D,}
\tag{IA-R6.1a}
```

```math
\boxed{
1-\gamma^k
\equiv
2^{-n_k^{\mathrm{ch}}}
D_k^{\mathrm{ch}}
\pmod D,}
\tag{IA-R6.2}
```

and every endpoint chord based at $r\in\mathbb Z$ with exponent separation $k$ has the exact form

```math
\boxed{
\gamma^r-\gamma^{r+k}
\equiv
2^{-n_k^{\mathrm{ch}}}
D_k^{\mathrm{ch}}\gamma^r
\pmod D.}
\tag{IA-R6.3}
```

The chord determinant obeys the full prime-power resonance restriction

```math
\boxed{
\gcd(D,D_k^{\mathrm{ch}})
\mid
\gcd(2^k-1,3^k-1).}
\tag{IA-R6.4}
```

Thus, for the indices that lie in the defining range $1\le k<u$,

```math
\gcd(D,D_k^{\mathrm{ch}})
=1
\qquad
\left(
k\in\{1,2,3\},
\ k<u
\right).
```

Also $\gcd(D,D_4^{\mathrm{ch}})\mid5$ when $u\ge5$.

#### Positive Rational Chord Geometry

In the CBR maximum-root normalization, a legal bridge is an integral vector $L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ satisfying

```math
L_t\ge0,
\qquad
L_0=L_u=0,
\qquad
L_{t+1}\le L_t+a_t
\quad
\text{for every }t.
```

Define its reconstructed zero-gap word by

```math
g_t
:=
a_t+L_t-L_{t+1}
\in
\mathbb Z_{\ge0}.
```

Let $r_t=[tz]_u$ be its Knight rank, let $\pi$ be the inverse permutation, and put

```math
L_r^{\mathrm K}:=L_{\pi(r)},
\qquad
\operatorname{ht}(L)
:=
\max_tL_t
=
\max_rL_r^{\mathrm K},
\qquad
v_r(L):=
2^{\operatorname{ht}(L)-L_r^{\mathrm K}}.
```

Let

```math
\mathbf v(L)
:=
\left(
v_0(L),\ldots,v_{u-1}(L)
\right),
\qquad
\mathcal V_L(X)
:=
\sum_{r=0}^{u-1}
v_r(L)X^{u-1-r}.
```

For $V=(V_0,\ldots,V_{u-1})$, define

```math
\partial^{\mathrm K}V
:=
\left(
2V_0-V_{u-1}
\right)
+
\sum_{r=1}^{u-1}
\left(
V_r-V_{r-1}
\right)
X^{u-r}.
```

Let

```math
Q:=Q_L^{\mathrm K}
=
\partial^{\mathrm K}\mathbf v(L)
```

be the canonical bridge boundary polynomial. Its always-defined rational dyadic repayment is

```math
\beta_Q^{(2)}
:=
\frac1D
\left[
QW^{(2)}
\right]_{P_2}
\in
\mathbb Q[X]/(P_2).
```

Write its degree-bounded representative as

```math
\beta_Q^{(2)}
=
\sum_{r=0}^{u-1}
\boldsymbol\beta^{(2)}[Q]_rX^r.
```

Call $L$ integer admissible when the equivalent conditions

```math
\beta_Q^{(2)}
\in
\mathbb Z[X]/(P_2),
\qquad
Q(\gamma)\equiv0\pmod D
```

hold.

Assume the coefficients of $\beta_Q^{(2)}$ are positive, and let $U=(U_0,\ldots,U_{u-1})\in\mathbb Q^u$ be the unique inverse-boundary vector satisfying

```math
\beta_Q^{(2)}
=
\partial^{\mathrm K}U.
```

Then

```math
\boxed{
U_0<U_1<\cdots<U_{u-1}<2U_0.}
\tag{IA-R6.5}
```

The coordinates

```math
x_{\pi(r)}
:=
\frac{U_r}{v_r(L)}
```

form a positive rational odd-phase orbit satisfying the exact Collatz odd-step recurrence

```math
2^{g_t+1}x_{t+1}-3x_t=1,
\qquad
t\in\mathbb Z/u\mathbb Z.
```

They are positive odd integers when $L$ is integer admissible.

Let $w_{r,k}$ be the physical block of $u_k^{\mathrm{ch}}$ odd steps from phase $\pi(r)$ to phase $\pi([r+k]_u)$, and define its lifted endpoint by

```math
\widetilde U_{r+k}
:=
2^{\lfloor(r+k)/u\rfloor}
U_{[r+k]_u}.
```

For a rooted binary block $w=(w_0,\ldots,w_{B-1})$, let $T_w:=T_{w_{B-1}}\circ\cdots\circ T_{w_0}$ and put $o:=\sum_{j=0}^{B-1}w_j$. Define its translation numerator and partial closure budget by

```math
2^BT_w(x)
=
3^ox+\rho(w),
\qquad
\mathscr E(w;x)
:=
\log_2
\left(
1+\frac{\rho(w)}{3^ox}
\right).
```

Then

```math
\boxed{
2^{n_k^{\mathrm{ch}}}
\widetilde U_{r+k}
=
3^{u_k^{\mathrm{ch}}}U_r
+
v_r(L)\rho(w_{r,k}),}
\tag{IA-R6.6}
```

```math
\boxed{
2^{n_k^{\mathrm{ch}}}
\left(
\widetilde U_{r+k}-U_r
\right)
=
v_r(L)\rho(w_{r,k})
-
D_k^{\mathrm{ch}}U_r.}
\tag{IA-R6.7}
```

The exact partial closure budget is

```math
\boxed{
\mathscr E
\left(
w_{r,k};x_{\pi(r)}
\right)
=
\log_2
\frac{\widetilde U_{r+k}}{U_r}
+
\frac{
u_k^{\mathrm{ch}}\varepsilon_{n,u}-k
}{u},
\qquad
0
<
\mathscr E
\left(
w_{r,k};x_{\pi(r)}
\right)
<
\varepsilon_{n,u}.}
\tag{IA-R6.7a}
```

Every proper chord and its nonempty complement have positive closure mass, so

```math
\boxed{
\left|
\log_2
\frac{\widetilde U_{r+k}}{U_r}
-
\frac ku
\right|
<
\varepsilon_{n,u}.}
\tag{IA-R6.8}
```

In particular,

```math
\boxed{
2^{k/u-\varepsilon_{n,u}}
<
\frac{U_k}{U_0}
<
2^{k/u+\varepsilon_{n,u}}.}
\tag{IA-R6.9}
```

If

```math
\operatorname{inc}_r(U)
:=
\begin{cases}
U_{r+1}-U_r,&0\le r<u-1,\\
2U_0-U_{u-1},&r=u-1,
\end{cases}
```

then the adjacent specialization is

```math
\boxed{
\left|
\log_2
\left(
1+\frac{\operatorname{inc}_r(U)}{U_r}
\right)
-
\frac1u
\right|
<
\varepsilon_{n,u}.}
\tag{IA-R6.9a}
```

#### Contracted Prime-Depth Obstruction

Let $L$ now be a nonzero legal bridge with $\operatorname{ht}(L)\in\{1,2\}$, and let $Q=Q_L^{\mathrm K}$ be its boundary polynomial. Form its CBR-R9 contracted span circuit without assuming that $\beta_Q^{(2)}$ is integral or that the contracted solution is positive. For each temporal phase, define

```math
q_t
:=
\left[
X^{[zt]_u}
\right]Q,
\qquad
\operatorname{Src}(Q)
:=
\left\{
t\in\{0,\ldots,u-1\}:q_t\ne0
\right\}.
```

Enumerate $\operatorname{Src}(Q)$ cyclically as

```math
0\le
t_0^\star
<
\cdots
<
t_{m-1}^\star
<u,
\qquad
t_m^\star=t_0^\star+u,
```

where $m:=\#\operatorname{Src}(Q)$ and all resulting span subscripts are read modulo $m$. This is the local zero-based cyclic reindexing of the canonical increasing sequence $t_1^\star<\cdots<t_m^\star$; it is used solely to root $\Theta_0^{\mathrm{span}}$. Put

```math
\ell_i:=t_{i+1}^\star-t_i^\star,
\qquad
n_i^{\mathrm{sp}}
:=
\ell_i
+
\sum_{t=t_i^\star}^{t_{i+1}^\star-1}a_t,
\qquad
r_i^\star
:=
[zt_i^\star]_u,
```

and define the primitive repayment amplitudes and edge sources by

```math
y_i
:=
\frac{
\boldsymbol\beta^{(2)}[Q]_{r_i^\star}
}{
3^{\ell_i-1}
},
\qquad
q_i
:=
q_{t_{i+1}^\star},
\qquad
\mathbf y
:=
\left(
y_i
\right)_{i\in\mathbb Z/m\mathbb Z},
\qquad
\mathbf q
:=
\left(
q_i
\right)_{i\in\mathbb Z/m\mathbb Z}.
```

The contracted span circuit is

```math
\left(
\mathcal C_{\mathrm{span}}\mathbf y
\right)_i
:=
2^{n_i^{\mathrm{sp}}}y_i
-
3^{\ell_{i+1}}y_{i+1}
=
q_i,
\qquad
i\pmod m.
\tag{IA-R6.10}
```

No repayment-integrality or positivity hypothesis is imposed. Define the IA-R6-local numerator vector

```math
\mathbf N^{\mathrm{span}}
:=
\operatorname{adj}
\left(
\mathcal C_{\mathrm{span}}
\right)
\mathbf q.
```

For every $p\mid D$, let the bar on $\mathcal C_{\mathrm{span}}$ denote entrywise reduction modulo $p$. Then

```math
\boxed{
\operatorname{rank}_{\mathbb F_p}
\overline{\mathcal C_{\mathrm{span}}}
=
m-1.}
\tag{IA-R6.11}
```

Its left and right kernels are one-dimensional, and every nonzero vector in either kernel has full coordinate support. If $p^e\parallel D$, then

```math
\operatorname{depth}_p^{\mathrm K}(Q)
=
\min
\left\{
e,
\min_i
v_p
\left(
N_i^{\mathrm{span}}
\right)
\right\}.
```

Whenever $\operatorname{depth}_p^{\mathrm K}(Q)<e$,

```math
\boxed{
\mathcal C_{\mathrm{span}}
\frac{
\mathbf N^{\mathrm{span}}
}{
p^{\operatorname{depth}_p^{\mathrm K}(Q)}
}
\equiv
0
\pmod p,
\qquad
v_p
\left(
N_i^{\mathrm{span}}
\right)
=
\operatorname{depth}_p^{\mathrm K}(Q)
\quad
\text{for every }i.}
\tag{IA-R6.12}
```

Define the IA-R6-local scalar elimination numerator

```math
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right)
:=
\sum_{i=0}^{m-1}
q_i
\left(
\prod_{k=0}^{i-1}
3^{\ell_{k+1}}
\right)
\left(
\prod_{k=i+1}^{m-1}
2^{n_k^{\mathrm{sp}}}
\right).
\tag{IA-R6.13}
```

This is exactly the zeroth adjugate coordinate:

```math
N_0^{\mathrm{span}}
=
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right).
```

Then

```math
\boxed{
D y_0
=
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right),
\qquad
\mathcal C_{\mathrm{span}}\mathbf y
=
\mathbf q
\text{ has an integral solution}
\iff
D
\mid
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right).}
\tag{IA-R6.14}
```

Moreover,

```math
\boxed{
\operatorname{depth}_p^{\mathrm K}(Q)
=
\min
\left\{
e,
v_p
\left(
\Theta_0^{\mathrm{span}}
\left(
\mathbf q
\right)
\right)
\right\}.}
\tag{IA-R6.14a}
```

#### Finite-Field Chord Order And Cosets

For $p\mid D$,

```math
\boxed{
\left\langle
\overline\gamma_p
\right\rangle
=
\langle2,3\rangle,
\qquad
\operatorname{ord}_p
\left(
\overline\gamma_p
\right)
=
\operatorname{lcm}
\left(
\operatorname{ord}_p(2),
\operatorname{ord}_p(3)
\right).}
\tag{IA-R6.15}
```

Let $\ell\ge1$. A length-$\ell$ chord is resonant modulo $p$ exactly when

```math
\boxed{
\operatorname{ord}_p
\left(
\overline\gamma_p
\right)
\mid \ell.}
\tag{IA-R6.16}
```

If $\widehat\gamma\in\mathbb Z_p^\times$ reduces to $\overline\gamma_p$ and $\operatorname{ord}_p(\overline\gamma_p)\mid\ell$, then

```math
\boxed{
v_p
\left(
\widehat\gamma^\ell-1
\right)
=
v_p
\left(
\widehat\gamma^{
\operatorname{ord}_p(\overline\gamma_p)
}
-1
\right)
+
v_p
\left(
\frac \ell{
\operatorname{ord}_p(\overline\gamma_p)
}
\right).}
\tag{IA-R6.17}
```

Here $v_p(0):=+\infty$, so the identity also covers an exact root of unity.

A nonresonant chord of length $\ell$, phase

```math
r
\in
\mathbb Z/
\operatorname{ord}_p
\left(
\overline\gamma_p
\right)
\mathbb Z,
```

and dyadic layer weight $2^h$ with $h\in\mathbb Z_{\ge0}$ has value

```math
\boxed{
2^h\overline\gamma_p^r
\left(
1-\overline\gamma_p^\ell
\right)
\in
\left(
1-\overline\gamma_p^\ell
\right)
\left\langle
\overline\gamma_p
\right\rangle.}
\tag{IA-R6.17a}
```

For $c\in\mathbb F_p$, the anchored one-chord equation

```math
c
+
2^h\overline\gamma_p^r
\left(
1-\overline\gamma_p^\ell
\right)
=0
```

with a nonresonant chord has a phase solution exactly when

```math
\boxed{
-
\frac c{
2^h(1-\overline\gamma_p^\ell)
}
\in
\left\langle
\overline\gamma_p
\right\rangle.}
\tag{IA-R6.18}
```

If $c\in\langle\overline\gamma_p\rangle$, this is equivalent to $-(1-\overline\gamma_p^\ell)\in\langle\overline\gamma_p\rangle$ because $2^h$ already belongs to that subgroup.

Two nonresonant homogeneous chords with lengths $\ell_1,\ell_2\ge1$, phases

```math
r_1,r_2
\in
\mathbb Z/
\operatorname{ord}_p
\left(
\overline\gamma_p
\right)
\mathbb Z,
```

and dyadic weights $2^{h_1},2^{h_2}$ with $h_1,h_2\in\mathbb Z_{\ge0}$ satisfy

```math
2^{h_1}\overline\gamma_p^{r_1}
\left(
1-\overline\gamma_p^{\ell_1}
\right)
+
2^{h_2}\overline\gamma_p^{r_2}
\left(
1-\overline\gamma_p^{\ell_2}
\right)
=0
```

for some relative phase exactly when

```math
\boxed{
-
\frac{
1-\overline\gamma_p^{\ell_2}
}{
1-\overline\gamma_p^{\ell_1}
}
\in
\left\langle
\overline\gamma_p
\right\rangle.}
\tag{IA-R6.19}
```

For equal lengths this is equivalent to $-1\in\langle\overline\gamma_p\rangle$, hence to even $\operatorname{ord}_p(\overline\gamma_p)$.

#### Proof

The definition of $u_k^{\mathrm{ch}}$ gives

```math
u n_k^{\mathrm{ch}}
=
n u_k^{\mathrm{ch}}-k.
```

Using $\gamma^u=2$ and $\gamma^n=3$ proves IA-R6.1a, and rearrangement proves IA-R6.2--IA-R6.3. If $p^e$ divides both $D$ and $D_k^{\mathrm{ch}}$, then $p\nmid6$ and

```math
2^n=3^u,
\qquad
2^{n_k^{\mathrm{ch}}}
=
3^{u_k^{\mathrm{ch}}}
\quad
\text{modulo }p^e.
```

Raising these equalities in the two cross-orders and using $u n_k^{\mathrm{ch}}=n u_k^{\mathrm{ch}}-k$ gives $2^k=3^k=1$ modulo $p^e$. This proves IA-R6.4 at the full common prime-power depth.

For the rational branch, the Green identity gives $Q=f_1\beta_Q^{(2)}$ in $\mathbb Q[X]/(P_2)$. If

```math
\mathcal R_U(X)
:=
\sum_{r=0}^{u-1}
U_rX^{u-1-r},
```

then $Q=(X-1)\mathcal V_L$ and $\beta_Q^{(2)}=(X-1)\mathcal R_U$. The element $X-1$ is a unit modulo $P_2$, so cancellation gives $\mathcal V_L=f_1\mathcal R_U$. Coefficient comparison is the exact rational odd-step recurrence, while positivity of $\partial^{\mathrm K}U$ is equivalent to IA-R6.5. Integral admissibility is used only for the positive odd-integer upgrade.

Exact branch composition along $w_{r,k}$ gives IA-R6.6; subtraction using the definition of $D_k^{\mathrm{ch}}$ gives IA-R6.7. After division by $3^{u_k^{\mathrm{ch}}}U_r$, taking $\log_2$ and using

```math
n_k^{\mathrm{ch}}
-
u_k^{\mathrm{ch}}\log_2 3
=
\frac{
u_k^{\mathrm{ch}}\varepsilon_{n,u}-k
}{u}
```

gives IA-R6.7a. Closure budgets are additive under rooted block concatenation because the endpoint of the first block is the entrance of the second and the logarithmic orbit ratios telescope. Around the full return, the total physical length is $n$, the total odd-step count is $u$, and the endpoint equals the entrance, so the full closure budget is

```math
\log_2
\frac{2^n}{3^u}
=
\varepsilon_{n,u}.
```

The chord and its complement are proper positive blocks, so each has mass strictly between zero and this total. Subtracting the proportional row-excess share proves IA-R6.8 and its specializations IA-R6.9--IA-R6.9a.

For the contracted branch,

```math
\sum_{i=0}^{m-1}\ell_i=u,
\qquad
\sum_{i=0}^{m-1}n_i^{\mathrm{sp}}=n.
```

The cyclic determinant has only its all-diagonal and cyclic off-diagonal terms, so

```math
\det
\mathcal C_{\mathrm{span}}
=
2^n-3^u
=D.
```

An $(m-1)$-minor supported on diagonal entries is a power of two, while an $(m-1)$-minor supported on cyclic off-diagonal entries is a power of three. Their gcd is one. The determinantal-divisor chain therefore gives

```math
\operatorname{SNF}
\left(
\mathcal C_{\mathrm{span}}
\right)
=
\operatorname{diag}(1,\ldots,1,D).
```

This proves IA-R6.11 and the one-dimensional kernel statements. Both kernel recurrences have only powers of two and three as coefficients. Since $p\nmid6$, a nonzero kernel vector cannot have a zero coordinate. The adjugate identity gives

```math
\mathcal C_{\mathrm{span}}
\mathbf N^{\mathrm{span}}
=
D\mathbf q.
```

Divide by the least capped numerator depth and reduce modulo $p$. If the depth is less than $e$, the resulting kernel vector is nonzero and therefore has full support. Reconstruction of the full repayment numerator from the contracted circuit satisfies the exact occupied-source identities

```math
\left[
X^{r_i^\star}
\right]
\left[
QW^{(2)}
\right]_{P_2}
=
3^{\ell_i-1}
N_i^{\mathrm{span}}.
```

Every intermediate coefficient is reconstructed across a source-free span by relations whose nonzero coefficients are powers of two and three. These are $p$-adic units for $p\mid D$, so the reconstruction preserves the minimum capped $p$-depth. The exact dyadic Green numerator criterion identifies that minimum with $v_{p,e}(Q(\gamma_{p^e}))=\operatorname{depth}_p^{\mathrm K}(Q)$. This proves IA-R6.12.

Eliminating $y_1,\ldots,y_{m-1}$ proves IA-R6.13 and the scalar identity in IA-R6.14. If $D$ divides that scalar, the contracted equations propagate divisibility by $D$ through every adjugate coordinate because every coefficient is a unit modulo $D$. Thus $\mathbf y=\mathbf N^{\mathrm{span}}/D$ is integral. The same propagation at each capped prime-power depth proves IA-R6.14a.

Finally, the defining Bézout identity expresses $\overline\gamma_p$ as a product of integer powers of $2$ and $3$, while $2=\overline\gamma_p^u$ and $3=\overline\gamma_p^n$. This proves IA-R6.15. Multiplicative order and odd-prime LTE prove IA-R6.16--IA-R6.17. Dividing each declared chord equation by its nonzero chord factor reduces phase solvability to membership in $\langle\overline\gamma_p\rangle$, proving IA-R6.18--IA-R6.19. $\square$

### IA-R6.20 — Tame Distinguished-Root Norm Decomposition

**Status: Proved for coprime rows, prime powers $p^e\parallel D$ with $p\nmid un$, and arbitrary monic polynomials $Q\in\mathbb Z[X]$.**

The transfer resultant is

```math
\boxed{
\operatorname{Res}
\left(
P_2,f_1
\right)
=
\pm D.}
```

Let

```math
\widetilde\gamma_p^{(2)},
\widetilde\gamma_p^{(3)}
\in
\mathbb Z_p
```

be the unique tame Hensel lifts satisfying

```math
\left(
\widetilde\gamma_p^{(2)}
\right)^u
=2,
\qquad
\left(
\widetilde\gamma_p^{(3)}
\right)^n
=3,
\qquad
\widetilde\gamma_p^{(2)}
\equiv
\widetilde\gamma_p^{(3)}
\equiv
\gamma_{p^e}
\pmod{p^e}.
```

In a common finite extension containing the required roots of unity, normalize all valuations by $v_p(p)=1$. Then

```math
v_p
\left(
f_1
\left(
\widetilde\gamma_p^{(2)}\zeta
\right)
\right)
=0
\qquad
\text{for every }
\zeta\in\mu_u\setminus\{1\},
```

and

```math
\boxed{
v_p
\left(
f_1
\left(
\widetilde\gamma_p^{(2)}
\right)
\right)
=e.}
```

Thus the full $p$-adic intersection multiplicity of $P_2$ and $f_1$ lies on the distinguished branch, and every off-distinguished root of $P_2$ is transverse to $f_1$.

Define the tame off-distinguished contributions

```math
\operatorname{off}_p^{(2)}(Q)
:=
\sum_{\zeta\in\mu_u\setminus\{1\}}
v_p
\left(
Q
\left(
\widetilde\gamma_p^{(2)}\zeta
\right)
\right),
```

```math
\operatorname{off}_p^{(3)}(Q)
:=
\sum_{\xi\in\mu_n\setminus\{1\}}
v_p
\left(
Q
\left(
\widetilde\gamma_p^{(3)}\xi
\right)
\right).
```

Then the capped all-root depths decompose as

```math
\boxed{
\begin{aligned}
\operatorname{depth}_p^{(2)}(Q)
&:=
\min
\left\{
e,
v_p
\left(
\operatorname{Res}_2(Q)
\right)
\right\}\\
&=
\min
\left\{
e,
\operatorname{depth}_p^{\mathrm K}(Q)
+
\operatorname{off}_p^{(2)}(Q)
\right\},
\\[1ex]
\operatorname{depth}_p^{(3)}(Q)
&:=
\min
\left\{
e,
v_p
\left(
\operatorname{Res}_3(Q)
\right)
\right\}\\
&=
\min
\left\{
e,
\operatorname{depth}_p^{\mathrm K}(Q)
+
\operatorname{off}_p^{(3)}(Q)
\right\}.
\end{aligned}}
```

#### Proof

Since $P_3=X^zP_2+f_1$ and $\gcd(z,u)=1$, the values $\alpha^z$, as $\alpha$ runs through the roots of $P_2$, run through all roots of $X^u-2^z$. Therefore

```math
\operatorname{Res}(P_2,f_1)
=
\prod_{\alpha:\,P_2(\alpha)=0}
\left(
2\alpha^z-3
\right)
=
(-1)^{u+1}
\left(
2^{u+z}-3^u
\right)
=
(-1)^{u+1}D.
```

Tameness makes the distinguished $u$th root simple. Modulo $p$,

```math
f_1
\left(
\widetilde\gamma_p^{(2)}\zeta
\right)
\equiv
3
\left(
\zeta^z-1
\right).
```

Because $\gcd(z,u)=1$ and $p\nmid u$, this is nonzero for $\zeta\ne1$. The total resultant valuation is $e$, so the distinguished factor has valuation $e$. Product formulas for $\operatorname{Res}_2(Q)$ and $\operatorname{Res}_3(Q)$ split each valuation into its distinguished factor and the displayed off-distinguished sum. Since

```math
\widetilde\gamma_p^{(2)}
\equiv
\widetilde\gamma_p^{(3)}
\equiv
\gamma_{p^e}
\pmod{p^e},
```

both distinguished evaluations have capped valuation

```math
v_{p,e}
\left(
Q(\gamma_{p^e})
\right)
=
\operatorname{depth}_p^{\mathrm K}(Q).
```

Capping at $e$ gives the two depth identities. $\square$

The two Hensel lifts generally differ beyond modulus $p^e$ and must not be identified. This result makes no off-root assertion at wild primes $p\mid un$.

### IA-R6.21 — Diagonal/Off-Diagonal Factorization And Degree Budget

**Status: Proved.** The common-factor and coprimality statements hold for every coprime row, every $p\mid D$, and every monic $Q\in\mathbb Z[X]$; the degree-budget and valuation consequences additionally assume $p\nmid un$.

Here and below, a bar over an integral polynomial denotes coefficientwise reduction in $\mathbb F_p[X]$. For $p\mid D$,

```math
\boxed{
\gcd_{\mathbb F_p[X]}
\left(
\overline{P_2},
\overline{P_3}
\right)
=
X-\overline\gamma_p.}
```

Define

```math
G_p^{(2)}
:=
\gcd_{\mathbb F_p[X]}
\left(
\overline Q,
\overline{P_2}
\right),
\qquad
G_p^{(3)}
:=
\gcd_{\mathbb F_p[X]}
\left(
\overline Q,
\overline{P_3}
\right),
```

with all gcds monic, and put

```math
\iota_p(Q)
:=
\begin{cases}
1,&\overline Q(\overline\gamma_p)=0,\\
0,&\overline Q(\overline\gamma_p)\ne0.
\end{cases}
```

There are unique monic factors $G_{p,\mathrm{off}}^{(2)}$ and $G_{p,\mathrm{off}}^{(3)}$ such that

```math
G_p^{(q)}
=
\left(
X-\overline\gamma_p
\right)^{\iota_p(Q)}
G_{p,\mathrm{off}}^{(q)}
\qquad
(q\in\{2,3\}),
```

and

```math
\boxed{
\gcd_{\mathbb F_p[X]}
\left(
G_{p,\mathrm{off}}^{(2)},
G_{p,\mathrm{off}}^{(3)}
\right)
=1.}
```

Moreover,

```math
\boxed{
p\mid\operatorname{Res}_q(Q)
\iff
\deg G_p^{(q)}>0
\qquad
(q\in\{2,3\}).}
```

At a wild prime, the label $\mathrm{off}$ means only that the one common distinguished factor has been removed. A higher multiplicity at $X=\overline\gamma_p$ may remain on one side, but not on both.

For the tame degree budget, define for $m\in\{u,n\}$

```math
\operatorname{mindeg}_p(m)
:=
\min_{\substack{\ell\mid m,\ \ell\text{ prime}\\ \ell\ne p}}
\operatorname{ord}_\ell(p),
```

with value $+\infty$ if the index set is empty. Then

```math
\deg Q-\iota_p(Q)
<
\operatorname{mindeg}_p(u)
\Longrightarrow
G_{p,\mathrm{off}}^{(2)}=1,
```

```math
\deg Q-\iota_p(Q)
<
\operatorname{mindeg}_p(n)
\Longrightarrow
G_{p,\mathrm{off}}^{(3)}=1,
```

and

```math
\deg Q-\iota_p(Q)
<
\operatorname{mindeg}_p(u)
+
\operatorname{mindeg}_p(n)
\Longrightarrow
G_{p,\mathrm{off}}^{(2)}=1
\text{ or }
G_{p,\mathrm{off}}^{(3)}=1.
```

Together with IA-R6.20, these imply

```math
\deg Q-\iota_p(Q)
<
\min
\left\{
\operatorname{mindeg}_p(u),
\operatorname{mindeg}_p(n)
\right\}
\Longrightarrow
\operatorname{depth}_p^{(2)}(Q)
=
\operatorname{depth}_p^{(3)}(Q)
=
\operatorname{depth}_p^{\mathrm K}(Q),
```

and

```math
\deg Q-\iota_p(Q)
<
\operatorname{mindeg}_p(u)
+
\operatorname{mindeg}_p(n)
\Longrightarrow
\min
\left\{
\operatorname{depth}_p^{(2)}(Q),
\operatorname{depth}_p^{(3)}(Q)
\right\}
=
\operatorname{depth}_p^{\mathrm K}(Q).
```

Consequently, if both all-root depths equal $e$ while $\operatorname{depth}_p^{\mathrm K}(Q)<e$, then

```math
\boxed{
\deg Q-\iota_p(Q)
\ge
\operatorname{mindeg}_p(u)
+
\operatorname{mindeg}_p(n).}
```

#### Proof

Scaling $X=\overline\gamma_pY$ changes the two binomials by nonzero scalar factors into $Y^u-1$ and $Y^n-1$. Since $\gcd(n,u)=1$,

```math
\gcd(Y^u-1,Y^n-1)=Y-1
```

in every characteristic, which proves the displayed binomial gcd. The common linear factor divides both $G_p^{(q)}$ exactly when $\overline Q(\overline\gamma_p)=0$. Removing it leaves coprime factors, proving the off-diagonal coprimality. The standard resultant common-factor criterion proves the resultant divisibility equivalence.

Under $p\nmid un$, both binomials are separable. Every nontrivial $m$th root of unity has degree at least $\operatorname{mindeg}_p(m)$ over $\mathbb F_p$. The two off-diagonal factors are coprime, and their product divides

```math
\frac{
\overline Q
}{
(X-\overline\gamma_p)^{\iota_p(Q)}
}.
```

Their degree sum is therefore at most $\deg Q-\iota_p(Q)$, proving the three degree-budget implications. A trivial off-diagonal factor makes the corresponding off-distinguished valuation in IA-R6.20 zero. This proves the two depth consequences, and contraposition gives the final boxed lower bound. $\square$

### IA-R6.22 — Modulus-Prime Linear Factor And Row-Gate Vacuity

**Status: Proved for every coprime row and every prime $p\mid D$.**

The finite-field Knight unit supplies the forced factors

```math
\boxed{
X-\overline\gamma_p
\mid
\overline{P_2},
\qquad
X-\overline\gamma_p
\mid
\overline{P_3}
\quad
\text{in }\mathbb F_p[X].}
```

The least degree of a monic irreducible factor of each binomial is therefore

```math
\boxed{
\min_{\phi\mid\overline{P_2}}
\deg\phi
=
\min_{\phi\mid\overline{P_3}}
\deg\phi
=1,}
```

where each minimum is over monic irreducible factors.

Consequently, for the positive cap-degree ceiling $z=n-u$, the row-wide condition that the least factor degree of $\overline{P_2}$ exceed $z$ is impossible at every modulus prime $p\mid D$. A cap-specific coprimality test

```math
\gcd_{\mathbb F_p[X]}
\left(
\overline Q,
\overline{P_2}
\right)
=1
```

can still certify $p\nmid\operatorname{Res}_2(Q)$ for that particular cap. The unmodified least factor degree cannot, however, provide a row-wide modulus-prime gate. Any viable factor-degree refinement must remove the distinguished linear factor or control whether the declared cap meets it.

#### Proof

The congruences

```math
\overline\gamma_p^u=2,
\qquad
\overline\gamma_p^n=3
```

give the displayed divisibilities directly. Thus both binomials have a linear factor, proving the least-factor identity and the stated negative boundary. $\square$

### Family Boundary

IA-R6 unifies arithmetic that is controlled by the determinant-$D$ Knight unit, but it does not merge the hypotheses of its branches:

- coprime row chord identities do not imply rational repayment positivity;
- rational chord geometry yields odd-integral coordinates only under integer admissibility;
- the contracted scalar criterion decides integrality of the declared span circuit, not legality or positivity of a reconstructed bridge;
- the one-chord and two-chord coset tests do not decide arbitrary many-chord legal sources;
- tame off-distinguished norm decompositions make no assertion at $p\mid un$; and
- the forced modulus-prime linear factor is a negative result for an unmodified row-wide least-factor gate, not a failure of cap-specific resultant tests.

## IA-R7 — Direct Row-Floor Bounds

### Definitions And Scope

Fix a row

```math
(n,u),
\qquad
n\ge2,
\qquad
1\le u<n,
\qquad
D=2^n-3^u>0.
```

For a rooted binary word $w$ of length $n$ and one-count $u$, let $\rho_j(w)$ be the translation numerator at cyclic root $j$ and put

```math
X_j(w):=\frac{\rho_j(w)}D.
```

The fixed-row floor is

```math
m_{\mathrm{mech}}(n,u)
:=
\max_{\substack{w\in\{0,1\}^n\\ \sum_jw_j=u}}
\min_{0\le j<n}X_j(w).
```

On the AB strip used below, the AB minimax theorem proves that this maximum is attained by the cyclic mechanical word, which justifies the canonical subscript. Define the top positive one-count at length $n$ by

```math
u_{\mathrm{top}}(n)
:=
\max\{u:2^n-3^u>0\}
=
\left\lfloor\frac n{\lambda_3}\right\rfloor,
\qquad
\lambda_3:=\log_2 3.
```

The certificate-local integers are

```math
n_{\mathrm{cert}}
:=
114{,}208{,}327{,}603,
\qquad
u_{\mathrm{cert}}
:=
72{,}057{,}431{,}990,
```

and the relevant upper continued-fraction approximants are

```math
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
:=
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670},
```

```math
\frac{p_{\mathrm{next}}}{q_{\mathrm{next}}}
:=
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991}.
```

These four decorated letters are family-local certificate data, not new global canonical symbols.

### IA-R7.0 — Strict One-Count Monotonicity

**Status: Proved for every fixed length and pair of positive-denominator rows in the displayed domain.**

Fix $n\ge2$. If

```math
1\le u'<u\le u_{\mathrm{top}}(n),
```

then

```math
\boxed{
m_{\mathrm{mech}}(n,u')
<
m_{\mathrm{mech}}(n,u).}
```

Consequently every positive-denominator row at length $n$ is bounded by the top positive row:

```math
m_{\mathrm{mech}}(n,u)
\le
m_{\mathrm{mech}}
\left(
n,u_{\mathrm{top}}(n)
\right).
```

#### Proof

It is enough to compare adjacent one-counts. Let $w$ be any word on row $(n,u-1)$, and change one zero-bit to a one-bit. At every cyclic root, every old positive term in the affine numerator remains unchanged or gains a factor of $3$, and the new one-bit contributes a positive term. Hence every rooted translation numerator strictly increases.

At the same time,

```math
0<D(n,u)<D(n,u-1).
```

Thus every cyclic coordinate of the modified word is strictly larger than the corresponding coordinate of $w$. Apply this construction to a row-$(n,u-1)$ maximizer, take the cyclic minimum, and then maximize over the row $(n,u)$. Iteration proves the result. $\square$

### IA-R7.1 — Direct Mechanical-Floor Envelope

**Status: Proved on every positive-denominator AB-strip row.**

If

```math
D>0,
\qquad
\frac32<\frac nu<2,
```

then

```math
\boxed{
m_{\mathrm{mech}}(n,u)
\le
\frac1{3\left(2^{n/u}/3-1\right)}
=
\frac1{3\left(2^{\bar\varepsilon_{n,u}}-1\right)},}
```

where

```math
\bar\varepsilon_{n,u}
=
\frac nu-\lambda_3.
```

#### Proof

Root the lower mechanical representative at the one-bit positions

```math
p_t
:=
\left\lfloor\frac{tn}{u}\right\rfloor,
\qquad
0\le t<u.
```

Set $r:=2^{n/u}/3>1$. Since $p_t\le tn/u$,

```math
\rho_0
=
\sum_{t=0}^{u-1}
2^{p_t}3^{u-1-t}
\le
3^{u-1}
\sum_{t=0}^{u-1}r^t.
```

The identities

```math
r^u-1
=
\frac{2^n-3^u}{3^u}
=
\frac D{3^u}
```

and

```math
\sum_{t=0}^{u-1}r^t
=
\frac{r^u-1}{r-1}
```

give

```math
\rho_0
\le
\frac D{3(r-1)}.
```

The AB minimax theorem identifies $m_{\mathrm{mech}}(n,u)$ with the mechanical cyclic floor, which is no greater than this rooted coordinate $\rho_0/D$. Finally, $2^{n/u}/3=2^{\bar\varepsilon_{n,u}}$. $\square$

### IA-R7.2 — Exact Continued-Fraction Certificate

**Status: Computer-assisted proved by exact rational arithmetic for the declared 40-term certificate.**

For $a\in\{2,3\}$, set

```math
y_a:=\frac{a-1}{a+1}.
```

The 40-term rational atanh enclosure

```math
2\sum_{k=0}^{39}
\frac{y_a^{2k+1}}{2k+1}
<
\log a
<
2\sum_{k=0}^{39}
\frac{y_a^{2k+1}}{2k+1}
+
\frac{2y_a^{81}}{81(1-y_a^2)}
```

induces exact rational bounds

```math
\underline{\lambda}_3
<
\lambda_3
<
\overline{\lambda}_3
```

and an exact rational lower bound

```math
0<\underline{\log2}<\log2.
```

They certify

```math
\boxed{
u_{\mathrm{top}}(n_{\mathrm{cert}})
=
u_{\mathrm{cert}}}
```

and the continued-fraction prefix

```math
[1;1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5].
```

Among all upper rationals $p/q>\lambda_3$ with $q\le u_{\mathrm{cert}}$, the least positive gap $p/q-\lambda_3$ is attained by $p_{\mathrm{cert}}/q_{\mathrm{cert}}$. The next upper semiconvergent is $p_{\mathrm{next}}/q_{\mathrm{next}}$, with

```math
q_{\mathrm{next}}
=
u_{\mathrm{cert}}+1.
```

The exact threshold comparison is

```math
\boxed{
3\cdot2^{71}\,
\underline{\log2}
\left(
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
-
\overline{\lambda}_3
\right)
>1.}
```

#### Certificate derivation and reproducibility

The displayed atanh remainder is a positive geometric tail bound. Dividing the rational enclosures for $\log3$ by those for $\log2$ gives $[\underline{\lambda}_3,\overline{\lambda}_3]$. Exact interval continued-fraction arithmetic gives the common prefix and exact convergent and semiconvergent data. Both interval endpoints give the same value of $\lfloor n_{\mathrm{cert}}/\lambda_3\rfloor$, and direct rational comparison proves the boxed threshold inequality.

The exact implementation is [`collatz/cycle_bounds.py`](../../../../collatz/cycle_bounds.py), and its focused certificate checks are [`tests/test_cycle_bounds.py`](../../../../tests/test_cycle_bounds.py). They use integer and `Fraction` arithmetic only; no floating-point comparison is part of the proof.

### IA-R7.3 — Exact Finite Top-Row Floor Theorem

**Status: Computer-assisted proved for every integer $2\le n\le n_{\mathrm{cert}}$.**

For every

```math
2\le n\le n_{\mathrm{cert}},
```

one has

```math
\boxed{
m_{\mathrm{mech}}
\left(
n,u_{\mathrm{top}}(n)
\right)
<2^{71}.}
```

Together with IA-R7.0, every positive-denominator row in the same length range satisfies

```math
\boxed{
m_{\mathrm{mech}}(n,u)
<2^{71}.}
```

#### Proof

The three initial top rows are exact:

```math
m_{\mathrm{mech}}(2,1)=1,
\qquad
m_{\mathrm{mech}}(3,1)=\frac15,
\qquad
m_{\mathrm{mech}}(4,2)=1.
```

For $n\ge5$, elementary slope estimates give

```math
n-u_{\mathrm{top}}(n)
\le
u_{\mathrm{top}}(n)
<
2\left(n-u_{\mathrm{top}}(n)\right),
```

with strict left inequality. Thus the top row lies in the IA-R7.1 AB strip.

If $n\le n_{\mathrm{cert}}$, then $u_{\mathrm{top}}(n)\le u_{\mathrm{cert}}$. The one-sided best-approximation theorem and IA-R7.2 imply

```math
\bar\varepsilon_{n,u_{\mathrm{top}}(n)}
\ge
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
-
\lambda_3
>
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
-
\overline{\lambda}_3.
```

For $x>0$, $e^x-1\ge x$. Hence

```math
2^{\bar\varepsilon_{n,u_{\mathrm{top}}(n)}}-1
\ge
\bar\varepsilon_{n,u_{\mathrm{top}}(n)}\log2
>
\underline{\log2}
\left(
\frac{p_{\mathrm{cert}}}{q_{\mathrm{cert}}}
-
\overline{\lambda}_3
\right).
```

The exact threshold comparison in IA-R7.2 and the envelope in IA-R7.1 now give the strict $2^{71}$ bound. IA-R7.0 transfers it from the top row to every lower positive row. $\square$

### IA-R7.4 — Exact Endpoint Of The Present Certificate

**Status: Computer-assisted proved by exact rational arithmetic for the declared direct-envelope certificate.**

The first upper semiconvergent after the denominator range used in IA-R7.2 has

```math
p_{\mathrm{next}}
=
n_{\mathrm{cert}}+1,
\qquad
q_{\mathrm{next}}
=
u_{\mathrm{cert}}+1.
```

The same exact logarithm enclosure gives

```math
u_{\mathrm{top}}(p_{\mathrm{next}})
=
q_{\mathrm{next}}.
```

At that next top row, the exact sufficient margin satisfies

```math
\boxed{
0
<
3\cdot2^{71}\,
\underline{\log2}
\left(
\frac{p_{\mathrm{next}}}{q_{\mathrm{next}}}
-
\overline{\lambda}_3
\right)
<1.}
```

Its decimal value is approximately $0.542$. Therefore $n_{\mathrm{cert}}$ is the exact last length reached by this particular one-sided continued-fraction certificate combined with the IA-R7.1 envelope at the numerical threshold $2^{71}$.

#### Scope boundary

The strict inequality above proves failure of a sufficient certificate, not failure of the desired row-floor inequality. In particular, it does not prove

```math
m_{\mathrm{mech}}
\left(
n_{\mathrm{cert}}+1,
u_{\mathrm{top}}(n_{\mathrm{cert}}+1)
\right)
\ge2^{71}.
```

It also does not show that a sharper mechanical-floor estimate, a different one-sided approximation argument, or a larger numerical threshold must stop at the same row.

### Family Boundary

IA-R7 proves a row reduction, an analytic mechanical-floor envelope, an exact finite certificate, the resulting finite row-floor theorem, and the exact boundary of that certificate. The family is independent of any assertion that integers below $2^{71}$ reach the trivial cycle.

Consequently IA-R7.3 is a row-floor theorem, not by itself a cycle-exclusion theorem. Turning it into a positive-cycle exclusion additionally requires an imported verified-basin theorem and the argument that a cycle coordinate below that basin ceiling must lie on the trivial cycle. The stronger external positive-cycle length theorem belongs to IA-R9 and is not derived from IA-R7.

## IA-R8 — Boundary Complexity And Exclusion

### Definitions And Scope

Fix a coprime positive-$D$ row in the IA strip:

```math
\gcd(n,u)=1,
\qquad
z=n-u,
\qquad
0<z<u,
\qquad
D=2^n-3^u>0.
```

Let

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
r_t:=[tz]_u,
```

and let $\pi$ invert $t\mapsto r_t$. For a legal bridge $L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ rooted by $L_0=0$, use the canonical Knight profile

```math
L_r^{\mathrm K}:=L_{\pi(r)},
\qquad
M:=\operatorname{ht}(L),
\qquad
K:=\operatorname{plat}_{\mathrm K}(L).
```

Its dyadic profile and canonical boundary are

```math
v_r(L):=2^{M-L_r^{\mathrm K}},
\qquad
\mathbf v(L):=(v_0(L),\ldots,v_{u-1}(L)),
```

```math
Q_L^{\mathrm K}
:=
\partial^{\mathrm K}\mathbf v(L),
```

where

```math
\partial^{\mathrm K}v
:=
(2v_0-v_{u-1})
+
\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r}.
```

For an arbitrary polynomial

```math
Q(X)=\sum_{r=0}^{u-1}q_rX^r\in\mathbb Z[X],
```

write its support and height as

```math
\operatorname{supp}(Q):=\{r:q_r\ne0\},
\qquad
\lVert Q\rVert_\infty:=\max_r|q_r|.
```

Its Knight-ordered and dual coefficient-zero sets are

```math
\mathcal Z_{\mathrm K}(Q)
:=
\left\{
t\in\mathbb Z/u\mathbb Z:
[X^{[tz]_u}]Q=0
\right\},
```

```math
\mathcal Z_{\mathrm{dual}}(Q)
:=
\left\{
t\in\mathbb Z/n\mathbb Z:
[X^{[tu]_n}]Q=0
\right\}.
```

For a cyclic set $S$, $\ell_\circ(S)$ is the longest cyclic-interval length contained in $S$.

Choose the global Knight unit

```math
\gamma\in(\mathbb Z/D\mathbb Z)^\times,
\qquad
\gamma^u=2,
\qquad
\gamma^n=3.
```

A circuit polynomial is **admissible** when $Q(\gamma)\equiv0\pmod D$. For a bridge boundary, IA-R2 gives

```math
Q_L^{\mathrm K}(\gamma)\equiv0\pmod D
\Longleftrightarrow
D\mid\rho(L).
```

Under admissibility, the dyadic and ternary rational repayment representatives from IA-R3 are integral:

```math
\beta_Q^{(2)}
=
\mathsf G_{f_1}^{(2)}Q
=
\frac1D[QW^{(2)}]_{P_2},
```

```math
\beta_Q^{(3)}
=
\mathsf G_{P_2}^{(3)}Q
=
-\frac1D[QW^{(3)}]_{P_3}.
```

The external inputs used below are Michel Laurent's Corollary 2 and Gouillon's Corollary 2.3, in exactly the specializations displayed in IA-R8.2. No assertion in this file extends either estimate beyond those declared hypotheses.

### Imported Canonical Foundations

The following proved canonical results are used without changing their scope.

1. **IA-R2 canonical boundary reconstruction.** For every nonzero legal bridge in the displayed row domain,

   ```math
   \lvert\operatorname{supp}(Q_L^{\mathrm K})\rvert
   =
   \operatorname{plat}_{\mathrm K}(L),
   \qquad
   \lVert Q_L^{\mathrm K}\rVert_1
   \le
   (K+1)2^M-K.
   ```

2. **IA-R3 exact integral repayment.** Admissibility is equivalent to integrality of the unique repayment representative, and its Knight-order coefficients satisfy the exact recurrence used below.

3. **IA-R3.36 all-gap packing.** For a least-period integer-admissible legal bridge, if

   ```math
   \delta_{\mathrm{row}}:=\frac D{2^n}
   ```

is used as a theorem-local abbreviation, then

   ```math
   3^{\lceil u/K\rceil-1}
   <
   \frac{2K\lVert Q_L^{\mathrm K}\rVert_\infty}
   {3\delta_{\mathrm{row}}},
   ```

and

   ```math
   3^{\lceil u/K\rceil-1}
   <
   \frac{2}{3\delta_{\mathrm{row}}}
   \left((K+1)2^M-K\right).
   ```

These imports are structural prerequisites, not conclusions newly proved in IA-R8.

### IA-R8.0 — Unit-Free Row-Uniform Boundary Complexity

**Status: Proved** for least-period integer-admissible nonzero legal bridges in the displayed row domain, using Gouillon's imported estimate. No coefficientwise $3$-adic-unit hypothesis is imposed.

Put

```math
H_Q:=\lVert Q_L^{\mathrm K}\rVert_\infty,
\qquad
c_{\mathrm{LF}}:=1+\frac2{\log3},
```

and

```math
C_{\mathrm G}
:=
7200(3.409+1.705)\log3
<
40{,}452.
```

Every bridge in the stated domain obeys

```math
\boxed{
\left(
\left\lceil\frac uK\right\rceil-1
\right)\log3
<
C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}
+
\log\left(\frac{4KH_Q}{3}\right).}
\tag{IA-R8.0a}
```

It also obeys the bridge-height form

```math
\boxed{
\left(
\left\lceil\frac uK\right\rceil-1
\right)\log3
<
C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}
+
\log\left(
\frac43\left((K+1)2^M-K\right)
\right).}
\tag{IA-R8.0b}
```

In particular,

```math
\left(\frac uK-1\right)\log3
<
C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}
+
M\log2
+
\log\left(\frac{4(K+1)}3\right).
\tag{IA-R8.0c}
```

Consequently, along every sequence in this domain with $u\to\infty$,

```math
\boxed{
\begin{aligned}
K\left(\log H_Q+\log u\right)&=\Omega(u),\\
K\left(M+\log u\right)&=\Omega(u).
\end{aligned}}
\tag{IA-R8.0d}
```

The height-one specialization is

```math
\boxed{
M=1
\Longrightarrow
K=\Omega\left(\frac{u}{\log u}\right).}
\tag{IA-R8.0e}
```

#### Proof

Use the theorem-local natural-log separation

```math
\mathcal L:=n\log2-u\log3>0.
```

Because $0<z<u$, the row lies in the Gouillon specialization's strip $z\le u$. That imported estimate gives

```math
\log\mathcal L
\ge
-C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}.
```

Since

```math
\delta_{\mathrm{row}}
=
1-e^{-\mathcal L},
```

the elementary estimates

```math
1-e^{-\mathcal L}\ge\frac{\mathcal L}{2}
\quad(0<\mathcal L\le1),
\qquad
1-e^{-\mathcal L}>\frac12
\quad(\mathcal L\ge1)
```

give

```math
\log\frac1{\delta_{\mathrm{row}}}
\le
\log2
+
C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}.
```

Insert this estimate into the two imported IA-R3.36 packing inequalities. The first gives (IA-R8.0a), and the second gives (IA-R8.0b). The inequalities

```math
\left\lceil\frac uK\right\rceil-1
\ge
\frac uK-1,
\qquad
(K+1)2^M-K\le(K+1)2^M
```

give (IA-R8.0c).

Finally, $K\le u$, so $\log(K+1)=O(\log u)$, and the Gouillon maximum is $O(\log u)$ as $u\to\infty$. Rearranging (IA-R8.0a) and (IA-R8.0c) proves (IA-R8.0d). Setting $M=1$ proves (IA-R8.0e). $\square$

The theorem is unit-free because its repayment-gap input is IA-R3.36, which uses nonvanishing integral repayment coefficients rather than coefficientwise $3$-adic units of the boundary.

### IA-R8.1 — Sparse Repayment-Span Obstruction

**Status: Proved** for admissible circuit polynomials on the displayed coprime positive-$D$ row when every nonzero coefficient of $Q$ is a $3$-adic unit. The dual statement instead assumes every nonzero coefficient is odd.

Write

```math
\beta_t
:=
\boldsymbol\beta^{(2)}[Q]_{r_t}.
```

The exact repayment recurrence is

```math
\boxed{
3\beta_{t+1}
=
2^{1+a_t}\beta_t
-
[X^{r_{t+1}}]Q.}
\tag{IA-R8.1a}
```

Assume

```math
3\nmid q_r
\qquad
\text{for every }r\in\operatorname{supp}(Q).
```

Then admissibility implies

```math
\boxed{
\left\lVert
\boldsymbol\beta^{(2)}[Q]
\right\rVert_\infty
\ge
3^{\ell_\circ(\mathcal Z_{\mathrm K}(Q))}.}
\tag{IA-R8.1b}
```

With $\delta_{\mathrm{row}}:=D/2^n$ as a theorem-local abbreviation,

```math
\boxed{
\delta_{\mathrm{row}}
<
\frac{
2\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{3}
3^{-\ell_\circ(\mathcal Z_{\mathrm K}(Q))}.}
\tag{IA-R8.1c}
```

Cyclic pigeonhole gives

```math
\ell_\circ(\mathcal Z_{\mathrm K}(Q))
\ge
\left\lceil
\frac{
u-\lvert\operatorname{supp}(Q)\rvert
}{
\lvert\operatorname{supp}(Q)\rvert
}
\right\rceil,
```

and hence

```math
\boxed{
u
<
\lvert\operatorname{supp}(Q)\rvert
\left(
1+
\log_3
\frac{
2\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{
3\delta_{\mathrm{row}}
}
\right).}
\tag{IA-R8.1d}
```

For the dual statement, assume every nonzero coefficient of $Q$ is odd. Then

```math
\boxed{
\delta_{\mathrm{row}}
\le
\frac{
3\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{2}
2^{-\ell_\circ(\mathcal Z_{\mathrm{dual}}(Q))},}
\tag{IA-R8.1e}
```

where

```math
\ell_\circ(\mathcal Z_{\mathrm{dual}}(Q))
\ge
\left\lceil
\frac{
n-\lvert\operatorname{supp}(Q)\rvert
}{
\lvert\operatorname{supp}(Q)\rvert
}
\right\rceil.
```

#### Singleton specialization

Let $L=e_p$ be a legal singleton bridge and put

```math
Q:=Q_{e_p}^{\mathrm K},
\qquad
r_p=[pz]_u.
```

Then

```math
Q
=
2-X^{u-r_p}+X^{u-r_p-1},
```

so

```math
\ell_\circ(\mathcal Z_{\mathrm K}(Q))
\ge
\left\lceil\frac{u-3}{3}\right\rceil.
```

If $D\mid\rho(e_p)$, then

```math
\boxed{
\left\lVert
\boldsymbol\beta^{(2)}[Q]
\right\rVert_\infty
\ge
3^{\ell_\circ(\mathcal Z_{\mathrm K}(Q))},
\qquad
\frac D{2^n}
<
4\,
3^{-\ell_\circ(\mathcal Z_{\mathrm K}(Q))}.}
\tag{IA-R8.1f}
```

#### Proof

Coefficient comparison in the exact IA-R3 repayment identity gives (IA-R8.1a). Across a Knight-ordered zero run of length $\ell$, iteration gives

```math
3^\ell\beta_{t+\ell}
=
2^{\ell+\sum_{j=0}^{\ell-1}a_{t+j}}\beta_t.
```

The entrance coefficient cannot vanish: otherwise the homogeneous recurrence keeps the whole run zero, and its following nonzero impulse would give $3\beta=-q$ with $3\nmid q$. Therefore $3^\ell\mid\beta_t\ne0$, proving (IA-R8.1b).

The reduced coefficients of $W^{(2)}$ are

```math
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
\max_t\omega_t<\frac{2^n}{3}.
```

A degree-$<u$ monomial product wraps at most once modulo $P_2=X^u-2$. The exact identity

```math
D\beta_Q^{(2)}
=
[QW^{(2)}]_{P_2}
```

therefore yields

```math
D
\left\lVert
\boldsymbol\beta^{(2)}[Q]
\right\rVert_\infty
<
\frac{
2^{n+1}
\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{3}.
```

Combining this with (IA-R8.1b) proves (IA-R8.1c). Cyclic pigeonhole proves the zero-run estimate and (IA-R8.1d). The ternary quotient recurrence and $W^{(3)}$ give (IA-R8.1e) by the same argument with $2$ and $3$ interchanged.

For a singleton, the displayed boundary has three nonzero coefficients, all of absolute value at most $2$ and prime to $3$. The three occupied positions leave $u-3$ zeros in three cyclic gaps. Apply (IA-R8.1b)--(IA-R8.1c) with $\lvert\operatorname{supp}(Q)\rvert=3$ and $\lVert Q\rVert_\infty=2$ to obtain (IA-R8.1f). $\square$

The coefficientwise-unit hypothesis is stronger than content-primitivity. This result does not apply merely because the coefficients of $Q$ have gcd one.

### IA-R8.2 — Quantitative Laurent–Gouillon Sparse-Repayment Bound

**Status: Proved** in the displayed coprime IA strip for admissible polynomials whose nonzero coefficients are $3$-adic units, using the stated external two-logarithm estimates.

Use the theorem-local natural-log separation

```math
\mathcal L:=n\log2-u\log3>0
```

and put

```math
c_{\mathrm{LF}}:=1+\frac2{\log3}.
```

For

```math
m\in\{10,12,\ldots,30\},
```

let $C_2(m)$ be Laurent's Corollary 2 constant; in particular, $C_2(10)=25.2$ and $C_2(26)=18.4$. Define the theorem-local bound

```math
\mathcal L_m(u)
:=
C_2(m)\log3
\left[
\max\{\log(c_{\mathrm{LF}}u)+0.38,m,1\}
\right]^2.
\tag{IA-R8.2a}
```

Every admissible $Q$ in the stated coefficient domain obeys

```math
\boxed{
\ell_\circ(\mathcal Z_{\mathrm K}(Q))\log3
<
\mathcal L_m(u)
+
\log\left(
\frac{
4\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{3}
\right).}
\tag{IA-R8.2b}
```

Gouillon's estimate specializes to

```math
\boxed{
\log\mathcal L
\ge
-C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\},}
\tag{IA-R8.2c}
```

where

```math
C_{\mathrm G}
=
7200(3.409+1.705)\log3
<
40{,}452.
```

Consequently, every admissible height-one cap boundary satisfies

```math
\boxed{
\lvert\operatorname{supp}(Q_J^{\mathrm K})\rvert
=
\Omega\left(\frac{u}{\log u}\right).}
\tag{IA-R8.2d}
```

#### Coprime singleton large-row exclusion

If

```math
1\le u<n<2u,
\qquad
\gcd(n,u)=1,
\qquad
D>0,
\qquad
u>137{,}500{,}000{,}000,
```

then no legal singleton $e_p$ is integer admissible:

```math
\boxed{
D\nmid\rho(e_p).}
\tag{IA-R8.2e}
```

#### Proof

Laurent's Corollary 2 applies to $\mathcal L=n\log2-u\log3$ with field degree $1$, $\log A_2=1$, $\log A_1=\log3$, and

```math
b'
=
u+\frac n{\log3}
\le
c_{\mathrm{LF}}u,
```

because $n\le2u$. It gives

```math
\log\mathcal L\ge-\mathcal L_m(u).
```

Put

```math
C
:=
\frac{
2\lvert\operatorname{supp}(Q)\rvert
\lVert Q\rVert_\infty
}{3}
3^{-\ell_\circ(\mathcal Z_{\mathrm K}(Q))}.
```

IA-R8.1 gives $\delta_{\mathrm{row}}<C$. If $C\ge1/2$, (IA-R8.2b) is immediate. If $C<1/2$, then

```math
\mathcal L
=
-\log(1-\delta_{\mathrm{row}})
<
2\delta_{\mathrm{row}}
<
2C.
```

Comparison with Laurent's lower bound again gives (IA-R8.2b). Gouillon's Corollary 2.3 gives (IA-R8.2c) in the displayed specialization. A height-one cap boundary has nonzero coefficients in $\{-1,1\}$, so IA-R8.1 applies; combining its cyclic support bound with (IA-R8.2b) proves (IA-R8.2d).

For the singleton exclusion, suppose instead that $D\mid\rho(e_p)$. IA-R8.1f and (IA-R8.2b), with

```math
\lvert\operatorname{supp}(Q)\rvert=3,
\qquad
\lVert Q\rVert_\infty=2,
\qquad
m=10,
\qquad
C_2(10)=\frac{126}{5},
```

give

```math
\frac{u-3}{3}\log3
<
\frac{126}{5}\log3
\left[
\max\{\log(c_{\mathrm{LF}}u)+0.38,10\}
\right]^2
+
\log8.
```

Put

```math
U:=137{,}500{,}000{,}000,
\qquad
h(u):=\log(c_{\mathrm{LF}}u)+\frac{19}{50}.
```

The elementary bounds

```math
\frac23<\log2<\frac7{10},
\qquad
1<\log3,
\qquad
c_{\mathrm{LF}}<3,
\qquad
U>2^{15},
\qquad
3U<2^{39}
```

give $10<h(U)<28$. Thus the maximum is $h(u)$ for $u\ge U$. Define

```math
G(u)
:=
\frac{u-3}{3}\log3
-
\frac{126}{5}\log3\,h(u)^2
-
\log8.
```

Because $\log8/\log3<2$,

```math
\frac{G(U)}{\log3}
>
\frac{U-3}{3}
-
\frac{126}{5}\,28^2
-
2
>
0.
```

Moreover,

```math
G'(u)
=
\frac{\log3}{3}
-
\frac{252\log3\,h(u)}{5u}
>
0
\qquad
(u\ge U),
```

because $h(u)/u$ decreases and

```math
\frac{252h(u)}{5u}
\le
\frac{252\cdot28}{5U}
<
\frac13.
```

Hence $G(u)>0$ for $u>U$, contradicting the necessary strict inequality. This proves (IA-R8.2e). $\square$

### IA-R8.3 — Endpoint Compression And Exact Jump Valuations

**Status: Proved** for an admissible nonnegative Knight-ordered legal bridge profile. The endpoint compression and valuation formulas are unconditional within that domain; the cost conclusion additionally assumes that every nonzero endpoint coefficient is a $3$-adic unit.

Let

```math
[a_j,b_j],
\qquad
1\le j\le K,
```

be the maximal linear constant-height intervals of $L^{\mathrm K}$, in increasing order. Put

```math
h_j:=L_{a_j}^{\mathrm K},
\qquad
M:=\operatorname{ht}(L),
\qquad
C_j:=2^{M-h_j}.
```

Admissibility implies vanishing at $\gamma$ of the explicit endpoint polynomial

```math
\boxed{
Q_L^{\mathrm K}(X)
=
(2C_1-C_K)
+
\sum_{j=2}^K
(C_j-C_{j-1})X^{u-a_j}.}
\tag{IA-R8.3a}
```

It satisfies

```math
\boxed{
\lvert\operatorname{supp}(Q_L^{\mathrm K})\rvert
\le K,
\qquad
\lVert Q_L^{\mathrm K}\rVert_\infty
\le2^{M+1}.}
\tag{IA-R8.3b}
```

For an internal endpoint with nonzero coefficient, the exact valuation is

```math
\boxed{
v_3(2^A-2^B)
=
\begin{cases}
0,
&|A-B|\text{ odd},\\
1+v_3(|A-B|/2),
&|A-B|\text{ even}.
\end{cases}}
\tag{IA-R8.3c}
```

Thus an odd height jump gives a $3$-adic-unit impulse. The wrapped coefficient

```math
2C_1-C_K
=
2^{M+1}-2^{M-h_K}
```

has the same valuation formula with effective jump $h_K+1$.

If every nonzero coefficient in (IA-R8.3a) is a $3$-adic unit, then

```math
\boxed{
\left\lceil\frac{u-K}{K}\right\rceil\log3
<
\mathcal L_m(u)
+
\log\left(\frac{4K2^{M+1}}3\right).}
\tag{IA-R8.3d}
```

For fixed $K$ this forces

```math
\boxed{
M
\ge
\frac{\log_2 3}{K}u
-
O_K((\log u)^2).}
\tag{IA-R8.3e}
```

#### Proof

The IA-R2 endpoint derivative, multiplied by $2^M\gamma^u$ and simplified using $\gamma^u=2$, telescopes over adjacent constant-height intervals and gives (IA-R8.3a). The support and height estimates are immediate.

For an internal jump, factor

```math
2^A-2^B
=
2^{\min(A,B)}
\left(2^{|A-B|}-1\right)
```

and apply the lifting-the-exponent identity to the odd factor. This proves (IA-R8.3c), including the wrapped coefficient after using its effective jump $h_K+1$.

Under the coefficientwise-unit hypothesis, apply IA-R8.2b with

```math
\lvert\operatorname{supp}(Q_L^{\mathrm K})\rvert\le K,
\qquad
\lVert Q_L^{\mathrm K}\rVert_\infty\le2^{M+1},
```

and the cyclic pigeonhole bound

```math
\ell_\circ(\mathcal Z_{\mathrm K}(Q_L^{\mathrm K}))
\ge
\left\lceil\frac{u-K}{K}\right\rceil.
```

This gives (IA-R8.3d). Rearrangement with $K$ fixed gives (IA-R8.3e). $\square$

Even height jumps can create nonunit coefficients. In that case the compression and exact valuations survive, but the cost alternative (IA-R8.3d)--(IA-R8.3e) is not available from this theorem.

### IA-R8.4 — Exact All-Row Cyclotomic Two-Cap Exclusion

**Status: Proved** on every coprime positive-$D$ row in the displayed IA strip on which the height-one cap $J=\{1,3\}$ is legal.

For

```math
J=\{1,3\},
\qquad
B=1+\max J=4,
```

the canonical cap boundary is

```math
Q_J^{\mathrm K}(X)
=
X^4-X^3+X^2-X+1
=
\Phi_{10}(X).
```

Its exact dyadic resultant is

```math
\boxed{
\left|
\operatorname{Res}_2(\Phi_{10})
\right|
=
\begin{cases}
11,
&\gcd(u,10)=1,\\
31,
&\gcd(u,10)=2,\\
81,
&\gcd(u,10)=5,\\
1,
&\gcd(u,10)=10.
\end{cases}}
\tag{IA-R8.4a}
```

Uniformly on the legal cap domain,

```math
\boxed{
D\nmid\operatorname{Res}_2(\Phi_{10}).}
\tag{IA-R8.4b}
```

Therefore the cap is never integer admissible:

```math
\boxed{
D\nmid\rho(L_J).}
\tag{IA-R8.4c}
```

#### Proof

The cyclotomic resultant formula gives (IA-R8.4a). If the cap were admissible, evaluation at the common Knight unit would force

```math
D\mid\operatorname{Res}_2(\Phi_{10}).
```

Because $D$ is odd and coprime to $3$, the four values in (IA-R8.4a) leave only

```math
D\in\{1,11,31\}.
```

The cap domain has $u\ge4$ and $n>u$, so reduction of $D=2^n-3^u$ modulo $8$ excludes $D=1$ and $D=11$. If $D=31$, reduction modulo $3$ forces $n$ even. Reduction modulo $16$ forces $u\equiv0\pmod4$. Reduction modulo $5$ then forces $n\equiv1\pmod4$, contradicting that $n$ is even. Thus every possible divisor value is excluded, proving (IA-R8.4b).

The exact IA-R2 bridge-boundary equivalence converts the failure of boundary admissibility into (IA-R8.4c). $\square$

### Family Boundary

IA-R8 supplies two distinct complexity mechanisms.

- IA-R8.0 is unit-free and applies to canonical boundaries of least-period integer-admissible legal bridges. It forces support-height complexity but is not itself an exclusion theorem.
- IA-R8.1--IA-R8.3 give sharper sparse-repayment costs when every nonzero coefficient is a $3$-adic unit. Content-primitivity alone does not meet that hypothesis, and even height jumps can create nonunit endpoint coefficients.

The family excludes legal singleton bridges only above the explicit coprime threshold in IA-R8.2, and excludes the single legal cap $J=\{1,3\}$ on all coprime rows in IA-R8.4. It does not reduce arbitrary legal bridges to either class, close the noncoprime cofactor layer, prove a row-uniform bounded-height exclusion, or exclude all nontrivial positive integer cycles.

## IA-R9 — External Positive-Cycle Length Bound

### Definitions And Scope

Use the accelerated Collatz branches

```math
T_0(x):=\frac{x}{2},
\qquad
T_1(x):=\frac{3x+1}{2}.
```

Let a positive integer cycle have total parity length $n$ and odd-member count $u$. Equivalently, $u$ is the number of $T_1$ steps in one least period. Put

```math
D:=2^n-3^u.
```

A **nontrivial positive integer cycle** is a positive integer cycle other than the cycle $\{1,2\}$. Every positive cycle with $u>0$ has $D>0$, and therefore

```math
n>u\log_2 3.
```

For an external convergence verification, let $X_{\mathrm{known}}$ denote a threshold such that every positive integer $x<X_{\mathrm{known}}$ reaches $\{1,2\}$.

### Imported Foundations

1. **Hercher's odd-member theorem.** Christian Hercher, “There Are No Collatz $m$-Cycles with $m\le91$,” *Journal of Integer Sequences* **26** (2023), Article 23.3.5, Corollary 29, proves the following statement. Hercher's source notation $X_0$ is $X_{\mathrm{known}}$ here:

   ```math
   X_{\mathrm{known}}\ge1536\cdot2^{60}=3\cdot2^{69}
   \quad\Longrightarrow\quad
   u>1.375\cdot10^{11}
   ```

for every nontrivial positive integer cycle.

2. **Bařina's verified convergence range.** David Bařina, “Improved Verification Limit for the Convergence of the Collatz Conjecture,” *The Journal of Supercomputing* **81** (2025), Article 810, DOI [10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0), gives a published computer-assisted proof that every positive integer below

   ```math
   X_{\mathrm{known}}=2^{71}
   ```

reaches $\{1,2\}$.

The exact source locators and convention checks are recorded in the reviewed [literature matrix](../archive/manuscripts/manuscript-v2/literature-matrix.md).

### IA-R9.0 — Hercher–Bařina Positive-Cycle Length Bound

**Status: Imported proved theorem combined with imported computer-assisted proved verification.**

Every nontrivial positive integer cycle has odd-member count and total parity length satisfying

```math
u>1.375\cdot10^{11},
```

```math
n
>
u\log_2 3
>
1.375\cdot10^{11}\log_2 3
>
2.179\cdot10^{11}.
```

#### Derivation

Bařina's strict verified domain contains Hercher's required threshold because

```math
3\cdot2^{69}<2^{71}.
```

Hence Hercher's Corollary 29 gives $u>1.375\cdot10^{11}$. Positivity gives $D>0$, so $2^n>3^u$ and therefore $n>u\log_2 3$. Finally,

```math
1.375\log_2 3
=
2.179323438\ldots
>
2.179.
```

Combining the inequalities proves the result. $\square$

### Boundary

IA-R9.0 is an externally imported global cycle-length bound. It is not derived from the IA-R7 direct row-floor certificate, the IA-R8 boundary-complexity family, or the internal transfer framework. It does not exclude every nontrivial positive integer cycle; it excludes only cycles at or below the displayed odd-count or total-length thresholds. Any improvement depending on a later verified convergence range requires a new audit of Hercher's exact premise before the numerical conclusion is changed.
