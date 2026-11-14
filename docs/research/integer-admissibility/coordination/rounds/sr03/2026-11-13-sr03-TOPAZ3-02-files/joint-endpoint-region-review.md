# T3REV1 — Independent review of TOPAZ3/02 Entry 6

Reviewer: **T3REV1**, continuing independent nonauthor lineage.
Date: **2026-11-13 16:25 -0800 (America/Los_Angeles)**.
Scope: exact Entry 6, candidate T3-P, equations (T3.94)–(T3.105).
TOPAZ3 and T3JNT1 developed the fixed-count result; T3NAT1 additionally
challenged the growing-count construction. This reviewer is a nonauthor
and supplied no construction.

## Pin and disposition

Reviewed whole work-file SHA-256:

```text
4fba55a1bed66481ccc41cb04dff59cc8f8773a283b2ac173962806e92c63df2
```

Publication identifiers supplied by TOPAZ3:

```text
Git blob: 123043956c44b61b0e34978e5b23585f7795d4f5
Commit:   1e3591d7c4c0413fb37c1bd401f3407a5e5fe81b
```

**ACCEPT Entry 6 as written.** The complete closed joint region,
its zero-endpoint-height boundary, the returning-height fraction
frontier, its sharp common fraction and equality conditions, and
the explicit growing-count relative-return family are valid.
No mathematical proof repair is requested.

This verdict reuses the unchanged reviewed fixed-run duration/product
theorems and full native cylinder from TOPAZ3/01, frozen blob
7ffaa28c6a1efb75acb968b04e9813517868f557, and the separately reviewed
/02 Entries 3 and 5. It independently checks the new projection,
boundary realization, equality analysis and uniform finite estimates.

The adopted SRRP-R2 horizon estimate is reused with its existing
scope. No growing-dimension Evertse theorem or constant is assumed.
An unwritten canonical consolidation is outside this receipt.

## 1. Necessity of the joint region

The fixed-count domain retains all selected $H_i\to\infty$,
convergence of the fractions, and convergence of the final shifted
logarithmic-height ratio. The inherited product theorem therefore
gives $P\le\lambda$.

The duration bound makes the finitely many normalized physical
coordinates bounded. On any convergent subsequence, the exact
multiplicative height recurrence gives

```math
\gamma=P-\sum_{i=0}^{r-2}P_i v_i.
```

Its additive version gives
$\gamma=1-S+\lambda U=1+\beta U-V$.
Since $S\le1$, one has $U\le1-V$ and hence
$\gamma\le\lambda(1-V)$, or $V\le1-\gamma/\lambda$.

Every factor $\mu_i$ is at least one, so $P_i\le P_0$.
Consequently

```math
0\le\gamma\le P,\qquad
P-\gamma=\sum_iP_i v_i
\le P_0V\le P_0(1-\gamma/\lambda).
```

Rearranging the last inequality gives exactly
$(\gamma+\lambda\beta\xi_0)P_0\le\lambda\gamma$.
Thus all parts of (T3.94) are necessary. The argument does not
presume convergence of the physical profile on the original
sequence: the resulting restrictions involve only the given
$\gamma$ and $\xi$ and hold on every chosen subsequence.

## 2. Positive-height sufficiency

For $\gamma>0$, the proposed heights satisfy

```math
h_1=\mu_0-v_0,\qquad
h_{i+1}=\mu_i h_i\quad(i\ge1),\qquad
\mu_{r-1}h_{r-1}=\gamma.
```

Thus they are consistent with one leading physical profile.
The inequality $\gamma\le P$ is precisely the condition $v_0\ge0$.
All other profile coordinates are nonnegative.

Summing $u_i=\xi_i h_i$ in the tail telescopes to
$(\gamma-\gamma/P_0)/\beta$. This verifies every formula in (T3.97),
including

```math
S=1+\lambda\xi_0+\frac{\gamma}{\beta}
-\frac{\lambda\gamma}{\beta P_0}.
```

The condition $S\le1$ is exactly the last inequality of (T3.94).
The profile is therefore in the already proved physical simplex.

All denominator products in the definition of $h_i$ are at most
$P\le\lambda$, so $h_i\ge\gamma/\lambda>0$ for $i\ge1$.
The existing native physical-profile construction consequently
recovers every target fraction by ordinary division.
It produces growing odd-run lengths. General positive-$\gamma$
attainment does not require all separators to grow; that stronger
claim is made later only when Entry 5 is applied.

## 3. The zero-height boundary is native

At $\gamma=0$, the last inequality in (T3.94) forces $\xi_0=0$;
the remaining condition is $P_0\le\lambda$.
The tail parameters have
$\sum_{i\ge1}\theta_i=S_{\rm tail}\le1$.

The specified tail duration is

```math
N_{\rm tail}
=S_{\rm tail}m+(r-1)\lfloor\sqrt m\rfloor+O_r(1).
```

