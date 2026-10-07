# Independent audit of MAPLE02/11 PC-r1

- Reviewer: internal MAPLE02 support agent event_structure; no independent FR02 identity or reservation.
- Review type: independent noncoauthor mathematical and source-scope audit.
- Audited draft: [MAPLE02/11](../2026-10-06-fr02-MAPLE02-11-work.md), PC-r1.
- Source cutoff: b61f9d38ec3b94407722c00ac7c16bc8bedae979.
- Disposition: **accepted as a conditional capacity theorem and same-packet application**, with the information-budget guards now present in section 7.
- Resources: source inspection and analytic proof only. No research enumeration, numerical experiment, prefix generation, remote edit, or identity action.

## 1. Pinned sources and strongest prior

All source paths below are relative to this audit directory. Source blobs were checked at the declared cutoff; the relevant full source texts were read.

| Source | Exact blob | Audited role |
|---|---|---|
| [PINE02/10 HRA2](../2026-10-06-fr02-PINE02-10-work.md) | d4782baab95b68fb3f440277f1e001be0ea47ca2 | Prior first-disagreement dyadic valuation and finite-window stopping at the S129 anchor |
| [PINE02/11 HRA3](../2026-10-06-fr02-PINE02-11-work.md) | c4a9909bb645974071c92c37d794ad992c5e620d | Prior anchored recursive/Fibonacci prefix capacity |
| [ASPEN02/10-rev ARR8](../2026-10-06-fr02-ASPEN02-10-rev.md) | 44730f818ef5cd107b7a8f3692adfe46098996f8 | Authoritative revised mechanical-cell treatment and conditioned-domain guard |
| [ELM02/16 M39.2](../2026-10-06-fr02-ELM02-16-work.md) | acead6890f22fb4b128b3621c47a37c289e6cc4e | Exact 55-cell incoming54 partition without an outgoing-bit split |
| [WILLOW02/08 SC1](../2026-10-06-fr02-WILLOW02-08-work.md) | 9eb21bb668c298e8306cf1ada170d83353c6c812 | One synchronized actual packet with share greater than $1/260727500$ |
| [PINE02/08 C24--26](../2026-10-06-fr02-PINE02-08-int.md) | 59c4ff512269991b7d611c90d42ed8c94be39191 | Alternative packet, not intersected with SC1 in this proof |

PINE10/11 already supply the stopping and dyadic-capture principles. The accepted new transfer is to an actual common-root bulk cell, followed by a bounded-excess prefix count and a direct weight comparison on the existing SC1 packet. No new credit is assigned for the primitive stopping principle. The $Q=0$ single-word case overlaps earlier sparse-word capacity.

## 2. One ordinary mechanical cell and its state diameter

Let $q_t=[zt]_u$ and $c_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$. A complete incoming54 word fixes every last-$j$ sum $C_j$, for $1\le j\le54$. With $q=q_t$,

```math
C_j=-\left\lfloor\frac{q-jz}{u}\right\rfloor.
```

For each fixed $C_j$, this is one linear half-open interval condition on $q\in[0,u)$. Their intersection is therefore one ordinary interval. This directly rules out a hidden two-component charge. The identity $c_{t-1}=\mathbf1_{q_t<z}$ also separates the two sides of the ordinary angular cut.

For the fixed row,

```math
u=137528045312,\qquad z=80448749305,
```

ELM M39.2 gives

```math
a=53z-31u=414308493,\qquad
b=24u-41z=2274365983,
```

and the 55 cell lengths

```math
39\times(a+b),\qquad14\times b,\qquad2\times a,
\qquad a+b=12z-7u=2688674476<u/50.
```

There is also a direct analytic verification of this gap description. On the first 53 cutpoints, the index map $j\mapsto j+12\bmod53$ is one cycle. Its forward angular increments are $a+b$ for $j<41$ and $b$ for $j\ge41$, and $41(a+b)+12b=u$. Adding cutpoints $q_{53}=a$ and $q_{54}=q_1+a$ splits two long gaps into $a,b$, giving the stated 55-gap multiset. This is a symbolic partition proof, not a research enumeration.

At one height $h$, the actual common-root corridors and

```math
A_t=2^{h+q_t/u}\Lambda^{-t/u}
```

place all starts in a containing interval $I$ satisfying

```math
\frac{\sup I}{\inf I}<2^{1/50}\Lambda^2,\qquad
\log\frac{\sup I}{\inf I}<\frac1{70},\qquad
\sup I<1.01\,2^{h+76}.
```

Here the fixed-row bound $0<\Lambda-1<2^{-40}$ and the retained root upper bound $x<2^{75}$ are sufficient. Thus

```math
\operatorname{diam}I
<\sup I\log\frac{\sup I}{\inf I}
<\frac{1.01}{70}2^{h+76}
<2^{h+70}.
```

The proof uses one actual root throughout. It does not assert that the union over independently varying roots has this diameter. No outgoing mechanical bit is needed.

## 3. Unfinished-prefix occupancy

Fix the actual zero-run length $r$. Suppose two actual starts $X,X'$ share the first $j$ positive exponents, with total $S_j$, and both runs continue beyond that prefix. Let $Y,Y'$ be the states immediately after it. Their next exponents are at least two, so

```math
Y\equiv Y'\equiv1\pmod4.
```

Subtracting the two identical affine forward recurrences, including the initial $r$ exponent-one edges, gives

```math
2^{r+S_j}(Y-Y')=3^{r+j}(X-X').
```

