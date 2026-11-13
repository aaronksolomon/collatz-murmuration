# Structural review — episode caps and the surviving scalar extremum

Date: 2026-11-13, America/Los_Angeles.
Author: analytical helper `circle_challenge`, at JASPER3's request.
Publication disposition added by JASPER3: the parent has checked §§1–5;
the independent `prior_audit` review accepts §7 and the stronger downstream
forms $L_5\le1262$, $h\ge890$, $c\le915203$, plus the exact $h=890$
episode alternatives. See [feedback_review.md](feedback_review.md) and
parent work §10. The original contribution-stage statuses below are retained
as history, not a statement that the completed reviews remain pending.

Status: **local analytical contribution; parent review pending**. No remote
publication, new search, numerical sweep, or continuation replay was performed
for this note. The conditional premise $L_{12}=0$ is supplied by JASPER3's
registered continuation certificate and remains subject to its separate
independent review. This note does not prospectively accept that certificate.

The principal outcome is exact: the proposed 12-state episode cap does not
improve $h\ge889$ through the existing scalar window-capacity inequalities.
An explicit **relaxed episode-histogram control**, with maximum episode length
seven, already attains $h=889$ and satisfies every such inequality. This is not
a native trajectory or a putative cycle. Conversely, equality $h=889$ forces
a useful same-path interface: all high states are isolated and every low
episode has at least five states.

## 1. Adopted sources and notation

The sources read directly are
[SRBC-R1/R2](../../../../direct-exclusion/actual-orbit-packing/results/SR02-band-capacity-results.md)
and [SRNA-R2](../../../../direct-exclusion/actual-orbit-packing/results/SR02-native-avoidance-results.md),
under the [fixed-row adoption](../../sr02/2026-11-04-sr02-CPR1-06-int.md).
The parent work records adopted SRBC blob
`9c3d650e8454f42145fe9bde22e4ec238c443243`.
The mathematical scope is one hypothetical positive integer cycle of least
shortcut period $n=10456$, with $u=6597$ odd source states, actual minimum $m$
and canonical root $c$. The adopted bounds are

```math
4255\le m\le c\le915263,\qquad h\ge889,
```

where $h$ counts its odd states at least $2m$. The interval $[m,2m)$ is the
low band. No upper bound on arbitrary high states or future peaks is assumed.

For $1\le b<u$, $L_b$ counts cyclic windows of $b$ odd-to-odd transitions
whose $b+1$ states all lie in the low band. SRBC-R1 gives

```math
u-(b+1)h\le L_b
<\frac{m}{3^{b+1}}+\frac{4(b+1)}3.
\tag{S1}
```

For maximal low episodes of lengths $\ell_i$,

```math
L_b=\sum_i(\ell_i-b)_+.
\tag{S2}
```

The episode lengths count **odd states**, not shortcut transitions. Their
number $q$ is at most $h$, and $\sum_i\ell_i=u-h$. All these quantities refer
to one cyclic low/high coding. The scalar relaxation below does not impose
ordinary integer values, native joins, the full shortcut count, canonical
ranks, or the exact correction profile.

## 2. Conditional consequence of the continuation certificate

If the separately reviewed continuation argument establishes $L_{12}=0$, then
every maximal low episode has at most 12 odd states. Equivalently, every
13 consecutive odd states include a high state, and successive high positions
are separated by at most 13 odd-to-odd transitions.

It follows directly from (S1) or $u-h\le12q\le12h$ that

```math
h\ge\left\lceil\frac{6597}{13}\right\rceil=508.
\tag{S3}
```

This is weaker than the adopted $h\ge889$. The earlier 13-state cycle episode
cap would give only $\lceil6597/14\rceil=472$. The bounds cannot be added:
they count the same high states. No improvement to the canonical-root bound
follows merely by feeding (S3) back into SRBC-R2's existing high-count charge.

For exact episode populations $N_\ell$ under the 12-state cap,

```math
\sum_{\ell=1}^{12}\ell N_\ell=u-h,\qquad
\sum_{\ell=1}^{12}N_\ell=q\le h,\qquad
L_b=\sum_{\ell=b+1}^{12}(\ell-b)N_\ell.
\tag{S4}
```

In particular $L_{11}=N_{12}$ and $L_{10}=N_{11}+2N_{12}$.
With the harmless extension $L_0=u-h$, the first differences satisfy
$L_{b-1}-L_b=\sum_{\ell\ge b}N_\ell$ and the second differences satisfy
$L_{b-1}-2L_b+L_{b+1}=N_b$. Thus the window counts are not independent
marginals; their common episode histogram retains temporal overlap.

## 3. Exact relaxed control: even a seven-state cap leaves $h=889$

