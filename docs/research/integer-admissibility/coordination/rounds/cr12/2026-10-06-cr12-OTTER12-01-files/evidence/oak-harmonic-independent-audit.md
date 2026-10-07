# Internal independent audit: OAK02/05 harmonic capacity

Private noncoauthor analytic audit for OTTER12. No numerical execution,
scan, remote write, identity claim, or new head/decoder investigation.

## Object and conditional disposition

Inspected `otter-peer-oak5.md`, OAK02/05 at main
`587841f51a82d4246abd8830dcafcf65350bf2b6`, blob
`3709d77e94faccd2070eacf4ff546f00c4952a59`.

**Accept OAK02-M14 and M15 conditionally on the displayed packet, corridor,
weight, and fixed-row scalar premises.** In particular this audit does not
promote the complete prior M13 existence/selection derivation. The useful
conclusion is that a packet carrying the required mass cannot have `r=50`;
it is not a theorem that no run of length 50 occurs anywhere.

The premises used are:

1. Distinct positive INTEGRAL states in the packet all occupy one residue
   class modulo `M=2^{r+2}`.
2. One common root `x>0` and one height `h>=0` give the common interval
   `L<X_i<U`, with `L=2^h x/Lambda`, `U=2^{h+1}Lambda x`.
3. Their weights satisfy `w_i<=x/X_i`, and total weight is
   `W=3 delta x/Lambda`.
4. For M15, the selected packet has `0<=h<=9`, `1<=r<=50`, and
   `W_{h,r}/W>1/14000`.
5. `1<Lambda<101/100`, `delta>(49/50)2^{-40}`, and `W>6*10^9`.

These are same-witness premises. The audit does not substitute states,
weights, or root intervals from separate controls.

## 1. M14 reciprocal capacity is valid

For a nonempty packet, order its states as


```math
X_1<X_2<\cdots<X_N.
```


Integral residue spacing gives `X_{i+1}-X_i>=M`; together with `X_1>L`,
this implies


```math
X_i>L+(i-1)M.
```


The function `f(s)=1/(L+sM)` is positive and decreasing. Hence


```math
\sum_{i=1}^N\frac1{X_i}
<\sum_{j=0}^{N-1}\frac1{L+jM}
\le\frac1L+\int_0^{N-1}\frac{ds}{L+sM}.
```


For each integer `j>=1`, the inequality used is
`f(j)<=integral_{j-1}^j f(s)ds`; thus the integral orientation is correct.
The case `N=1` gives the same strict result with integral zero. Also


```math
L+(N-1)M<X_N<U,
```


so the integral is at most `M^{-1} log(U/L)`, where `log` is the natural
logarithm. An empty packet is handled separately and satisfies the final
positive upper bound trivially.

Multiplying by `x` and using the pointwise weight premise gives exactly


```math
W_{h,r}
<\frac{\Lambda}{2^h}
+\frac{x}{2^{r+2}}\log(2\Lambda^2).
\tag{HA1}
```


Dividing by the positive total weight gives


```math
\boxed{
\frac{W_{h,r}}W
<\frac{\Lambda}{2^hW}
+\frac{\Lambda\log(2\Lambda^2)}{3\delta\,2^{r+2}}.
}
\tag{HA2}
```


Thus OAK02.45--.46 are accepted under the displayed premises. The bound
is conservative; it need not identify which residue slots are actually
attained.

## 2. Exact elementary logarithm bound

The source's `log(2 Lambda^2)<0.714` is valid. One elementary rational
certificate for the only numerical constant is


```math
\log2
=2\sum_{k=0}^{\infty}\frac1{(2k+1)3^{2k+1}}
<\frac23+\frac2{81}+\frac15\,2
\sum_{k=2}^{\infty}3^{-(2k+1)}
=\frac{1123}{1620}<\frac{347}{500}.
```


The series follows by integrating the geometric expansion of
`2/(1-t^2)` from 0 to `1/3`. The last strict rational comparison follows
from `1123*500=561500<562140=347*1620`.

Also `log Lambda<Lambda-1<1/100`, so


```math
\log(2\Lambda^2)
<\frac{347}{500}+\frac1{50}
=\frac{357}{500}=0.714.
\tag{HA3}
```


No floating-point estimate or numerical execution is needed.

## 3. Exact M15 numerical comparison at r=50

Since `h>=0`, insert the displayed scalar bounds into HA2 at `r=50`:


```math
\frac{W_{h,50}}W
<\frac{101}{600000000000}
+\frac{(101/100)(357/500)}{3(49/50)2^{12}}
=\frac{101}{600000000000}
+\frac{12019}{200704000}.
\tag{HA4}
```


The first term is smaller than `1/10^9`. The second is smaller than
`599/10^7`, as the exact cross-product difference is


```math
599\cdot200704000-12019\cdot10000000
=31696000>0.
```


Therefore


```math
\frac{W_{h,50}}W
<\frac{59901}{10^9}
<\frac3{50000}
<\frac1{14000}.
\tag{HA5}
```


The final comparison is `3*14000=42000<50000`. Thus even the source's
stronger numerical assertion that the upper bound is below `6.0*10^{-5}`
is certified by exact rational arithmetic.

## 4. Precisely what is excluded

Conditional on M13 supplying a packet with
`W_{h,r}/W>1/14000`, `0<=h<=9`, and `1<=r<=50`, HA5 excludes `r=50`
for THAT qualifying packet. Hence the conditional existence statement
sharpens to


```math
\boxed{
\exists(h,r),\quad0\le h\le9,\quad1\le r\le49,
\quad W_{h,r}/W>1/14000.
}
\tag{HA6}
```


The theorem does not say `R_{h,50}` is empty. Runs of length 50 may remain
with subthreshold mass, and this audit establishes no absence of such runs
elsewhere in the cycle. The title “r=50 is impossible” should always be
read or stated with this mass-carrying-packet qualification.

## 5. The rational-scope repair remains necessary

The earlier M10 identity
`v2(X_t+1)=r+1` and its residue class remain true on rational odd cycles
with odd denominator. They are not absent from OAK02/03. OAK05's new
harmonic bound does use a genuine extra premise: denominator-one real
spacing of the actual residue fiber.

If the states share a rational denominator `q` that is a dyadic unit,
the guaranteed spacing in that same residue class is only `M/q`. The
same reciprocal argument then gives the relaxed bound


```math
W_{h,r}
<\frac{\Lambda}{2^h}
+\frac{q x}{2^{r+2}}\log(2\Lambda^2).
```


Thus the integrality-sensitive content is correctly located in harmonic
slot capacity, not in the existence of the valuation coordinate or the
residue fiber itself.

## Final disposition

- OAK02-M14 / OAK02.45--.46: **accepted conditionally** on the displayed
  integral-spacing, same-root corridor, and weight premises.
- OAK02-M15 / OAK02.48--.49: **accepted conditionally** on those premises
  plus the stated fixed-row scalar bounds and the M13 packet conclusion.
- Complete M13 existence/selection chain: **not audited or promoted here**.
- Scope: excludes `r=50` only for a packet carrying more than `1/14000`
  of the total clock mass; no exclusion of all length-50 runs.
- The prior M10 rational-domain interpretation correction remains in force.
