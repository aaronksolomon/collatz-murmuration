## §8. Integral factorization and orbit recovery

> **Status: Proved.** This section explains the factorization,
> orbit-recovery, and least-period clauses of Manuscript Theorem 3.1 and
> Lemmas 4.1–4.4. For a nonzero legal bridge on a coprime
> positive-denominator row, integer admissibility is equivalent to the unique
> integral factorization of its boundary by $\mathfrak r_{n,u}$. A distinct
> positive quotient then recovers the odd orbit entries. Full support of the
> boundary quotient additionally requires least period.

Section 7 reduced integer admissibility to the congruence

```math
Q_L^\partial(\xi)=0
\quad\text{in }\mathbb Z/D\mathbb Z.
```

A congruence gives a yes-or-no obstruction coordinate, but it does not yet
exhibit the integer object behind that vanishing. The present section lifts
the congruence to a factorization in a finite-rank quotient ring. Two inputs
can be factored by the same transfer polynomial: the signed boundary
$Q_L^\partial$, whose quotient is used for gap estimates, and the positive
profile $\mathcal V_L$, whose quotient contains the orbit.

Retain the fixed coprime row

```math
\gcd(n,u)=1,
\qquad
0<z=n-u<u,
\qquad
D=2^n-3^u>0,
```

and write

```math
\mathcal A=\mathbb Z[X]/(X^u-2),
\qquad
\mathfrak r_{n,u}(X)=2X^z-3.
```

### Multiplication as an integer linear map

Every element of $\mathcal A$ has a unique representative of degree less
than $u$:

```math
b_0+b_1X+\cdots+b_{u-1}X^{u-1}.
```

The relation $X^u=2$ reduces higher powers. For example,
$X^{u+j}=2X^j$. As an additive group, $\mathcal A$ is therefore
$\mathbb Z^u$ with basis $1,X,\ldots,X^{u-1}$.

Multiplication by $\mathfrak r_{n,u}$ is an integer linear map on this
rank-$u$ group:

```math
\mu_{\mathfrak r}:\mathcal A\longrightarrow\mathcal A,
\qquad
B\longmapsto\mathfrak r_{n,u}B.
```

In the displayed basis, reduction by $X^u=2$ turns this operation into a
$u\times u$ integer matrix. Solving

```math
Q=\mathfrak r_{n,u}B
\quad\text{in }\mathcal A
```

is thus an ordinary integer linear system. A nonzero determinant makes the
solution unique over $\mathbb Q$, but integrality remains a separate
condition: the vector $Q$ must lie in the image lattice of
$\mu_{\mathfrak r}$.

The row $(n,u,z)=(5,3,2)$ gives a small exact model. In
$\mathbb Z[X]/(X^3-2)$, let

```math
B=b_0+b_1X+b_2X^2,
\qquad
\mathfrak r_{5,3}=2X^2-3.
```

Reducing $X^3$ to $2$ and $X^4$ to $2X$ gives

```math
\mathfrak r_{5,3}B
=
(-3b_0+4b_1)
+
(-3b_1+4b_2)X
+
(2b_0-3b_2)X^2.
```

Thus multiplication is represented by

```math
\begin{pmatrix}
-3&4&0\\
0&-3&4\\
2&0&-3
\end{pmatrix},
```

whose determinant is $5=2^5-3^3$. The map is injective, but its image has
index $5$ in $\mathbb Z^3$: precisely one residue-class obstruction
remains. The general resultant calculation is the $u$-dimensional version
of this concrete matrix.

The determinant of this particular multiplication map is the resultant

```math
\operatorname{Res}(X^u-2,2X^z-3).
```

In this setting, “resultant” is not an additional abstract object: it is the
determinant of the integer matrix just described. Over a field it can also
be computed by evaluating the second polynomial at all roots of the first.
If $\alpha^u=2$, coprimality of $u$ and $z$ means that
$\alpha\mapsto\alpha^z$ permutes the $u$ roots after their $u$-th
powers are fixed. Hence

```math
\begin{aligned}
\det\mu_{\mathfrak r}
&=
\prod_{\eta^u=2^z}(2\eta-3)\\
&=
(-1)^u2^u
\left(\left(\frac32\right)^u-2^z\right)\\
&=
(-1)^u(3^u-2^{u+z})
=\pm D.
\end{aligned}
```

The nonzero determinant proves that multiplication by
$\mathfrak r_{n,u}$ is injective. Its absolute value also gives the index
of the image lattice, so