The prescribed $a_0$ and $c_0=m^2$ are positive. One lift of the full
native cylinder gives $H_0=N+\kappa\sim m^2$.
The exact first connector recurrence then yields

```math
H_1=\lambda a_0+N_{\rm tail}+\kappa+\delta_0
=m+O_r(\sqrt m).
```

This remains true for both $S_{\rm tail}=0$ and $S_{\rm tail}=1$.
Subsequent unit separators give
$H_i/m\to p_i$ and $a_i/H_i\to\theta_i/p_i=\xi_i$.
The first fraction tends to zero, and the final shifted logarithm
has $J/m\to P_0$.

Every odd-run length is at least of square-root order, and every
tail entrance is of order $m$ in logarithmic height. Thus all actual
selected heights grow while $J/H_0\to0$. This realizes the closed
boundary without substituting bounded cycle entrances.

This is distinct from the prior collapsed-height counterexample:
a zero normalized height does not violate the all-entrances-growing
guard when its actual scale still diverges.

## 4. Returning-height fraction region and actual relative return

At $\gamma=1$, the final inequality in (T3.94) is (T3.99).
It already implies $P\le\lambda$ because
$1+\lambda\beta\xi_0\ge1+\beta\xi_0$.
Also $P\ge1$ automatically. Hence no additional joint-region
condition has been lost.

The stronger first factor is strictly larger when $\xi_0>0$.
This is an endpoint-conditioned restriction, not a replacement
for the unrestricted product law on other endpoint-height classes.

For the realizing profile at $\gamma=1$,

```math
\beta U=\beta\xi_0+1-1/P_0
=\mu_0-1/P_0=V.
```

Thus the physical profile lies in Entry 5's critical slice.
Every $h_i$ is positive, so Entry 5's actual relative-return
construction preserves the desired fractions. This also includes
the all-zero fraction target, where its separate zero-profile
construction is needed.

Consequently the displayed region is complete both for returning
leading logarithmic height and for actual weak relative return
at the selected peak. The sufficiency for the latter predicate is
proved by construction, not inferred merely from $J/H_0\to1$.

## 5. Sharp common fraction and fixed-count equality conditions

The function

```math
f_r(t)=(1+\lambda\beta t)(1+\beta t)^{r-1}
```

is strictly increasing for $t\ge0$, begins below $\lambda$, and
exceeds $\lambda$ at $\sigma_r$. It therefore has the unique root
$0<\tau_r<\sigma_r$ claimed in (T3.100).
The displayed rationalized expression for $\tau_2$ is the positive
root of
$\lambda\beta t^2+(1+\lambda)t-1=0$.

The common-minimum upper bound follows by taking a maximizing
convergent subsequence and using monotonicity in every coordinate.
The balanced vector with all fractions $\tau_r$ is attained by
Entry 5, so the constant is sharp for the stated endpoint class.

If the minimum actually tends to $\tau_r$, every cluster vector has
all coordinates at least $\tau_r$. Strict coordinate monotonicity
forces all of them to equal $\tau_r$, hence the whole fraction
vector converges to that balanced vector.

At this vector the frontier equality gives

```math
P-1=P_0\beta/\lambda.
```

The two inequalities
$P-1\le P_0V\le P_0\beta/\lambda$
must therefore both be equalities on every physical-profile
subsequence. Thus $V=\beta/\lambda$, and

```math
\sum_i(P_0-P_i)v_i=0.
```

Every coefficient with $i\ge1$ is strictly positive because
$\tau_r>0$. Therefore all later macroscopic separators vanish and
$v_0=\beta/\lambda$.
The critical equality then gives $U=1/\lambda$ and $S=1$.
This proves all three conclusions in (T3.101).

The source correctly requires actual convergence of the common
minimum for whole-sequence equality conclusions. A bare limsup
would justify them only on maximizing subsequences.

## 6. Growing targets and positive exact allocations

Taking logarithms of the equation for $\tau_r$, and using
$\tau_r\le1/r$, gives

```math
r\beta\tau_r=\ln\lambda+O(1/r).
```

Together with the elementary expansion for $\sigma_r$, this proves
$\tau_r/\sigma_r\to1$.

The targets in (T3.102) are the balanced critical profile:
$h_1=\mu-\beta/\lambda$ follows from the defining root equation,
the tail recurrence is $h_{i+1}=\mu h_i$, and
$\sum_i u_i=1/\lambda$.

The lower bound stated in the source is valid. In particular,

```math
\tau_r\ge\frac{\ln\lambda}{\beta(r-1+\lambda)}
\ge\frac1{\lambda^2r}>\frac1{4r},
\qquad h_i\ge1/\lambda.
```

Here one uses $\ln\lambda\ge\beta/\lambda$ and
$r-1+\lambda\le\lambda r$.

