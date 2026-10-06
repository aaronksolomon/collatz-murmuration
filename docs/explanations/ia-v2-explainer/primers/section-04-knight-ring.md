## §4. The Knight toric ring

> **Status: Proved.** RE-R4. For every coprime positive-$D$ row, evaluation at
> the Knight unit gives the stated quotient-ring isomorphism and exact ideal
> membership criterion.

### Why introduce a ring coordinate

The monodromy extension in §3 reduced the obstruction to one residue
$\rho(w)\bmod D$, but it did not retain the positions from which the terms of
$\rho(w)$ came. The bridge construction will encode those positions as
monomials. Before introducing that encoding, it is useful to establish the
ring in which the monomials satisfy the same two power relations as the
Collatz row:

```math
Y^u=2,
\qquad
Y^n=3.
```

The ring is a finite arithmetic quotient, not a geometric space, and no
background in toric geometry is needed. The word “toric” refers only to the
two monomial relations.

### One polynomial relation

Begin with the ordinary quotient

```math
\mathbb Z[Y]/(Y^u-2).
```

The notation $(Y^u-2)$ means the ideal of all polynomial multiples of
$Y^u-2$. Two polynomials define the same class when their difference is such
a multiple. Since the relation is monic, every class has a unique
representative of degree less than $u$:

```math
c_0+c_1Y+\cdots+c_{u-1}Y^{u-1}.
```

For $u=3$, multiplication by $Y$ illustrates the reduction:

```math
Y(c_0+c_1Y+c_2Y^2)
=
2c_2+c_0Y+c_1Y^2.
```

The last coefficient wraps to the constant position and is multiplied by
$2$. This is not a cyclic permutation of coefficients. The relation changes
the coefficient at the boundary.

In this ordinary polynomial quotient, $Y$ is not assumed to be invertible.
The equation $Y^3=2$ does not authorize division by $2$ inside
$\mathbb Z[Y]/(Y^3-2)$. Writing $Y^{-1}=Y^2/2$ there would introduce an
operation that the integral coefficient ring does not contain.

### Laurent polynomials and ideals

A **Laurent polynomial** is a finite sum

```math
Q(Y)=\sum_{s=p}^q c_sY^s,
\qquad
c_s\in\mathbb Z,
\qquad
p,q\in\mathbb Z,
```

in which negative exponents are permitted. The ring
$\mathbb Z[Y,Y^{-1}]$ includes $Y^{-1}$ by definition, so $Y$ is a unit.
This is the correct ambient ring for the lifted-height section in §5, whose
exponents need not all be nonnegative.

For two Laurent polynomials $f$ and $g$, the ideal $(f,g)$ consists of all
combinations

```math
A(Y)f(Y)+B(Y)g(Y),
\qquad
A,B\in\mathbb Z[Y,Y^{-1}].
```

Quotienting by $(f,g)$ declares both $f$ and $g$ equal to zero, together with
every algebraic consequence obtained by adding Laurent multiples of them.
Accordingly,

```math
\mathscr K_{n,u}
:=
\mathbb Z[Y,Y^{-1}]
\big/
(Y^u-2,Y^n-3)
```

is the **Knight toric ring**.

An equation such as $Y^u=2$ in this section is an equality of classes in the
quotient. It is not an identity between Laurent polynomials in the source
ring. Equivalently, the difference $Y^u-2$ belongs to the defining ideal.
This distinction is what later allows a quotient identity to be converted
back into an explicit ideal representation.

Because $Y$ is a unit in the Laurent ring, the relations make both
$2=Y^u$ and $3=Y^n$ units in the quotient. Their inverses are supplied by
negative powers of $Y$; they are not introduced by informal division in the
ordinary polynomial quotient.

The two relations play different roles. With only $Y^u=2$, the Laurent
quotient contains inverses of all powers of $2$ and does not collapse to a
finite set of integer residues. The second relation supplies another
description of a power of the same unit. Comparing the two descriptions
creates the integer relation $D=0$. Coprimality then expresses $Y$ itself in
terms of the constant units $2$ and $3$. Finiteness comes from this complete
sequence, not from the first normal-form reduction alone.

### The first collapse: integers modulo $D$

The two power relations already force an integer relation. In
$\mathscr K_{n,u}$,

```math
(Y^u)^n=(Y^n)^u,
```

and hence

```math
2^n=3^u.
```

Thus

```math
D=2^n-3^u
```

is zero in the quotient. The map from the integers into
$\mathscr K_{n,u}$ therefore factors through $\mathbb Z/D\mathbb Z$.

