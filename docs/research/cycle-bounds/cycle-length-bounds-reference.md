# Cycle Length Bounds

This note collects the parts of the cycle program concerned with bounding the
largest possible minimum coordinate after the AB-row minimax theorem is applied.
The companion notes are:

- `cycles.md` for the rational-cycle framework and the global conditional implication;
- `../ab-minimax/ab-minimax-proof.md` for the AB-row minimax theorem;
- `../ab-minimax/ab-minimax-development-notes.md` for the exploratory path and supporting lemmas.

## Overview

For fixed $(n,u)$ in the positive-denominator regime, define

```math
M(n,u)=\max_b \min_k x_k(b),
\qquad
x_k(b)=\frac{\rho_k(b)}{2^n-3^u}.
```

At the top feasible one-count $u(n)$, the relevant row lies in the AB range, so
the AB-row minimax theorem gives

```math
M(n,u(n))
  =
\frac{\rho_{\min,\text{AB}}(n,u(n))}{D(n,u(n))},
\qquad
D(n,u)=2^n-3^u.
```

The bounding problem is to show that the AB quantity stays below the verified
range $2^{71}$ through a useful range of lengths.  The newest simplification is
that this can be attacked directly, without first proving separate numerator and
denominator asymptotics: a geometric envelope for one canonical AB root reduces
the remaining work to a continued-fraction lower bound on how closely the top
row ratio $n/u(n)$ can approach $\log_2 3$ from above.

## Lemma M: Monotonicity in $u$

**Theorem.** Fix $n \ge 2$ and let $1 \le u' < u \le u(n)$ be feasible odd-step
counts, so both denominators are positive. Then

```math
M(n,u') < M(n,u).
```

In particular, for a fixed length $n$, it is enough to control the largest
feasible one-count $u(n)=\texttt{max\_one\_count\_positive\_denom}(n)$.

**Proof.** It suffices to show $M(n,u-1)<M(n,u)$. Let $b$ be any word with
$u-1$ one bits and let $b^+$ be obtained by changing any zero bit to one.
For every rotation $k$, the new odd bit contributes a positive term to
$\rho_k$, and every earlier odd bit in that rotation gains one extra factor of
$3$. Hence

```math
\rho_k(b^+)>\rho_k(b)
\qquad\text{for every }k.
```

At the same time,

```math
D(n,u)=2^n-3^u < 2^n-3^{u-1}=D(n,u-1),
```

so every coordinate increases:

```math
x_k(b^+,u)
  =
\frac{\rho_k(b^+)}{D(n,u)}
  >
\frac{\rho_k(b)}{D(n,u-1)}
  =
x_k(b,u-1).
```

Taking minima over $k$, then maximizing over all words with the relevant
one-counts, gives $M(n,u-1)<M(n,u)$. Repeating the one-step inequality proves
the theorem. $\square$

## Direct AB Envelope

The canonical AB bit word is the lower mechanical representative corresponding
to the upper mechanical $A/B$ block arrangement in `../ab-minimax/ab-minimax-proof.md`; its
one positions are

```math
p_j=\left\lfloor \frac{jn}{u}\right\rfloor,
\qquad j=0,\ldots,u-1.
```

For that root,

```math
\rho_0
  =
\sum_{j=0}^{u-1}2^{p_j}3^{u-1-j}.
```

Since $p_j\le jn/u$, write

```math
r=\frac{2^{n/u}}{3}>1
```

in the positive-denominator regime. Then

```math
\rho_0
  \le
3^{u-1}\sum_{j=0}^{u-1}r^j
  =
\frac{2^n-3^u}{3(r-1)}
  =
\frac{D(n,u)}{3(2^{n/u}/3-1)}.
```

Therefore the exact AB minimax value obeys the simpler envelope

```math
M(n,u)
  =
\min_k x_k(b_{\text{AB}})
  \le
\frac{\rho_0}{D(n,u)}
  \le
\frac{1}{3(2^{n/u}/3-1)}.
```

If

```math
\bar\varepsilon(n,u)=\frac{n}{u}-\log_2 3,
```

then

```math
M(n,u)\le \frac{1}{3(2^{\bar\varepsilon(n,u)}-1)}.
```

For the top row $u(n)=\lfloor n/\log_2 3\rfloor$, the remaining global bound is
now a one-dimensional Diophantine approximation problem: prove that
$\bar\varepsilon(n,u(n))$ stays above

