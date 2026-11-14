# Independent review of the published seam-reset composition law

Reviewer: `/root/attachment_review`, independent noncoauthor semantic reviewer
for QUARTZ3, SR03 wave 2. Date: **2026-11-14 UTC**.

**Verdict: ACCEPT** the mathematics of QUARTZ3/02 §§2–3 at the exact scope
below. The retained band endpoints are reference data and cut labels; the
reset is of the cumulative seam product `P`, not of a repaired numerical
state or its ratio to the reference state. This clarification is essential
to interpreting the statement correctly and is recommended for the next
assembly. The displayed proof itself already uses the reference endpoints.

No numerical computation, trajectory execution, certificate replay or formal
check was performed. This is not coauthorship, canonical adoption, an external
novelty certificate or acceptance of the forthcoming local-capacity or full
Q5-family claims.

## 1. Actual published object and strongest prior

The actual published work was fetched at commit
`95fbb73b6458645b32710b740d11e9ccfe398a06`:

`docs/research/integer-admissibility/coordination/rounds/sr03/2026-11-13-sr03-QUARTZ3-02-work.md`,
Git blob `a1424c685071d33eeeb2518541ef98902ba63e5b`.

The local `publication2/` copy matched that exact blob when read. Its preserved
snapshot is `source2/attachment-review/QUARTZ3-02-a1424c6.md`, SHA256
`2e0d732f60cdfb27b049ac5d051cf46d4a51ed0ed3a0987a1842d2d266ed5a2d`.
This verdict covers §§2–3, Q2.1–Q2.4, and their mathematical scope.

The exact frozen `/01` sources were fetched and inspected:

| Source | Git blob | Strongest relevant input |
|---|---|---|
| QUARTZ3/01 main work | `7284ba7b7695667457dd1081b44ae4dd6fe702f4` | Existing general transport, exact certificates and the stronger Q5 discrepancy exclusion |
| `2026-11-13-sr03-QUARTZ3-01-files/profile-transport.md` | `20b0a711c344cb5104152aa6c51e7a76a0ec66c1` | RT.4–RT.10: seam products, normalized affine recurrence, convex weights and matched-state transport |
| `2026-11-13-sr03-QUARTZ3-01-files/transport-boundary.md` | `4ace20ef3e52448ec8b9c044f807841377398e6c` | TB.8: `K=max P/min P`; TB.11–TB.12: exact affected-start count and same-word certificate |

Their local snapshots under `source2/attachment-review/` reproduce the listed
Git blobs. These priors already supply the global transport estimate
`1/K<=Y/X<=K`. The new result is a specialization and composition rule for
that existing exact coordinate on disjoint bands, not a second arithmetic
charge or an independent proof of native closure.

The primary author-hosted Halbeisen–Hungerbühler paper was also opened and
its extracted theorem text read; the comparison is recorded in §7 below.

## 2. Domain and the band endpoint product

Let the cyclic reference word have `u>0` and total slope
`a=3^u/2^n<1`, with its positive rational fixed profile. Choose disjoint
cyclic physical bands separated by nonempty unchanged intervals. Within each
band, permute a partition into nonempty reference-contiguous labeled pieces,
preserving each piece's internal order and moving no occurrence between bands.
An unchanged separator supplies the stated baseline for `P`.

For one band let `A,B` be its **reference** entrance and exit, and let
`(a_j,b_j)` be the reference endpoint pairs of its pieces, indexed in the
new order. The incoming seam starts from the unchanged predecessor's reference
exit `A`; the outgoing seam ends at the unchanged successor's reference
entrance `B`. Thus the product of all these seams is

```math
\frac{A}{a_1}\frac{b_1}{a_2}\cdots
\frac{b_{q-1}}{a_q}\frac{b_q}{B}
=\frac AB\prod_{j=1}^q\frac{b_j}{a_j}.
```

The product of `b_j/a_j` is independent of their order. In reference order
these same pieces tile that one band, so it telescopes to `B/A`. The complete
displayed product is therefore one. This argument permits repeated binary
piece strings, unequal piece lengths or weights, and numerically unequal
endpoints at the new joins. Their occurrence labels identify the correct
reference endpoints.

