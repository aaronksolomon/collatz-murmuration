# Sparse Attained Children And Survivor-Rich Exclusion

Date: 2026-10-02. Status: proved conditional branch exclusion.
This file follows the [results standard](../../../../results-file-standard.md).
It consolidates CR10 SC/R0 and H7/H7b. No whole-row exclusion is asserted.

## Common Result Context

Use [RR-C.1–C.3](relative-response-results.md#common-result-context):
$n=u+z$, $1/2<z/u<2/3$, $\gcd(u,z)=1$, $D=2^n-3^u>1$,
$U_t=\lfloor tz/u\rfloor$, $a_t=U_{t+1}-U_t$.
A legal profile satisfies $L_0=L_u=0$, $L_t\ge0$ and $L_{t+1}\le L_t+a_t$.
Define $j_t(L)=t+U_t-L_t$,
$w(L)=\prod_{t=0}^{u-1}10^{a_t+L_t-L_{t+1}}$ and
$\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t}$.
$I(L)$ is the gap ideal with coordinatewise containment; an upper filter is
a subset whose removal leaves a legal ideal. Below $S=S_+$ is the cell-mass
functional normalized by $4S(I(K))=\rho(w(0))-\rho(w(K))$.
$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$.

Let $L$ be a containment-minimal nontrivial positive integer-cycle parent:
$x_0=\rho(w(L))/D$ is a positive integer and no proper legal child is a zero.
Use RR-R61/R62's actual population and transition-window definitions.
RR-R66 and the exclusion argument assume the survivor-rich branch $M>R$;
the RR-R67 complementary-population consequence does not. For the licensed
window $Q\le E<2Q$, let $m_*=\lfloor E/D\rfloor$, $q=\lfloor Q/D\rfloor$,
$R=m_*-q$, and $M$ count RR-R61's actual bounded nonempty-child matched
survivors of both signs. Survivor-rich means $M>R$; $F=m_*-M$.
Here $M$ is a population, not a mechanical state ceiling.

## Imported foundations

**Imported proved.** [RR-R29.2, R61–R63](relative-response-results.md) supply
the column-mass floor, exact plus/minus targets and seam bounds used below.
The same RR foundations supply coprime mechanical numerator coprimality.
[AOP-R8](../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md)
supplies $\Lambda^9<1+6u/5$ and
$u>(x_{\min}-5/2)(\Lambda^9-1)/3$ for the original actual cycle, where
$\Lambda=2^n/3^u$ and $x_{\min}$ is its minimum odd state.
The basin premise is separated in RR-R67; no external bound is refreshed.

## RR-R66. Sparse attained children exclude the large survivor-rich branch

**Status: Proved conditional on the stated actual-parent and packing premises.**
**Bound Result.** With $r=n/u$, $C=2/(2^r-3)$,
$k=\lceil\lceil\log_2 C\rceil/r\rceil$, the largest plus-filter child $K$
of an actual survivor-rich parent satisfies

```math
\sigma(K)<48D/3^u+16/9,\qquad
u\le(2k+2)\sigma(K)+2k,\qquad u<4096.
\tag{RR-R66.0}
```

The following proof derives its actual itinerary; no child-population premise
is added beyond the stated branch.

### Exact child and support bound

Use the actual RR-R61/R62 branch: a containment-minimal positive zero L on the
coprime strip n=u+z, 1/2<z/u<2/3, D=2^n-3^u>1. Put I=I(L),
mu=minimal-bottom-cell mass, E=S(I)-mu, and

```math
Q=2^{n+\beta-2}=qD+s,\quad 2\le\beta<n,\quad0<s<D,
\qquad R\in\{2,4\},\qquad E=(q+R+\theta)D,\quad0\le\theta<1.
\tag{RR-R66.P1}
```

There are proper upper filters P_R,N_1,N_2 on I, with

```math
S(P_R)=Q+RD,\qquad S(N_1)=D-s,\qquad S(N_2)=2D-s.
\tag{RR-R66.P2}
```

When R=4 the branch also supplies P_2,N_4. Write K for the legal child
I(K)=I\P_R. Its mass is exactly

```math
S(I(K))=\theta D+\mu-s<D+3^u/27.                 \tag{RR-R66.1}
```

