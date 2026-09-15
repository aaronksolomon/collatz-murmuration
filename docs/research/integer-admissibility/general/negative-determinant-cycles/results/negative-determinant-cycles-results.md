# Negative-Determinant Cycles Results

Date: 2026-07-31

Status: active proved-results layer for the contained negative-$D$ contrast
thread

Scope: exact bridge, cone, cap, first-return, digit, cokernel-scale,
odd-gap, descent-compressed, and specimen results for $D=2^n-3^u<0$; no
classification of all negative integer cycles

Governing work ledger:
[`negative-determinant-cycles-work.md`](../work/negative-determinant-cycles-work.md)

CTF sign audit:
[`negative-determinant-ctf-sign-audit.md`](../archive/audits/negative-determinant-ctf-sign-audit.md)

This file follows
[`docs/research/results-file-standard.md`](../../../../results-file-standard.md),
including its stable-label, status, scope, derivation, and reusable
named-subresult rules.

## 1. Setting And Conventions

Use the accelerated Collatz branches

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

Fix

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u<0.
```

Then

```math
1<\frac nu<\log_2 3<2,
\qquad
0<z<u.
```

Consequently, the mechanical increments

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
```

belong to $\{0,1\}$. Every negative-determinant row in the declared domain
therefore lies automatically in the binary increment strip used by the
cap-tower first-return construction.

Write

```math
(Ax)_t
:=
\left(\mathsf A_a^{\mathrm{br}}x\right)_t
=
2^{a_t+1}x_{t+1}-3x_t.
```

For a declared maximum-rooted legal bridge $L$, put

```math
H:=\operatorname{ht}(L),
\qquad
v_t:=v_t^{\mathrm{temp}}(L):=2^{H-L_t}.
```

There are two response orientations:

```math
\eta^{\mathrm{sgn}}
:=
A^{-1}v,
\qquad
\mu:=-\eta^{\mathrm{sgn}}.
```

On an admissible negative row, $\eta^{\mathrm{sgn}}$ contains the signed
negative odd-orbit coordinates in bridge gauge, while $\mu>0$ contains their
positive magnitudes. Thus

```math
A\eta^{\mathrm{sgn}}=v,
\qquad
A\mu=-v.
```

Positive moduli are always written $|D|=3^u-2^n$. A scalar residue
$[r]_{|D|}$ is meaningful; $[r]_D$ is not used.

## 2. Imported Foundations

The following sign-general facts are imported from
[`cycle-bounds-results.md`](../../../../cycle-bounds/cycle-bounds-results.md):

1. the exact affine word formula and unique rational fixed point;
2. the integer-cycle criterion $D\mid\rho(w)$;
3. the cyclic Smith form
   $\operatorname{diag}(1,\ldots,1,|D|)$; and
4. the complete cyclic-lattice character criterion.

The bridge gauge, legal source identity, and interval contraction formulas
used below are rederived from their displayed equations. Their positive-$D$
source versions remain in
[`ia-canonical-results.md`](../../../results/ia-canonical-results.md) and
[`cap-tower-first-return-results.md`](../../../descent-completion/cap-tower-first-return/results/cap-tower-first-return-results.md);
this file does not broaden those source theorems by citation.

The direct-obstruction round additionally imports Brox's signed
descent-source criterion and few-descents theorem, plus the Steiner/Simons
one- and two-cycle classifications. NDC-R10 and NDC-R10b give the exact
local notation translation, hypotheses, and source links; no broader
negative-cycle classification is imported.

## NDC-R1. Oriented Cyclic-Character Criterion

**Status: Proved.**

For $q\in\mathbb R^u$, define its character at temporal root $t$ by

```math
\operatorname{Char}_{a,t}(q)
:=
\sum_{j=0}^{u-1}
\left(
\prod_{i=0}^{j-1}2^{a_{t+i}+1}
\right)
3^{u-1-j}q_{t+j},
```

with cyclic indices. If $Ay=q$, then

```math
\boxed{
Dy_t=\operatorname{Char}_{a,t}(q)
\qquad(t\in\mathbb Z/u\mathbb Z).
}
\tag{NDC-R1.1}
```

Hence

```math
\boxed{
q\in A(\mathbb R_{>0}^u)
\iff
D\operatorname{Char}_{a,t}(q)>0
\quad\text{for every }t.
}
\tag{NDC-R1.2}
```

If $q\ge0$ is nonzero, every rerooted character is strictly positive, so

```math
\boxed{
\operatorname{sgn}\bigl((A^{-1}q)_t\bigr)
=
\operatorname{sgn}(D)
\quad\text{at every coordinate}.
}
\tag{NDC-R1.3}
```

In particular, $A^{-1}$ is entrywise strictly positive for $D>0$ and
entrywise strictly negative for $D<0$.

For integral $q$, the cyclic-lattice criterion gives

```math
q\in A\mathbb Z^u
\iff
|D|\mid\operatorname{Char}_{a,0}(q).
\tag{NDC-R1.4}
```

**Proof.** Iterating
$2^{a_t+1}y_{t+1}=3y_t+q_t$ once around the temporal cycle gives
(NDC-R1.1). Formula (NDC-R1.2) follows by checking the sign of every
coordinate $y_t=\operatorname{Char}_{a,t}(q)/D$. If $q\ge0$ is nonzero,
each character is a positive-weighted sum containing all coordinates of
$q$, proving (NDC-R1.3). The sign-general cyclic Smith form and its
surjective character identify the integral image with the kernel modulo
$|D|$, proving (NDC-R1.4). $\square$

**Scope note.** For a nonnegative full source, response orientation reduces
to the sign of $D$. For a mixed signed debt, the exact cone test is the
entire rerooted character sign vector in (NDC-R1.2), not its obstruction
class alone.

## NDC-R2. Negative Dense Repayment And Exact Magnitude Recovery

**Status: Proved.**

For a rooted word $w$ with $u$ one-bits,

```math
T_w(x)
=
\frac{3^ux+\rho(w)}{2^n}.
```

Writing $y=-x>0$ gives the magnitude branches

```math
S_0(y)=\frac y2,
\qquad
S_1(y)=\frac{3y-1}{2},
```

and

```math
S_w(y)
=
\frac{3^uy-\rho(w)}{2^n}.
```

Therefore the negative rational cycle has magnitude

```math
y_{\mathrm{cyc}}
=
\frac{\rho(w)}{|D|},
```

and it is integral exactly when $|D|\mid\rho(w)$.

Let $L$ encode $w$, with temporal gap word

```math
g_t=a_t+L_t-L_{t+1}.
```

Then $L$ realizes an integral negative cycle exactly when

```math
|D|\mid\operatorname{Char}_{a,0}(v).
\tag{NDC-R2.1}
```

On that branch, the unique magnitude repayment is

```math
\boxed{
\mu=-A^{-1}v\in\mathbb Z_{>0}^u,
\qquad
A\mu=-v,
\qquad
\nu_2(\mu_t)=H-L_t.
}
\tag{NDC-R2.2}
```

The odd magnitude at temporal phase $t$ is

```math
y_t=2^{L_t-H}\mu_t\in2\mathbb Z+1,
```

and it obeys

```math
2^{g_t+1}y_{t+1}-3y_t=-1.
\tag{NDC-R2.3}
```

If the reconstructed word is primitive, the resulting negative cycle has
least period $n$.

**Proof.** The affine magnitude formula follows by substituting $x=-y$.
The bridge gauge

```math
\mathsf A_{\mathbf g}^{\mathrm{odd}}
\operatorname{diag}(2^L)
=
\operatorname{diag}(2^L)A
```

sends the odd-magnitude equation
$\mathsf A_{\mathbf g}^{\mathrm{odd}}y=-\mathbf1$ to
$A\mu=-v$. NDC-R1 makes $\mu$ strictly positive and gives the integral
criterion. Also

```math
\operatorname{Char}_{a,0}(v)=2^H\rho(L),
```

and $D$ is odd, so its divisibility is equivalent to
$D\mid\rho(L)$.

For valuation rigidity, $-\mu$ is an integral solution of $A(-\mu)=v$.
At a coordinate with minimal excess
$\nu_2(\mu_t)-(H-L_t)$, legality makes the shifted term divisible by one
more power of $2$ than the ternary term unless the excess is nonnegative.
The bridge equation then forces equality at every coordinate. Dividing the
gauged equation by $v_t$ gives (NDC-R2.3), and the exact valuations make
both endpoint magnitudes odd. $\square$

