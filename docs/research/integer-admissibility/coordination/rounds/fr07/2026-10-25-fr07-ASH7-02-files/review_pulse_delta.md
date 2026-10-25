# ASH7/02 — independent pulse-repair delta review

Reviewer: **`/root/independent_review`**, noncoauthor. Date: **2026-10-25 UTC**.

**Source-level verdict: ACCEPT**, after the endpoint correction recorded
below, the pulse-repair auxiliary at local Git blob
**8779e1ac346c694763e9fa2e9d4f35abcde3b1cf**, reviewed from
`/workspace/scratch/a8b230c23744/ash7-pulse-repair-aux.md`.
The reviewed delta is §§2–4 and its stated formal/mean scope.
An exact published ASH7/02 successor is not yet covered by this receipt.

The earlier [preselection receipt](review_preselection.md) and its accepted
old-support theorem at work blob e58f74a4dc50e94236ccdc02d3377566d643342d
remain unchanged. The pulse repair uses a different high-word support.

## 1. Endpoint objection and its correction

The first auxiliary draft allowed a pulse at $p=B-2$ in a plateau $[A,B)$.
Its two modified edges would be $(1,2)$ and the final ascent would supply
$e_B=1$. That produces a nonflat length-one packet, invalidating the
argument that every pulse has positive-run length at least two. The
reviewer returned **HOLD** on that full-fiber claim; the original endpoint
claim was not accepted.

The corrected construction requires **$p+2<B$**. It retains three plateau
departure positions although only two exponents change. The mechanical
one at $p+2$ is now an actual plateau exponent two, so the pulse packet
begins $(1,2,2)$, including the last permitted case $p=B-3$.
The correction is sufficient and explicitly preserved in the auxiliary.

## 2. Legal pulses and retained price hulls — ACCEPT

The fixed-row mechanical word has no 00 because $z/u>1/2$, and no 111
because $z/u<2/3$. Also $12z-7u>0$ ensures an adjacent 11 in every
12-increment window. These facts justify the bounded wait and the stated
40–51 separation of successive pulse starts.

At a chosen pulse, the replacement $(2,1)\mapsto(1,2)$ raises only
$L_{p+1}$ to one and restores height zero at $p+2$. All exponents remain
positive. The duration, total exponent, endpoint heights, retained first
edge, head and native windows remain unchanged.

Only one departure weight is halved per pulse. The stated upper
$P\le L/40+1$ on pulse count and price reduction below $P/6$ give

```math
\Pi'_{\rm high}>(39L/40-1)/6.
```

This exceeds 68 on every interpacket plateau, exceeds the initial
prescribed increment on its longer plateau, and exceeds T on the terminal
gap using the displayed fixed-row inequality and $L>7T+1$.
The unchanged low word still lies below each prescribed increment.

Rechoosing each gap's coefficient between its unchanged low price and
new high price therefore restores exactly the same prescribed mean
component prices. OAK's concatenation argument retains the observed-center
means, terminal mean, total-weight mean and full mechanical-deficit mean.
These statements remain means; no individual connector is attained.

## 3. Complete formal preselection mass — ACCEPT

The corrected endpoint guard preserves the incoming54 coverage on
$[A+54,B-2)$. Consecutive starts are at most 51 apart. While a new pulse
is completing, both changes of the previous completed pulse lie within
the preceding 54 edges. At the right boundary, a rejected next pulse is
at least $B-2$ and at most 51 after the last retained one, so every tested
index remains covered. The first 54-index guard handles the initial end.

On that interval, the mechanical-zero count, less at most one deleted
old reset per pulse, gives more than $3L/8-25$ retained reset sources.
Their heights are zero; their maximal one-runs have length one; their
complete positive runs have at most three exponent-two edges. Thus their
scales are at least $81/128>1/64$. This counts actual resets of each
formal word, not freely assigned source labels.

The original weight bound gives

```math
W(\widetilde{\mathcal M}_+\cap\text{high gap})
>(3L-200)/17>(L+5)/7.
```

The high gap's own weight is below $L+5$: its plateau contributes below L,
the first two departures below two, and its final one-run ascent below
three. The common head, native windows and all low gaps together contribute
below $8N+38$. The latter estimate charges the incoming native weight and
the outgoing packet weight once; it does not discard incoming losses.

Consequently the rebuilt mixture satisfies

```math
\mathbb E W(\widetilde{\mathcal M}_+^\omega)
>\frac17\left(\frac{3T}{\Lambda}-8N-38\right)
>\frac{3T}{8}
>\frac{23343T}{64000\Lambda}.
```

The displayed exact lower also exceeds
$(171/1250)(3T/\Lambda)$: the required comparison reduces to the printed
$(159/(1250\Lambda))T>8N+38$. The inherited bounds on N, T and
$\Lambda$ suffice. This pays the separately reviewed multi-change lower
on the same mixture; it is not an extra allocated resource.

## 4. Complete length-one fiber — ACCEPT after correction

The three-departure guard makes every pulse packet have positive-run
length two or three. The sole elevated departure it introduces therefore
cannot make that pulse an eligible nonflat length-one source.
Other plateau length-one packets retain their zero-height $(1,2)$ shape.

The start of an interpacket or terminal high gap has
$q_a\in(2z-u,z)$. The two phase cases in §4 correctly separate a flat
initial packet from the height-one excursion case. In the latter case,
the next plateau exponent is two and cannot be changed by a pulse at
that index, because its preceding mechanical increment is zero. The
nonflat starting packet therefore has positive-run length at least two.

Low-gap and final-ascent resets fail the short-run cutoff; incoming native
windows have no interior resets. This leaves only the preserved head and
the first two initial-head-gap indices as possible nonflat length-one
exceptions. Hence the claimed componentwise bound is valid:

```math
W(\widetilde{\mathcal A}_1^\omega
\setminus\widetilde{\mathcal F}_1^\omega)<k+2\le36.
```

The complete formal length-one fiber contains the unchanged marked flat
set, whose weight remains above the selected-class comparator. The proof
evaluates that complete formal fiber, rather than identifying it with the
marked set alone.

## 5. Restrictions, sources and resources

**RESTRICT:** this is compatibility in the declared formal-height and mean
price model. Unobserved ordinary integer states, global native incoming-word
admission, individual gap-price attainment and an individual native return
remain absent. The repair does not refute the accepted old-support upper:
the pulse words are outside that earlier specified support. It excludes no
genuine root, selected length or cycle, and proves no universal limitation
on stronger selector predicates.

The original mechanisms remain attributed to OAK's construction and the
adopted canonical weight/decoder framework. This review does not supply
a new construction or claim external novelty.

| Source | Exact Git blob |
|---|---|
| Corrected auxiliary reviewed here | 8779e1ac346c694763e9fa2e9d4f35abcde3b1cf |
| OAK7/01 §§5,7,9,11 | 23440d48fc04ccd7023c146854998cd761ad87e5 |
| MAPLE7/01 §§20–21 source-scope comparison | 20775f936f7db1241173a9648f3555bc5624c900 |
| ASH7/02 recovered preselection destination | e58f74a4dc50e94236ccdc02d3377566d643342d |
| FR03 exact weights, heights and clock | d8d37cefd34418db592c8c6b9101618cac0e3e46 |

**Resources:** analytic source and boundary review only. No numerical
execution, pulse/support/trajectory enumeration, arithmetic script,
finite-certificate replay, installation, formal check or remote write.
