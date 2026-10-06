# Internal independent audit: slope-refined two-sided binary run propagation

Private noncoauthor analytic audit for OTTER12. No enumeration, numerical
execution, remote write, or new research branch.

## Disposition and exact domain

**Accept the proposed slope-refined propagation and the conclusion `r>=31`
on the displayed domain.** The proof uses one nontrivial least-period
positive INTEGER odd-state cycle with alphabet `{1,2}`, its one canonical
maximum-walk profile, the imported TRA-S135 ceiling/CC-R11 determinant
bound, and `u>=10^6`. The uniform simplification additionally uses the
licensed basin floor that gives `s=z/u<3/5`.

The unrounded row-sensitive propagation bound below is valid before the
`s<3/5` simplification. Positive determinant already gives `s>1/2`.

Inspected source comparisons:

- PUMA12/06 RUN.2--.12 in `otter-peer-puma6.md`, independently checked in
  `otter12-puma-run-independent-audit.md`; its one-sided argument gives
  `r>=11` at its onset, after repairing the strict height bound at index zero.
- Exact TRA-S135 common context and ceiling, cached canonical source.
- `otter-crf-run-source.md`, CRF-R64 proof and CRF-R65 statement. The
  inequality `2^(n/u)<3+2^(-71)<2^(8/5)` follows from the exact integer
  closure product and the licensed basin floor; this step does not depend
  on the nonactive sign assumption, although it occurs inside the R64 proof.

This strengthens the inspected repository's uniform binary run-count bound
on the shared licensed domain. It is not an external-priority claim and
does not replace every row-specific CRF-R65 estimate.

## 1. One canonical anchor and the accepted strict run caps

Write the maximal cyclic runs as


```math
1^{B_i}2^{C_i},\qquad i=0,\ldots,r-1,
\qquad B_i,C_i\ge1.
```


Use the same canonical height profile throughout, with


```math
a_t=\lfloor(t+1)s\rfloor-\lfloor ts\rfloor,\quad
s=z/u,\quad e_t-1=a_t+L_t-L_{t+1},\quad
L_t\ge0,\quad L_0=L_u=0.
```


The canonical cut itself is a maximal one-run start: `a_0=0` forces
`e_0=1`, and `a_{u-1}=1` together with the binary alphabet forces
`e_{u-1}=2`. Therefore no changed-root mechanical ceiling is being imported.

Let `lambda_i` be the height at the start of `1^{B_i}` and `mu_i` at
the start of its following `2^{C_i}`. Then


```math
\lambda_0=\lambda_r=0,\qquad
\lambda_i\le\mu_i,\qquad\lambda_{i+1}\le\mu_i.
```


Put `K=log_2(M+1)>0`, where TRA-S135 gives
`X_t<2^{L_t+1}M`. The integer dyadic run-start shells give the accepted
strict caps


```math
B_i<\lambda_i+K,\qquad
C_i<\frac{\mu_i+K}{2}.
\tag{SR-A1}
```


These caps require positive integer divisibility to become real-size
inequalities. The valuation identities alone also hold rationally.

## 2. Both mechanical floor errors checked

For any interval of length `q`, the mechanical increment sum satisfies


```math
sq-1
<\lfloor(t+q)s\rfloor-\lfloor ts\rfloor
<sq+1.
\tag{SR-A2}
```


Both inequalities are strict; the error is a difference of two fractional
parts in `(-1,1)`. Cyclic intervals are valid by periodic extension.

Across a one-run,


```math
\mu_i-\lambda_i=\sum a_t<sB_i+1.
```


Using SR-A1 gives


```math
\boxed{
\mu_i<(1+s)\lambda_i+sK+1.
}
\tag{SR-A3}
```


Across the following two-run,


```math
\mu_i-\lambda_{i+1}
=C_i-\sum a_t<(1-s)C_i+1.
```


Substitute the strict cap for `C_i`, then isolate `mu_i`:


```math
\mu_i
<\lambda_{i+1}+\frac{1-s}{2}(\mu_i+K)+1,
```



```math
\boxed{
\lambda_i\le\mu_i
<\frac2{1+s}\lambda_{i+1}
+\frac{(1-s)K+2}{1+s}.
}
\tag{SR-A4}
```


Thus the reverse additive constant has the required numerator `+2`.
Neither floor error has been dropped.

## 3. A single shift absorbs both recurrences

Set


```math
a=1+s,\qquad b=\frac2{1+s},\qquad
C=K+\frac2{1-s}.
```


Here `a,b>1` and `ab=2`. Also


```math
C\ge K+1/s
```


because `s>1/2` (indeed `s>=1/3` would suffice for this comparison).
The forward recurrence for `lambda_{i+1}` follows from
`lambda_{i+1}<=mu_i` and SR-A3; the reverse follows from SR-A4.
Consequently


```math
\lambda_{i+1}+C<a(\lambda_i+C),\qquad
\lambda_i+C<b(\lambda_{i+1}+C).
\tag{SR-A5}
```


