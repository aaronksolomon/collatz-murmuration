# Internal independent audit: rational valuations, PUMA absorption, and OAK scope

Private noncoauthor analytic audit for OTTER12. No computation, remote writes,
identity claims, or canonical promotion.

## Frozen objects and scope

- PUMA12/03, `otter-peer-puma3.md`, VDH formulas and binary collision bounds.
- PUMA12/04, `otter-peer-puma4.md`, at main
  `f5b692663f1b22023ba5de0f646145611b1eb164`, blob
  `14b5caaae595a051824af1388c9ce2746bbc5833`: BAD1, BAD2 and BAE already
  supply the binary exact decoders and autocorrelation absorption. Credit
  these to the latest PUMA owner revision.
- OAK02/04, `otter-peer-oak4.md`, same inspected main, blob
  `4f8c7326f1dcde5159f2ff6c75ff589268ee2bba`: audit only M10 and the
  rational-versus-integral scope interpretation, not the complete numerical
  M11--M13 chain.
- Root's PV rational-domain extension, bispecial-factor conversion, and
  subsequent all-alphabet fixed-lag transport derivation.

Use one primitive cyclic exponent word `e_t>=1` with `D=2^n-3^u>0`, and
its one positive rational periodic solution. Its common reduced denominator
`q` is coprime to 6. Each state is 2-adically odd, each state is a 3-adic
unit, and its actual rational valuation is `v2(3X_t+1)=e_t`. Primitivity
ensures distinct states at distinct phases; all valuations of their
differences below are finite.

## 1. Accepted general forward valuation formula

Let `i!=j` and let `ell` be the longest common forward exponent prefix:


```math
e_{i+k}=e_{j+k}\quad(0\le k<\ell),\qquad
e_{i+\ell}\ne e_{j+\ell}.
```


Then


```math
\boxed{
v_2(X_i-X_j)
=\sum_{k=0}^{\ell-1}e_{i+k}
 +\min(e_{i+\ell},e_{j+\ell}).
}
\tag{PV-A1}
```


**Check.** At the first mismatch, the valuations of `3X+1` differ, so
the valuation of their difference is the smaller one. Each preceding
common branch multiplies the state difference by `3/2^e`, subtracting `e`
from its forward dyadic valuation. Pulling back across the common block
gives PV-A1. No positive-integer realization was used.

For the alphabet `{1,2}`, the minimum at the first mismatch is one, giving
PUMA12-BAD2. This binary identity is already the owner's latest prior.

## 2. Accepted binary backward valuation formula

Let `ell_minus` be the longest common backward exponent block at phases
`i,j`. On the binary alphabet,


```math
\boxed{v_3(X_i-X_j)=\ell^-_{i,j}.}
\tag{PV-A2}
```


**Check.** At the entrances of the maximal common past blocks, incoming
exponents differ and therefore have opposite parity. Their states are
different modulo 3, since `X_t=2^{-e_{t-1}} mod3`. Transport through each
common branch adds exactly one to the triadic valuation. This gives the
formula without integrality. It is PUMA12-BAD1 extended to the rational
domain above.

For a general alphabet, different incoming exponents of the same parity
can still give congruent entrance states modulo 3. Therefore the bare
backward-prefix-length formula is not a general-alphabet equality.

## 3. Bispecial interpretation and the exact ceiling

A cyclic factor is bispecial here if two actual occurrences have different
left extensions and different right extensions. The two occurrences may
overlap; no disjointness is claimed.

### Triadic selected pair

For a binary cross-outgoing pair with `e_i!=e_j`, let its exact triadic
depth be `k`. PV-A2 gives an identical past factor of length `k` at the two
phases. Its right extensions differ by the pair's selection, and its left
extensions differ by maximality of the common past. Thus that same pair
realizes a bispecial past factor of length `k`.

The PUMA VDH pair with depth at least `K3` therefore produces a bispecial
factor of length at least `K3` on the SAME cyclic word.

### Dyadic selected pair

For a binary cross-incoming pair, `e_{i-1}!=e_{j-1}`. Its maximal common
forward factor has different left extensions by selection and different
right extensions by maximality. It is therefore bispecial at those same
two occurrences. If it has length `ell`, PV-A1 gives


