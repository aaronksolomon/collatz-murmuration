## §7. Dyadic profile and boundary polynomial

> **Status: Proved.** This section explains the boundary-encoding and
> boundary-character portions of Manuscript Theorem 3.1 and
> Lemmas 3.2–3.5. The boundary is a lossless encoding of a nonzero legal
> bridge on a fixed coprime positive-denominator row, and its evaluation
> gives an exact test for integer admissibility.

Part I identified several realizations of the same obstruction class. The
boundary construction now chooses a more structured representative. It
reorders the bridge by its residue rank, converts height into powers of two,
and takes a discrete boundary. The resulting polynomial retains the entire
bridge, but its nonzero coefficients occur only where the reordered height
changes. This is the interface between the algebraic obstruction and the
plateau geometry used later.

Throughout Part II, unless a later section states otherwise, fix

```math
\gcd(n,u)=1,
\qquad
0<z=n-u<u,
\qquad
D=2^n-3^u>0,
```

and a nonzero legal bridge

```math
L=(L_0,\ldots,L_u),
\qquad
L_0=L_u=0,
\qquad
L_t\ge0,
\qquad
L_{t+1}\le L_t+a_t,
```

where

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

The terminal value $L_u=0$ closes the bridge; it is not an additional
cyclic coordinate.

### From temporal order to residue order

The entries $L_t$ are naturally listed in temporal order: $t$ counts
successive odd phases. For the polynomial construction, the useful order is
instead

```math
r_t=tz\bmod u.
```

Because $\gcd(u,z)=1$, multiplication by $z$ permutes the residue classes
$0,\ldots,u-1$. Let $\pi$ denote the inverse permutation, so that
$\pi(r_t)=t$, and define the residue-ordered height profile by

```math
H_r=L_{\pi(r)}.
```

No height has been added or removed; only its position has changed. This
reordering matters because multiplication by $X^z$ in the quotient ring of
§8 couples consecutive temporal slots. With the reverse-exponent convention
used here, it carries slot $t+1$ into slot $t$, not $t$ into $t+1$.

The mechanical increment records the possible wrap in this permutation:

```math
r_{t+1}=r_t+z-ua_t.
```

If $r_t+z<u$, then $a_t=0$ and the next rank is obtained by ordinary
addition. If $r_t+z\ge u$, then $a_t=1$ and one copy of $u$ is removed.
Writing $e_t=u-1-r_t$, the exact monomial identity is

```math
X^zX^{e_{t+1}}
=
X^{e_t+ua_t}
=
2^{a_t}X^{e_t}
\qquad\text{in }\mathbb Z[X]/(X^u-2).
```

The temporal-to-residue permutation is therefore adapted to the algebra
rather than chosen only to make the height plot look simpler.

Let

```math
M=\max_{0\le r<u}H_r.
```

The plateau count $K(L)$ is the number of maximal constant intervals in the
linear list

```math
H_0,H_1,\ldots,H_{u-1}.
```

The word *linear* is important. The endpoints $r=0$ and $r=u-1$ are not
identified when plateaux are counted. Thus equal values at the two ends
belong to different plateaux if a different height occurs between them.
This convention is forced by the twisted closing coefficient below. The
interior sites are compared by an ordinary difference, whereas the two
endpoint values enter as $2d_0-d_{u-1}$; they are not being compared as
equal-status neighbors on a circle.

### Dyadic recoding

Replace height by the positive integer profile

```math
d_r=2^{M-H_r}.
```

This reverses the vertical order: a maximum-height site has value $1$, and
a site at height zero has value $2^M$. It loses no information once $M$
is known, since

```math
H_r=M-\log_2d_r.
```

The normalization by $M$ is essential. It ensures

```math
d_0=2^M,
\qquad
\min_r d_r=1,
```

because $H_0=L_0=0$ and some site attains height $M$. Package the profile
as

```math
\mathcal V_L(X)
=
\sum_{r=0}^{u-1}d_rX^{u-1-r}.
```

This introduces the Part II polynomial variable $X$. It is distinct from the
Laurent variable $Y$ of Part I: $\mathcal V_L(X)$ is a positive dyadic
profile, not the lifted-height Laurent section $\mathcal P_L(Y)$. Section 8
will place $X$ in the integral quotient $\mathbb Z[X]/(X^u-2)$.

At this stage $\mathcal V_L$ has $u$ positive coefficients. The boundary
polynomial will retain the same data in a sparse difference form.

### The twisted discrete boundary

For an ordinary finite list, the interior discrete differences are
$d_r-d_{r-1}$. They vanish exactly along a flat run. A cyclic closing
difference would be $d_0-d_{u-1}$, but the ring used in this framework has
the relation $X^u=2$, not $X^u=1$. The correct closing coefficient is
therefore twisted by the factor $2$:

```math
Q_L^\partial(X)
=
(2d_0-d_{u-1})
+
\sum_{r=1}^{u-1}(d_r-d_{r-1})X^{u-r}.
```

