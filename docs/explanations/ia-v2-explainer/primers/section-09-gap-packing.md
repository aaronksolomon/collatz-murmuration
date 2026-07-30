## §9. Gap packing and plateau complexity

> **Status: Proved.** Manuscript Theorem 5.1 and Corollaries 5.6–5.8.
> The packing theorem and the $\delta$-inequality are finite statements.
> The lower bound on $K/\sqrt u$ is an asymptotic statement for sequences
> satisfying its displayed hypotheses.

The boundary polynomial is useful because its support can be read in two
orders. In residue order, its nonzero coefficients mark the plateaux of the
bridge-height profile. In temporal order, the zero coefficients between those
sites force powers of $3$ into the integral boundary quotient. The packing
argument combines these two readings of the same polynomial.

Fix a coprime positive-denominator row and retain the notation of §§7–8:

```math
\gcd(n,u)=1,
\qquad
0<z=n-u<u,
\qquad
D=2^n-3^u>0.
```

Let $L$ be a nonzero legal bridge that is integer admissible, and assume that
its orbit has least period $n$. Write

```math
Q=Q_L^\partial,
\qquad
B=B_{Q_L^\partial},
\qquad
K=K(L),
\qquad
M=\max_r H_r,
\qquad
\delta=\frac{D}{2^n}.
```

Here $Q$ is the boundary source and $B$ is its unique integral quotient:

```math
Q=(2X^z-3)B
\quad\text{in}\quad
\mathcal A=\mathbb Z[X]/(X^u-2).
```

The quotient in this section is $B_{Q_L^\partial}$, not the positive
quotient $B_{\mathcal V_L}$ used to recover the orbit in §8. Under
least-period admissibility the two are related by

```math
B_{Q_L^\partial}=(X-1)B_{\mathcal V_L}
\quad\text{in }\mathcal A,
```

but their coefficient properties are different.
$B_{\mathcal V_L}$ is coefficientwise positive and its exact powers of $2$
recover the odd orbit. The coefficients of $B_{Q_L^\partial}$ are signed
twisted differences. Their useful property is not positivity but full
support. Assigning the positivity of the first quotient to the second would
erase the actual mechanism of the packing theorem.

Each hypothesis has a specific role. Coprimality makes
$r_t=tz\bmod u$ a permutation, so residue coefficients can be read in
temporal order. Legality controls the height profile and its threshold
layers. Integer admissibility makes $B$ integral. Least period makes every
coefficient of $B$ nonzero. That last conclusion is what turns divisibility
by a power of $3$ into a lower bound on the size of an integer coefficient.

### Temporal coefficients and occupied sites

Read both polynomials along the temporal residue traversal:

```math
q_t=[X^{r_t}]Q,
\qquad
\beta_t=[X^{r_t}]B,
\qquad
t\bmod u.
```

This merely permutes the usual coefficient vectors. In particular, it does
not change their support or any coefficient norm. For a polynomial
$C=\sum_tc_tX^{r_t}$, write

```math
\operatorname{supp}C=\{t:c_t\ne0\},
```

and, for $1\le p<\infty$,

```math
\|C\|_p
=
\left(\sum_t|c_t|^p\right)^{1/p},
\qquad
\|C\|_\infty=\max_t|c_t|.
```

The $\ell^1$ norm is therefore $\|C\|_1=\sum_t|c_t|$. These are ordinary
norms of the finite coefficient vector; no analytic completion is involved.

The boundary theorem gives

```math
\#\operatorname{supp}Q=K,
\qquad
\#\operatorname{supp}B=u.
```

The first equality is geometric. The linear profile

```math
H_0,H_1,\ldots,H_{u-1}
```

has $K$ maximal constant intervals, with the two endpoints not identified.
Every change between adjacent intervals contributes an interior boundary
coefficient, and the final plateau contributes the always nonzero twisted
closing coefficient $2d_0-d_{u-1}$. There are therefore $K-1$ interior
transition sites and one closing site.

