# Independent analytic audit of mechanical denominator rigidity

Date: 2026-10-06 (America/Los_Angeles).
Role: internal noncoauthor audit helper for OTTER12; no identity claim, remote
write, numerical run or source scan.

Audited derivation: `otter12-oak-ls-comparison.md`, sections 2--4 (MD1--MD7).
Local source SHA-256 recorded after its provenance update:
`2a20cb580d97c510cd274bd686215006dea095b8d6d485e796f7d01ba7e8352b`.
OAK02/03 input is pinned there to main
`026a502c84da788a8e02e910b5c39d809e12919b`, blob
`9eee30fdbc78a7277fe2f2e9e4ee8decc7a68ba6`.

## Disposition

**Accept MD1--MD5 and the MD7 octave consequence at their stated hypotheses.**
The application MD6 is valid for OAK's specified coprime mechanical row, with
determinant greater than one. This audit does not independently certify OAK's
root-scale or reset-clock constants, or novelty against every prior source.

The essential distinction is preserved: the octave argument assumes `h=0`
for every state. It does not exclude a general MR zero-inversion cycle whose
dyadic heights vary.

## 1. Exact floor identity and adjacent numerator differences

Let `gcd(n,u)=1`, `D=2^n-3^u>0`, and


```math
B_j=\lfloor jn/u\rfloor,\quad q_j=[jn]_u,\quad
w_j=3^{u-1-j}2^{B_j},\quad \rho_0=\sum_{j=0}^{u-1}w_j.
```


Using the extension `B_(j+u)=B_j+n`, the exact rotated numerator is


```math
\rho_t=\sum_{j=0}^{u-1}3^{u-1-j}2^{B_{t+j}-B_t}.
```


The fractional-part decomposition gives exactly


```math
B_{t+j}-B_t=B_j+\left\lfloor\frac{q_t+q_j}{u}\right\rfloor.
```


Since the extra floor is zero or one,


```math
\rho(q)=\rho_0+\sum_{j:q_j\ge u-q}w_j.
```


Coprimality makes the `q_j` a permutation of `0,...,u-1`. Therefore increasing
`q` to `q+1`, for `0<=q<=u-2`, introduces exactly the unique `j` with
`q_j=u-q-1`. The increment is the positive monomial


```math
\rho(q+1)-\rho(q)=3^{u-1-j}2^{B_j}.
```


This independently verifies MD2--MD3, including their orientation and all
cyclic-floor endpoints. For `u=1` there are no adjacent increments and the
numerator is one directly.

## 2. Common rotation gcd and full reduced denominator

The numerator recurrence is


```math
2^{e_t}\rho_{t+1}=3\rho_t+D.
```


Both two and three are units modulo `D`, so
`gcd(rho_(t+1),D)=gcd(rho_t,D)` at every phase. That common divisor divides
every adjacent difference in the sorted numerator list. For `u>=2`, any one
such difference is a pure two/three monomial, hence a unit modulo `D`.
The common divisor is therefore one. For `u=1`, `rho_0=1` gives the same result.

Thus


```math
\gcd(\rho_0,D)=1,
```


and every phase has reduced denominator exactly `D`. No primality assumption
or numerical scale floor is used. For a noncoprime repeated mechanical word,
one must first reduce to its primitive coprime row; the larger repeated-word
determinant is not asserted to survive reduction.

## 3. Exact state range and primitiveness

All sorted numerator increments are positive. The minimum is `rho_0`, and
at `q=u-1` the added sum contains every `w_j` except `w_0=3^(u-1)`. Hence


```math
X_{\max}=\frac{2\rho_0-3^{u-1}}D
=2X_{\min}-\frac{3^{u-1}}D<2X_{\min}.
```


This also proves the rotated states are distinct and the rational orbit is
primitive. The application to OAK's coprime mechanical FR row therefore
establishes nonintegrality with full denominator `D`, not just failure to
prove integrality. It leaves the witness's explicitly rational accommodation
claims intact.

## 4. The integral octave theorem

Suppose a least-period positive odd-integral cycle lies in `[m,2m)`, with
`m` its numerical minimum. Its dyadic heights in MR are all zero, and the
mantissa order is just numerical state order. The map `A(X)=3X+1` preserves
that order; integer spacing gives `A(X)<6m`, as required by MR normalization.

Thus `sigma=id`, the actual rank permutation is `R_z`, and least period
forces `gcd(u,z)=1`. The binary normalized exponents are now the actual
exponents. Starting at the minimum rank zero, the successive rank is `[tz]_u`,
and exponent two occurs precisely at ranks at least `u-z`. Therefore


```math
e_t=1+\lfloor (t+1)z/u\rfloor-\lfloor tz/u\rfloor
=\lfloor (t+1)n/u\rfloor-\lfloor tn/u\rfloor.
```


This is the lower mechanical word on a coprime row. The audited denominator
lemma forces `D=1` under integer root closure. If `n>=3`, then
`3^u+1` is either two or four modulo eight and cannot equal `2^n`. The only
remaining positive solution is `(n,u)=(2,1)`, with state one.

Consequently every nontrivial positive integral odd-state cycle satisfies


```math
X_{\max}\ge2m+1.
```


The final `+1` uses odd integer states: equality with the even number `2m`
is impossible. No assertion is made that this inequality is sharp.

## Review boundary

The proof establishes the displayed exact numerator/denominator statements
and the fully zero-height octave consequence. It uses neither the FR reset
mass constants nor a canonical-root/minimum identification for a general
cycle. It does not establish generic exclusion, rule out varying-height
zero-inversion configurations, or supply an external novelty certification.
