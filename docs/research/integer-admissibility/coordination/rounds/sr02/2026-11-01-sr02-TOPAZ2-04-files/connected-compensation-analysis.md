# TOPAZ2/04 — A joined high-sector correction control and its exact admission gap

**Author:** internal task `connected_adversary`, materially contributing to TOPAZ2/04.  
**Status:** analytic candidate / strongest-prior comparison; not independently reviewed here. No research computation, trajectory execution, or new numerical certificate was performed. The displayed small arithmetic is part of the proof.  
**Scope:** direction 03's fixed row `(n,u)=(10456,6597)`. The control below is a positive rational affine branch profile, not an ordinary-integer Collatz cycle. Its native lifts are genuine finite integer paths and have a nonzero endpoint deficit.

## 1. Source pins and why this control is useful

Read source revisions:

| Source | Blob | Exact use |
|---|---|---|
| SR02 direction 03 | `5b2bea5da1f5cb8d0cb2406187b5c587a217c6ba` | Same-cycle correction demand; no transfer from relaxed inventories to actual trajectories |
| AGATE2/03, section 5 | `8744f5dbb1a9b6fa677f8b4055e806f5dcf5817d` | A8's mismatch: E64 ceiling 68052 versus the useful occupancy-demand height; inherited `eta<1/604` |
| QUARTZ2/02, Entries 2–3 and 8 | `514737650c76d625a2bf86266f62ea0635e9ee70` | Genuine native first-hit controls, finite-factor injection, retained scalar feasibility, `F_u/D<960000` and `eta>733/640000` |
| SR01 native-placement results, common context and R1–R2 | `94c51247dee8be2cc1463d585cac57c8612497fb` | Full-word native cylinder; first-hit floor reference; `gcd(n,u)=1`; root/canonical-cut distinctions |
| SR01 attainment results, R3 | `dda26f5427b55aac9c179a15e02db4944cf015a2` | Existing joined rational profiles below 68052 or below 10000 and their failed native gates |
| TOPAZ1/11 placement addendum, sections 3–4 | `a181b5e00fbc8b61aef64abf319119207e455142` | Existing same-height proper-hit rational return controls; exact integer-gap admission remains unpaid |

This note does not claim that rational affine closure is new. Its useful extra receipt is explicit: a single full-first-hit profile can pay the exact fixed-row correction entirely above 68052, while its global minimum lies strictly inside the selected higher-minimum full-hit numerical cap 930707. Thus adding connected affine edges to a free real inventory still does not by itself repair A8's height-domain mismatch. The exact additional integer condition is exhibited rather than suppressed.

## 2. One-step advancement of the mechanical reference

Write

```math
\lambda=\log_2 3,\quad R=3^u/2^n,\quad
\eta=R^{-1}-1>0,\quad D=2^n-3^u.
```

The adopted fixed-row arithmetic gives `n=ceil(u lambda)`. Set

```math
f_t=\lfloor t\lambda\rfloor,\qquad
F=\sum_{t=0}^{u-1}3^{u-1-t}2^{f_t},\qquad
\sigma_0=F/3^u,\qquad \xi_0=F/D=\sigma_0/\eta.
```

Define a new full word `W` by odd positions

```math
p_0=0,\quad p_1=1,\quad p_t=f_t-1\quad(2\le t<u).
\tag{C24.1}
```

Equivalently `p_t=max(t,f_t-1)`. Indeed `lambda>3/2`, so `f_t-1>=t` for `t>=2`. The positions increase strictly, satisfy `t<=p_t<=f_t`, and remain below `n`. Consequently the word is first-hit: all its nonempty proper prefix coefficients exceed one. To see this directly, if a proper boundary `j` has seen `a<u` odd sources and had `j>a lambda`, the next odd position would satisfy both `p_a>=j` and `p_a<=floor(a lambda)<j`, a contradiction. If `a=u`, then `j<=n-1=floor(u lambda)<u lambda`, also excluding contraction.

The normalized affine numerator is exactly

```math
\sigma_1:=\rho(W)/3^u
=\frac12\sigma_0+\frac12\left(\frac13+\frac29\right)
=\frac12\sigma_0+\frac5{18}.
\tag{C24.2}
```

Only the first two positions were not moved one step earlier. Its unique positive fixed point is therefore

```math
\xi:=\rho(W)/D
=\frac12\xi_0+\frac5{18\eta}.
\tag{C24.3}
```

This is one specified word and one specified rational profile; there is no interpolation between different words or independently selected observations.

## 3. Effective height interval, actual affine joins, and exact correction

For every `t`, `2^{f_t}>3^t/2`, so `sigma_0>u/6`. The inherited strict bound `eta<1/604` gives

```math
\xi_0>6597\cdot604/6=664098,
\qquad \xi>332049.
```

The already certified `xi_0<960000` and `eta>733/640000` yield

```math
\xi<480000+\frac{5\cdot640000}{18\cdot733}<480243.
\tag{C24.4}
```

The last comparison is exact: `5*640000=3200000` and `243*18*733=3206142`. Thus

```math
68052<332049<\xi<480243<930707.
```

For a prefix of length `j`, denote its coefficient and normalized offset by

```math
C_j=3^{a_j}/2^j,\qquad
\sigma_j=\sum_{t<a_j}2^{p_t}/3^{t+1}.
```

Its positive state is `X_j=C_j(xi+sigma_j)`. Hence every proper state satisfies `X_j>xi`; the displayed entrance is the unique global minimum. Also `p_t>=f_t-1` implies that the coefficient immediately after any odd step is strictly less than 6; intervening even steps only decrease it. Therefore