The second equality is dynamical. In the formula
$B_{Q_L^\partial}=(X-1)B_{\mathcal V_L}$, an interior zero would identify
two scaled odd-orbit entries. Equality of their $2$-adic valuations first
forces equal bridge heights; after removing the common power of $2$, it
would identify two distinct odd phases of the orbit. Least period rules that
out. The closing coefficient cannot vanish because its two terms have
different $2$-adic valuations. Thus every temporal $\beta_t$ is nonzero.
This is stronger than integrality alone and is not available for a merely
formal or nonadmissible boundary.

Choose increasing integer lifts

```math
s_1<\cdots<s_K<s_1+u
```

of the temporal indices where $q_t\ne0$, and set $s_{K+1}=s_1+u$. The
occupied-to-occupied spacings are

```math
m_i=s_{i+1}-s_i
\qquad(1\le i\le K).
```

Thus $m_i\ge1$, the $i$th spacing contains $m_i-1$ zero coefficients of
$Q$ strictly between its occupied endpoints, and

```math
\sum_{i=1}^K m_i=u.
```

The $m_i$ measure support gaps in temporal coefficient order. They are not
the bridge zero-gap word $\boldsymbol\gamma$ and not the lengths of the
linear plateaux themselves.

The distinction between the two orders is essential. Residue order exposes
where $H_r$ changes and therefore determines $K$. Temporal order follows the
recurrence from one odd phase to the next and therefore determines which
powers of $3$ propagate. Coprimality lets the proof pass between them
without losing or duplicating a coefficient.

### Divisibility propagated across a zero run

The coefficient recurrence comes directly from multiplying by the transfer
factor. Since

```math
r_{t+1}=r_t+z-ua_t,
```

the relation $X^u=2$ gives

```math
X^{r_t+z}=2^{a_t}X^{r_{t+1}}
\quad\text{in }\mathcal A.
```

Comparing the coefficient of $X^{r_{t+1}}$ in
$Q=(2X^z-3)B$ yields

```math
\boxed{
q_{t+1}=2^{1+a_t}\beta_t-3\beta_{t+1}.}
```

Suppose now that

```math
q_{t+1}=q_{t+2}=\cdots=q_{t+\ell}=0.
```

The first zero gives

```math
3\beta_{t+1}=2^{1+a_t}\beta_t,
```

the second gives

```math
3\beta_{t+2}=2^{1+a_{t+1}}\beta_{t+1},
```

and continuing through the run gives

```math
3^\ell\beta_{t+\ell}
=
2^{\ell+\sum_{j=0}^{\ell-1}a_{t+j}}\beta_t.
```

The powers of $2$ and $3$ are coprime. Euclid’s lemma therefore implies

```math
3^\ell\mid\beta_t.
```

Equivalently, the ordinary $3$-adic valuation satisfies
$v_3(\beta_t)\ge\ell$: at least $\ell$ factors of $3$ occur in
$\beta_t$. No general manipulation of $3$-adic numbers is required here;
the argument is finite divisibility in $\mathbb Z$.

Divisibility alone would say nothing about size if $\beta_t$ could be zero,
because every power of $3$ divides zero. Least-period admissibility supplies
the missing fact $\beta_t\ne0$. Consequently

```math
\boxed{
|\beta_t|\ge3^\ell.}
```

This is precisely where least period enters the packing theorem. A boundary
constructed from a nonadmissible example may still have visible gaps, but
those gaps are not entitled to this nonzero-coefficient conclusion.

### One gap forces a geometric cascade

Consider the block of quotient coefficients following the occupied site
$s_i$:

```math
\beta_{s_i},\beta_{s_i+1},\ldots,\beta_{s_{i+1}-1}.
```

At its $j$th position, where $0\le j<m_i$, there remain
$m_i-1-j$ consecutive zero source coefficients before the next occupied
site. The preceding divisibility argument gives

```math
|\beta_{s_i+j}|
\ge
3^{m_i-1-j}.
```