```math
v_2(X_i-X_j)=1+\sum_{k=0}^{\ell-1}e_{i+k}\le1+2\ell.
```


Consequently the depth-at-least-`K2` pair forces


```math
\boxed{\ell\ge\left\lceil\frac{K_2-1}{2}\right\rceil.}
\tag{PV-A3}
```


The subtraction of one is essential: the first mismatching binary exponent
contributes one dyadic valuation without contributing a matching symbol.

These two arguments need not select the same pair or the same factor.
They establish two bispecial requirements on one common word, not a joint
two-prime collision at one selected event.

## 4. VDH and deep collisions survive the rational relaxation

The branch-class Vandermonde relation remains exactly valid for rational
states. Since the denominator is a unit at 2 and 3, its two prime valuations
and the binary collision-depth pigeonholes are unchanged. Equivalently,
PUMA12-BAD1/BAD2/BAE show that the binary depths and energies already come
from cyclic context overlap in the primitive word.

The additional integer-sensitive implication is the real-size lower bound.
With a common denominator `q`, write `X_i=A_i/q`. A nonzero difference
with valuation at least `K` at prime `p=2` or 3 only gives


```math
|X_i-X_j|\ge p^K/q.
```


Thus the rational form of the PUMA diameter statement is


```math
\operatorname{diam}(S)
\ge\frac{\max(3^{K_3},2^{K_2})}{q}.
\tag{PV-A4}
```


The integer target has `q=1`. A rational mechanical control has `q=D` by
OTTER's independently checked MD1, so the same deep prime collisions can
coexist with its narrow real range. This does not settle whether a new
selected target window can make the integer diameter requirement impossible.

## 5. Accepted root all-alphabet fixed-lag extension

This extends the transport interpretation beyond PUMA12/04's binary BAE.
It is not credited as a new binary result.

Fix a nonzero cyclic lag `d` and put


```math
\delta_t=\mathbf1_{e_t\ne e_{t+d}},\quad
M_d=\{t:\delta_t=1\},\quad I_d=M_d+1,
\quad v_t^{(p)}=v_p(X_t-X_{t+d}).
```


Primitivity makes `M_d` nonempty. The set `M_d` indexes outgoing exponent
mismatches; `I_d` indexes incoming exponent mismatches. At every matching
link,


```math
v_{t+1}^{(2)}=v_t^{(2)}-e_t,\qquad
v_{t+1}^{(3)}=v_t^{(3)}+1.
\tag{PV-A5}
```


### Dyadic transport: complete word-only absorption

At an outgoing mismatch,
`v_t^(2)=min(e_t,e_{t+d})`. Sum the increments of the cyclic valuation
sequence. Their sum is zero, so


```math
\boxed{
\sum_{t\in M_d}v_{t+1}^{(2)}
=\sum_{t\in M_d}\min(e_t,e_{t+d})
+\sum_{t\notin M_d}e_t.
}
\tag{PV-A6}
```


This is exact for every alphabet. Summing over nonzero lags and dividing
by two gives


```math
v_2(\Gamma_{\rm in})
=\sum_b b\binom{n_b}{2}
+\sum_{b<c}b\,n_bn_c,
```


the full general-alphabet dyadic VDH energy. Its right side is purely the
word's exponent inventory; there is no new positive net dyadic remainder
after this complete context accounting.

### Triadic transport: the residual is the same incoming alias energy

For each outgoing mismatch `t`, let `p(t)` be the previous outgoing
mismatch in cyclic order and set `s(t)=p(t)+1`. Let `r(t)` be the number
of matching links strictly between `p(t)` and `t`. Transport through that
matching run gives


```math
v_t^{(3)}=r(t)+v_{s(t)}^{(3)}.
\tag{PV-A7}
```


The map `t -> s(t)` is a bijection from `M_d` to `I_d`. The matching runs
partition all matching sites, so their lengths sum to `u-|M_d|`. Hence


