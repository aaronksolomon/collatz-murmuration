# T3REV1 — Independent review of TOPAZ3/02 Entry 2

Reviewer: **T3REV1**, continuing independent nonauthor lineage.
Date: **2026-11-13 (America/Los_Angeles)**.
Scope: exact Entry 2, candidate T3-L, equations (T3.57)–(T3.62), in
TOPAZ3/02. This is a separate verdict on the new assembly and construction,
not an inherited verdict on the first-wave proof.

## Pin and disposition

Reviewed local work-file SHA-256:

```text
7e076b6d42aba92fd70961965d6a846bf6af7f0659cf154e96a7d3e669916680
```

Publication identifiers supplied by TOPAZ3:

```text
Git blob: 33d9dc6f9b531f7989a06f51bd6b29dd2a6824a5
Commit:   284a4988e173e2d1d4374b82b4187d8fded40d36
```

**ACCEPT the complete limiting fraction region, its native attainment,
and the exact sharp-window compatibility law as written.**
No mathematical proof repair is requested.

The inherited product theorem and full native-residue mechanism are reused
from TOPAZ3/01, frozen blob 7ffaa28c6a1efb75acb968b04e9813517868f557,
with their existing independent reviews. The newly reviewed material is
the interior padding, including the all-zero corner, and the exact
same-path window consequences.

## 1. Necessity and scope

For each fixed $r$, every fraction is in $[0,1]$. If all selected entrance
heights tend to infinity, the inherited fixed-run product theorem gives

```math
\limsup\prod_{i=0}^{r-1}(1+\beta\alpha_i)\le\lambda.
```

Continuity gives the stated necessary condition for any limiting vector.
This is exactly the inherited hypothesis set. A growing initial entrance
alone is insufficient; the first-wave collapsed-height counterfamily still
prevents deleting the remaining entrance guards.

The claim concerns the set of actual limiting vectors, not an assertion
that every native sequence converges. Its sufficiency construction is
stronger in one respect: every run length also tends to infinity.

## 2. Target parameters and the padded lift

For a fixed target $\xi$, let
$p_i=\prod_{j<i}(1+\beta\xi_j)$ and $\theta_i=\xi_i p_i$.
The identity
$p_{i+1}-p_i=\beta\theta_i$ proves the displayed formula for $S$.
Thus $0\le S\le1$ and

```math
a_i=\lfloor\theta_i m\rfloor+\lfloor\sqrt m\rfloor,\qquad
N=Sm+r\lfloor\sqrt m\rfloor+O(1).
```

The constant in the last error may depend on the fixed separators and
fixed $r$, which is permitted.

The inherited full-word congruence includes the final even source.
It gives a positive odd residue $q_*<M$ with
$M=2^{N-a_0+1}$. Any positive representative in that class retains the
same complete native word: intermediate cofactors are integral, positive
and odd, and the connector valuations are exact. Adding a multiple of
$M$ cannot invalidate that argument.

When $S=1$, the old choice $q_0=q_*+M$ gives
$N+1<H_0<N+2$, hence $H_0/m\to1$.

When $S<1$,

```math
m-N=(1-S)m-r\lfloor\sqrt m\rfloor+O(1)\longrightarrow\infty.
```

In particular, this exponent is eventually a nonnegative integer. The
new padded lift is therefore integral and positive, and remains odd
because $M$ is even. Writing

```math
q_0=q_*+2^{m-a_0+1}
```

gives the exact relation

```math
H_0=m+1+
\log_2\!\left(1+\frac{q_*}{2^{m-a_0+1}}\right).
```

The ratio inside the correction is strictly between zero and
$2^{N-m}$, which tends to zero. Hence the stated
$H_0=m+1+o(1)$ is correct, with the stronger additive error actually
justified.

This covers $S=0$. In that case every target fraction is zero, all runs
still have length $\lfloor\sqrt m\rfloor$, and all heights have scale $m$.
There is no bounded-run or bounded-height exception hidden in the corner.

**Verdict: ACCEPT (T3.58)–(T3.59), including all edge cases $r=1$,
$S=0$ and $S=1$.**

## 3. Transport to every actual entrance

The exact recurrence is additive:

