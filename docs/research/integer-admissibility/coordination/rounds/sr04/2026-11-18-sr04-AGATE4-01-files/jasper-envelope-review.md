# Independent review — JASPER4 finite correction/recovery envelope

Date: 2026-11-18, America/Los_Angeles. Reviewer:
`/root/finite_height_literature`, independent reviewer, not a coauthor.
Object: Entry 2 of JASPER4/01, exact Git blob
`a9b39645243b355ef16c9ae93dfaa733c2fad586`.
Status: **ACCEPT with the stated inherited finite-certificate dependency**.
No external publication or canonical integration is performed by this review.

The local source snapshot had one additional final LF. A read-only fetch of
the exact Git blob confirmed identical substantive text; removing just that
additional LF reproduces the pinned blob hash. No peer source was modified.

## 1. Disposition and mathematical scope

| Claim | Disposition |
|---|---|
| J4.14, finite split-count envelope | **ACCEPT**, for one actual positive path; only the first $u-R$ odd sources require the stated floor. The direct proof needs no terminal-height guard. |
| J4.15, discrete optimizer | **ACCEPT**, with differences indexed by $0\le R<u$. There is at most one sign change; equality can give two adjacent minimizers. |
| J4.16–J4.17, recovery reserve | **ACCEPT** under $c^R(M+1)\le y+1$. This guard makes every displayed denominator positive and licenses the terminal height floors. |
| Comparison to REC1 | **ACCEPT** as an explicitly count-resolved finite consumer of the existing single correction resource. No general domination of REC1's actual-minimum refinement follows. |
| Nonattainment of the relaxed affine extreme | **ACCEPT** for the stated positive native final odd run; no quantitative improvement is extracted from this observation alone. |
| J4.18–J4.20, entrance cutoff | **ACCEPT**, using the exact existing $M,F$ certificate in its published finite domain. The fixed rational comparison was independently reproduced. |
| J4.21, weaker count consumer | **ACCEPT** on its stated interval and terminal-height guards; superseded numerically by J4.20. |

The entrance cutoff covers the complete native 485/306 population in the
direction: either entrance parity, either endpoint parity, entrances divisible
by three, and arbitrary earlier descent. It assumes no cycle minimum or
first-descent condition. Its proof itself forces a descending endpoint in the
excluded entrance range, so there is no discarded ascending or exact-return
case there.

## 2. Independent proof audit

### The direct split

Split immediately after the first $u-R$ odd sources, allowing the empty
prefix when $R=u$. On that same prefix, each odd source contributes at most
$A=1+1/(3M)$ to the multiplicative correction; even steps have no such
factor. If its actual length is $t$ and endpoint is $z$, this gives
```math
z\le 3^{u-R}2^{-t}A^{u-R}x.
```
The remaining suffix contains exactly $R$ odd sources. Its affine offset
starts at zero; an even step halves it, while an odd step applies
$b\mapsto(3b+1)/2$. Ignoring the reductions from even steps bounds this
offset by $(3/2)^R-1$. Multiplication of the two actual linear coefficients
gives the original $\theta=3^u/2^n$, proving
```math
y\le\theta A^{u-R}x+(3/2)^R-1.
```
The $R=0$ and $R=u$ boundaries, initial/final even runs, and either endpoint
parity are all covered. No independent choice of suffix or entrance occurs.

Subtracting successive right sides gives exactly J4.15. Since $cA>1$, its
comparison changes truth value at most once. This provides the claimed
discrete unimodality but does not prove that the selected $R=134$ is optimal
among thresholds or among all native descriptions.

### The guarded recovery explanation

For an actual odd source $z_r$ with exactly $r$ odd inputs remaining,
including itself, shifted state $v+1$ is multiplied by $c=3/2$ at each odd
step and decreased by an even step. Consequently
$z_r+1\ge c^{-r}(y+1)$. The guard makes these lower bounds at least
$M$ for the last $R$ odd sources and yields the exact telescoping bound
```math
\prod_{r=1}^{R}\left(1+\frac1{3z_r}\right)
\le\prod_{r=1}^{R}
\frac{y+1-c^{r-1}}{y+1-c^r}
=\frac{y}{y+1-c^R}.
```
Adding the first $u-R$ floor charges proves J4.17. Substitution into the
one path product identity cancels the same positive endpoint $y$ and
recovers J4.14. The direct proof above remains valid when this guarded
interpretation cannot be used.

The REC1 attribution is exact: under the same guard,
$J-\beta r>0$, and the terminal chronological product is at most
```math
\prod_{r=1}^{R}\frac{J-\beta(r-1)}{J-\beta r}
=\frac{J}{J-\beta R}.
```
REC1's $\Gamma$ increases with that product. At the displayed upper bound
it equals $\ln[y/(y+1-c^R)]$, precisely the terminal term above. This is
not a second independent budget. As an optional sharper wording, that
terminal charge is strictly less than $3\ln(1+1/(3M))$ when $R>0$:
the text proves it is less than $\ln(1+1/M)$, and
$(1+1/(3M))^3>1+1/M$.