```math
\mathcal A/\mathfrak r_{n,u}\mathcal A
```

has exactly $D$ elements.

The root product is a convenient determinant calculation, not an assertion
that the integral quotient ring has been replaced by complex roots. The
matrix, its image lattice, and the quotient remain integral throughout.
Likewise, knowing only that the index is $D$ would not identify the quotient
with a particular cyclic group; that identification comes from evaluation.

### Evaluation identifies the missing congruence

The distinguished unit $\xi\in\mathbb Z/D\mathbb Z$ satisfies

```math
\xi^u=2,
\qquad
\xi^n=3.
```

Substitution $X\mapsto\xi$ respects the defining relation of
$\mathcal A$. It also kills the transfer polynomial, because

```math
2\xi^z
=
\xi^u\xi^z
=
\xi^n
=3.
```

Evaluation therefore induces a ring homomorphism

```math
\mathcal A/\mathfrak r_{n,u}\mathcal A
\longrightarrow
\mathbb Z/D\mathbb Z.
```

It is onto because constant polynomials supply every residue class. Its
source and target both have $D$ elements, so it is an isomorphism. This
adds the fact that a determinant alone would not provide: it identifies the
specific scalar coordinate on the finite quotient.

Consequently, for every $Q\in\mathbb Z[X]_{<u}$,

```math
Q(\xi)=0
\quad\Longleftrightarrow\quad
\exists!\,B_Q\in\mathbb Z[X]_{<u}:
\quad
Q=\mathfrak r_{n,u}B_Q
\text{ in }\mathcal A.
```

Existence is the kernel statement. Uniqueness follows from injectivity of
$\mu_{\mathfrak r}$.

In the $u=3$ model above, the same statement says that the index-five image
is exactly the kernel of evaluation at the distinguished residue
$\xi\in\mathbb Z/5\mathbb Z$. The determinant measures how many cosets
there are, while evaluation names those cosets. Here
$2u-n=1$, so

```math
\xi=2^2 3^{-1}\equiv3\pmod5,
\qquad
\xi^3\equiv2,
\qquad
\xi^5\equiv3.
```

For the simplest input $B=1$, one has
$Q=\mathfrak r_{5,3}=2X^2-3$, and indeed
$Q(3)=15\equiv0\pmod5$. More generally, the three coefficient equations
in the displayed matrix have an integral solution exactly when the
corresponding polynomial vanishes at $3$ modulo $5$. This input isolates the
factorization map; it is not being asserted to be a bridge boundary.

### The explicit cofactor

The quotient can be recovered without solving a new linear system for each
input. Set

```math
W(X)=
\sum_{k=0}^{u-1}
3^{u-1-k}(2X^z)^k.
```

This is the finite geometric identity

```math
(A-B)
\sum_{k=0}^{u-1}B^{u-1-k}A^k
=A^u-B^u
```

with $A=2X^z$ and $B=3$. Thus

```math
\begin{aligned}
\mathfrak r_{n,u}W
&=(2X^z)^u-3^u\\
&=2^u(X^u)^z-3^u\\
&=2^{u+z}-3^u\\
&=D
\qquad\text{in }\mathcal A.
\end{aligned}
```

If $Q=\mathfrak r_{n,u}B_Q$, multiplication by $W$ gives the exact
integer formula

```math
DB_Q=[QW]_{X^u=2}.
```

The brackets mean: multiply in $\mathbb Z[X]$, then reduce every power
$X^u$ to $2$ until the degree is below $u$. Divisibility by $D$ is
coefficientwise and exact when $Q(\xi)=0$. Formally, $W/D$ is the
rational inverse of multiplication by $\mathfrak r_{n,u}$; admissibility
is what makes that inverse integral on the chosen input.

### Two quotients with different jobs

For an integer-admissible bridge, the boundary character gives
$Q_L^\partial(\xi)=0$. The preceding result supplies the unique boundary
quotient

```math
Q_L^\partial
=
\mathfrak r_{n,u}B_{Q_L^\partial}
\quad\text{in }\mathcal A.
```

The coefficients of $Q_L^\partial$ are signed jumps, and no positivity is
asserted for $B_{Q_L^\partial}$. Its later use depends instead on its
coefficient recurrence and, under least period, its full support.

The second input is the positive dyadic profile