Set the allowed parameter $m=915263$ and form a cyclic binary low/high word
from 515 blocks $H L^6$ and 374 blocks $H L^7$, in any order. This supplies

```math
h=q=515+374=889,\qquad
u-h=6\cdot515+7\cdot374=5708,\qquad
u=6597.
\tag{S5}
```

Its maximum low-episode length is seven. Its exact window counts are

| $b$ | 1 | 2 | 3 | 4 | 5 | 6 | $b\ge7$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $L_b$ | 4819 | 3930 | 3041 | 2152 | 1263 | 374 | 0 |

For $1\le b\le6$, these equal $6597-(b+1)889$; for $b\ge7$ the latter
quantity is negative. Every lower inequality in (S1) therefore holds.
The strict upper inequalities can be checked analytically without a sweep:

- For $b=1,2,3$, $L_b\le4819$ and
  $915263/3^{b+1}\ge915263/81>4819$, since
  $81\cdot4819=390339<915263$.
- For $b=4$, $243\cdot2152=522936<915263$, so even the first upper-bound
  term exceeds $L_4$.
- For $b=5$, the exact positive margin is
  $915263/729+8-1263=368/729$.
- For $b=6$, the exact positive margin is
  $915263/2187+28/3-374=117737/2187$.
- For every $7\le b<u$, $L_b=0$ and the right side of (S1) is positive.

This proves feasibility of $h=889$ in the explicitly declared scalar
window-capacity relaxation, even with maximum episode length seven. Therefore
that relaxation plus a 12-state or 7-state cap cannot logically imply
$h\ge890$. This is a precise method boundary for those retained constraints;
it does not prove native compatibility or limit a strengthened attachment,
rank, or correction argument.

In fact 889 is the optimum of this relaxation at the adopted upper height:
at $b=5$, (S1) gives

```math
L_5<\frac{915263}{729}+8
=1263+\frac{368}{729},\qquad L_5\le1263.
```

Then $6597-6h\le1263$ gives $h\ge889$, and (S5) attains it. A pure
maximum-episode bound would have to reach six states before its elementary
count improves this floor: $\lceil6597/7\rceil=943$.

## 4. Equality rigidity at the scalar extremum

Suppose an actual target cycle had $h=889$. This subsection needs only the
adopted cap and (S1), not the new 12-state cap. Since its low count is 5708,

```math
L_5
=5708-5q+\sum_i(5-\ell_i)_+,
\qquad q\le889,\qquad L_5\le1263.
\tag{S6}
```

The lower bound is already $5708-5\cdot889=1263$. Equality throughout is
therefore compulsory:

```math
q=h=889,\qquad L_5=1263,\qquad \ell_i\ge5\text{ for every episode}.
\tag{S7}
```

Thus every high state is isolated. Conditional on the new certificate, all
low episodes would have lengths in $\{5,6,\ldots,12\}$.

One additional, already licensed count is

```math
L_6=374+N_5\le427,\qquad N_5\le53,
\tag{S8}
```

because $915263/2187+28/3=427+1826/2187<428$. These are exact necessary
conditions at $h=889$, not a realizability assertion.

## 5. A concrete same-value interface for the next question

At the extremum (S7), let $v$ be the last low odd state of an episode, $z$
the single following high state, and $a$ the first low odd state of the next
episode. Their actual values must satisfy

```math
z=\frac{3v+1}{2},\qquad
\frac{4m-1}{3}\le v<2m,
```

because only valuation one can take a low state to height at least $2m$.
Since $2m\le z<3m+1/2$, the next valuation is exactly two or three, and

```math
a=
\begin{cases}
(9v+5)/8,&(4m-1)/3\le v<(16m-5)/9,\\
(9v+5)/16,&(16m-5)/9\le v<2m.
\end{cases}
\tag{S9}
```

The exact native conditions, including the odd next entrance, are respectively
$v\equiv11\pmod{16}$ and $v\equiv19\pmod{32}$. They follow by requiring
$9v+5$ to have exact valuation three or four. The same conditions also force
the preceding valuation from $v$ to $z$ to be one.

Hence next-episode entrances lie in the two numerical ranges

```math
a\in
[m,(18m+5)/16)
\ \cup\
[(6m+1)/4,2m).
\tag{S10}
```

These formulas are elementary consequences of the compulsory isolated-high
pattern. Their value is to make the unresolved attachment explicit: a
mechanical low episode of length 5 through 12 must end at the **same** value
$v$ whose forced image (S9) is the next episode's native entrance.

**Precise next mathematical question.** Can this attached return interface
coexist with the saturation conditions (S7), the shared-image capacity, and
the canonical ranks charged in SRBC-R2, or is at least one defect unavoidable?
Useful concrete defects would be an adjacent high pair, a low episode of
length at most four, or a strict one-unit loss $L_5\le1262$ in the simultaneous
native shared-image packing. Any one proved unavoidable rules out $h=889$.
For example, $L_5\le1262$ would give $h\ge890$ immediately.