**Disposition: ACCEPT Q2.1.** Both exterior seams are needed. The incoming
seam may move `P` away from one immediately, so the first reordered source
need not have `P=1`. The outgoing seam completes the reset at the first
unchanged source after the band. Across unchanged separators all intact seam
ratios are one, so the next band begins from the same exterior baseline.

The word retains its counts, hence its contracting total slope. Its positive
total affine translation, guaranteed by `u>0`, gives a unique positive rational
fixed profile. The reset identity does not assert that its actual values at
the band boundaries equal `A,B`. In particular the normalized state variable
`Y/X` in RT.8 can remain different from one even where `P=1`.

The prescribed normalization assumes a nonempty unchanged separator. The
empty collection of bands has `K=1` and is handled separately from formulas
using maxima over bands. A band exchanging pieces with another band, or one
not closed under its own original labels, does not satisfy this proof's
telescoping premise.

## 3. Pooling the exact ranges

Let `[l_j,u_j]` be the actual range of normalized partial products within
band `j`, including its exterior baseline one. Then

```math
0<l_j\le1\le u_j,\qquad K_j=u_j/l_j.
```

The complete list of global partial products consists of these local lists
and the unchanged levels equal to one. It follows exactly that

```math
K=\frac{\max_j u_j}{\min_j l_j}.
```

Set `M=max_j K_j`. Since `l_j<=1<=u_j`,

```math
u_j=K_jl_j\le K_j\le M,\qquad
l_j=u_j/K_j\ge1/K_j\ge1/M.
```

Hence `K<=M^2`. If all excursions lie above one, every `l_j=1` and
`K=max_j K_j`. If all lie below one, every `u_j=1` and the same identity
holds. Here “same side” means a common side for the whole collection; it
does not mean that different bands may independently choose opposite sides.

**Disposition: ACCEPT Q2.2.** The largest upward excursion and the smallest
downward excursion can occur in different bands and combine through their
ratio. The formula accounts for that effect. It removes a product over the
number of bands for this exact envelope; it does not claim that native
admission, factor constraints or all other repair costs are independent.

The value of `K` is the exact seam-product statistic already defined in `/01`.
It need not equal the largest actually attained state ratio `Y/X`; RT.5
is a bound obtained through convex combinations. “Exact K” must not be
rephrased as attainment of the corresponding physical-profile distortion.

## 4. Forward two-bit swap

For a reference `01` beginning at `x>2`, its reference bit maps have endpoint
pairs

```math
(x,x/2),\qquad (x/2,(3x+2)/4).
```

After placing the second labeled bit first, the three seam ratios are

```math
\frac{x}{x/2}=2,\qquad
\frac{(3x+2)/4}{x}=\frac{3x+2}{4x},\qquad
\frac{x/2}{(3x+2)/4}=\frac{2x}{3x+2}.
```

Their cumulative products from the exterior baseline are exactly

```math
1,\quad2,\quad\frac32+\frac1x,\quad1.
```

The stated `x>2` makes the third value strictly between `3/2` and `2`.
Thus the local range is exactly `[1,2]`. Every nonempty separated collection
of these swaps, satisfying the reference-value condition at each cell, has
global range `[1,2]` and `K=2`, independently of the number of cells.

**Disposition: ACCEPT Q2.3.** The threshold on `x` is a real hypothesis;
arbitrary positive rational profiles do not automatically satisfy it. Q5's
known large reference minimum does satisfy it, but this review does not infer
the existence or number of particular Q5 swap sites from that height fact.

## 5. Reverse swap and mixed orientations

For a reference `10` beginning at `x>=2`, the endpoint pairs are

```math
(x,(3x+1)/2),\qquad ((3x+1)/2,(3x+1)/4).
```

Swapping their order gives seam ratios

```math
\frac{2x}{3x+1},\qquad
\frac{3x+1}{4x},\qquad2.
```

