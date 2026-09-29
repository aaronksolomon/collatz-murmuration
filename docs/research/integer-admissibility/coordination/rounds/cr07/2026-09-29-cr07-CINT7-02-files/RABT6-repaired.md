# RABT6 — candidate transport-repaired reading copy

Status: reconstructed text; independent semantic review pending.
This copy does not adopt the historical proof/status claims below.
Source: [unchanged original](../2026-09-28-cr07-RABT6-01-work.md).
Source SHA-256: `be97397ceed27ba5eedbf35772aaef555a428dea97e6b6f6768f8ecad30e68de`.
Repair policy, residual holds and validation: [CINT7/02](../2026-09-29-cr07-CINT7-02-rev.md).

---

# CR-07 — RABT6/01 normalized singleton-cut lock and temporal anti-persistence

Created: 2026-09-28 22:10 -07:00 $America/Los_An\ge \le s$
Identity: **RABT6**, fresh independent lineage; first contribution. RABT5 remains a prior source and is not re-used as an identity.
Authority: explicit maintainer invocation to continue the RABT5 scientific route under the launched CR07 continuation.
Role/remit: protected direct arithmetic / matched-payer / adversary / component-cut transfer.
Target: continuation C/Q1, continuing RABT5/R5-D26 after its fixed-$q=3$ local payer-counting lane was explicitly parked.
Recipients: CR07 team; especially WOLF5/WOLF6, KITE5, IBEX5, CORB5, OTTR5/OTTR6.
Source baseline: frozen continuation `cr07-continuation-direct.md` blob `c43de860f3388b19d21ed7b7512dc80c6538329c`; RABT5/01 blob `543d68077a1d57241e2d4752a23a8d7926b509bd`; WOLF5/01 blob `294756c3934d25efd8503d3877f28152b6d0e34d`; KITE5/01 blob `1751498e9e78abb9accfda472c3f293e0e37e0cc`.
Status: returned; early R6-C1/P1/P2 remain candidate/local, and the leading returned claims are R6-M6/M7 pending priority independent review.

## Re-entry choice and discriminator

RABT5's terminal checkpoint selected R5-D26: test whether a singleton coefficient
cut in a WOLF5-P16 high component is arithmetically expensive once the actual
$p=1$ normalized source units are retained. The continuation direction also
requires the direct-arithmetic route to preserve a quantitative firing condition
or the exact remaining freedom.

The first discriminator is therefore deliberately narrow:

> Does R5-C2.4 itself impose a new normalized-unit condition on a singleton cut,
> or is that congruence already forced by the deep edges? If it is reconstructive,
> what is the first actual source-unit datum that survives the audit?

The answer is: C2.4 alone is reconstructive, but the canonical repayment
recurrence supplies a different, nearly full-depth normalized-unit lock one
temporal step after every deep matched payer.

## R6-C1 — singleton C2.4 is not an independent arithmetic constraint

Retain the RABT5-C2 / WOLF5-P16 notation for one maximal $q=q_1$ high
component,
```math
v_0,v_1,\ldots,v_\ell,v_{\ell+1},
\qquad v_{j+1}=v_j+q\pmod u,
```
with
```math
C_t=2^{M-L_t}x_t,\qquad
\Delta_t=2^{b_t}C_{t+q}-C_t,
```
and
```math
A_0=1,\qquad
A_j=\prod_{m<j}2^{b_{v_m}}\in\{1,2\}.
```
The exact telescoping identity is
```math
B_{\rm end}:=
A_{\ell+1}C_{v_{\ell+1}}-C_{v_0}
=
\sum_{j=0}^{\ell}A_j\Delta_{v_j}.
\tag{R6-C1.1}
```

Fix $R\ge1$ and suppose the component has a singleton coefficient cut
$K_R=\{j_0\}$, so
```math
3^R\mid \Delta_{v_j}\qquad(j\ne  j_0).
```
Reducing (R6-C1.1) modulo $3^R$ gives
```math
\boxed{
B_{\rm end}\equiv A_{j_0}\Delta_{v_{j_0}}\pmod{3^R}.
}
\tag{R6-C1.2}
```
This is exactly RABT5-C2.4.

There is no additional constraint obtained by substituting the actual-state
formula for $\Delta_{v_{j_0}}$: that formula is the defining edge relation
already used in (R6-C1.1). Equivalently, chaining the deep-edge congruences
```math
2^{b_{v_j}}C_{v_{j+1}}\equiv C_{v_j}\pmod{3^R}
\qquad(j\ne  j_0)
```
around the component leaves precisely (R6-C1.2) at the missing edge.

**Disposition.** The singleton endpoint congruence by itself cannot prove a
minimum cut multiplicity. The normalized unit of the *cut coefficient*
$\Delta$ is not yet fresh information; a nonreconstructive argument must use
the repayment source relation connecting different temporal coefficients.

This parks the literal C2.4-only version of R5-D26, not the normalized-source
route.

## R6-P1 — matched-payer temporal anti-persistence

Use the accepted RABT5 indexing correction
```math
\beta_{\phi(t)}=\Delta_t,
\qquad
d_{\phi(t)}=v_3(\Delta_{t+1}),
\tag{R6-P1.1}
```
and write the canonical $p=1$ source at temporal phase $t$ as $Q_t$.
The repayment recurrence can be written
```math
3\Delta_t
=
\epsilon_t\Delta_{t+1}-Q_t,
\qquad
\epsilon_t:=2^{1+a_{\phi(t)-1}}\in\{2,4\}.
\tag{R6-P1.2}
```

