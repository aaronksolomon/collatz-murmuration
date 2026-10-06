## §12. Inner–outer Green factorization

> **Status: Proved.** RT-R3 proves the inner and outer cofactor identities,
> the equation $hW=D$, the exact integral quotient criterion, and the outer
> sheet circuit for every positive-$D$ row.

### A geometric cofactor

Retain the notation

```math
d=\gcd(n,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
\qquad
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
```

choose $c,k\in\mathbb Z$ with $cu_0+kz_0=1$, and work in

```math
\mathscr K_d
=
\mathbb Z[S,S^{-1},Y]
\big/
(S^d-1,\;Y^{u_0}-2S^k).
```

Write

```math
h=2S^cY^{z_0}-3,
\qquad
D=\mathsf U^d-\mathsf V^d.
```

For commuting elements $A,B$ in any ring, the finite geometric-series
identity is

```math
(A-B)
\sum_{j=0}^{m-1}
B^{m-1-j}A^j
=
A^m-B^m.
```

Every intermediate term cancels. The sum is therefore an exact cofactor of
$A-B$: multiplying by the original difference produces a difference of
powers. RT-R3 applies this identity twice, first around one reduced block
and then around the sheet circuit.

The term *cofactor* is being used in the same operational sense as the
adjugate of an integer matrix. If a matrix $M$ has nonzero determinant, its
adjugate satisfies

```math
M\,\operatorname{adj}(M)
=
\det(M)\operatorname{id}.
```

The adjugate is integral even though the inverse
$M^{-1}=\operatorname{adj}(M)/\det(M)$ is generally only rational. The
element $W$ below plays this scaled-inverse role for multiplication by $h$.
Its factorization records why the numerator itself separates into an inner
and an outer cyclic contribution. This is a notation reset: the total RT
Green cofactor $W=W_{\mathrm{in}}W_{\mathrm{out}}$ is not Part II's
polynomial cofactor $W(X)$, although both satisfy a scaled-inverse identity.

### Closing one reduced block

Put

```math
A:=2S^cY^{z_0}
```

locally, so that $h=A-3$, and define

```math
W_{\mathrm{in}}
:=
\sum_{j=0}^{u_0-1}
3^{u_0-1-j}A^j.
```

The geometric identity gives

```math
hW_{\mathrm{in}}=A^{u_0}-3^{u_0}.
```

The twisted relation and the Bézout identity now determine the first term:

```math
\begin{aligned}
A^{u_0}
&=
2^{u_0}S^{cu_0}Y^{z_0u_0}\\
&=
2^{u_0}S^{cu_0}(Y^{u_0})^{z_0}\\
&=
2^{u_0+z_0}S^{cu_0+kz_0}\\
&=
2^{n_0}S
=
\mathsf US.
\end{aligned}
```

Since $3^{u_0}=\mathsf V$,

```math
\boxed{
hW_{\mathrm{in}}
=
\mathsf US-\mathsf V.
}
```

The inner cofactor has eliminated the $Y$-motion through one reduced block,
but it has not yet closed the sheets. Its output is the outer transfer
element $\mathsf US-\mathsf V$.

The exponent calculation is the algebraic content of “one reduced-block
closure.” The $u_0$ factors of $2$ come from the leading coefficient in
$A^{u_0}$, the further $z_0$ factors come from reducing
$Y^{z_0u_0}$, and the accumulated sheet exponent is
$cu_0+kz_0=1$. What remains is therefore one forward sheet shift weighted
by the full reduced dyadic multiplier $\mathsf U$, opposed to the reduced
ternary multiplier $\mathsf V$.

### Closing the sheet circuit

Apply the same identity with $A=\mathsf US$, $B=\mathsf V$, and $m=d$.
Define

```math
W_{\mathrm{out}}
:=
\sum_{\ell=0}^{d-1}
(\mathsf US)^\ell
\mathsf V^{d-1-\ell}.
```

Then

```math
\begin{aligned}
(\mathsf US-\mathsf V)W_{\mathrm{out}}
&=
(\mathsf US)^d-\mathsf V^d\\
&=
\mathsf U^dS^d-\mathsf V^d\\
&=
\mathsf U^d-\mathsf V^d\\
&=
D.
\end{aligned}
```

With

```math
W:=W_{\mathrm{in}}W_{\mathrm{out}},
```

the two closures combine to give

```math
\boxed{hW=D.}
```

