# IA-R2 — Legal Transfer, Boundary, And Green Geometry

Date: 2026-07-26

Status: converted and comparison-audited canonical-family draft; IA-R2.0 and IA-R2.12--IA-R2.43 complete; source files and monolithic canonical file remain unchanged

This file follows [`results-file-standard.md`](../../../results-file-standard.md), including its stable-label, status, scope, derivation, and reusable-named-subresult rules. It is the contained canonical draft for the `IA-R2` family and uses [`ia-canonical-symbol-glossary.md`](../../reference/ia-canonical-symbol-glossary.md).

## Definitions And Scope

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

## IA-R2.0 — Master Legal Transfer, Boundary, And Green Theorem

**Status: Proved.**

### Gauge And Green Response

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

### Coprime Laurent Realization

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

### All-Row Split Boundary And Coprime Bridge Boundary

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

### Noncoprime Sheet Derivative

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

### Exact Legal Language And Coarea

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

### Proof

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

### Scope Boundary

The signed sheet boundary reconstructs its source but does not make either component a positive or legal source independently. Likewise, Green superposition is linear only after the bridge gauge; inverse gauging, cyclic minimization, and integer admissibility remain nonlinear constraints.

## IA-R2.12 — Universal First-Defect Valuation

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

### Proof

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

## IA-R2.13 — Universal Integral-Lift Gap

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

### Proof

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

## IA-R2.14 — Arbitrary Same-Row Green Response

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

### Proof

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

## IA-R2.15 — Carry-Completed Representative Transfer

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

### Proof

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

## IA-R2.16 — All-Root Reciprocal-Cut Band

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

### Proof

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

## IA-R2.17 — Sliding Positive Closure Measure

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

### Proof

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


## IA-R2.18 — Unique Coprime Maximum Root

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

### Proof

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

## IA-R2.19 — Injectivity Of Canonical Rooted Mechanical Loss

**Status: Proved.**

At fixed $(n,u)$, the map from canonically rooted words to

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
```

is injective.

### Proof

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

## IA-R2.20 — Exact Arithmetic-Band Selection And Mechanical Prefix Pinning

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

### Proof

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

## IA-R2.21 — Local Gap-Carry Recurrence And Alphabet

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

### Proof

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

## IA-R2.22 — Exact Minimum-Root Locking Threshold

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

### Proof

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

## IA-R2.23 — First Lift-Overflow Rigidity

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

### Proof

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

## IA-R2.24 — Positive-Defect Cyclic Green Response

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

### Proof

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

## IA-R2.25 — Green-Column Partition And Singleton Floor Bounds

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

### Proof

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

## IA-R2.26 — Canonical Boundary Reconstruction And Legality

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

### Proof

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

## IA-R2.27 — Nested Legal Layers, Coarea, And Green Pairing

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

### Proof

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

## IA-R2.28 — Mechanical Scaling, Arithmetic-Band Depth, And Support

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

### Proof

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

## IA-R2.29 — Exact One-Interval And Two-Token Syndromes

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

### Proof

For a unit interval, every legal-step inequality is automatic except the rise from $L_{\ell-1}=0$ to $L_\ell=1$, which is equivalent to $a_{\ell-1}=1$. The bridge-to-gap formula gives the two boundary perturbations, and the layer-cake identity gives the loss. Multiplying the exact rooted-loss congruence by two gives the modulus-$4D$ condition. Factoring the weights and using

```math
t+\left\lfloor\frac{tz}{u}\right\rfloor
=
\left\lfloor\frac{tn}{u}\right\rfloor
```

proves the mechanical-factor formula.

For token rank two, the two components are either distinct components of the first level set or one component at each of the first two levels. In the first case they are strictly disjoint; touching intervals would form one component. In the second they are nested, and their left endpoints are strictly separated because the binary-increment strip forbids a rise of two in one step. Conversely, the stated endpoint and rise conditions satisfy bridge legality. The layer-cake identity gives the two loss formulas. Multiplication of the rooted-loss congruence by two or four gives the stated congruences. $\square$

Meeting one of the displayed congruences does not assert that the corresponding syndrome is attained by the canonical maximum-root tie-break.

## IA-R2.30 — Cyclic Block-Count Ceiling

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

### Proof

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

## IA-R2.31 — Exact Canonical Green Measure And Dyadic-Mass Ceiling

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

### Proof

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

## IA-R2.32 — Exact Weighted Low-Height Localization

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

### Proof

For every integer $\ell\ge0$,

```math
2^{-\ell}
=
\sum_{h>\ell}2^{-h}.
```

Multiply by $\pi_0(t)$, sum over phases, and exchange the nonnegative sums. If $L_t<H$, its contribution to $\operatorname{mass}_{2,\pi_0}(L)$ is at most $1$; otherwise it is at most $2^{-H}$. This gives the forward implication. Solving the same inequality for $\mu_0(E_H(L))$ gives the converse. Among sets of at most $N_{\mathrm{low}}$ phases, $\mu_0$ is maximized by the $N_{\mathrm{low}}$ largest atoms, proving the final statements. $\square$

## IA-R2.33 — Plateau Compression And The Block-To-Dyadic Bridge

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

### Proof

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

## IA-R2.34 — Primitivity Of Every Legal Singleton

**Status: Proved.**

Suppose the legal bridge is the singleton

```math
1\le t_0<u,
\qquad
L_t=\mathbf1_{\{t=t_0\}}.
```

Then its temporal zero-gap word $\mathbf g$ is primitive. Consequently, the reconstructed cyclic parity word is primitive.

### Proof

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

## IA-R2.35 — Exact Canonical Rerooting Of Singleton Bridges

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

### Proof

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

## IA-R2.36 — Explicit Canonical Lift-Zero And Weighted Carry Balance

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

### Proof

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

## IA-R2.37 — Terminal Overflow Forces Macroscopic Bridge Loss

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

### Proof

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

## IA-R2.38 — Ascent-Weighted Terminal Overflow Wall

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

### Proof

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

## IA-R2.39 — Exact Clearance Decomposition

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

### Proof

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

## IA-R2.40 — Moving Two-Arc Green Kernel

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

### Proof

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

## IA-R2.41 — Two-Arc Factorization In The Good-Sign Regime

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

### Proof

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

## IA-R2.42 — Cycle-Facing Weighted-Support Budget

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

### Proof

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

## IA-R2.43 — Global Phasewise Lift-Zero And Carry-Free Reduction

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

### Proof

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

## Current Family Boundary

IA-R2 establishes the exact legal bridge language, integral gap elimination, weighted-lattice gauge, Green layer-cake response, coprime Laurent and boundary realizations, noncoprime sheet derivative, all-row first-defect valuation, universal lift gap, same-row and positive-defect responses, representative carry transfer, reciprocal-cut and sliding-closure geometry, canonical-root and rooted-loss rigidity, exact boundary decoding, nested coarea geometry, low-height localization, singleton structure, and the proved lift/overflow walls.

These results do not make either signed sheet-boundary component positive, turn scalar divisibility into a legal integral repayment, reduce every bridge to bounded rank, supply the hypotheses of the conditional cycle-facing walls, or prove nonexistence of nontrivial positive integer cycles.