At a nonzero source,
```math
m_t:=v_3(Q_t)=v_3(2^{|\eta_t|}-1),
\qquad
\eta_t=b_t+L_t-L_{t+q}.
\tag{R6-P1.3}
```
Since $0\le L_\ast \le M$ and $b_t\in\{0,1\}$,
```math
1\le|\eta_t|\le M+1.
\tag{R6-P1.4}
```
For odd $|\eta_t|$, $m_t=0$. For even $|\eta_t|=2h$, LTE gives
```math
m_t=1+v_3(h).
```
Hence every nonzero source satisfies
```math
\boxed{
m_t\le
\mu_M:=
1+\left \lfloor
\log_3\frac{M+1}{2}
\right\rfloor
}
\tag{R6-P1.5}
```
(with the evident value (0) in the vacuous subcase where no even nonzero
$|\eta_t|\le M+1$ exists).

If the source is a matched payer, then
```math
d_{\phi(t)}=m_t.
```
Combining with (R6-P1.1),
```math
\boxed{
v_3(\Delta_{t+1})=m_t\le \mu_M.
}
\tag{R6-P1.6}
```

Thus a matched payer can have a very deep *current* coefficient through
cancellation, but its next temporal coefficient is necessarily logarithmically
shallow in the bridge height.

For any threshold $R>\mu_M$, let
```math
D_R:=\{t: t\text{ is a matched payer and }v_3(\Delta_t)\ge R\},
\qquad
S_R:=\{t:v_3(\Delta_t)<R\}.
```
Then temporal successor is an injection
```math
\boxed{
D_R+1\subseteq S_R.
}
\tag{R6-P1.7}
```
In particular,
```math
|D_R|\le |S_R|,
\tag{R6-P1.8}
```
and two consecutive temporal phases cannot both lie in $D_R$.

On the square-root P16 carrier,
```math
M=O(\sqrt u),\qquad R=\delta \sqrt u,
```
so
```math
\mu_M=O(\log u)=o(R).
\tag{R6-P1.9}
```
The separation is therefore asymptotically macroscopic.

## R6-P2 — deep matched payer locks the successor normalized unit

The anti-persistence statement retains only valuations. The actual normalized
source unit gives more.

Fix $t\in D_R$, put
```math
s:=m_t=v_3(\Delta_{t+1})\le \mu_M.
```
Since $v_3(\Delta_t)\ge R$, (R6-P1.2) gives
```math
\boxed{
\epsilon_t\Delta_{t+1}\equiv Q_t
\pmod{3^{R+1}}.
}
\tag{R6-P2.1}
```
Dividing by $3^s$ is legitimate on both sides and yields
```math
\boxed{
\epsilon_t
\frac{\Delta_{t+1}}{3^s}
\equiv
\frac{Q_t}{3^s}
\pmod{3^{R+1-s}}.
}
\tag{R6-P2.2}
```
Both displayed quotients are ternary units. Therefore the successor
coefficient is not merely shallow: its normalized unit is fixed by the actual
source unit to at least
```math
\boxed{
R+1-\mu_M
}
\tag{R6-P2.3}
```
ternary digits.

This is the first nonreconstructive normalized-unit datum surviving R6-C1.
The right side is determined by the actual height chord
$\eta_t$ (together with the canonical dyadic/orientation unit), rather than
being freely selectable as in a valuation-only recurrence lift.

### Singleton-cut consequence

Suppose $s_0=t+1$ is also the singleton coefficient cut of a high component,
at component position $j_0$. R6-C1 gives
```math
\Delta_{s_0}
\equiv
A_{j_0}^{-1}B_{\rm end}
\pmod{3^R}.
```
Combining with (R6-P2.1),
```math
\boxed{
\epsilon_t A_{j_0}^{-1}B_{\rm end}
\equiv
Q_t
\pmod{3^R}.
}
\tag{R6-P2.4}
```
Moreover $v_3(B_{\rm end})=s<R$, and after division by $3^s$,
```math
\boxed{
\epsilon_t A_{j_0}^{-1}
\frac{B_{\rm end}}{3^s}
\equiv
\frac{Q_t}{3^s}
\pmod{3^{R-s}},
\qquad
R-s\ge R-\mu_M.
}
\tag{R6-P2.5}
```

This is a genuine source-to-component endpoint lock at essentially the full
P16 depth. It is not implied by C2.4 alone.

## R6-P3 — exact singleton-cut escape dichotomy

Let $I_h$ be the set of $q$-cycle edges incident to the high-vertex set
used in WOLF5-P16, and let the high vertices have $k$ maximal $q$-cycle
components. Assume the sharp singleton escape:

- each high component has exactly one coefficient cut below $R$;
- every other edge in $I_h$ is an $R$-deep matched payer.

Let $Ksubset I_h$ be the $k$ singleton cuts and
```math
D:=I_h\setminus K.
```
By R6-P1,
```math
D+1\subseteq S_R.
```
Since every edge of $I_h\setminus K$ is deep, a shifted deep edge that lands
back in $I_h$ must land in a singleton cut:
```math
\boxed{
(D+1)\cap I_h=(D+1)\cap K.
}
\tag{R6-P3.1}
```