The support of a polynomial is the set of exponents at which its coefficient
is nonzero; $\#\operatorname{supp}Q$ denotes the size of that set.

For a general vector $v=(v_0,\ldots,v_{u-1})$, write this operation as
$\partial_uv$. If

```math
\mathcal R_v(X)=\sum_{r=0}^{u-1}v_rX^{u-1-r},
```

direct expansion gives

```math
\partial_uv
=
(X-1)\mathcal R_v-v_0(X^u-2).
```

Consequently, in the quotient ring where $X^u=2$,

```math
Q_L^\partial=(X-1)\mathcal V_L.
```

This identity explains both the unusual closing term and the role of the
boundary in §8.

It is useful to separate two kinds of sparsity. The profile polynomial
$\mathcal V_L$ has a positive coefficient at every residue. The boundary
polynomial is supported at changes of that profile, together with the
twisted closing site. A zero boundary coefficient therefore means that two
adjacent profile values agree; it does not mean that the bridge has vanished
at either site.

### Why the boundary is lossless

Write an arbitrary degree-$<u$ polynomial in the boundary indexing as

```math
Q=c_0+\sum_{r=1}^{u-1}c_rX^{u-r}.
```

If $Q=\partial_uv$, then $c_r=v_r-v_{r-1}$ for $r\ge1$. Summing all
coefficients telescopes:

```math
Q(1)=v_0.
```

The entire vector can therefore be reconstructed over the integers:

```math
v_0=Q(1),
\qquad
v_r=Q(1)+\sum_{i=1}^rc_i.
```

Thus $\partial_u:\mathbb Z^u\to\mathbb Z[X]_{<u}$ is an invertible integer
linear transformation, where $\mathbb Z[X]_{<u}$ means the integer
polynomials of degree less than $u$. In matrix language, it is unimodular:
its inverse also has integer entries. Applied to an actual bridge boundary,
the formulas give

```math
M=\log_2Q_L^\partial(1),
\qquad
d_0=Q_L^\partial(1),
\qquad
d_r=Q_L^\partial(1)+\sum_{i=1}^rc_i,
```

followed by

```math
H_r=M-\log_2d_r,
\qquad
L_t=H_{r_t}.
```

There is therefore no scale or additive-height ambiguity. A candidate
polynomial comes from a nonzero legal bridge precisely when this inverse
produces, for some integer $M\ge1$, powers of two
$d_r\in[1,2^M]$ with minimum $1$, and the recovered values obey

```math
2^{a_t}d_{r_{t+1}}\ge d_{r_t}.
```

This is the exponentiated form of bridge legality.

These recognition conditions also clarify why an arbitrary sparse polynomial
is not automatically a bridge boundary. Its coefficient sum must be a
positive power of two; every reconstructed partial sum must be a power of
two in the prescribed range; at least one must equal $1$; and the values
must satisfy the temporal inequalities after applying the inverse residue
permutation. Sparsity by itself supplies none of these constraints.

The same transformation explains primitivity. The content
$\operatorname{cont}(Q)$ is the greatest common divisor of all coefficients
of $Q$. Since $\min_r d_r=1$, the entries of the dyadic profile have gcd
$1$. An invertible integer transformation preserves that gcd, so

```math
\operatorname{cont}(Q_L^\partial)=1.
```

More explicitly, a unimodular matrix and its integer inverse express the old
coefficient vector as integer combinations of the new one and conversely.
The common divisors of the two vectors are therefore the same. Primitivity is
not an extra coprimality estimate imposed on the boundary; it is inherited
exactly from the normalized dyadic profile.

Finally, each transition between two successive linear plateaux gives one
nonzero interior difference. There are $K(L)-1$ such transitions. The
closing coefficient is always positive:

```math
2d_0-d_{u-1}
=
2^{M+1}-d_{u-1}
\ge 2^M>0.
```

It contributes one further supported coefficient, and hence

```math
\#\operatorname{supp}Q_L^\partial=K(L),
\qquad
Q_L^\partial(1)=2^M.
```

The first identity says that support measures plateau complexity exactly.
It does not say that a small value of $K$ is already incompatible with
admissibility. The later packing argument needs the integral quotient and,
for its coefficient-size conclusion, a least-period hypothesis.

### The boundary character

Part II writes the scalar Knight unit $\gamma$ of §4 as
$\xi:=\gamma\in\mathbb Z/D\mathbb Z$. Thus

```math
\xi^u=2,
\qquad
\xi^n=3.
```

The rooted bridge numerator is

```math
F(L)=
\sum_{t=0}^{u-1}2^{j_t}3^{u-1-t},
```

where $j_t$ is the physical position of the $t$-th odd step. The
odd-position identity

```math
nt-uj_t=r_t+uL_t
```

allows the profile evaluation to be reindexed in temporal order. Using
$\xi^u=2$ and $\xi^n=3$ yields

