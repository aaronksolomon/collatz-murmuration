# MAPLE02 / 16 — independent fixed-rung image audit

- Reviewer: internal MAPLE02 helper, independent reviewer of the parent's BIRCH saturation correction and uniform residual-floor bound.
- Owning lineage: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A. No new identity, reservation or claim.
- Initial BIRCH source cutoff: a0fb65fe75632242d7162e5b1b110235fc9a9962.
- Strongest-prior reconciliation: ELM29 at c9a4b3ef0fe694209f9f5cdadef93e0a725593be and ELM30 at 4204453b5a000bece8599a60ba2b33d7968ef44a.
- Disposition: **accepted as an exact-word and terminal-\(K\) bound; it does not remove ELM30's twelve-skeleton saturation face**.
- Resources: analytic identities, a six-location interval bound, and source inspection only. No word enumeration, mathematical probe, numerical research run or remote mutation.

## 1. Directly inspected sources and hypotheses

All relative paths are under docs/research/integer-admissibility/coordination/rounds/fr02/.

| Source | Exact blob | Inspected ref | Input |
| --- | --- | --- | --- |
| AGENTS.md | 6651f445567c4c3e855fa99885a1ac4e2c2dfa60 | a0fb65fe75632242d7162e5b1b110235fc9a9962 | Unchanged analytic-only runtime contract |
| 2026-10-06-fr02-BIRCH02-15-work.md | a6b8e6160baabfc9ba3b01a30dcf0a09ea5bf8af | a0fb65fe75632242d7162e5b1b110235fc9a9962 | PT2 fixed-rung twelve-pair hypotheses; common first map and residual aggregate |
| 2026-10-06-fr02-BIRCH02-16-int.md | 6d3363034143ef994f7849ee297e07d4f985b21e | a0fb65fe75632242d7162e5b1b110235fc9a9962 | PT3 M48--M50 and the proposed twelve-type saturation face |
| 2026-10-06-fr02-ELM02-26-int.md | 3b2d6bd86e2eedd2cdac1bfa49500a25a4e470f5 | b0c872d81ce96617ee2b4c4a7b2c1d5af43584f7 | M73--M75: exact residual gap-mass-two language and clock ladder |
| 2026-10-06-fr02-ELM02-29-work.md | 9be6604d2037bf8d08dc5b61596e7d51f95b32df | c9a4b3ef0fe694209f9f5cdadef93e0a725593be | M83--M86: exact reset-block maps, ordered skeleton count, and prior elimination of the \(R=12,13\) skeleton-map noncollision faces |
| 2026-10-06-fr02-ELM02-30-int.md | 7bf443e7efe03e5fd8c368b26ea43cc1febff099 | 4204453b5a000bece8599a60ba2b33d7968ef44a | M87--M90: the surviving \(R=14,G=2\) twelve-skeleton/valuation saturation |

This audit is conditional on BIRCH PT2's stated early-rung branch of PINE CO2: twelve pairwise endpoint-disjoint actual far pairs share one earlier first-renewal aggregate and one exact return rung,

~~~math
(r,Q,C,\ell,T_m),\qquad
T_m=41+53m,\quad 1\le m\le5.
~~~

Their first next resets \(v_i=\nu(s_i)\) and partners \(t_i\) have common residual data

~~~math
R=T_m-(r+\ell),\qquad
G=(24+31m)-(\ell+Q),\qquad
c_R=\frac{3^R}{2^{R+G}}.
~~~

The positive residual branch has \(s_i<v_i<t_i\). The common first aggregate gives one common first-renewal state ceiling map. Heights and mechanical cells need not be common across the twelve pairs; neither is required for the image counts below.

The original twelve-pair selector is used at BIRCH's stated inherited scope. This audit does not establish an unconditional selection into its early-rung branch, identify it with a separate MAPLE paired family, or re-audit the predecessor's population count.

## 2. Exact gap-mass-two language

Fix \(G=2\), and index residual gaps by \(0,\ldots,R-1\). Since both endpoints are resets,

~~~math
g_0=0,\qquad g_{R-1}\ge1,\qquad
\sum_{i=0}^{R-1}g_i=2.
~~~

Necessarily \(R\ge2\). There are exactly the following words:

- Both units at the final position: \(g=0^{R-1}2\).
- One unit at a position \(j\in\{1,\ldots,R-2\}\), and the other at the final position.