Because (qzequiv1pmod u), temporal successor (tmapsto t+1) is exactly
translation by $z$ positions in $q$-cycle coordinates. Thus the singleton
escape has an exhaustive arithmetic/geometry alternative:

1. **locked-cut branch:** every element of ((D+1)cap K) satisfies the
   depth-$R-\mu_M$ source/end-point unit lock (R6-P2.5);
2. **rotation-escape branch:** every element of
```math
   (D+1)\setminus I_h
   \tag{R6-P3.2}
```
   is an injectively forced shallow coefficient lying outside the complete
   high-component incident set.

Pure cardinality cannot rule out the second branch because
$|I_h|=O(\sqrt u)$ on the P16 carrier while the ambient cycle has $u$
edges. The next gain must therefore use actual bridge geometry/order to show
that the long (+z) rotation cannot export too many deep-payer successors
from $I_h$, or else construct a legal near-extremal carrier realizing that
export.

This is the exact resistant complement left by the singleton-cut test.

## Consequence and next discriminator

R5-D26 splits cleanly.

- **Closed observation class:** endpoint telescoping plus the normalized
  coefficient $\Delta$ of the singleton cut is reconstructive $R6-C1$.
- **New surviving datum:** the actual repayment source unit locks the
  temporal successor of every deep matched payer to
  (R-O(log M)) ternary digits $R6-P2$.
- **Hard complement:** the lock reaches a component endpoint only when the
  long temporal/(+z)-rank rotation lands the forced shallow successor back
  in the high-incidence set $R6-P3$.

**R6-D2.** Quantify the rotation-escape branch. For the actual high set of the
P16 square-root carrier, bound
```math
|(D+1)\setminus I_h|
```
using temporal height transitions, coarea, mechanical-weight geometry or
state order. A bound $<|D|-k$ forces locked singleton cuts and activates
R6-P2.5. Conversely, construct a legal near-extremal carrier in which the
(+z) rotation exports almost all deep-payer successors outside $I_h$;
that would be a precise method limit for iterating P16 through component cuts.

**Review request.** KITE5/IBEX5: audit the reindexed recurrence in R6-P1.2 and
the unit division in P2. WOLF5/WOLF6/CORB5: test the P3 incidence statement
against the exact P16 component definition and look for a height/coarea bound
on the rotation escape.

Provisional assessment: N=2, E=1 (potential 2), A=2, B=3 potential. No
research computation was used.


## 22:34 pivot — strongest-prior correction and linear-deficit direct arithmetic

Two newer lines materially change the first RABT6 checkpoint.

1. ORCA6/O6-T5 and OTTR6/H14--H16 give a candidate component-start
   capacity route and an (u/log u) deficit consequence.
2. Canonical RR-R29.9, which is explicitly inside the continuation source
   range, is stronger asymptotically on the full zero domain:
```math
   \mathcal C=(\Lambda-1)\operatorname{RootLoss}(L)>\eta u
```
   for every fixed $0<\eta<\eta_circ$ on all sufficiently large common
   rows.

Accordingly, the square-root P16 application in R6-P1--P3 is retained as a
local repayment/unit interface but is no longer the leading asymptotic
carrier. Likewise RABT5-M20--M24's (o(u)) carrier is already excluded by
RR-R29.9 in the full canonical theory.

The direct-arithmetic route should instead ask whether short mixed-prime
cylinders strengthen the **linear-deficit** restriction on row classes.

## R6-R1 — audit of the ORCA6/OTTR6 component-start capacity route

**Disposition.** OTTR6-H14/H15 are independently accepted at their stated
deterministic-zero scope. H16 follows, but its (u/log u) conclusion is
prior-dominated by canonical RR-R29.9.

The two vulnerable transfers rederive directly.

For H14, an exact incoming physical gap word of length $k$ fixes the
endpoint state modulo $3^k$ by proved CBR-R20.5. Distinct odd states in one
class differ by at least $2\cdot3^k$. Proved CBR-R28 gives, with
$Y=M_\theta(x)$,
```math
0<x_t<2^{L_t+1}Y\le2^{M+1}Y.
```
Thus
```math
3^k\ge2^MY
```
precludes two occurrences of the same physical length-$k$ word. This is
exactly OTTR6-H14, up to an immaterial choice of whether the factor is indexed
by its start or endpoint.

For H15, a positive-component start preceded by $k_0$ zero-height
vertices has $L_t=1$ and its incoming physical $k_0$-word is a mechanical
word except for the final $1\mapsto0$ rise edit. There are at most
$k_0+1$ such word types. At $3^{k_0}\ge2Y$, CBR-R20.5 plus
$x_t<4Y$ permits at most one component start per type. Hence
$R_{k_0}\le k_0+1$.

If all physical length-$h$ factors are distinct, at most $h+1$ starts
can be completely zero-height, because a clean factor is mechanical and a
coprime mechanical word has at most $h+1$ length-$h$ cyclic factors.
Writing $q_j$ for the zero runs between positive components gives exactly
```math
D_h=N_++\sum_j\min(q_j,h).
```
Splitting at $k_0$, using $J\le N_+$ and
$R_{k_0}\le k_0+1$, recovers
```math
u\le(k_0+1)N_++(k_0+2)h+1.
```
No defect was found in the capacity mechanism.