### NDC-R2a. Negative Odd-Phase Product And Floor Ceiling

**Status: Proved under NDC-R2.**

For the odd magnitudes $(y_t)_{t\in\mathbb Z/u\mathbb Z}$,

```math
\boxed{
\frac{2^n}{3^u}
=
\prod_{t=0}^{u-1}
\left(
1-\frac1{3y_t}
\right)
<1.
}
\tag{NDC-R2a.1}
```

Equivalently,

```math
u\log_2 3-n
=
\sum_{t=0}^{u-1}
-\log_2
\left(
1-\frac1{3y_t}
\right).
\tag{NDC-R2a.2}
```

If $m^-:=\min_t y_t$, then

```math
\boxed{
m^-
\le
\frac1{3-2^{n/u}}.
}
\tag{NDC-R2a.3}
```

**Proof.** Multiply (NDC-R2.3) over all temporal phases and cancel
$\prod_ty_t$. Since every factor lies in $(0,1)$, this proves
(NDC-R2a.1)--(NDC-R2a.2). Each factor is at least
$1-1/(3m^-)$, so taking $u$th roots in (NDC-R2a.1) and rearranging gives
(NDC-R2a.3). $\square$

## NDC-R3. Negative Cap Descent

**Status: Proved under NDC-R2.**

Let $L$ be an NDC-R2 integer-admissible bridge. For $1\le h\le H$, define

```math
e^{(h)}:=\mathbf1_{\{L\ge h\}},
\qquad
s^{(h)}:=ve^{(h)},
\qquad
\widetilde L:=L-e^{(h)}.
```

Then $\widetilde L$ is legal, has height $H-1$, and

```math
v(\widetilde L)
=
\frac{v+s^{(h)}}2.
\tag{NDC-R3.1}
```

Put

```math
\chi^{(h)}
:=
-A^{-1}s^{(h)}.
```

The following are equivalent:

```math
\begin{aligned}
&|D|\mid\operatorname{Char}_{a,0}(s^{(h)}),\\
&\chi^{(h)}\in\mathbb Z^u,\\
&\widetilde\mu
:=
\frac{\mu+\chi^{(h)}}2
\in\mathbb Z_{>0}^u
\quad\text{and}\quad
A\widetilde\mu=-v(\widetilde L).
\end{aligned}
\tag{NDC-R3.2}
```

Whenever they hold,

```math
0<\chi^{(h)}<\mu,
\qquad
0<\widetilde\mu<\mu,
\qquad
\nu_2(\widetilde\mu_t)=H-1-\widetilde L_t.
\tag{NDC-R3.3}
```

Equivalently, a proper cap can be deleted exactly when its character
vanishes modulo $|D|$.

**Proof.** The legal-profile and source identities are direct and do not use
the sign of $D$. NDC-R1 applied to $s^{(h)}$ and $v-s^{(h)}$ gives

```math
0<\chi^{(h)}<\mu.
```

The character criterion gives the first two equivalent conditions. Modulo
$2$, the operator $A$ is the identity, while both $\mu$ and
$\chi^{(h)}$ reduce to the top indicator; their sum is even. Applying $A$
to the proposed average proves (NDC-R3.2). The strict bounds follow from
the Green-cone comparison, and the valuation argument from NDC-R2 applies
to the lowered bridge. $\square$

**Scope note.** Cap descent itself survives the sign change. The positive
program's separate height-zero exclusion does not: NDC-R6a gives a negative
height-zero cycle.

## NDC-R4. Signed Top Peel And Negative First-Return Circuit

**Status: Proved under NDC-R2 for $H>0$.**

Let

```math
e:=\mathbf1_{\{L=H\}}.
```

The literal CTF peel acts on the signed response:

```math
\eta^{\mathrm{ctf}}
:=
\frac{\eta^{\mathrm{sgn}}-e}{2}<0,
\qquad
A\eta^{\mathrm{ctf}}
=
q^{\mathrm{ctf}}
:=
\frac{v-Ae}{2}.
\tag{NDC-R4.1}
```

Its source table is unchanged from the positive-$D$ CTF calculation:

```math
q_t^{\mathrm{ctf}}
=
\begin{cases}
-1,&e_t=0,\ e_{t+1}=1,\\
2,&e_t=1,\ e_{t+1}=0,\\
2-2^{a_t}\in\{1,0\},&e_t=e_{t+1}=1,\\
v_t/2>0,&e_t=e_{t+1}=0.
\end{cases}
\tag{NDC-R4.2}
```

At an entrance, legality forces

```math
a_t=1,
\qquad
L_t=H-1,
\qquad
g_t=0.
```

Let $t_1,\ldots,t_m$ be the cyclic top entrances and put

```math
r_i:=-\eta^{\mathrm{ctf}}_{t_i}
=
\frac{\mu_{t_i}}2
\in2\mathbb Z+1.
```

Contracting from one top entrance to the next gives

```math
\boxed{
A_i r_{i+1}-B_i r_i=-q_i^{\mathrm{FR}},
\qquad
q_i^{\mathrm{FR}}>0.
}
\tag{NDC-R4.3}
```

Moreover,

```math
\prod_iA_i=2^n,
\qquad
\prod_iB_i=3^u,
\qquad
\frac{q_i^{\mathrm{FR}}}{B_i}\ge\frac19.
\tag{NDC-R4.4}
```

Every factor below is positive, and the exact closure identities are

```math
\boxed{
\prod_i
\left(
1-\frac{q_i^{\mathrm{FR}}}{B_i r_i}
\right)
=
\frac{2^n}{3^u}<1,
}
\tag{NDC-R4.5}
```

```math
\boxed{
\prod_i
\left(
1+\frac{q_i^{\mathrm{FR}}}{A_i r_{i+1}}
\right)
=
\frac{3^u}{2^n}>1.
}
\tag{NDC-R4.6}
```

The adjacent pins are

```math
B_i r_i\equiv q_i^{\mathrm{FR}}\pmod{A_i},
\qquad
A_i r_{i+1}\equiv-q_i^{\mathrm{FR}}\pmod{B_i}.
\tag{NDC-R4.7}
```

The local pin factorizations become

| Type | Magnitude factorization | Class |
|---|---|---|
| internal | $3r+1=4^\ell K$, $2s+1=3^\ell K$ | $K\equiv1\pmod6$ |
| exit, final $a=0$ | $3r+1=2\cdot4^\ell K$, $s+1=3^\ell K$ | $K\equiv2\pmod3$ |
| exit, final $a=1$ | $3r+1=2\cdot4^\ell K$, $2s+1=3^\ell K$ | $K\equiv5\pmod6$ |

Here $K>0$, and $r,s$ are the positive magnitudes of the signed CTF states
at the arc endpoints.

The bridge-combinatorial rank bounds survive unchanged:

```math
\sum_{h=1}^H
\operatorname{comp}_{\mathrm{temp}}(h)
\le z,
\qquad
m+H\le z+1.
\tag{NDC-R4.8}
```

**Proof.** Parity makes $\eta^{\mathrm{ctf}}$ integral. Direct substitution
gives (NDC-R4.1)--(NDC-R4.2). The local residual calculation for
$q^{\mathrm{ctf}}$ is identical to the positive source calculation; it
gives positive contracted sources and the lower bound in (NDC-R4.4).
The signed entrance states are negative. Multiplying the contracted equation
by $-1$ gives (NDC-R4.3). Dividing by $B_ir_i$ and multiplying around the
cycle gives (NDC-R4.5); algebraic inversion gives (NDC-R4.6). Reducing the
edge equation modulo $A_i$ and $B_i$ gives (NDC-R4.7). Substituting a
negative signed state into the three CTF pin factorizations and writing
$K$ for the negated quotient gives the displayed table. The coarea proof
uses only legal superlevel components. $\square$

### NDC-R4a. Reversed Extremal Window

**Status: Proved under NDC-R4.**

For a consecutive block $I=[p,q)$, write

```math
A_Ir_q-B_Ir_p=-q_I,
\qquad
q_I>0.
```

Choose $i_\star$ with $r_{i_\star}=r_{\min}$. Every forward block
$I_s^+=[i_\star,i_\star+s)$ satisfies

