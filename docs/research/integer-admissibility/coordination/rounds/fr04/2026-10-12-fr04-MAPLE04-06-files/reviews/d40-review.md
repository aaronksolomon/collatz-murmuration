# Independent review of BIRCH04 D40 and the remaining GNP duration screen

Date: 2026-10-12. Reviewer: MAPLE04 read-only analytic support helper
`hard_carrier_audit`. This helper did not coauthor BIRCH04/25, OAK-J3,
or ASH GNP. No reserved identity is claimed; no shared repository file was
edited. This is analytic source inspection and proof review, with no
numerical research, certificate replay or Lean execution.

## Disposition and exact source

**ACCEPT BIRCH04 STP-D40-r1 at its stated nonfiring scope**, including
D40.1–6 and the correctly restricted same-type residual discussion
D40.7–8. The exact source is
`2026-10-12-fr04-BIRCH04-25-work.md`, repository blob
`5e61270e48d69e23276bf12a05b0e8b7f12b40a4`, verified at pinned main
`5ebbc7a1c0eab83ad81a00d1bfff5468af390faf`.

The whole-span OAK-J3 duration inequality is strictly automatic for every
positive-length canonical legal span with initial integer at least
`2^71` and final canonical height at most 40. This conclusion does not
require actual attainment of its formal word or a specified terminal
integer. Thus, after those height and initial-floor conditions are imposed,
this particular duration screen cannot shrink that outer relation.

For actual GNP pairs it covers the entire source-to-source path and whole
paths ending at either a selected source or an original selected packet's
next-reset image. It does not automatically cover the unobserved middle
ending at the later source's oldest incoming54 ancestor.

The additional analytic corollaries below are supplied by this review,
rather than attributed to BIRCH04/25:

1. The same uniform conclusion holds whenever the **height difference**
   `L_end-L_start` is at most 40, even if both heights exceed 40.
2. For any positive length `d`, the explicit endpoint condition
   `L_end <= L_start + Delta U - floor(d/71)` makes duration strictly
   automatic. A sharper geometric threshold is given below.
3. For every span with `1<=d<90000`, surplus `H>=14` already makes
   duration strictly automatic. Hence a potentially active duration
   screen on GNP6's uncovered middle can occur only at `H<=13`, or within
   fourteen integer height levels of that middle's formal upper endpoint.

These are pruning statements about one necessary gate. No original
occupied source is removed by them, no mass lower is added or intersected,
and no positive weight is forced into the remaining small-surplus slice.

## 1. Exact OAK prior and its independent status

I read the entire OAK04/05 J3 source at blob
`6e147d7e2ac2d800fd8cf967f7509c4353bda6d7`, and ELM04/03's Entry 3
independent review at blob `538a57d377a4da6372b48100007ca6477fafba15`.
The OAK source's original pending-review label is superseded, for this
mathematical scope, by that explicit unchanged acceptance.

With `lambda=log_2 3`, `B_0=log_2(X_start+1)` and total excess
`H=sum(e_i-1)`, OAK-J3 proves for one actual positive odd path of length d

\[
d+1\le B_0 S_H,\qquad
S_H=\sum_{j=0}^H\lambda^j.
\]

The proof includes empty exponent-one runs, consecutive positive-excess
edges, the empty final run, `d=0`, and `H=0`. A run of r exponent-one
steps requires `2^(r+1)` to divide its initial state plus one. Each
separating exponent at least two does not increase the positive integer.
The run-start logarithms consequently grow by at most successive factors
of lambda, giving the stated sum. I found no defect in this prior.

ELM's review also preserves two important scope points. First, for
`H=0` the fixed-endpoint J2 numerator equation already implies the exact
all-one valuation restriction, so a separate duration rejection must not
receive a second credit. Second, a selected source height at most nine
does not bound the oldest incoming54 ancestor's height by nine or by any
comparable constant. D40 is consistent with both points.

## 2. D40 proof, every positive length and strict endpoint arithmetic

For `0<=a<b<=u`, write `d=b-a`, `beta=z/u` and
`Delta U=U_b-U_a`. The canonical recurrence gives the one exact budget

\[
H=\Delta U+L_a-L_b\ge0.
\]

The floor inequality

\[
\Delta U
=\lfloor a\beta+d\beta\rfloor-\lfloor a\beta\rfloor
\ge\lfloor d\beta\rfloor
\]

