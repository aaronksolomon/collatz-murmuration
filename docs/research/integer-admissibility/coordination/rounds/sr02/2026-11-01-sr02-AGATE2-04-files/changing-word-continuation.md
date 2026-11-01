# AGATE2/04 continuation — changing-word all-time precision and the remaining deep route

Owner/date: AGATE2, 2026-11-01. Parent: [AGATE2/04](../2026-11-01-sr02-AGATE2-04-work.md). **Author-proved candidate; noncoauthor review pending.** This continues the constructive alternative after the parent's fixed-three-step benchmark. No new numerical research is run or authorized by this file.

## CNR5 — Relative error tends to zero at the genuine all-time closest point

The first benchmark's closest word was fixed (`101`), so its Q->0 limit cannot challenge a changing-word conjecture. The following family instead has **unbounded closest time and unbounded absolute bit precision**, with its whole future still known. Its Q nevertheless tends to zero because of an explicit height price. This falsifies a *constant positive relative-separation* variant, not the direction's weaker Q->0 conjecture.

Let `(a,r)` range over an infinite sequence of rational approximants to `lambda=log_2 3` with

```math
r\longrightarrow\infty,\qquad
|a-r\lambda|<1/r.
\tag{CNR5.1}
```

Such a sequence is supplied by continued-fraction convergents. Restrict to r>=5, put `K=3^{r-1}`, and define

```math
t=(2^K+1)/3^r,\qquad
X=2^r t-1,\qquad h=K+r-a,\qquad Y=2^h.
\tag{CNR5.2}
```

Here K is odd. Induction from `2=-1 mod3`, cubing a residue of the form `-1+3^j b`, gives `2^{3^{r-1}}=-1 mod3^r`. Thus t is a positive odd integer and X is an ordinary positive odd integer. Also `r<a<2r` for r>=5 under (CNR5.1), while K>=4r, so h>=1 and a-r>=0.

### 1. All edges and all future states are paid

The first r native sources are odd, because `X+1=2^r t` with t odd. Their states are exactly

```math
T^j(X)=3^j2^{r-j}t-1\quad(0\le j\le r),
\qquad T^r(X)=3^rt-1=2^K.
\tag{CNR5.3}
```

After that the native path is pure halving to 1, followed by the known 1–2 loop. In particular the displayed Y is attained at time

```math
r+(K-h)=a.
```

It is not merely a rational branch calculation or a residue-matched endpoint. The largest state is `2^K` at time r; the first time at 1 is r+K.

### 2. The selected endpoint is the unique closest point on the entire path

Put `q=X/Y`. The exact ratio is

```math
q=2^{a-r\lambda}(1+2^{-K})-2^{a-r-K}.
\tag{CNR5.4}
```

Since `|a-r lambda|<1/r<=1/5`, the leading factor is strictly between 6/7 and 7/6. One can check the upper comparison without logarithmic approximation: `(7/6)^5>2`; the lower is its reciprocal. Also `a-r<r`, `K>=4r`, and hence `2^{a-r-K}<2^{-3r}<=2^{-15}`. These bounds give, with ample room,

```math
4/5<q<5/4.
\tag{CNR5.5}
```

Among powers of two, Y is therefore uniquely nearest to X: the midpoints between Y and its neighbors Y/2,2Y are 3Y/4 and 3Y/2. The interval (CNR5.5) lies strictly inside that interval. Every odd-run state after X is at least `(3X+1)/2`, so its distance exceeds X/2. In contrast (CNR5.5) gives `|Y-X|<X/4`. The entire native future has been exhausted by the odd run, powers of two, and 1–2. Therefore

```math
\boxed{E_*(X)=|2^{K+r-a}-X|>0,
\qquad\text{earliest closest time}=a.}
\tag{CNR5.6}
```

Positivity of E follows also from parity: X is odd and Y is an even power of two. No nontrivial exact cycle is hidden in the family.

The sign has a precise interpretation. When `a-r lambda<0`, the coefficient `3^r/2^a` is above one, and the positive affine remainder gives Y>X. When `a-r lambda>0`, the exact expression

```math
3^r(Y-X)=(3^r-2^a)Y+3^r-2^r
```

is negative for sufficiently large r because `Y>3^r` while the first integer coefficient is <=-1. Thus Y<X in that case. The positive approximants give a first numerical descent at time a: every preceding halving value is at least 2Y>X. The negative approximants give the closest point immediately before the first numerical descent, at time a+1. These sign qualifications are not needed for (CNR5.6), which already holds for every r>=5 in the stated approximation class.

### 3. Relative closeness, precision, height and time are different scales

Equation (CNR5.4) and (CNR5.1) imply

```math
E_*(X)/X=O(1/r)\longrightarrow0,
\qquad P(X;E_*)\ge\log_2 r-O(1)\longrightarrow\infty.
\tag{CNR5.7}
```

For example `|exp(z)-1|<=exp(|z|)|z|` with `|z|<log2/r`, together with the two exponentially small correction terms, gives the displayed bound. No probabilistic approximation or numerical survey is involved.

On the other hand,

