# MAPLE02 / 15 — independent audit of late-prefix capacity and ordered slack

- Review date: 2026-10-06, America/Los_Angeles.
- Receipt prepared: 2026-10-07 05:18 UTC / 2026-10-06 22:18 PDT.
- Reviewer: internal MAPLE02 helper, independent noncoauthor of the MAPLE15 late-prefix selection, paired transfer, and optional fractional-capacity candidate. Earlier assistance on inherited PC/CI primitives is not presented as an independent re-audit of those primitives.
- Owning lineage: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A. No new researcher identity or claim.
- Disposition: **accepted with the exact same-population, source-specific prefix, and single-resource scope below**.
- Resources: analytic proof and source inspection only; no mathematical enumeration, research computation, or remote mutation.

## 1. Source pins and inherited scope

All relative source paths are under docs/research/integer-admissibility/coordination/rounds/fr02/.

| Source | Exact blob | Input |
| --- | --- | --- |
| fr02-direct.md | c58ea2b48bbd69749294a8dd021af32f78776170 | Complete FR02 target, canonical height equations, all sixteen heads and all licensed root intervals |
| 2026-10-06-fr02-MAPLE02-11-work.md | 3221aadc05c17afb33c8d1525c7a60adcbe3989d | Inherited unfinished-prefix capture and actual-state capacity |
| 2026-10-06-fr02-MAPLE02-12-work.md | 743cd044e94b14abcd50c8ad0423ae8f82b722b1 | Directly read OE.2, OE.4, OE.6: ordered excess and the existing renewal-slack resource |
| 2026-10-06-fr02-MAPLE02-13-work.md | 04bf9251dfa5f5343d5703bdf3febde2796d7b60 | Same-population low-excess capacity and 339360 earlier-label inventory |
| 2026-10-06-fr02-MAPLE02-14-work.md | b60a7d31420ba89bec8c5b32b75be18ddcfff3eb | Directly read selected length at most 67 and arbitrary-depth CI-r2 |
| 2026-10-06-fr02-MAPLE02-14-files/independent-audit-14.md | 17cbbfda95d74d011bb13e277e5c5f0402a963c3 | Directly read independent receipt for the inherited selected-population and corridor inputs |
| 2026-10-06-fr02-ASPEN02-12-work.md | f061f2dad585bed9a1c15f21e59cbe29f6845738 | Same actual population, exact mechanical55 cells, monotone capacity and matching conversion |

MAPLE14 and its receipt were fetched at their verified publication commit 51f19bd13b8ba8a9f53fff36addfc4770d23264c. MAPLE12 was also fetched at that commit. The earlier primitive pins are identified in the directly read published source tables and retain their prior review scope.

The candidate acts on the actual selected population \(\mathcal A_{\ell_*}\), conditionally on \(33\le\ell_*\le67\). It is not a statement that every positive run or every reset in the cycle has these bounds. No independently selected population is intersected with this one.

## 2. Eligibility of every captured prefix

Retain the inherited inequalities

~~~math
W(\mathcal A_{\ell_*})>8{,}581{,}985,\qquad
0\le h\le9,\quad 1\le r\le47,\qquad
2\ell_*+5Q\le3r+29.
~~~

For \(\ell_*\ge33\), the cone gives \(r\ge13\). Put

~~~math
H=h+68-r,\qquad
k=\left\lceil\frac H2\right\rceil,\qquad
Q_r=\left\lfloor\frac{3r+29-2\ell_*}{5}\right\rfloor.
~~~

Then \(21\le H\le64\), so \(11\le k\le32<\ell_*\). Thus the positive prefix of length \(k\) remains unfinished at every relevant actual start. PC-r1 applies in each fixed \((h,r,\chi_{55})\) cell: a captured positive prefix supports at most one actual start, whose canonical weight is strictly below \(2^{-h}\). An exact mechanical55 cell refines the incoming54 cell used by PC, so no additional cell hypothesis or outgoing-bit split is needed.

Values of \(r\) with \(Q_r<0\) admit no actual member and are omitted. For all remaining values, \(0\le Q_r\le20\).

## 3. Capacity of prefixes with no late excess

Write the positive exponents as \(e_i=2+d_i\), \(d_i\ge0\). If