```math
B_{I_s^+}>A_{I_s^+},
```

```math
r_{\min}
\ge
\left\lceil
\frac{q_{I_s^+}}{B_{I_s^+}-A_{I_s^+}}
\right\rceil,
\qquad
r_{\min}
\equiv
B_{I_s^+}^{-1}q_{I_s^+}
\pmod{A_{I_s^+}}.
\tag{NDC-R4a.1}
```

For a backward block
$I_r^-=[i_\star-r,i_\star)$ satisfying $B_{I_r^-}>A_{I_r^-}$,

```math
r_{\min}
\le
\left\lfloor
\frac{q_{I_r^-}}{B_{I_r^-}-A_{I_r^-}}
\right\rfloor,
\qquad
r_{\min}
\equiv
-A_{I_r^-}^{-1}q_{I_r^-}
\pmod{B_{I_r^-}}.
\tag{NDC-R4a.2}
```

The full backward block always satisfies $B_I>A_I$, but its bound is the
tautological full-lap equation.

**Proof.** On a forward block,
$r_q\ge r_{\min}$ in
$B_Ir_{\min}=A_Ir_q+q_I$, which proves supercriticality of $B_I$ and the
lower bound. On a backward block,
$q_I=B_Ir_p-A_Ir_{\min}\ge(B_I-A_I)r_{\min}$, which gives the upper bound.
The congruences are the two endpoint reductions. $\square$

## NDC-R5. Negative Amplitude And Digit Calculus

**Status: Proved under NDC-R2 with $\gcd(n,u)=1$; clauses involving
$r_i$ or top entrances additionally require $H>0$.**

Put

```math
\alpha:=2^{1/u},
\qquad
\vartheta:=\frac{2^{n/u}}3<1,
```

and define

```math
Y^-_{n,u,H}
:=
\frac{2^{H-1}}
{3(\alpha-1)(1-\vartheta)}.
```

Then

```math
\boxed{
0<\mu_t\le2Y^-_{n,u,H},
\qquad
1\le r_i\le Y^-_{n,u,H}.
}
\tag{NDC-R5.1}
```

For Euclidean magnitude digits, write

```math
\mu
=
\mu_{\mathrm{lo}}^{(B)}
+2^B\mu_{\mathrm{hi}}^{(B)},
\qquad
0\le\mu_{\mathrm{lo},t}^{(B)}<2^B,
\qquad
\mu_{\mathrm{hi},t}^{(B)}\ge0,
```

and put

```math
q_{-,\mathrm{dig}}^{(B)}
:=
A\mu_{\mathrm{hi}}^{(B)}.
```

The exact source identity is

```math
-v
=
A\mu_{\mathrm{lo}}^{(B)}
+2^Bq_{-,\mathrm{dig}}^{(B)}.
\tag{NDC-R5.2}
```

For every $B>H$,

```math
-4\le q_{-,\mathrm{dig},t}^{(B)}\le2,
\tag{NDC-R5.3}
```

with the lower bound improved to $-2$ when $a_t=0$.

For $B>H$, at any digit depth where the high state is zero at consecutive
boundary points, its interval prefixes have nonnegative residuals and
complementary suffixes have nonpositive residuals. Primitive excursions
depart and return only through

```math
(a_t,q_t,h_t,h_{t+1})=(0,2,0,1)
\tag{NDC-R5.4}
```

and

```math
(q_t,h_t,h_{t+1})=(-3,1,0).
\tag{NDC-R5.5}
```

Define

```math
B_{\mathrm{dig}}^-
:=
1+\left\lfloor
\log_2(2Y^-_{n,u,H})
\right\rfloor.
```

Then $Y^-_{n,u,H}>2^H$, so
$B_{\mathrm{dig}}^-\ge H+2$, and every high digit is zero at this global
depth.

For $H>0$, let $t_1,\ldots,t_m$ be the top entrances and define

```math
M_{\mathrm{top}}^-
:=
\max_i\mu_{t_i},
\qquad
B_{\mathrm{top}}^-
:=
1+
\left\lfloor
\log_2
\max\{2^H,M_{\mathrm{top}}^-\}
\right\rfloor.
```

Then

```math
H<B_{\mathrm{top}}^-\le B_{\mathrm{dig}}^-,
```

and every top entrance has zero high digit at
$B=B_{\mathrm{top}}^-$. Thus every top-to-top interval has zero high-digit
boundary at that depth.

Finally, suppose merely that

```math
2^B>\max_t\mu_t.
```

Let $\operatorname{Code}_B(v)$ be the least nonnegative modular solution of
$Ac\equiv v\pmod{2^B}$, and let

```math
\operatorname{Debt}_B(v)
:=
\frac{v-A\operatorname{Code}_B(v)}{2^B}.
```

Then the unsigned positive source has the universal opposite-cone code

```math
\boxed{
\operatorname{Code}_B(v)
=
2^B\mathbf1-\mu,
\qquad
\operatorname{Debt}_B(v)
=
-A\mathbf1.
}
\tag{NDC-R5.6}
```

Coordinatewise,

```math
(-A\mathbf1)_t
=
\begin{cases}
1,&a_t=0,\\
-1,&a_t=1.
\end{cases}
\tag{NDC-R5.7}
```

For the correctly oriented source $-v$,

```math
\boxed{
\operatorname{Code}_B(-v)=\mu,
\qquad
\operatorname{Debt}_B(-v)=0.
}
\tag{NDC-R5.8}
```

**Proof.** With $r_t=[tz]_u$ and
$\lambda_t=\alpha^{-r_t}$, the sign-free eigenfunctional identity is

```math
\sum_t\lambda_t(Ay)_t
=
3(\vartheta-1)\sum_t\lambda_ty_t.
```

Apply it to $A\mu=-v$. The positive weights give

```math
\sum_t\lambda_tv_t
=
3(1-\vartheta)\sum_t\lambda_t\mu_t.
```

Using $v_t\le2^H$, the geometric sum of the $\lambda_t$, and their minimum
gives (NDC-R5.1).

Euclidean division and linearity prove (NDC-R5.2). Since
$v_t<2^B$ and $a_t\in\{0,1\}$, direct endpoint bounds in its coordinate
formula give (NDC-R5.3). At a departure,
$2^{a_t+1}h_{t+1}=q_t$; the alphabet forces (NDC-R5.4). At a return,
$q_t=-3h_t$; the alphabet forces (NDC-R5.5). The elementary bounds
$\vartheta>2/3$ and $\alpha-1\le\sqrt2-1$ give
$3(\alpha-1)(1-\vartheta)<1/2$, proving the global-depth claims.
The definition of $B_{\mathrm{top}}^-$ gives zero top-entrance high digits,
and (NDC-R5.1) gives
$M_{\mathrm{top}}^-\le2Y^-_{n,u,H}$, proving
$B_{\mathrm{top}}^-\le B_{\mathrm{dig}}^-$.

For (NDC-R5.6), the signed solution of $Ay=v$ is $-\mu$. Its least
coordinate representatives modulo $2^B$ are $2^B-\mu_t$. Substitution gives

```math
v-A(2^B\mathbf1-\mu)
=
-2^BA\mathbf1.
```

The oriented source calculation is immediate from $A\mu=-v$. $\square$

**Scope note.** CTF's unsigned positive-source code is obstruction-zero on a
negative cycle but stabilizes at a nonzero debt. Zero debt is restored
exactly by orienting the source as $-v$.

## NDC-R6. Exact Negative-Cycle Certificates

### NDC-R6a. The $-5$ Height-Zero Baseline

**Status: Proved.**

Under the unaccelerated map

```math
C(x)
=
\begin{cases}
x/2,&x\text{ even},\\
3x+1,&x\text{ odd},
\end{cases}
```

the cycle is

```math
-5\to-14\to-7\to-20\to-10\to-5,
```

so it has five raw operations. Under the repository's accelerated maps it is

```math
-5\to-7\to-10\to-5
```

with

```math
w=110,
\qquad
(n,u,z)=(3,2,1),
\qquad
D=2^3-3^2=-1.
```

Its bridge data are

```math
a=(0,1),
\qquad
\mathbf g=(0,1),
\qquad
L=(0,0),
\qquad
H=0,
```

```math
v=(1,1),
\qquad
\mu=(5,7),
\qquad
A\mu=(-1,-1)=-v.
```

