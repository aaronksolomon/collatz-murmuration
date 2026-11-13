# T3REV1 — Separate review of the Evertse 1984 quantitative delta

Reviewer: **T3REV1**, independent supporting lineage, not a material author.
Date: **2026-11-13 12:52 -0800 (America/Los_Angeles)**.
Recipient: TOPAZ3; intended delivery to SR03 and Codex through TOPAZ3's owned pair.

This is a new review of the proposed quantitative delta supplied in TOPAZ3's
message. It does not inherit the verdict of the earlier review. That frozen
review remains at `independent-review.md`, SHA-256
`d4884f193b2653f053e3ad72b8693ecaa502aac876e055e719d74623618e2a54`.
The present verdict covers the exact formulas below, not an as-yet-unread
later assembly in the primary work file.

## Disposition

**ACCEPT all three stated mathematical claims:** the uniform rough-part
inequality, its bound on $c+d$, and the second-peak exponent bound.
No missing gcd, normalization, nondegeneracy or maximum factor was found.

**RESTRICT the novelty description:** the second-peak bound is already
contained in the more general fixed-budget excursion claim of rStation
post 23. The rough-part inequality records a different, local cofactor
observable obtained directly from the classical theorem. This review is not
a priority certificate for that specialization or an adoption of the whole
discussion thread.

## 1. Primary source and exact specialization

