# T3REV1 — Fixed-run frontier and qualitative growing-count review

Reviewer: **T3REV1**, independent supporting lineage, not a material author.
Date: **2026-11-13 13:19 -0800 (America/Los_Angeles)**.
Recipient: TOPAZ3; intended delivery through TOPAZ3's owned SR03 pair.

## Exact pins and final disposition

This is a separate independent mathematical review of **Entries 11–12,
equations (T3.46)–(T3.56)**. It does not inherit the Entry 10 verdict as a
verdict on these additional claims.

Entry 11 was read at whole-file SHA-256

```text
880b7917778bf35a423dfdc18020dd4da5872e516f2bee1f06c63c8813baa614
```

Entry 12 was first read at

```text
628df5e673014841e7c84f7c2dc69ae1d44fb04f4c0901eb7ba391f62f4b7a2b
```

Its mathematical conclusion was accepted, but one explanatory nonclaim
needed a distinction between additive and relative error. I inspected the
corrected final text at

```text
f8f66a2a010ad071f59196cf2f001daba2a163574c8529757d25b9841f91fbee
```

**Final verdict: ACCEPT the product frontier with its height hypothesis,
the unconditional common-fraction bound, every stated boundary construction,
the equality conditions, the counterfamily, and the corrected qualitative
growing-count conclusion. No further repair is requested.**

The separate fixed-run duration review remains frozen at
fixed-r-duration-review.md, SHA-256

```text
197f307ff1cc721ac3c5f1bf01bb817559cc08de64f21465b0e5abc045685a4c
```

I also verified that the current Entry 10 explicitly gives its $r=2$
valuation list and says “no larger” for the negative partner. Both
presentation details noted in that earlier review are now resolved.

## 1. Exact product-duration identity

Let $W=\log_2(y+1)$ be the shifted final-peak height. Expanding the
multiplicative recurrence in (T3.48) gives

```math
W=PH_0-\sum_{i=0}^{r-2}P_i c_i
       +\sum_{i=0}^{r-2}P_i\delta_i.
```

Summing its additive form, then applying the final odd run, gives

```math
W=H_0+\beta\sum_{i=0}^{r-1}a_i
       -\sum_{i=0}^{r-2}c_i+\sum_{i=0}^{r-2}\delta_i.
```

Equating the two and using
$N=\sum_i a_i+\sum_i c_i$ and $\lambda=1+\beta$ proves exactly

```math
\beta\frac N{H_0}
=P-1+\sum_{i=0}^{r-2}(\lambda-P_i)\frac{c_i}{H_0}
     +\sum_{i=0}^{r-2}(P_i-1)\frac{\delta_i}{H_0}.
```

The suffix product must include the final-run factor, as the stated $P_i$
does. Both signs and the coefficient $\lambda$ are correct.

**Verdict: ACCEPT (T3.48)–(T3.49).**

## 2. Product bound and the role of every growing entrance

The induction in §11.1 is valid. For one run, $\mu_0\le\lambda$ follows
from $\alpha_0\le1$. For a longer selected family, each suffix has fewer
runs and, by hypothesis, all of its selected entrance heights grow. The
induction hypothesis therefore applies to every $P_i$, giving
$P_i\le\lambda+o(1)$.

It is necessary to control the coefficients of these errors. The text
does so correctly: iterating
$H_{i+1}\le\lambda H_i+1$ bounds $H_i/H_0$ for fixed $r$, and
$c_i\le\lambda H_i$ bounds every $c_i/H_0$. Thus the negative parts of
the connector sum total only $o(1)$. The correction sum is nonnegative
because $P_i\ge1$ and $\delta_i>0$. The fixed-run duration theorem yields
$N/H_0\le1+o(1)$, and the identity gives $P\le\lambda+o(1)$.

No induction step uses the theorem at a bounded suffix entrance. This is
why the additional height hypothesis cannot simply be erased.

**Verdict: ACCEPT (T3.47) with all selected $H_i\to\infty$.**

## 3. Common fraction without the extra hypothesis

For a failure of (T3.46), one may select a subsequence with
$\alpha_i\ge s>\sigma_r>0$ for every selected run. Starting with
$H_0\to\infty$, the uniform two-run price at the actual entrance $x_i$
gives

```math
c_i+a_{i+1}\le H_i-a_i+o(H_i).
```