~~~math
d_4=d_5=\cdots=d_k=0,
~~~

the captured prefix is determined by the first three nonnegative excess values, whose sum is at most \(Q_r\). Its number of possible prefixes is

~~~math
\binom{Q_r+3}{3}.
~~~

This count is a symbolic stars-and-bars identity. It neither enumerates actual words nor assumes that all counted prefixes are realized.

For fixed \(\ell_*\), the inequality \(Q_r=q\) places \(r\) in a half-open interval of length \(5/3\), so any nonnegative value \(q\) has at most two integer preimages \(r\). Summing all 56 cells, all ten heights, and every permitted renewal length therefore gives

~~~math
\begin{aligned}
W(\text{no excess in }4,\ldots,k)
&<56\left(\sum_{h=0}^{9}2^{-h}\right)
 2\sum_{q=0}^{20}\binom{q+3}{3}\\
&<224\binom{24}{4}\\
&=2{,}380{,}224.
\end{aligned}
~~~

Here \(k\) remains the value belonging to that member's own \((h,r)\). The argument does not replace it with one common prefix length across the whole population.

Hence the actual late-excess population has weight greater than \(6{,}201{,}761\). Removing the inherited same-population \(Q\le2\) family, whose weight is less than \(2{,}199{,}120\), leaves

~~~math
W(\mathcal A_{\mathrm{late},\,Q\ge3})>4{,}002{,}641.
~~~

This is a valid union bound on one actual population. The two removed families may overlap; no disjointness or independently selected witness is assumed.

## 4. Paired transfer and nine-renewal interior

The inherited total monotone weight capacity in the exact \((h,\chi_{55})\) cells is

~~~math
C_{\rm mono}=\frac{29{,}582{,}091}{16}
=1{,}848{,}880.6875.
~~~

After subtraction, the total excess is greater than \(2{,}153{,}760.3125\). The integral minimum vertex-cover total is therefore at least \(2{,}153{,}761\). A maximal matching has a vertex cover consisting of its endpoints, so its size is at least

~~~math
\left\lceil\frac{2{,}153{,}761}{2}\right\rceil
=1{,}076{,}881.
~~~

Both endpoints of every pair retain \(Q\ge3\) and a positive excess at some position in \(4,\ldots,k\). Every pair is far because \(\ell_*\ge33>24\), whereas the unique short inversion requires \(\ell_*\le24\).

CI-r2 with \(m=9\) discards at most

~~~math
1024(6\cdot9+2)=57{,}344
~~~

bad low phases. Endpoint-disjointness means that deleting every pair incident to a bad phase loses at most that many pairs in total. At least

~~~math
1{,}076{,}881-57{,}344
=1{,}019{,}537
>3\cdot339{,}360
=1{,}018{,}080
~~~

pairs remain. Pigeonholing their earlier-start labels gives **four pairs** with one common earlier aggregate

~~~math
(h,\chi_{55},r,\ell_*,Q,C).
~~~

All eight endpoints retain the high-excess and late-excess predicates. At each of those actual starts the first nine actual renewal endpoints are nonroot and accept every coarse real defect vector in the CI-r2 sense.

Only the earlier aggregate is common across the four pairs. Later partners have their own actual labels and their own \(k\). Future interiors are not assumed disjoint, and no independent arbitrary-defect assignment at a shared phase is asserted.

## 5. The ordered-excess charge

Let \(\alpha=(3/4)^{\ell_*}2^{-Q}\) be the positive-run homogeneous scale and \(D\) its full renewal defect. OE.2 gives

~~~math
\frac{2-D}{\alpha}
=2+\sum_{i=1}^{\ell_*}(4/3)^i
\left(2^{K_i}-2^{K_{i-1}}\right),
\qquad K_i=\sum_{j=1}^{i}d_j.
~~~

Among fixed-total words with at least one excess unit at an index at least four, the minimum places one unit at index four and the other \(Q-1\) units at index one. Moving excess earlier decreases this moment. Such a move may enlarge the feasible height family; using the enlarged family for a lower bound is valid.

The resulting bound is

~~~math
\frac{2-D}{\alpha}
\ge
\frac23+
2^{Q-1}\left[\frac43+(4/3)^4\right]
\ge\frac{1510}{81}
\qquad(Q\ge3).
~~~