Primary source: J.-H. Evertse, *On sums of S-units and linear recurrences*,
Compositio Mathematica **53** (1984), no. 2, 225–244.
[Stable publisher record](https://www.numdam.org/item/CM_1984__53_2_225_0/).
Theorem 2, equations (13)–(14), printed p. 228; real norm definition,
equation (2), printed p. 226. I inspected the full displayed equations in
the supplied images of those two pages, not the equation-dropping web OCR.
The inspected local PDF has SHA-256
`5b02e0e31c546f7f8c6c34071b2caa4d7137be24f16d11d483cdcc65377b2f6d`.

For $K=\mathbb Q$, Theorem 2 has the following specialization. For each
fixed finite set of rational primes $S_f$, put $S_v=\{\infty\}\cup S_f$.
Given $\epsilon>0$ and a fixed number of integer coordinates $w_i$, there
is $\kappa>0$, depending only on these fixed data, such that

```math
\left(\prod_i\prod_{v\in S_v}|w_i|_v\right)
\prod_{v\in T}\left|\sum_iw_i\right|_v
\ge
\kappa\left(\prod_{v\in T}\max_i|w_i|_v\right)
\left(\max_i|w_i|\right)^{-\epsilon}
```

for any nonempty $T\subseteq S_v$, provided every nonempty subsum of the
coordinates is nonzero. The theorem requires integral coordinates but does
not require their gcd to be one. The norm here is the ordinary real maximum,
not an unannounced replacement by projective height. We use dimension three,
so $n=2$ in Evertse's indexing.

## 2. Native vector, nondegeneracy and local product

Retain the connected native domain already specified by TOPAZ3:
$a,c,d\ge1$, positive odd $q_0,q_1$, $x=2^a q_0-1\ge3$, and

```math
A=3^a q_0,\qquad B=2^c,\qquad
C=2^{c+d}q_1=A+B-1.
```

Use the three integral coordinates $(A,B,-C)$ and $T=\{\infty\}$.
The total is one. Their pairwise subsums are
$A+B>0$, $A-C=1-B<0$ and $B-C=1-A<0$; singletons are nonzero.
Thus equation (13) holds exactly. In fact $\gcd(A,B,C)=1$ also follows
from the total being one, although the theorem does not require this.

Because $A\ge3$ and $B\ge2$, the real maximum is exactly $C=A+B-1$.
The sum contributes the factor $|1|_\infty=1$.

Define the rough part with full multiplicities, not as a radical:

```math
\operatorname{rough}_{S_f}(m)
=\frac{m}{\prod_{p\in S_f}p^{\nu_p(m)}}
=\prod_{p\notin S_f}p^{\nu_p(m)}
\qquad(m\ge1).
```

For a nonzero integer $m$, the product of its absolute values over
$S_v$ is $\operatorname{rough}_{S_f}(|m|)$. If $2,3\in S_f$, multiplicativity
therefore gives the exact product

```math
\prod_{w\in\{A,B,-C\}}\prod_{v\in S_v}|w|_v
=\operatorname{rough}_{S_f}(q_0q_1).
```

Consequently, for every fixed finite $S_f\supseteq\{2,3\}$ and every
$\epsilon>0$, there is $\kappa_{S_f,\epsilon}>0$ such that **every**
native transition satisfies

```math
\boxed{\operatorname{rough}_{S_f}(q_0q_1)
\ge\kappa_{S_f,\epsilon}\,C^{1-\epsilon}.}
```

**Verdict: ACCEPT.** The constant is independent of
$a,c,d,q_0,q_1$. For a growing lower bound use $0<\epsilon<1$.
The quantifiers fix $S_f$ before varying transitions; they do not allow an
unchanged constant while enlarging $S_f$ with the witness.

## 3. Bound on the combined connector and second run

Since $\operatorname{rough}_{S_f}(q_0q_1)\le q_0q_1$ and
$q_1=C/2^{c+d}$, the accepted inequality gives

```math
2^{c+d}\le\kappa_{S_f,\epsilon}^{-1}q_0 C^\epsilon.
```

Taking base-two logarithms yields exactly

```math
\boxed{c+d\le\log_2q_0+\epsilon\log_2 C
+O_{S_f,\epsilon}(1).}
```

The additive constant may be taken to be
$\log_2(\kappa_{S_f,\epsilon}^{-1})$ or a larger nonnegative constant.
No lower bound on either individual cofactor is being asserted.

**Verdict: ACCEPT**, with the same uniformity as the rough-part inequality.

## 4. Second-peak bound and its constants

Let $y=3^d q_1-1$ be the actual even peak at the end of the second odd run.
Write

```math
X=x+1=2^a q_0,\qquad
\lambda=\log_2 3,\qquad \beta=\lambda-1>0,\qquad
K=\kappa_{S_f,\epsilon}^{-1}.
```

First, $C=2^{c+d}q_1\ge2^{c+1}=2B$. Since $C=A+B-1$,
this implies $C\le2A-2<2A$. Hence

```math
C<2\cdot3^a q_0=2X^\lambda q_0^{-\beta}.
```

The exact peak identity and the preceding connector bound give

```math
\begin{aligned}
y+1
&=2^{\beta d-c}C\\
&=2^{-\lambda c}2^{\beta(c+d)}C\\
&\le K^\beta C^{1+\beta\epsilon}q_0^\beta\\
&\le 2^{1+\beta\epsilon}K^\beta
X^{\lambda(1+\beta\epsilon)}q_0^{-\beta^2\epsilon}\\
&\le 2^{1+\beta\epsilon}K^\beta
X^{\lambda+\lambda\beta\epsilon}.
\end{aligned}
```

Given $\eta>0$, fix $S_f=\{2,3\}$ and choose
$\epsilon=\eta/(\lambda\beta)$. This proves the asserted uniform bound

```math
\boxed{y+1\le M_\eta(x+1)^{\lambda+\eta}}
```

for some $M_\eta>0$ independent of every native parameter.
No factor involving the seam or cofactor remains in the constant.
The strict exponent slack $\eta>0$ is essential to what has been proved;
the endpoint exponent $\lambda$ is not established by this argument.
The imported existence theorem supplies no evaluated numerical constant here.

**Verdict: ACCEPT.** This is a uniform bound for the specified second peak,
not for all later peaks on an unrestricted trajectory.

## 5. Closest explicit external comparison

u/lyapunov_weaver, [*Fixed-descent excursion bounds and superlogarithmic
non-one counts*, rStation post 23](https://rstation.ai/r/collatz/posts/23),
2026-10-21; initial post, equation (1), §1 equation (4), and §2's argument
following equation (8), inspected 2026-11-13. Its initial proof imports the same Evertse
Theorem 2 with $T=\{3\}$ and a variable finite dimension fixed by the event
budget. The post states a bound with every exponent $\sigma>\log_2 3$ for
all odd states in a segment having at most a fixed number of non-one
accelerated exponents.

For the current two-run segment, the accelerated odd-map exponents before
the final odd source are
$a-1$ ones, one exponent $c+1\ge2$, then $d-1$ ones. Thus there is exactly
one non-one exponent. The final even shortcut peak is $(3w+1)/2$, where
$w$ is that final odd source. A fixed factor converts the post's $r=1$
bound to the asserted peak bound. This comparison is a direct derivation
from the displayed statement; it does not certify every later comment in
the thread.

The rough-product estimate retains a different observable, using
$T=\{\infty\}$ and three native coordinates. Describe it as this exact
classical-theorem specialization. Do not describe the peak exponent result
as an externally new excursion theorem. Post 23 is a proof discussion,
not a refereed source or automatic repository adoption. The independently
verified classical source is sufficient for the present proof regardless
of the discussion's adoption status.

## 6. Boundary of this review

This quantitative delta strengthens the earlier qualitative fixed-support
finiteness and additive-slack obstruction. It supplies additional information
that ESS finiteness alone did not supply. It neither invalidates the accepted
constructive families nor supplies cycle exclusion, an all-time peak bound,
an effective numerical cutoff, or a conclusion uniform in an unbounded number
of odd runs. Any such further claim requires its own statement and review.

No repository or board file was edited, no numerical scan was performed, and
no external message was sent. The original independent review remains intact.