```math
\eta_{71}=\log_2\!\left(1+\frac{1}{3\cdot 2^{71}}\right)
```

through the target range.  By the theory of best upper rational
approximations, the minimum of $\bar\varepsilon$ over a finite range is attained at
an upper continued-fraction convergent or semiconvergent of $\log_2 3$.  Thus a
finite-range exclusion proof can proceed by:

1. certifying the needed continued-fraction prefix of $\log_2 3$;
2. listing the finitely many upper convergents and semiconvergents with
   $n\le N$;
3. checking the envelope only at those ratios.

This route is weaker than the exact AB asymptotics studied below, but it is
substantially cleaner for the cycle-exclusion application.  In a current
high-precision check through the last length before the next threatening upper
semiconvergent,

```math
N=114{,}208{,}327{,}603,
```

the largest value of this envelope occurs at

```math
(n,u)=(10{,}439{,}860{,}591,\ 6{,}586{,}818{,}670)
```

with

```math
\log_2\!\left(\frac{1}{3(2^{\bar\varepsilon}-1)}\right)
\approx 67.556<71.
```

That numerical certificate still needs to be rewritten as a formal
continued-fraction / interval-arithmetic proof, but it already shows that the
direct envelope has enough slack to cover the previously targeted
$3\times10^{10}$ range and more.

### Immediate theorem target

For the cycle-length application, the next formal statement can be narrowed to:

**Envelope theorem target.** Let

```math
\lambda=\log_2 3,
\qquad
u(n)=\left\lfloor \frac{n}{\lambda}\right\rfloor.
```

For every

```math
2\le n\le 114{,}208{,}327{,}603,
```

one has

```math
\frac{n}{u(n)}-\lambda
  \ge
\eta_{71}
  =
\log_2\!\left(1+\frac{1}{3\cdot 2^{71}}\right).
```

Once this is certified, the direct envelope gives

```math
M(n,u(n))\le 2^{71}
```

throughout the whole interval.  The remaining proof work is finite and
concrete:

1. enclose $\lambda$ in a rational interval narrow enough to certify the
   continued-fraction prefix through the first upper convergent above the
   target range;
2. use the best-upper-approximation theorem to reduce all $n$ in the interval
   to the finite upper convergent / semiconvergent list;
3. verify the inequality at those candidates with rational interval bounds.

The upper record candidates relevant to the envelope begin

| $n$ | $u$ | envelope $\log_2$ bound |
|---|---|---|
| $24{,}727$ | $15{,}601$ | $28.091$ |
| $125{,}743$ | $79{,}335$ | $32.749$ |
| $301{,}994$ | $190{,}537$ | $39.841$ |
| $17{,}087{,}915$ | $10{,}781{,}274$ | $48.065$ |
| $272{,}500{,}658$ | $171{,}928{,}773$ | $54.830$ |
| $630{,}138{,}897$ | $397{,}573{,}379$ | $60.119$ |
| $10{,}439{,}860{,}591$ | $6{,}586{,}818{,}670$ | $67.556$ |

The next upper semiconvergent is
$n=114{,}208{,}327{,}604$, where the same envelope already exceeds $2^{71}$.

### Rational certificate route

This can be made fully exact without appealing to floating-point arithmetic.
Use

```math
\log a
  =
2\sum_{k=0}^{m-1}\frac{y^{2k+1}}{2k+1}
  + R_m,
\qquad
y=\frac{a-1}{a+1},
```

with

```math
0<R_m<
\frac{2y^{2m+1}}{(2m+1)(1-y^2)}.
```

For $a=2$ and $a=3$, the choice $m=40$ already gives exact rational bounds

```math
L_2<\log 2<U_2,
\qquad
L_3<\log 3<U_3,
```

and therefore

```math
\Lambda_-=\frac{L_3}{U_2}
<
\lambda
<
\frac{U_3}{L_2}
=\Lambda_+.
```

Running the continued-fraction algorithm on the interval
$[\Lambda_-,\Lambda_+]$ certifies the common prefix

```text
[1; 1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5]
```

with exact rational arithmetic.  For

```math
N=114{,}208{,}327{,}603,
\qquad
U=\left\lfloor \frac{N}{\lambda}\right\rfloor
=72{,}057{,}431{,}990,
```

the last upper convergent / semiconvergent with denominator at most $U$ is

```math
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670},
```