This observation determines the characteristic of the quotient, but it does
not yet show that every Laurent polynomial reduces to a constant. That is
where coprimality enters.

Assume

```math
\gcd(n,u)=1.
```

Bézout’s identity supplies integers $q_{\mathrm K},k_{\mathrm K}$ such that

```math
q_{\mathrm K}u-k_{\mathrm K}n=1.
```

Using the two relations and the fact that $2$ and $3$ are units,

```math
Y
=
Y^{q_{\mathrm K}u-k_{\mathrm K}n}
=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}.
```

The right-hand side is a constant unit. Every positive or negative power of
$Y$ is therefore a constant as well. This proves that the natural map

```math
\mathbb Z/D\mathbb Z
\longrightarrow
\mathscr K_{n,u}
```

is surjective.

The Knight unit does not depend on the chosen Bézout pair. Every other
solution has the form

```math
q_{\mathrm K}'=q_{\mathrm K}+tn,
\qquad
k_{\mathrm K}'=k_{\mathrm K}+tu.
```

The corresponding residue is multiplied by

```math
\left(2^n3^{-u}\right)^t\equiv1\pmod D,
```

so it gives the same $\gamma$. The construction is attached to the row, not
to an arbitrary choice made while applying Bézout’s identity.

If $\gcd(n,u)>1$, Bézout cannot produce exponent $1$ from $u$ and $n$.
Then a residual sheet coordinate survives. Part III is devoted to that
case.

### Evaluation at the Knight unit

The same Bézout expression defines a distinguished residue modulo $D$:

```math
\gamma
:=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}
\pmod D.
```

The inverse powers are legitimate because $D$ is coprime to both $2$ and
$3$. Indeed, $D$ is odd, and $D\not\equiv0\pmod3$.

The residue $\gamma$ satisfies

```math
\gamma^u\equiv2\pmod D,
\qquad
\gamma^n\equiv3\pmod D.
```

One way to verify the first identity is to use
$q_{\mathrm K}u=1+k_{\mathrm K}n$:

```math
\gamma^u
=
2^{q_{\mathrm K}u}3^{-k_{\mathrm K}u}
=
2(2^n)^{k_{\mathrm K}}(3^u)^{-k_{\mathrm K}}
\equiv2\pmod D.
```

The second identity follows in the same way. Evaluation

```math
Q(Y)\longmapsto Q(\gamma)\pmod D
```

therefore sends both defining relations to zero and descends to a
homomorphism

```math
\operatorname{ev}_\gamma:
\mathscr K_{n,u}
\longrightarrow
\mathbb Z/D\mathbb Z.
```

It is inverse to the natural map from $\mathbb Z/D\mathbb Z$ found above.
Consequently,

```math
\boxed{
\mathscr K_{n,u}
\cong
\mathbb Z/D\mathbb Z.}
```

The target is a residue ring. It need not be a field because $D$ need not be
prime. The argument uses only that $\gamma$, $2$, and $3$ are units in that
ring.

Here a unit modulo $D$ means a residue with a multiplicative inverse. An
integer $a$ is a unit in $\mathbb Z/D\mathbb Z$ exactly when
$\gcd(a,D)=1$: Bézout gives integers $r,s$ with
$ra+sD=1$, and hence $ra\equiv1\pmod D$. This elementary fact is what makes
$3^{-k_{\mathrm K}}$ and all negative powers of $\gamma$ well-defined even
when $D$ is composite.

It is also worth separating this quotient from a common-root calculation
over $\mathbb C$. The equations $Y^u=2$ and $Y^n=3$ generally have no common
complex solution when $D\ne0$. The quotient survives because it forces the
integer $D$ to vanish. Its solutions are arithmetic residues modulo $D$, not
complex intersection points.

### Kernels and the ideal membership test

Choose any integer representative $\widetilde\gamma$ of the residue
$\gamma$. Evaluation of Laurent polynomials modulo $D$ has kernel

```math
(D,Y-\widetilde\gamma).
```

The two-relation quotient has just been shown to be the same ring with the
same evaluation map. The first isomorphism theorem therefore identifies the
kernels:

```math
\boxed{
(Y^u-2,Y^n-3)
=
(D,Y-\widetilde\gamma)
\quad\text{in }\mathbb Z[Y,Y^{-1}].}
```

Operationally, a Laurent polynomial $Q$ represents zero in the Knight ring
exactly when any—and hence every—one of the following holds:

```math
Q(\gamma)\equiv0\pmod D,
```

```math
Q\in(Y^u-2,Y^n-3),
```

or

```math
Q
=
A(Y)(Y^u-2)+B(Y)(Y^n-3)
```