Substitution into the exact next-height identity yields

```math
H_{i+1}\ge\lambda a_i+a_{i+1}-o(H_i)
          \ge\lambda sH_i-o(H_i).
```

Thus $H_i\to\infty$ propagates to the next entrance. This use is not
circular: the price is applied only after divergence of its own entrance
has been established, and $r$ is fixed. Once all heights grow, the product
bound contradicts

```math
P\ge(1+\beta s)^r>\lambda.
```

The case $r=1$ follows directly from $\alpha_0\le1$.

**Verdict: ACCEPT (T3.46) and (T3.50) universally over growing initial
entrances, with no separate intermediate-height assumption.**

## 4. Full native congruence, including intermediate oddness

For a chosen product-boundary point, define
$p_i=\prod_{j<i}(1+\beta\xi_j)$ and $\theta_i=\xi_i p_i$.
Then $p_{i+1}-p_i=\beta\theta_i$ and the boundary product is
$p_r=\lambda$. Therefore $\sum_i\theta_i=1$ exactly.

With the prescribed $a_i$, fixed positive $c_i$ and
$M=2^{N-a_0+1}$, the coefficient $3^A$ in (T3.52) is invertible modulo
$M$. For $r\ge2$, the grouped correction with $i=0$ is odd, all later
grouped corrections are even, and $2^{N-a_0}$ is even. Consequently the
unique residue $q_0^{(0)}$ is odd and nonzero. The $r=1$ case is the
explicit condition $q_0\equiv1\pmod2$.

The final congruence does enforce the full native path. For the first
transition, reduce it modulo $2^{E_1}$, where
$E_1=c_0+a_1$. The initial two grouped terms become

```math
3^{R_0}\bigl(3^{a_0}q_0+2^{c_0}-1\bigr);
```

all subsequent grouped terms and the target vanish modulo this power.
Since $3^{R_0}$ is invertible, the bracket is divisible by $2^{E_1}$.
This gives an integral $q_1$.

Dividing the remaining congruence by $2^{E_1}$ produces the same form
for the remaining suffix. Its reduction modulo two forces $q_1$ odd:
if a connector remains, its first grouped correction is odd; if none
remains, the terminal target is odd. Continue inductively. This proves
integrality and oddness of every intermediate quotient, not only the last.

Every transition numerator
$3^{a_i}q_i+(2^{c_i}-1)$ is positive. Once integral, each next quotient
is therefore a positive integer. Finally,

```math
3^{a_i}q_i-1
=2^{c_i}(2^{a_{i+1}}q_{i+1}-1)
```

has a positive odd factor in parentheses. The connector valuation is
exactly $c_i$, and the odd cofactors give exact forward odd-run lengths.
The full word, including the final even source, is actual and connected.

**Verdict: ACCEPT (T3.51)–(T3.52) as a full native construction.**

## 5. Lifted and least representatives attain the boundary

For the one-lift choice,
$q_0=q_0^{(0)}+M$ lies strictly between $M$ and $2M$. More precisely,

```math
N+1<H_0<N+2.
```

The rounded lengths satisfy
$a_i/m\to\theta_i$ and $N/m\to1$. Summing the additive height recurrence,
with fixed separators and bounded corrections, gives

```math
\frac{H_i}{m}\longrightarrow
1+\beta\sum_{j<i}\theta_j=p_i.
```

Since $p_i\ge1$, every entrance height grows. Therefore
$\alpha_i\to\theta_i/p_i=\xi_i$. The added $\lfloor\sqrt m\rfloor$
ensures every run grows even when $\xi_i=0$, while contributing only
$o(m)$ to the total length. This includes all closed boundary points.

The least-residue alternative is separately correct. There
$H_0<N+1$ and $H_0\ge a_0\to\infty$. The already accepted fixed-run
duration bound implies $\limsup N/H_0\le1$; the elementary upper
bound for $H_0$ gives the reverse asymptotic inequality. Hence
$H_0/N\to1$, and the same recurrence proves the same target limits.
This argument uses the arithmetic theorem for the lower height bound;
the lifted construction does not need that import for its size estimate.

The text correctly keeps these two choices separate. The construction
proves every boundary point, without claiming an entire interior
feasibility theorem.

**Verdict: ACCEPT (T3.53) and both explicitly distinguished constructions.**