The order of the construction is structural. $W_{\mathrm{in}}$ closes the
$u_0$ reduced positions and leaves a sheet-edge operator;
$W_{\mathrm{out}}$ then closes the $d$ sheets and leaves the scalar row
determinant.

![One reduced-position circuit followed by the outer sheet circuit in the RT-R3 factorization.](../figures/fig_inner_outer_repayment.png)

*Figure 12. The inner geometric cofactor changes $h$ into
$\mathsf US-\mathsf V$ after one reduced block. The outer cofactor changes
that sheet transfer into $D$ after one circuit through the sheets. The
product is the integral numerator $W$ in the identity $hW=D$.*

### What “Green inverse” means here

Multiplication by $h$ is the forward transfer operator

```math
m_h:\mathscr K_d\longrightarrow\mathscr K_d.
```

A Green operator is simply an operator that sends a source to the response
solving this inhomogeneous transfer equation. No analytic theory of
differential equations is being imported. Since the ring is commutative,

```math
m_hm_W=m_Wm_h=D\,\operatorname{id}.
```

After extending scalars to $\mathbb Q$, division by $D$ is allowed and

```math
\boxed{
(m_h\otimes\mathbb Q)^{-1}
=
\frac1D\,m_W.
}
```

The integral element $W$ is therefore a Green *numerator* or cofactor. It is
not asserted to be a unit of $\mathscr K_d$, and $W/D$ is generally not an
element of the integral ring. When $D>1$, $h$ has the nonzero finite
cokernel $\mathscr K_d/h\mathscr K_d\cong\mathbb Z/D\mathbb Z$, so
multiplication by $h$ cannot already be invertible over $\mathbb Z$. The
edge case $D=1$ is consistent with the formula: then $hW=1$, so the
cofactor is an integral inverse.

The adjective “Green” refers to the direction of use. Given a source $V$,
the rational response is $(m_W/D)V$. The identity does not claim that the
coordinates of this response are positive, local, or integral. Those are
separate properties of a particular source and are exactly what the
divisibility criterion must decide.

### Rational inversion and integral repayment

Let $U,V\in\mathscr K_d$; here these are ring elements, while
$\mathsf U,\mathsf V$ remain the reduced dyadic and ternary scalars. If
$hU=V$, then

```math
WV=WhU=DU.
```

Thus $WV$ must belong to $D\mathscr K_d$. Conversely, suppose
$WV=DZ$ for some integral $Z$. Multiplying by $h$ gives

```math
DV=hWV=D\,hZ.
```

The abelian group underlying $\mathscr K_d$ is free and hence
torsion-free, so multiplication by the nonzero integer $D$ can be
cancelled. Therefore $V=hZ$. This proves the exact criterion

```math
\boxed{
hU=V
\text{ for some }U\in\mathscr K_d
\quad\Longleftrightarrow\quad
WV\in D\mathscr K_d,
}
```

and whenever it holds the unique quotient is

```math
U=\frac{WV}{D}.
```

Uniqueness follows from the same torsion-free argument: if $hU=hU'$, then
$D(U-U')=W h(U-U')=0$, hence $U=U'$.

This last expression is not informal rational division. Membership
$WV\in D\mathscr K_d$ is precisely what certifies that the displayed
quotient has integral coefficients.

In the standard basis,

```math
WV
=
\sum_{\sigma=0}^{d-1}
\sum_{r=0}^{u_0-1}
c_{\sigma,r}S^\sigma Y^r.
```

Then

```math
WV\in D\mathscr K_d
\quad\Longleftrightarrow\quad
D\mid c_{\sigma,r}
\text{ for every }(\sigma,r).
```

The test is coefficientwise because the monomials
$S^\sigma Y^r$ form an integral basis. It is unchanged by a unimodular
change of integral basis: such a change carries $D\mathbb Z^u$ onto itself.
It is not legitimate to replace this check by coordinatewise divisibility
in a rational or complex character basis, whose change-of-basis matrix need
not be unimodular.

Equivalently, $D\mathscr K_d$ is an index-$D^u$ sublattice of the underlying
rank-$u$ coefficient lattice. The condition $WV\in D\mathscr K_d$ asks
whether the Green numerator lands in that specific sublattice. It is
stronger than saying that a scalar evaluation of $WV$ is divisible by $D$
unless a proved quotient isomorphism has already shown that the evaluation
is a complete class coordinate.

### The outer circuit in coefficients

The two-stage factorization can also be read as a cyclic system. Write