Iterating from `lambda_0=0` forward and `lambda_r=0` backward gives


```math
\boxed{
\lambda_i+C\le C\min(a^i,b^{r-i}),
\quad0\le i\le r.
}
\tag{SR-A6}
```


The endpoint form is deliberately non-strict: equality holds at `i=0`
for the forward bound and at `i=r` for the backward bound. Interior
propagated bounds are strict. There is no `0<0` endpoint error.

For the run lengths, the coarser but useful exact estimate remains


```math
\mu_i\le\lambda_i+B_i<2\lambda_i+K,
```


so `C_i<lambda_i+K`, as well as `B_i<lambda_i+K`. Since `C>K`,


```math
B_i,C_i<C\min(a^i,b^{r-i}).
```


Therefore


```math
u<2C\sum_{i=0}^{r-1}\min(a^i,b^{r-i}).
\tag{SR-A7}
```


## 4. Geometric crossover and edge cases

Put `eta=log_2 a`, so `log_2 b=1-eta`, and let


```math
x=r(1-\eta),\qquad
H=a^x=b^{r-x}=2^{r\eta(1-\eta)}.
```


The two geometric terms cross exactly at `i=x`. For
`k=floor x`, the left part has sum strictly below
`a^(k+1)/(a-1)<=aH/(a-1)`. The right part has sum strictly below
`b^(r-k)/(b-1)<=bH/(b-1)`. An empty right part satisfies the same
positive upper bound; an integral crossover is included only in the left
part. These bounds also cover `r=1`.

Thus


```math
\sum_{i=0}^{r-1}\min(a^i,b^{r-i})
<F(s)H,
```



```math
F(s)=\frac a{a-1}+\frac b{b-1}
=1+\frac1s+\frac2{1-s}.
```


The accepted row-sensitive bound is


```math
\boxed{
u<2\left(K+\frac2{1-s}\right)
\left(1+\frac1s+\frac2{1-s}\right)
2^{r\eta(1-\eta)},
\qquad \eta=\log_2(1+s).
}
\tag{SR-A8}
```


## 5. Uniform simplification on the licensed slope range

Positive determinant gives `2^(n/u)>3>2^(3/2)`, hence `s>1/2`.
The licensed basin floor supplies `s<3/5` through the closure-product
inequality cited above. Therefore


```math
C<K+5,\qquad
F(s)=1+1/s+2/(1-s)<1+2+5=8,
\qquad \eta(1-\eta)\le1/4.
```


Substitution in SR-A8 yields


```math
\boxed{u<16(K+5)2^{r/4},}
\qquad
\boxed{r>4\log_2\frac{u}{16(K+5)}.}
\tag{SR-A9}
```


The upper slope premise is essential to this particular constant-16
simplification. It is explicit rather than silently imported from the
location of the CRF-R64 proof.

## 6. Exact onset certificate for r>=31

TRA-S135 and `n<2u` give the already audited bound


```math
K<14.3\log_2u+23.
```


Hence `K+5<A(u):=14.3 log_2 u+28`. At `u_0=10^6`,
`log_2 u_0<20`, so `A(u_0)<314`. Also


```math
2^{7.5}<182,
```


because `182^2=33124>32768=2^15`. If `r<=30`, SR-A9 would require


```math
10^6<16\cdot314\cdot182=914368,
```


a contradiction at the onset.

For propagation to all larger `u`,


```math
\frac{d}{du}\frac{u}{A(u)}
=\frac{A(u)-14.3/\ln2}{A(u)^2}>0
\qquad(u\ge10^6).
```


For example `ln2>1/2` gives `14.3/ln2<28.6`, whereas `u>=2`
already gives `A(u)>=42.3`. Thus `u/A(u)` increases. The failed
inequality at the onset remains impossible thereafter, proving


```math
\boxed{r\ge31,\qquad\text{at least 62 maximal alternating binary runs}.}
\tag{SR-A10}
```


All displayed onset comparisons are exact analytic inequalities; no scan
or floating-point evaluation is used.

## Final scope and prior comparison

- The new content is the slope-sensitive TWO-sided cyclic height bound
  anchored at the same canonical zero-height run boundary.
- PUMA12/06 already supplies the exact run-start shells, strict caps,
  one-sided propagation, and `r>=11`; those retain their source credit.
- CRF-R65's reviewed `r>=7` is improved as a uniform onset floor on the
  stated shared licensed domain. Its other row-specific bounds are not
  asserted to be absorbed.
- TRA-S135 is gcd-free, and no new coprimality restriction is needed.
- The result applies to the binary exponent branch. It is not an
  all-alphabet run theorem, a proof of cycle exclusion, or a claim that
  rational controls satisfy the integer run-length caps.
- The row-sensitive SR-A8 can be retained separately when the upper
  slope hypothesis is unavailable; do not silently apply SR-A9/SR-A10
  outside their licensed slope range.
