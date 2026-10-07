# MAPLE02 / 16 — independent audit of the fractional capacity nonfiring control

- Review date: 2026-10-06, America/Los_Angeles.
- Reviewer: internal MAPLE02 helper, independent reviewer of the parent's explicit fractional control. No new researcher identity, reservation or claim.
- Owning lineage: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A.
- Object reviewed: an explicit feasible allocation for the closed PE prefix-capacity/OE-charge relaxation, retaining the licensed root-to-weight identity symbolically.
- Disposition: **accepted at the precise relaxation scope below**.
- Resources: analytic identities and source inspection only. No mathematical enumeration, numerical research run or remote mutation.

## 1. Source pins and comparison

All relative paths are under docs/research/integer-admissibility/coordination/rounds/fr02/.

| Source | Exact blob | Inspected commit | Use |
| --- | --- | --- | --- |
| fr02-direct.md | c58ea2b48bbd69749294a8dd021af32f78776170 | 37fcf27c043c3a8aa614ed31af6139deaaba7bfe | Licensed root, fixed row and canonical normalization |
| 2026-10-06-fr02-MAPLE02-15-work.md | e428f4955327ef3273a21e20c98b273daee03f0f | d40009004213f0fa4220f8ebe309c058a87bd9c6 | Directly read published PE.11--12 and the exact fractional relaxation |
| 2026-10-06-fr02-MAPLE02-15-files/independent-audit-15.md | e2af4d54e6b30e51636f4171defc2cca1704c6a7 | d40009004213f0fa4220f8ebe309c058a87bd9c6 | Published independent receipt for the capacity dual and actual paired theorem |
| 2026-10-06-fr02-MAPLE02-12-work.md | 743cd044e94b14abcd50c8ad0423ae8f82b722b1 | 51f19bd13b8ba8a9f53fff36addfc4770d23264c | Directly read ordered-excess identity, existing slack identity, and local positive-word height legality |
| 2026-10-06-fr02-MAPLE02-14-work.md | b60a7d31420ba89bec8c5b32b75be18ddcfff3eb | 51f19bd13b8ba8a9f53fff36addfc4770d23264c | Published inherited selected-length and corridor scope |
| 2026-10-06-fr02-ELM02-14-work.md | 32f10dcd19d3cd452528639f4d9a232a01839969 | 38ed6542d920da5cf3491934abb97353c07161bc | Directly inspected M32.11--12: scalar floor \(\Delta_{\rm ren}/W>1/4190000000\), hence \(\Delta_{\rm ren}>600/419\) |

The control concerns the closed fractional relaxation in MAPLE15 PE.12. It does not accommodate MAPLE15's four actual matched pairs, or assert that an actual cycle has the formal slack chosen below.

## 2. Keep the licensed root-to-weight normalization

Keep any licensed parameters \(x,\Lambda\) and their actual relation

~~~math
\Lambda=1+\delta,\qquad
W=\frac{3\delta x}{\Lambda},
\qquad
0<\delta<2^{-40},\qquad
2^{71}\le x<2^{75}.
~~~

The exact fixed-row value of \(\Lambda\) is not replaced by a freely chosen approximation. The useful upper bound is

~~~math
W<3\cdot2^{35}.
~~~

Define the formal selected mass and formal scalar slack by

~~~math
M=\frac W{600},
\qquad
\Delta_{\rm formal}=\frac W{10}.
~~~

This uses the same \(W\) symbolically for every licensed parameter choice; no new root value or independent numerical weight is selected.

## 3. An explicit surviving prefix face

In each of the 56 exact mechanical55 cells, use the formal aggregate

~~~math
h=8,\qquad r=47,\qquad \ell=33.
~~~

The capture index and cone cap are

~~~math
k=\left\lceil\frac{8+68-47}{2}\right\rceil=15<33,
\qquad
Q_r=\left\lfloor\frac{3\cdot47+29-2\cdot33}{5}\right\rfloor=20.
~~~

Use all length-15 nonnegative excess prefixes with total exactly 19, followed by zero excess at positions 16 through 33. Remove the prefixes whose excess is supported on positions 1 through 3 only.

Stars and bars gives

~~~math
N_{\rm slot}
=\binom{33}{14}-\binom{21}{2}
=818{,}809{,}200-210
=818{,}808{,}990
~~~

eligible formal slots per cell. Every such prefix has \(Q=19\ge3\) and an excess unit in positions \(4,\ldots,15\). The count is a symbolic binomial evaluation, not an enumeration of prefix instances.

The cone is satisfied:

~~~math
2\ell+5Q=66+95=161\le170=3r+29.
~~~

The complete first block has length 80, gap mass \(33+19=52\), and homogeneous scale

~~~math
c=\frac{3^{80}}{2^{132}}>2^{-6}.
~~~

For the last comparison, \(3^{12}>2^{19}\) and \(3^8>2^{12}\) give \(3^{80}>2^{126}\).

The local formal height words are legal. The fixed-row slope gives \(46<80z/u<47\), so the block mechanical count is \(C=46\) or \(47\), and its ending height is