Also

```math
\rho(w)=5,
\qquad
\operatorname{Char}_{a,0}(v)=5.
```

**Proof.** Direct iteration gives both displayed presentations. The gap and
mechanical increment words agree, so $L=0$. Substitution gives
$2\cdot7-3\cdot5=-1$ and
$4\cdot5-3\cdot7=-1$. $\square$

**Consequence.** Negative height zero is nonempty. The positive
height-zero exclusion cannot be imported into the negative-$D$ branch.

### NDC-R6b. The $-17$ Cap-Primitive And Cone-Debt Certificate

**Status: Proved.**

For

```math
w=11110111000,
\qquad
(n,u,z)=(11,7,4),
\qquad
D=-139,
```

the exact bridge data are

```math
a=(0,1,0,1,0,1,1),
```

```math
\mathbf g=(0,0,0,1,0,0,3),
```

```math
L=(0,0,1,1,1,1,2),
\qquad
H=2,
```

```math
v=(4,4,2,2,2,2,1),
```

```math
(y_t)=(17,25,37,55,41,61,91),
```

```math
\mu=(68,100,74,110,82,122,91).
```

Direct substitution gives

```math
A\mu=-v.
\tag{NDC-R6b.1}
```

The character weights are

```math
(729,486,648,432,576,384,512).
```

For the two proper caps and the full source,

```math
\operatorname{Char}_{a,0}(\operatorname{Cap}_0(L))
=512\equiv95\pmod{139},
```

```math
\operatorname{Char}_{a,0}(\operatorname{Cap}_1(L))
=4592\equiv5\pmod{139},
```

```math
\operatorname{Char}_{a,0}(v)
=9452
=68\cdot139
\equiv0\pmod{139}.
\tag{NDC-R6b.2}
```

Thus the primitive height-two bridge is cap-primitive: its full source
vanishes and neither proper cap does.

The top set is $\{6\}$. The signed CTF source and the magnitude-Euclidean
source are respectively

```math
q^{\mathrm{ctf}}
=(2,2,1,1,1,-1,2),
```

```math
\mu'
:=
\frac{\mu-e}{2}
=(34,50,37,55,41,61,45),
```

```math
A\mu'
=
(-2,-2,-1,-1,-1,-3,1).
\tag{NDC-R6b.3}
```

Although these are different internal peel gauges, their top-entrance
endpoint states agree. The first local magnitude arc is

```math
16\cdot34-9\cdot61=-5,
```

with exact pins

```math
3\cdot61+1=2\cdot4\cdot23,
\qquad
2\cdot34+1=3\cdot23.
```

There is one top entrance, so the full first-return circuit is

```math
(2^{11}-3^7)\cdot61
=
-8479.
\tag{NDC-R6b.4}
```

At $B=7$, since $\max_t\mu_t=122<128$,

```math
\operatorname{Code}_7(v)
=(60,28,54,18,46,6,37),
```

```math
\operatorname{Debt}_7(v)
=(1,-1,1,-1,1,-1,-1)
=-A\mathbf1,
```

whereas

```math
\operatorname{Code}_7(-v)=\mu,
\qquad
\operatorname{Debt}_7(-v)=0.
\tag{NDC-R6b.5}
```

The physical least-cylinder data are

```math
R
=(2031,2023,2011,1993,1966,2007,1987,1957,1912,1980,2014),
```

```math
\upsilon
=(-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1),
```

```math
\kappa
=(-1,-1,-1,-1,1,-1,-1,-1,1,1,1).
\tag{NDC-R6b.6}
```

**Proof.** The bridge recurrence
$L_{t+1}=L_t+a_t-g_t$ gives the displayed $L$. Multiplication by
$v_t=2^{H-L_t}$ gives $\mu$, and the seven bridge equations verify
(NDC-R6b.1). Applying the displayed positive character weights gives
(NDC-R6b.2). The word has prime length $11$ and is nonconstant, so it is
primitive. Direct application of the two peel definitions gives
(NDC-R6b.3), and interval contraction gives (NDC-R6b.4). Equations
(NDC-R5.6)--(NDC-R5.8) give (NDC-R6b.5). Finally,
$R_j$ is the least residue of the negative phase coordinate modulo
$2^{11}$; substitution in the physical lift and carry definitions gives
(NDC-R6b.6). $\square$

**Consequences.**

1. A sign-free claim that full cap zero forces a proper cap zero is false.
2. After negating the literal signed-CTF states, every contracted
   top-to-top source reverses sign. The Euclidean magnitude peel has a
   mixed-sign coordinate source and agrees only at top-entrance endpoints.
3. Positive lift-zero and carry-free conclusions do not extend to this
   negative cycle.
4. At its canonical top-adaptive depth $B=7$, every magnitude high digit is
   zero. This specimen tests cone orientation and source debt, not a
   nontrivial high-digit carry atom.

### NDC-R6c. Maximal Proper-Cap Class Shadows For The $-17$ Specimen

**Status: Proved.**

The cokernel of the $-17$ bridge is cyclic of prime order $139$. Both
proper cap classes have additive order $139$, because their character
residues $95$ and $5$ in NDC-R6b are nonzero modulo $139$.

For either proper cap source $s$, initialize the sign-general CTF-R6 debt
renormalization at $Q_0=s$, and write $[q]:=q+A\mathbb Z^u$. Its cokernel
shadow is

```math
[Q_B]=2^{-B}[s],
```

and has exact period

```math
\boxed{138.}
\tag{NDC-R6c.1}
```

The two nonzero coupled top-peel half-classes
$\frac12[e^{\mathrm{top}}]$ and
$-\frac12[e^{\mathrm{top}}]$ also have additive order $139$ and the same
exact shadow period.

**Proof.** A nonzero element of a group of prime order $139$ has additive
order $139$. Fermat's theorem makes the multiplicative order of $2$ modulo
$139$ divide $138$. Directly,

```math
2^{69}\equiv-1,
\qquad
2^{46}\equiv96,
\qquad
2^6\equiv64
\pmod{139}.
```

These exclude every proper divisor obtained from the prime factors
$138=2\cdot3\cdot23$, so
$\operatorname{ord}_{139}(2)=138$. The sign-general class-rotation formula
then gives (NDC-R6c.1). Multiplication by the unit $\pm2^{-1}$ preserves
additive order, proving the half-class statement. $\square$

**Scope note.** This is an exact cokernel-shadow period. It does not claim
that a full integer debt-state orbit has exact period $138$; the
sign-general CTF-R6 theorem only forces any eventual vector period to be a
multiple of its class-shadow period.

## NDC-R7. Cap-Free Signed Odd-Gap Calculus And Minimum Sieve

**Status: Proved.**

Let $\boldsymbol\gamma=(\gamma_t)_{t\in\mathbb Z/u\mathbb Z}$ be an
arbitrary cyclic nonnegative gap word, put

```math
n:=\sum_{t=0}^{u-1}(\gamma_t+1),
\qquad
D:=2^n-3^u\ne0,
\qquad
\sigma:=\operatorname{sgn}(D),
\qquad
Q:=|D|.
```

Let $x_t\in\mathbb Q_{>0}$ be its unique rational periodic profile in
magnitude orientation. If the word is integer-admissible, $x_t$ is the
positive odd coordinate when $D>0$ and the magnitude of the negative odd
coordinate when $D<0$. Then

```math
2^{\gamma_t+1}x_{t+1}-3x_t=\sigma,
\qquad
n=\sum_{t=0}^{u-1}(\gamma_t+1).
\tag{NDC-R7.1}
```

For a nonempty cyclic odd-phase block $I=[p,q)$, put

```math
r_I:=q-p,
\qquad
K_I:=\sum_{t=p}^{q-1}(\gamma_t+1),
```

and define the positive block source

```math
R_I
:=
\sum_{\ell=0}^{r_I-1}
2^{\sum_{s=0}^{\ell-1}(\gamma_{p+s}+1)}
3^{r_I-1-\ell}.
```

Exact composition gives

```math
\boxed{
2^{K_I}x_q-3^{r_I}x_p=\sigma R_I.
}
\tag{NDC-R7.2}
```

For a full lap rooted at $p$,

```math
\boxed{Qx_p=R_{\mathrm{full},p}.}
\tag{NDC-R7.3}
```