and the next upper semiconvergent already has denominator
$72{,}057{,}431{,}991>U$.  The best-upper-approximation theorem then gives, for
every top-row ratio with $n\le N$,

```math
\bar\varepsilon(n,u(n))
\ge
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670}-\lambda.
```

Finally, because $2^{\bar\varepsilon}-1\ge \bar\varepsilon\log 2$, it is enough to check
the exact rational inequality

```math
3\cdot 2^{71}\cdot L_2
\left(
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670}-\Lambda_+
\right)
>1.
```

The current exact arithmetic check gives a left side of approximately $10.887$.
The same check at the next upper semiconvergent gives approximately $0.542$,
which explains why this direct certificate naturally stops there.

## Denominator Near-Misses and Milestones

The function $u(n)=\lfloor n/\log_2 3\rfloor$ is the largest one-count with
$D(n,u)>0$. The denominator becomes unusually small when $n/u$ is an excellent
rational approximation to $\log_2 3$. The important lengths are continued
fraction convergent or semiconvergent milestones of $\log_2 3$, beginning

```text
n = 2, 8, 65, 485, 24727, 125743, ...
```

Empirically, the running maxima of the AB values occur at these milestones.
That is a strong organizing observation, but it still needs proof if used to
replace direct verification over an interval.

At the main convergents, the denominator satisfies behavior close to

```math
D(n,u(n)) \approx \frac{2^n}{n}.
```

The denominator side is the more classical part of the problem: it is governed
by continued-fraction approximation and lower bounds for linear forms in
logarithms.

## Computed Milestones

**Status of $k^*=0$.** The notebook previously hedged the $n=125{,}743$ entry
as a "fast canonical-root upper bound" on the grounds that $k^*=0$ — the claim
that the canonical AB rotation achieves $\rho_{\min,\text{AB}}$ — was only
experimentally observed and not proved.  Lemma A2-bal in
`../ab-minimax/ab-minimax-development-notes.md` now closes that gap: using the Perrin–Restivo
consecutive-conjugate theorem and the `BA → AB` swap identity, it proves that
the upper mechanical root uniquely minimizes the interior suffix-product sum $S$
among conjugates, which is exactly $k^*=0$ in the positive-denominator regime.
Consequently every value in the table below is now the **exact AB minimum**
$\rho_{\min,\text{AB}}/D$, computed via the $O(n)$ float algorithm
`log2_min_x_float` in `notebooks/nb cycles/cycle_length_bound.ipynb`.

**How the running-max milestones are found.** The value $M(n,u(n))$ is not
monotone in $n$: it spikes whenever $D = 2^n - 3^{u(n)}$ is unusually small,
which happens at CF convergents and semiconvergents of $\log_2 3$.  The running
maximum of $M$ over all $n$ is therefore tracked across the full range
$n \le 300{,}000$ and the rows below are the $n$ values where that running
maximum set a new record.  All other $n$ lie strictly below the previous
maximum.

| $n$ | $u$ | $\log_2(M)$ | $\Delta\log_2(M)$ | $\Delta\log_2(n)$ | ratio |
|---|---|---|---|---|---|
| $8$ | $5$ | $4.62$ | — | — | — |
| $65$ | $41$ | $9.76$ | $+5.14$ | $3.02$ | $1.70$ |
| $485$ | $306$ | $16.14$ | $+6.38$ | $2.90$ | $2.20$ |
| $24{,}727$ | $15{,}601$ | $27.62$ | $+11.48$ | $5.67$ | $2.02$ |
| $125{,}743$ | $79{,}335$ | $32.28$ | $+4.66$ | $2.35$ | $1.98$ |
| $301{,}994$ | $190{,}537$ | $39.37$ | $+7.09$ | $1.26$ | $5.62$ |

The first four ratio values hover near $2.0$, consistent with near-quadratic
growth.  The ratio at $n=301{,}994$ is $5.62$, which is larger because this
milestone is of a different character: $n=301{,}994$ is a CF convergent driven
by a small partial quotient (the two 1s in the CF after the large quotient 23),
so the denominator $D$ is exceptionally small — roughly $2^{5.7}$ times smaller
than the $D \approx 2^n/n$ approximation.  That pushes $\log_2 M$ well above
what the smooth near-quadratic trend would predict.  The next **positive**
upper convergent is $n=17{,}087{,}915$; the nearby lower convergent
$16{,}785{,}921$ belongs to the negative-denominator side and is not itself a
top positive row.