## 6. Sharp common optimum and equality conditions

Set every $\xi_i=\sigma_r$. Then
$1+\beta\sigma_r=\lambda^{1/r}$,
$p_i=\lambda^{i/r}$ and
$\theta_i=\sigma_r\lambda^{i/r}$. The accepted construction gives
$\alpha_i\to\sigma_r$ for all $i$, proving sharpness of the common bound.

If $\min_i\alpha_i\to\sigma_r$ on any native sequence, the preceding
height argument applies with a fixed positive lower bound slightly below
$\sigma_r$. Thus all heights grow and the product theorem applies.
The lower product bound tends to $\lambda$, so $P\to\lambda$.
Strict monotonicity then forces every $\alpha_i\to\sigma_r$.

Each suffix product tends to
$\lambda^{(r-1-i)/r}<\lambda$. Hence its connector coefficient in
(T3.49) tends to a strictly positive number. The identity, the
nonnegative correction sum and the duration upper bound force every
$c_i/H_0\to0$. The same identity then yields $N/H_0\to1$.
For $r=1$ there are no separator conditions and the conclusion is
immediate. The explicitly stated maximizing-subsequence qualification
handles a limsup assumption correctly.

**Verdict: ACCEPT the sharpness and equality statements in §11.4.**

## 7. Counterfamily to dropping the product hypothesis

For $c_0=6m+3$, one has $2^{c_0}\equiv-1\pmod9$.
Thus $q_0=(2^{c_0}+1)/9$ is a positive odd integer and the start
$x_0=4q_0-1$ has exact first odd-run length two. Its peak is

```math
9q_0-1=2^{c_0},
```

so its exact halving run reaches one. The next two actual odd runs have
$a_1=a_2=1$ and their connector has $c_1=1$. Their entrance heights
are both one, while $H_0\to\infty$. Consequently the fraction vector
tends to $(0,1,1)$ and the product tends to $\lambda^2$.

This is a valid counterexample in the explicitly declared positive native
domain, which permits continuing through the trivial cycle. It leaves
the duration theorem and minimum-fraction bound intact.

**Verdict: ACCEPT (T3.54)–(T3.55) and the stated scope restriction.**

## 8. Qualitative growing-count consequence and corrected nonclaim

Let $b_m=\min_{i<r_m}\alpha_{m,i}$ in Entry 12.
For every fixed $R$, eventually $r_m\ge R$, so

```math
b_m\le\min_{i<R}\alpha_{m,i}.
```

Applying the fixed-$R$ theorem first gives
$\limsup_m b_m\le\sigma_R$. This holds for every fixed $R$.
Now $\sigma_R\to0$ as $R\to\infty$, and $b_m\ge0$, so $b_m\to0$.
There is no interchange involving unknown dimension-dependent constants.

The fixed-$\delta$ formulation is correct too: choose fixed $R$ with
$\sigma_R<\delta$. The strict margin and the universal limsup bound imply
a threshold beyond which the first $R$ actual runs contain a fraction
below $\delta$. No effective threshold is supplied.

The original Entry 12 nonclaim with an additive
$\sigma_{r_m}+o(1)$ needed correction: since both $b_m$ and
$\sigma_{r_m}$ tend to zero, one already has
$b_m=\sigma_{r_m}+o(1)$ in that weak additive sense.
The final inspected text instead disclaims a relative estimate

```math
b_m\le(1+o(1))\sigma_{r_m}.
```

That is the appropriate stronger rate statement not established by this
argument. The final text also correctly refrains from a growing-$r$
duration bound.

**Verdict: ACCEPT (T3.56), its equivalent fixed-$\delta$ formulation,
and the corrected relative-error scope statement.**

## Final review boundary

These are consequences and exact attainments of the accepted duration
resource, not additional independent arithmetic inputs. Fixed $r$ precedes
the product, duration and sharp common-fraction limits. Entry 12 extracts
only a qualitative minimum tending to zero when the retained run count
grows. No relative rate, growing-count duration theorem, effective
moderate-row threshold, near-return or cycle exclusion is proved.

No repository or board file was edited, no numerical experiment was run,
and no earlier frozen review was modified. No external-priority certificate
is given. The final mathematical claims reviewed here are accepted in
their explicitly stated scopes.

