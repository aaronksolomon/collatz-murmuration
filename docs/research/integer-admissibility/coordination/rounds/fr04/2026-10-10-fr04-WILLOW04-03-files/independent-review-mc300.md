# Independent semantic review — MC300/r1 and interrupted calendars

- Reviewed object: Sections 3–4 of
  [WILLOW04/03](../2026-10-10-fr04-WILLOW04-03-work.md).
- Reviewer: `/root/independent_audit`, a noncoauthor of this mathematics.
  The material analytical support was `/root/constructive_escape`.
- Method: proof, prerecord, implementation and recorded arithmetic
  inspection. The reviewer made no edits and performed no numerical
  research execution.
- Initial full-file SHA-256 reviewed:
  `d20fd48b735e8cbd1c296467158bfd369148b7350b3f5d9c9d293879539ba9b9`.
- Reconciled full-file SHA-256 observed by the reviewer:
  `ef65640ad698814375f5c855c9dd8143d11737a5d119628e0359b0141ef71ff3`.
- Stable exact Sections 3–4 SHA-256:
  `e4d48ac100a6d361a31fcd3e73753085597ed1a787beb69de8cc834121764610`.
- Receipt recorded by WILLOW04/root from the returned independent
  review and its subsequent read-only scope reconciliation.

The stable scope is the original UTF-8 byte span from the heading
`## 3. MC300/r1` inclusive to the `## 5. ` heading exclusive. It includes
the two final newline bytes after Section 4. At reconciliation the span
was offsets [16402,28237), exactly 11835 bytes. Later append-only handoff
sections and corrections outside that span do not change this review.
The explicit N>=1 was verified as a clarification of the already
reviewed nonempty-calendar domain, without a material mathematical change.

Sections 5 and later receive no acceptance from this receipt. SP/r1 has
its own unchanged independent review.

## Disposition

**Accept MC300's certificate-based mass cap as a scoped analytic result.
Accept the interrupted-calendar argument and its stated dependence on
the exact-count refinement. No substantive correction is requested.**

The exact strip counts have inspected author-side computational support
and a correct independently reviewed recurrence. The reviewer did not
replay that calculation. The separate short-certificate argument makes
the below-F decision without the exact floor-sum counts.

| Component | Disposition |
|---|---|
| Full-word cylinder and common integer interval | Accept |
| Two-ratio clock-increment argument | Accept |
| Translated-grid certificate bound, wrap and restarted blocks | Accept |
| Certificate-based upper 519766037/64<F | Accept within the declared class |
| Strict strip indicator and Euclidean identity MC.10 | Accept |
| Recorded exact counts and sharper constants | Inspected computational support accepted; no independent execution |
| Interrupted-calendar clock charging | Accept |
| Inclusion of the genuine original ARR population | Not established and correctly disclaimed |

## 1. Source cylinder, root interval and distinctness

The actual (1,2) word gives X_next+5=(9/8)(X+5). After eleven such
blocks the terminal reset condition forces 2^35 to divide X_s+5.
Thus X_s=2^35 k_s-5 is the correct necessary full-word cylinder,
including the terminal reset marker. No reset map on arbitrary
unverified inputs is used.

The fine tube gives 128x<X_s<256x. In the stipulated first root
octave, this yields the safe outward integer interval

~~~math
2^{43}+1\le k_s\le2^{45},\qquad |I|=3\cdot2^{43}.
~~~

The upper endpoint can contain candidates not realized at a particular
root; that is harmless for an upper bound.

At one fixed root and height seven, the source phase-corridor intervals
lie in disjoint radius-1/4 neighborhoods of the distinct integer residues
q_s. Equal source integers would force equal phases, so the antecedent
k values are globally distinct. The proof correctly uses this inherited
separation without charging another independent resource. Omitting the
unit restriction modulo three enlarges the counted class.

## 2. Two ratios and one global clock

Equal-height sources separated by 300 phases have amplitude ratio
r_a=3^300/2^a with a in {475,476}. The shift in

~~~math
v_a(k)=r_a k+\frac5M(1-r_a)
~~~

has the correct sign, and direct subtraction gives

~~~math
P_t-P_s=\frac{M(l-v_a(k))}{A_t}.
~~~

The numerator of v_a(k) in the stated power-of-two denominator is odd,
including when c_475<0. Thus v_a(k) is nonintegral and l>v_a(k)
implies l>=ceil(v_a(k)). Since A_t<256,

~~~math
P_t-P_s>2^{27}\gamma_a(k).
~~~

Outside a small strip gamma_a(k)<2^-22 the increment is strictly
greater than 32. T_475+T_476 is an outward bound: it may double-count
overlap and count a strip for the ratio not used at that actual phase.
The clock span is less than delta*x<2^32, so at most 2^27-1 increments
can exceed 32. Distinct antecedents therefore give

~~~math
N\le2^{27}+T.
~~~

No budget is restarted at another source or incoming-history choice.
The endpoint formulation concerns a nonempty calendar; an empty
calendar has zero mass and satisfies the positive upper bound trivially.

## 3. The short rational certificate suffices

The reviewer challenged and accepted both sensitive points in the
translated-grid argument.

First, the approximation restarts on every q-block. For k=K+j,
the exact translation is r_a K+5(1-r_a)/M. Only
j(r_a-p/q) is approximated, remaining below 1/q; the proof does not
accumulate an error proportional to the much larger absolute index K.