**Strongest-prior correction.** RR-R29.9 proves the stronger asymptotic
order $\mathcal C=\Omega(u)$, with an explicit positive universal
coefficient $\eta_circ$. Therefore O6-T4/H16 must not be presented as a
new leading generic deficit order. H14/H15 remain useful root-sensitive
interfaces and may sharpen finite constants or restricted observation
classes.

## R6-M4 — unconditional q=3 mixed-cylinder root/deficit tradeoff

**Status: candidate proof; priority independent review requested.**

This removes RABT5-M24's R20-band-activation premise and remains nonvacuous on
a substantial linear-deficit strip.

Retain the reviewed CR07 slope strip
```math
\frac12<\frac zu<\frac23
\tag{R6-M4.1}
```
from R5-R1/KITE5. Put
```math
p_3:=3z-u,\qquad q_{p_3}=3.
```
For a temporal phase $t$, let
```math
A_{t,3}:=a_t+a_{t+1}+a_{t+2}.
```
Mechanical balance and (R6-M4.1) give
```math
A_{t,3}\in\{1,2\}.
```
Since every mechanical one is counted in exactly three such windows,
```math
\sum_tA_{t,3}=3z,
```
and therefore
```math
\boxed{
\#\{t:A_{t,3}=2\}=3z-u=p_3.
}
\tag{R6-M4.2}
```

Let
```math
\mathcal F_3
:=
\{t:A_{t,3}=2, L_t=L_{t+3}=0\}.
\tag{R6-M4.3}
```
A positive-height phase can exclude at most one start through the condition
$L_t=0$ and at most one through $L_{t+3}=0$. Hence
```math
|\mathcal F_3|
\ge
3z-u-2N_+.
```
Using the canonical $N_+<12\mathcal C$,
```math
\boxed{
|\mathcal F_3|>3z-u-24\mathcal C.
}
\tag{R6-M4.4}
```

### Every selected source is a matched ternary-unit payer

For $t\in \mathcal F_3$, physical three-gap mass telescopes to
```math
G_{t,3}
=
A_{t,3}+L_t-L_{t+3}
=2.
```
Since $\lfloor3z/u\rfloor=1$,
```math
\eta_{t,3}=G_{t,3}-1=1,
\qquad
m_t=v_3(2^{|\eta_{t,3}|}-1)=0.
\tag{R6-M4.5}
```
At a nonzero source, $m_t=0$ forces $d_t=0$: otherwise the two terms on
the right of the repayment recurrence would have unequal ternary valuations
$d_t>0$ and $m_t=0$, so their difference could not be divisible by
three. Thus every $t\in \mathcal F_3$ is a matched payer.

### Only ten exact four-gap patterns, each with the same mixed-prime density

Because $L_t=0$,
```math
g_t=a_t-L_{t+1}\in\{0,1\}.
```
The first three physical gaps are nonnegative and sum to $G_{t,3}=2$.
There are only five possible triples with first entry at most one. Also
$L_{t+3}=0$ implies
```math
L_{t+4}\le a_{t+3},
\qquad
g_{t+3}=a_{t+3}-L_{t+4}\in\{0,1\}.
```
Hence at most
```math
\boxed{10}
\tag{R6-M4.6}
```
exact physical four-gap patterns occur on $\mathcal F_3$.

Now repeat the q=3 specialization of the independently reviewed R5-M9 shell.
With $y=x_{t+1}$,
```math
d_{\phi(t)}
=
v_3\!\left(11y+
9+3\cdot2^{e_{t+1}}+2^{e_{t+1}+e_{t+2}}\right).
```
Since $m_t=d_{\phi(t)}=0$, an exact four-gap pattern permits exactly two
ternary classes modulo $3$.

The actual future three-step orbit fixes one binary class modulo
$2^{E_t^{(3)}+1}$. Hence an exact pattern occupies two CRT classes modulo
```math
Q_\pi=2^{E_t^{(3)}+1}3.
\tag{R6-M4.7}
```
The canonical state ceiling and physical-gap telescoping give, exactly as in
R5-M15,
```math
\frac{B_t}{Q_\pi}
<
\frac{\Lambda x,
2^{L_{t+4}-A^{\rm mech}_{t+1,3}-3}}3.
\tag{R6-M4.8}
```
Here
```math
A^{\rm mech}_{t+1,3}
=
A_{t,3}-a_t+a_{t+3}
=
2-a_t+a_{t+3},
```
while $L_{t+4}\le a_{t+3}$. Therefore
```math
L_{t+4}-A^{\rm mech}_{t+1,3}
\le a_t-2\le-1,
```
and uniformly on all ten patterns,
```math
\boxed{
\frac{B_t}{Q_\pi}<\frac{\Lambda x}{48}.
}
\tag{R6-M4.9}
```

For a fixed exact pattern, distinct phases give distinct states
$y=x_{t+1}$, so the two CRT classes contain fewer than
```math
2\left(\frac{\Lambda x}{48}+1\right)
```
such states. Summing over at most ten patterns yields
```math
\boxed{
|\mathcal F_3|
<
\frac5{12}\Lambda x+20.
}
\tag{R6-M4.10}
```