Raising to the $p$th power and summing over this block produces a geometric
series:

```math
\begin{aligned}
\sum_{j=0}^{m_i-1}|\beta_{s_i+j}|^p
&\ge
\sum_{j=0}^{m_i-1}3^{p(m_i-1-j)}\\
&=
\sum_{j=0}^{m_i-1}3^{pj}
=
\frac{3^{pm_i}-1}{3^p-1}.
\end{aligned}
```

The $K$ blocks partition the temporal coefficient cycle, so summing gives
the first packing bound:

```math
\|B\|_p^p
\ge
\sum_{i=1}^K
\frac{3^{pm_i}-1}{3^p-1}.
```

The second bound removes the individual gap lengths. For $p\ge1$, the
function $x\mapsto3^{px}$ is convex. Jensen’s inequality says that the
average of a convex function is at least its value at the average. Applied
to the spacing average $u/K$, it gives

```math
\frac1K\sum_{i=1}^K3^{pm_i}
\ge
3^{p(\sum_i m_i)/K}
=
3^{pu/K}.
```

Therefore

```math
\boxed{
\|B\|_p^p
\ge
\sum_{i=1}^K
\frac{3^{pm_i}-1}{3^p-1}
\ge
\frac{K}{3^p-1}
\left(3^{pu/K}-1\right).}
```

The parameter $p$ changes how strongly the estimate responds to uneven
gaps. At $p=1$, the left side is the total absolute coefficient mass. Larger
$p$ gives more weight to the largest forced coefficients. The theorem is
simultaneous for every real $p\ge1$; it is not an assertion that the
coefficients themselves are positive.

Equal spacing minimizes the convex sum at a fixed total spacing. The fixed
identity $\prod_i3^{m_i}=3^u$ is not itself the inequality; the point is that
the *sum* of the exponential gap costs cannot be smaller than the
equal-spacing value.

### The dyadic capacity of a $K$-plateau boundary

The lower bound on $B$ is paired with an upper bound on the size of its
source $Q$. For $1\le h\le M$, let

```math
J_h=\{r:H_r\ge h\}
```

be the $h$th superlevel set. The dyadic profile decomposes into threshold
layers:

```math
2^{M-H_r}
=
2^M-\sum_{h=1}^M2^{M-h}\mathbf1_{J_h}(r).
```

Applying the twisted boundary operator gives

```math
Q
=
2^M-\sum_{h=1}^M2^{M-h}\partial_u\mathbf1_{J_h}.
```

Legality forces the bridge to attain each height $1,\ldots,M$, so the
positive levels contribute at least $M$ distinct linear plateaux. It also
forces at least two zero plateaux. Hence

```math
M\le K-2.
```

The second zero plateau is not obtained by treating the linear profile as a
cycle. One zero plateau contains $H_0=0$. If all zero entries formed only
that initial interval, there would be a nonwrapping residue transition from
height $0$ to positive height: $0\mapsto z$ if the interval ended at or
before $z$, and $b-z\mapsto b$ if it ended at $b>z$. Bridge legality permits
an upward step only where the mechanical increment supplies it, so either
transition is impossible. This endpoint argument is why the linear, rather
than cyclic, plateau convention matters in the bound $K\ge M+2$.

If $p_h$ is the support size of
$\partial_u\mathbf1_{J_h}$, then $2\le p_h\le K$. The threshold
contributions have consistent signs at every coefficient, including the
twisted closing coefficient, so there is no hidden cancellation in the
$\ell^1$ count. It follows that

```math
\begin{aligned}
\|Q\|_1
&=
2^M+\sum_{h=1}^M2^{M-h}p_h\\
&\le
2^M+K\sum_{h=1}^M2^{M-h}\\
&=
(K+1)2^M-K\\
&\le
(K+1)2^{K-2}-K.
\end{aligned}
```

This is the dyadic capacity bound: a boundary with only $K$ linear
plateaux cannot carry arbitrarily large height or coefficient mass.

### The finite $\delta$-inequality