For completeness, RR-R63.4 supplies the following seam facts from exact target
masses on a legal parent. P_2's mass modulo 8 forces all three cells
c_i=(1,u-2-i), i=0,1,2, into I. Their normalized removed residues are determined
by weights (5,6,4) after division by D modulo 8. The permitted residues are
{0,2,4,7}. Since N_1,N_2 require consecutive residues q+1,q+2, one has q=6
modulo 8, and N_1 removes all three cells. Thus

```math
\mu\le s_+(c_0)=3^{u-3},\qquad
D-s\ge19\,3^{u-5},\qquad \delta:=D/3^u>19/243.  \tag{RR-R66.2}
```

Let sigma=#{t:K_t>0}. RR-R29.2 applies to this legal child, without assuming it
is itself zero: S(I(K))>sigma*3^u/48. Consequently

```math
\boxed{\sigma<48\delta+16/9.}                    \tag{RR-R66.3}
```

The source is y_0=x_0+4R, with x_0=rho(w(L))/D a positive integer. The exact
mass dictionary gives

```math
\rho(w(K))=Dy_0+4Q,\qquad
3^u y_0+\rho(w(K))=2^n(y_0+2^\beta).             \tag{RR-R66.4}
```

The parity-cylinder criterion therefore makes w(K) the actual first n parity
bits of y_0, and

```math
T^n(y_0)=y_0+2^\beta>2.                          \tag{RR-R66.5}
```

No sampled source population or separately assumed response attainment is used:
it follows here from the exact target on the same integer parent. The endpoint
is odd. The rational fixed point of w(K) is y_0+4Q/D>y_0, not y_0.

### Rational envelope and domination

Put r=n/u and C=2/(2^r-3)>2. For every legal profile K, its positive rational
cyclic states satisfy

```math
X_t(K)<C\,2^{K_t}.                              \tag{RR-R66.6}
```

This extension of the envelope uses no integrality. Extend K periodically and
j_{t+u}=j_t+n. A length-ell mechanical arc has exponent

```math
j_{t+\ell}-j_t
=\ell+U_{t+\ell}-U_t+K_t-K_{t+\ell}<r\ell+1+K_t.
\tag{RR-R66.P9}
```

Expand the rational fixed state at t as the length-u numerator divided by D.
The geometric sum yields

```math
X_t(K)<\frac{2^{K_t+1}3^{u-1}}D
\sum_{\ell=0}^{u-1}(2^r/3)^\ell
=\frac{2^{K_t+1}}{2^r-3}.
\tag{RR-R66.P10}
```

For the actual open itinerary in (RR-R66.4), write y_t=T^{j_t(K)}(y_0) for its odd
states, 0<=t<=u. Its difference from the rational profile is exactly

```math
X_t(K)-y_t=\frac{3^t}{2^{j_t(K)}}\frac{4Q}{D}>0.
\tag{RR-R66.P11}
```

Thus every actual odd state at height zero lies in (0,C), including endpoints
of a nonwrapping zero-height interval. This is not an assertion that the whole
rational cycle has integral states.

### Open-flat-interval lemma

Set h=ceil(log_2 C) and k=ceil(h/r). The following elementary statement is the
new extension of KITE's flat-interval argument.

**Lemma (RR-R66, flat interval).** In the open actual positive-integer itinerary (RR-R66.4)--(RR-R66.5),
no nonwrapping interval K_a=...=K_{a+m}=0 has m>2k transitions.

**Proof.** On the interval the accelerated exponents are 1+a_t, where
 a_t=floor((t+1)z/u)-floor(tz/u). There are at most k+1 different length-k
factors of this mechanical gap sequence: the initial fractional part is cut
by at most k internal breakpoints. Each associated physical parity word has
length at least floor(kr)>=h.

If m>2k, the first k+2 starts in the interval all have their next k transitions
inside it. Two have the same length-k gap factor. Their physical word has the
same length d>=h; subtracting its two affine identities gives 2^d dividing the
difference of the two integer starting states. Both states are in (0,C), with
2^d>=C. They must therefore be equal.