Second, the counting takes place on a circle. Enlarging the arc by
1/q at each end handles crossing zero. A translated q-point grid has
at most floor(q/2^22)+3 points in this enlarged arc. Completing the
last partial block to a full grid is an outward bound.

The product estimate with 2^27<=q<=2^40 gives the safe stated
T_a<=7143427. The displayed strict inequality could slightly improve
integer rounding, but the stated outward value is correct.

The two recorded certificates are:

| a | p | q |
|---:|---:|---:|
| 475 | 377151996 | 268774421 |
| 476 | 134907173 | 192281084 |

Their exact inequality

~~~math
|3^{300}q-2^a p|\,q<2^a
~~~

is precisely the needed approximation error less than 1/q^2.
The denominator bounds and reducedness are appropriate, and the
inspected evidence records the exact residual comparisons. Consequently

~~~math
N\le148504582,\qquad
W_{\rm designated}<\frac{7N}{128}
\le\frac{519766037}{64}<F.
~~~

The rational margin 501177371/1088 is correct. This route needs the
two explicit approximation certificates, not an equidistribution
assumption or the exact floor-sum values.

## 4. Eleven-source mass transfer

Within each actual (1,2)^11 chain the exact designated source mass is

~~~math
W_{\rm eleven}=\kappa w_s,\qquad
\kappa=9\bigl(1-(8/9)^{11}\bigr)<7,
\qquad w_s<1/128.
~~~

The windows are disjoint, so their designated source weights are counted
once each. Using only first sources for the cardinality bound does not
omit the other ten weights; their exact geometric sum supplies the
mass transfer.

## 5. Strict strip count and the Euclidean recurrence

For R=[bk+c_a] modulo d_a, the condition gamma_a(k)<2^-22 is
R>d_a-h_a. The offset h_a-1 implements that strict endpoint exactly:

~~~math
\left\lfloor\frac{bk+c_a+h_a-1}{d_a}\right\rfloor
-\left\lfloor\frac{bk+c_a}{d_a}\right\rfloor.
~~~

Mathematical floor handles signed offsets correctly.

After quotient extraction, normalize 0<=b,B<d and set y=bm+B.
Reflecting the original index converts the sum to positive lattice
pairs with b i'+d j<=y. Since B<d, the reflected upper bound i'<=m
is automatic. Summing over j and reversing its order yields exactly

~~~math
\operatorname{FS}(m,d,b,B)
=\operatorname{FS}(\lfloor y/d\rfloor,b,d,[y]_d).
~~~

When y>=d, b>0 and the denominator strictly decreases after
normalization. Empty sums and the zero coefficient terminate without
division by zero. The implementation matches this recurrence and uses
exact Python integers; the direct examples cover signed offsets, empty
sums, normalization and strict strip endpoints.

The recorded differences are internally consistent:

~~~math
T_{475}=6291457,\quad T_{476}=6291453,\quad T=12582910,
~~~

and imply

~~~math
N\le146800638,\qquad
W_{\rm designated}<513802233/64<F.
~~~

The margin 602562039/1088 is correct. This is a computational refinement
separate from the certificate-based decision. The reviewer did not
manually replay every large quotient trace or independently execute it.

## 6. Interrupted calendars

There are N-J internal 300-step adjacencies. Their antecedents remain
globally distinct, so the two strips account for at most T across all
runs, not T per run. The internal clock intervals are disjoint and
their sum is below the full span; omitted increments across skipped
positions are positive and are not charged. Hence

~~~math
N-J\le T+(2^{27}-1),\qquad
N\le J-1+146800638.
~~~

Mass above F requires

~~~math
N>\frac{128F}{7}=\frac{18674400000}{119},
\qquad N\ge156927732.
~~~

The recorded exact-count refinement therefore forces J>=10127095.
The short-certificate route independently gives J>=8423151 without
the exact strip counts. Both threshold calculations are correct.

Neither argument supplies an upper bound on interruptions. Irregular
calendars remain an unexcluded mode, and no existence claim is made
for them.

## 7. Evidence and final scope

Inspected artifact hashes:

| Artifact | SHA-256 |
|---|---|
| clock-strip-audit.py | `0952d5e210a5073dad93d1a36dce92286eea4d8501604374b61373b155f6dcf0` |
| clock-strip-certificate.json | `da88217185d969f1d18345192968496cd20fadc60e7b26e09eb0146cc7a7673f` |
| clock-strip-audit.json | `32ba241c32f2b0795c423d360a61b85f9fe150bcd065e5ce569c582b13fca100` |
| clock-strip-audit.stdout.jsonl | `afc14c31010f5f3ff384ab5a3bde911274fb516c1cc94e53ad512f09fe1dfab8` |

The run records twelve direct floor-sum examples, eight strict-strip
examples, 375 direct summands and 159 large Euclidean iterations.
This is inspected author-produced evidence. Independent execution and
canonical adoption remain separate.

The accepted theorem fixes one numerical first-octave root, height-seven
anchors, the complete (1,2)^11 cylinder, nonwrapping phases and either
consecutive stride-300 starts or the explicitly charged interrupted
subset. Within this class it strengthens SP's failure of one filler to
a necessary common-clock mass cap independent of source-lift,
incoming-history and filler choices. It does not establish inclusion
of original ARR, upper root octaves, other heights, other words or
arbitrary calendars.

**No unresolved semantic gap remains in the reviewed Sections 3–4 at
this declared scope.**