```math
\mathcal V_L(X)
=
\sum_{r=0}^{u-1}2^{M-H_r}X^{u-1-r}.
```

Section 7 proved, in $\mathcal A$,

```math
Q_L^\partial=(X-1)\mathcal V_L.
```

After evaluation at $\xi$, the factor $\xi-1$ is a unit modulo $D$.
Boundary admissibility therefore also gives
$\mathcal V_L(\xi)=0$, and hence a distinct quotient

```math
\mathcal V_L
=
\mathfrak r_{n,u}B_{\mathcal V_L}.
```

This quotient is coefficientwise positive. Indeed,

```math
DB_{\mathcal V_L}
=[\mathcal V_LW]_{X^u=2}.
```

The coefficients of $\mathcal V_L$ are positive. In $W$, the exponents
$kz\bmod u$ visit every residue because $\gcd(u,z)=1$, and every
reduction by $X^u=2$ introduces another positive factor of $2$. Every
coefficient of the reduced product is therefore positive, and $D>0$.
The quotient is also primitive: a common divisor of its coefficients would
divide all coefficients of $\mathcal V_L$, whose minimum coefficient is
$1$.

The notation must retain the inputs:
$B_{Q_L^\partial}$ is the signed boundary quotient;
$B_{\mathcal V_L}$ is the positive profile quotient. They are related but
not interchangeable. Under the additional least-period hypothesis,

```math
B_{Q_L^\partial}
=(X-1)B_{\mathcal V_L}
\quad\text{in }\mathcal A,
\qquad
\#\operatorname{supp}B_{Q_L^\partial}=u.
```

Least period is needed for the full-support conclusion, not for the
existence of either quotient.

The full-support assertion is stronger than positivity of
$B_{\mathcal V_L}$. If its reverse residue coefficients are denoted
$U_r$, multiplication by $X-1$ gives the interior coefficients of
$B_{Q_L^\partial}$ as $U_r-U_{r-1}$, with the analogous twisted closing
coefficient. An interior difference could vanish only if both its
$2$-power factor and its normalized odd orbit value agreed at two distinct
phases. Under least period, distinct phases cannot carry the same orbit
value in that way. At the closing site, the two terms have unequal
$2$-adic valuations and cannot cancel. This is why every coefficient of
the boundary quotient is nonzero, even though its signs are unrestricted.

![The positive profile and its boundary pass through the same cofactor inverse but produce quotients with different conclusions.](../figures/fig08_repayment_circuit.png)

*Figure 8. The upper lane produces the positive quotient used for orbit
recovery. The lower lane produces the signed quotient used for gap packing.
Multiplication by $W$, reduction by $X^u=2$, and exact division by $D$
are common to both lanes.*

### Valuation and the $p$-adic viewpoint

Orbit recovery uses the exponent of $2$ dividing an ordinary integer. For
a prime $p$ and nonzero integer $m$, unique prime factorization gives

```math
m=p^{v_p(m)}a,
\qquad
p\nmid a.
```

The integer $v_p(m)$ is the $p$-adic valuation. For example,
$v_2(12)=2$, while $v_2(7)=0$. Extend it to nonzero rationals by

```math
v_p(a/b)=v_p(a)-v_p(b),
```

and set $v_p(0)=+\infty$. Its two basic laws are

```math
v_p(xy)=v_p(x)+v_p(y),
\qquad
v_p(x+y)\ge\min\{v_p(x),v_p(y)\}.
```

When the two valuations on the right are unequal, equality holds in the
second formula: the term with fewer factors of $p$ cannot be cancelled by
one divisible by a strictly higher power.

For instance, $v_2(8)=3$, $v_2(12)=2$, and
$v_2(8+12)=v_2(20)=2$, the smaller of the two input valuations. When the
valuations are equal, cancellation can raise the result:
$v_2(4+4)=v_2(8)=3>2$. The orbit-recovery proof is arranged so that the
unequal case applies at every step.

The associated absolute value is

```math
|x|_p=p^{-v_p(x)},
\qquad
|0|_p=0.
```

It reverses the usual intuition about size. Two integers are $p$-adically
close when their difference is divisible by a large power of $p$. For
example, the compatible residues

```math
1,\ 3,\ 7,\ 15,\ldots,\ 2^k-1
```