```math
\xi\le X_j<6(\xi+\sigma_1)=6(1+\eta)\xi<12\cdot480243<2^{23}
\quad(0\le j<n).
\tag{C24.5}
```

All branch equations and all numerical joins are exact, and `X_n=xi`. Telescoping the positive state ratios gives

```math
\sum_{j:W_j=1}\log\left(1+\frac1{3X_j}\right)
=n\log2-u\log3=\log(1+\eta).
\tag{C24.6}
```

Every summand comes from an actually visited state of this same **affine profile**, and every state is above 332049. The numerical full-hit root cap is paid. The scalar numerator lower envelope is also paid because `p_t>=t`. The selected full-hit numerator upper bound is paid because its strict real root threshold exceeds the reported integer cap 930707, whereas `xi<480243`.

What has **not** been paid is ordinary-integer admission, its entrance residues, or the simultaneous discrete native-factor placements. In particular this is not a witness to QUARTZ2's integer-root scalar tuple: it is a witness to the real affine version of the numerical inequalities. No distinctness of all rational source values is asserted.

## 4. Why integer attachment fails: the long mechanical core

The missing integer condition is consequential, not a vague caveat. Let `V` be the infinite mechanical coding with ones at `f_t`. On the interval of source indices

```math
2\le j<n-2,
```

the word `W` agrees with `V` shifted one place to the left. The only head corrections were `p_0,p_1`; the excluded next mechanical one is at `f_u=n-1`, which after shifting would lie at `n-2`, outside this interval. The core therefore has length `n-4=10452`.

A mechanical word has at most `b+1` distinct factors of length `b`: its circle coding partitions the intercept circle at at most `b+1` translated thresholds. With `b=23`, the core contains 10430 length-23 windows but at most 24 factor types.

Suppose, for contradiction, that `xi` were an ordinary integer. Exact full closure would force every prescribed branch to be native: a first parity error creates a dyadic denominator that later multiplication by three and division by two cannot remove. The orbit would be an actual integer cycle. Since `gcd(n,u)=1`, its least period is `n`, so all `n` source values are distinct. Equal native factors of length 23 force equal source residues modulo `2^23`; by (C24.5), both positive sources are less than `2^23`, so they would be equal. The repeated core factor contradicts distinctness.

Thus `xi` is not integral. This is the existing factor-injectivity mechanism used in QUARTZ2/02 Q3-W and native factor-capacity priors, applied to the displayed control; it is not a new row exclusion or a new independent correction charge. Nor does this proof identify a new universal bound on high-sector occupancy: it exploits this control's very long low-complexity core.

## 5. Genuine native lifts: exact compensation and exact shortfall

Let

```math
r=[-3^{-u}\rho(W)]_{2^n},\qquad x_k=r+2^n k.
```

For every integer `k>=1`, all `n` edges of `W` beginning at `x_k` are genuine native integer edges. Since `x_k>=2^n>xi`, every proper state exceeds `x_k`, while the endpoint is

```math
y_k=R x_k+(1-R)\xi<x_k.
```

Thus the native lift is a complete connected first-descent path, with all forward and backward admission gates along that same path paid. Its minimum through time `n` is `y_k`, and its source peak obeys

```math
\max_{0\le j<n}T^j(x_k)<6(x_k+\sigma_1).
```

Its exact signed error and correction are

```math
y_k-x_k=-(1-R)(x_k-\xi),
```

```math
\mathcal C(x_k)
=\log\left(\frac{y_k}{R x_k}\right)
=\log\left(1+\frac{\eta\xi}{x_k}\right)
<\log(1+\eta).
\tag{C24.7}
```

The missing return correction is exactly

```math
\log(1+\eta)-\mathcal C(x_k)=\log(x_k/y_k)>0.
\tag{C24.8}
```

This family is unbounded and fully native, but its endpoint error grows linearly with its entrance; it is not a high-precision counterfamily. It is the same affine-cylinder lifting mechanism already present in Q3-C/Q3-W, used here to display both sides of the same-word admission problem. The rational root pays closure and the fixed-row correction at a permitted height; the actual integer lifts pay the entire path and its native gates at much greater height and have a quantified shortfall. The two witnesses must not be combined.

If three-free paths are desired as a separate retained condition, restrict `k` to either residue modulo 3 that makes `x_k` prime to three; `2^n` is invertible modulo 3 and native forward steps preserve that condition. This does not change the height or error conclusions.

## 6. Disposition and next discriminator

**Retain as a scoped method-limit receipt:** exact affine connectivity, full first-hit structure, the fixed row, a high minimum inside the selected numerical cap, and the entire correction budget coexist. These conditions alone cannot force a visit into the E64 strip. The native factor obstruction demonstrates exactly why this particular control does not enter the true target.

**Absorb the underlying mechanisms:** rational full-word closure is already in SRAT-R3; native cylinder lifts and the low-complexity factor obstruction are already in QUARTZ2/02. This note claims no independent conservation law, no new minimum floor, no new class of actual cycles, and no all-time precision bound.

**Distinct remaining discriminator:** any proposed high-sector supply inequality must retain integer placement on the same path at the heights where the correction is supplied. To challenge it constructively, vary the long mechanical core enough to evade factor injectivity while retaining the low rational root, and then test the exact native root/return condition. The word's large set of independently modified positions cannot be treated as independent native entrance choices. No existence of such an integer attachment or high-precision family is established here.
