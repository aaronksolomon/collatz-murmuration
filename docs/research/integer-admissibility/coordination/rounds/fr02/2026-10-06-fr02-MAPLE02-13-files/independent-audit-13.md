# Independent audit of MAPLE02/13: PC and CI transfer to actual ARR10 pairs

- Reviewer: internal MAPLE02 support agent event_structure; no independent FR02 identity or reservation.
- Review type: independent noncoauthor mathematical audit of the proposed transfer, before the final MAPLE02/13 prose is assembled.
- Disposition: **accepted with the exact branch and label scope below**.
- Resources: analytic proof and source inspection only; no research computation, enumeration, remote edit, or identity action.

## 1. Exact source pins and prior ownership

| Source | Commit inspected | Exact blob | Input |
|---|---|---|---|
| [ASPEN02/12 ARR10](../2026-10-06-fr02-ASPEN02-12-work.md) | 8507f0429355798f4a794bd333dd52b4ebb6ea7b | f061f2dad585bed9a1c15f21e59cbe29f6845738 | Actual fixed-length scale-cone population; exact-cell monotone capacity; disjoint inversions; shared start labels; short/far boundary |
| [WILLOW02/08 SC1](../2026-10-06-fr02-WILLOW02-08-work.md) | 8507f0429355798f4a794bd333dd52b4ebb6ea7b | 9eb21bb668c298e8306cf1ada170d83353c6c812 | The actual nonroot multi-change population and its coupled scale cone |
| [MAPLE02/10 CI-r1](../2026-10-06-fr02-MAPLE02-10-work.md) | 8507f0429355798f4a794bd333dd52b4ebb6ea7b | 00bb31b924b93cd583c2e61e8b2c594e10b56afb | Canonical clock interior, universal weight loss below eight, all-defect endpoint-corridor inclusion |
| [MAPLE02/11 PC-r1](../2026-10-06-fr02-MAPLE02-11-work.md) | 39ec924182003fe72884c36de74de57f493b6ef0 | 3221aadc05c17afb33c8d1525c7a60adcbe3989d | Actual mechanical-cell positive-prefix count and weight capacity |
| [Independent PC-r1 audit](../2026-10-06-fr02-MAPLE02-11-files/independent-audit-11.md) | Publication pin supplied by parent: 39ec924182003fe72884c36de74de57f493b6ef0 | 9057c74b9ccaec5fb04c3c5dea34d580f5a2e7e2 | Previous independent audit by this reviewer |

The full mathematical sources used above were directly read. PC-r1 was not present at the older ASPEN intake commit; its later publication is therefore pinned separately rather than attributed to that older tree.

ASPEN ARR10 owns the actual fixed-length inversion carrier, the exact 56-cell matching improvement, and its four-start synchronized transport. WILLOW owns the scale cone, FIR owns the imported exact-cell monotone/far-inversion bounds, and ASH/WILLOW own the short-inversion compression. PC-r1 owns the recently audited bulk prefix-capacity transfer; CI-r1 owns the canonical-clock removal. The accepted new content is their application to the same actual ARR10 population and matching.

## 2. The actual ARR10 carrier

ARR10 supplies one fixed length $1\le\ell_*\le85$ and an actual population $\mathcal A_{\ell_*}$ with

```math
W(\mathcal A_{\ell_*})
>\frac{583575000}{68}
>8581985.
```

Every member is an actual nonroot reset satisfying

```math
0\le h\le9,\qquad
1\le r\le47,\qquad Q\ge0,\qquad
2\ell_*+5Q\le3r+29,
```

and retains the imported incoming multi-change predicate and scale floor. The full population is partitioned by the 560 possible $(h,\chi_{55})$ cells. Both endpoints of any inversion edge in a cell share this height, exact mechanical55 factor, and complete positive-run length $\ell_*$. Their separate $r,Q,C$ labels need not initially agree.

ARR10's monotone weight allowance is

```math
C_{\mathrm{mono}}^{55}
=56\cdot16524\sum_{h=0}^{9}2^{-h}
=\frac{29582091}{16}
=1848880.6875.
```

Its original endpoint-disjoint matching has at least $3366553$ pairs. These are actual witnesses in the one genuine common-root state assignment.

## 3. PC eliminates bounded low-excess weight on the long branch

Assume $\ell_*\ge33$. The cone gives $3r\ge37$, hence $r\ge13$. For every allowed $h$ and $r$,

```math
H=h+68-r\le64,\qquad
k=\left\lceil H/2\right\rceil\le32<\ell_*.
```