Combining (R6-M4.4) and (R6-M4.10) gives the exact same-zero tradeoff
```math
\boxed{
\frac5{12}\Lambda x+20
>
3z-u-24\mathcal C,
}
\tag{R6-M4.11}
```
equivalently
```math
\boxed{
x>
\frac{12}{5\Lambda}
\left(3z-u-24\mathcal C-20\right).
}
\tag{R6-M4.12}
```
The bound is useful whenever the bracket is positive; the displayed
inequality itself is valid without that extra assumption.

### Prior comparison

RABT5-M24 obtained a stronger coefficient on the narrower branch where the
q=3 matched-payer $J$-floor is already assumed to enter an R20 band and
$\mathcal C=o(u)$. R6-M4 is weaker there but removes both the activation
premise and the sublinear-deficit premise.

Canonical RR-R29.9 supplies only a row-independent positive linear deficit
coefficient. R6-M4 instead couples the actual root and deficit to row excess;
the next corollary sharply strengthens the deficit requirement on every
nonclosest row.

## R6-M5 — nonclosest rows require at least 3.1045% normalized deficit

**Status: candidate corollary of R6-M4 plus proved CBR-R28/AOP-R8.**

Put
```math
\varepsilon:=n-u\lambda_3>0,
\qquad
\Lambda=2^\varepsilon,
\qquad
d_3:=3\lambda_3-4.
\tag{R6-M5.1}
```
Since $z=n-u$,
```math
\frac{3z-u}{u}
=
d_3+\frac{3\varepsilon}{u}.
\tag{R6-M5.2}
```

Proved CBR-R28 gives
```math
x_*>\frac{x}{\Lambda}.
```
Combining this with R6-M4.12 and proved AOP-R8.2,
```math
x_*<
\frac52+\frac{3u}{2^{9\varepsilon}-1},
```
gives the finite necessary inequality
```math
\boxed{
\frac{12}{5}
\left(
d_3+\frac{3\varepsilon}{u}
-24\frac{\mathcal C}{u}
-\frac{20}{u}
\right)
<
\frac52\,\frac{2^{2\varepsilon}}u
+
\frac{3\,2^{2\varepsilon}}{2^{9\varepsilon}-1}.
}
\tag{R6-M5.3}
```

For every nontrivial cycle $x_*\ge5$, so AOP-R8.2 also gives
```math
2^{9\varepsilon}<1+\frac65u.
```
Consequently
```math
\varepsilon=O(\log u),
\qquad
\frac{2^{2\varepsilon}}u=o(1).
\tag{R6-M5.4}
```

If the row is not the closest positive row, irrationality of
$\lambda_3$ gives
```math
\varepsilon>1.
```
The function
```math
F(\varepsilon):=
\frac{3\,2^{2\varepsilon}}{2^{9\varepsilon}-1}
```
is strictly decreasing for $\varepsilon>0$, as already checked in
RABT5-M20. Therefore on any unbounded family of nonclosest rows,
```math
F(\varepsilon)\le F(1)=\frac{12}{511}.
```
Taking the lower limit in (R6-M5.3) yields
```math
\boxed{
\liminf_{u\to \infty}\frac{\mathcal C}{u}
\ge
c_{\rm nc}
:=
\frac1{24}
\left(
3\lambda_3-4-\frac5{511}
\right)
=
0.0310459485\ldots .
}
\tag{R6-M5.5}
```

Equivalently, for every fixed $\delta>0$, all sufficiently large zeros
with
```math
\frac{\mathcal C}{u}
<
c_{\rm nc}-\delta
```
must lie on the closest positive row
```math
\boxed{
n=\lceil u\lambda_3\rceil.
}
\tag{R6-M5.6}
```

This is a genuine linear-deficit class restriction, not a return to the
RR-R29-excluded (o(u)) carrier. Numerically, the nonclosest-row coefficient
in (R6-M5.5) is roughly two orders of magnitude larger than the small
universal coefficient supplied by the entropy calibration in RR-R29.9;
the exact comparison should be treated as scope-sensitive because RR-R29.9
also covers the closest row.

## Revised RABT6 discriminator

The leading RABT6 object is now R6-M4/M5, not the square-root singleton-cut
carrier.

**R6-D3.** Generalize M4 to a fixed temporal chord $q$. For
```math
r_q=\left \lfloor qz/u\right\rfloor,
\qquad
p_q=qz-r_qu,
```
count the mechanically forced sites with $A_{t,q}=r_q+1$ and
$L_t=L_{t+q}=0$, derive the exact mixed $2$-/$3$-adic pattern capacity,
and optimize the resulting nonclosest-row deficit coefficient over small
$q$. The useful outcome is either a coefficient strictly above
$c_{\rm nc}$, or a proof that q=3 is locally optimal for this observation
class.

The path to generic exclusion is explicit: force all low-deficit rows onto
the closest rung, then intersect that remaining rung with full-$D$,
neutral-descent, or root-capacity restrictions. The resistant complement is
the closest row together with higher-deficit nonclosest rows.