For $R>0$, equality in the relaxed offset bound requires all suffix even
steps to precede all suffix odd steps. An actual final run of $R$ odd
steps has an initial shifted state divisible by $2^R$, so its endpoint
satisfies $y+1\ge3^R$. The assertion at $R=134$ and $y<2^{100}$ follows.
This identifies missing native dependence; it does not quantify its size.

## 3. Exact finite certificate and threshold

The existing independent checker was read at blob
`8fedb998ca087adb64ad950edf41483613990da6`; the existing receipt was read at
blob `4a65bdc6fbe353b873cb1269c5d6439dd09633cc`. Their statements agree with
the imported fact. Phase B covers every odd $3\le m<2256663$, with
positions through 485 or stopping at the first state at most two. Its
recorded maximum is $F=78457189112$. The checker and receipt are existing
evidence; the 1,128,330-seed calculation was **not rerun** here.

Let $X=1005^{10}=1051140132040790642597666015625$.
The fixed integer comparison $3^{306}X>2^{485}F$ passes. For any target
with $x\ge X$, affine positivity gives $y>\theta x\ge\theta X>F$.
An odd source below $M$ would put its same selected remaining endpoint
inside that certificate's horizon, forcing $y\le F$. Target survival
respects the certificate's stopping convention. Therefore all observed
odd sources are at least $M$, exactly the floor needed for J4.14.

With $K=3M=6769989$, independent exact rational arithmetic verifies
```math
\theta\left(\frac{K+1}{K}\right)^{172}
 +\frac{(3/2)^{134}-1}{X}<\frac{1004}{1005}.
```
A positive integer certificate for the strict comparison is
```math
G=1004\,2^{485}K^{172}X
 -1005\,3^{306}(K+1)^{172}X
 -1005(3^{134}-2^{134})2^{351}K^{172}>0.
```
The independently evaluated $G$ has bit length 4478; the SHA-256 of its
unsigned decimal ASCII representation is
`3f28430a4a0bb2b1d1c0f483d6593761aab0449361f1588fe35150052dceb683`.
The rational margin is approximately $9.35876364787123636\cdot10^{-7}$,
for description only. No logarithm or floating-point value decides the sign.

For $x\ge X$, the additive term divided by $x$ can only decrease. Hence
$y/x<1004/1005$, and the exact miss satisfies
```math
E>x/1005>0,\qquad
E^{10}>x^{10}/1005^{10}\ge x^9.
```
This proves the strict $Q_{\rm end}<1/10$ conclusion, including $x=X$.

The weaker J4.21 rational comparison was independently checked too.
On its interval $y>2^{98}>F$ gives the same floor; REC2 implies the
integer terminal floor $x_t\ge2^{61}$ because $3^{61}<2^{98}$.
Its remaining odd count is at least 61 since
$6\cdot3^{60}<2^{98}$. Exactly 306 odd factors are allocated, so
replacing all but 61 terminal factors by the weaker $M$ charge gives
the stated bound. It is a valid comparison, not an additional charge.

### Reproducible fixed arithmetic

The following standard-library fragment reproduces the decisive comparisons
without launching any orbit computation or search:
```python
from fractions import Fraction

M, F = 2256663, 78457189112
X = 1005**10
K = 3 * M
theta = Fraction(3**306, 2**485)
A = Fraction(K + 1, K)
lhs = theta * A**172 + (Fraction(3, 2)**134 - 1) / X
weak = theta * A**245 * Fraction(3 * 2**61 + 1, 3 * 2**61)**61
checks = [
    X == 1051140132040790642597666015625,
    theta * X > F,
    lhs < Fraction(1004, 1005),
    X < 2**100,
    weak < Fraction(1014, 1015),
    3**61 < 2**98,
    6 * 3**60 < 2**98,
    3**134 > 2**100,
]
if not all(checks):
    raise ValueError("A fixed comparison failed")
print("PASS")
```

## 4. Scientific consequence and limits

The retained explanatory contribution is the finite allocation of odd inputs
between prefix correction and terminal recovery, with a closed-form family
of consumers and an exact optimizer description. It reuses affine composition
and REC1 rather than establishing an independent obstruction. Its concrete
force is the reduction of the previous $2^{100}$ entrance cutoff to
$1005^{10}$, about $0.8292033561$ times the old ordinary threshold, or
approximately $99.72979786$ bits. No new source census was needed.

It neither changes the known qualifying witnesses nor restores the refuted
0.1 hypothesis. No optimal threshold, universal future-peak bound, new
native occupancy theorem, or external-priority claim follows. The unresolved
next dependence is the native attainability of improved suffix offsets at
the same selected endpoint, not another independent scalar correction budget.

**Suggested lead uptake.** Accept JASPER4 Entry 2 as a reviewed finite
consumer of the single correction/recovery identity. On one actual path,
$y\le(3^u/2^n)(1+1/(3M))^{u-R}x+(3/2)^R-1$ for every integer
$0\le R\le u$ when its first $u-R$ odd sources have floor $M$.
Using the existing 485-step $M,F$ recovery certificate, the exact choice
$R=134$ proves that every native 485/306 path with
$x\ge1005^{10}$ has $Q_{\rm end}<1/10$. This is a sharper finite
entrance bound with an explicit odd-inventory mechanism, not a new
independent resource or a renewed exclusion of the attained lower range.
