# Resonant Transfer Results

Status: canonical exact-results note for RT-R1--RT-R8  
Date: 2026-07-22

This file follows
[`results-file-standard.md`](../../results-file-standard.md), including its
stable-label, status, scope, derivation, and reusable named-subresult rules.
The source theory returns are preserved byte-exactly under
[`snapshots/`](./snapshots/); all displayed formulas below have been
independently reconstructed and checked.

RT-R1--RT-R8 establish the formal representative-level transfer framework.
They do not prove legal sheet-boundary rigidity, noncoprime exclusion,
pin-perfect rigidity, a uniform bounded pin radius, or Collatz cycle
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
[`rt_sheet_crf_normalization_20260722_summary.md`](../../../../working_data/resonant_transfer/rt_sheet_crf_normalization_20260722_summary.md).
The proof above, not the finite panel, establishes the unrestricted displayed
identity.

## 10. Surviving Interfaces And Open Boundary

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

The missing theorem is not another formal connector.  It is a legal rigidity
statement coupling the reconstructed positive source to the two signed sheet
boundaries.  It must show that a legal least-period source cannot realize an
accepted coupled repayment except through a repeated configuration or through
a correction whose exact cost violates the available positive-work budget.
Neither split exactness nor primewise completeness proves that statement.

## 11. Source Map

- Byte-exact transverse theory return:
  [`resonant-transfer-transverse-theory-return-2026-07-21.txt`](./snapshots/resonant-transfer-transverse-theory-return-2026-07-21.txt)
- Byte-exact sheeted connector return:
  [`resonant-transfer-sheeted-connector-theory-return-2026-07-21.txt`](./snapshots/resonant-transfer-sheeted-connector-theory-return-2026-07-21.txt)
- Byte-exact noncoprime return:
  [`resonant-transfer-noncoprime-block-cocycle-theory-return-2026-07-21.txt`](./snapshots/resonant-transfer-noncoprime-block-cocycle-theory-return-2026-07-21.txt)
- Byte-exact pin return:
  [`resonant-transfer-pin-descent-theory-return-2026-07-21.txt`](./snapshots/resonant-transfer-pin-descent-theory-return-2026-07-21.txt)
- Audit and development history:
  [`resonant-transfer-work.md`](./resonant-transfer-work.md)