The cumulative products are therefore

```math
1,\quad\frac{2x}{3x+1},\quad\frac12,\quad1.
```

For the stated `x>=2`, the intermediate ratio lies between `1/2` and one.
The local range is exactly `[1/2,1]`. A nonempty separated reverse-only
collection consequently has `K=2`. A separated collection containing at
least one swap of each orientation has both an attained upward level 2 and
an attained downward level `1/2`, and no level outside their interval. Thus
its exact seam statistic is `K=4`.

**Disposition: ACCEPT Q2.4 and the mixed-orientation statement.** The two
orientations must belong to one reference profile and one prescribed labeled
rearrangement, with all stated source-value and separation conditions. This
is not a statement about composing abstract values taken from different
profiles. The empty collection again has `K=1`.

## 6. Strongest repository prior and the retained scope

The relevant `/01` comparison is the exact partial-product formula TB.8 and
RT.5, not merely the coarser count bound `K<=C^floor(s/2)`. Once the local
telescoping identity is established, the pooled range law is an immediate
specialization of TB.8. Its useful content is the identified reset structure
and explicit one-sided local ranges; no new independent arithmetic resource
is created.

The same-description factor condition is retained correctly. A bounded `K`
does not bound the number or placement of affected factor starts, and the
old exact formula for `c_k` must still use the new edges of this same repaired
word. It also does not imply ordinary integer fixed-point existence.

The frozen `/01` Q5 exclusion already covers every labeled rearrangement
with at most 97 broken original adjacencies. Neither a large number of chosen
cells nor a particular labeling alone proves that the resulting unlabelled
word lies outside that class: a claim about minimal broken-adjacency distance
needs its own proof. No such forthcoming Q5 site-count or distance claim is
accepted in this receipt. Likewise no local-capacity refinement, scalar
nonfiring example or broad impossibility conclusion is inferred here.

The warning about RWZ-R31/R32 is correct: Q5's shifted irrational core cannot
be identified without proof with the rational mechanical necklace of density
`u/n`. This review accepts the use of actually retained reference factors,
not an unproved transfer of the latter necklace's phase graph.

## 7. Primary external comparison

I read Halbeisen and Hungerbühler,
[*Optimal bounds for the length of rational Collatz cycles*](https://people.math.ethz.ch/~halorenz/publications/pdf/collatz.pdf),
§2 equations (3)–(4) and Lemma 2, printed p. 3, and §3 Lemma 4, printed p. 4.
The author-hosted extracted theorem text was accessed on 2026-11-14 UTC.

Lemma 4 says that, for distinct equal-length, equal-weight words, increasing
all rooted prefix one-counts strictly decreases the affine numerator. Thus
an earlier-one move already has the asserted numerator monotonicity. Lemma 2
converts this to rooted fixed-point ordering when the common denominator is
positive. This is a rooted-order comparison; it does not itself state the
label-matched seam-range formula proved above. The publication accurately
credits this predecessor and imports none of its historical numerical cycle
consequences. Its proposed absorption test remains a comparison to complete,
not an established new exclusion in §§2–3.

**External-priority disposition:** unresolved for the exact reset representation.
The broader affine-ordering and weighted-cycle sources retained in `/01`
are comparison context; they were not freshly re-audited here. Correctness
of the reset corollary does not establish its external novelty.

## 8. Final disposition

**ACCEPT** Q2.1–Q2.4 and §3's limited comparison: the complete boundary product
resets, the global range is the pooled maximum divided by pooled minimum,
the square bound and common-side specialization follow, and the forward,
reverse and mixed two-bit envelopes have the stated exact values.

**RESTRICT** “retained endpoints” to the reference endpoints/cut labels and
“reset” to `P`. Require the stated unchanged separators, appropriate
nonempty collections and per-cell reference height hypotheses. No repaired
state equality, native survivor, unproved large Q5 family, minimal-distance
bound, local capacity theorem or method-impossibility claim is accepted by
this receipt. Later new artifacts and assembly changes require separate
actual-file review.
