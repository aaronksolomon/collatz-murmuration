# Resonant Transfer Results

Status: canonical exact-results note for RT-R1--RT-R16
Date: 2026-07-28

This file follows
[`results-file-standard.md`](../../../../results-file-standard.md), including its
stable-label, status, scope, derivation, and reusable named-subresult rules.
The source theory returns are preserved byte-exactly under
[`snapshots/`](../snapshots); all displayed formulas below have been
independently reconstructed and checked.

RT-R1--RT-R10 establish the formal representative-level transfer framework,
RT-R11 records an exact finite height-two wall certificate, RT-R12--RT-R15
give lifted cylinder gluing, the legal four-quantum wall, its finite
compatibility state, and an exact positive top-layer peel, and RT-R16 adds a
reduced mechanical ceiling and fixed-lift scalar consequences. They do not
prove the remaining all-row lifted-cylinder cycle rigidity, pin-perfect
rigidity, a uniform bounded pin radius, peel absorption, or Collatz cycle
nonexistence.

## 1. Setting And Imported Foundations

Fix a row $(n,u)$ with

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

Put

```math
d=\gcd(n,u)=\gcd(z,u),
\qquad
n=dn_0,
\quad
u=du_0,
\quad
z=dz_0,
```

so that $\gcd(u_0,z_0)=1$, and write

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_0=\mathsf U-\mathsf V,
\qquad
S_d=\frac{\mathsf U^d-\mathsf V^d}{\mathsf U-\mathsf V}.
```

Thus $D=D_0S_d$.  The following are imported proved inputs:

- RE-R1--RE-R6 give the cyclic obstruction/carry class, integral splitting,
  lifted-height, coprime Knight quotient, integral odd-phase elimination, and
  weighted Green gauge;
- WU-R4 gives the exact odd-gap compressed carry recurrence;
- CBR-R2 gives the coprime canonical boundary, while CBR-R9 gives the concrete
  contracted repayment circuit to which the abstract pin formalism applies;
  and
- RBN-R7 gives the coprime integral repayment quotient and Green numerator.

All other assertions used below are proved here.

## 2. RT-R1 — Functorial Cyclic Transfer Circuit

**Status: Proved.**

Let $m\ge1$, let $A_i$ be positive powers of $2$, let $B_i$ be positive
powers of $3$, and consider the cyclic system

```math
A_i y_{i+1}-B_i y_i=q_i,
\qquad i\pmod m.
\tag{RT-R1.1}
```

Put $A=\prod_iA_i$, $B=\prod_iB_i$, and assume $A\ne B$.  For a directed
interval $I=[r,s)$ define

```math
A_I=\prod_{i=r}^{s-1}A_i,
\qquad
B_I=\prod_{i=r}^{s-1}B_i,
```

and

```math
\Theta_I(q)
=
\sum_{j=r}^{s-1}
\left(\prod_{i=r}^{j-1}A_i\right)
\left(\prod_{i=j+1}^{s-1}B_i\right)q_j.
```

Then

```math
A_Iy_s-B_Iy_r=\Theta_I(q).
\tag{RT-R1.2}
```

Interval contraction is associative.  If $I$ and its complement $J$ meet at
$y_r,y_s$, then

```math
(A-B)y_r=B_J\Theta_I+A_I\Theta_J,
```

```math
(A-B)y_s=A_J\Theta_I+B_I\Theta_J.
\tag{RT-R1.3}
```

The cyclic matrix of (RT-R1.1) has

```math
\det C=(-1)^{m-1}(A-B),
\qquad
\operatorname{SNF}(C)
=\operatorname{diag}(1,\ldots,1,|A-B|).
\tag{RT-R1.4}
```

Consequently Green elimination, two-arc reciprocal closure, and the two
endpoint CRT pins are operations on one integral transfer equation.

### Proof

Multiply the equation at $j$ by the products of the earlier $A_i$ and later
$B_i$ shown in $\Theta_I$.  Consecutive interior terms cancel, proving
(RT-R1.2).  Repeating this operation after a prior contraction gives the same
weighted sum, which proves associativity.  Apply (RT-R1.2) to the two
complementary arcs and eliminate either endpoint to obtain (RT-R1.3).

The cyclic bidiagonal determinant has only the all-$A_i$ permutation and the
all-$B_i$ permutation, with the displayed relative sign.  For every
$k<m$, suitable $k\times k$ minors obtained by breaking the cyclic chain are
products only of $A_i$, while others are products only of $B_i$.  Their gcd is
$1$ because they are respectively powers of $2$ and $3$.  Every proper
determinantal divisor is therefore $1$, and the determinant gives the final
Smith invariant. $\square$

## 3. RT-R2 — Twisted-Sheet Knight Intertwiner And Cyclic Quotient

**Status: Proved for every row in the setting of Section 1.**

Choose $c,k\in\mathbb Z$ satisfying

```math
cu_0+kz_0=1
\tag{RT-R2.1}
```

and define

```math
\mathscr K_d
=
\mathbb Z[S,S^{-1},Y]
\big/(S^d-1,\;Y^{u_0}-2S^k).
\tag{RT-R2.2}
```

This is a free abelian group of rank $du_0=u$, with basis
$S^\sigma Y^r$, $0\le\sigma<d$, $0\le r<u_0$.

For

```math
\lambda_t=\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
\qquad
\bar r_t=tz_0-u_0\lambda_t,
\qquad
s_t\equiv-ct-k\lambda_t\pmod d,
```

put

```math
e_t=S^{s_t}Y^{u_0-1-\bar r_t},
\qquad
\Psi_d(v)=\sum_{t=0}^{u-1}v_te_t.
\tag{RT-R2.3}
```

The $e_t$ are a permutation of the monomial basis, so $\Psi_d$ is a
unimodular abelian-group isomorphism.  If

```math
a_t=
\left\lfloor\frac{(t+1)z_0}{u_0}\right\rfloor
-
\left\lfloor\frac{tz_0}{u_0}\right\rfloor
```

and

```math
(\mathcal G_av)_t=2^{a_t+1}v_{t+1}-3v_t,
\qquad
h=2S^cY^{z_0}-3,
```

then

```math
\boxed{h\Psi_d(v)=\Psi_d(\mathcal G_av).}
\tag{RT-R2.4}
```

Moreover,

```math
\det(m_h)=\pm D,
\qquad
\operatorname{SNF}(m_h)
=\operatorname{diag}(1,\ldots,1,D),
\tag{RT-R2.5}
```

and

```math
\boxed{\mathscr K_d/h\mathscr K_d\cong\mathbb Z/D\mathbb Z.}
\tag{RT-R2.6}
```

The construction is independent, up to an explicit integral ring
isomorphism, of the chosen Bézout pair $(c,k)$.

### Proof

The two monic relations in (RT-R2.2), together with $S^{-1}=S^{d-1}$, give
the displayed basis.  Since

```math
\bar r_{t+u_0}=\bar r_t,
\qquad
s_{t+u_0}=s_t-1,
```

each reduced $Y$-rank occurs on every sheet exactly once.  Hence the $e_t$
form the same basis in a different order.

The identities

```math
s_{t+1}=s_t-c-ka_t,
\qquad
\bar r_{t+1}=\bar r_t+z_0-u_0a_t
```

give

```math
2S^cY^{z_0}e_{t+1}=2^{a_t+1}e_t.
```

Comparing coefficients of $e_t$ proves (RT-R2.4).

Over $\mathbb C$, specialize $S=\zeta$ for $\zeta^d=1$.  The determinant on
that sheet character is the resultant

```math
\operatorname{Res}_Y
\left(Y^{u_0}-2\zeta^k,\;2\zeta^cY^{z_0}-3\right)
=\pm(\mathsf U\zeta-\mathsf V),
```

because $cu_0+kz_0=1$ and $n_0=u_0+z_0$.  Multiplying over all sheet
characters gives $|\det(m_h)|=\mathsf U^d-\mathsf V^d=D$.

In $\mathbb Z/D\mathbb Z$ define

```math
\sigma=\mathsf V\mathsf U^{-1},
\qquad
\gamma=2^{c-k}3^k.
\tag{RT-R2.7}
```

The inverses exist because $\gcd(D,6)=1$.  Direct use of (RT-R2.1) gives

```math
\sigma^d=1,
\qquad
\gamma^{u_0}=2\sigma^k,
\qquad
2\sigma^c\gamma^{z_0}=3.
```

Thus $S\mapsto\sigma$, $Y\mapsto\gamma$ defines a surjection
$\mathscr K_d/h\mathscr K_d\twoheadrightarrow\mathbb Z/D\mathbb Z$.
The source has order $D$ by the determinant computation, so the map is an
isomorphism.  Its cyclic cokernel proves the Smith form.

Every other solution of (RT-R2.1) is
$c'=c+\ell z_0$, $k'=k-\ell u_0$.  The substitution
$Y'=S^{-\ell}Y$ identifies the corresponding rings and leaves $h$ unchanged.
$\square$

### Scope note

RT-R2 is an integral representative-level intertwiner and an all-row extension
of the coprime Knight quotient.  It does not by itself preserve positivity
coordinatewise after applying either boundary component introduced below.

## 4. RT-R3 — Inner–Outer Green Factorization

**Status: Proved.**

In $\mathscr K_d$ put $A=2S^cY^{z_0}$ and define

```math
W_{\mathrm{in}}
=\sum_{j=0}^{u_0-1}3^{u_0-1-j}A^j,
```

```math
W_{\mathrm{out}}
=\sum_{\ell=0}^{d-1}(\mathsf U S)^\ell
\mathsf V^{d-1-\ell},
\qquad
W=W_{\mathrm{in}}W_{\mathrm{out}}.
```

Then

```math
hW_{\mathrm{in}}=\mathsf U S-\mathsf V,
\qquad
(\mathsf U S-\mathsf V)W_{\mathrm{out}}=D,
```

and hence

```math
\boxed{hW=D.}
\tag{RT-R3.1}
```

For $V\in\mathscr K_d$,

```math
\boxed{
hU=V\text{ for some }U\in\mathscr K_d
\iff
WV\in D\mathscr K_d,
}
\tag{RT-R3.2}
```

and in that case $U=WV/D$.

Writing

```math
U=\sum_{\sigma=0}^{d-1}U_\sigma(Y)S^\sigma,
\qquad
W_{\mathrm{in}}V
=\sum_{\sigma=0}^{d-1}Q_\sigma(Y)S^\sigma,
```

the repayment equation is equivalent to the outer sheet circuit

```math
\mathsf U U_{\sigma-1}-\mathsf VU_\sigma=Q_\sigma.
\tag{RT-R3.3}
```

This circuit has determinant $D$ and Smith form
$\operatorname{diag}(1,\ldots,1,D)$.

### Proof

The first equality is the geometric-series identity

```math
(A-3)\sum_{j=0}^{u_0-1}3^{u_0-1-j}A^j
=A^{u_0}-3^{u_0}.
```

Using $Y^{u_0}=2S^k$, $S^d=1$, and (RT-R2.1) reduces the right side to
$\mathsf U S-\mathsf V$.  The second equality is the corresponding geometric
factorization of $(\mathsf U S)^d-\mathsf V^d$.  This proves (RT-R3.1).

If $hU=V$, then $WV=DU$.  Conversely, if $WV=DZ$, multiplication by $h$
gives $DV=DhZ$.  The abelian group $\mathscr K_d$ is torsion-free, so
$V=hZ$.  Coefficient comparison after multiplying by $W_{\mathrm{in}}$ gives
(RT-R3.3), and RT-R1 gives its determinant and Smith form. $\square$

## 5. RT-R4 — Split Two-Boundary Complex And Primewise Completeness

**Status: Proved.**

Define

```math
\partial_dV=((Y-1)V,(S-1)V)
\tag{RT-R4.1}
```

and, for $r\in\mathbb Z$, define the Laurent polynomial

```math
J_r(X)=\frac{X^r-1}{X-1}.
```

Thus $J_r\in\mathbb Z[X,X^{-1}]$, including for negative $r$.  Put

```math
J_Y=1+Y+\cdots+Y^{u_0-1},
\qquad
J_S=J_k(S).
```

Then

```math
\boxed{J_Y(Y-1)-2J_S(S-1)=1.}
\tag{RT-R4.2}
```

Consequently every $V$ is reconstructed from its two boundaries by

```math
V=J_YQ_Y-2J_SQ_S,
\qquad
(Q_Y,Q_S)=\partial_dV,
\tag{RT-R4.3}
```

and the sequence

```math
0\longrightarrow\mathscr K_d
\xrightarrow{\partial_d}
\mathscr K_d^2
\xrightarrow{\delta}
\mathscr K_d
\longrightarrow0,
```

```math
\delta(P,Q)=(S-1)P-(Y-1)Q,
\tag{RT-R4.4}
```

is split exact.  In particular, $(P,Q)$ is a boundary pair exactly when

```math
(S-1)P=(Y-1)Q.
\tag{RT-R4.5}
```

The boundary also commutes with repayment.  For $Q_Y=(Y-1)V$ and
$Q_S=(S-1)V$,

```math
\boxed{
hU=V
\iff
\begin{cases}
hB_Y=Q_Y,\\
hB_S=Q_S
\end{cases}
\text{ for integral }B_Y,B_S,
}
\tag{RT-R4.6}
```

where the forward choice is $B_Y=(Y-1)U$, $B_S=(S-1)U$, and the converse
reconstruction is

```math
U=J_YB_Y-2J_SB_S.
\tag{RT-R4.7}
```

Finally let $p^e\mid D$.  In the scalar quotient of RT-R2,

```math
[Q_Y]=(\gamma-1)[V],
\qquad
[Q_S]=(\sigma-1)[V].
```

If $p\mid D_0$, then $\gamma-1$ is a unit modulo $p^e$; if
$p\nmid D_0$, then $\sigma-1$ is a unit modulo $p^e$.  Therefore

```math
[V]_{p^e}=0
\iff
\begin{cases}
[Q_Y]_{p^e}=0,&p\mid D_0,\\
[Q_S]_{p^e}=0,&p\nmid D_0.
\end{cases}
\tag{RT-R4.8}
```

### Proof

The ring relation $Y^{u_0}=2S^k$ gives

```math
J_Y(Y-1)-2J_S(S-1)
=Y^{u_0}-1-2(S^k-1)=1,
```

which proves (RT-R4.2) and reconstruction.  A unimodular pair generates the
unit ideal, so its two-term Koszul complex is split exact.  Explicitly,
(RT-R4.2) splits $\partial_d$, while
$\delta(-2J_S,-J_Y)=1$ splits $\delta$; substitution verifies that
$\ker\delta=\operatorname{im}\partial_d$.

Commutativity gives the forward direction of (RT-R4.6).  Conversely, the two
repayment equations imply

```math
h((S-1)B_Y-(Y-1)B_S)=0.
```

Multiplication by $h$ is injective because its determinant is nonzero.
Thus the repayments are curl-free, and (RT-R4.7) reconstructs $U$; applying
$h$ and (RT-R4.3) gives $hU=V$.

Evaluation of (RT-R4.2) shows that $\gamma-1$ and $\sigma-1$ generate the
unit ideal modulo every $p^e\mid D$.  Also

```math
\sigma-1=-D_0\mathsf U^{-1}.
```

Hence $\sigma-1$ is a unit exactly when $p\nmid D_0$; when it is not a unit,
the evaluated Bézout identity forces $\gamma-1$ to be a unit.  Multiplying
$[V]$ by the appropriate unit proves (RT-R4.8). $\square$

### Scope note

The pair $\partial_dV$ retains $V$ integrally, but its two components are
signed.  Split exactness therefore preserves the legal source as a whole; it
does not identify the legal positive cone with independent positive cones on
$Q_Y$ and $Q_S$.

## 6. RT-R5 — Carry-Completed Representative Transfer

**Status: Proved from WU-R4 and RT-R2.**

Let $L=(L_t)_{t\bmod u}$ be a legal bridge, let $M=\max_tL_t$, and let
$R_t$ and $X_t$ be respectively the parity-cylinder residue and rational
profile at the $t$th odd phase.  Let $\widehat\kappa_t$ be the WU-R4
gap-compressed carry.  Extend $\Psi_d$ linearly to
$\mathscr K_d\otimes\mathbb Q$ for the rational profile, and define

```math
\mathcal U_R^{(d)}
=\Psi_d(2^{M-L_t}R_t),
\qquad
\mathcal U_X^{(d)}
=\Psi_d(2^{M-L_t}X_t),
```

```math
\mathcal V_L^{(d)}
=\Psi_d(2^{M-L_t}),
\qquad
\mathcal C_L^{(d)}
=\Psi_d(2^{M-L_t}\widehat\kappa_t).
```

Then

```math
\boxed{
h\mathcal U_R^{(d)}
=\mathcal V_L^{(d)}+2^n\mathcal C_L^{(d)},
\qquad
h\mathcal U_X^{(d)}=\mathcal V_L^{(d)}.
}
\tag{RT-R5.1}
```

Applying the split boundary gives

```math
\boxed{
h\partial_d\mathcal U_R^{(d)}
=\partial_d\mathcal V_L^{(d)}
+2^n\partial_d\mathcal C_L^{(d)}.
}
\tag{RT-R5.2}
```

When $d=1$, $S=1$ and the sheet boundary vanishes.  The remaining
$Y$-boundary is the coprime carry-completed canonical-boundary square.  Thus
Green inversion, boundary repayment, carry, Knight evaluation, and sheet
decomposition are functorial operations on (RT-R5.1), not merely equal
cokernel classes.

### Proof

The legal bridge relation

```math
\gamma_t=a_t+L_t-L_{t+1}
```

and WU-R4 give

```math
2^{a_t+1}2^{M-L_{t+1}}R_{t+1}
-3\,2^{M-L_t}R_t
=2^{M-L_t}(1+2^n\widehat\kappa_t).
```

The rational profile obeys the same equation without the carry term.
Apply $\Psi_d$ and RT-R2.4 to obtain (RT-R5.1).  Multiplication by $h$ commutes
with both components of $\partial_d$, proving (RT-R5.2).  For $d=1$, the
definition of $\Psi_d$ is the usual coprime Knight reindexing, so
$\mathcal V_L^{(1)}$ is the positive dense CBR representative and
multiplication by $Y-1$ is its canonical boundary. $\square$

### Scope note

RT-R5 is the broad transverse theorem at the exact formal level.  It does not
transfer sign, support, or locality through scalar evaluation, and it does not
prove that the two signed sheet boundaries separately admit positive
repayments.

## 7. RT-R6 — Augmentation–Cofactor And Periodic Carry Structure

**Status: Proved.**

Let

```math
\Lambda_d=\mathbb Z[S]/(S^d-1),
\qquad
b=\mathsf U S-\mathsf V,
```

let $\epsilon:\Lambda_d\to\mathbb Z$ be evaluation at $S=1$, and put
$I=\ker\epsilon=(S-1)\Lambda_d$.  Then

```math
\boxed{
0\longrightarrow I/bI
\longrightarrow\Lambda_d/b\Lambda_d
\xrightarrow{\epsilon}\mathbb Z/D_0\mathbb Z
\longrightarrow0
}
\tag{RT-R6.1}
```

is exact, with

```math
\Lambda_d/b\Lambda_d\cong\mathbb Z/D\mathbb Z,
\qquad
I/bI\cong\mathbb Z/S_d\mathbb Z.
\tag{RT-R6.2}
```

The sequence splits if and only if

```math
\gcd(D_0,S_d)=\gcd(D_0,d)=1.
\tag{RT-R6.3}
```

For $\delta=(\delta_j)\in\mathbb Z^d$, define

```math
\Theta(\delta)
=\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}\delta_j.
```

The following are equivalent:

```math
S_d\mid\Theta(\delta);
\tag{RT-R6.4a}
```

```math
\mathsf U m_{j+1}-\mathsf V m_j=D_0\delta_j
\quad(j\bmod d)
\text{ has an integral solution};
\tag{RT-R6.4b}
```

```math
m_r=
\frac1{S_d}
\sum_{j=0}^{d-1}
\mathsf U^j\mathsf V^{d-1-j}\delta_{r+j}
\in\mathbb Z
\quad\text{for every }r.
\tag{RT-R6.4c}
```

The solution is unique.  It has unique integral carries $h_r$ satisfying

```math
m_r-\delta_r=\mathsf U h_r,
\qquad
m_{r+1}-\delta_r=\mathsf Vh_r,
\qquad
\sum_rh_r=0.
\tag{RT-R6.5}
```

Equivalently, after choosing an origin and
$q=\Theta(\delta)/S_d$, every cofactor-admissible vector has the unique normal
form

```math
\boxed{
\delta
=q\mathbf1+
\sum_{j=0}^{d-2}g_j
(\mathsf V e_{j+1}-\mathsf Ue_j),
\qquad g_j\in\mathbb Z.
}
\tag{RT-R6.6}
```

If such a $\delta$ is nonconstant, then

```math
\boxed{
\max_j\delta_j-\min_j\delta_j>\mathsf U.
}
\tag{RT-R6.7}
```

For $d=2$ the sharper alternative is

```math
\delta_0=\delta_1
\quad\text{or}\quad
|\delta_1-\delta_0|\ge\mathsf U+\mathsf V.
\tag{RT-R6.8}
```

Finally, fixed reduced classes modulo $D_0$ do not constrain the cofactor
under unrestricted representative lifts: once their augmentation is
compatible, varying a single lift realizes every class modulo $S_d$.

### Proof

If $bf\in I$, then
$0=\epsilon(bf)=D_0\epsilon(f)$, hence $f\in I$.  This identifies the kernel
in (RT-R6.1) without saturation.  The middle quotient is cyclic of order $D$
by the same evaluation argument as RT-R2, while $S-1$ maps to
$-D_0\mathsf U^{-1}$ in $\mathbb Z/D\mathbb Z$ and therefore has order $S_d$.
This proves (RT-R6.1)--(RT-R6.2).

The displayed cyclic exact sequence splits exactly when $D_0$ and $S_d$ are
coprime.  Since

```math
S_d\equiv d\mathsf V^{d-1}\pmod{D_0}
```

and $\gcd(\mathsf V,D_0)=1$, (RT-R6.3) follows.

RT-R1 applied to the outer circuit shows that (RT-R6.4b) is solvable exactly
when $D\mid D_0\Theta(\delta)$, which is (RT-R6.4a).  Direct substitution of
(RT-R6.4c) proves the recurrence, and nonzero determinant proves uniqueness.
Reducing that recurrence modulo $\mathsf U$ and $\mathsf V$, then using
$\gcd(\mathsf U,\mathsf V)=1$, gives the carries in (RT-R6.5).

For the normal form, the polynomial
$\sum_j(\delta_j-q)X^j$ vanishes at
$X=\mathsf U/\mathsf V$.  Gauss's lemma implies divisibility in
$\mathbb Z[X]$ by the primitive polynomial $\mathsf V X-\mathsf U$; reading
coefficients gives (RT-R6.6), uniquely.

Every $m_r$ in (RT-R6.4c) is a positive weighted average of all $\delta_j$.
If $\delta$ is nonconstant, it lies strictly between the minimum and maximum.
Some $h_r$ is nonzero, since otherwise (RT-R6.5) makes $\delta$ constant.
Thus

```math
\mathsf U
\le|m_r-\delta_r|
<\max\delta-\min\delta,
```

proving (RT-R6.7).  For $d=2$, direct reduction of (RT-R6.4a) gives
$\delta_0\equiv\delta_1\pmod{\mathsf U+\mathsf V}$, proving (RT-R6.8).

For the final assertion, write a representative vector as
$r+D_0\ell$.  Its secondary class changes by $\Theta(\ell)$ modulo $S_d$.
Varying only $\ell_0$ changes it by the unit $\mathsf V^{d-1}$, so every
cofactor class occurs. $\square$

### Scope note

RT-R6 classifies unrestricted algebraic cancellation.  It proves that the
remaining noncoprime question is a restriction on the legal decorated block
language, not that legal heterogeneous cancellation is impossible.

## 8. RT-R7 — Finite Pin–Lift Descent

**Status: Proved for bounded nonnegative cyclic circuits.**

Consider

```math
A_iv_i-B_iv_{i+1}=q_i,
\qquad i\pmod m,
\tag{RT-R7.1}
```

where $A_i\ge2$ is a power of $2$, $B_i\ge3$ is a power of $3$, and
$0\le v_i\le Y_i$.  Let $\mu_i$ be the least nonnegative simultaneous CRT
solution of

```math
v_i\equiv A_i^{-1}q_i\pmod{B_i},
\qquad
v_i\equiv-B_{i-1}^{-1}q_{i-1}\pmod{A_{i-1}},
```

and put $N_i=A_{i-1}B_i$.  Every nonnegative integral solution has the unique
form

```math
v_i=\mu_i+N_iv_i',
\qquad v_i'\in\mathbb Z_{\ge0},
\tag{RT-R7.2}
```

where

```math
A_{i-1}v_i'-B_{i+1}v_{i+1}'
=
\frac{q_i-A_i\mu_i+B_i\mu_{i+1}}{A_iB_i}.
\tag{RT-R7.3}
```

The right side is integral, the new circuit has the same products of dyadic
and ternary coefficients and hence the same determinant, and

```math
0\le v_i'
\le
\left\lfloor\frac{Y_i-\mu_i}{N_i}\right\rfloor.
\tag{RT-R7.4}
```

Iterating this construction decides bounded nonnegative solvability after at
most

```math
R=\left\lceil\log_6(1+\max_iY_i)\right\rceil
\tag{RT-R7.5}
```

levels.  If an exact budget

```math
G^{(0)}+\sum_iW_i^{(0)}v_i^{(0)}=0,
\qquad W_i^{(0)}>0,
```

is also imposed, and

```math
v_i^{(r)}=\mu_i^{(r)}+N_i^{(r)}v_i^{(r+1)},
```

then with

```math
G^{(r+1)}=G^{(r)}+\sum_iW_i^{(r)}\mu_i^{(r)},
\qquad
W_i^{(r+1)}=W_i^{(r)}N_i^{(r)},
```

every accepted solution obeys

```math
G^{(0)}\le G^{(1)}\le\cdots\le G^{(R)}=0.
\tag{RT-R7.6}
```

### Proof

The two adjacent equations give the displayed coprime congruences, hence
(RT-R7.2).  Substitution into (RT-R7.1) and division by $A_iB_i$ gives
(RT-R7.3); the two CRT congruences prove divisibility by both coprime factors.
The new dyadic coefficients are a cyclic reindexing of the old $A_i$, and the
new ternary coefficients are a cyclic reindexing of the old $B_i$, so their
products and determinant are unchanged.  The bound (RT-R7.4) is immediate.

Every $N_i\ge6$, so the maximum coordinate cap drops by at least a factor of
$6$ per level.  At the depth (RT-R7.5) all caps are zero, where the residual
source decides solvability.  Substitution in the budget gives the displayed
recurrences; positivity of the weights and digits proves monotonicity, and an
accepted terminal zero vector gives $G^{(R)}=0$. $\square$

### RT-R7.7 — Positive CRT Normalization And Affine Digit Conjugacy

**Status: Proved for the bounded nonnegative circuits of RT-R7; the positive
normal form applies to strictly positive integral solutions.**

Let $\bar\mu_i$ be RT-R7's least nonnegative CRT representative and put

```math
\epsilon_i=\mathbf1_{\{\bar\mu_i=0\}},
\qquad
\mu_i^+=\bar\mu_i+\epsilon_iN_i.
```

Then $\mu_i^+$ is the least positive representative of the same CRT class,
and every strictly positive integral solution has the unique form

```math
\boxed{
v_i=\mu_i^++N_it_i,
\qquad
t_i\in\mathbb Z_{\ge0}.}
\tag{RT-R7.7a}
```

If $v_i'=t_i+\epsilon_i$, the least-nonnegative and least-positive digit
systems represent the same solution. Define their defect sources by

```math
\begin{aligned}
d_i^0
&=\frac{q_i-A_i\bar\mu_i+B_i\bar\mu_{i+1}}{A_iB_i},\\
d_i^+
&=\frac{q_i-A_i\mu_i^++B_i\mu_{i+1}^+}{A_iB_i}.
\end{aligned}
```

They satisfy the exact affine relation

```math
\boxed{
d_i^+=d_i^0-A_{i-1}\epsilon_i+B_{i+1}\epsilon_{i+1},}
\tag{RT-R7.7b}
```

and the two correction circuits are conjugate:

```math
\boxed{
A_{i-1}t_i-B_{i+1}t_{i+1}=d_i^+
\iff
A_{i-1}v_i'-B_{i+1}v_{i+1}'=d_i^0.}
\tag{RT-R7.7c}
```

For any exact budget with positive coordinate weights $\Phi_i$, put

```math
W_i=\Phi_iN_i>0
```

for the induced digit weights, and let

```math
G^0=G_{\mathrm{raw}}+\sum_i\Phi_i\bar\mu_i,
\qquad
G^+=G_{\mathrm{raw}}+\sum_i\Phi_i\mu_i^+,
```

where the same raw constant is used in both normalizations. Then

```math
\boxed{
G^+=G^0+\sum_iW_i\epsilon_i,
\qquad
0=G^0+\sum_iW_iv_i'
=G^++\sum_iW_it_i.}
\tag{RT-R7.7d}
```

Finally,

```math
\boxed{
d_i^+=0\ \forall i
\iff
(\mu_i^+)_i\text{ is the exact strictly positive integral solution}.}
\tag{RT-R7.7e}
```

In this case the homogeneous positive-normalization correction system has
only $t=0$.

#### Proof

If $\bar\mu_i>0$, positivity permits exactly the RT-R7 digits $v_i'\ge0$.
If $\bar\mu_i=0$, every strictly positive representative is
$N_i(1+t_i)$, so $\mu_i^+=N_i$ and $v_i'=1+t_i$. This proves
(RT-R7.7a). Substitution of
$\mu_i^+=\bar\mu_i+\epsilon_iA_{i-1}B_i$ into the defect numerator gives
(RT-R7.7b), and substitution of $v_i'=t_i+\epsilon_i$ gives
(RT-R7.7c). Since
$\Phi_i(\mu_i^+-\bar\mu_i)=\Phi_iN_i\epsilon_i=W_i\epsilon_i$,
the same substitution in the budget proves (RT-R7.7d).

The definition of $d_i^+$ says exactly that $(\mu_i^+)_i$ solves every edge
when all defects vanish. Conversely, if $(\mu_i^+)_i$ is exact, its
defect is zero. Cycling once around a homogeneous correction gives
$\prod_iA_i\,t_j=\prod_iB_i\,t_j$; since the products differ, every
$t_j=0$. $\square$

### RT-R7.8 — Signed Defect Blocks And Positive-Cost Exclusion

**Status: Proved for every strictly positive integral RT-R7 solution in the
positive normalization of RT-R7.7, with an exact budget whose weights are
positive.**

Retain

```math
A_{i-1}t_i-B_{i+1}t_{i+1}=d_i^+,
\qquad
G^++\sum_iW_it_i=0,
\qquad
W_i>0.
```

Every nonzero defect forces the signed demand

```math
\boxed{
\begin{aligned}
d_i^+>0
&\Longrightarrow
t_i\ge\left\lceil\frac{d_i^+}{A_{i-1}}\right\rceil,\\
d_i^+<0
&\Longrightarrow
t_{i+1}\ge\left\lceil\frac{-d_i^+}{B_{i+1}}\right\rceil.
\end{aligned}}
\tag{RT-R7.8a}
```

Assume the defect vector is nonzero. For a proper maximal zero-defect block
$\mathcal I=(v_0,\ldots,v_\ell)$, define

```math
\tau_{v_j}
=
\left(\prod_{h=0}^{j-1}A_{v_h-1}\right)
\left(\prod_{h=j}^{\ell-1}B_{v_h+1}\right).
```

Either every correction on $\mathcal I$ is zero, or a unique integer
$s_{\mathcal I}\ge1$ satisfies

```math
\boxed{t_v=s_{\mathcal I}\tau_v\qquad(v\in\mathcal I).}
\tag{RT-R7.8b}
```

Let $\lambda_{\mathcal I}$ be the maximum of zero and all applicable boundary
demands

```math
\left\lceil
\frac{d_i^+}{A_{i-1}\tau_i}
\right\rceil
\quad(d_i^+>0,\ i\in\mathcal I),
\qquad
\left\lceil
\frac{-d_i^+}{B_{i+1}\tau_{i+1}}
\right\rceil
\quad(d_i^+<0,\ i+1\in\mathcal I),
```

and put

```math
\mathcal W_{\mathcal I}=\sum_{v\in\mathcal I}W_v\tau_v,
\qquad
\mathcal L_1=\sum_{\mathcal I}\lambda_{\mathcal I}\mathcal W_{\mathcal I}.
```

Then

```math
\boxed{
\sum_iW_it_i\ge\mathcal L_1,
\qquad
G^++\mathcal L_1>0
\Longrightarrow
\text{no strictly positive integral solution}.}
\tag{RT-R7.8c}
```

More generally, if $W_i\ge W_{\min}>0$ for every $i$, then

```math
\boxed{
G^+=0
\quad\text{or}\quad
G^+\le-W_{\min}.}
\tag{RT-R7.8d}
```

#### Proof

Rearranging the correction equation and discarding its remaining
nonnegative term proves (RT-R7.8a). On a zero-defect edge,
$A_{i-1}t_i=B_{i+1}t_{i+1}$. The coefficients are coprime powers of two and
three, so propagation through a proper block gives the displayed primitive
profile; its entries have gcd one, proving (RT-R7.8b). The signed boundary
demands force $s_{\mathcal I}\ge\lambda_{\mathcal I}$. Summing their positive
costs and using the exact budget proves (RT-R7.8c). Finally, either every
$t_i=0$, which forces $G^+=0$, or some positive digit contributes at least
$W_{\min}$, proving (RT-R7.8d). $\square$

### RT-R7.9 — Two-Sided Window Pins And Cap-Based Uniqueness

**Status: Proved for every RT-R7 circuit; the uniqueness conclusion assumes
the displayed nonnegative coordinate cap.**

Eliminating the $r\ge1$ edges beginning at $i$ gives

```math
\boxed{
\begin{aligned}
\left(\prod_{j=0}^{r-1}A_{i+j}\right)v_i
-\left(\prod_{j=0}^{r-1}B_{i+j}\right)v_{i+r}
&=R_i^{(r)},\\
R_i^{(r)}
&=\sum_{j=0}^{r-1}q_{i+j}
\left(\prod_{\ell=0}^{j-1}B_{i+\ell}\right)
\left(\prod_{\ell=j+1}^{r-1}A_{i+\ell}\right).
\end{aligned}}
\tag{RT-R7.9a}
```

A forward radius $r$ and backward radius $s$ pin $v_i$ to one CRT class
modulo

```math
\boxed{
N_i^{(s,r)}
=
\left(\prod_{j=1}^{s}A_{i-j}\right)
\left(\prod_{j=0}^{r-1}B_{i+j}\right).}
\tag{RT-R7.9b}
```

Refining either radius gives a subclass of the preceding CRT class, so both
the least nonnegative and least positive representatives cannot decrease.
If $0\le v_i\le Y_i$ and

```math
\boxed{
6^r>Y_i,
}
\tag{RT-R7.9c}
```

then the symmetric radius-$r$ two-sided window uniquely determines $v_i$.

#### Proof

Successive substitution proves (RT-R7.9a). Reduction modulo the coprime
endpoint products gives the forward and backward congruences, whose CRT
modulus is (RT-R7.9b). A refined class is contained in the preceding class,
which proves monotonicity of either chosen nonnegative or positive
representative. Since every $A_i\ge2$ and every $B_i\ge3$, a symmetric
radius-$r$ modulus is at least $6^r$. If it exceeds the coordinate cap, its
class contains at most one allowed value. $\square$

### Scope note

RT-R7.7--RT-R7.9 make the positive CBR pin normal form, signed block costs,
and two-sided window refinement direct specializations of the transfer
circuit. The CBR quantitative bounds still require their source-specific
span weights, positive repayment identity, and amplitude cap. The family is
an algorithmic equivalence and a collection of sufficient positive-cost
exclusions, not a no-acceptance theorem. In particular, it does not prove a
uniform radius-two bound or pin-perfect rigidity. It applies to a
sheet-boundary repayment only after that repayment has separately been placed
in a bounded nonnegative circuit; RT-R4 alone does not supply such positivity.

## 9. RT-R8 — Sheet Boundary Is The CRF Block-Defect Derivative

**Status: Proved in the CRF-R48 concatenated reduced-block domain.**

Retain the notation of Section 1.  Let
$K^{(0)},\ldots,K^{(d-1)}$ be endpoint-zero legal bridges on the reduced row
$(n_0,u_0)$, concatenate them as in CRF-R48, and put

```math
M=\max_{j,s}K_s^{(j)},
\qquad
v_{j,s}=2^{M-K_s^{(j)}}.
```

Let

```math
\mathcal V=\Psi_d((v_{j,s})_{j,s}),
\qquad
Q_S=(S-1)\mathcal V,
```

and write

```math
q_{j,s}=(\Psi_d^{-1}Q_S)_{ju_0+s}.
```

Then

```math
\boxed{q_{j,s}=v_{j+1,s}-v_{j,s}}
\tag{RT-R8.1}
```

with block indices modulo $d$.  For the reduced mechanical weights

```math
\omega_s^{(0)}
=2^{s+\lfloor sz_0/u_0\rfloor}3^{u_0-1-s}
```

and CRF-R48 losses

```math
\Delta_j
=\Delta_0(K^{(j)})
=\sum_{s=0}^{u_0-1}
\omega_s^{(0)}(1-2^{-K_s^{(j)}}),
```

one has

```math
\boxed{
\sum_{s=0}^{u_0-1}\omega_s^{(0)}q_{j,s}
=-2^M(\Delta_{j+1}-\Delta_j).
}
\tag{RT-R8.2}
```

Thus the weighted sheet boundary is exactly the cyclic derivative of the
CRF-R48 block-loss vector.  It retains the CRF defect polynomial modulo its
constant background, precisely matching the augmentation-zero information in
RT-R6.

### Proof

For $t=ju_0+s$, the RT-R2 temporal monomial satisfies

```math
e_{(j+1)u_0+s}=S^{-1}e_{ju_0+s}.
```

Therefore multiplication by $S$ moves the coefficient from block $j+1$ into
the temporal coordinate of block $j$.  Subtracting the original coefficient
proves (RT-R8.1).

Let $C_0=\sum_s\omega_s^{(0)}$.  Since

```math
\Delta_j
=C_0-2^{-M}\sum_s\omega_s^{(0)}v_{j,s},
```

subtracting the equations for $j+1$ and $j$, then applying (RT-R8.1), proves
(RT-R8.2). $\square$

### Exact finite verification

The normalization was independently checked with zero failures on 7,259
records constructed from the exhaustive height-two reduced legal languages on
$(5,3)$, $(8,5)$, and $(13,8)$.  The panel includes 6,614 exhaustive ordered
$d=2$ pairs, eight exhaustive $(5,3)$ triples, and 637 targeted single-block
replacements on the closest wild row $(104,65)=13(8,5)$.  See
[`rt_sheet_crf_normalization_20260722_summary.md`](../../../../../../working_data/resonant_transfer/rt_sheet_crf_normalization_20260722_summary.md).
The proof above, not the finite panel, establishes the unrestricted displayed
identity.

## 10. RT-R9 — Integral Sheet Potential, Work, And Short Decoder

**Status: Proved for every integral block-defect vector satisfying the RT-R6
cofactor criterion; the boundary identities additionally use the RT-R8
concatenated legal-block domain.**

Retain the notation of Sections 1, 7, and 9.  On cyclic sheet vectors define

```math
(\mathcal T_d\mathbf r)_j
=\mathsf U r_{j+1}-\mathsf V r_j,
\qquad
(\nabla\mathbf r)_j=r_{j+1}-r_j.
\tag{RT-R9.1}
```

### RT-R9.1 — Affine Sheet-Potential Normal Form

For $\boldsymbol\delta\in\mathbb Z^d$,

```math
\boxed{
S_d\mid\Theta(\boldsymbol\delta)
\iff
\boldsymbol\delta=q\mathbf1+\mathcal T_d\mathbf r
\quad
(q\in\mathbb Z,\ \mathbf r\in\mathbb Z^d).
}
\tag{RT-R9.2}
```

The only ambiguity is

```math
\mathbf r\longmapsto\mathbf r+k\mathbf1,
\qquad
q\longmapsto q-D_0k.
\tag{RT-R9.3}
```

Thus $r_0=0$ or $\min_jr_j=0$ fixes a unique sheet potential.

**Proof.**  RT-R6.4 gives the unique integral vector $\mathbf m$ satisfying

```math
\mathsf U m_{j+1}-\mathsf V m_j=D_0\delta_j.
```

Since $\gcd(\mathsf U,D_0)=1$, there are unique integers
$c_j^{\mathrm{sh}}$ with

```math
\delta_j-m_j=\mathsf Uc_j^{\mathrm{sh}},
\qquad
m_{j+1}-m_j=D_0c_j^{\mathrm{sh}}.
```

Their cyclic sum is zero.  Integrate
$c_j^{\mathrm{sh}}=r_{j+1}-r_j$ and write
$m_j=q+D_0r_j$ to obtain (RT-R9.2).  Conversely, direct substitution gives
RT-R6.4.  If two pairs represent the same vector, their difference solves
$\mathcal T_d\mathbf x=a\mathbf1$; invertibility over $\mathbb Q$ forces
$\mathbf x$ to be constant and $a=-D_0x_0$, proving (RT-R9.3). $\square$

### RT-R9.2 — Quantized Sheet Work And Oscillation

For every representation (RT-R9.2),

```math
\boxed{
\left\langle\boldsymbol\delta,\nabla\mathbf r\right\rangle
=\frac{\mathsf U+\mathsf V}{2}
\left\|\nabla\mathbf r\right\|_2^2.
}
\tag{RT-R9.4}
```

Consequently, if $\mathbf r$ is nonconstant, then

```math
\boxed{
\operatorname{osc}(\boldsymbol\delta)
:=\max_j\delta_j-\min_j\delta_j
\ge\mathsf U+\mathsf V.
}
\tag{RT-R9.5}
```

Equality holds exactly when, after an integral gauge shift,
$\mathbf r=\mathbf1_A$ for a nonempty proper cyclic sheet set $A$.  The
nonconstant part $\mathcal T_d\mathbf1_A$ has values

```math
\mathsf U\ \text{at entrances into }A,
\quad
D_0\ \text{inside }A,
\quad
-\mathsf V\ \text{at exits from }A,
\quad
0\ \text{outside }A.
\tag{RT-R9.6}
```

**Proof.**  The constant term pairs to zero with a cyclic gradient.  Expanding
the remaining product and shifting indices gives

```math
\sum_j(\mathsf U r_{j+1}-\mathsf V r_j)(r_{j+1}-r_j)
=\frac{\mathsf U+\mathsf V}{2}
\sum_j(r_{j+1}-r_j)^2.
```

For an integral zero-sum vector $\mathbf c=\nabla\mathbf r$,

```math
\langle\boldsymbol\delta,\mathbf c\rangle
\le\frac{\operatorname{osc}(\boldsymbol\delta)}2\|\mathbf c\|_1,
\qquad
\|\mathbf c\|_1\le\|\mathbf c\|_2^2.
```

Canceling the nonzero squared norm proves (RT-R9.5).  Equality forces every
nonzero $c_j^{\mathrm{sh}}$ to be $\pm1$, every positive step to occur at the
maximum defect, and every negative step at the minimum defect.  Because
$D_0>0$, the affine formula forces all upward steps to start at one potential
level $L$ and all downward steps at one level $L'$.  Equality of the
oscillation with $\mathsf U+\mathsf V$ gives
$D_0(L-L')+2\mathsf U=\mathsf U+\mathsf V$, hence $L'=L+1$.
Cyclic connectivity leaves only these two levels.  Gauge normalization
therefore gives $\mathbf r=\mathbf1_A$; substitution proves (RT-R9.6).
$\square$

### RT-R9.3 — Boundary Work And Binary-Cut Localization

In the RT-R8 domain put

```math
B_j=\sum_s\omega_s^{(0)}q_{j,s}
=-2^M(\delta_{j+1}-\delta_j).
```

Then

```math
\boxed{
\mathbf B=-2^M\mathcal T_d\nabla\mathbf r,
\qquad
\langle S\mathbf r,\mathbf B\rangle
=2^{M-1}(\mathsf U+\mathsf V)
\|\nabla\mathbf r\|_2^2.
}
\tag{RT-R9.7}
```

If $\mathbf r$ is nonconstant, there is a nonempty proper superlevel set
$A$ satisfying

```math
\boxed{
\langle\boldsymbol\delta,\nabla\mathbf1_A\rangle
\ge\frac{\mathsf U+\mathsf V}{2}|\partial A|.
}
\tag{RT-R9.8}
```

Hence some cyclic component $[a,b)$ of $A$ obeys the oriented chord bound

```math
\boxed{\delta_{a-1}-\delta_{b-1}\ge\mathsf U+\mathsf V.}
\tag{RT-R9.9}
```

**Proof.**  Cyclic difference commutes with $\mathcal T_d$, and summation by
parts converts $\langle S\mathbf r,\mathbf B\rangle$ into
$2^M\langle\boldsymbol\delta,\nabla\mathbf r\rangle$; apply (RT-R9.4).
After fixing $\min r_j=0$, write
$\mathbf r=\sum_{h\ge1}\mathbf1_{\{r\ge h\}}$.  Discrete coarea gives
$\sum_h|\partial\{r\ge h\}|=\|\nabla\mathbf r\|_1
\le\|\nabla\mathbf r\|_2^2$.  Combining this with (RT-R9.4) proves that at
least one level satisfies (RT-R9.8).  Its pairing is the sum of its oriented
entry-minus-exit defect chords, so one of its $|\partial A|/2$ components
satisfies (RT-R9.9). $\square$

### RT-R9.4 — Bounded Carry And Exact Short Decoder

Assume the legal reduced blocks have height at most $H$, and put

```math
\mathcal M_0=\sum_{s=0}^{u_0-1}\omega_s^{(0)},
\qquad
B_H=(1-2^{-H})\mathcal M_0,
\qquad
C_H^{\mathrm{sh}}=\left\lfloor\frac{B_H}{\mathsf U}\right\rfloor.
\tag{RT-R9.10}
```

Every cofactor-admissible legal loss vector has sheet carries satisfying

```math
\boxed{|c_j^{\mathrm{sh}}|\le C_H^{\mathrm{sh}}<u_0/3.}
\tag{RT-R9.11}
```

Define the normalized reduced code

```math
\chi_{\mathrm{sh}}(K)
=\left[\mathsf U^{-1}\Delta_0(K)\right]_{D_0}.
\tag{RT-R9.12}
```

If $4C_H^{\mathrm{sh}}<D_0$, set

```math
h_j=\operatorname{cent}_{D_0}
\left(\chi_{\mathrm{sh}}(K^{(j)})
-\chi_{\mathrm{sh}}(K^{(0)})\right).
```

Then cofactor closure is equivalent to all of the following exact checks:

```math
d\mid\sum_jh_j,
\qquad
c_0^{\mathrm{sh}}=-\frac1d\sum_jh_j,
\qquad
c_j^{\mathrm{sh}}=c_0^{\mathrm{sh}}+h_j,
\qquad
|c_j^{\mathrm{sh}}|\le C_H^{\mathrm{sh}},
\tag{RT-R9.13}
```

```math
r_0=0,
\qquad
r_{j+1}=r_j+c_j^{\mathrm{sh}},
\qquad
r_d=0,
\tag{RT-R9.14}
```

and constancy in $j$ of

```math
\boxed{
q_j=\Delta_0(K^{(j)})
-(\mathsf U r_{j+1}-\mathsf V r_j).
}
\tag{RT-R9.15}
```

Finally, for the cylinder pair $(R(K),H(K))$ and
$\tau(K)=H(K)-R(K)$,

```math
\boxed{
\chi_{\mathrm{sh}}(K)-\chi_{\mathrm{sh}}(K')
\equiv\tau(K')-\tau(K)\pmod{D_0}.
}
\tag{RT-R9.16}
```

**Proof.**  RT-R6.4c expresses every $m_j$ as a positive weighted average of
the $\delta_j\in[0,B_H]$.  Since
$\delta_j-m_j=\mathsf Uc_j^{\mathrm{sh}}$, the first bound follows.  Also

```math
\frac{\omega_s^{(0)}}{\mathsf U}
\le\frac13
\left(\frac{\mathsf U}{\mathsf V}\right)^{s/u_0-1}
<\frac13,
```

which proves the strict row bound.  Reducing
$\delta_j=q+D_0r_j+\mathsf Uc_j^{\mathrm{sh}}$ modulo $D_0$ gives
$\chi_{\mathrm{sh}}(K^{(j)})=a+c_j^{\mathrm{sh}}$.  Under
$4C_H^{\mathrm{sh}}<D_0$, centered differences recover
$h_j=c_j^{\mathrm{sh}}-c_0^{\mathrm{sh}}$ uniquely.  Zero sum determines
(RT-R9.13), integration gives (RT-R9.14), and (RT-R9.2) is then exactly the
constant-intercept test (RT-R9.15).  Lastly,
$\rho(K)=\mathsf U H(K)-\mathsf V R(K)$ and
$\Delta_0(K)=\mathcal M_0-\rho(K)$; reduce modulo $D_0$ to obtain
(RT-R9.16). $\square$

## 11. RT-R10 — Interval-Transfer Hull And Positive-Cost Exclusion

**Status: Proved for every nonnegative cyclic transfer circuit with an exact
positive-weight budget.**

Consider

```math
A_it_i-B_it_{i+1}=d_i,
\qquad
t_i\in\mathbb Z_{\ge0},
\qquad
i\pmod m,
\tag{RT-R10.1}
```

with positive integers $A_i,B_i$.  For a directed interval $I=[r,s)$ put

```math
A_I=\prod_{i=r}^{s-1}A_i,
\qquad
B_I=\prod_{i=r}^{s-1}B_i,
```

```math
\Theta_I(\mathbf d)
=\sum_{j=r}^{s-1}d_j
\left(\prod_{h=r}^{j-1}B_h\right)
\left(\prod_{h=j+1}^{s-1}A_h\right).
\tag{RT-R10.2}
```

Then exact elimination gives

```math
\boxed{A_It_r-B_It_s=\Theta_I(\mathbf d).}
\tag{RT-R10.3}
```

Consequently

```math
\Theta_I>0
\Longrightarrow
t_r\ge\left\lceil\frac{\Theta_I}{A_I}\right\rceil,
\qquad
\Theta_I<0
\Longrightarrow
t_s\ge\left\lceil\frac{-\Theta_I}{B_I}\right\rceil.
\tag{RT-R10.4}
```

Let $\ell_i^{(R)}$ be the maximum of zero and all bounds in (RT-R10.4)
forced at endpoint $i$ by intervals of length at most $R$.  If the circuit
also has an exact budget

```math
\mathfrak G_0+\sum_iW_it_i=0,
\qquad
W_i>0,
```

then

```math
\boxed{
\mathfrak G_0+\mathfrak L_R^{\mathrm{int}}>0,
\qquad
\mathfrak L_R^{\mathrm{int}}
:=\sum_iW_i\ell_i^{(R)},
\quad\Longrightarrow\quad
\text{no nonnegative integral solution}.
}
\tag{RT-R10.5}
```

For $R=1$, (RT-R10.4) is the signed one-edge demand of RT-R7.8 and
CBR-R17.1.  For $R=2$ its exact numerator is

```math
\Theta_{[i,i+2)}=A_{i+1}d_i+B_id_{i+1},
\tag{RT-R10.6}
```

the radius-two Schur numerator used in RT-C1.

**Proof.**  Multiply successive equations to eliminate every interior
coordinate; induction gives (RT-R10.2)--(RT-R10.3).  Nonnegativity gives
(RT-R10.4).  Every solution therefore satisfies
$t_i\ge\ell_i^{(R)}$ simultaneously.  Multiply by the positive weights, sum,
and compare with the exact budget to prove (RT-R10.5). $\square$

## 12. RT-R11 — First Exact Height-Two Legal-Loss Wall Crossing

**Status: Computer-assisted proved on every reduced closest positive row with
$2\le u_0\le306$, with exhaustive short-code classification at $(23,14)$.**

For a reduced row $(n_0,u_0)$ let

```math
\Delta_{\max}^{(2)}(n_0,u_0)
=
\max_{\substack{
K_0=K_{u_0}=0\\
0\le K_s\le2\\
K_{s+1}\le K_s+\epsilon_s
}}
\sum_{s=0}^{u_0-1}
\omega_s^{(0)}\left(1-\frac1{2^{K_s}}\right).
\tag{RT-R11.1}
```

The exact maximum is computed by retaining, after each phase, the maximum
partial loss for each terminal height in $\{0,1,2\}$.  Direct recurrence
verification and exhaustive small-language regression give

```math
\Delta_{\max}^{(2)}(21,13)=3{,}492{,}780
<2^{21}+3^{13}=3{,}691{,}475,
\tag{RT-R11.2}
```

whereas

```math
\boxed{
\Delta_{\max}^{(2)}(23,14)=13{,}682{,}436
>2^{23}+3^{14}=13{,}171{,}577.
}
\tag{RT-R11.3}
```

Thus $(23,14)$ is the first exact wall crossing in the declared reduced
closest-row domain.

The complete $(23,14)$ height-two language contains 11,169 bridges, with
11,169 distinct losses and 11,169 distinct translated codes
$\chi_{\mathrm{sh}}$.  Here $C_2^{\mathrm{sh}}=1$.  Exactly 12 unordered
pairs satisfy the RT-R9 short-code range and reach its carry/intercept test.
Every one satisfies

```math
\chi_{\mathrm{sh}}(K')-\chi_{\mathrm{sh}}(K)=2,
\qquad
\Delta_0(K')-\Delta_0(K)=2{,}354{,}660,
\qquad
\tau(K')-\tau(K)=-2,
\tag{RT-R11.4}
```

with decoded carry $(-1,1)$ and intercept oscillation

```math
\boxed{
(2^{23}+3^{14})-2{,}354{,}660
=10{,}816{,}917>0.
}
\tag{RT-R11.5}
```

Hence none of the 12 pairs has constant intercept.  The certificate proves
only the stated finite height-two result; it does not prove uniform
translated-code rigidity.

**Verification.**  The recurrence tests every legal transition among the
three height states and therefore computes (RT-R11.1) exactly.  At $(23,14)$,
the raw language is independently enumerated by the defining gap inequalities.
Hashing by $\chi_{\mathrm{sh}}$ exhausts all code differences of absolute
value at most $2C_2^{\mathrm{sh}}$ without a quadratic scan, and each retained
pair is checked by RT-R9.13--RT-R9.15.  The raw certificate and reproducibility
command are recorded in
[`rt_legal_loss_wall_20260722_summary.md`](../../../../../../working_data/resonant_transfer/rt_legal_loss_wall_20260722_summary.md).

## 13. RT-R12 — Lifted Cylinder Seam Factorization

**Status: Proved for legal reduced-block tuples; the full-modulus statement
uses the ordinary positive fixed-point interpretation of the concatenated
word.**

Let $K^{(j)}$ have least cylinder pair $(R_j,H_j)$, so

```math
0\le R_j<\mathsf U,
\qquad
0\le H_j<\mathsf V,
\qquad
\rho_j=\mathsf U H_j-\mathsf V R_j,
\qquad
\delta_j=\mathcal M_0-\rho_j.
\tag{RT-R12.1}
```

Every integral lift of this cylinder pair is uniquely

```math
\widehat R_j=R_j+\mathsf U k_j,
\qquad
\widehat H_j=H_j+\mathsf V k_j,
\qquad
k_j\in\mathbb Z.
\tag{RT-R12.2}
```

Then the RT-R6 cofactor class vanishes if and only if there are integral lifts
and an integer $a$ satisfying the constant-seam equations

```math
\boxed{
\widehat H_j-\widehat R_{j+1}=a
\qquad(j\bmod d).
}
\tag{RT-R12.3}
```

Equivalently,

```math
H_j+\mathsf V k_j
=R_{j+1}+\mathsf U k_{j+1}+a.
\tag{RT-R12.4}
```

A common lift-gauge change $k_j\mapsto k_j+t$ sends
$a\mapsto a-D_0t$.  Hence the seam class $[a]_{D_0}$ is invariant.  The full
integer obstruction vanishes exactly when the cofactor class vanishes and

```math
\boxed{a\equiv0\pmod{D_0}.}
\tag{RT-R12.5}
```

In that case a common gauge makes $a=0$, giving exact cyclic gluing:

```math
\boxed{
H_j+\mathsf V k_j
=R_{j+1}+\mathsf U k_{j+1}.
}
\tag{RT-R12.6}
```

### Proof

By RT-R9.2, cofactor closure is equivalent to

```math
\delta_j=q+\mathsf U r_{j+1}-\mathsf V r_j.
```

Choose $a,b\in\mathbb Z$ with

```math
\mathcal M_0-q=\mathsf U a+D_0b,
```

which is possible because $\gcd(\mathsf U,D_0)=1$, and set

```math
\widehat R_j=b-r_j,
\qquad
\widehat H_j=b-r_{j+1}+a.
```

Then

```math
\mathsf U\widehat H_j-\mathsf V\widehat R_j
=\mathcal M_0-q-\mathsf U r_{j+1}+\mathsf V r_j
=\rho_j,
```

so (RT-R12.2) holds for unique $k_j$, and
(RT-R12.3) is immediate.  Conversely, (RT-R12.3) gives

```math
\delta_j
=\mathcal M_0-\mathsf U a
+\mathsf U(-\widehat R_{j+1})
-\mathsf V(-\widehat R_j),
```

which is the RT-R9.2 normal form.

The rational boundary orbit associated with a constant seam is

```math
x_j=\widehat R_j+s,
\qquad
s=\frac{\mathsf U a}{D_0}.
```

Indeed, the block map sends $x_j$ to $x_{j+1}$ precisely when
$a+(\mathsf V/\mathsf U)s=s$.  It is an integral orbit in the prescribed
binary cylinders exactly when $s\in\mathsf U\mathbb Z$, equivalently
$D_0\mid a$.  This proves (RT-R12.5)--(RT-R12.6). $\square$

### Scope note

The theorem is integral and remains valid when $D_0$ and $S_d$ share primes;
it uses no semisimple CRT splitting.  The raw least-cylinder quantities
$H_j-R_j$ determine the seam only modulo $D_0$ until a lift gauge is chosen.

## 14. RT-R13 — Legal Carry Quantization And Four-Quantum Closure

**Status: Proved for maximum-walk legal reduced blocks.  The basin corollary
is conditional on the imported verification below $2^{71}$.**

### RT-R13.1 — Universal legal carry quantization

Let $a_t^{(0)}$ be the reduced mechanical increment word.  Since
$z_0<u_0$,

```math
a_0^{(0)}=0,
\qquad
K_0=0,
\qquad
K_1\le K_0+a_0^{(0)}=0.
```

Thus $K_1=0$, the first reconstructed odd gap is zero, and every rooted legal
block begins with parity bits `11`.  Its cylinder start therefore satisfies

```math
\boxed{R(K)\equiv3\pmod4.}
\tag{RT-R13.1}
```

In a constant-seam tuple put

```math
c_j=r_{j+1}-r_j
=\widehat R_j-\widehat R_{j+1}.
\tag{RT-R13.2}
```

Because $\mathsf U\equiv0\pmod4$, (RT-R13.1) gives

```math
\boxed{c_j\in4\mathbb Z\quad\text{for every }j.}
\tag{RT-R13.3}
```

### RT-R13.2 — Four-quantum primitive alternative

RT-R9.4 and $\sum_jc_j=0$ give

```math
\frac{\mathsf U+\mathsf V}{2}\|\mathbf c\|_2^2
=\langle\boldsymbol\delta,\mathbf c\rangle
\le
\frac{\operatorname{osc}(\boldsymbol\delta)}2
\|\mathbf c\|_1.
```

If $\mathbf c\ne0$, (RT-R13.3) implies
$\|\mathbf c\|_2^2\ge4\|\mathbf c\|_1$, hence

```math
\boxed{
\operatorname{osc}(\boldsymbol\delta)
\ge4(\mathsf U+\mathsf V).
}
\tag{RT-R13.4}
```

If $\mathbf c=0$, RT-R9.2 makes every $\delta_j$ equal.  Equal losses give
equal $\rho_j$, while

```math
\rho_j\equiv-\mathsf V R_j\pmod{\mathsf U}.
```

Since $\mathsf V$ is a unit modulo $\mathsf U$ and
$0\le R_j<\mathsf U$, all $R_j$ coincide.  Cylinder uniqueness makes the
rooted blocks identical.  Therefore every cofactor-closed legal tuple obeys
the exact alternative

```math
\boxed{
\begin{array}{ll}
\text{either}&
K^{(0)}=\cdots=K^{(d-1)}
\text{ and the concatenated word is a proper power},\\[1mm]
\text{or}&
\operatorname{osc}(\boldsymbol\delta)
\ge4(\mathsf U+\mathsf V).
\end{array}
}
\tag{RT-R13.5}
```

### RT-R13.3 — Exact legal envelope

For height cap $H$, define

```math
K_t^{\max,H}
=
\min\left\{
H,\left\lfloor\frac{tz_0}{u_0}\right\rfloor
\right\}.
\tag{RT-R13.6}
```

Every legal bridge satisfies $K_t\le K_t^{\max,H}$, and
$K^{\max,H}$ itself is legal, including its terminal drop to
$K_{u_0}=0$.  Since the loss is coordinatewise increasing,

```math
\boxed{
B_H^{\mathrm{leg}}
=
\max_K\Delta_0(K)
=
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}
\left(
1-2^{-\min\{H,\lfloor tz_0/u_0\rfloor\}}
\right).
}
\tag{RT-R13.7}
```

The unrestricted envelope is obtained by omitting $H$ from the minimum.
Consequently,

```math
\boxed{
B_H^{\mathrm{leg}}<4(\mathsf U+\mathsf V)
\Longrightarrow
\text{no least-period noncoprime integer-admissible bridge of height }\le H.
}
\tag{RT-R13.8}
```

Exact evaluation on reduced closest positive rows leaves the first rows
shown below after combining (RT-R13.8) with the lift ceiling in RT-R13.4:

| Height cap | First row surviving both gates |
|---:|---:|
| $2$ | $(78,49)$ |
| $3$ | $(73,46)$ |
| $4$ | $(65,41)$ |
| unrestricted | $(65,41)$ |

At $(78,49)$,

```math
\left\lfloor
\frac{B_2^{\mathrm{leg}}}{\mathsf U}
\right\rfloor=7.
```

Together with (RT-R13.3), the only possible carries there are

```math
\boxed{c_j\in\{-4,0,4\}.}
\tag{RT-R13.9}
```

### RT-R13.4 — Positive lift ceiling

Under full integer gluing, write the positive block-boundary orbit as

```math
x_j=R_j+\mathsf U k_j,
\qquad
k_j\ge0.
```

If $K=\max_jk_j$, the incoming seam at an index attaining $K$ gives

```math
R_j+\mathsf U K
=H_{j-1}+\mathsf V k_{j-1}
\le(\mathsf V-1)+\mathsf V K.
```

Hence

```math
\boxed{
K\le
\left\lfloor\frac{\mathsf V-1}{D_0}\right\rfloor,
\qquad
x_j<\frac{\mathsf U^2}{D_0}.
}
\tag{RT-R13.10}
```

Using the imported verified basin,

```math
\boxed{
\frac{\mathsf U^2}{D_0}\le2^{71}
\Longrightarrow
\text{no nontrivial positive cycle on this reduced row}.
}
\tag{RT-R13.11}
```

The first reduced closest row where this ceiling exceeds the basin is
$(65,41)$, with

```math
\log_2\left(\frac{\mathsf U^2}{D_0}\right)
=71.4551448\ldots.
```

### Scope note

The four-quantum wall concerns cofactor closure and already excludes every
heterogeneous tuple below it.  Full integer admissibility additionally
requires zero seam class as in RT-R12.5.  The displayed first-row table is an
exact evaluation of closed formulas, not enumeration of bridge languages.

## 15. RT-R14 — Early Divergence And The Finite Lifted-Cylinder Graph

**Status: Proved for bounded-height legal reduced blocks satisfying the
constant-seam equations.**

Let $K\ne K'$ and

```math
p=\min\{t:K_t\ne K_t'\}.
```

The physical position of their $p$-th odd bit is

```math
j_p(K)
=
\left\lfloor\frac{pn_0}{u_0}\right\rfloor-K_p.
\tag{RT-R14.1}
```

The parity words first differ at the earlier of $j_p(K)$ and $j_p(K')$.
Cylinder uniqueness therefore gives the exact valuation

```math
\boxed{
v_2(R(K)-R(K'))
=
\left\lfloor\frac{pn_0}{u_0}\right\rfloor
-\max\{K_p,K_p'\}.
}
\tag{RT-R14.2}
```

If the height is at most $H$, the exact legal envelope sharpens the carry
bound to

```math
|c_j|
\le
\left\lfloor\frac{B_H^{\mathrm{leg}}}{\mathsf U}\right\rfloor
<\frac{u_0}{3}.
\tag{RT-R14.3}
```

For two adjacent distinct blocks in a constant-seam tuple,
$c_j\equiv R_j-R_{j+1}\pmod{\mathsf U}$.  Since
$|c_j|<\mathsf U$, (RT-R14.2)--(RT-R14.3) force their first differing phase
to satisfy

```math
\boxed{
p<
\frac{u_0}{n_0}
\left(
H+\log_2\frac{u_0}{3}+1
\right).
}
\tag{RT-R14.4}
```

Thus every heterogeneous accepted low-height seam diverges within
$O(\log u_0)$ odd phases.

Under full gluing, RT-R13.10 bounds the state set

```math
(K,k),
\qquad
0\le k\le
\left\lfloor\frac{\mathsf V-1}{D_0}\right\rfloor.
```

The edge equation is

```math
\boxed{
H(K)+\mathsf V k
=R(K')+\mathsf U k'.
}
\tag{RT-R14.5}
```

For a fixed state $(K,k)$, the next residue and lift are forced:

```math
R(K')
\equiv H(K)+\mathsf V k\pmod{\mathsf U},
\qquad
k'=
\left\lfloor
\frac{H(K)+\mathsf V k}{\mathsf U}
\right\rfloor.
\tag{RT-R14.6}
```

Parity-cylinder uniqueness supplies at most one legal $K'$ with that residue.
Hence (RT-R14.5) is a deterministic finite partial map. RT-R14a further
stratifies its nontrivial directed-cycle problem by lift.

### RT-R14a — Cyclewise lift constancy and fixed-slab reduction

**Status: Proved in the RT-R14 fully glued positive state space.**

Every edge of the lifted-cylinder map satisfies

```math
\boxed{k'\le k.}
\tag{RT-R14a.1}
```

Consequently, the lift coordinate is constant on every directed cycle. If
its common value is $\bar k$, each cycle edge reduces to

```math
\boxed{
R(K')=H(K)-D_0\bar k,}
\qquad
D_0=\mathsf U-\mathsf V,
\tag{RT-R14a.2}
```

and every block-boundary orbit value lies in the same dyadic slab:

```math
\boxed{
x_j
=R(K^{(j)})+\mathsf U\bar k
\in
[\mathsf U\bar k,\mathsf U(\bar k+1)).}
\tag{RT-R14a.3}
```

The legal prefix $R(K')\equiv3\pmod4$ sharpens the cycle-compatible lift
ceiling to

```math
\boxed{
\bar k
\le
\left\lfloor
\frac{\mathsf V-4}{D_0}
\right\rfloor.}
\tag{RT-R14a.4}
```

For each allowed $\bar k$, cylinder uniqueness therefore gives a scalar
finite partial map on legal starts,

```math
F_{\bar k}(R(K))
:=
H(K)-D_0\bar k.
\tag{RT-R14a.5}
```

A fixed point of $F_{\bar k}$ has $K'=K$ and yields a constant-block proper
power. Hence the unresolved part of the noncoprime cycle problem is exactly
the exclusion of directed cycles of length at least two inside the finitely
many fixed-lift maps $F_{\bar k}$.

If

```math
W(K):=R(K)-H(K),
```

then every fixed-lift edge obeys

```math
F_{\bar k}(R(K))-R(K)
=-W(K)-D_0\bar k,
\tag{RT-R14a.6}
```

and every length-$p$ directed cycle obeys

```math
\boxed{
\sum_{j=0}^{p-1}W(K^{(j)})
=-pD_0\bar k.}
\tag{RT-R14a.7}
```

In particular, the state-conditioned inequality

```math
W(K)\ge-D_0\bar k
\tag{RT-R14a.8}
```

on every compatible edge of a fixed-lift layer makes $R$ nonincreasing and
forces every directed cycle in that layer to be a fixed point.

**Proof.** From RT-R14.6 and $0\le H(K)<\mathsf V$,

```math
k'
=
\left\lfloor
\frac{H(K)+\mathsf Vk}{\mathsf U}
\right\rfloor
\le k,
```

because

```math
H(K)+\mathsf Vk
\le
\mathsf V(k+1)-1
<
\mathsf U(k+1).
```

A nonincreasing integer coordinate must be constant around a directed cycle.
Substitution of $k=k'=\bar k$ into RT-R14.5 gives (RT-R14a.2), while
$0\le R(K)<\mathsf U$ gives the slab. Since
$3\le R(K')=H(K)-D_0\bar k\le\mathsf V-1-D_0\bar k$,
(RT-R14a.4) follows.

Cylinder uniqueness proves the fixed-point statement. Equation
(RT-R14a.6) is direct subtraction, and summing it around a directed cycle
gives (RT-R14a.7). Under (RT-R14a.8), every edge weakly decreases $R$;
cyclic closure forces equality on every edge and hence a fixed point.
$\square$

## 16. RT-R15 — Positive Top-Layer Peel

**Status: Proved identity under the CBR-R4 positive dense repayment.  Peel
absorption preserving positivity and integrality remains conjectural.**

Let

```math
(\mathcal G_aU)_t
=2^{a_t+1}U_{t+1}-3U_t
=d_t,
\qquad
d_t=2^{M-L_t},
\tag{RT-R15.1}
```

where CBR-R4 gives

```math
U_t>0,
\qquad
v_2(U_t)=M-L_t.
\tag{RT-R15.2}
```

Put

```math
J=\{t:L_t=M\},
\qquad
e_t=\mathbf1_J(t).
```

Then $U_t\equiv e_t\pmod2$, so

```math
U_t'=\frac{U_t-e_t}{2}\in\mathbb Z_{\ge0}.
\tag{RT-R15.3}
```

Define

```math
L_t^-=\min\{L_t,M-1\},
\qquad
d_t^-=2^{M-1-L_t^-}.
```

Substitution in (RT-R15.1) gives the exact peel identity

```math
\boxed{
(\mathcal G_aU')_t
=d_t^-+b_t^J,
\qquad
b_t^J=e_t-2^{a_t}e_{t+1}.
}
\tag{RT-R15.4}
```

Since the reduced mechanical gaps satisfy $a_t\in\{0,1\}$,

```math
\boxed{b_t^J\in\{-2,-1,0,1\}.}
\tag{RT-R15.5}
```

Thus removing the top binary digit of the positive dense repayment lowers the
bridge height by one and introduces a bounded signed legal boundary debt.
What remains unproved is that this debt can always be excluded by interval
transfer or absorbed while preserving positive integral repayment.

## 17. RT-R16 — Reduced Mechanical Ceiling And Fixed-Lift Smoothing

**Status: RT-R16.1 and RT-R16.3--RT-R16.6 are proved in the fully glued
positive reduced-block setting. RT-R16.2 additionally imports IA-R7.3 and
the verified positive basin below $2^{71}$.**

Let a fully glued tuple of legal reduced bridges have lifted block-boundary
values

```math
x_s:=\widehat R_s,
\qquad
x_{s+1}:=\widehat H_s.
```

Write

```math
\delta_s
:=
\rho_{\mathrm{mech}}(n_0,u_0)-\rho(K^{(s)})
\ge0.
```

The block equation is

```math
\mathsf Ux_{s+1}-\mathsf Vx_s
=
\rho_{\mathrm{mech}}(n_0,u_0)-\delta_s.
\tag{RT-R16.1a}
```

### RT-R16.1 — Reduced mechanical maximum principle

The entire lifted boundary orbit lies below the reduced mechanical floor:

```math
\boxed{
\max_s x_s
\le
m_{\mathrm{mech}}(n_0,u_0)
=
\frac{\rho_{\mathrm{mech}}(n_0,u_0)}{D_0}.}
\tag{RT-R16.1}
```

**Proof.** Choose $s$ such that
$x_{s+1}=M:=\max_jx_j$. Since $x_s\le M$ and $\delta_s\ge0$,

```math
D_0M
\le
\mathsf UM-\mathsf Vx_s
=
\rho_{\mathrm{mech}}(n_0,u_0)-\delta_s
\le
\rho_{\mathrm{mech}}(n_0,u_0).
```

Divide by $D_0>0$. $\square$

### RT-R16.2 — Certified reduced-length exclusion

Conditional on the imported verified positive basin below $2^{71}$,

```math
\boxed{
n_0\le114{,}208{,}327{,}603
\Longrightarrow
\text{no nontrivial fully glued noncoprime positive cycle}.}
\tag{RT-R16.2}
```

Consequently every remaining fully glued noncoprime candidate satisfies

```math
n_0\ge114{,}208{,}327{,}604,
\qquad
n=dn_0\ge228{,}416{,}655{,}208.
\tag{RT-R16.2a}
```

**Proof.** IA-R7.3 and IA-R7.0 give
$m_{\mathrm{mech}}(n_0,u_0)<2^{71}$ throughout the displayed reduced-length
range. RT-R16.1 then places every block-boundary orbit value below $2^{71}$.
A positive periodic orbit containing such a value reaches the verified
trivial cycle and is therefore itself trivial. For a noncoprime row,
$d\ge2$, giving the full-length lower bound. $\square$

### RT-R16.3 — Mechanical fixed-lift ceiling

On a fixed-lift cycle, $x_s=R_s+\mathsf U\bar k$ and
$R_s\equiv3\pmod4$. Hence

```math
\boxed{
\bar k
\le
\left\lfloor
\frac{m_{\mathrm{mech}}(n_0,u_0)-3}{\mathsf U}
\right\rfloor.}
\tag{RT-R16.3}
```

This sharpens RT-R14a.4 whenever the right side is smaller.

### RT-R16.4 — Scalar smoothing normal form

For a fixed lift $\bar k$, put

```math
\rho_{\bar k}^{\mathrm{eff}}
:=
\rho_{\mathrm{mech}}(n_0,u_0)-\mathsf U D_0\bar k.
```

Writing $R_j:=R(K^{(j)})$ and $\delta_j:=\delta(K^{(j)})$, every edge obeys

```math
\mathsf U R_{j+1}-\mathsf V R_j
=
\rho_{\bar k}^{\mathrm{eff}}-\delta_j.
\tag{RT-R16.4a}
```

The RT-R9 sheet potential may therefore be chosen as $r_j=-R_j$, so

```math
c_j^{\mathrm{sh}}
=r_{j+1}-r_j
=R_j-R_{j+1}.
```

The sheet-energy identity becomes

```math
\boxed{
\sum_j\delta_j(R_j-R_{j+1})
=
\frac{\mathsf U+\mathsf V}{2}
\sum_j(R_j-R_{j+1})^2.}
\tag{RT-R16.4b}
```

Define the mechanical headroom

```math
\mathcal N_j^{\mathrm{room}}
:=
\rho_{\bar k}^{\mathrm{eff}}-D_0R_j.
```

Then

```math
\boxed{
\mathsf U\mathcal N_{j+1}^{\mathrm{room}}
-\mathsf V\mathcal N_j^{\mathrm{room}}
=D_0\delta_j.}
\tag{RT-R16.4c}
```

For a length-$p$ directed cycle, put

```math
S_p^{\mathrm{cyc}}
:=
\frac{\mathsf U^p-\mathsf V^p}{D_0}
=
\sum_{h=0}^{p-1}\mathsf U^h\mathsf V^{p-1-h}.
```

Cyclic composition gives the positive smoothing formula

```math
\boxed{
\mathcal N_j^{\mathrm{room}}
=
\frac1{S_p^{\mathrm{cyc}}}
\sum_{h=0}^{p-1}
\mathsf U^h\mathsf V^{p-1-h}\delta_{j+h}.}
\tag{RT-R16.4d}
```

Consequently,

```math
\min_j\delta_j
\le
\mathcal N_i^{\mathrm{room}}
\le
\max_j\delta_j,
\qquad
\sum_j\mathcal N_j^{\mathrm{room}}
=
\sum_j\delta_j.
\tag{RT-R16.4e}
```

If the cycle is nonconstant, both inequalities in the first relation are
strict. Moreover, all $\mathcal N_j^{\mathrm{room}}$ lie in one residue
class modulo $4D_0$.

**Proof.** Equation (RT-R16.4a) follows by substituting the fixed lift into
the fully glued block equation. The potential and energy identities are the
resulting specialization of RT-R9.2 and RT-R9.4. Direct substitution gives
(RT-R16.4c); one cyclic iteration proves (RT-R16.4d). Its coefficients are
positive and sum to $S_p^{\mathrm{cyc}}$, proving the convexity statements.
Summing (RT-R16.4c) proves the mean identity. Finally,
$R_j\equiv3\pmod4$ makes every headroom difference divisible by $4D_0$.
$\square$

### RT-R16.5 — Length-dependent defect oscillation

If a fixed-lift scalar cycle has least period $p\ge2$, then

```math
\boxed{
\operatorname{osc}(\boldsymbol\delta)
\ge
\max\left\{
4D_0(p-1)+2,\
4(\mathsf U+\mathsf V)
\left(2-\frac1{p-1}\right)
\right\}.}
\tag{RT-R16.5}
```

For $p=2$, one has the exact identity

```math
\boxed{
\delta_0-\delta_1
=
(\mathsf U+\mathsf V)(R_0-R_1).}
\tag{RT-R16.5a}
```

**Proof.** The deterministic scalar map has distinct $R_j$ on a least-period
cycle. Since all are $3\bmod4$,

```math
\operatorname{osc}(\mathbf R)\ge4(p-1).
```

The headroom has oscillation
$D_0\operatorname{osc}(\mathbf R)$. Strict integral convexity in
(RT-R16.4d) leaves at least one integer unit at each end, giving the first
bound.

For the second, put $c_j=R_j-R_{j+1}=4d_j$ in absolute value, with
$d_j\ge1$. A cyclic tour through $p$ distinct integers has
$\sum_jd_j\ge2(p-1)$. Since $d^2\ge3d-2$,

```math
\frac{\sum_jc_j^2}{\sum_j|c_j|}
\ge
4\left(2-\frac1{p-1}\right).
```

Combine this with (RT-R16.4b) and

```math
\sum_j\delta_jc_j
\le
\frac{\operatorname{osc}(\boldsymbol\delta)}2
\sum_j|c_j|.
```

Direct subtraction of the two edge equations proves (RT-R16.5a).
$\square$

### RT-R16.6 — Block-free scalar sieve

Every least-period fixed-lift cycle of length $p\ge2$ necessarily satisfies

```math
\boxed{
\rho_{\bar k}^{\mathrm{eff}}
\ge7\mathsf U-3\mathsf V,}
\tag{RT-R16.6a}
```

```math
\boxed{
\rho_{\bar k}^{\mathrm{eff}}
\ge D_0(4p-1)+4\mathsf V,}
\tag{RT-R16.6b}
```

and

```math
\boxed{
4(\mathsf U+\mathsf V)
\left(2-\frac1{p-1}\right)
\le
p\left(
\rho_{\bar k}^{\mathrm{eff}}-D_0(2p+1)
\right).}
\tag{RT-R16.6c}
```

In particular,

```math
\bar k
\le
\left\lfloor
\frac{
\rho_{\mathrm{mech}}(n_0,u_0)-(7\mathsf U-3\mathsf V)
}{
\mathsf U D_0
}
\right\rfloor.
\tag{RT-R16.6d}
```

**Proof.** At a global minimum $R_j$, its distinct successor is at least
$R_j+4$. Since $\delta_j\ge0$ and $R_j\ge3$, (RT-R16.4a) gives
(RT-R16.6a). At a global maximum $R_{j+1}$, its predecessor is at most
$R_{j+1}-4$, while $p$ distinct positive residues congruent to $3\bmod4$
have maximum at least $4p-1$; this gives (RT-R16.6b).

Summing (RT-R16.4a) gives

```math
\sum_j\delta_j
=
p\rho_{\bar k}^{\mathrm{eff}}-D_0\sum_jR_j.
```

The least possible sum of the $p$ distinct residues is $p(2p+1)$. Since
$\boldsymbol\delta\ge0$,
$\operatorname{osc}(\boldsymbol\delta)\le\sum_j\delta_j$. Combine this with
the second RT-R16.5 bound to obtain (RT-R16.6c). Equation (RT-R16.6d) is
(RT-R16.6a) solved for $\bar k$. $\square$

For example, the reduced row $(13,8)$ has

```math
\mathsf U=8192,
\quad
\mathsf V=6561,
\quad
\rho_{\mathrm{mech}}(13,8)=14501
<
7\mathsf U-3\mathsf V=37661.
```

The row $(27,17)$ similarly has

```math
\rho_{\mathrm{mech}}(27,17)=548{,}440{,}271
<
7\mathsf U-3\mathsf V=552{,}103{,}607.
```

Thus neither row supports a nonconstant fixed-lift cycle. These scalar
conditions are necessary, not sufficient. Beyond the IA-R7.3 certificate no
proved all-row comparison makes them universally inconsistent.

## 18. Surviving Interfaces And Open Boundary

The audit produces the following exact separation.

- RT-R1--RT-R5 supply the broad transverse theorem at the formal integral
  level: transfer, Green inversion, boundaries, carry, Knight evaluation, and
  noncoprime sheets are functorial views of one determinant-$D$ system.
- RT-R6 identifies the noncoprime residual as a legal representative-lift
  problem in the augmentation/cofactor extension.  Equal scalar defect and
  adjacent mixed-radix carry families are genuine algebraic exceptions.
- RT-R7 identifies the coprime low-height pin residual as finite bounded-depth
  acceptance, with pin-perfect configurations as zero-depth acceptance.
- RT-R8 identifies the sheet boundary exactly with the cyclic derivative of
  the established CRF block-defect language; the remaining noncoprime issue is
  which decorated legal derivatives admit global repayment.
- RT-R9 converts every cofactor hit into an integral sheet potential with
  quantized positive work, an oscillation/chord alternative, and—under its
  explicit no-wrap hypothesis—an exact bounded carry/intercept decoder.
- RT-R10 replaces fixed-radius motif matching by the exact interval-transfer
  hull and its monotone positive-cost exclusion hierarchy.
- RT-R11 shows that the coarse loss wall genuinely disappears already at
  $(23,14)$, while the translated-code slice there remains exactly rigid; the
  missing information is arithmetic compatibility, not merely loss size.
- RT-R12 identifies cofactor closure with constant lifted cylinder seams and
  full integer admissibility with zero seam class.
- RT-R13 proves that legal seams carry in multiples of four, strengthens the
  first work wall to $4(\mathsf U+\mathsf V)$, supplies the exact legal loss
  envelope, and adds the reduced-row lift ceiling.
- RT-R14 reduces every surviving low-height noncoprime problem to primitive
  cycles of a deterministic finite lifted-cylinder map with early divergence.
- RT-R15 gives an exact positive top-layer peel for high bridges, but not the
  positivity-preserving absorption needed for induction.
- RT-R16 bounds every fully glued reduced-block orbit by the reduced
  mechanical floor, excludes the complete IA-R7.3 reduced-length range under
  the verified basin, and gives fixed-lift smoothing, oscillation, and
  row-only necessary conditions. It does not exclude every reduced row above
  that certificate.

The missing theorem is not another formal connector.  It is a legal rigidity
statement coupling the reconstructed positive source to the two signed sheet
boundaries.  It must show that a legal least-period source cannot realize an
accepted coupled repayment except through a repeated configuration or through
a correction whose exact cost violates the available positive-work budget.
Neither split exactness nor primewise completeness proves that statement.

## 19. Source Map

- Byte-exact transverse theory return:
  [`resonant-transfer-transverse-theory-return-2026-07-21.txt`](../snapshots/resonant-transfer-transverse-theory-return-2026-07-21.txt)
- Byte-exact sheeted connector return:
  [`resonant-transfer-sheeted-connector-theory-return-2026-07-21.txt`](../snapshots/resonant-transfer-sheeted-connector-theory-return-2026-07-21.txt)
- Byte-exact noncoprime return:
  [`resonant-transfer-noncoprime-block-cocycle-theory-return-2026-07-21.txt`](../snapshots/resonant-transfer-noncoprime-block-cocycle-theory-return-2026-07-21.txt)
- Byte-exact pin return:
  [`resonant-transfer-pin-descent-theory-return-2026-07-21.txt`](../snapshots/resonant-transfer-pin-descent-theory-return-2026-07-21.txt)
- Byte-exact legal-intercept return:
  [`resonant-transfer-legal-intercept-rigidity-theory-return-2026-07-22.txt`](../snapshots/resonant-transfer-legal-intercept-rigidity-theory-return-2026-07-22.txt)
- Byte-exact lifted-cylinder/quantized-wall return:
  [`resonant-transfer-lifted-cylinder-quantized-wall-theory-return-2026-07-22.txt`](../snapshots/resonant-transfer-lifted-cylinder-quantized-wall-theory-return-2026-07-22.txt)
- Byte-exact positive-closure return supplying RT-R16:
  [`positive-closure-theory-return-2026-07-28.txt`](../../../descent-completion/cap-tower-first-return/snapshots/positive-closure-theory-return-2026-07-28.txt)
- Audit and development history:
  [`resonant-transfer-work.md`](../work/resonant-transfer-work.md)