The observed ratios strongly support near-quadratic growth rather than an
exponential model, but they do not by themselves prove an asymptotic theorem.
For the finite-range exclusion argument, the direct envelope above is now the
shorter route.

## Two-Factor Decomposition

The AB minimum factors as

```math
M(n,u(n))=\frac{\rho_{\min,\text{AB}}(n,u(n))}{D(n,u(n))}.
```

The two factors have different analytic characters and different proof statuses.

### Factor 1: denominator control

At CF convergent milestones, $D(n,u(n)) = 2^n - 3^{u(n)}$ is small because
$u(n)/n$ is a very good rational approximation to $1/\log_2 3$.  The heuristic
is

```math
D(n,u(n)) \approx \frac{2^n}{n}
\qquad\Longleftrightarrow\qquad
n - \log_2 D \approx \log_2 n.
```

This is essentially classical: at a CF convergent $p/q$ to $\log_2 3$, Baker's
theorem and the CF best-approximation property bound $|p - q\log_2 3|$ from
below, giving the denominator scaling.  The proof route is near-complete.

### Factor 2: numerator scaling

The empirical claim is

```math
\rho_{\min,\text{AB}}(n,u(n)) \approx C \cdot n \cdot 2^n,
```

or equivalently $\log_2(\rho_{\min,\text{AB}}/2^n) \approx \log_2 n$.
The following table tracks the empirical ratio at running-max milestones,
computed from $\log_2 M = \log_2 \rho_{\min,\text{AB}} - \log_2 D$:

| $n$ | $n - \log_2 D$ | $\log_2 n$ | $\log_2(\rho/2^n)$ | $(\log_2(\rho/2^n))/\log_2 n$ |
|---|---|---|---|---|
| $8$ | $4.30$ | $3.00$ | $0.32$ | $0.106$ |
| $65$ | $6.46$ | $6.02$ | $3.31$ | $0.549$ |
| $485$ | $9.94$ | $8.92$ | $6.20$ | $0.695$ |
| $24{,}727$ | $15.75$ | $14.59$ | $11.87$ | $0.814$ |
| $125{,}743$ | $18.06$ | $16.94$ | $14.22$ | $0.839$ |
| $301{,}994$ | $23.89$ | $18.20$ | $15.48$ | $0.851$ |

The ratio $\log_2(\rho_{\min,\text{AB}}/2^n)/\log_2 n$ is increasing and
approaching $1$ slowly.  If this limit is $1$, then
$\log_2 \rho_{\min,\text{AB}} \approx n + \log_2 n$, which combined with
Factor 1 gives

```math
\log_2 M
  \approx
(n + \log_2 n) - (n - \log_2 n)
  =
2 \log_2 n,
```

so $M(n,u(n)) \approx n^2/C$ for some constant $C \approx 3$.

Factor 2 is the new and open part.  It requires understanding why the minimizing
AB rotation produces $\rho_{\min,\text{AB}} \approx Cn \cdot 2^n$.  The
mechanism is now clearer than before: Lemma A2-bal (in
`../ab-minimax/ab-minimax-development-notes.md`) proves that the minimizing rotation of the
canonical AB word is the upper mechanical representative of the Christoffel
conjugate class.  That rotation has a fixed local context (`0101101` in the
tested cases), and its $\rho$ value is a sum of terms $2^j \cdot 3^{c_j}$ over
the one-bits at positions $j$ in that rotation.

### Sub-lemma target: Factor 2 asymptotics

The following is the concrete open sub-lemma whose proof would establish
$M \sim n^2$:

**Sub-lemma F2.** Let $r^*$ denote the upper mechanical rotation of the
canonical AB word $b_{\text{AB}}(n, u(n))$ at a CF convergent milestone.  Then

```math
\rho_{r^*}(b_{\text{AB}}) = \rho_0(\text{canonical})
\sim C \cdot n \cdot 2^n
```

as $n \to \infty$ along CF convergent milestones, for an explicit constant $C$.

**Current status.** The $\sim$ relation is supported by the empirical ratio
table above (the ratio converges to $1$ in the $\log$ sense, meaning $C$ exists
and is positive).  The proof would work as follows:

1. **Identify the rotation $r^*$ analytically.** A2-bal establishes it as the
   lex-largest conjugate of the Christoffel word.  At convergent milestones the
   block structure of this rotation is determined by the CF best-approximation
   pattern, and the positions of the one-bits are governed by the upper
   mechanical sequence $\lceil iq/m \rceil$.