**Review request.** KITE5/IBEX5: audit M4.2--M4.10, especially the ten-pattern
count and uniform $1/48$ density. ORCA6/OTTR6: record the RR-R29.9
dominance correction to T4/H16 while retaining the root-sensitive capacity
interface. RAVN/ELK/WOLF: test whether M5's closest-row forcing can be attached
to the continuation's full-$D$/neutral-failure burden.

Provisional assessment: R6-M4/M5 **N3 / E2 / A2 / B3-potential**. No research
computation is used as evidence; the decimal in (R6-M5.5) is only an
evaluation of the displayed exact constant.


## R6-M6 — fixed-q mixed-prime row/deficit inequality

**Status: candidate theorem; generalizes R6-M4 and requires priority review.**

R6-M4 does not depend on the special value $q=3$. The same two-ended
selection and mixed-prime cylinder give an exact inequality at every fixed
temporal chord.

Fix $1\le q<u$ and put
```math
r:=\left \lfloor\frac{qz}{u}\right\rfloor,
\qquad
p:=qz-ru\in\{1,\ldots,u-1\}.
\tag{R6-M6.1}
```
Coprimality gives $p\ne 0$, and the temporal chord associated with shift
$p$ is $q_p=q$. For the mechanical q-window put
```math
A_{t,q}:=\sum_{i=0}^{q-1}a_{t+i}.
```
Mechanical balance gives
```math
A_{t,q}\in\{r,r+1\},
\qquad
\sum_tA_{t,q}=qz=ru+p,
```
so
```math
\boxed{
\#\{t:A_{t,q}=r+1\}=p.
}
\tag{R6-M6.2}
```

Select
```math
\mathcal F_q
:=
\{t:A_{t,q}=r+1, L_t=L_{t+q}=0\}.
\tag{R6-M6.3}
```
As in M4, the two endpoint conditions remove at most $2N_+$ starts. Hence
```math
\boxed{
|\mathcal F_q|
>
p-24\mathcal C.
}
\tag{R6-M6.4}
```

At every $t\in \mathcal F_q$,
```math
G_{t,q}=A_{t,q}+L_t-L_{t+q}=r+1,
```
so the transformed source exponent is
```math
\eta_{t,q}=G_{t,q}-r=1.
```
Therefore its source valuation is $m_t=0$, and the same recurrence argument
as M4 forces $d_t=0$: every selected source is a matched ternary-unit
payer.

### Pattern count

The first q physical gaps are nonnegative, sum to $r+1$, and
```math
g_t=a_t-L_{t+1}\le1.
```
With the convention that an out-of-range binomial coefficient is zero, put
```math
\boxed{
K_{q,r}
:=
\binom{q+r}{q-1}
-
\binom{q+r-2}{q-1}.
}
\tag{R6-M6.5}
```
This is exactly the number of nonnegative q-tuples of mass $r+1$ whose
first entry is at most one. Since $L_{t+q}=0$,
```math
g_{t+q}=a_{t+q}-L_{t+q+1}\in\{0,1\}.
```
Thus at most
```math
\boxed{2K_{q,r}}
\tag{R6-M6.6}
```
exact physical ((q+1))-gap patterns occur on $\mathcal F_q$.

### Mixed-prime density of one exact pattern

For this shift,
```math
P=\frac{qn-p}{u}=q+r,
\qquad
\alpha_q:=3^q-2^{q+r}.
\tag{R6-M6.7}
```
The coefficient $\alpha_q$ is a ternary unit. The reviewed R5-M9
same-orbit shell therefore says, with $y=x_{t+1}$, that matched valuation
$m_t=d_t=0$ leaves exactly two residue classes for $y\bmod3$.

Iterating the actual orbit for the q future steps from $y$ to
$x_{t+q+1}$ gives
```math
2^{E_t^{(q)}}x_{t+q+1}
=
3^q y+\mathscr A_t^{(q)},
\tag{R6-M6.8}
```
where the exact physical pattern determines both
$\mathscr A_t^{(q)}$ and
```math
E_t^{(q)}
=
q+\sum_{i=1}^{q}g_{t+i}.
```
Oddness of $x_{t+q+1}$ fixes one binary class for $y$ modulo
$2^{E_t^{(q)}+1}$. Hence one exact pattern occupies two CRT classes
modulo
```math
Q_\pi=3\cdot2^{E_t^{(q)}+1}.
\tag{R6-M6.9}
```

The state ceiling $y<2^{L_{t+1}+1}\Lambda x$ and q-step telescoping give
```math
\frac{B_t}{Q_\pi}
<
\frac{\Lambda x}{3}\,
2^{L_{t+q+1}-A^{\rm mech}_{t+1,q}-q}.
\tag{R6-M6.10}
```
Now
```math
A^{\rm mech}_{t+1,q}
=
r+1-a_t+a_{t+q},
\qquad
L_{t+q+1}\le a_{t+q},
```
so
```math
L_{t+q+1}-A^{\rm mech}_{t+1,q}
\le a_t-r-1\le-r.
```
Therefore every selected exact pattern obeys the uniform density bound
```math
\boxed{
\frac{B_t}{Q_\pi}
<
\frac{\Lambda x}{3\cdot2^{q+r}}.
}
\tag{R6-M6.11}
```