```math
\mathcal V_L(\xi)
=
2^M\xi^{u-1}3^{1-u}F(L)
\quad\text{in }\mathbb Z/D\mathbb Z.
```

Evaluating the boundary identity gives

```math
Q_L^\partial(\xi)
=(\xi-1)\mathcal V_L(\xi).
```

Every displayed factor multiplying $F(L)$ is a unit modulo $D$.
For $\xi-1$, if a prime divided both $D$ and $\xi-1$, then
$\xi^u\equiv1$ and $\xi^u\equiv2$ modulo that prime, an impossibility.
The vanishing criterion is therefore exact:

```math
D\mid F(L)
\quad\Longleftrightarrow\quad
Q_L^\partial(\xi)=0
\quad\text{in }\mathbb Z/D\mathbb Z.
```

This is an equivalence of vanishing conditions, not an equality of the two
displayed residues.

At this point the construction has accomplished two different tasks. The
inverse formulas show that $Q_L^\partial$ retains all bridge data. The
evaluation at $\xi$ discards most of that representative geometry and keeps
only its class in the one-dimensional obstruction group. Later arguments can
move between these two levels: modular evaluation decides admissibility,
while support and coefficient size use the unreduced polynomial.

### Example 3.6: a legal boundary that is not admissible

Take

```math
(n,u,z)=(8,5,3),
\qquad
D=13,
```

with

```math
a=(0,1,0,1,1),
\qquad
L=(0,0,1,0,1,0).
```

The successive bridge differences are

```math
(0,1,-1,1,-1)\le(0,1,0,1,1)=a,
```

so the bridge is legal. The resulting zero-gap sequence is

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
\gamma=(0,0,1,0,2).
```

It is nonnegative and sums to $z=3$. Starting at physical position zero,
these gaps place the odd steps at $j=(0,1,2,4,5)$, including the closing
gap from $j_4=5$ to $j_5=j_0+n=8$. Its residue permutation and inverse
are

```math
r=(0,3,1,4,2),
\qquad
\pi=(0,2,4,1,3).
```

Reordering and recoding give

```math
H=(0,1,1,0,0),
\qquad
M=1,
\qquad
d=(2,1,1,2,2).
```

The linear profile has three plateaux:
$\{0\}$, $\{1,2\}$, and $\{3,4\}$. Its boundary coefficients are

```math
2d_0-d_4=2,
\quad
d_1-d_0=-1,
\quad
d_2-d_1=0,
\quad
d_3-d_2=1,
\quad
d_4-d_3=0.
```

Thus

```math
Q_L^\partial(X)=2-X^4+X^2,
\qquad
Q_L^\partial(1)=2,
\qquad
\#\operatorname{supp}Q_L^\partial=3=K(L).
```

Running the inverse formulas confirms losslessness in the same example.
Starting only with $Q=2-X^4+X^2$, one finds $Q(1)=2$, hence $M=1$.
The successive partial sums recover

```math
d=(2,1,1,2,2),
```

then $H_r=1-\log_2d_r$ recovers
$H=(0,1,1,0,0)$, and $L_t=H_{r_t}$ returns the original cyclic bridge
coordinates $(0,0,1,0,1)$, with the terminal anchor $L_5=0$.

The odd positions are $j=(0,1,2,4,5)$, giving

```math
\begin{aligned}
F(L)
&=
2^0 3^4+2^1 3^3+2^2 3^2+2^4 3+2^5\\
&=
81+54+36+48+32\\
&=
251
\equiv4\pmod{13}.
\end{aligned}
```

Here $5u-3n=1$, so $\xi=2^5 3^{-3}\equiv6\pmod{13}$. Direct evaluation
confirms the same nonvanishing conclusion:

```math
Q_L^\partial(6)
\equiv
2+6^2-6^4
\equiv3\not\equiv0
\pmod{13}.
```

The residues $4$ and $3$ differ because the boundary character includes
an invertible normalization. Both are nonzero, so this legal bridge is not
integer admissible and does not support a Collatz cycle. It is nevertheless
a complete example of the boundary construction; the quotient and
orbit-recovery results in §8 apply only after admissibility has been
established. The standing nonzero condition is also visible here through
$M=1$; the zero bridge, for which $M=0$, is a separate low-rank case
rather than an exception hidden in the reconstruction theorem.

![Example 3.6 transformed from residue-ordered heights to its dyadic profile and signed boundary coefficients.](../figures/fig07_boundary_polynomial.png)

*Figure 7. The three panels show the actual transformations, not three
independent summaries. Flat runs of the dyadic profile give zero interior
coefficients, while the twisted closing term remains nonzero. The final
evaluation records that this particular legal bridge is nonadmissible.*

The boundary has compressed the bridge into its transitions without
discarding its heights. What remains is to replace its modular vanishing by
an exact integral factorization and to explain why a second, positive
quotient recovers the orbit.