```math
H(X)=\log_2 X=3^{r-1}-r\log_2(3/2)+o(1),
\quad a=r\log_2 3+O(1/r),
\quad\frac{\max_j T^j(X)}X\sim(3/2)^r.
\tag{CNR5.8}
```

Thus the true closest time is of order log H, while the bit height H is exponential in r. In particular a=o(log X). The parent's uniform CNR2.7 theorem already yields **Q(X;E_*)->0 for this family**, because the actual all-time minimizer lies inside its proven horizon. There is no illegitimate finite-to-all-time inference: (CNR5.6), proved independently of CNR2, identifies that minimizer first. The weaker elementary sublog-horizon argument below also suffices, so the family conclusion need not depend on Laurent.

**Elementary check of Q->0 for this family.** For any prescribed length-a word with r odd inputs, its affine offset is at most `(3/2)^r-1`. This follows by moving every zero before every one to maximize the offset, or directly from the geometric odd-step contribution sum. The nonzero coefficient gap is at least `2^{-a}`. Hence, whenever

```math
X>2^{a+1}(3/2)^r,
```

an expanding coefficient gives `|Y-X|>=X/2^a`, and a contracting coefficient gives

```math
|Y-X|\ge X/2^a-((3/2)^r-1)>X/2^{a+1}.
```

The family has log_2 X of order 3^{r-1}, whereas `a+r log_2(3/2)=O(r)`, so this condition holds eventually. Therefore

```math
0<Q(X;E_*)<(a+1)/\log_2 X\longrightarrow0.
\tag{CNR5.9}
```

This is an elementary **family** bound, not a replacement for the parent's stronger logarithmic-horizon universal theorem.

### 4. The large height is necessary within this complete terminal grammar

Consider **any** positive odd X with exactly r initial odd sources whose r-th value is `2^K`, r>=2. The odd-iteration formula forces

```math
X+1=2^r(2^K+1)/3^r,
\qquad3^r\mid2^K+1.
```

Consequently K must be odd. For odd K the elementary valuation identity is

```math
\nu_3(2^K+1)=1+\nu_3(K).
```

For completeness: write K=3^s v with v odd and prime to3. The congruence modulo9 gives `nu_3(2^v+1)=1` for v=1 or5 modulo6. Each cubing then raises the valuation exactly once, because for `z=-1+3^j b`, 3 not dividing b, the valuation of `z^2-z+1` is exactly1. This proves the identity by factoring `z^3+1=(z+1)(z^2-z+1)`.

It follows that `3^{r-1}|K`, in particular

```math
K\ge3^{r-1}.
\tag{CNR5.10}
```

So the exponential bit-height price is forced in this **one odd run ending at an exact power of two** class. It is not a universal height price for all near returns or all converging paths. Releasing the terminal power-of-two requirement changes the observation class and is an important surviving constructive route.

## CNR6 — The surviving high-precision route would require super-polynomial rebound

This is a consequence of parent CNR1 and its licensed Laurent gap, not a new conserved quantity. Suppose X_j->infinity are starts with actual attaining times n_j, endpoints Y_j, and one fixed epsilon>0 such that

```math
|Y_j-X_j|\le X_j^{1-\epsilon},
\qquad (\log(n_j+1))^2=o(\log X_j).
\tag{CNR6.1}
```

Exact equality is allowed. The bound `d_{n_j}=exp(-O((log(n_j+1))^2))` is `X_j^{-o(1)}`, so the relative error is eventually below d/4. CNR1.3 forces an actual odd source m_j with

```math
m_j<2n_j/(3d_{n_j})=X_j^{o(1)}.
```

The remaining actual tail from that state ends at `Y_j>=X_j/2`. Hence for **every fixed A>0**,

```math
Y_j/m_j^A\longrightarrow\infty.
\tag{CNR6.2}
```

This prices a hypothetical high-Q family more precisely: at sub-stretched-logarithmic attaining times it must make a same-orbit ascent larger than every fixed power of a visited odd state. It does not prove that such ascents cannot occur. A uniform polynomial future-peak bound would reject this particular route, but no such bound is assumed here, and much longer attaining times remain a second route. The phenomenon is closely related to the harmonic-height mechanism in Rozier–Terracol's paradoxical-sequence study; that paper's conjectural peak/stopping bounds are not imported as theorems.

## Strongest-prior relation and review

CNR5 uses classical native cylinders/odd iteration and elementary 3-adic valuation; the additional assembled payload is the **certified all-time minimizer**, changing word/time, relative error tending to zero, and the exact price within the terminal grammar. It is not external novelty certification. Parent CNR4's fixed-minimizer family remains useful only for the post-first-descent distinction. CNR5 is the stronger varying-word closeness benchmark, but still not an adversary with positive limiting Q.

CNR6 specializes the existing product/Diophantine mechanism to the precise high-precision family quantifiers. JASPER2/06 independently developed the stronger harmonic-height formulation; shared conclusions should be credited once, with different external-gap versions distinguished.

Requested noncoauthor challenge: verify the power-of-two terminal construction, whole-path minimizing time, both signs of approximation, and the valuation-bound **class restriction**; challenge whether the super-polynomial rebound formulation improperly inserts an unproved future-peak bound. No such bound is part of the claims. No finite experiment, native sweep or extra resource use occurred in deriving these analytic extensions.