The explicit cofactor from §8 turns the lower bound on $B$ into a condition
on the row denominator. Recall

```math
W(X)
=
\sum_{t=0}^{u-1}
3^{u-1-t}(2X^z)^t,
\qquad
DB=[QW]_{X^u=2}.
```

After reducing $W$ to degree less than $u$, its coefficient at $X^{r_t}$
is

```math
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
```

and the positive-denominator condition gives the uniform estimate

```math
0<\omega_t<\frac{2^n}{3}.
```

When two degree-$<u$ polynomials are multiplied, their product has degree
less than $2u$, so each monomial crosses the relation $X^u=2$ at most once.
This one-wrap reduction gives

```math
\left\|[AC]_{X^u=2}\right\|_\infty
\le
2\|A\|_1\|C\|_\infty.
```

Indeed, the coefficient of $X^k$ after reduction is the sum of the ordinary
products with exponents adding to $k$, plus twice the products with
exponents adding to $k+u$. For each coefficient of $A$, at most one of
those two alternatives occurs. The factor $2$ is therefore the explicit
cost visible in the bound for the twisted wrap, rather than an unspecified
convolution constant.

Applying it to $Q$ and the reduced $W$ yields

```math
D\|B\|_\infty
<
\frac{2^{n+1}}3\|Q\|_1.
```

At least one of the $K$ spacings has
$m_i\ge\lceil u/K\rceil$. Its intervening zero run has length at least
$\lceil u/K\rceil-1$, so

```math
\|B\|_\infty
\ge
3^{\lceil u/K\rceil-1}.
```

Since $D=2^n\delta$, comparison gives the finite necessary condition

```math
\boxed{
3^{\lceil u/K\rceil-1}
<
\frac{2}{3\delta}\|Q\|_1
\le
\frac{2}{3\delta}
\left((K+1)2^{K-2}-K\right).}
```

The normalized denominator

```math
\delta
=
\frac{2^n-3^u}{2^n}
=
1-\frac{3^u}{2^n}
```

measures the relative separation of the two full-cycle multipliers. A very
small $\delta$ weakens the finite inequality by enlarging its right-hand
side. The asymptotic result therefore needs quantitative control of how
quickly $\delta$ may shrink.

For a fixed row, the inequality may be read as a necessary threshold test in
the integer $K$. A small $K$ forces a long spacing of length at least
$\lceil u/K\rceil$, so the ternary lower bound grows roughly as
$3^{u/K}$. At the same time, the dyadic source capacity grows roughly as
$K2^K$. If the displayed inequality fails at a proposed value of $K$, no
bridge in the theorem’s admissible least-period scope can have that plateau
count. If it holds, nothing has been proved about existence: the inequality
is only a necessary comparison between forced quotient size and available
source size. Since a nonzero legal bridge has $M\ge1$ and
$M\le K-2$, its range begins at $K=3$.

### From the finite inequality to an asymptotic lower bound

Let $(n_j,u_j,L_j)$ be a sequence of coprime positive-denominator rows and
nonzero least-period integer-admissible legal bridges. Put

```math
D_j=2^{n_j}-3^{u_j},
\qquad
\delta_j=\frac{D_j}{2^{n_j}},
\qquad
K_j=K(L_j).
```

Assume

```math
u_j\longrightarrow\infty,
\qquad
\log(1/\delta_j)=o(\sqrt{u_j}).
```

The notation $f_j=o(g_j)$ means $f_j/g_j\to0$; thus the second hypothesis
says that the logarithmic cost of the small denominator is negligible
relative to $\sqrt{u_j}$. By contrast, $f_j=O(g_j)$ means that
$|f_j/g_j|$ remains bounded. The limit inferior, $\liminf$, is the limit of
the infima of successive tails; it records the sequence’s eventual lower
envelope rather than the behavior of finitely many initial terms.

Taking logarithms in the finite inequality and using the dyadic capacity
bound gives an absolute constant $C$ such that