Thus there are exactly \(R-1\) formal words. Additional actual height, phase or integer restrictions can only reduce the available image.

The one-block versus multi-block split needs care:

- The terminal gap \(2\) word is one complete renewal, with positive length one and positive excess one.
- The choice \(j=R-2\), when present, has adjacent terminal gaps \(1,1\). It is also one complete renewal, with positive length two and excess zero.
- Only \(1\le j\le R-3\) produces two positive runs separated by a nonempty zero run, hence two complete residual renewals.

Accordingly, for \(R\ge3\), there are exactly two one-block words and \(R-3\) multi-block words. ELM26's structural sentence calling every Type B word two-block omits the adjacent-terminal case; its exact word language and ladder formula are unaffected.

## 3. The proposed twelve-type saturation at \(R=12,G=2\) is impossible

At \(R=12\), the complete language has eleven words:

~~~math
N_{\rm one\text{-}block}=2,\qquad
N_{\rm multi\text{-}block}=9,\qquad
N_{\rm total}=11.
~~~

The nine multi-block words are indeed indexed by BIRCH M50's first residual block length \(a=2,\ldots,10\). That part of M50 is correct.

The missing restriction is on its one-block inventory. Its generic bound of at most three one-block \(K\)-values is valid for general fixed \((R,G)\), but on this exact \(G=2\) face only two one-block words exist. Three actual one-block occurrences therefore already repeat an exact residual word, and hence its \(K\).

More directly, twelve actual residuals distributed over eleven available words force exact residual-word repetition by pigeonhole. Thus BIRCH M50.3's proposed configuration of three distinct one-block maps and nine distinct multi-block words cannot occur.

For the two repeated residual words, the homogeneous coefficient and exact affine numerator coincide. Together with the already common first-renewal state map, they have one common two-stage state transport.

This removes the asserted no-repeated-map saturation alternative. It is not a row exclusion: BIRCH PT2 already treats repeated two-stage maps as an order-compatible/nonfiring outcome.

ELM29 M85 is the stronger current prior for this correction. Its exact reset-skeleton quotient has only ten maps at \(R=12,G=2\), because both one-block words share one aggregate map. It also forces a skeleton-map collision at \(R=13,G=2\), with eleven skeletons. Thus no new priority is claimed here for removing those two skeleton-map noncollision faces. The direct eleven-word argument at \(R=12\) additionally makes exact residual-word repetition explicit.

## 4. A stronger uniform bound on rounded residual maps

ELM26 M75.5 owns the exact clock ladder. With \(p=3/2\), it is

~~~math
S_L=\frac14\left[p^R+p^L-2\right],
\qquad
0\le L\le R-2,
~~~

and the corresponding residual ceiling correction is \(K_L=\lfloor S_L\rfloor\).

For \(R\ge7\), all first six locations \(L=0,\ldots,5\) are present. Their entire span is

~~~math
S_5-S_0
=\frac14\left[(3/2)^5-1\right]
=\frac{211}{128}<2.
~~~

Real numbers lying in an interval of length strictly below two have at most three distinct integer floors. The remaining locations \(L=6,\ldots,R-2\) number \(R-7\) and contribute at most one new floor each. Therefore

~~~math
\boxed{
\#\{K_L:0\le L\le R-2\}\le R-4
\qquad(R\ge7).
}
~~~

For \(2\le R\le6\), the trivial exact-word count gives at most \(R-1\le5\) floors. Combining the cases,

~~~math
\boxed{
G=2,\quad 2\le R\le15
\quad\Longrightarrow\quad
\#K\le11.
}
~~~

The proof uses a single exact span and a symbolic count of the remaining positions. It evaluates no list of words or floor values.

## 5. Twelve fixed-aggregate pairs repeat a terminal K-label through \(R=15\)

For any actual residual with these fixed data,

~~~math
X_{t_i}=\left\lceil c_R X_{v_i}\right\rceil+K_i,
\qquad
c_R=\frac{3^R}{2^{R+2}}.
~~~

When twelve pairs have one fixed \(R,G=2\) with \(R\le15\), the preceding bound forces \(K_i=K_j\) for two distinct pairs. Both actual endpoint equations then use the same terminal rounding formula

~~~math
F_K(X)=\left\lceil c_R X\right\rceil+K.
~~~

Composing this formula with the inherited common first-renewal state map gives one formula that transports the two selected actual inputs to their actual terminal outputs. This is a statement on those occurrences and their word-admissible domains; it does not prove equality of their canonical ordered reset-skeleton composition functions.