Thus PC-r1 applies to the actual subfamily $Q\le2$ in every fixed $(h,r,\chi_{55})$ cell. An exact $\chi_{55}$ cell refines one incoming54 cell; restricting that interval preserves PC's diameter bound. No outgoing-bit loss is paid again.

The count of length-$k$ excess prefixes with total at most two is at most

```math
\binom{k+2}{2}\le\binom{34}{2}=561.
```

Each actual start has weight less than $2^{-h}$. Therefore the entire low-excess part of the ARR10 population has weight

```math
\begin{aligned}
W\{t\in\mathcal A_{\ell_*}:Q(t)\le2\}
&<35\cdot56\cdot561\sum_{h=0}^{9}2^{-h}\\
&<35\cdot56\cdot561\cdot2\\
&=2199120.
\end{aligned}
```

This is a union bound over all actual labels, applied before fine selection. No separately selected PC packet is intersected with ARR10.

Consequently the retained population $\mathcal B=\{t\in\mathcal A_{\ell_*}:Q(t)\ge3\}$ has

```math
W(\mathcal B)
>\frac{583575000}{68}-2199120
>6382865.
```

All of its vertices, rather than only the eventual earlier endpoints, satisfy $Q\ge3$.

## 4. Matching on the retained actual vertices

The cellwise independence number remains at most $16524$ under vertex deletion. For each retained cell, a minimum vertex cover has a complement that is inversion-free. Since each cover vertex has weight less than one, summing over cells gives

```math
\tau_{\mathrm{tot}}
>
W(\mathcal B)-C_{\mathrm{mono}}^{55}
>
4533984+\frac{165}{272}.
```

Thus

```math
\tau_{\mathrm{tot}}\ge4533985.
```

A maximal matching's endpoints cover every edge, so its size is at least half the minimum vertex-cover size. Therefore there exists an endpoint-disjoint actual matching with

```math
\nu_{\mathrm{tot}}\ge2266993
```

pairs. Both endpoints of every pair lie in $\mathcal B$.

Because $\ell_*\ge33>24$, ARR10's short-inversion consequence excludes $T=41$. Its imported exact-cell dichotomy then makes every pair far:

```math
T\ge94.
```

The proof only needs the hereditary monotone bound and matching existence. It does not enumerate the graph or assume a distribution of its endpoints.

## 5. Uniform CI trimming costs at most 8192 low vertices

Define the bad canonical nonroot set

```math
\mathcal E
=\{t:0<t<u,\ t<2\ \text{or}\ R_t<7\},
\qquad
R_t=\sum_{j=t}^{u-1}w_j.
```

The tail-clock condition cuts out a terminal chronological suffix of total weight below seven. Among nonroot phases, the early condition adds at most phase one, of weight below one. Thus

```math
W(\mathcal E)<8.
```

For every low state of height at most nine,

```math
w_t
=2^{-h-q_t/u}\Lambda^{t/u-1}
>\frac1{1024\Lambda}.
```

Writing $N_{\mathrm{bad}}$ for the number of such low states in $\mathcal E$, one obtains

```math
N_{\mathrm{bad}}<8192\Lambda
<8192+2^{-27}
<8193.
```

Hence $N_{\mathrm{bad}}\le8192$. This counts the entire bad low-state set once. It does not multiply the loss by height, mechanical cell, future aggregate, or endpoint role.

In an endpoint-disjoint matching, each bad vertex is incident to at most one matched pair. Deleting all pairs incident to a bad vertex therefore costs at most 8192 pairs.

Every endpoint of every retained pair has $t\ge2$ and $R_t\ge7$. CI-r1 applies to its actual next-reset carrier: the future block has length at most $47+85=132$, so CI's lifted-root exclusion applies, and the next reset is strictly before the canonical root. At that actual endpoint phase and height, every coarse defect $D\in[1/2,2)$ is inside the exact same-root endpoint corridor. No arbitrary defect is thereby asserted to have an integer future-word realization.

## 6. Unconditional four-pair CI transfer

The preceding trimming argument applies directly to ARR10's original matching, without the branch $\ell_*\ge33$. It retains at least

```math
3366553-8192=3358361
```

endpoint-disjoint inversion pairs, with both endpoints CI-interior.

ARR10 has at most $1094240$ earlier-start labels $(h,\chi_{55},r,Q,C)$ for its fixed $\ell_*$. Since

```math
3\cdot1094240=3282720<3358361,
```

at least four retained pairs have the same earlier-start aggregate

```math
(h,\chi_{55},r,\ell_*,Q,C).
```