2. **Write $\rho_{r^*}$ as a weighted sum.** The formula is
   $\rho_{r^*} = \sum_{j : b_{(r^*+j)\bmod n}=1} 2^j \cdot 3^{c_j}$,
   where $c_j$ counts the remaining one-bits after position $j$ in the
   rotated word.
3. **Evaluate the sum via the gap-map algebra.** In the common-intercept form
   $G_g(z) = \alpha_g z + 2/3$ with $\alpha_g = (9/8)(3/4)^g$, the fixed point
   is $z^* = 2/3/(1-R)$ and the sum $H_m = \sum Q_j^{-1}$ can be evaluated
   term-by-term using the CF arithmetic of the gap lengths.  At convergent
   milestones the gaps take at most two distinct values, making the sum
   explicit.
4. **Extract the $n \cdot 2^n$ scaling.** The full product $R = (3/4)^a(9/8)^b$
   satisfies $\log_2 R = -(n - u\log_2 3) \cdot \log_2(4/3)^{-1}$... the
   exact coefficient depends on the gap structure at the milestone and requires
   the CF approximation quality of $u/n$ to $1/\log_2 3$.

This is new analytic work.  Steps 1–3 are set up clearly by the existing gap
algebra; step 4 requires combining the CF approximation theory with the
explicit sum formula.

## Open Lemmas and Proof Sketches

The older sharper program decomposed the exact AB value into three gaps.  Those
lemmas remain mathematically useful, but after the direct envelope above they
are no longer all prerequisites for finite-range cycle exclusion.
Computational exploration for them lives in
`notebooks/nb cycles/cycle_bound_proof_gaps.ipynb`.

### Lemma RM: Running-Max Structure

**Statement.** The running maximum of $M(n,u(n))$ over positive-denominator $n$
is achieved only at CF convergents and semiconvergents of $\log_2 3$.
Equivalently, if $n$ is not a CF convergent or semiconvergent, then
$M(n,u(n)) < \max_{n_k \le n} M(n_k,u(n_k))$.

**Why it matters.** This allows the cycle-exclusion argument to check $M$ at
the finite list of CF milestones below $n^*$, rather than at every $n < n^*$.

**Mechanism.** $M = \rho_{\min,\text{AB}}/D$.  The numerator $\rho_{\min,\text{AB}}$
grows smoothly with $n$, so running maxima of $M$ are driven by running minima
of $D$.  Define $\delta(n) = n - u(n)\log_2 3 > 0$; then
$D \approx 2^n \cdot \delta(n) \cdot \ln 2$ for small $\delta$.  Thus $D$ is
minimized exactly when $\delta(n)$ is minimized, i.e. when $u(n)/n$ is a close
rational approximation to $1/\log_2 3$.  By the CF best-approximation theorem,
the best rational approximations to $\log_2 3$ in this sense are exactly the CF
convergents and semiconvergents.

**Computational verification.** All CF convergents and semiconvergents up to
$n = 500{,}000$ were scanned.  A running maximum of $M$ was set at 38 milestones
(a mix of convergents and semiconvergents), and no non-milestone $n$ set a new
running maximum.  Separately, for all $n \le 600$: between every consecutive
pair of CF milestones, no non-milestone $n$ achieved a smaller $\delta(n)$ than
the lower endpoint milestone.

**Remaining proof step.** Convert the CF best-approximation theorem into a
quantitative lower bound $\delta(n) \ge \delta(n_k)$ for all non-milestone $n$
in $[n_k, n_{k+1})$.  This follows from the classical three-distance theorem and
requires Baker's theorem only to handle $n$ outside the computationally verified
range.

---

### Lemma F1: Denominator Scaling

**Statement.** At a CF convergent $n = p_k$, $u = q_k$ of $\log_2 3$ with
$D > 0$,

```math
n - \log_2 D = \log_2\!\left(\frac{q_{k+1}}{\ln 2}\right) + O(1/q_{k+1}),
```

where $q_{k+1}$ is the denominator of the next CF convergent.  In particular,
$n - \log_2 D \approx \log_2 n$ at major convergents.

**Proof sketch.**

1. Write $D = 2^n(1 - 3^u/2^n) = 2^n(1 - 2^{-\delta_k})$ where
   $\delta_k = n - u\log_2 3 > 0$.