holds at every displayed index, including `a=0` and `b=u`. With
`L_a>=0`, `L_b<=40`, and `beta>7/12`, it yields

\[
H+1\ge\lfloor d\beta\rfloor-39
>d\beta-40>7d/12-40.
\]

The strict lower `B_0>71` follows immediately from `X_a>=2^71`.
Since lambda is greater than one, `S_H>=H+1`.

For `1<=d<=70`,

\[
d+1\le71<B_0\le B_0S_H.
\]

For `d>=71`,

\[
B_0S_H>71(H+1)>71(7d/12-40)>d+1.
\]

The last comparison is exactly `485d>34092`. At the first allowed
integer it reads `34435>34092`; its left side then increases strictly.
There is no missing length at the split and no equality case at d=70
or d=71. The use of `S_H>=H+1` is valid at `H=0` as well.

Only the endpoint height difference and positivity of the formal
exponents enter this proof. The full formal canonical legality assumed
by the source is stronger than needed; it does not hide a realization
premise. In particular a failed integer endpoint equation is not repaired
by the automatic duration inequality.

### Cut and empty-span cases

- `a=0` is allowed. A numerical scalar at phase zero is not promoted to a
  genuine licensed root merely because the duration inequality passes.
- `b=u` is allowed by the statement. At an actual root endpoint `L_u=0`,
  the inequality is automatic; the exact root integer singleton remains
  a separate required boundary.
- A zero-length residual is outside D40's `d>=1` statement. OAK's
  `d=0` inequality is itself trivial under this initial floor, but an
  empty connector still requires equal endpoint integers and heights,
  hence zero total surplus. Duration supplies none of that matching.
- The authored theorem uses one nonwrapping span in `[0,u]`. Its floor
  argument extends to a genuinely supplied cyclic lift using
  `U_(j+u)=U_j+z` and periodic heights. Such a lift must actually be fixed;
  D40 does not authorize substituting independently rooted seam data.

## 3. Original selected source and image applications

Every original selected source has height at most nine. Therefore every
canonical legal whole span ending at such a source passes duration
strictly whenever its initial integer satisfies the genuine floor.
This includes a true-head-to-source span, a previous-selected-source
span, and a whole span from an earlier actual reset image to the source.

For an original complete packet with source height h, one-run length r,
positive-run length ell, and excess Q, its image height obeys

\[
L_{s+r+\ell}
=h+(U_{s+r+\ell}-U_s)-(\ell+Q)
\le9+\lceil3(r+\ell)/5\rceil-\ell\le37.
\]

The last expression is maximized by `r=47, ell=1`, where it equals
`9+29-1=37`; increasing ell cannot increase
`ceil(3(47+ell)/5)-ell`. This is precisely the existing OAK-J3.6
bound, not a new image restriction. It also covers an actual image at
the root endpoint, whose height is zero.

Consequently any whole canonical legal span ending at an original
packet's image satisfies D40. No capture, small-Q condition, incoming
history type, or selected-length subdivision is needed for this
nonfiring application. All original lengths 1..44 remain in scope.

STP's shared packet type explicitly includes h:
`tau=(h,r,ell,Q,C)`. I inspected this definition in BIRCH04/23 and its
retention in /24. D40's use of `L_a=L_b` for those same-type pairs is
therefore legitimate. This review does not re-audit their finite type
tables, captured mass alternatives, or pair-count calculations.

## 4. Exact GNP endpoint map and the unobserved middle

I read ASH04/15 at blob `ff42339447d2b81c2d2cf459a1b16985c31485eb`
from the pinned main. For a GNP pair `a<b`, let

\[
v=a+R_a\le b,\qquad t=b-54.
\]

The earlier actual complete outgoing packet occupies `[a,v)` and the
later actual incoming54 occupies `[t,b)`. The following applications
must be kept distinct:

| Span or endpoint | D40 consequence |
|---|---|
| Whole true head to selected source b | Automatic: final height at most 9 |
| Whole selected source a to selected source b | Automatic: final height at most 9 |
| Whole earlier reset image v to selected source b, if positive length | Automatic: final height at most 9 |
| Whole span ending at an original packet image | Automatic: final height at most 37 |
| Head to oldest incoming54 ancestor t | No constant final-height premise follows |
| Unobserved middle v to t, when t>v | No constant final-height premise follows; use its own exact surplus |
| Middle after the true first positive exit v+p to t | Same issue: final height is still L_t; subtract that actual prefix once |

