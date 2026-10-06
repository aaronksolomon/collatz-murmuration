# IA Tractability Boundary Results

Date: 2026-08-14; maintained through 2026-09-05

Status: active standalone results layer; no positive-cycle exclusion claimed

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. It contains the independent mathematics surviving the
[Direction 10 theory-return audit](../archive/audits/D10-theory-return-audit.md) and its
[resultant clarification audit](../archive/audits/D10-resultant-clarification-audit.md).
Chronology and source provenance are in the
[work ledger](../work/tractability-boundary-work.md). The sparse minimal-layer
addition is checked in the
[`IA 16 open-return audit`](../../../archive/intake-through-2026-09-09/IA16-open-return-audit.md).

## Common Result Context

Assume throughout

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{TB-C.1}
```

Let

```math
\Gamma_{u,z}:=\langle u,z\rangle,\qquad
P_{u,z}:=\mathbb Z_{\ge0}\setminus\Gamma_{u,z},
```

where $p\preceq q$ means $q-p\in\Gamma_{u,z}$, and write $J(P_{u,z})$
for its order ideals. A legal profile $L$ corresponds to a normalized
$\Gamma_{u,z}$-semimodule $\Delta_L$ and the ideal

```math
I(L):=\mathbb Z_{\ge0}\setminus\Delta_L\in J(P_{u,z}).
\tag{TB-C.2}
```

Let $\gamma\in(\mathbb Z/D\mathbb Z)^\times$ be the canonical Knight unit,
and put $\alpha:=\gamma^{-1}$. Then

```math
\alpha^u=\frac12,\qquad
\alpha^z=\frac23,\qquad
\alpha^n=\frac13.
\tag{TB-C.3}
```

The flat core is

```math
C_L(Y)
=(1-Y)\sum_{m\in\Delta_L}Y^m
=1+(Y-1)\sum_{g\in I(L)}Y^g,
\tag{TB-C.4}
```

and $L$ is integer-admissible exactly when $C_L(\alpha)=0$ modulo $D$.

For $0\le r<u$, define

```math
a_r:=\min\bigl(\Delta_L\cap(r+u\mathbb Z)\bigr)
=r+uL_r^{\mathrm K},\qquad
A_L(Y):=\sum_{r=0}^{u-1}Y^{a_r}.
\tag{TB-C.5}
```

If $H:=\max_rL_r^{\mathrm K}$ and $v_r:=2^{H-L_r^{\mathrm K}}$, put

```math
V_L(Y):=\sum_{r=0}^{u-1}v_rY^r,\qquad
W_L(X):=X^{u-1}V_L(X^{-1}).
\tag{TB-C.6}
```

## Imported Foundations

1. `SDP-R18.5`--`SDP-R18.9` give the legal-profile/order-ideal/semimodule
   bijection, the Apéry representatives, and the flat core.
2. `AOP-R7.2` proves that every weight-$u$ length-$n$ word is primitive on a
   coprime row and that division by $n$ passes from rooted words to necklaces.
3. `RBN-R7` gives
   $\mathbb Z[X]/(X^u-2,2X^z-3)\cong\mathbb Z/D\mathbb Z$ and the unique
   integral repayment lattice.
4. `CBR-R2` and `IA-R3.35`--`IA-R3.36` give the canonical sparse--dense
   relation $Q_L^{\mathrm K}=(X-1)W_L$ in
   $\mathbb Z[X]/(X^u-2)$.

## TB-R1. Exact Order-Ideal Specialization Of The Legal Flat-Core Language

**Status: Proved in the common result context.**

For a finite poset $P$, define its multivariate order-ideal polynomial by

```math
\mathscr H_P(\mathbf T)
:=\sum_{I\in J(P)}\prod_{g\in I}T_g.
```

In the group algebra $\mathbb Z[\mathbb Z/D\mathbb Z]$, with basis monomials
$\mathbf Z^c$, define the theorem-local flat-core enumerator

```math
\mathcal E^{\mathrm{flat}}_{u,z}(\mathbf Z)
:=\sum_{I\in J(P_{u,z})}
\mathbf Z^{\,1+(\alpha-1)\sum_{g\in I}\alpha^g}.
```

Then

```math
\boxed{
\mathcal E^{\mathrm{flat}}_{u,z}(\mathbf Z)
=
\mathbf Z^1\,
\mathscr H_{P_{u,z}}
\left(T_g=\mathbf Z^{(\alpha-1)\alpha^g}\right).}
\tag{TB-R1.1}
```

Moreover,

```math
\boxed{
[\mathbf Z^0]\mathcal E^{\mathrm{flat}}_{u,z}
=
\#\{L\text{ legal}:C_L(\alpha)=0\}.}
\tag{TB-R1.2}
```

### Proof

For $I=I(L)$, (TB-C.4) gives

```math
C_L(\alpha)=1+(\alpha-1)\sum_{g\in I}\alpha^g.
```

Multiplication of group-algebra monomials adds their exponents, so substituting
$T_g=\mathbf Z^{(\alpha-1)\alpha^g}$ in each monomial of
$\mathscr H_{P_{u,z}}$ proves (TB-R1.1). Extracting the identity basis element
proves (TB-R1.2). The empty ideal has flat core $1\ne0$ because $D>1$, so it
does not affect the target. Coprimality and `AOP-R7.2` make every associated
weight-$u$ word primitive. $\square$

**Discussion.** $\mathcal E^{\mathrm{flat}}_{u,z}$ is theorem-local. The
canonical $\mathcal P_{u,z}$ uses the mask-obstruction coordinate; their
identity coefficients agree by the established zero-fiber equivalence, but
no termwise equality of the two group-algebra elements is asserted.

## TB-R2. Connected-Poset Irreducibility

**Status: Proved for every nonempty finite poset; applied to $P_{u,z}$ in the
common result context.**

For every nonempty finite poset $P$,

```math
\boxed{
\mathscr H_P(\mathbf T)\text{ is irreducible in }\mathbb Z[\mathbf T]
\iff
\text{the undirected Hasse graph of }P\text{ is connected}.}
\tag{TB-R2.1}
```

Consequently,

```math
\boxed{
\mathscr H_{P_{u,z}}(\mathbf T)
\text{ is irreducible in }\mathbb Z[\mathbf T].}
\tag{TB-R2.2}
```

### Proof

Suppose $\mathscr H_P=AB$ nontrivially. Since
$\deg_{T_g}\mathscr H_P=1$ for every $g\in P$ and the coefficient ring is a
domain,

```math
1=\deg_{T_g}A+\deg_{T_g}B.
```

Thus the variables partition as $P=S\sqcup T$, with $A$ using only
$\mathbf T_S$ and $B$ only $\mathbf T_T$. Since
$A(\mathbf0)B(\mathbf0)=1$, change both signs if necessary so both constant
terms are $1$. Setting $\mathbf T_T=0$ and then $\mathbf T_S=0$ shows that
$A$ and $B$ are the corresponding restrictions of $\mathscr H_P$; in
particular their coefficients are $0$ or $1$. Their supports therefore give
a Cartesian-product decomposition of $J(P)$.

If $s\in S$ and $t\in T$ were comparable, assume after relabeling that
$s<t$. The ideal $\mathord\downarrow t$ supplies to the $T$-factor a
supported monomial containing $t$. Combining it with the empty supported
monomial of the $S$-factor would produce a supported set containing $t$ but
not $s$, contrary to downward closure. Hence there is no cross-comparability,
so $P$ is disconnected. Conversely, if $P=P_1\sqcup P_2$ has no
cross-comparabilities, then
$\mathscr H_P=\mathscr H_{P_1}\mathscr H_{P_2}$. This proves (TB-R2.1).

The registered rational-Catalan Ferrers realization of $P_{u,z}$ is
connected: every cell can be joined to the $(1,1)$ cell by decreasing one
positive coordinate at a time, which preserves membership in the diagram.
Therefore (TB-R2.2) follows. $\square$

**Discussion.** The theorem forbids a whole-language product factorization
coming from independent legal poset components before arithmetic
specialization. It does not forbid factorization, cancellation, a determinant,
or a representation decomposition after the row-specific substitution in
`TB-R1`.

## TB-R3. Maximal-Ideal Obstruction To The Canonical Norm Separator

**Status: Proved in the common result context; repayment-lattice divisibility
uses `RBN-R7`.**

Let

```math
B_u:=\mathbb Z[X]/(X^u-2),\qquad
h:=2X^z-3,\qquad
\mathfrak N_u(F):=
\left|\operatorname{Res}(X^u-2,F)\right|.
```

For every admissible $L$, `RBN-R7` and (TB-C.6) give

```math
W_L=h\beta_L\text{ in }B_u,\qquad
\mathfrak N_u(W_L)=D\mathfrak N_u(\beta_L)\ge D.
\tag{TB-R3.1}
```

Let $L_{\max}$ be the maximal legal ideal, equivalently

```math
I(L_{\max})=P_{u,z},\qquad \Delta_{L_{\max}}=\Gamma_{u,z}.
```

**Bound Result.** Its norm is

```math
\boxed{
\mathfrak N_u(W_{L_{\max}})
=2^{z-1}(2^z-1)^{u-1}>D.}
\tag{TB-R3.2}
```

Hence the canonical determinant norm cannot satisfy
$0<\mathfrak N_u(W_L)<D$ for every nonzero legal $L$.

### Proof

The $u$-Apéry set of $\Gamma_{u,z}$ is
$\{0,z,\ldots,(u-1)z\}$. Since multiplication by $z$ permutes residues
modulo $u$, the maximum lifted height is $H=z-1$. For every root
$\theta^u=2$,

```math
W_{L_{\max}}(\theta)
=2^{z-1}\theta^{u-1}
\sum_{q=0}^{u-1}\theta^{-qz}.
\tag{TB-R3.3}
```

The geometric sum is

```math
\sum_{q=0}^{u-1}\theta^{-qz}
=
\frac{2^z-1}{\theta^{(u-1)z}(\theta^z-1)}.
```

Across all roots of $X^u-2$,

```math
\left|\prod_{\theta^u=2}\theta\right|=2,
\qquad
\left|\prod_{\theta^u=2}(\theta^z-1)\right|=2^z-1.
```

The second equality follows by evaluating the resultant against
$X^z-1$; coprimality makes $\xi\mapsto\xi^u$ a permutation of the $z$th
roots of unity. Multiplying (TB-R3.3) over all conjugates gives

```math
2^{u(z-1)}2^{(u-1)(1-z)}(2^z-1)^{u-1}
=2^{z-1}(2^z-1)^{u-1}.
```

The common context forces $z\ge2$. If $z=2$, positivity forces $u=3$, and
the two sides are $18>5$. If $z\ge3$, then $u\ge4$ and

```math
\frac{\mathfrak N_u(W_{L_{\max}})}{2^{u+z}}
=\frac{(2^z-1)^{u-1}}{2^{u+1}}
\ge\frac{7^{u-1}}{2^{u+1}}>1.
```

Since $D<2^{u+z}$, (TB-R3.2) follows. $\square$

**Discussion.** This disproves the all-legal strict bound only for the
declared canonical determinant/resultant norm. A separately proved reduction
to a smaller cycle-facing subclass could still admit a restricted norm bound.

## TB-R4. Infinite Nonlegal Interval Kernels

**Status: Proved in the common result context.**

Let

```math
r:=\operatorname{ord}_{(\mathbb Z/D\mathbb Z)^\times}(\alpha).
```

For every $k$ with $a:=kr-n>0$, define

```math
C_a(Y):=1-Y^a+Y^{a+z}.
```

Then

```math
\boxed{
C_a(\alpha)=0,\qquad
C_a(Y)=1+(Y-1)\sum_{j=a}^{a+z-1}Y^j.}
\tag{TB-R4.1}
```

Thus infinitely many exact kernel polynomials satisfy

```math
[Y^j]C_a\in\{-1,0,1\},\qquad C_a(0)=C_a(1)=1,
\tag{TB-R4.2}
```

and have a one-interval gap set, but none is legal.

### Proof

By (TB-C.3),

```math
1-\alpha^z=\frac13=\alpha^n.
```

Therefore

```math
C_a(\alpha)
=1-\alpha^a(1-\alpha^z)
=1-\alpha^{a+n}
=1-\alpha^{kr}=0.
```

The geometric telescoping identity proves the second part of (TB-R4.1) and
hence (TB-R4.2). There are infinitely many eligible $k$.

If $I=\mathbb Z_{\ge0}\setminus\Delta$ is the gap complement of a normalized
$\Gamma_{u,z}$-semimodule, closure $\Delta+z\subseteq\Delta$ implies

```math
g\in I,\quad g-z\ge0
\Longrightarrow g-z\in I.
\tag{TB-R4.3}
```

For $I=[a,a+z-1]$, the element $a+z-1$ would require $a-1\in I$, a
contradiction. Thus every displayed interval is nonlegal. $\square$

**Discussion.** Coefficient alphabet, endpoint normalization, and ordinary
one-interval flat-core syntax do not exclude the arithmetic kernel. The
result supplies no legal kernel; it isolates semimodule predecessor closure
as an essential condition.

## TB-R5. Full-Apéry Complementary-Resultant Gate

**Status: Proved in the common result context.**

Define

```math
R_2^{\mathrm{Ap}}(L)
:=\left|\operatorname{Res}(2Y^u-1,A_L(Y))\right|,
```

```math
R_3^{\mathrm{Ap}}(L)
:=\left|\operatorname{Res}(3Y^z-2,A_L(Y))\right|,\qquad
G_{\cap}^{\mathrm{Ap}}(L)
:=\gcd(R_2^{\mathrm{Ap}}(L),R_3^{\mathrm{Ap}}(L)).
```

For every legal $L$,

```math
\boxed{
R_2^{\mathrm{Ap}}(L)>0,\qquad
R_3^{\mathrm{Ap}}(L)>0,\qquad
G_{\cap}^{\mathrm{Ap}}(L)>0.}
\tag{TB-R5.1}
```

Admissibility implies

```math
\boxed{
C_L(\alpha)=0
\Longrightarrow
D\mid R_2^{\mathrm{Ap}}(L),
\quad D\mid R_3^{\mathrm{Ap}}(L),
\quad D\mid G_{\cap}^{\mathrm{Ap}}(L).}
\tag{TB-R5.2}
```

For the maximal ideal $L_{\max}$ from `TB-R3`,

```math
\boxed{
R_2^{\mathrm{Ap}}(L_{\max})=(2^z-1)^{u-1},\qquad
R_3^{\mathrm{Ap}}(L_{\max})=(3^u-2^u)^z.}
\tag{TB-R5.3}
```

### Proof

Suppose $2\xi^u=1$ and $A_L(\xi)=0$. By (TB-C.5),

```math
A_L(\xi)=\sum_{r=0}^{u-1}2^{-L_r^{\mathrm K}}\xi^r.
```

The right side is a nonzero rational polynomial in $\xi$ of degree below
$u$, contradicting irreducibility of $2Y^u-1$, the reciprocal of the
Eisenstein polynomial $X^u-2$.

Next suppose $3\eta^z=2$ and $A_L(\eta)=0$. Write
$a_r=q_rz+s_r$ with $0\le s_r<z$. Then

```math
A_L(\eta)
=\sum_{r=0}^{u-1}\left(\frac23\right)^{q_r}\eta^{s_r}.
```

After like powers are collected, this is a nonzero rational polynomial of
degree below $z$, contradicting irreducibility of $3Y^z-2$, reciprocal to
the Eisenstein polynomial $2X^z-3$. This proves (TB-R5.1).

Equation (TB-C.4) and the unit calculation

```math
C_L(Y)=\frac{(1-Y)A_L(Y)}{1-Y^u},\qquad
2(1-Y)(1+Y+\cdots+Y^{u-1})=1
```

in $\mathbb Z[Y]/(2Y^u-1,3Y^z-2)$ give
$C_L(\alpha)=0\iff A_L(\alpha)=0$. Both binomials vanish at $\alpha$
modulo $D$, so the two integral resultant Bézout identities prove
$D\mid R_2^{\mathrm{Ap}}(L)$ and $D\mid R_3^{\mathrm{Ap}}(L)$. Their gcd
is positive by (TB-R5.1), proving (TB-R5.2).

For $L_{\max}$,

```math
A_{L_{\max}}(Y)=\sum_{q=0}^{u-1}Y^{qz}.
```

At $2\xi^u=1$, evaluate the geometric sum and use
$|\operatorname{Res}(2Y^u-1,Y^z-1)|=2^z-1$; the leading-coefficient
powers cancel to give $(2^z-1)^{u-1}$. At $3\eta^z=2$, the sum is the
constant

```math
\sum_{q=0}^{u-1}\left(\frac23\right)^q
=\frac{3^u-2^u}{3^{u-1}}.
```

Multiplication over the $z$ roots, including the resultant leading factor
$3^{(u-1)z}$, gives $(3^u-2^u)^z$. This proves (TB-R5.3). $\square$

**Discussion.** This is a full-Apéry extension of the existing complementary
two-Knight resultant program in RBN/CRF/PLC. It does not prove
$D\nmid G_{\cap}^{\mathrm{Ap}}(L)$ for nonadmissible legal $L$. A prime can
divide the two resultants through different algebraic roots, so the gcd does
not isolate the distinguished common modular root. The strict inequality
$G_{\cap}^{\mathrm{Ap}}(L)<D$ is sufficient but stronger than the required
nondivisibility. `TB-R6` gives the exact diagonal/off-diagonal decomposition,
and `TB-R7` proves that its local off-diagonal part can fill an entire
row-prime component on legal profiles.

## TB-R6. Canonical Apéry Diagonal/Off-Diagonal Decomposition

**Status: Proved in the common result context, including primes dividing
$uz$.**

Put

```math
F_2(Y):=2Y^u-1,\qquad F_3(Y):=3Y^z-2.
```

Choose $r,s\in\mathbb Z$ with $ru+sz=1$. For every $m$ coprime to $6$, put

```math
\alpha_m
:=
(2^{-1})^r(2\cdot3^{-1})^s
\pmod m.
```

Then

```math
\boxed{
F_2(x)\equiv F_3(x)\equiv0\pmod m
\iff
m\mid D,
}
\tag{TB-R6.1}
```

and, when $m\mid D$, the unique common solution is $x=\alpha_m$. In
particular,

```math
\boxed{
\mathscr C_{u,z}
:=
\mathbb Z[Y]/(F_2,F_3)
\cong
\mathbb Z/D\mathbb Z,
\qquad Y\longmapsto\alpha.
}
\tag{TB-R6.2}
```

For $A=A_L$, define the theorem-local factors

```math
H_{\mathrm{diag}}^{\mathrm{Ap}}(L)
:=
\gcd(D,\widehat A),
\qquad
\widehat A\equiv A(\alpha)\pmod D,
```

```math
H_{\mathrm{pair}}^{\mathrm{Ap}}(L)
:=
\gcd\!\left(
D,
R_2^{\mathrm{Ap}}(L),
R_3^{\mathrm{Ap}}(L)
\right),
```

and

```math
H_{\mathrm{off}}^{\mathrm{Ap}}(L)
:=
\frac{H_{\mathrm{pair}}^{\mathrm{Ap}}(L)}
{H_{\mathrm{diag}}^{\mathrm{Ap}}(L)}.
```

These are well defined and satisfy

```math
\boxed{
H_{\mathrm{pair}}^{\mathrm{Ap}}(L)
=
H_{\mathrm{diag}}^{\mathrm{Ap}}(L)
H_{\mathrm{off}}^{\mathrm{Ap}}(L),
\qquad
H_{\mathrm{off}}^{\mathrm{Ap}}(L)
\mid
\frac{D}{H_{\mathrm{diag}}^{\mathrm{Ap}}(L)}.
}
\tag{TB-R6.3}
```

The diagonal factor contains exactly the original endpoint:

```math
\boxed{
H_{\mathrm{diag}}^{\mathrm{Ap}}(L)
=
\left|
\mathscr C_{u,z}/A\mathscr C_{u,z}
\right|,
\qquad
C_L(\alpha)=0
\iff
H_{\mathrm{diag}}^{\mathrm{Ap}}(L)=D.
}
\tag{TB-R6.4}
```

The scalar resultant target has the sharp form

```math
\boxed{
D\mid G_{\cap}^{\mathrm{Ap}}(L)
\iff
H_{\mathrm{off}}^{\mathrm{Ap}}(L)
=
\frac{D}{H_{\mathrm{diag}}^{\mathrm{Ap}}(L)}.
}
\tag{TB-R6.5}
```

### Prime-Power Form

For $p^e\parallel D$, let $\alpha_{p^e}$ be the image of $\alpha$ and define
the Apéry distinguished depth, paired depth, and off-diagonal surplus by

```math
d_p^{\mathrm{Ap}}(L)
:=
\min\left\{
e,
v_p\!\left(A(\widetilde\alpha)\right)
\right\},
```

```math
h_p^{\mathrm{Ap}}(L)
:=
\min\left\{
e,
v_p(R_2^{\mathrm{Ap}}(L)),
v_p(R_3^{\mathrm{Ap}}(L))
\right\},
\qquad
s_p^{\mathrm{off}}(L)
:=
h_p^{\mathrm{Ap}}(L)-d_p^{\mathrm{Ap}}(L),
\tag{TB-R6.6}
```

where $\widetilde\alpha$ is any integer lift of $\alpha_{p^e}$. Then

```math
\boxed{
H_{\mathrm{diag}}^{\mathrm{Ap}}(L)
=
\prod_{p^e\parallel D}p^{d_p^{\mathrm{Ap}}(L)},
\qquad
H_{\mathrm{off}}^{\mathrm{Ap}}(L)
=
\prod_{p^e\parallel D}p^{s_p^{\mathrm{off}}(L)}.
}
\tag{TB-R6.7}
```

Thus admissibility is $d_p^{\mathrm{Ap}}(L)=e$ at every $p^e\parallel D$,
whereas the surviving resultant target is

```math
\boxed{
\exists p^e\parallel D:
\quad
d_p^{\mathrm{Ap}}(L)+s_p^{\mathrm{off}}(L)<e.
}
\tag{TB-R6.8}
```

### Rootwise Form

Over $\mathbb Z_p$, normalize

```math
f_2(Y):=Y^u-\frac12,
\qquad
f_3(Y):=Y^z-\frac23.
```

Their unique common factor modulo $p$ is

```math
\ell_p(Y):=Y-\overline\alpha_p.
```

Its multiplicities are

```math
m_{2,p}=p^{v_p(u)},
\qquad
m_{3,p}=p^{v_p(z)}.
\tag{TB-R6.9}
```

Hensel factorization separates for each $i\in\{2,3\}$ the
$\ell_p$-primary factor from all factors away from $\overline\alpha_p$. Write
the corresponding resultant valuations as

```math
v_p(R_i^{\mathrm{Ap}}(L))
=
\delta_{i,p}^{\mathrm{diag}}(L)
+t_{i,p}^{\mathrm{off}}(L).
\tag{TB-R6.10}
```

If $d_p^{\mathrm{Ap}}(L)<e$, then:

```math
\boxed{
p\nmid uz
\Longrightarrow
s_p^{\mathrm{off}}
=
\min\left\{
e-d_p^{\mathrm{Ap}},
t_{2,p}^{\mathrm{off}},
t_{3,p}^{\mathrm{off}}
\right\};
}
\tag{TB-R6.11}
```

```math
\boxed{
p\mid u
\Longrightarrow
s_p^{\mathrm{off}}
=
\min\left\{
e-d_p^{\mathrm{Ap}},
\operatorname{ram}_{2,p}+t_{2,p}^{\mathrm{off}},
t_{3,p}^{\mathrm{off}}
\right\},
}
\tag{TB-R6.12}
```

where
$\operatorname{ram}_{2,p}:=\delta_{2,p}^{\mathrm{diag}}-d_p^{\mathrm{Ap}}
\ge0$, and

```math
\boxed{
p\mid z
\Longrightarrow
s_p^{\mathrm{off}}
=
\min\left\{
e-d_p^{\mathrm{Ap}},
t_{2,p}^{\mathrm{off}},
\operatorname{ram}_{3,p}+t_{3,p}^{\mathrm{off}}
\right\},
}
\tag{TB-R6.13}
```

where
$\operatorname{ram}_{3,p}:=\delta_{3,p}^{\mathrm{diag}}-d_p^{\mathrm{Ap}}
\ge0$.

### Proof

For a unit $x$ modulo $m$, the equations $x^u=2^{-1}$ and
$x^z=2\cdot3^{-1}$ are compatible exactly when

```math
2^{-z}=2^u3^{-u}\pmod m,
```

which is equivalent to $m\mid D$. Under compatibility, Bézout gives

```math
x=x^{ru+sz}=(2^{-1})^r(2\cdot3^{-1})^s,
```

proving existence and uniqueness in (TB-R6.1). In $\mathscr C_{u,z}$, the
relations make $2$ and $3$ units, force $D=0$, and express $Y$ as the displayed
integer constant modulo $D$. Evaluation at $\alpha$ gives the inverse map,
proving (TB-R6.2).

Under this isomorphism,

```math
\left|\mathscr C_{u,z}/A\mathscr C_{u,z}\right|
=\gcd(D,\widehat A).
```

Each integral resultant Bézout identity reduces in $\mathscr C_{u,z}$ to a
multiple of $A(\alpha)$, so
$H_{\mathrm{diag}}^{\mathrm{Ap}}\mid H_{\mathrm{pair}}^{\mathrm{Ap}}$.
Both divide $D$, proving (TB-R6.3)--(TB-R6.5). Taking capped valuations at
each $p^e\parallel D$ proves (TB-R6.6)--(TB-R6.8).

Every $p\mid D$ is at least $5$. If $u=p^a u_0$, then over $\mathbb F_p$,

```math
Y^u-\frac12
=
\left(Y^{u_0}-\frac12\right)^{p^a},
```

and similarly for $z$, proving (TB-R6.9). Coprimality of $u$ and $z$ makes
at most one distinguished factor ramified. The coprime Hensel factorization
between the distinguished primary factor and the remaining factors gives
(TB-R6.10).

When $p\nmid uz$, both distinguished factors are simple. Their roots agree
with $\alpha_{p^e}$ modulo $p^e$, so, under
$d_p^{\mathrm{Ap}}<e$,

```math
\delta_{2,p}^{\mathrm{diag}}
=
\delta_{3,p}^{\mathrm{diag}}
=
d_p^{\mathrm{Ap}}.
```

If $p\mid u$, the ternary factor is simple and has diagonal length
$d_p^{\mathrm{Ap}}$. The off-primary binary factor evaluates to a $p$-adic
unit at $\alpha_{p^e}$. Since $f_2(\alpha_{p^e})\equiv0\pmod {p^e}$, its
distinguished factor vanishes modulo $p^e$ there. Evaluation consequently
maps the distinguished binary local algebra onto
$\mathbb Z_p/(p^e,A(\widetilde\alpha))$, whose length is
$d_p^{\mathrm{Ap}}$; this defines the nonnegative
$\operatorname{ram}_{2,p}$. The case $p\mid z$ is symmetric. Substitution in
(TB-R6.6) proves (TB-R6.11)--(TB-R6.13). $\square$

**Discussion.** Exact root-label recovery gives
$\mathbb Z[Y]/(F_2,F_3,A)$ and hence only the original endpoint factor
$H_{\mathrm{diag}}^{\mathrm{Ap}}$. Any additional power of the scalar
two-resultant method lies entirely in $H_{\mathrm{off}}^{\mathrm{Ap}}$.

## TB-R7. Exact Legal Split-Root Saturation Witnesses

**Status: Proved by two exact nonzero legal profiles in the common result
context.**

There exist nonzero primitive legal profiles and row primes $p\parallel D$
such that

```math
\boxed{
d_p^{\mathrm{Ap}}(L)=0,
\qquad
s_p^{\mathrm{off}}(L)=1=e.
}
\tag{TB-R7.1}
```

This occurs both with $p\nmid uz$ and with $p\mid z$. Consequently, on the
nonzero primitive legal domain,

```math
\boxed{
p^e\mid
\gcd\!\left(R_2^{\mathrm{Ap}}(L),R_3^{\mathrm{Ap}}(L)\right)
\centernot\Longrightarrow
A_L(\alpha_{p^e})=0\pmod {p^e}.
}
\tag{TB-R7.2}
```

### Unramified Witness

Take

```math
(u,z)=(10,9),
\qquad
D=465239=17\cdot27367,
```

and, in temporal bridge order,

```math
L=(0,0,0,1,2,3,4,5,3,1).
```

Its Apéry polynomial is

```math
A_L(Y)
=
1+Y^8+Y^9+Y^{11}+Y^{17}
+Y^{26}+Y^{32}+Y^{35}+Y^{44}+Y^{53}.
\tag{TB-R7.3}
```

At $p=17$, $\overline\alpha_p=5$, and exact Euclidean reduction in
$\mathbb F_{17}[Y]$ gives

```math
\gcd(A_L,F_2)=Y+5,
\qquad
\gcd(A_L,F_3)=Y^2-Y+8,
\qquad
\gcd(F_2,F_3)=Y-5,
\tag{TB-R7.4}
```

while

```math
A_L(5)=11\ne0\pmod {17}.
\tag{TB-R7.5}
```

Thus both resultant valuations are positive, neither common factor is
distinguished, and $d_{17}^{\mathrm{Ap}}=0$,
$s_{17}^{\mathrm{off}}=1$. Here $17\nmid uz$.

### Ramified Witness

Take

```math
(u,z)=(11,10),
\qquad
D=1920005=5\cdot384001,
```

and

```math
L=(0,0,0,0,0,1,0,1,1,2,1).
```

Its Apéry polynomial is

```math
A_L(Y)
=
1+Y^5+Y^7+Y^8+Y^9+Y^{10}
+Y^{12}+Y^{14}+Y^{15}+Y^{17}+Y^{24}.
\tag{TB-R7.6}
```

At $p=5$, $\overline\alpha_p=2$, and

```math
F_3(Y)
=
-2(Y-2)^5(Y+2)^5
\quad\text{in }\mathbb F_5[Y].
```

Exact Euclidean reduction gives

```math
\gcd(A_L,F_3)=Y+2,
```

```math
\gcd(A_L,F_2)
=
Y^5-2Y^4+Y^3-2Y^2-2Y-2,
\tag{TB-R7.7}
```

whereas

```math
\gcd(F_2,F_3)=Y-2,
\qquad
A_L(2)=4\ne0\pmod5.
\tag{TB-R7.8}
```

Therefore $d_5^{\mathrm{Ap}}=0$ and $s_5^{\mathrm{off}}=1$. Here $5\mid z$,
so the local saturation persists at a ramified row prime.

### Proof

For both rows $z=u-1$, so

```math
a_0=0,\qquad a_t=1\quad(1\le t<u).
```

The displayed temporal profiles have $L_0=0$ and satisfy
$L_{t+1}\le L_t+a_t$, including the cyclic final edge; hence they are legal
and nonzero. Since $\gcd(n,u)=1$, `AOP-R7.2` makes their words primitive.
The canonical residues $r_t=[tz]_u$ give (TB-R7.3) and (TB-R7.6).

The modular gcds and endpoint evaluations are the displayed exact polynomial
identities. The resultant common-factor criterion makes $p$ divide both
resultants, while the endpoint evaluation gives $d_p^{\mathrm{Ap}}=0$.
Because $p\parallel D$, equations (TB-R6.6)--(TB-R6.7) force
$s_p^{\mathrm{off}}=1$. This proves (TB-R7.1)--(TB-R7.2). $\square$

**Discussion.** The witnesses do not disprove
$D\nmid G_{\cap}^{\mathrm{Ap}}(L)$ globally: each fills only one prime
component of its row modulus. They do prove that no prime-by-prime legal
noncontamination theorem can establish that global target.

## TB-R8. Minimal-Layer Sparse Resultant--Parseval Bound

**Status: Proved in the common result context for every nonempty ideal
supported on the ambient minimal layer.**

The minimal elements of $P_{u,z}$ are $\{1,\ldots,z-1\}$. Let

```math
\varnothing\ne X\subseteq\{1,\ldots,z-1\}
```

and write $X$ as the disjoint union of its $c\ge1$ maximal ordinary integer
intervals,

```math
X=[\ell_1,r_1]_{\mathbb Z}\sqcup\cdots\sqcup
[\ell_c,r_c]_{\mathbb Z}.
```

Every such $X$ is an order ideal. Its flat core is

```math
C_X(Y)
:=1+(Y-1)\sum_{g\in X}Y^g
=1+\sum_{i=1}^{c}
\left(Y^{r_i+1}-Y^{\ell_i}\right).
\tag{TB-R8.1}
```

Put

```math
d_X:=\deg C_X=1+\max X\le z<u,
```

```math
\operatorname{SqAv}_u(X)
:=1+\sum_{i=1}^{c}
\left(2^{-2\ell_i/u}+2^{-2(r_i+1)/u}\right).
\tag{TB-R8.2}
```

**Bound Result.** If $X$ lies in the distinguished zero fiber, then

```math
\boxed{
D
\le
2^{d_X}\operatorname{SqAv}_u(X)^{u/2}
<
2^{d_X}(2c+1)^{u/2}.}
\tag{TB-R8.3}
```

Consequently, for $C\in\mathbb Z_{\ge1}$,

```math
\boxed{
D\ge2^z(2C+1)^{u/2}
\Longrightarrow
\text{no zero minimal-layer ideal has at most $C$ ordinary runs}.}
\tag{TB-R8.4}
```

The coarse criterion can be nonvacuous only for $C=1$, where it reads

```math
\boxed{
D\ge2^z3^{u/2}
\Longrightarrow
\text{no one-run minimal-layer zero ideal}.}
\tag{TB-R8.5}
```

For $C\ge2$,

```math
2^z(2C+1)^{u/2}
\ge2^z5^{u/2}
>2^{u+z}
>D,
\tag{TB-R8.6}
```

so (TB-R8.4) is then formally correct but vacuous. The sharper
object-dependent bound (TB-R8.3) remains available for every $c$.

### Proof

Let $\alpha\in\mathbb Z/D\mathbb Z$ be the inverse Knight unit of the common
context. By (TB-C.3) and (TB-C.4), a zero ideal $X$ satisfies

```math
2\alpha^u-1=0,
\qquad
C_X(\alpha)=0
\pmod D.
```

The integral resultant Bezout identity therefore gives

```math
D\mid\operatorname{Res}(2Y^u-1,C_X(Y)).
\tag{TB-R8.7}
```

The resultant is nonzero: $2Y^u-1$ is the reciprocal of the Eisenstein
polynomial $Y^u-2$ and is irreducible over $\mathbb Q$, while
$0<d_X<u$. Put $r:=2^{-1/u}$ and $\omega:=e^{2\pi i/u}$. The roots of
$2Y^u-1$ are $r\omega^k$, so

```math
\left|\operatorname{Res}(2Y^u-1,C_X)\right|
=2^{d_X}\prod_{k=0}^{u-1}|C_X(r\omega^k)|.
\tag{TB-R8.8}
```

Because $d_X<u$, discrete Parseval has no exponent aliasing. The
$2c+1$ nonzero coefficients in (TB-R8.1) have distinct exponents and lie in
$\{1,-1\}$, hence

```math
\frac1u\sum_{k=0}^{u-1}|C_X(r\omega^k)|^2
=\operatorname{SqAv}_u(X).
\tag{TB-R8.9}
```

Geometric mean bounded by quadratic mean gives

```math
\prod_{k=0}^{u-1}|C_X(r\omega^k)|
\le\operatorname{SqAv}_u(X)^{u/2}.
```

Every nonconstant square weight in (TB-R8.2) is strictly below one, so
$\operatorname{SqAv}_u(X)<2c+1$. Combine this with the nonzero divisibility
in (TB-R8.7) and (TB-R8.8) to prove (TB-R8.3). The inequalities
$d_X\le z$ and $c\le C$ prove (TB-R8.4), and (TB-R8.5)--(TB-R8.6) are its
explicit scope split. $\square$

**Discussion.** The theorem is full-$D$ and distinguished-target specific;
it uses neither a proper determinant factor nor an average over target
translates. It excludes sparse ordinary boundaries only inside the ambient
minimal layer and does not transport an arbitrary zero ideal into that
layer.

## Open Boundary

The following remain unproved:

```math
\forall L\ne0\text{ legal},
\qquad C_L(\alpha)\ne0,
```

```math
D\nmid G_{\cap}^{\mathrm{Ap}}(L)
\quad\text{or the stronger}\quad
0<G_{\cap}^{\mathrm{Ap}}(L)<D,
```

The exact remaining resultant content is the global no-complete-split-cover
statement

```math
A_L(\alpha)\ne0\pmod D
\Longrightarrow
\exists p^e\parallel D:
\quad
d_p^{\mathrm{Ap}}(L)+s_p^{\mathrm{off}}(L)<e.
\tag{TB-O.1}
```

`TB-R7` rules out proving this separately at every prime. `TB-R8` supplies
a distinguished-root size obstruction for sparse minimal-layer boundaries,
but no theorem here places a zero ideal in that family. No factorization
after arithmetic specialization, alternate norm separator, legal interval
kernel, global split-cover theorem, or positive-cycle exclusion follows from
`TB-R1`--`TB-R8` alone.

## Source Map

| Result | Sources and dependencies |
|---|---|
| `TB-R1` | `SDP-R18.5`--`SDP-R18.9`; `AOP-R7.2`; direct group-algebra substitution |
| `TB-R2` | finite-poset support argument; rational-Catalan Ferrers connectivity from `SDP-R18.7` |
| `TB-R3` | `RBN-R7`; `CBR-R2`; maximal semimodule $\Delta=\Gamma_{u,z}$; direct resultant product |
| `TB-R4` | Knight relations (TB-C.3); semimodule closure from `SDP-R18.5` |
| `TB-R5` | Apéry identity `SDP-R18.4`--`SDP-R18.9`; reciprocal Eisenstein irreducibility; resultant Bézout identities |
| `TB-R6` | `RE-R4`; `RBN-R3`, `RBN-R5`, and `RBN-R7`; reciprocal binomial quotient; local resultant lengths |
| `TB-R7` | `IA-R2.10`; `AOP-R7.2`; exact modular polynomial identities (TB-R7.3)--(TB-R7.8) |
| `TB-R8` | [IA 16 open-return audit](../../../archive/intake-through-2026-09-09/IA16-open-return-audit.md); `OAC-R19.7`; flat-core identity (TB-C.4); reciprocal Eisenstein irreducibility; resultant Bézout identity; discrete Parseval and GM--QM |