Consequently

```math
2^{r+S_j+2}\mid X-X'.
```

If $r+S_j+2\ge h+70$, the strict diameter bound forces $X=X'$. Distinctness of states on the least actual odd period then identifies the phase. The extra factor four is justified by the unfinished-prefix condition; no identical next exponent is required.

The recurrence identity is valid on a cyclic lift as well. The canonical root is a reset: its outgoing gap is zero and its incoming seam gap is positive. A positive run therefore cannot pass through the root without ending. An unfinished-prefix endpoint is not that reset. An incoming54 mechanical window may straddle the root, but its periodic mechanical extension obeys the same interval formula above. Thus this argument introduces no extra uncharged seam exception.

## 4. Count and weight capacity

Set

```math
H=h+68-r,\qquad k=\left\lceil\frac H2\right\rceil.
```

For $0\le h\le9$ and $1\le r\le47$, one has $21\le H\le76$ and $11\le k\le38$.

Consider all starts in the fixed $(h,r,\chi_{54})$ cell whose positive-run length is at least $k+1$ and whose total excess is at most $Q$. Every length-$k$ prefix is unfinished and has exponent sum at least $2k\ge H$. It therefore has at most one actual start.

The nonnegative $k$-tuples with total at most $Q$ are counted by the elementary slack-variable identity

```math
\#\{(d_1,\ldots,d_k):d_i\ge0,\ \sum d_i\le Q\}
=\binom{Q+k}{k}.
```

Actual nonroot start weights satisfy $w_t<2^{-h}$. Hence

```math
|\mathcal L_Q|\le\binom{Q+k}{k},\qquad
W(\mathcal L_Q)<\binom{Q+k}{k}\,2^{-h}.
```

The lengths may vary within this subfamily. No full-word conditioning or probabilistic residue penalty is used.

The adaptive variant is also correct. Stop at the first $j$ with $2j+\sum_{i\le j}d_i\ge H$. These prefixes form a prefix-free family and have length at most $k$. Zero padding to length $k$ is injective: otherwise the shorter stopping word would be a prefix of a longer stopping word, contrary to first crossing. Therefore

```math
|\mathcal L_Q|\le A_H(Q)\le\binom{Q+k}{k}.
```

No evaluation of $A_H(Q)$ is required for the stated conclusions.

## 5. Same-packet SC1 application

WILLOW08 SC1 supplies one actual packet with fixed $h,r,\ell,Q,C,\chi_{54}$ and

```math
W(\mathcal S)>\frac W{260727500}.
```

This is the same selected packet to which the capacity is applied. Its incoming multi-change condition, $c>1/64$, and at least nine displayed depth43 values are retained, without selecting a second independent existential packet.

Since $W>6\cdot10^9$ and

```math
23\cdot260727500=5996732500<6000000000,
```

its actual cardinality obeys

```math
|\mathcal S|>23\,2^h.
```

If this packet's fixed length satisfies $\ell\ge k+1$, the necessary conditions are

```math
A_{h+68-r}(Q)>23\,2^h,\qquad
\binom{Q+k}{k}>23\,2^h.
```

The draft's conservative consequences check:

| Long-run SC1 face | Analytic upper bound | Required lower bound | Verdict |
|---|---:|---:|---|
| $Q=0$ | $1$ | $>23\,2^h$ | Excluded |
| $Q\le1,\ h\ge1$ | $k+1\le39$ | $>46$ or larger | Excluded |
| $Q\le2,\ h=5$ | $\binom{38}{2}=703$ | $>736$ | Excluded |
| $Q\le2,\ h\ge6$ | $\binom{40}{2}=780$ | $>1472$ or larger | Excluded |
| $Q\le3,\ h=9$ | $\binom{41}{3}=10660$ | $>11776$ | Excluded |

Every row additionally requires $\ell\ge k+1$. These are conditional exclusions of an aggregate carrying the compulsory SC1 mass, not exclusions of all individual runs and not an exclusion of the whole FR02 target.

## 6. Information budget and exact limits

The stopping prefix is state-reconstructive at the conditioned interval scale. The draft correctly does not label it a proper nonreconstructive projection.

For a fixed exact $(\ell,Q)$ face with $\ell=k+1$, the first $k$ excesses and the total $Q$ determine the final excess. That specialization indirectly retains the complete positive word. The count remains valid, but a claim of unresolved word choices would be false without an additional completion check.

For $Q>0$ and $\ell\ge k+2$, the prefix count is strictly smaller than the raw count of complete positive compositions:

```math
\binom{Q+k}{k}<\binom{Q+\ell-1}{\ell-1}.
```

Even then, an individual prefix that uses all the excess can force an all-two suffix. The draft's stronger guard, requiring an actual residual composition with more than one admissible completion before claiming unresolved choices, is appropriate. The adaptive analogue requires stopping early enough to leave such a residual composition.

Nothing here proves that SC1 must select a rejected face. The branch $\ell\le k$, higher excess, and the unexcluded low-height cases remain. The scalar cone $2\ell+5Q\le3r+29$ alone does not remove all of them. No identification of SC1 with a separately selected PINE/CI packet or ASH/FIR inversion carrier is made. No Haar-to-finite-weight transfer, all-head selector, inverse integer realization, or full-row no-go follows.

The exact accepted addition is a finite actual-state capacity on one compulsory bulk packet. Its scope, prior credit, strict inequalities, root boundary, and last-edge guard are all adequate for publication as PC-r1.