This asks for a coupling or a native saturation construction, not an automatic
enumeration of the next shorter catalogue. A surviving family would be equally
informative: preserve its same-value connectors and identify which additional
rank/correction hypothesis remains unproved. An apparent loss may not be
added to SRBC's canonical numerator loss unless its independence is proved;
both observations may describe the same states and correction resource.

## 6. Review and attribution boundary

The episode-histogram control and the deductions in §§2–5 are new analytical
contributions by this helper. Parent review is required before presenting them
as independently accepted. No verdict on the primary continuation execution
or its independent replay is supplied here. The control's scope is a relaxed
binary episode model only: no integer cycle, complete native path, external
novelty, canonical adoption, or unrestricted no-go theorem is claimed.

## 7. Further analytical candidate: the canonical rank coupling removes $h=889$

**Status: candidate deduction from adopted SRBC; parent review pending.**
This uses an additional constraint deliberately omitted from the relaxed
control in §3: the same canonical-rank/numerator charge in SRBC-R2. It does
not contradict that control's stated scope. More importantly, it does not use
the new 12-state episode cap or the continuation catalogue and must not be
credited to them.

Assume for contradiction $h=889$. Section 4 gives $L_5=1263$. The strict
upper capacity gives

```math
1263< m/729+8,\qquad m>914895.
```

The actual minimum of a positive integer cycle is odd: an even minimum would
have its next shortcut iterate below itself. Thus

```math
914897\le m\le c\le915263.
\tag{S11}
```

The minimum is also prime to three, but that fact is not needed for this
rounding: 914897 is already an allowed three-unit.

### 7.1 The same charge with a general clean-rank cutoff

Use the source's canonical ranks $s(j)\in\{1,\ldots,u\}$, which are
distinct. For a clean high slot the proof of SRBC-R2 gives directly

```math
s(j)<u\log_2\frac{c+2203}{m}.
\tag{S12}
```

This uses its actual numerical minimum; substituting $m\ge c-g$ was a
convenient weaker version in the source. If (S12) puts every clean high rank
in $1,\ldots,R$, then at least $k=h-R$ high slots have ranks at least
$R+1$ and are advanced. Their contribution to the **same** $\Delta_C$ is

```math
\Delta_C>A_R(k)
:={k\over12}+{7k(k+2R+1)\over243u}.
\tag{S13}
```

Indeed their distinct ranks sum to at least
$k(k+2R+1)/2$, and SRBC-R2.3 plus $\ln2>56/81$ gives (S13).
No second loss or new resource is added. The source identity and bounds
$c=C/D-\Delta_C/\eta$, $C/D<960484$, $\eta<1/604$ then give

```math
c<960484-604A_R(k).
\tag{S14}
```

### 7.2 First feedback

By (S11), $c+2203-m\le2569$. Using $\ln(1+x)<x$ and the same
$\ln2>56/81$,

```math
u\log_2\frac{c+2203}{m}
<\frac{6597\cdot81\cdot2569}{56\cdot914897}<27.
```

The last exact margin is

```math
27\cdot56\cdot914897-6597\cdot81\cdot2569
=10561131>0.
```

Thus $R=26$, $k=863$ are licensed. Since $243u=1603071$,

```math
604A_{26}(863)-45521
={7609722\over4809213}>0.
\tag{S15}
```

Equation (S14) yields $c<914963$, hence $c\le914962$ by integrality.
Using the stronger canonical residue would improve this to 914959, but is
unnecessary for the argument.

### 7.3 Second feedback and contradiction

Now $c+2203-m\le2268$, and

```math
u\log_2\frac{c+2203}{m}
<\frac{6597\cdot81\cdot2268}{56\cdot914897}<24,
```

with exact margin

```math
24\cdot56\cdot914897-6597\cdot81\cdot2268
=17699892>0.
```

Thus $R=23$, $k=866$, and

```math
604A_{23}(866)-45587
={418295427\over4809213}>0.
\tag{S16}
```

Equation (S14) now gives $c<914897$, contradicting (S11). If this analytic
deduction is independently accepted, the conclusion is therefore

```math
h\ge890.
\tag{S17}
```

This is an explicit additional feedback consequence of the adopted shared
capacity and canonical rank charge. The new episode/attachment work prompted
the equality analysis but is not a logical dependency of (S17). The honest
disposition is a strongest-prior refinement, not an independent new
integer-admissibility obstruction. The scalar histogram control in §3 remains
valid and pinpoints the canonical-rank coupling as the extra input that
rejects its extremal count.