```math
\boxed{
\sum_{t\in M_d}v_t^{(3)}
=u-|M_d|+\sum_{s\in I_d}v_s^{(3)}.
}
\tag{PV-A8}
```


After summing over lags and dividing by two this is


```math
v_3(\Gamma_{\rm out})
=\sum_b\binom{n_b}{2}+v_3(\Gamma_{\rm in}).
```


If the mismatching incoming exponent pair has opposite parity, its residual
valuation is zero. If its exponents have the same parity, the residual can
be positive. But the residual appearing after subtraction of each maximal
matching-past length is exactly the incoming residual transported by the
displayed bijection. It is not an additional net energy created at closure.

### Scope of the accepted extension

This resolves a global accounting question; it does not show that arbitrary
alias data are realizable. The run-entrance bijection need not preserve a
chosen height, root interval, particular outgoing exponent cell, or another
finer selector. Individual alias residuals can be positive and can interact
with additional same-target restrictions. A genuinely new selected upper
bound could still matter. No universal no-go theorem follows from the
absence of a new global net remainder.

## 6. OAK02/04 M10: accepted identity, refuted rational-exclusion interpretation

Let a maximal run of `e=1` begin at phase `t` and have length `r`, ending
at a state whose outgoing exponent is at least two. On the rational cycle,
that terminal state still obeys


```math
3X_{t+r}+1=0\pmod4,
\quad X_{t+r}=1\pmod4,
\quad v_2(X_{t+r}+1)=1.
```


The exact run recurrence is


```math
X_{t+r}+1=(3/2)^r(X_t+1).
```


It follows, on the rational cycle just as on the integer cycle, that


```math
\boxed{
v_2(X_t+1)=r+1,\qquad
X_t=2^{r+1}-1\pmod{2^{r+2}}.
}
\tag{PV-A9}
```


The modulus has its ordinary meaning for rational numbers with odd
denominators. Therefore OAK02/04's sentence that this valuation and fiber
are absent from OAK02/03 is **false**. The exact identity M10 is valid;
its interpretation as a new integer-only coordinate needs correction.

More concretely, OAK02/03 has `L=0` and isolated mechanical zero gaps, so
its nonroot reset phases all have `(h,r)=(0,1)`. Their rational states are
all `3 mod8`, share the same one-step affine law, and carry OAK's stated
more-than-19.8% reset clock mass. Thus a macroscopic fixed `(h,r)` 2-adic
fiber is explicitly present in that rational control.

### Where integrality actually enters the OAK capacity argument

For positive integers, `v2(X+1)=r+1` implies `X+1>=2^{r+1}`. For a common
odd rational denominator `q`, the available lower bound is only
`X+1>=2^{r+1}/q`. Thus a real upper bound gives OAK's short run cap only
when the denominator is one.

Similarly, integer states in one residue class modulo `2^{r+2}` have real
spacing at least `2^{r+2}`. Rational states with denominator `q` in that
same residue class have only the guaranteed spacing `2^{r+2}/q`. A real
interval of width `W` therefore admits the relaxed count bound


```math
1+qW/2^{r+2},
```


instead of the integer bound `1+W/2^{r+2}`. This is the extra input in
the integer slot argument. The residue fiber itself is not extra.

This audit does not independently accept or reject the full numerical
M11--M13 constants, source corridor, or packet-selection inequalities.
It corrects their claimed rational/integer boundary while preserving the
possibility of genuine integer slot pressure.

## Final audit dispositions

- General PV forward valuation: **accepted**, rational scope included.
- PUMA12/04 binary BAD1/BAD2/BAE: **accepted** in the inspected formulas;
  credit retained with the latest PUMA owner revision.
- Bispecial conversion and `ceil((K2-1)/2)`: **accepted**, with separate
  selected pairs/factors permitted.
- Root all-alphabet fixed-lag dyadic and triadic transport: **accepted**;
  global residual accounting only, no arbitrary-alias realization claim.
- OAK M10 identity: **accepted**; its claimed absence from rational OAK03:
  **refuted** and repaired by the denominator-sensitive size/slot boundary.
- Full numerical OAK M11--M13 and later PUMA singleton-horizon comparison:
  **not audited here**.