The full source is the rooted affine numerator
$R_{\mathrm{full},p}=\rho(w_p)$. Thus the imported affine-word criterion
shows that the signed odd-gap model is complete at candidate level without
a bridge or cap tower:

```math
\boxed{
Q\mid R_{\mathrm{full},p}\text{ for one root }p
\iff
\text{the gap word closes to a signed integer cycle}.
}
\tag{NDC-R7.3a}
```

Equivalently, divisibility then holds at every root.

Now assume the cycle has least period and more than one odd phase, and let

```math
m:=\min_t x_t.
```

At a minimum root,

```math
\boxed{\gamma_t=0,\qquad m\equiv-\sigma\pmod4,}
\tag{NDC-R7.4}
```

and

```math
\boxed{
m>\frac{3^{u-1}}Q,
\qquad
m<
\frac1{|2^{n/u}-3|}.
}
\tag{NDC-R7.5}
```

The exact odd-phase product is

```math
\boxed{
\Lambda_{n,u}
:=
\frac{2^n}{3^u}
=
\prod_{t=0}^{u-1}
\left(1+\frac{\sigma}{3x_t}\right).
}
\tag{NDC-R7.6}
```

Because the least-period odd phases are distinct odd integers, their sorted
values obey $x_{(k)}\ge m+2k$. Consequently,

```math
\Lambda_{n,u}
\le
C^+_{u,m}
:=
\prod_{k=0}^{u-1}
\left(1+\frac1{3(m+2k)}\right)
\quad(D>0),
\tag{NDC-R7.7}
```

```math
\Lambda_{n,u}
\ge
C^-_{u,m}
:=
\prod_{k=0}^{u-1}
\left(1-\frac1{3(m+2k)}\right)
\quad(D<0).
\tag{NDC-R7.8}
```

The products have the exact forms

```math
C^+_{u,m}
=
\frac{\Gamma(m/2)}{\Gamma(m/2+1/6)}
\frac{\Gamma(u+m/2+1/6)}{\Gamma(u+m/2)},
```

```math
C^-_{u,m}
=
\frac{\Gamma(m/2)}{\Gamma(m/2-1/6)}
\frac{\Gamma(u+m/2-1/6)}{\Gamma(u+m/2)}.
```

In either sign,

```math
\boxed{
\left|n-u\lambda_3\right|
\le
\frac16\log_2u+O_m(1).
}
\tag{NDC-R7.9}
```

On the negative side, (NDC-R7.4) gives $m\equiv1\pmod4$.
The cases $m=1$ and $m=5$ continue deterministically into the $-1$ and
$-5$ cycles. Any new negative cycle therefore has $m\ge9$, and
(NDC-R7.5) gives

```math
\boxed{
\frac nu>\log_2\frac{26}{9}>\frac32,
\qquad
\frac zu>\frac12.
}
\tag{NDC-R7.10}
```

**Proof.** The imported affine fixed-point formula gives the unique rational
periodic profile. In magnitude orientation its odd-to-odd branch equation
is (NDC-R7.1). Iterating it over $I$ proves (NDC-R7.2), and taking a full
lap gives $Dx_p=\sigma R_{\mathrm{full},p}$, which is (NDC-R7.3) and also
proves $x_p>0$ at every root. The displayed full source is exactly the
rooted affine numerator $\rho(w_p)$, so the imported integer-cycle
criterion $D\mid\rho(w_p)$ proves (NDC-R7.3a), including its converse.

If $\gamma_t\ge1$ at a minimum, then the left side of
$2^{\gamma_t+1}x_{t+1}=3m+\sigma$ is at least $4m$, which is too large in
either nontrivial sign case. Hence $\gamma_t=0$. Reduction modulo four
then gives $m\equiv-\sigma\pmod4$. In the full source rooted at that
minimum, the first term is $3^{u-1}$ and the remaining terms are positive,
proving the first inequality in (NDC-R7.5).

Multiplying (NDC-R7.1) divided by $3x_t$ proves (NDC-R7.6). Bounding every
factor by its minimum-phase value and using distinctness makes the second
inequality in (NDC-R7.5) strict. Sorting the phases proves
(NDC-R7.7)--(NDC-R7.8). Writing $a=m/2$ turns each product into
$\prod_{k=0}^{u-1}(k+a\pm1/6)/(k+a)$, giving the gamma formulas.
The standard gamma-ratio asymptotic is $u^{\pm1/6}$ times a positive
$m$-dependent constant, which proves (NDC-R7.9). Finally, $m\ge9$ and the
negative bound in (NDC-R7.5) imply
$2^{n/u}>3-1/9=26/9$, proving (NDC-R7.10). $\square$

**Scope note.** The resonance bound is sign-uniform but not a cycle
classification. It constrains the row and the minimum without controlling
how the positive gaps are arranged.

### NDC-R7a. Height-Zero One-Zero Classification

**Status: Proved.**

Suppose a negative bridge has height zero and $z=1$. Up to rotation, its
actual gap word is $(0,\ldots,0,1)$ and its binary word is $1^u0$. Its
positive fixed-point magnitude is

```math
y
=
\frac{3^u-2^u}{3^u-2^{u+1}}
=
1+\frac{2^u}{3^u-2^{u+1}}.
\tag{NDC-R7a.1}
```

Therefore the only integral cycle in this family is $u=2$, namely $-5$.

**Proof.** The denominator in (NDC-R7a.1) is positive and odd. If $y$ is
integral, that denominator divides $2^u$, so it must equal one:

```math
3^u-2^{u+1}=1.
```

Modulo eight forces $u=2v$ for $u\ge2$. Then
$(3^v-1)(3^v+1)$ is a power of two. Both factors must be powers of two and
differ by two, so they are $2$ and $4$. Hence $v=1$, $u=2$, and
$y=5$. $\square$

**Scope note.** This classifies only the height-zero slice with $z=1$.
Height-zero words with more zero steps remain subject to the full
divisibility condition.

## NDC-R8. Shifted Standard-Run Localization

**Status: Proved.**

Let $(x_t)$ be the rational signed fixed profile of a rooted parity word,
written in positive magnitudes and satisfying NDC-R7.1. For either
determinant sign, an actual consecutive gap pair $(0,1)$ obeys

```math
8x_{\mathrm{out}}-9x_{\mathrm{in}}=5\sigma.
\tag{NDC-R8.1}
```

With the signed shift

```math
S:=x+5\sigma,
```

a run $(0,1)^k$ is homogeneous:

```math
\boxed{
S_{\mathrm{in}}=8^kh,
\qquad
S_{\mathrm{out}}=9^kh,
\qquad
h\in\mathbb Q.
}
\tag{NDC-R8.2}
```

If both endpoints are integral odd phases, then $h\in2\mathbb Z$. If they
are integral top entrances, then $h\in4\mathbb Z$. Let the nonempty
complement $C$ run from the standard run's output back to its input, and
write

```math
A_Cx_{\mathrm{in}}-B_Cx_{\mathrm{out}}=\sigma R_C,
\qquad
R_C>0.
```

Then

```math
\boxed{
R_C+5(A_C-B_C)=Qh,
}
\tag{NDC-R8.3}
```

and, for the full rooted translation numerator $\rho_{\mathrm{in}}$,

```math
\boxed{
8^k\bigl(R_C+5(A_C-B_C)\bigr)
=
\rho_{\mathrm{in}}+5D.
}
\tag{NDC-R8.4}
```

Thus

```math
Q\mid R_C+5(A_C-B_C)
\iff
D\mid\rho_{\mathrm{in}}.
\tag{NDC-R8.5}
```

An all-standard least-period circuit is impossible for $D>0$ and is
exactly $-5$ for $D<0$.

**Proof.** Eliminate the middle odd phase from
$2x_1-3x_0=\sigma$ and $4x_2-3x_1=\sigma$ to obtain
(NDC-R8.1). The shift makes it $8S_{\mathrm{out}}=9S_{\mathrm{in}}$.
Iteration proves (NDC-R8.2). If the endpoints are integral, coprimality of
$8^k$ and $9^k$ makes $h$ integral; oddness of $x$ makes it even. At an
integral top entrance the actual outgoing gap is zero, so
$2x_{t+1}=3x_t+\sigma$ with $x_{t+1}$ odd. Hence
$x_t\equiv-\sigma\pmod4$, which makes $h$ divisible by four.