All nonreservoir odd lengths are of order at least $b/r$,
while the subtraction from the first odd reservoir is at most
$(r-1)\sqrt b$. Their ratio is controlled by
$r^2/\sqrt b\le1/r$. Thus all odd lengths are positive and grow.
The first separator is $\beta b+O(r\sqrt b)$, and every other
separator equals $\lfloor\sqrt b\rfloor$, so they also grow.

The formulas give the exact totals $B=b$, $C=n-b$, $N=n$.
The one-lift cylinder therefore has $H_0=n+\kappa$.
No asymptotic theorem with a growing dimension is used to obtain
these counts or this size.

## 7. Exact errors and the constant in (T3.104)

For $i\ge1$, write
$\gamma_i=s-\{\lambda u_i b\}\in(s-1,s]$.
Then the first odd-run error is exactly
$-\sum_{i\ge1}\gamma_i$.
The first separator error from its target $\beta b$ is
$\epsilon-(r-2)s$.

Substitution into the exact recurrence gives
$e_0=\epsilon+\kappa$ and, for $i\ge1$,

```math
e_i=\kappa-\beta\sum_{j=i}^{r-1}\gamma_j
 +(r-1-i)s+\sum_{j<i}\delta_j.
```

All signs and summation endpoints in the source are correct.
Since $0<\delta_j<1$, $0<\gamma_j\le s$, and $\beta<1$,
one has $|e_i|<2+3rs$.
Also $|e_0|<3$.

The lower denominator estimate $H_i>b$ is justified independently
of these error estimates. The word contains exactly $C=n-b$ even
steps, and shifted states lose at most a factor two per even step.
Thus every actual state satisfies

```math
z+1\ge2^{H_0-C}=2^{b+\kappa},
```

so every entrance height is at least $b+\kappa>b$.
Using this fact here creates no circular dependence on (T3.104).

For a later run, exact cancellation of the target terms gives

```math
\left|\frac{\alpha_i}{\tau_r}-1\right|
=\frac{|\gamma_i/\tau_r-e_i|}{H_i}
<\frac{7rs+2}{b}.
```

For the first run, the corresponding bound is

```math
\left|\frac{\alpha_0}{\tau_r}-1\right|
<\frac{4r(r-1)s+3}{b}.
```

Since $s\le\sqrt b$, $r\ge2$, and $b\ge r^6$, both displayed
bounds are at most $5r^2/\sqrt b$. Hence the explicit constant and
the subsequent inequality $5r^2/\sqrt b\le5/r$ are valid.

The error in each normalized entrance height is
$O(r/\sqrt b)$, uniformly over the entire array. In particular,
the relative entrance heights are bounded away from zero; the
construction does not exploit a relatively collapsing seam.

## 8. Actual relative return and growing-array conclusions

The exact whole-path counts satisfy
$|n-\lambda b|<1/b$, while the minimum-state bound gives

```math
0<\mathcal C
<\frac{b}{3(2^{b+\kappa}-1)}.
```

The exact product identity therefore yields
$\ln(y/x)=O(1/b)$, and hence $y/x=1+O(1/b)$,
with a constant independent of the growing run count.
Parity makes the selected error nonzero.

Bit precision diverges. Since $H_0=n+\kappa$ and
$\log_2x=H_0+o(1)$, the selected time lies eventually in the
SRRP-R2 horizon with coefficient two. That theorem is uniform
over words in this horizon and does not require a fixed run count.
It gives positive selected normalized quality tending to zero.

Finally,
$\tau_r/\sigma_r\to1$ together with the uniform error bound gives
$\max_i|\alpha_i/\sigma_r-1|\to0$.
The exact counts and sizes give $N/H_0\to1$, while

```math
\frac{c_0}{H_0}
=\frac{\beta b+\epsilon-(r-2)s}{\lambda b+\epsilon+\kappa}
\longrightarrow\frac{\beta}{\lambda}.
```

All minimum odd lengths, even lengths, entrance heights and actual
states grow. Thus every predicate in (T3.105) holds on one native
family.

## 9. What the counterexample establishes

The family is a valid counterexample to the proposed uniform
equality-rigidity extension: growing-count relative approach to
$\sigma_r$ does not force every separator to be $o(H_0)$.
It retains a positive first-separator proportion, actual relative
return, and uniformly noncollapsing entrance-height ratios.

The explanation through the vanishing coefficient $\lambda-P_0$
is consistent with the exact fixed-count identity. In the target
family $P_0=\lambda/(1+\lambda\beta\tau_r)\to\lambda$, and the
uniform fraction estimates preserve that limit for the native
array.

This does not prove or refute the universal upper-rate claim
$\min_i\alpha_i\le(1+o(1))\sigma_r$ under a uniform minimum-height
guard. It is an attaining construction and a failure of a further
equality conclusion. It also does not supply positive limiting
normalized return quality or an all-time closest-point statement.

No repository, board, canonical source or owned work file was edited.
No numerical or formal run was performed. All acceptance is tied
to the exact Entry 6 assembly pinned above.