2. For small $\delta_k$: $D \approx 2^n \cdot \delta_k \cdot \ln 2$, so
   $n - \log_2 D \approx \log_2(1/\delta_k) - \log_2(\ln 2) = \log_2(1/(\delta_k \ln 2))$.
3. From the CF three-term recurrence:
   $\delta_k = |p_k - q_k \log_2 3| = 1/(q_{k+1} + q_k \theta_{k+1})$
   where $0 < \theta_{k+1} < 1$, so $\delta_k \approx 1/q_{k+1}$.
4. Therefore $n - \log_2 D \approx \log_2(q_{k+1}/\ln 2)$.
5. At a major convergent driven by CF quotient $a_{k+1}$:
   $q_{k+1} \approx a_{k+1} q_k \approx a_{k+1} n/\log_2 3$, giving
   $n - \log_2 D \approx \log_2 n + \log_2(a_{k+1}/(\log_2 3 \cdot \ln 2))$.
   For $a_{k+1} \approx 1$, this is $\approx \log_2 n + 0.05$.

**Computational check.** The formula $n - \log_2 D = \log_2(q_{k+1}/\ln 2)$
matches the computed values to within $O(1/q_{k+1})$ at all tested convergents.

**Remaining proof step.** The CF three-term recurrence is classical and requires
no Baker machinery.  Baker's theorem is needed only to confirm $D \ne 0$ (since
$\log_2 3$ is irrational, $D = 0$ is impossible; Baker gives the effective lower
bound $\delta_k > C/q_k^\kappa$ needed for the running-max argument at
non-computed $n$).

---

### Sub-lemma F2: Numerator Scaling (open)

**Statement.** $\rho_{\min,\text{AB}}(n,u(n)) \sim C \cdot n \cdot 2^n$ as
$n \to \infty$ along CF convergent milestones, with $C = 2^{C_0} \approx 1/6.59$.

**Key identity (exact, sympy-verified).** The full block product satisfies

```math
R = (3/4)^a (9/8)^b = 3^u/2^n,
\qquad 1 - R = D/2^n.
```

*Proof:* $(3/4)^a(9/8)^b = 3^a/2^{2a} \cdot 3^{2b}/2^{3b} = 3^{a+2b}/2^{2a+3b}$,
and $u = a+2b$, $n = 2a+3b$.  Residual confirmed zero by sympy.

**Exact formula for $\rho_0$ (over $\mathbb{Z}$).** Substituting the identity
into $y_0 = R H_m/(2(1-R))$ and using $\rho_0 = (y_0-1)\cdot D$:

```math
\rho_0 = \frac{3^u H_m - 2D}{2}.
```

No approximation is involved; this holds at every $n$.

**Exact $H_m$ in the two-gap case.** At a CF convergent milestone the AB word
has gap sizes $g$ and $g+1$.  Each BA$^g$ group contributes a geometric
sub-sum (sympy `summation`):

```math
H_{\text{group}}(g)
= \tfrac{8}{9}\sum_{k=0}^{g}\bigl(\tfrac{4}{3}\bigr)^k
= 8\bigl[(4/3)^{g+1} - 1\bigr].
```

The full $H_m$ decomposes into $b$ such series weighted by running prefix
products, giving an explicit rational number at each milestone.

**Asymptotic for $\rho_0$.** The Riemann-sum limit (sympy integral):

```math
\frac{H_m}{m} \;\to\; \frac{1-R}{R(-\!\log R)}, \qquad m \to \infty,
```

with Euler–Maclaurin remainder $O(1/n)$.  Using $R = 2^{-n\delta}$,
$-\!\log R = n\delta\ln 2$:

```math
\rho_0 \;\approx\; \frac{2^n \cdot m}{2n\delta\ln 2}.
```

**Structure of $C_0$.** Taking logs and subtracting $\log_2 n$:

```math
C_0 = \log_2(\rho_0/2^n) - \log_2 n
    \approx \log_2(m/n) - 1 - \log_2(\delta_k \cdot n \cdot \ln 2).
```

Exact sympy computation of $\delta_k \cdot q_{k+1}$ (using
`log(3)/log(2)` to 25 digits) shows this product fluctuates in roughly
$(0.3,\, 1.0)$ — it does **not** converge to a single limit.
Consequently $C_0$ varies by $\approx \pm 0.5$ bits across convergents.
The near-constant value $C_0 \approx -2.720$ seen in the empirical table
reflects a near-coincidence among the first several major convergents
(all with small partial quotients), not asymptotic convergence.