Substitute $x=S-5\sigma$ into the complementary block equation. Its left
side in shifted variables is

```math
(A_C8^k-B_C9^k)h=Dh=\sigma Qh,
```

which proves (NDC-R8.3). Since
$\rho_{\mathrm{in}}=Qx_{\mathrm{in}}
=Q(8^kh-5\sigma)$, (NDC-R8.4) follows, and (NDC-R8.5) is immediate.
Here $Q$ is odd, so multiplication by $8^k$ is invertible modulo $Q$.
If every arc is standard, periodicity forces
$(8^k-9^k)S=0$, hence $S=0$. This gives $x=-5$ in the positive
orientation and is impossible; in the negative orientation it gives the
repeated $(0,1)$ orbit of magnitude $5$, whose least-period member is
$-5$. $\square$

For the $-17$ cycle, the actual pair $37\to55\to41$ has gaps $(0,1)$.
Here $\sigma=-1$, $S_{\mathrm{in}}=32$, $S_{\mathrm{out}}=36$, and
$h=4$. Its complement has

```math
(A_C,B_C,R_C)=(256,243,491),
```

and

```math
491+5(256-243)=556=4\cdot139.
\tag{NDC-R8.6}
```

**Scope note.** The localization is exact and cap-free, but
(NDC-R8.5) shows that its full-modulus condition is the ordinary closure
condition in shifted form. A stronger exclusion needs an independent
restriction on which sources the same complementary block can realize.

## NDC-R9. Negative Exceptional-Skeleton Follow-Up

**Status: Proved under negative integer admissibility and the canonical
positive-height CTF-R15 hypotheses.**

For a negative least-period cycle distinct from $-5$, NDC-R7 gives
$z/u>1/2$. Hence the lower-mechanical increment word has no cyclic $00$,
and the structural part of the CTF-R15a coarea proof transfers. In
particular,

```math
\operatorname{slack}_{\mathrm{co}}(L)
=
z+1-H-m_{\mathrm{top}}(L)
\ge1,
```

```math
1
\le
e_{\mathrm{exc}}(L)
\le
\operatorname{slack}_{\mathrm{co}}(L).
\tag{NDC-R9.1}
```

The lower bound is sign-free: the terminal mechanical edge
$a_{u-1}=1$ is not a height rise and therefore lies in an exceptional
top-to-top arc. Thus the canonical positive-height rank-zero branch is
empty on both signs. The $-5$ circuit is the height-zero control, not a
positive-height rank-zero exception.

For negative top-entrance magnitudes $r_i$, a standard arc is

```math
8r_{i+1}-9r_i=-5.
```

Writing $s_i=r_i-5$ gives the homogeneous standard-run relation. In rank
one, with $k=m_{\mathrm{top}}-1$ standard arcs and one exceptional
complement,

```math
A_E=2^{n-3k},
\qquad
B_E=3^{u-2k},
```

```math
r_{\mathrm{in}}=5+8^ks,
\qquad
r_{\mathrm{out}}=5+9^ks,
\qquad
s\in4\mathbb Z_{>0},
```

and, writing its positive first-return magnitude source by

```math
A_Er_{\mathrm{in}}-B_Er_{\mathrm{out}}=-q_E^-,
\qquad
q_E^->0,
```

it satisfies

```math
\boxed{
q_E^-+5(A_E-B_E)=Qs.
}
\tag{NDC-R9.2}
```

For $k=0$ this is the full-lap identity, not a new restriction. The
$-17$ one-top circuit has

```math
r=61,
\qquad
s=56,
\qquad
q_E^-=8479,
```

and (NDC-R9.2) reads
$8479+5(2048-2187)=139\cdot56$.

The complementary source-size gate also transfers. Put

```math
\vartheta:=\frac{2^{n/u}}3<1,
\qquad
G_\vartheta(d):=\sum_{j=0}^{d-1}\vartheta^j,
\qquad
C_H:=\max\{2,2^{H-1}\}.
```

For a nonempty top-aligned block $I$ of temporal length $d_I$, its positive
magnitude source obeys

```math
0<
\frac{q_I^-}{B_I}
<
\frac{2C_H}{3}G_\vartheta(d_I).
\tag{NDC-R9.3}
```

Consequently, a complement to $k\ge1$ standard arcs must satisfy

```math
\boxed{
4\cdot9^k(1-\Lambda_{n,u})
<
\frac{2C_H}{3}G_\vartheta(u-2k)
+
5\left(
\Lambda_{n,u}\left(\frac98\right)^k-1
\right).
}
\tag{NDC-R9.4}
```

**Proof.** NDC-R7.10 supplies the no-$00$ hypothesis. The coarea identity,
the unused-one charge, and the exceptional-arc upper charge are
combinatorial and unchanged. The terminal edge proves the lower bound as
stated. NDC-R8 supplies the standard shift and (NDC-R9.2).

For (NDC-R9.3), expand the contracted source coordinatewise, discard
negative peeled-source coordinates, bound every remaining coordinate by
$C_H$, and use mechanical interval balance
$A_{[t,t+j)}/3^j<2\vartheta^j$. For the complement,

```math
\frac{Q}{B_E}=9^k(1-\Lambda_{n,u}),
\qquad
\frac{A_E}{B_E}
=
\Lambda_{n,u}\left(\frac98\right)^k.
```

Divide (NDC-R9.2) by $B_E$, use $s\ge4$, and apply (NDC-R9.3) to obtain
(NDC-R9.4). $\square$

**Scope note.** The aggregate rank-one pin can classify neither the
one-top $-17$ cycle nor a general exceptional block. The remaining exact
interface is source membership: the value
$Qs-5(A_E-B_E)$ must be shown to miss, or belong to, the first-return
source set realizable by the same legal exceptional block. The positive
row-uniform
rectangles of CTF-R16 and the positive shortest-source inequality of
CTF-R17a do not transfer merely by changing signs.

## NDC-R10. Descent-Compressed Exact Closure

**Status: Imported proved for (NDC-R10.2)--(NDC-R10.3) from Brox's
Lemma 3.1; Proved for the local translation and
(NDC-R10.4)--(NDC-R10.7).**

Let

```math
\delta:=\#\{t:\gamma_t>0\},
```

and assume that the gap word has least period $u$ (equivalently, that the
signed odd-cycle candidate is primitive). List the positive-gap sites
cyclically as $\tau_j$. Put

```math
h_j:=\gamma_{\tau_j}>0,
\qquad
d_j:=\tau_{j+1}-\tau_j\pmod u,
```

where the congruence is represented by its least positive value, so
$1\le d_j\le u$ and $d_j=u$ when $\delta=1$. Then

```math
\sum_{j=0}^{\delta-1}h_j=z,
\qquad
\sum_{j=0}^{\delta-1}d_j=u.
```

For $\delta\ge1$, define the local descent source

```math
\mathscr H_j
:=
\sum_{\ell=0}^{\delta-1}
2^{
\sum_{r=0}^{\ell-1}(h_{j+r}+d_{j+r})
}
(2^{h_{j+\ell}}-1)
3^{
\sum_{r=\ell}^{\delta-2}d_{j+r}
}.
\tag{NDC-R10.1}
```

Brox's criterion, translated from his $(k,n)$ to the repository's $(n,u)$,
is

```math
\boxed{
Q\mid\mathscr H_j\text{ for one }j
\iff
Q\mid\mathscr H_j\text{ for every }j
\iff
\text{the gap necklace closes to a signed integer cycle}.
}
\tag{NDC-R10.2}
```

In particular,

```math
\boxed{
\min_j\mathscr H_j<Q
\quad\Longrightarrow\quad
\text{no signed integer cycle}.
}
\tag{NDC-R10.3}
```

Put

```math
A_j:=2^{h_j+d_j},
\qquad
B_j:=3^{d_j},
\qquad
c_j:=2^{h_j}-1.
```

The neighboring sources satisfy the exact law

```math
\boxed{
A_j\mathscr H_{j+1}
-
B_{j-1}\mathscr H_j
=
Dc_j.
}
\tag{NDC-R10.4}
```

Because $D$ is coprime to six, (NDC-R10.4) itself proves the
one-root/every-root propagation in (NDC-R10.2).

On a divisible necklace, define the positive odd quotients