```math
U=\sum_{\sigma=0}^{d-1}U_\sigma(Y)S^\sigma,
\qquad
W_{\mathrm{in}}V
=
\sum_{\sigma=0}^{d-1}Q_\sigma(Y)S^\sigma.
```

Multiplying $hU=V$ by $W_{\mathrm{in}}$ gives

```math
(\mathsf US-\mathsf V)U=W_{\mathrm{in}}V.
```

Comparison of the coefficient of $S^\sigma$ yields

```math
\boxed{
\mathsf U U_{\sigma-1}
-
\mathsf V U_\sigma
=
Q_\sigma,
\qquad
\sigma\pmod d.
}
```

This is the outer sheet transfer circuit. RT-R1 gives its determinant $D$
up to the orientation sign and its Smith form
$\operatorname{diag}(1,\ldots,1,D)$. The same cyclic obstruction therefore
appears in the factored inverse and in the integral transfer operator.

The coefficient equation also clarifies the two scales without using
characters. Each $Q_\sigma(Y)$ is what remains of the source after the inner
cofactor has traversed the reduced positions. The recurrence then transports
those reduced-block outputs between adjacent sheets. Closing the last
equation back to the first is what introduces
$\mathsf U^d-\mathsf V^d=D$. No assumption that the $Q_\sigma$ are equal is
made; heterogeneous sheet data are part of the circuit.

### The coprime specialization

When $d=1$, the relation $S=1$ removes the sheet coordinate,
$u_0=u$, $z_0=z$, and

```math
W_{\mathrm{out}}=1.
```

The inner identity becomes the familiar one-scale formula

```math
(2Y^z-3)
\sum_{j=0}^{u-1}
3^{u-1-j}(2Y^z)^j
=
2^n-3^u
=
D.
```

What collapses is the outer sheet stage, not the need for the integral
divisibility test. For $d>1$, that additional stage is exactly the
information lost by folding directly to the reduced residue traversal.

In particular, the $d=1$ formula is not obtained by selecting the trivial
complex character from a larger system. It is the integral specialization
of the ring itself: there is only one sheet, $S=1$, and the outer geometric
sum contains one term. This distinction keeps scalar extension separate
from a change in the row’s gcd.

### Check on row $(6,2)$

For $(n,u)=(6,2)$, §11 found

```math
\mathscr K_2\cong\mathbb Z[S]/(S^2-1),
\qquad
h=8S-3,
\qquad
D=55.
```

Here $u_0=1$, so

```math
W_{\mathrm{in}}=1,
\qquad
W_{\mathrm{out}}=3+8S,
\qquad
W=3+8S.
```

The factorization is visible without any omitted terms:

```math
(8S-3)(8S+3)
=
64S^2-9
=
55.
```

For a general source $V=a+bS$,

```math
WV
=
(3a+8b)+(8a+3b)S.
```

Therefore $hU=V$ has an integral solution exactly when both displayed
coefficients are divisible by $55$, and then

```math
U
=
\frac{3a+8b}{55}
+
\frac{8a+3b}{55}S.
```

Although the test is written in two coordinates, it represents the single
cyclic obstruction found from the Smith form. Indeed, if
$c_0=3a+8b$ and $c_1=8a+3b$, then

```math
3c_1-8c_0=-55b,
\qquad
3c_0-8c_1=-55a.
```

Since $3$ is invertible modulo $55$, divisibility of $c_0$ by $55$ forces
divisibility of $c_1$, and conversely. The coefficientwise form is still the
right integral statement; the relation between the two congruences reflects
the cyclic cokernel rather than two independent tests.

For example,

```math
V=5(1+S)
\quad\Longrightarrow\quad
WV=55(1+S),
```

so $U=1+S$ and indeed $h(1+S)=5(1+S)$. By contrast, $V=1$ gives
$WV=3+8S$, so no integral quotient exists.

The rational response to that last source still exists:

```math
(m_h\otimes\mathbb Q)^{-1}(1)
=
\frac{3+8S}{55}.
```

Its denominator is not a defect in the formula; it is the exact witness that
$1$ does not lie in the integral image of $m_h$. The first source lands in
$55\mathscr K_2$ after multiplication by $W$, whereas the second does not.
This is the rational-versus-integral distinction in its smallest sheeted
form.

RT-R3 is an exact statement about the full integral ring on every
positive-$D$ row. It does not assert that an arbitrary source is a legal
bridge representative, nor does rational inversion preserve positivity or
support. Section 13 next applies the same transfer to the two coupled signed
boundaries.