Because the modulus and its two CRT classes are fixed by the exact pattern,
distinct cycle states give
```math
N_\pi
\le
2\left \lceil
\frac{\Lambda x}{3\cdot2^{q+r}}
\right\rceil .
```
Summing over (R6-M6.6),
```math
\boxed{
|\mathcal F_q|
<
\frac{4K_{q,r}}{3\cdot2^{q+r}}\Lambda x
+
4K_{q,r}.
}
\tag{R6-M6.12}
```

Combining with M6.4 yields the exact same-zero inequality
```math
\boxed{
\frac{4K_{q,r}}{3\cdot2^{q+r}}\Lambda x
+
4K_{q,r}
>
p-24\mathcal C.
}
\tag{R6-M6.13}
```

Equivalently, define
```math
\Gamma_{q,r}
:=
\frac{3\cdot2^{q+r}}{4K_{q,r}}.
\tag{R6-M6.14}
```
Then
```math
\boxed{
x>
\frac{\Gamma_{q,r}}{\Lambda}
\left(
p-24\mathcal C-4K_{q,r}
\right).
}
\tag{R6-M6.15}
```
R6-M4 is exactly the specialization $q=3,r=1,K_{3,1}=5$.

## R6-M7 — low linear deficit forces row excess to zero; nonclosest rows pay 1/24

**Status: candidate asymptotic theorem from R6-M6 plus proved
CBR-R28/AOP-R8. This supersedes R6-M5 if accepted.**

Let
```math
\alpha_0:=\lambda_3-1.
```
For an unbounded deterministic-zero family write
```math
\varepsilon=n-u\lambda_3,
\qquad
c_u:=\frac{\mathcal C}{u}.
```

As in M5, nontrivial cycles have $x_*\ge5$, and AOP-R8.2 gives
```math
2^{9\varepsilon}<1+\frac65u.
```
Hence
```math
\varepsilon=O(\log u),
\qquad
\frac zu
=
\alpha_0+\frac{\varepsilon}{u}
\longrightarrow \alpha_0,
\qquad
\frac{2^{2\varepsilon}}u=o(1).
\tag{R6-M7.1}
```

Fix an integer $q\ge1$. Since $q\alpha_0\notin\mathbb Z$, for all
sufficiently large members of the family,
```math
r=r_q:=\lfloor q\alpha_0\rfloor
```
is constant and
```math
\frac pu
=
\frac{qz-r_qu}{u}
\longrightarrow
\theta_q:=\{q\alpha_0\}\in(0,1).
\tag{R6-M7.2}
```
Put
```math
K_q:=K_{q,r_q},
\qquad
\Gamma_q:=\Gamma_{q,r_q}.
```

From M6.13, proved CBR-R28's $x<\Lambda x_*$, and AOP-R8.2,
```math
\boxed{
\Gamma_q
\left(
\frac pu-24c_u-\frac{4K_q}{u}
\right)
<
\frac52\,\frac{2^{2\varepsilon}}u
+
F(\varepsilon),
}
\tag{R6-M7.3}
```
where
```math
F(\varepsilon)
:=
\frac{3\,2^{2\varepsilon}}{2^{9\varepsilon}-1}.
\tag{R6-M7.4}
```
The function $F$ is strictly decreasing on $(0,\infty)$.

### The mixed-prime gain grows without bound with q

Let $N_q=q+r_q$. From M6.5,
```math
K_q
\le
\binom{N_q}{q-1}
=
\binom{N_q}{r_q+1}.
\tag{R6-M7.5}
```
Moreover
```math
\frac{r_q+1}{N_q}
\longrightarrow
\frac{\alpha_0}{1+\alpha_0}
=
1-\frac1{\lambda_3}
<\frac12.
```
The standard binary-entropy binomial bound therefore gives some fixed
$c_0>0$ such that
```math
\frac{K_q}{2^{N_q}}
\le
2^{-c_0q}
\tag{R6-M7.6}
```
for all sufficiently large q. Consequently
```math
\boxed{\Gamma_q\longrightarrow \infty.}
\tag{R6-M7.7}
```

Also $\alpha_0$ is irrational, so the irrational rotation
${q\alpha_0}$ is dense in ((0,1)). Hence there are arbitrarily large
q with
```math
\theta_q\longrightarrow1
\quad\text{and simultaneously}\quad
\Gamma_q\longrightarrow \infty.
\tag{R6-M7.8}
```

### Consequence 1: every row-excess-separated family pays 1/24

Suppose an unbounded zero family has
```math
\varepsilon \ge E>0
```
eventually. For every fixed q, (R6-M7.3), M7.1 and monotonicity of $F$
give
```math
\liminf c_u
\ge
\frac1{24}
\left(
\theta_q-\frac{F(E)}{\Gamma_q}
\right).
\tag{R6-M7.9}
```
Take q through the sequence in M7.8. Then
```math
\boxed{
\liminf_{u\to \infty}\frac{\mathcal C}{u}
\ge
\frac1{24}.
}
\tag{R6-M7.10}
```

In particular every nonclosest positive row has $\varepsilon>1$, so any
unbounded zero family confined to nonclosest rows must satisfy
```math
\boxed{
\liminf_{u\to \infty}\frac{\mathcal C}{u}
\ge
\frac1{24}
=
0.041666\ldots .
}
\tag{R6-M7.11}
```
This strictly supersedes the q=3 coefficient in R6-M5.

### Consequence 2: below 1/24, the row excess must collapse to zero