```math
H_{i+1}=H_i+\beta a_i-c_i+\delta_i,\qquad 0<\delta_i<1.
```

With fixed $r$ and fixed separators, its sum divided by $m$ gives

```math
\frac{H_i}{m}\longrightarrow
1+\beta\sum_{j<i}\theta_j=p_i.
```

Every $p_i\ge1$, so all entrance heights grow. Meanwhile
$a_i/m\to\theta_i$, giving $\alpha_i\to\xi_i$.
Every $a_i\ge\lfloor\sqrt m\rfloor$ also grows. All these quantities are
attached to the same native cylinder and its forced intermediate states.

This proves sufficiency for the entire claimed region. It does not prove
that a least representative realizes each interior target, and the text
correctly makes no such assertion. The padding changes the entrance
scale deliberately.

**Verdict: ACCEPT the complete limit set (T3.57) and transport (T3.60).**

## 4. Sharp windows and intersection support

Because $\lambda>1$, the transformation

```math
t_i=\log_\lambda(1+\beta\xi_i)
```

is a bijection from the limiting region to
$\{t_i\ge0:\sum_i t_i\le1\}$. Individual $t_i\le1$ follows from the
total constraint, and the inverse fraction lies in $[0,1]$.

If a selected set $W$ has product $\lambda$, its $t$-mass is one.
Together with the total upper bound, this forces total mass one and
zero mass outside $W$. Applying this to all $W_\ell$ proves necessity
of support in their intersection. An empty intersection is therefore
impossible.

If the intersection is nonempty, any probability vector supported there
defines a permitted target fraction vector. The accepted native
construction then realizes every equality on one path. This establishes
both sufficiency and the full description of simultaneous limits.

Arbitrary index sets are only selections of fractions; the text correctly
distinguishes them from contiguous actual run windows. No new theorem
about concatenating nonconsecutive physical fragments is asserted.

If all window products tend to $\lambda$ without individual fraction
convergence, compactness supplies a convergent subsequence. Its limit
satisfies the same constraints. This proves the stated impossibility
extension. It does not force a unique fraction limit when the intersection
contains several indices.

**Verdict: ACCEPT (T3.61) and the intersection-support characterization.**

## 5. Adjacent pairs and the balanced conjunction

For $\{0,1\}$ and $\{1,2\}$, the intersection is the singleton $\{1\}$.
The only allowed limiting triple is therefore $(0,1,0)$. Even without
prior fraction convergence, every cluster point has that triple, so the
triple itself converges.

The displayed specialization is the $S=1$ construction for that target:
the middle length is $m+\lfloor\sqrt m\rfloor$, the outside lengths are
$\lfloor\sqrt m\rfloor$, and the one-lift representative is native.
The entrance-height limits are $1,1,\lambda$ after division by $m$,
so all three heights and lengths grow and both local equalities hold.

For simultaneous balanced-pair attainment, all three fractions would tend
to $\sigma_2$. The global product would then tend to
$\lambda^{3/2}>\lambda$. This contradicts the guarded global law.

The conjunction here means simultaneous approach along one family, as
specified in this section. Separate limsup optima for two pairs, attained
on different subsequences, are not ruled out by this argument. Likewise,
window statements cannot drop the all-selected-entrances guard or replace
the same actual fraction coordinates by independently rebased witnesses.

**Verdict: ACCEPT (T3.62), its explicit native specialization, and the
balanced/disjoint-window impossibility in their stated limit semantics.**

## Consolidation and review boundary

The upper inequality and the window obstruction are consumers of the
existing global product budget. The new mathematical content is the
complete native attainment region and its exact compatibility realization.
They are not independent arithmetic charges.

For future consolidation, distinguish /02's equation tags from the
already used /01 tags with the same numbers by retaining the source-file
identity. Canonical external codes should be assigned unambiguously during
integration; this is a naming issue, not a proof defect.

Fixed $r$, growing selected heights, actual native attachment and the
chosen representative must remain explicit in any compact statement.
No incoming history, least-address property, precise return, all-time
bound or growing-dimension quantitative estimate is supplied.

No repository or board file was edited, no numerical or formal run was
performed, and no new construction was developed by this reviewer.