for Laurent polynomials $A$ and $B$. This is the exact ideal membership
criterion used later. Evaluation is not a heuristic test at a convenient
point; on a coprime row it is an isomorphism of the complete quotient.

The kernel statement can be unpacked without assuming a general theorem
about ideals. Reduction modulo $(D,Y-\widetilde\gamma)$ first reduces every
integer coefficient modulo $D$ and then replaces every occurrence of $Y$ by
$\gamma$. Because $\gamma$ is a unit, the same substitution works for
negative powers. The remainder is the single residue $Q(\gamma)$. It is zero
exactly when $Q$ belongs to that kernel. The first isomorphism theorem says
that a homomorphism identifies its source modulo this kernel with its image;
here the image is all of $\mathbb Z/D\mathbb Z$.

### A complete five-element model

The row $(n,u)=(5,3)$ gives the smallest running instance in this explainer.
It has

```math
D=2^5-3^3=5
```

and Bézout relation

```math
2\cdot3-1\cdot5=1.
```

The Knight unit is therefore

```math
\gamma
\equiv
2^2\,3^{-1}
\equiv
4\cdot2
\equiv
3
\pmod5.
```

It satisfies

```math
3^3\equiv2\pmod5,
\qquad
3^5\equiv3\pmod5.
```

Thus the exact ideal identity is

```math
(Y^3-2,Y^5-3)
=
(5,Y-3)
\quad\text{in }\mathbb Z[Y,Y^{-1}],
```

and the quotient has the five classes represented by
$0,1,2,3,4$. Every Laurent expression in $Y$ reduces to one of these
constants. For example,

```math
Q(Y)=Y^5-Y^3-1
```

evaluates to $3-2-1=0$ modulo $5$, and its ideal representation is visible:

```math
Q=(Y^5-3)-(Y^3-2).
```

The computation shows the mechanism on the same row used in §§2–3: the five
cokernel classes, the five extension residues, and the five Knight-ring
elements are three coordinates on groups of the same order. The natural
identifications matter; the objects themselves still arise in different
constructions.

### Row $(8,5)$

For $(n,u)=(8,5)$,

```math
D=2^8-3^5=13.
```

The Bézout relation

```math
5\cdot5-3\cdot8=1
```

gives $q_{\mathrm K}=5$ and $k_{\mathrm K}=3$. Since
$3^3\equiv1\pmod{13}$,

```math
\gamma
\equiv
2^5\,3^{-3}
\equiv
6
\pmod{13}.
```

Directly,

```math
6^5\equiv2\pmod{13},
\qquad
6^8\equiv3\pmod{13}.
```

Thus

```math
\mathscr K_{8,5}
\cong
\mathbb Z/13\mathbb Z
```

by evaluation at $Y=6$. For example, the Laurent polynomial

```math
Q(Y)=Y^8-Y^5-1
```

has

```math
Q(6)\equiv3-2-1\equiv0\pmod{13},
```

so it belongs to $(Y^5-2,Y^8-3)$. In this case the relation is already
visible without evaluation:

```math
Q=(Y^8-3)-(Y^5-2).
```

![The powers of the Knight unit $\gamma=6$ modulo $13$, with the relations $\gamma^5=2$ and $\gamma^8=3$ distinguished.](../figures/fig04_knight_orbit.png)

*Figure 4. Evaluation at the Knight unit collapses the two Laurent relations
to one residue coordinate. The marked powers verify the defining relations;
the circular arrangement is a picture of powers in
$(\mathbb Z/13\mathbb Z)^\times$, not an integral basis of the Laurent
quotient.*

### What this coordinate retains

For the lifted-height polynomial $\mathcal P_L$ introduced in §5, RE-R3 and
RE-R4 combine to give

```math
D\mid F(L)
\quad\Longleftrightarrow\quad
\mathcal P_L(\gamma)\equiv0\pmod D
\quad\Longleftrightarrow\quad
\mathcal P_L\in(Y^u-2,Y^n-3).
```

These are three exact forms of the same class-level obstruction. The Knight
ring retains the Laurent expression long enough for support and ideal
relations to be discussed, but evaluation at $\gamma$ ultimately collapses
it to the same cyclic residue as §§2–3.

The theorem does not say that every relation in the Laurent ideal comes from
a legal bridge. Ideal membership forgets endpoint order, nonnegativity,
canonical rooting, and least period. Those conditions belong to the
distinguished representatives developed in the next sections. Nor does the
coprime isomorphism apply unchanged to noncoprime rows; there the unresolved
power of $Y$ becomes the sheet variable of Part III.
