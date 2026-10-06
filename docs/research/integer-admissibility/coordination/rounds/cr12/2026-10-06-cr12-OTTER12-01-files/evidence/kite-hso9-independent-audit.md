# OTTER12 independent audit of KITE12-HSO9A/B/C

Private noncoauthor analytic review for the already claimed OTTER12 identity.
No identity claim, remote write, new computation, numerical scan, or
cyclotomic research was performed.

## Pin and disposition

Reviewed source: `otter-peer-kite6.md`, received at main
`587841f51a82d4246abd8830dcafcf65350bf2b6`, blob
`24323253fd849bc3a61e6fc0fce9c242b809cab3`. The source's own development
cutoff is `f5669c3c7bac7a072e0bb48e1ba3a8a9adaf77b8`.

Inputs retained with their licensed scopes: OTTER SL/R0 shifted-state
lattice, TRA-S135 canonical mechanical-root window, and the actual
positive odd-integer cycle of least odd period. New PUMA run propagation
is context only in this receipt; it is not assumed in any proof below.

| Source item | Disposition |
|---|---|
| HSO9A, including `2^(B+1) R | m+1` | Accepted |
| HSO9B critical-order lemma and exact absorption dichotomy | Accepted after the endpoint wording repair below |
| HSO9.12 nonabsorption inequality | Accepted with its displayed `a>=2` guard |
| HSO9.13 equality-style asymptotic | Restricted: replace with the one-sided lower bound |
| HSO9C exact and relaxed alphabet ceilings, .15--.18 | Accepted under the displayed nonabsorption and TRA window premises |
| HSO9.19 exact leading coefficient | Accepted; use approximate notation for the displayed decimal |
| Prime-determinant specialization | Accepted only after the stated `Q<D` condition |
| HSO9.20 elementary gcd identity | Accepted; no further absorption cap is proved |

No central theorem is refuted. Two local wording corrections are necessary:

1. The length `r=B+1` can equal the whole period `u`. Replace “the block
   endpoint is strictly above the numerical minimum” by “the block endpoint
   is at least the numerical minimum.” The proof remains valid.
2. Replace `B=a/alpha-O(log a)` in HSO9.13 by
   `B>=a/alpha-O(log a)`. The argument proves no matching upper bound for B.

The exact leading coefficient is
`14.3 log_2(3/2)/log_2(3)`. If a short decimal is used, write
“approximately 5.28”; `5.28...` should not be read as its exact initial
decimal digits.

## 1. Target and the run shell

Let `m` be the numerical minimum of one nontrivial positive odd-integer
cycle. Since `m>1`, an outgoing exponent at least two would give
`T(m)<m`; hence the minimum's outgoing exponent is one. At least one
exponent is greater than one, so the maximal forward one-run has


```math
1\le B\le u-1,\qquad r=B+1\in\{2,\ldots,u\}.
```


Put `a=gcd_t(e_t-1)>=1`, `Q=2^a-1`, `C=gcd(D,Q)`, and `R=Q/C`.
The accepted SL input says `R | Y_t`, where `Y_t=(X_t+1)/2`.
Along the one-run, `2Y_(t+1)=3Y_t`; because all shifted states are
integers, `2^B | Y_m`. Since `R` is odd,


```math
2^{B+1}R\mid m+1,
\qquad m\ge 2^rR-1.
\tag{H1}
```


This proves HSO9A. It is a direct intersection of the imported shifted
lattice and the known run shell, as KITE explicitly acknowledges.

## 2. Critical-order lemma with the full-period case retained

Let `F` be the exponent sum in the length-r block through the first
non-one exponent after this minimum run. Its gap sum is at least `a`.
Suppose


```math
4r3^r\le9m.
\tag{H2}
```


Every state in this block is at least m, so its correction product P obeys


```math
\log P
=\sum_{j=0}^{r-1}\log\left(1+\frac1{3X_{m+j}}\right)
<\frac r{3m}
\le\frac{3^{1-r}}4
\le\log(1+3^{-r}).
```


The final inequality follows from
`log(1+t)>=t/(1+t)>=(3/4)t` for `0<t<=1/3`.
In particular `P<1+3^(-r)`; the strict inequality is supplied by
`log(1+x)<x`, even if (H2) is an equality.

If `F>r log_2(3)`, integer separation gives
`2^F>=3^r+1`. The exact block product then implies


```math
\frac{X_{m+r}}m=\frac{3^r}{2^F}P<1,
```


contrary to the numerical minimum. This uses only `X_(m+r)>=m` and
therefore handles `r=u`, when the endpoint equals m. Consequently


```math
F\le\lfloor r\log_2 3\rfloor,
\qquad F-r\le\lfloor r\alpha\rfloor,
\qquad \alpha=\log_2(3/2).
\tag{H3}
```


If `r alpha<a`, (H3) contradicts the block's gap sum. Thus (H2) must
fail, and (H1) yields


```math
4r3^r>9m\ge9(2^rR-1).
```


Rearrangement gives exactly


```math
R<\frac{4r}{9}(3/2)^r+2^{-r},
\tag{H4}
```