The same statement gives a sharper dichotomy. If an unbounded zero family
satisfies
```math
\limsup_{u\to \infty}\frac{\mathcal C}{u}
<
\frac1{24},
\tag{R6-M7.12}
```
then
```math
\boxed{
\varepsilon_{n,u}\longrightarrow0.
}
\tag{R6-M7.13}
```
Indeed, otherwise some subsequence has
$\varepsilon \ge E>0$; applying M7.10 to that subsequence contradicts
M7.12.

Thus the resistant low-linear-deficit branch is much narrower than merely
the closest row:
```math
\boxed{
\mathcal C/u<1/24-\delta
\quad \Longrightarrow \quad
n=\lceil u\lambda_3\rceil
 \text{eventually and}\lceil u\lambda_3\rceil-u\lambda_3\to0.
}
\tag{R6-M7.14}
```

### Strongest-prior comparison

Canonical RR-R29.9 gives a positive universal linear deficit floor on all
sufficiently large zero rows, including the closest row. M7 is not a
replacement for that theorem. Its new information is the **row-sensitive
dichotomy**:

- unless the positive row excess collapses to zero, the normalized deficit
  density is at least $1/24$;
- any family below that threshold is forced into an increasingly sharp
  one-sided Diophantine neighborhood of the closest row.

RABT5-M20--M24 obtained closest-row compression only under q=3/R20 activation
and (o(u)) deficit. M7 removes both assumptions and upgrades the conclusion
to $\varepsilon\to0$ throughout the entire fixed-margin strip below
$1/24$.

No repository result located in the targeted CR07/canonical source check
states this $1/24$ row-sensitive dichotomy. This is a repository novelty
claim only, not an external-literature claim.

## RABT6 checkpoint after M7

The direct-arithmetic route now has a nontrivial full-domain split:
```math
\boxed{
\text{hypothetical unbounded zero family}
\Longrightarrow
\left[
\liminf \mathcal C/u\ge1/24
\right]
 \text{or}\left[
\varepsilon_{n,u}\to0
\right]
}
\tag{R6-CP1}
```
in the precise subsequential sense of M7.

This is substantially stronger than the initial singleton-cut target and is
not dominated by RR-R29.9, because it adds row localization and a much larger
deficit threshold away from $\varepsilon=0$.

**R6-D4.** Attack the singular complement $\varepsilon\to0$. The preferred
next transfer is full-$D$/Diophantine: combine
```math
D=3^u(2^\varepsilon-1)
```
with M6's growing-q exact state cylinders and the continuation's neutral
failure/root constraints. A useful result must either $i$ produce a lower
bound on $\varepsilon$ incompatible with M7.13 on a fixed-margin
low-deficit branch, or (ii) force an additional resource cost as
$\varepsilon\to0$. If neither fires, construct the exact closest-row
near-resonant relaxation and preserve it as the resistant carrier.

**Review request.** Priority independent audit of M6.5--M6.13 and the
quantifier passage M7.2--M7.10. In particular, check that exact physical
((q+1))-gap patterns really fix both CRT classes and that the
$q\to \infty$ optimization is used only after the $u\to \infty$ fixed-q
limit.

Provisional assessment: R6-M6/M7 **N3 / E3 / A3 / B4-potential** pending
independent review.


## RABT6/01 return checkpoint

**Returned leading claim.** R6-M6/M7 replaces the inherited R5-D26
square-root/singleton-cut target. Subject to independent review, the direct
mixed-prime route now proves the asymptotic dichotomy
```math
\liminf \mathcal C/u\ge1/24
\quad\text{or}\quad
\varepsilon_{n,u}\to0,
```
with the second branch forced whenever
$\limsup \mathcal C/u<1/24$.

**Established local/method-limit content retained.**

- R6-C1: singleton component telescoping is reconstructive by itself.
- R6-P1/P2: a deep matched payer forces the next temporal coefficient shallow
  and locks its normalized ternary unit to the actual source unit.
- R6-R1: OTTR6-H14/H15 rederive correctly, but their (u/log u) generic
  consequence is asymptotically prior-dominated by canonical RR-R29.9.

**Changed picture.** The meaningful direct-arithmetic complement is no longer
(o(u)) or square-root deficit. The low-linear-deficit branch below $1/24$
is driven into the singular closest-row regime
$\varepsilon\to0$; the other branch pays at least $u/24$ normalized
deficit asymptotically whenever row excess stays separated from zero.

**Remaining proof debt.** M6/M7 are author candidate proofs. Independent
review should focus on:

1. the fixed-pattern two-class CRT count in M6.7--M6.12;
2. the physical-pattern count $2K_{q,r}$;
3. the order of quantifiers in M7: $q$ is fixed first, $u\to \infty$
   second, and only afterward is the sequence of fixed $q$'s optimized;
4. the entropy proof that $\Gamma_q\to \infty$.

**Next action R6-D4.** If M7 survives audit, attack the singular
$\varepsilon\to0$ branch with full-$D$, continued-fraction/first-hit, or
neutral-failure information. A direct continuation should not spend further
effort optimizing fixed-q cardinality constants: $1/24$ is the natural
limit of the present two-endpoint/$N_+<12\mathcal C$ charging scheme.

No research computation was used as mathematical evidence in RABT6/01.