approach $-1$ in the $2$-adic metric because their difference from
$-1$ is $2^k$, whose $2$-adic absolute value is $2^{-k}$.
A compatible system of residues modulo $p,p^2,p^3,\ldots$ defines a
$p$-adic integer, an element of $\mathbb Z_p$. A general $p$-adic number
may have a finite negative valuation; it can be written as $p^{-m}$ times
a $p$-adic integer. This larger number system is useful background for the
language of depth and carries. The theorem below does not require
calculations in the $2$-adic numbers: all its coefficients are ordinary
integers, and only the elementary valuation $v_2$ is used.

Compatibility means that the residue chosen modulo $p^{k+1}$ reduces to
the earlier choice modulo $p^k$. In the example,
$2^{k+1}-1\equiv2^k-1\pmod{2^k}$. Completing $\mathbb Q$ for this
notion of distance produces $\mathbb Q_p$, just as completing
$\mathbb Q$ for the usual absolute value produces $\mathbb R$, but with
the non-Archimedean triangle inequality

```math
|x+y|_p\le\max\{|x|_p,|y|_p\}.
```

The sequence above happens to represent the ordinary rational number
$-1$; a general compatible system need not represent any rational number,
and convergence in the usual real metric is irrelevant.

The familiar notation can therefore be read conservatively in what follows.
Saying that $\eta_t$ has $2$-adic depth $k$ means exactly that $2^k$
divides $\eta_t$ and $2^{k+1}$ does not. No infinite expansion or
completion is invoked by the proof.

![Integers arranged by the exact power of two dividing them, with the orbit-recovery rescaling shown at one depth.](../figures/fig_2adic_depth.png)

*Supplementary valuation diagram. Dividing by $2^{M-L_t}$ reaches the odd
layer only when the valuation is exactly $M-L_t$. A lower bound would
establish integrality but could leave an additional factor of $2$. The
highlighted row is schematic, not data from Example 3.6.*

### Recovering the odd orbit

Write

```math
B_{\mathcal V_L}(X)
=
\sum_{e=0}^{u-1}b_eX^e,
\qquad
\eta_t=b_{u-1-r_t}.
```

The reverse exponent $u-1-r_t$ matches the indexing of
$\mathcal V_L$. Comparing the coefficient of that exponent in

```math
\mathcal V_L=(2X^z-3)B_{\mathcal V_L}
```

gives

```math
2^{1+a_t}\eta_{t+1}-3\eta_t
=
2^{M-L_t}.
```

The factor $2^{a_t}$ records whether adding $z$ crosses the relation
$X^u=2$ during that temporal step.

Choose $t_0$ with $L_{t_0}=M$. The right side is then $1$, while the
first term on the left is even. Hence $\eta_{t_0}$ is odd:

```math
v_2(\eta_{t_0})=0=M-L_{t_0}.
```

Now move backward around the cycle. If
$v_2(\eta_{t+1})=M-L_{t+1}$, legality gives

```math
v_2\!\left(2^{1+a_t}\eta_{t+1}\right)
=
1+a_t+M-L_{t+1}
\ge
M-L_t+1.
```

In the coefficient recurrence, this term is divisible by a strictly higher
power of $2$ than $2^{M-L_t}$. The unequal-valuation rule therefore
forces

```math
v_2(\eta_t)=M-L_t.
```

Backward induction reaches every temporal index. Since
$B_{\mathcal V_L}$ is positive, the normalized values

```math
x_t=\frac{\eta_t}{2^{M-L_t}}
```

are positive integers. The valuation equality—not merely divisibility by
$2^{M-L_t}$—makes each $x_t$ odd.

Substitution into the coefficient recurrence gives

```math
2^{1+a_t+L_t-L_{t+1}}x_{t+1}-3x_t=1.
```

The actual zero gap is

```math
\gamma_t=a_t+L_t-L_{t+1},
```

so the recovered entries satisfy

```math
2^{\gamma_t+1}x_{t+1}-3x_t=1
\qquad(t\bmod u).
```

These are precisely the odd-to-odd Collatz relations, with
$\gamma_t$ intervening halving steps after odd phase $t$. The positive
odd values $x_t$, together with those forced even steps, reconstruct the
unique positive integral orbit realizing the rooted word.

This conclusion applies only to integer-admissible bridges. In particular,
the nonadmissible bridge of Example 3.6 has no integral quotients or recovered
orbit of the kind asserted here. The next section uses the other quotient,
$B_{Q_L^\partial}$, under least period: its absence of zero coefficients
turns gaps in the boundary into quantitative divisibility.