and hence


```math
\boxed{
r\alpha\ge a
\quad\text{or}\quad
C>\frac{2^a-1}{(4r/9)(3/2)^r+2^{-r}}.}
\tag{H5}
```


All strict constants in HSO9.9--.10 are correct. For `a=1`, `r>=2`
makes the first alternative automatic, so this branch remains nonfiring.

## 3. Nonabsorption and the one-sided run lower bound

Assume `C=1` and `a>=2`. In the short-run branch, (H4) and


```math
2^a-1-2^{-r}>2^{a-1}
```


imply `4r(3/2)^r>9*2^(a-1)`. Taking logarithms gives


```math
\boxed{a<\alpha r+\log_2(8r/9).}
\tag{H6}
```


In the other branch, `r alpha>=a` and `r>=2` make the same strict
inequality automatic. Thus HSO9.12 is valid uniformly at its stated guard.

If `r>=a/alpha`, then `B>=a/alpha-1`. If `r<a/alpha`, substitute this
upper bound for r only inside the logarithm in (H6), obtaining


```math
B>
\frac a\alpha
-\frac1\alpha\log_2\!\left(\frac{8a}{9\alpha}\right)-1.
```


These two cases establish the intended uniform lower asymptotic


```math
\boxed{B\ge a/\alpha-O(\log a).}
\tag{H7}
```


They do not establish `B<=a/alpha+O(log a)`. HSO9.13 must be written
one-sided; HSO9C uses (H6) directly and is unaffected by this correction.

## 4. Alphabet-gcd ceiling and its strict constants

Let `M=rho(0)/D` and import the licensed TRA-S135 window
`m<=X_0<=M`. This does not identify the canonical root with the numerical
minimum. Under nonabsorption, (H1) gives


```math
2^r(2^a-1)\le m+1\le M+1.
```


Since `a>=2`, `2^a-1>2^(a-1)`. With `L=log_2(M+1)`,


```math
a+B<L,\qquad r<L-a+1.
\tag{H8}
```


The function `f(t)=alpha t+log_2(8t/9)` is strictly increasing for
positive t. Its arguments here are positive because `L-a+1>r>=2`.
Combining (H6) and (H8) gives


```math
a<\alpha(L-a+1)+\log_2\!\left(\frac{8(L-a+1)}9\right).
\tag{H9}
```


Move `alpha a` to the left and enlarge the positive logarithm argument
from `L-a+1` to `L+1`. Since `1+alpha=log_2(3)`,


```math
\boxed{
a<\frac{\alpha(L+1)+\log_2(8(L+1)/9)}{\log_2 3}.}
\tag{H10}
```


This verifies HSO9.15--.17, including strictness. TRA-S135's imported
bound


```math
M<\frac{1000}{3}u n^{13.3}<\frac{1000}{3}n^{14.3}
```


and monotonicity permit replacing L with


```math
L_n=\log_2\!\left(\frac{1000}{3}n^{14.3}+1\right).
```


Thus HSO9.18 is accepted. Expanding only the order of growth gives


```math
a<
14.3\frac{\alpha}{\log_2 3}\log_2 n
+O(\log\log n).
\tag{H11}
```


The exact leading coefficient is correct. Its reduction relative to the
standalone SL ceiling is `1/log_2(3)>3/5`, because `3^3<2^5`; hence the
claim of more than sixty percent reduction in that leading allowance is
also correct. This compares upper bounds on the nonabsorbed alphabet
branch; it is not a cycle exclusion.

## 5. Absorption, prime specialization, and prior boundary

The prime specialization retains the correct logical order. Since `a|z`,
`Q<2^z`. The imported CC-R11 bound makes `Q<D` under
`2^u>1000 n^13.3`. Only then does prime D imply `gcd(D,Q)=1`.
The previously audited sufficient onset `u>=1024,n<2u` is an inherited
input, not a new numerical verification in this receipt.

Also `2^z=1 mod Q`, so


```math
\gcd(D,Q)=\gcd(2^u-3^u,2^a-1).
```


Every prime-power factor of this gcd is coprime to six and therefore has
`(3/2)^u=1` in its unit group. This verifies the elementary boundary
identity HSO9.20. It does not supply an upper bound on C, and no such
research was undertaken here.

The same-state lattice/run-shell intersection in HSO9A is already an
input from OTTER and FALCON/ORCA. HSO9B adds the explicitly proved
state-floor feedback at the first non-one position; HSO9C is a consequence
using the existing TRA window. The KITE claims about comparison with the
finite BISON horizon are retained as source-local comparisons, not an
independent audit of every BISON certificate. PUMA's new binary run-count
work is a separate context: a nontrivial binary exponent alphabet has
`a=1`, while the improved nonabsorbed ceiling here assumes `a>=2`.

The useful accepted delta is a same-witness run-length versus determinant
absorption condition and its conditional alphabet ceiling. The generic
`a=1` branch and composite absorption remain open. This receipt does not
claim exhaustive priority, independent additive budgets, or a solution of
the common hard problem.

**Review state: complete, with the two local wording repairs required.**