Let p be the number of odd transitions between these repeated starts. Then
1<=p<=k+1. Deterministic iteration gives a genuine positive cycle, and the
mechanical interval contains at least 2p-1 consecutive gaps of its periodic
gap word: it contains p+k gaps and k>=p-1. Hence every cyclic gap factor of
length at most p occurs in one mechanical sequence. Counts in equal-length
factors of a mechanical binary sequence differ by at most one. This repeated
cycle is therefore **cyclically balanced**.

Here is the needed rigidity proof, including the potential noncoprime output.
Take the cycle's least odd period v and its number e of gaps equal to one.
Its least gap word is still cyclically balanced. If d_0=gcd(v,e)>1, all cyclic
blocks of length v/d_0 have the same integer count e/d_0: their counts differ
by at most one and their average is that integer. Subtracting adjacent block
counts makes the gap word periodic with period v/d_0. A repeated parity word
cannot realize a longer least positive state period, since its affine map has
slope different from one and its iterates have the same unique fixed point.
Thus d_0=1, apart from the constant-word cases handled next.

The all-zero gap word would have slope 3/2>1 and no positive fixed point. The
all-one least gap word gives x=(3x+1)/4, hence x=1, the trivial cycle. Otherwise
0<e<v and gcd(v,e)=1. Root the discrepancy walk v*partial_sum-e*t at a maximum.
All partial counts are then at most te/v. Cyclic balance and the average count
force them to be floor(te/v). The rooted gap word is exactly the mechanical
zero profile on the smaller coprime row (v+e,v,e).