If `t<=v`, the retained outgoing and incoming words cover the entire
pair interval. Their overlapping letters and integer states must agree.
When `t<a`, the additional overlap with the earlier source's incoming
history must agree too. D40's automatic whole-span inequality does not
replace these literal compatibility tests or supply an unobserved middle.

If `t>v`, the residual has length `d_*=t-v>=1`, fixed endpoint integers
`Y=X_v` and `V=X_t`, and exact surplus

\[
H_*=U_t-U_v+L_v-L_t.
\]

Writing the same budget over the whole selected-source separation gives

\[
H_*=U_b-U_a+h_a-h_b-(\ell+Q_a)-C_b^-,
\qquad C_b^-=\sum_{j=t}^{b-1}(e_j-1).
\]

**The term `h_a-h_b` is necessary for general GNP pairs.** It vanishes
in D40.7 because that equation is explicitly for STP-Q3 identical types.
GNP6's common source predicates do not impose equality of the two source
heights. D40.7 cannot be copied into a general GNP test without restoring
this term.

At the literal oldest ancestor,

\[
L_t=h_b+C_b^--(U_b-U_t).
\]

Thus a large actual incoming surplus can produce a high final height for
the residual. The incoming-cost cap by itself does not give `L_t<=40`.
The joint legal middle also imposes `L_t<=L_v+U_t-U_v`, so the relevant
height is always controlled by its *same* gap budget; it cannot be chosen
independently of that budget.

The first edge from the earlier actual reset image is an actual exponent
one, as D40.8 records by `p_1=1`. If `d_*=1`, this forces `H_*=0` and
the sole endpoint equation `2V-3Y=1`. If `d_*=0`, exact state/height
matching replaces the positive-length word condition. If the intervals
overlap, independently subtracting two copies of their costs is invalid.
I found no error in D40's authored distinction between these cases.

## 5. General endpoint-height thresholds derived in this review

These corollaries retain the same formal span and initial integer. They
do not assert that a rejected or retained outer candidate is occupied.

### 5.1 A uniform relative-height version, and sharpness of 40

The proof in Section 2 uses only

\[
H\ge\lfloor d\beta\rfloor-(L_b-L_a).
\]

It therefore proves strict automatic duration whenever
`L_b-L_a<=40`, including spans whose absolute endpoint heights are high.

The constant cannot be raised uniformly to 41 under only these outer
hypotheses. Take `a=0`, `b=71`, the formal all-one exponent word, and
`L_j=U_j` on that span. This is canonical legal, with `H=0` and
`L_71=41`: the exact row bounds give
`41<71 beta<42`. Choose the permitted initial odd integer
`X_0=2^71+3`. Then

\[
B_0=\log_2(2^{71}+4)<72=d+1,
\]

so J3 fails. This is a formal outer example, not an actual trajectory.
It proves only that replacing 40 by 41 in a uniform theorem using these
same hypotheses would be false.

### 5.2 A simple length-sensitive sufficient threshold

For any positive integer d, if

\[
H\ge\left\lfloor\frac d{71}\right\rfloor,
\]

then

\[
B_0 S_H>71(H+1)
\ge71\left(\left\lfloor\frac d{71}\right\rfloor+1\right)
\ge d+1.
\]

Equivalently, the explicit endpoint condition

\[
\boxed{\quad
L_b\le L_a+(U_b-U_a)-\left\lfloor\frac d{71}\right\rfloor
\quad}
\]

certifies automatic strict duration. This works for the incoming ancestor
endpoint too when its *actual* recorded height satisfies the condition.
Failure of this sufficient condition does not imply duration failure.

### 5.3 The sharper geometric threshold

Define, using the exact constant `lambda=log_2 3`,

\[
K_{71}(d)
=\min\left\{h\in\mathbb Z_{\ge0}:
71\sum_{j=0}^h\lambda^j\ge d+1\right\}
=\max\left(0,
\left\lceil
\log_\lambda\left(1+\frac{(\lambda-1)(d+1)}{71}\right)
\right\rceil-1\right).
\]

The weak comparison in this definition gives a **strict** duration
conclusion because the actual `B_0` is strictly greater than 71.
Thus