```math
M_j:=\frac{\mathscr H_j}{Q}.
```

Then

```math
\boxed{
A_jM_{j+1}-B_{j-1}M_j=\sigma c_j.
}
\tag{NDC-R10.5}
```

The quotients localize the actual magnitudes:

```math
\boxed{
x_{\tau_j}+\sigma
=
2\cdot3^{d_{j-1}-1}M_j,
\qquad
x_{\tau_j+1}+\sigma
=
2^{d_j}M_{j+1}.
}
\tag{NDC-R10.6}
```

For a nontrivial cycle, the global minimum occurs immediately after some
positive gap, and its own gap is zero. Hence for some $d_*\ge2$ and odd
$q_*\ge1$, with $q_*=M_{j+1}=\mathscr H_{j+1}/Q$ at that run,

```math
\boxed{
m+\sigma=2^{d_*}q_*.
}
\tag{NDC-R10.7}
```

Thus negative minima have the exact form $m=2^{d_*}q_*+1$, while positive
minima have the exact form $m=2^{d_*}q_*-1$.

**Proof.** Formula (NDC-R10.1) is Brox's $\psi$ source after a cyclic
reindexing with his $k_{t+1}=\gamma_t+1$, his odd period set to $u$, and
his full exponent set to $n$. His Lemma 3.1 gives (NDC-R10.2), and
positivity gives (NDC-R10.3).

For (NDC-R10.4), multiply $\mathscr H_{j+1}$ by $A_j$ and
$\mathscr H_j$ by $B_{j-1}$. All interior summands cancel; the two boundary
terms are $2^nc_j$ and $3^uc_j$. Division by $Q$ proves
(NDC-R10.5). Shifting the odd magnitude by
$s_t:=x_t+\sigma$ turns the gap recurrence into

```math
2^{\gamma_t+1}s_{t+1}-3s_t
=
2\sigma(2^{\gamma_t}-1).
```

Contracting from one positive-gap site to the next gives the independently
checkable intermediate identity

```math
2^{h_j+d_j}s_{\tau_{j+1}}
-
3^{d_j}s_{\tau_j}
=
2\sigma(2^{h_j}-1)3^{d_j-1}.
```

By (NDC-R10.5), the values
$\widetilde s_{\tau_j}:=2\cdot3^{d_{j-1}-1}M_j$ satisfy this contracted
identity. Uniqueness of the periodic rational profile gives
$s_{\tau_j}=\widetilde s_{\tau_j}$, proving the first formula in
(NDC-R10.6); the intervening zero-gap run gives the second. A zero gap
strictly raises every nontrivial magnitude, while a global minimum cannot
itself have a positive gap by NDC-R7.4. Therefore the minimum is the first
phase after a positive gap and the next positive-gap site is at least two
odd phases away. The second formula in (NDC-R10.6) proves (NDC-R10.7).
$\square$

Brox also proves that only finitely many signed cycles satisfy
$\delta<2\log u$, with natural logarithm, and therefore only finitely many
exist for each fixed $\delta$. His quantitative size estimate becomes

```math
\min_j\mathscr H_j
<
3^u\delta\,
2^{\max(0,\varepsilon_{n,u})-A_\delta u},
\qquad
A_\delta
=
\frac{\lambda_3-1}{\lambda_3^\delta-1}.
\tag{NDC-R10.8}
```

The saving $A_\delta u$ degenerates exponentially in $\delta$.

Source: Thomas Brox,
[“Collatz cycles with few descents”](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9229.pdf),
Theorem 1.1, Corollary 1.2, and Lemma 3.1.

### NDC-R10a. Tight Negative Size-Gate Classification

**Status: Proved under NDC-R10 with $D<0$.**

Suppose

```math
\min_j\mathscr H_j=Q,
```

and let $j$ attain the minimum. Equality already makes
$Q\mid\mathscr H_j$, so NDC-R10.2 closes the necklace to a signed integer
cycle. Write

```math
p:=d_{j-1},
\qquad
q:=d_j,
\qquad
h:=h_j.
```

Then $M_j=1$, and the negative quotient recurrence gives

```math
3^p-(2^h-1)=2^{h+q}M_{j+1}.
\tag{NDC-R10a.1}
```

Since $M_{j+1}$ is positive and odd,

```math
\boxed{
\nu_2\!\left(3^p-(2^h-1)\right)=h+q.
}
\tag{NDC-R10a.2}
```

The exact local alternatives are:

1. $h\ge3$ is impossible;
2. if $h=2$, then $p>1$ and $\nu_2(p-1)=q$; and
3. if $h=1$, then $q\ge2$ and $\nu_2(p)=q-1$.

**Proof.** Equation (NDC-R10a.1) is (NDC-R10.5) with
$\sigma=-1$ and $M_j=1$. Oddness proves (NDC-R10a.2). If $h\ge3$, the
left side modulo eight has valuation at most two, while $h+q\ge4$. For
$h=2$, the required valuation is that of $3^p-3$; positivity excludes
$p=1$, while $p$ must be odd, and
the two-adic lifting formula gives
$\nu_2(3^{p-1}-1)=2+\nu_2(p-1)=2+q$. For $h=1$, $p$ must be even and
$\nu_2(3^p-1)=2+\nu_2(p)=1+q$. $\square$

For $-17$, $Q=139$ and $(M_j)=(1,5)$. At the minimizing source,
$(h,q,p)=(1,3,4)$, so $\nu_2(p)=2=q-1$. The $-5$ control has
$(h,q,p)=(1,2,2)$ and satisfies the same alternative.

**Scope note.** This is a genuine refinement of the equality boundary in
the size gate. It does not classify the strict-survivor case
$\min_j\mathscr H_j>Q$.

### NDC-R10b. Exact Low-Descent Boundary

**Status: Imported proved.**

For nonzero least-period odd cycles:

| $\delta$ | positive signed cycles | negative signed cycles |
|---:|---|---|
| 0 | none | $-1$ only |
| 1 | $+1$ only | $-5$ only |
| 2 | none | $-17$ only |

Consequently, every new negative least-period cycle has

```math
\boxed{\delta\ge3.}
\tag{NDC-R10b.1}
```

**Justification.** Brox's Remark 2.3 gives the unique non-descending fixed
point $-1$. Steiner's one-cycle result gives the positive $\delta=1$
classification, while the $3x-1$ one-cycle statement gives $-5$.
Simons proves the nonexistence of a nontrivial positive two-cycle and, in
his Section 6, the uniqueness of the negative two-cycle $-17$. Here
$\delta=\#\{t:\gamma_t>0\}$. On every nontrivial signed cycle, a zero gap
strictly raises the next odd magnitude, while a positive gap and its
intervening even chain strictly lower it to the next odd magnitude.
Therefore the number of Simons local-minimum blocks is exactly the number
$b$ of cyclic runs in the positive support of
$\boldsymbol\gamma$. Since $b\le\delta$, the cases $\delta\le2$ have at
most two Simons blocks and are covered by the one- and two-cycle theorems.
The $-1$ fixed point is the separate $b=\delta=0$ case. Simons's repeated
“trivial $m$-cycles” are repetitions of a shorter cycle and are excluded by
the least-period hypothesis.