A positive cycle requires D'=2^{v+e}-3^v>0. In the nonconstant case v+e>=3,
and D' cannot equal one: modulo 8, 3^v is 1 or 3, never 7. The imported
mechanical coprimality gcd(D',rho_mech)=1 therefore excludes its integer fixed
point. This leaves only the trivial cycle. But a repeated state would put the
actual endpoint T^n(y_0) on that same cycle, contradicting (RR-R66.5). This proves
the flat-interval lemma without assuming that distinct states in an open itinerary are automatic,
or that a shorter derived cycle is coprime before the balance argument. QED.

### Finite necessary inequality

The u+1 displayed column vertices 0,...,u include sigma occupied columns and
u+1-sigma zero columns. They form at most sigma+1 nonwrapping zero runs. By
the flat-interval lemma each such run contains at most 2k+1 vertices. Consequently

```math
u\le(2k+2)\sigma+2k
 <(2k+2)(48\delta+16/9)+2k.                     \tag{RR-R66.7}
```

There is no cyclic-wrap assumption for the open child itinerary. No closing
child, original-parent landing, population saturation beyond the branch input,
or independent mass cost is inserted into this counting argument.

The inequality is a finite analytic test using only u,n and their exact
criticality. Its derivation, not a numerical sweep, is the certificate.

### Uniform rejection for $u\ge4096$

The actual parent cycle supplies AOP-R8's packing inequality, as imported in
the proof of RR-R57:

```math
\Lambda^9<1+6u/5,\qquad \Lambda=1+\delta.        \tag{RR-R66.8}
```

For u>=4096, 1+6u/5<2u and (2u)^(1/9)<u^(1/8), so (RR-R66.3) implies
sigma<50u^(1/8). The lower criticality bound in (RR-R66.2) gives

```math
\log\Lambda>19/262,\qquad
C=\frac2{3(\Lambda^{1/u}-1)}<\frac{524}{57}u<10u.
\tag{RR-R66.P14}
```

Since r>log_2 3>3/2 and log_2 10<10/3, the ceiling definitions imply

```math
k<\tfrac23\log_2u+4.
\tag{RR-R66.P15}
```

Thus (RR-R66.7) requires u<F(u), where

```math
F(u)=50u^{1/8}(\tfrac43\log_2u+10)
                 +(\tfrac43\log_2u+8).         \tag{RR-R66.9}
```

At u=4096, log_2u=12 and u^(1/8)=sqrt(8)<3, giving
F(4096)<3900+24=3924<4096. Both summands of F(u)/u decrease for u>=4096.
Indeed, for (a log_2u+b)u^{-c} the derivative has the sign of
 a/log(2)-c(a log_2u+b); use a=4/3 and (b,c)=(10,7/8),(8,1).
At u>=4096 this sign is negative even with 1/log(2)<2. Hence F(u)<u
throughout that range, contradicting (RR-R66.7).


## RR-R67. Basin-completed exclusion and the complementary population

**Status: Proved conditional on the retained finite-basin premise.**
Assume every nontrivial positive cycle has $x_{\min}\ge2^{15}$.
Then the actual survivor-rich branch is empty at every $u$:

```math
M\le R,\qquad F\ge q.
\tag{RR-R67.1}
```

**Bound Result.** The displayed population bounds use exactly RR-R61's
actual bounded nonempty-child survivor population and transition window.

**Proof.** Coprimality makes the original parity word primitive: a repetition number would divide both $n$ and $u$. Thus the original actual cycle has the least-period context required by AOP, with the same $u$. Write $x_{\min}$ for its minimum odd state, not for the canonical maximum-walk root $x_0$.

If $u\ge4096$, RR-R66 excludes the actual survivor-rich branch.

Otherwise $u\le4095$. RR-R63.4 gives

```math
\delta:=D/3^u>19/243,\qquad \Lambda=1+\delta.
\tag{RR-R67.P1}
```

Bernoulli's strict inequality for $\delta>0$ implies

```math
\Lambda^9-1>9\delta>19/27.
\tag{RR-R67.P2}
```

Canonical AOP-R8.3 therefore gives

```math
u>\frac{x_{\min}-5/2}{3}(\Lambda^9-1)
  >\frac{19}{81}(x_{\min}-5/2).
\tag{RR-R67.P3}
```

Consequently

```math
x_{\min}<\frac{81}{19}u+\frac52
\le\frac{81\cdot4095}{19}+\frac52
=\frac{663485}{38}<32768=2^{15}.
\tag{RR-R67.P4}
```

The final integer comparison is $663485<38\cdot32768=1245184$. This contradicts even the weaker basin assumption $x_{\min}\ge2^{15}$, hence certainly the retained AOP-R4 import $x_{\min}\ge2^{71}$. These two cases cover every positive integer $u$. QED.

This argument refreshes no external numerical record and does not turn an imported verified basin into an internally recomputed fact. Omitting that import leaves the independently accepted $u\ge4096$ theorem and the explicit bound $x_{\min}<663485/38$ for a hypothetical remaining small-u survivor-rich cycle.

### Complementary-population consequence

Retain a containment-minimal positive zero and a licensed adjacent transition window

```math
2\le\beta<n,\qquad Q=2^{n+\beta-2},\qquad Q\le E<2Q.
\tag{RR-R67.P5}
```

Let $m_*=\lfloor E/D\rfloor$, $q=\lfloor Q/D\rfloor$, $R=m_*-q$, and let $M$ count the ACTUAL bounded nonempty-child matched survivors exactly as in RR-R61. Put $F=m_*-M$, the corresponding non-survivor complement. Then RR-R67.1 implies

```math
M\le R,\qquad F\ge q.                                        \tag{RR-R67.2}
```

**Proof.** If $M>R$, RR-R61.4 and RR-R62 place this same parent and population in the actual survivor-rich branch, which RR-R67.1 excludes. Thus $M\le R$, and substitution in $F=m_*-M$ gives $F\ge m_*-R=q$. QED.

The definitions are essential. $F$ includes its original non-survivor alternatives; it is NOT automatically a first-prefix failure count, an original-orbit cost, or a number of disjoint cells. RR-R67.2 supplies no positive survivor population, saturation or actual landing. It says nothing new about a regime outside the displayed transition window.


## Open boundary and sources

The complementary regime remains live. No positive survivor population,
original-orbit landing or generic row exclusion follows. Rational controls
without the integer-parent condition are outside this theorem.

[LYNX10/02](../../../coordination/rounds/cr10/2026-10-02-cr10-LYNX10-02-prop.md)
supplies RR-R66, and
[HERON10/08](../../../coordination/rounds/cr10/2026-10-02-cr10-HERON10-08-prop.md)
supplies RR-R67. Original independent reviews are reused as recorded in
[LOP8/06](../../../coordination/rounds/cr10/2026-10-02-cr10-LOP8-06-work.md).
The current integration receipt records assembled-statement review.