An independent algebraic check uses \(t_i=(4/3)^i2^{K_i}\):

~~~math
\frac{2-D}{\alpha}
=\frac23+t_{\ell_*}
-\frac13\sum_{i=1}^{\ell_*-1}t_i.
~~~

For the extremizing allocation, \(t_i=2^{Q-1}(4/3)^i\) through index three and twice that thereafter, giving the displayed coefficient. The bound needs only the existence of one excess at an index at least four; the captured-prefix selection provides the stronger statement that such an index is at most \(k\).

For an actual complete renewal with source \(t\) and chronological endpoint \(s\),

~~~math
(2-D)\widehat w_s
=
(2/3)^r\frac{2-D}{\alpha}\,w_t.
~~~

The chronological convention includes \(\widehat w_u=1\) at the root seam. Summing selected distinct blocks charges the already existing identity

~~~math
\sum_{\rm blocks}(2-D)\widehat w_s
=2\Delta_{\rm ren}.
~~~

Thus the coefficient is \(1510/81\) against \(2\Delta_{\rm ren}\), or \(755/81\) against \(\Delta_{\rm ren}\), after multiplication by \((2/3)^r w_t\). No second slack resource is created, and overlapping packet charges cannot be added independently.

## 6. Optional fractional prefix-capacity dual

This extension is also **accepted**.

In each fixed cell \(c=(h,r,\chi_{55})\), let \(\Gamma_c\) consist of all nonnegative excess prefixes \(\gamma=(d_1,\ldots,d_k)\) with \(\sum_i d_i\le Q_r\). Put

~~~math
a_h=2^{-h},
\qquad
q_\gamma=
\frac12(2/3)^r
\left[
2+\sum_{i=1}^{k}(4/3)^i
\left(2^{K_i}-2^{K_{i-1}}\right)
\right].
~~~

The omitted OE terms are nonnegative. The full actual block therefore charges at least \(q_\gamma w_t\) to \(\Delta_{\rm ren}\).

Let \(x_{c,\gamma}\) be the actual canonical source weight in that cell and prefix. Prefix capture gives \(0\le x_{c,\gamma}<a_h\), while

~~~math
\sum_{c,\gamma}x_{c,\gamma}=W(\mathcal A_{\ell_*}),
\qquad
\Delta_{\rm ren}\ge
\sum_{c,\gamma}q_\gamma x_{c,\gamma}.
~~~

For every real \(\lambda\ge0\),

~~~math
q_\gamma x_{c,\gamma}
\ge
\lambda x_{c,\gamma}
-a_h(\lambda-q_\gamma)_+.
~~~

Summing proves the proposed dual:

~~~math
\boxed{
\Delta_{\rm ren}\ge
\lambda W(\mathcal A_{\ell_*})
-\sum_{c}a_h
\sum_{\gamma\in\Gamma_c}(\lambda-q_\gamma)_+
\qquad(\lambda\ge0).
}
~~~

The supremum over \(\lambda\) is the exact optimum of the closed fractional relaxation \(0\le x_{c,\gamma}\le a_h\) with fixed total mass: fill the least expensive prefix capacities first, with at most one cost level fractionally occupied. If prescribed mass exceeds total capacity, that relaxation is infeasible and the dual grows without bound.

Sharpness belongs only to this fractional relaxation. Actual weights are phase-dependent, actual prefixes may be absent, and genuine integer-cycle attainment is not claimed. The expression is an analytic finite sum, not authorization to enumerate prefixes or evaluate a research computation. It refines the same \(\Delta_{\rm ren}\) resource used above.

## 7. Final disposition

The late-prefix capacity, same-family high-excess intersection, four-pair far matching, nine-renewal CI transfer, ordered-excess coefficient, and optional fractional-capacity dual are accepted at the stated scope.

The branch \(1\le\ell_*\le32\) remains outside this conditional selection. All sixteen heads, the lower licensed root octave, the full positive exponent alphabet, genuine successor equality and full closure remain in the target. No minimum-root assumption, global cycle exclusion, independent packet intersection, or new slack budget has been introduced.

This receipt audits the candidate equations communicated by the parent and their published dependencies. A final assembled MAPLE15 work-file cross-check can be added when that file is available.