Source: John L. Simons,
[“A simple (inductive) proof for the non-existence of 2-cycles of the
$3x+1$ problem”](https://pure.rug.nl/ws/portalfiles/portal/177946633/A_simple_inductive_proof_for_the_non_existence_of_2_cycles_of_the.pdf),
main theorem and Section 6; Brox, Remark 2.3.

### NDC-R10c. Exact Finite Direct-Obstruction Census

**Status: Computer-assisted proved through binary length $20$.**

The exact census enumerated every primitive binary necklace with
$1\le n\le20$, at least one odd bit, and $D<0$. It used arbitrary-precision
integer arithmetic, reconstructed the full gap word, computed every
$\mathscr H_j$, and cross-checked NDC-R10.2 against ordinary rooted
divisibility on each row. The enumeration is deterministic and has no
random seed.

Of $16{,}100$ primitive negative necklaces:

1. $13{,}769$ satisfy $\min_j\mathscr H_j<Q$ and are excluded by size;
2. $2{,}331$ survive the size gate; and
3. exact divisibility retains only $-1$, $-5$, and $-17$.

The two positive-descent hits lie on the equality boundary
$\min_j\mathscr H_j=Q$, with source tuples $(1)$ and $(139,695)$. The
$-1$ fixed point has $\delta=0$ and no descent-source tuple; the probe
records it separately as a $Q=1$ boundary control.

The reproducibility command is

```bash
uv run python tools/probe_negative_brox_direct.py \
  --max-length 20 \
  --output-prefix working_data/negative_determinant_cycles/brox_direct_n20_20260731 \
  --heartbeat-seconds 2 \
  --checkpoint-rows 500
```

Raw rows, launch/log provenance, per-descent counts, and the exact boundary
are in
[brox_direct_n20_20260731_summary.md](../../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731_summary.md).
The raw stream is
[brox_direct_n20_20260731.csv](../../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731.csv),
and the detached run log is
[brox_direct_n20_20260731.log](../../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731.log).
The implementation is
[tools/probe_negative_brox_direct.py](../../../../../../tools/probe_negative_brox_direct.py),
with focused checks in
[tests/test_probe_negative_brox_direct.py](../../../../../../tests/test_probe_negative_brox_direct.py).

**Boundary.** Nothing is claimed for binary length above $20$. The finite
audit tests the exact mechanism; it is not an all-length negative-cycle
classification.

## 3. Direct-Obstruction Interface

For either sign, let $\mathcal W_\sigma$ be the primitive gap necklaces
with

```math
0<z=\sum_t\gamma_t<u,
\qquad
\delta\ge3,
\qquad
\sigma(2^{u+z}-3^u)>0.
```

The strict condition $z<u$ loses no nontrivial signed cycle. For $D<0$ it
follows from $n/u<\lambda_3<2$; for $D>0$, NDC-R7.6 gives
$2^n=\prod_t(3+1/x_t)<4^u$ outside the $+1$ cycle, hence $n<2u$.

Define

```math
\mathcal C_\sigma^{\mathrm{dir}}
:=
\{
[\boldsymbol\gamma]\in\mathcal W_\sigma:
Q\mid\mathscr H_0
\},
```

and the size-survivor superset

```math
\mathcal S_\sigma^{\mathrm{dir}}
:=
\{
[\boldsymbol\gamma]\in\mathcal W_\sigma:
Q\le\min_j\mathscr H_j
\}.
```

By NDC-R10 and NDC-R10b,
$\mathcal C_+^{\mathrm{dir}}$ is exactly the set of nontrivial positive
least-period cycles, if any, and $\mathcal C_-^{\mathrm{dir}}$ is exactly
the set of negative least-period cycles beyond $-1,-5,-17$, if any. This
is a cap-free representation of the exact cycle sets; other established
theorems may separately exclude subsets. No cap-tower object occurs in
either definition.

This is an exact simplification of the candidate language, not an
all-length exclusion. The remaining obstruction is concentrated in
high-descent source nonattainment:

1. a size proof would show some $\mathscr H_j<Q$;
2. a residue proof would show $Q\nmid\mathscr H_j$;
3. on the negative sign, the equality boundary is constrained by
   NDC-R10a; and
4. Brox's analytic saving weakens exponentially as $\delta$ grows.

The standard-run and CTF rank pins are compatible localizations of the same
full closure class. They become stronger only when paired with an
independent theorem restricting the source set realizable by the same
legal block.

## 4. CTF Interface Summary

The completed sign audit establishes:

| CTF mechanism | Negative-$D$ disposition |
|---|---|
| legal bridge reconstruction, Smith form, character, cokernel | sign-free after using $|D|$ for moduli |
| Green positivity | reverses exactly with $\operatorname{sgn}(D)$ |
| CTF-R1 cap descent | survives in magnitude orientation |
| CTF-R1b modular window | gains a minus sign for $\mu$ |
| CTF-R1c mixed peel-debt response | not sign-uniform without reorientation |
| literal signed CTF-R2 peel | source table survives; response states are negative |
| Euclidean magnitude peel | new mixed-sign source table (NDC-R6b.3); agrees with the signed peel only after top-to-top contraction |
| CTF-R3 first-return circuit | after negating signed-CTF states, becomes the negative-source circuit NDC-R4 |
| coarea and multiplier products | sign-free |
| CTF-R3a extremal window | reverses as NDC-R4a |
| CTF-R3b amplitude bound | denominator $\vartheta-1$ becomes $1-\vartheta$ |
| CTF-R5 magnitude digits | carry alphabet becomes $[-4,2]$ |
| unsigned positive-source zero debt | false; universal debt is $-A\mathbf1$ |
| oriented negative-source zero debt | true |
| CTF-R15 coarea and rank-zero gate | sign-free after NDC-R7.10 supplies the no-$00$ condition; positive-height rank zero is empty |
| CTF-R15b standard-run pins | shift changes from $x+5$ to $x-5$; full modulus becomes $|D|$ |
| CTF-R16b complementary source gate | transfers as NDC-R9.3--NDC-R9.4 with $1-\Lambda_{n,u}$ |
| CTF-R16/CTF-R16a positive rectangles | do not transfer; they use positive row and basin bounds |
| CTF-R17 source/lift pins | sign-free with oriented sources and modulus $|D|$; different splits still give one residue |
| CTF-R17a shortest-source inequality | does not transfer; its proof uses $D>0$ and positive-cycle bounds |

## 5. Open Boundary And Stopping Point

This thread does not classify all negative integer cycles or prove that the
$-5$ and $-17$ examples exhaust them. Such a classification is the separate
$3x-1$ generalized Collatz problem.

The direct round isolates the exact remaining obstruction more sharply:

1. the low-descent negative branch is complete: only $-1,-5,-17$ occur
   for $\delta\le2$;
2. every remaining candidate is a primitive $\delta\ge3$ gap necklace
   with $Q\le\min_j\mathscr H_j$;
3. exact closure is the single propagated condition
   $Q\mid\mathscr H_j$;
4. equality at the size boundary has the local two-adic alternatives in
   NDC-R10a; and
5. neither the standard-run pin nor the descent-source congruence is an
   independent second full-modulus condition.

What remains unproved is a uniform high-descent source-nonattainment theorem:
one must force $\mathscr H_j<Q$, force a nonzero residue modulo $Q$, or
otherwise rule out the integral quotient dynamics (NDC-R10.5) when
$\delta\ge3$. Brox's known analytic saving degenerates exponentially in
$\delta$, and the finite audit through length $20$ does not address that
all-length boundary.

For positive integer admissibility, the same direct candidate language and
the same coarse $\delta\ge3$, size, divisibility, and high-descent boundary
apply after changing $\sigma$. NDC-R10a's equality refinement is
negative-only. This identifies a cap-free theorem target but does not
establish that cap towers, or another complexity-control mechanism, are
unnecessary in a future proof.

## 6. Source Map

| Result | Main dependencies |
|---|---|
| NDC-R1 | cyclic interval contraction; sign-general cyclic Smith form and character |
| NDC-R2--NDC-R2a | NDC-R1; affine word formula; bridge gauge; valuation rigidity; odd-phase product |
| NDC-R3 | NDC-R1--NDC-R2; legal superlevel lowering |
| NDC-R4--NDC-R4a | NDC-R2; signed top peel; exact interval composition |
| NDC-R5 | NDC-R1--NDC-R2; positive eigenfunctional; Euclidean digit division |
| NDC-R6a--NDC-R6b | direct exact substitution into the preceding definitions |
| NDC-R6c | NDC-R6b; cyclic Smith form; sign-general CTF-R6 class rotation |
| NDC-R7--NDC-R7a | signed odd-gap composition; odd-phase product; minimum root; elementary one-zero divisibility |
| NDC-R8 | NDC-R7 block composition; signed shift across $(0,1)$; complementary full-product elimination |
| NDC-R9 | NDC-R7.10; NDC-R8; sign-free CTF-R15 coarea charge; oriented CTF-R16b source expansion |
| NDC-R10 | Brox Lemma 3.1; local notation translation; adjacent-source cancellation; shifted odd-gap recurrence |
| NDC-R10a | NDC-R10.5; odd quotient parity; two-adic lifting |
| NDC-R10b | Brox Remark 2.3; Steiner one-cycle theorem; Simons positive and negative two-cycle results |
| NDC-R10c | exact primitive-necklace enumeration and arbitrary-precision source/divisibility cross-check |
