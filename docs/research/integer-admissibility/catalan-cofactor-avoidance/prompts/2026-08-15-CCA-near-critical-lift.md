# CCA Near-Critical Lift — Theory Request

Date: 2026-08-15

For a hypothetical positive cycle,

```math
0<\bar\varepsilon_{n,u}:=\frac nu-\lambda_3
<\log_2\left(1+\frac1{3\cdot2^{71}}\right)
<2.036684\times10^{-22}.
```

Latest higher-row compute on $z=u-1$: at
$u\in\{26,27,28,31,35,39,40\}$, `700,007` uniform or score-directed
proposals gave `389,323` unique exact profile classifications and no global
split-cover hit. At $u=191$, $D=5q$ is squarefree with $q$ prime; among
`25,022` exact uniform nonzero legal profiles, the $p=5$ states were
`0=15,836`, `D=5,160`, `T=4,026`, `O=B=0`. Every `D` profile was classified
at $q$, and all `5,160` full signatures were `5:D|q:0`, with no $q$ contact
and no global hit. These are finite sampled outcomes only.

Verified import adjustments from the last return:

- $B_L$ is now $\mathcal B_u(L)$; $h_r=L_r^{\mathrm K}$;
  $(P_L,Q_L)$ are $(\mathscr P_{2,L},\mathscr P_{3,L})$; tree outdegree
  $d_r$ is $\delta_r$. These changes avoid collisions with canonical boundary,
  sheet, and polynomial notation.
- For squarefree $D$,
  $H_{\mathrm{pair}}^{\mathrm{Ap}}(L)
  =\gcd(D,\mathcal B_u(L)\Omega_\cap(L))$, not a three-way gcd: diagonal and
  off-root prime supports combine by union, hence by product.
- In `CCA-R6`,
  $m\mathcal B_{\min}/D\le k\le m\mathcal B_{\max}/D$; the upper bound is
  weak because equality was not separately excluded.
- The $\tau_m$ recurrence is necessary alone. Its converse also requires
  positive integral residuals, exact valuation budget, terminal cancellation,
  and legal reconstructed heights.
- The single-$5$ theorem assumes the exact off-prime set $\{5\}$; merely
  having $5$ off does not exclude additional off primes. Cyclotomic degree
  costs are exact, but the factor-independence/count model remains heuristic.

Thus the $z=u-1$ bounded lift is structurally informative but remote from the
surviving rows. Seek a row-general, computation-ready analogue on
near-critical closest or record rows, beginning conceptually with
$(n,u)=(217976794617,137528045312)$.

One idea is to give an exact integral lift or separator,
the closure-divisibility implication or the strongest provable sign and
quotient bounds. Given data and above bounds, you may see a more promising
tack toward general row exclusion--pursue the most intelligent tractable path available.
You may propose adversarial or exploratory compute probes.
Try to falsify positivity or boundedness first.
Do not run large scale computations (small calculations fine)