**Remaining proof step.** Establish a uniform bound
$C_0 \in [C_{\min}, C_{\max}]$ across all CF convergents.  The CF
three-term recurrence gives

```math
\delta_k \cdot q_{k+1}
= \frac{1}{1 + (q_k/q_{k+1})\,\theta_{k+1}},
\qquad \theta_{k+1} = [0;\,a_{k+2}, a_{k+3},\ldots] \in (0,1),
```

so $\delta_k \cdot q_{k+1} \in (1/2,\, 1)$ uniformly.  Combined with
$m/n \to \log_2 3/(1+\log_2 3)$ and the explicit $a_{k+1}$ dependence of
$n/q_{k+1}$, this gives a provable two-sided bound on $C_0$ that is
sufficient for the downstream threshold estimate.

---

## Current Bounding Routes

1. **Direct AB envelope.**
   Use
   $M(n,u)\le 1/[3(2^{n/u}/3-1)]$ and reduce the global problem to best upper
   approximations of $\log_2 3$.  This is now the most direct route to a formal
   finite-range exclusion theorem.

2. **Exact rho-vector computation.**
   Compute every rotation and divide by the common denominator. This is exact
   and currently practical through the $n=24727$ milestone.

3. **Fast canonical-root computation.**
   Compute $\rho_0/D$ for the canonical AB word.  Lemma A2-bal (in
   `../ab-minimax/ab-minimax-development-notes.md`) proves $k^*=0$ in the positive-denominator
   regime, so this gives the exact AB minimum there, not merely an upper bound.

4. **Competitor-root theory.**
   Characterize affine trough roots for non-balanced competitors.  No longer
   needed to identify the AB root itself, but remains part of the minimax proof
   for $A3'$.

5. **Denominator control (Lemma F1 above).**
   CF three-term recurrence gives $D \approx 2^n/q_{k+1}$; Baker's theorem
   excludes $D = 0$ and provides an effective lower bound for the running-max
   argument.

## Exact Minimax vs. Sufficient Envelope

The AB theorem is interesting in its own right, but the cycle-length application
does not require the exact row maximizer.  For exclusion it would also suffice
to prove a tractable envelope

```math
\min_k \rho_k(b) \le F(n,u)
```

for every parity necklace with fixed $(n,u)$, provided $F(n,u)$ stays small
enough after division by $D=2^n-3^u$.  Such an envelope may be allowed to sit
strictly above the true AB minimax value if the resulting loss in the final
length bound remains acceptable.

This leaves a parallel route open beside the exact theorem:

1. use the exact AB minimax theorem as the sharp structural result;
2. also look for weaker bounds that forget some cyclic ordering information but
   are easier to prove, for example bounds derived from unordered discrepancy
   data, convex relaxations, or coarse control of the trough-rooted suffix sums.

The weaker route is only useful if the lost constant or exponent is small enough
for the downstream exclusion argument, but it may avoid the hardest residual
ordering case in $A3$.

The baseline value

```math
\rho_{\mathrm{abs\,min}}(u)=3^u-2^u
```

is useful for understanding the opposite clumped endpoint of a row, but it is a
lower bound and therefore is not itself a route to the upper bound needed for
cycle exclusion.

## Candidate Threshold

The older smooth-fit heuristic

```math
\log_2 M(n,u(n)) \approx 2\log_2 n + C
```

suggested a crossing near

```math
n \approx 3 \times 10^{10}.
```

The direct envelope gives a different and stronger finite-range picture.  It is
controlled by the next best upper approximation to $\log_2 3$, not by a smooth
curve in $n$.  With the currently computed continued-fraction data, the largest
envelope value before

```math
n=114{,}208{,}327{,}604
```

is the $67.556$-bit value at
$n=10{,}439{,}860{,}591$, while the next upper semiconvergent already exceeds
$2^{71}$.  Thus the direct route, once formalized, would certify at least

```math
n \le 114{,}208{,}327{,}603.
```

This would complement the unconditional Simons--de Weger bound excluding
nontrivial positive integer cycles of length below $17{,}087{,}915$.
The remaining work is no longer a speculative asymptotic estimate; it is the
finite continued-fraction / interval certificate stated above.