~~~math
8+C-52=C-44\in\{2,3\}.
~~~

Heights increase along the initial zero-gap run. Along the complete positive run they decrease toward this nonnegative endpoint. This is the previously proved PINE positive-word height mechanism, as recorded in MAPLE12 section 4. It establishes local height legality, not integer realization or compatibility of all these formal words in one global height field.

## 4. Strict feasibility of the fractional capacities

Each slot has capacity \(a_h=2^{-8}\). Total capacity on this face is

~~~math
\frac{56}{256}N_{\rm slot}
=\frac7{32}\,818{,}808{,}990
=179{,}114{,}466.5625.
~~~

For every licensed \(W\),

~~~math
M=\frac W{600}
<\frac{2^{35}}{200}
=171{,}798{,}691.84,
~~~

strictly below that capacity. Assign uniform fractional mass

~~~math
x_{c,\gamma}
=\frac{M}{56N_{\rm slot}}
~~~

to these slots and zero to every other prefix. Then \(0<x_{c,\gamma}<2^{-8}\), and the total assigned mass is exactly \(M\).

This mass exceeds the selected-population lower bound because

~~~math
\frac1{600}>\frac{7781}{5{,}440{,}000},
\qquad
7781\cdot600=4{,}668{,}600<5{,}440{,}000.
~~~

A fractional mass may be smaller than any actual nonzero weight in its phase cell. Such masses are permitted in this closed fractional model and are an explicit omitted discrete-occupancy constraint.

## 5. Full ordered-excess cost is affordable

There is no excess after the capture index, so the prefix charge is the complete OE charge per unit source weight:

~~~math
q_\gamma=
\frac12(2/3)^{47}
\left[
2+\sum_{i=1}^{15}(4/3)^i
\left(2^{K_i}-2^{K_{i-1}}\right)
\right].
~~~

The increments are nonnegative and sum to \(2^{19}-1\). Therefore

~~~math
q_\gamma
\le
\frac12(2/3)^{47}
\left[2+(4/3)^{15}(2^{19}-1)\right]
<16.
~~~

The elementary comparisons \((2/3)^2<1/2\) and \((4/3)^2<2\) give \((2/3)^{47}<2^{-23}\) and \((4/3)^{15}<2^8\). These bounds suffice for the deliberately conservative coefficient 16.

Consequently this feasible allocation has cost

~~~math
\sum_{c,\gamma}q_\gamma x_{c,\gamma}
<16M=\frac{2W}{75}<\frac W{10}
=\Delta_{\rm formal}.
~~~

For every dual parameter \(\lambda\), the PE dual value is at most the cost of any feasible primal allocation. Thus

~~~math
\lambda M
-\sum_c a_h\sum_{\gamma}(\lambda-q_\gamma)_+
\le
\sum_{c,\gamma}q_\gamma x_{c,\gamma}
<\Delta_{\rm formal}.
~~~

Optimizing the dual cannot reject this explicit point of the declared scalar relaxation.

## 6. Stated scalar identities and floors

Define

~~~math
V_{\rm formal}
=\Delta_{\rm formal}
+\frac W6(1+1/x)-1.
~~~

This satisfies MAPLE12 OE.6's scalar renewal identity exactly. Moreover

~~~math
\frac{V_{\rm formal}}W
=\frac4{15}+\frac1{6x}-\frac1W.
~~~

The licensed \(x\ge2^{71}\) and \(W>6\cdot10^9\) imply \(0<V_{\rm formal}<W/2\). Also \(\Delta_{\rm formal}/W=1/10\) is above the ELM14 M32.11 floor \(1/4190000000\), and \(\Delta_{\rm formal}>600/419\).

These statements check only the displayed scalar relations and floors. The actual renewal slack has not been shown equal to \(W/10\), and no stronger undisplayed resource bound is claimed to be satisfied by this formal assignment.

## 7. Exact omissions and final disposition

The feasible control retains the prefix-capacity inequalities, selected-mass lower bound, cone, formal first-block scales, late-excess and high-excess conditions, local word-height legality, full OE prefix cost, root-to-\(W\) normalization, and the stated scalar renewal relation and floors.

It omits:

- actual phase-dependent weights and discrete nonzero occupancy;
- availability of actual integer states in the conditioned source intervals;
- exact word-numerator images, valuation itineraries, and a root-attached head;
- one common global height field for the collection of local words;
- actual incoming genealogy;
- the inversion graph, matched-pair incidences and repeated partner labels;
- agreement of states where paths share phases;
- genuine full-cycle realization and complete closure beyond the retained scalar normalization.

In particular, it supplies no simultaneous realization of the four paired configurations in MAPLE15. The actual paired positional theorem remains valid.

**Accepted conclusion:** the closed fractional prefix-capacity/OE-charge relaxation, together with the stated scalar data, is nonfiring on this explicit surviving face. Additional actual phase, integer-image, genealogy or pairing restrictions may still strengthen it. The control does not show that those restrictions accommodate.