There are two different conclusions:

1. At \(R=12\), eleven exact words already force repetition of an exact residual word and its affine numerator.
2. For \(R=13,14,15\), the uniform floor bound forces repetition of \(K\) and a common terminal rounding formula on the selected word-admissible inputs. It does not force repetition of the exact residual word, its affine numerator, its unrounded additive intercept, or its canonical ordered reset-skeleton composition function.

Different ladder locations can have the same integer floor. The corresponding rational affine maps then have different intercepts even though they induce the same rounded state function on their respective admissible integer inputs. A common first-renewal state map also does not assert a common exact first positive word.

## 6. Strongest-prior reconciliation: skeleton maps and terminal K are different quotients

ELM29 M83 gives the canonical complete-reset map in the \(Z=X+1\) coordinate:

~~~math
F_{R,G}(Z)
=2\left\lceil\frac{3^RZ}{2^{R+G+1}}\right\rceil.
~~~

An ordered skeleton \(\mathcal S=((R_1,G_1),\ldots,(R_m,G_m))\) determines the canonical composition

~~~math
F_{\mathcal S}
=F_{R_m,G_m}\circ\cdots\circ F_{R_1,G_1}.
~~~

Its state-map identity is a different claim from repetition of a terminal \(K\) at distinct actual inputs.

For a fixed exact residual word of ladder location \(L\), let \(\mathcal D_L\) be its admissible odd-integer source domain, including the reset marks. On that domain,

~~~math
F_{\mathcal S_L}(X+1)-1
=c_RX+S_L
=\lceil c_RX\rceil+K_L.
~~~

The final equality uses integer endpoint realization. It need not hold for arbitrary inputs outside \(\mathcal D_L\).

For \(G=2\), these exact-word domains have different source valuations:

~~~math
\nu_2(X+1)=R-L
\qquad(0\le L\le R-2).
~~~

Indeed \(L=0\) has a zero run of length \(R-1\); \(L=1\) has a zero run of length \(R-2\); and \(L\ge2\) has first residual block length \(R-L\), hence zero-run length \(R-L-1\). Thus distinct ladder locations have disjoint valuation domains.

Consequently, two distinct words with the same terminal \(K\) can agree with one common rounding formula on disjoint admissible domains while their canonical skeleton composition functions remain distinct. Conversely, the single one-block skeleton absorbs the two words \(L=0,1\), without requiring one common terminal-\(K\) coordinate across all of its valid inputs.

At \(R=14,G=2\), ELM30's twelve skeletons consist of one one-block skeleton and eleven two-block splits. Its noncollision saturation has source valuations

~~~math
\{2,3,\ldots,12\}\cup\{\rho_*\},
\qquad \rho_*\in\{13,14\}.
~~~

The present bound adds that those twelve actual occurrences would have at most ten terminal \(K\)-values, since \(R-4=10\). Thus terminal-\(K\) collisions are compulsory even on such a skeleton saturation. **This is consistent with twelve distinct skeleton compositions and does not exclude the saturation.**

Accordingly, the earlier unqualified formulation that a no-repeated-state-map branch requires \(R\ge16\) is withdrawn. The valid statement is narrower: a twelve-pair fixed-\(G=2\) family with twelve distinct terminal \(K\)-labels requires \(R\ge16\). No attainment at \(R\ge16\) is asserted.

## 7. Final scope and disposition

ELM29 already absorbs BIRCH's \(R=12,G=2\) proposed saturation and its \(R=13\) analogue into the repeated-skeleton-map outcome. The new checked scalar bound supplies terminal-\(K\) repetition through \(R=15\), while ELM30's \(R=14\) skeleton/valuation saturation remains a live distinct object.

No actual pair meeting, shared intermediate state, common later renewal label, or independently selected packet intersection has been introduced. The twelve-pair family is the same conditional BIRCH/PINE fixed-rung family throughout.

The exact ELM ladder and ELM29's skeleton-map correction remain prior work. The nonduplicated deduction audited here is the symbolic first-six-location floor bound, with its exact terminal-coordinate scope and its compatibility with ELM30's surviving valuation saturation.

**Accepted:** the exact-word count and terminal-\(K\) bound are valid. No equality of distinct skeleton compositions, removal of ELM30's \(R=14\) face, new order obstruction, or cycle exclusion follows.