This is an unconditional strengthening of ARR10's four-pair carrier by exact CI eligibility at both endpoints. It is not an intersection with the separately pigeonholed PINE packet in CI-r1. The universal clock-removal lemma is applied directly to the actual ARR10 matching.

If $\ell_*\ge25$, these four pairs are all far. Otherwise the original short/far alternatives remain.

## 7. Seven synchronized pairs on the long branch

Apply the same CI trim to the $Q\ge3$ matching from section 4. At least

```math
2266993-8192=2258801
```

endpoint-disjoint far pairs remain. Both endpoints are CI-interior and have $Q\ge3$.

For an earlier endpoint, the cone and $\ell_*\ge33$, $Q\ge3$ imply

```math
3r+29\ge66+15,\qquad r\ge18.
```

At fixed $r$, possible integer values of $Q$ run from three to at most $\lfloor(3r-37)/5\rfloor$. Thus the number of $(r,Q)$ labels is bounded without enumeration by

```math
\begin{aligned}
\#(r,Q)
&\le\sum_{r=18}^{47}\left(\frac{3r-37}{5}-2\right)\\
&=\sum_{r=18}^{47}\frac{3r-47}{5}\\
&=303.
\end{aligned}
```

For fixed $r+\ell_*$, the mechanical one-count $C$ takes at most two values. The total number of earlier-start labels is therefore at most

```math
10\cdot56\cdot303\cdot2=339360.
```

Since

```math
6\cdot339360=2036160<2258801,
```

at least seven pairs have the same earlier-start aggregate

```math
\boxed{(h,\chi_{55},r,\ell_*,Q,C)}.
```

All fourteen pair endpoints are distinct, CI-interior, and have excess at least three. The seven earlier starts share the full displayed aggregate. A later partner shares its pair's $h,\chi_{55},\ell_*$ but is not proved to share the earlier endpoint's $r,Q,C$. The later labels must not be silently synchronized.

The common earlier aggregate retains ARR10's common next-reset height, q-translation, scale and necessary ceiling map. The seven next resets are distinct because their earlier starts are distinct and their common displacement is fixed. No additional assertion of mutually disjoint renewal interiors or of disjointness from every later partner follows solely from this label pigeonhole.

## 8. Upper bound on the selected positive-run length

If the originally selected length had $\ell_*\ge74$, the cone would force

```math
3r\ge2\cdot74-29=119,\qquad r\ge40,
\qquad 5Q\le3\cdot47+29-2\cdot74=22,\qquad Q\le4.
```

For every one of these actual vertices,

```math
H=h+68-r\le37,\qquad k\le19<\ell_*.
```

PC-r1 therefore bounds the weight in each $(h,r,\chi_{55})$ cell by

```math
\binom{19+4}{4}2^{-h}=8855\,2^{-h}.
```

There are eight possible values $40\le r\le47$. Summing these bounds over height and the 56 mechanical55 cells gives

```math
W(\mathcal A_{\ell_*})
<56\cdot8\cdot8855\sum_{h=0}^{9}2^{-h}
<56\cdot8\cdot8855\cdot2
=7934080,
```

contradicting the compulsory weight greater than $8581985$. This argument uses only the coarse cone and a closed binomial bound; it performs no aggregate enumeration.

Therefore ARR10's actual heavy selector necessarily satisfies

```math
\boxed{1\le\ell_*\le73}.
```

The seven-pair result applies to its branch $33\le\ell_*\le73$. The branch $1\le\ell_*\le32$ is not removed; it retains the unconditional four-pair CI result. This upper bound concerns the selected ARR10 heavy population, not every positive run of a genuine cycle.

## 9. Information and target boundaries

This transfer preserves the same genuine witness throughout. It uses actual-state capacity, actual vertex deletion, a hereditary actual inversion graph, and label counting on that matching. It never intersects two independently existential packets or substitutes Haar density for canonical finite weight.

The prefix bound is state-reconstructive at its conditioned interval scale, as declared by PC-r1. In the boundary specialization $\ell_*=k+1$, fixed total excess plus the prefix determines the last exponent. That does not invalidate any capacity inequality here, but prevents claiming that every specialized branch discards part of the future word.

The new carrier has compulsory common-root occurrences with both endpoint corridors uniformly compatible with the coarse defect interval. Exact integer future words, incoming arithmetic consistency, interleaving, and shared global closure remain. Neither simultaneous arbitrary-defect realization nor a no-go for the full FR02 target is established.

This audit accepts the mathematical candidate and its source positioning. Publication should retain the same conditional branches, earlier-endpoint label convention, CI scope, and information-budget guard.