```math
u_j\log3
<
K_j^2\log2
+
K_j\log(1/\delta_j)
+
C\left(K_j\log(K_j+1)+K_j\right).
```

The two leading pressures are now visible. A typical source spacing has
length about $u_j/K_j$, so the forced ternary growth contributes on the
scale $(u_j/K_j)\log3$. The source capacity grows roughly like
$K_j2^{K_j}$, whose logarithm is on the scale
$K_j\log2+\log K_j$. Multiplication by $K_j$ places these terms on the
common scales $u_j\log3$ and $K_j^2\log2$. The denominator contributes the
separate term $K_j\log(1/\delta_j)$.

If $K_j$ is already a sufficiently large multiple of $\sqrt{u_j}$, the
desired conclusion is immediate. On the complementary subsequence,
$K_j=O(\sqrt{u_j})$. The displayed small-$\delta$ hypothesis then makes
the second term $o(u_j)$, while
$K_j\log(K_j+1)=o(u_j)$ as well. The leading terms must therefore satisfy

```math
K_j^2\log2
\ge
u_j\log3-o(u_j).
```

Consequently

```math
\boxed{
\liminf_{j\to\infty}
\frac{K_j}{\sqrt{u_j}}
\ge
\sqrt{\frac{\log3}{\log2}}
=
\sqrt{\log_2 3}
\approx1.259.}
```

Equivalently, there is a sequence $\varepsilon_j\to0$ such that

```math
K_j
\ge
\left(\sqrt{\log_2 3}-\varepsilon_j\right)\sqrt{u_j}.
```

### Why hypothetical coprime cycle sequences satisfy the $\delta$ hypothesis

For a positive-denominator row, put

```math
\mathcal L=n\log2-u\log3>0.
```

Then

```math
\delta=1-e^{-\mathcal L}.
```

Laurent’s specialized lower bound for the linear form gives

```math
\log\mathcal L
\ge
-25.2\log3\,\mathcal H^2,
\qquad
\mathcal H
=
\max\left\{
\log\left(\left(1+\frac2{\log3}\right)u\right)+0.38,
10
\right\}.
```

If $0<\mathcal L\le1$, then
$\delta\ge\mathcal L/2$; if $\mathcal L>1$, then
$\delta>1/2$. In either case Laurent’s estimate implies

```math
\log(1/\delta)
=
O((\log u)^2)
=
o(\sqrt u).
```

Thus a sequence of hypothetical nontrivial positive cycles with coprime
rows and $u\to\infty$ satisfies the analytic hypothesis. Laurent controls
the small linear form and hence $\delta$; it does not upper-bound the bridge
numerator $F(L)$ or any orbit member. Eliahou’s cycle-length theorem is not
an input to this asymptotic corollary.

For a hypothetical cycle sequence, “least period” here refers to the actual
least cycle length, not an arbitrarily repeated parity presentation. Its
canonical bridge is nonzero by the zero-bridge exclusion in §10. Those two
facts put the sequence in the precise domain of the full-support and packing
theorems; Laurent then supplies only the remaining analytic condition on
$\delta$. This forward reference is non-circular: the zero-bridge proof uses
the direct boundary value $Q_0^\partial=1$ and the reduced-word argument, not
the gap-packing theorem.

The result is a necessary complexity condition, not a cycle-exclusion
theorem. It excludes qualifying families whose normalized plateau count has
limit inferior below $\sqrt{\log_2 3}$. It does not draw a finite horizontal
line at $1.259$, declare high-$K$ bridges rare, or exclude an individual
bridge solely from its value of $K/\sqrt u$.

![Cyclic occupied-source gaps, forced powers of three, and the asymptotic pressure balance.](../figures/fig09_gap_complexity.png)

*Figure 9. Each occupied-to-occupied spacing contains a zero-source run that
forces a geometric cascade in the full-support boundary quotient. The lower
bound is conditional on integer admissibility and least period. The final
pressure balance is asymptotic and retains the small-$\delta$ hypothesis.*