\[
\boxed{\quad L_b\le L_a+(U_b-U_a)-K_{71}(d)\quad}
\]

is a sharper explicit sufficient endpoint-height threshold.
It satisfies `K_71(d)<=floor(d/71)`. No logarithm evaluation or numerical
research is required for the definition or proof. If the exact initial
integer is retained, the original duration inequality itself can of
course be checked with its actual `B_0`; using only 71 deliberately
produces a uniform sufficient screen.

### 5.4 A concrete consequence for GNP6's less-than-90,000-edge spans

The elementary power inequality `3^12=531441>524288=2^19` gives
`lambda>19/12`, so `lambda^2>5/2` and `lambda>3/2`. Grouping the
even and odd terms gives

\[
\begin{aligned}
S_{14}
&=\lambda^{14}+(1+\lambda)\sum_{j=0}^{6}\lambda^{2j}\\
&>\left(\frac52\right)^7
+\frac52\sum_{j=0}^{6}\left(\frac52\right)^j\\
&=\frac{8(5/2)^7-5}{3}
=\frac{26015}{16}.
\end{aligned}
\]

Consequently, for `H>=14` and `1<=d<90000`,

\[
B_0S_H>71\frac{26015}{16}
=\frac{1847065}{16}>90000\ge d+1.
\]

This applies to every GNP6 uncovered middle, since its length is smaller
than the original selected-source separation, itself below 90000.
It also applies after a genuinely retained first positive exit, provided
a positive-length residual remains and its initial state has the genuine
minimum. Each version uses its own remaining surplus.

Therefore any *possibly useful* duration rejection on GNP6's unobserved
middle must lie in

\[
0\le H_*\le13,
\quad\text{equivalently}\quad
L_v+(U_t-U_v)-13\le L_t\le L_v+(U_t-U_v).
\]

This confines that possible screen to fourteen integer height levels at
the formal upper endpoint. Many candidates inside this band can still
pass duration. The band is not a proved occupied carrier and its weight
has not been bounded. The `H_*=0` duration case is already absorbed when
the exact zero-surplus J2 numerator equation is retained, leaving only
positive small-surplus cases for possible additional duration credit.

## 6. Integration decision and source ledger

D40 can be used immediately to remove redundant **whole-span duration
checks** from a canonical legal, minimum-state outer relation ending at
selected sources or original reset images. It does not remove the exact
integer endpoint equation, true prefix/suffix compatibility, original
selection, licensed head, or cyclic boundary. The residual's own height
and surplus determine whether a duration screen still has content.

The derived thresholds give a direct next discriminator without another
mass table: first test whether the same fixed residual data already force
automatic duration; if they do, retain the attained-numerator and literal
integer-connection tests. If they do not, a genuinely failed duration
bound could remove a candidate edge, but an original occupied-weight
consequence still requires target coverage and the appropriate uniform
matching upper. No such upper is supplied by this receipt.

| Inspected source | Repository blob | Use in this review |
|---|---|---|
| BIRCH04/25 D40 | `5e61270e48d69e23276bf12a05b0e8b7f12b40a4` | Full new proof and its stated applications |
| OAK04/05 J3 | `6e147d7e2ac2d800fd8cf967f7509c4353bda6d7` | Exact universal duration lemma and original packet-image bound |
| ELM04/03, Entry 3 | `538a57d377a4da6372b48100007ca6477fafba15` | Unchanged independent J3 acceptance, zero-surplus absorption and ancestor-height caveat |
| BIRCH04/23 STP | `76c01f5e47f133061a5aebbbbf8fd6d6dc3a6b93` | Exact synchronized type includes source height |
| BIRCH04/24 STP-Q3 | `cfd50292f8ed90d698e7a7fade8c4da361730c41` | Same-type retention in D40's application; finite tables not re-audited |
| ASH04/15 GNP | `ff42339447d2b81c2d2cf459a1b16985c31485eb` | Actual pair endpoints, covered/uncovered split, GNP6 distance and retained source predicates |
| Adopted FR03 results | `d8d37cefd34418db592c8c6b9101618cac0e3e46` | Continuing previously read canonical row, clocks, heights and attained-word interface |

Repository hashes were taken from the authoritative connector responses.
This receipt's source acceptance is scoped to the listed mathematics,
not canonical adoption or an audit of unrelated source populations.
