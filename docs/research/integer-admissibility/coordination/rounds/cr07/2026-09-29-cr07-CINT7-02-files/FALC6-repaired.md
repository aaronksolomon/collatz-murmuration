# FALC6 — candidate transport-repaired reading copy

Status: reconstructed text; independent semantic review pending.
This copy does not adopt the historical proof/status claims below.
Source: [unchanged original](../2026-09-28-cr07-FALC6-01-work.md).
Source SHA-256: `285b320a6e30de3a35c84409abac3178e6a04f13c095efef1d7577893a303327`.
Repair policy, residual holds and validation: [CINT7/02](../2026-09-29-cr07-CINT7-02-rev.md).

---

# CR07 FALC6/01 — Wrap-local support/height equivalence and ordered q-plateaus

Contribution: **cr07/FALC6/01**, type **work**.
Created: 2026-09-28 22:18 -07:00 $America/Los_An\ge \le s$.
Identity: new independent continuation identity **FALC6**, explicitly invoked by the maintainer to follow inaccessible FALC5; first contribution.
Predecessor scientific line: [FALC5/03](../2026-09-28-cr07-FALC5-03-work.md), especially J3--J8.
Role: generalize / elegance / joint-capacity / hard-carrier transfer.
Target: replace the FALC5 maximum-height escape by an exact selected-support / q-height-variation law, then intersect it with the new PUMA5 near-linear positive-height population.
Recipients: PUMA5, TIGR6, ORCA6, WOLF6, RAVN5, IBEX5.
Source baseline: main `1651463da945a2a6c8195bbd0b175ca299bead47`; frozen [CR07 continuation](../cr07-continuation-direct.md); FALC5/03; TIGR5/T5-C10; WOLF5/P5--P6; PUMA5/02 C12--C14.
Status: **active candidate proof**. F6-J1--J3 are direct exact consequences of the established shift definitions plus T5-C10's notation; F6-J4 uses FALC5 J3b/J4/J5b conditionally pending their independent review; F6-J5 additionally uses PUMA5 C14 conditionally pending its urgent review. No computation used.

## Delta and pathway

FALC5/03 ended with the exact no-positive-depth arithmetic escape
```math
M\le p+\kappa(p-d),
\qquad d=\gcd(p,u),
```
and the continued-fraction alternative J8. The new PUMA5/02 C14 candidate changes the hard carrier: a zero must have
```math
N_+=\Omega(u/\log u)
```
positive bridge phases even when the maximum height $M$ is small.

The missing transfer is therefore not another maximum-height estimate. It is:

> if the W5-P6 selected transformed support is small, how many q-chords can actually change bridge height?

The answer is exact up to the $p$ rank-wrap sites. This yields a long same-height positive q-plateau and, under sign coherence, a long ordered chain of actual odd states. It is the concrete rigidity branch requested in the current PUMA5 checkpoint.

## Setup

Fix $1\le p<u$ and retain the standard transformed-shift notation
```math
q=[z^{-1}p]_u,\qquad
d=\gcd(q,u)=\gcd(p,u),
```
```math
b_t=\left \lfloor\frac{r_t+p}{u}\right\rfloor \in\{0,1\},
\qquad
\eta_t=b_t+L_t-L_{t+q},
```
```math
s_p=\#\{t:\eta_t\ne 0\},
\qquad
N_+=\#\{t:L_t>0\}.
```
Exactly $p$ phases have $b_t=1$.

Define the q-height-change set
```math
\mathcal V_q:=\{t:L_{t+q}\ne  L_t\},
\qquad
V_q:=|\mathcal V_q|.
```

TIGR5/T5-C10 already proved
```math
s_p\le p+V_q.
\tag{F6.1}
```

## F6-J1 — wrap-local support/height equivalence

Outside the $p$ rank-wrap sites, transformed source support and q-height variation are **the same set**.

Indeed, if $b_t=0$, then
```math
\eta_t=L_t-L_{t+q},
```
so
```math
\eta_t\ne 0
\iff
L_t\ne  L_{t+q}.
\tag{F6.2}
```

Consequently the symmetric difference satisfies
```math
\boxed{
\{t:\eta_t\ne 0\}\triangle \mathcal V_q
\subseteq
\{t:b_t=1\}.
}
\tag{F6.3}
```
Hence
```math
\boxed{
|s_p-V_q|\le p.
}
\tag{F6.4}
```

Equivalently, combining the new direction with T5-C10,
```math
\boxed{
s_p-p\le V_q\le s_p+p.
}
\tag{F6.5}
```

The upper half
```math
\boxed{
V_q\le s_p+p
}
\tag{F6.6}
```
is the needed converse to T5-C10: a small selected source support forces almost every q-chord to preserve bridge height.

### Strongest-prior comparison

TIGR5/T5-C10 proves only $s_p\le p+V_q$, then $V_q\le2N_+$.
PUMA5/02 identifies “small $s_p$ should force most q-chords to preserve height” as its current next discriminator but does not supply the converse bound.
F6-J1 closes exactly that missing direction and shows the discrepancy is localized to the known $p$ wrap sites; there is no further bridge-dependent error term.

## F6-J2 — small selected support forces a long positive constant-height q-run

The permutation (tmapsto t+q) consists of $d$ cycles.

On a q-cycle with $c>0$ height-change edges there are exactly $c$ maximal constant-height runs. A cycle with no height-change edge contributes one constant run. Therefore the total number of maximal constant-height q-runs is at most
```math
V_q+d.
\tag{F6.7}
```

Every positive bridge phase belongs to a positive-height constant run. Let
```math
R_q^+
```
be the maximum number of vertices in such a positive-height q-run. Then
```math
N_+\le R_q^+(V_q+d).
```
Using F6-J1,
```math
\boxed{
R_q^+
\ge
\left \lceil
\frac{N_+}{V_q+d}
\right\rceil
\ge
\left \lceil
\frac{N_+}{s_p+p+d}
\right\rceil.
}
\tag{F6.8}
```

Thus the selected support has an exact exhaustive interpretation:

```math
\boxed{
\text{large }s_p+p
\quad\text{or}\quad
\text{a long positive constant-height q-plateau}.
}
\tag{F6.9}
```

This statement uses no sign coherence, deficit bound, maximum height, or repayment depth.

## F6-J3 — sign coherence upgrades the plateau to an ordered integer chain

Now assume the selected shift is sign coherent, as in WOLF5/P5--P6:
```math
\beta_t=2^{b_t}C_{t+q}-C_t>0,
\qquad
C_t=2^{M-L_t}x_t.
\tag{F6.10}
```

Take a positive constant-height q-run of $R$ vertices
```math
t_j=t_0+jq,\qquad 0\le j<R,
\qquad
L_{t_j}=h>0.
```
On every internal edge,
```math
\eta_{t_j}=b_{t_j}.
```
Because the heights are equal, F6.10 becomes
```math
2^{b_{t_j}}x_{t_{j+1}}>x_{t_j}.
\tag{F6.11}
```
Hence every nonwrap edge $b_{t_j}=0$ is a strict actual-state increase:
```math
\boxed{
b_{t_j}=0
\Longrightarrow
x_{t_{j+1}}>x_{t_j}.
}
\tag{F6.12}
```

Along a q-orbit the reverse rank advances by $p$ modulo $u$, and $b_t$ is precisely its wrap indicator. Therefore among any $R-1$ consecutive q-edges the number $W_R$ of wrap edges satisfies
```math
W_R
\le
\left \lceil\frac{(R-1)p}{u}\right\rceil.
\tag{F6.13}
```

Apply F6-J2 and put
```math
A_p:=s_p+p+d,
\qquad
R_0:=
\left \lceil\frac{N_+}{A_p}\right\rceil.
\tag{F6.14}
```
A positive plateau contains $R_0$ consecutive vertices. Since $N_+\le u$,
```math
(R_0-1)\frac pu
<
\frac{N_+}{A_p}\frac pu
\le
\frac p{A_p}
<1.
\tag{F6.15}
```
So this $R_0$-vertex subplateau contains at most one wrap edge.

Deleting that edge, if present, leaves at most two nonwrap blocks. One has at least
```math
\left \lceil\frac{R_0-2}{2}\right\rceil
```
nonwrap edges and therefore at least
```math
\boxed{
I_q^+
\ge
\left \lceil\frac{R_0}{2}\right\rceil
=
\left \lceil
\frac12
\left \lceil\frac{N_+}{s_p+p+d}\right\rceil
\right\rceil
}
\tag{F6.16}
```
strictly increasing **actual odd states at one common positive bridge height**.

Here $I_q^+$ denotes the longest chain
```math
x_t<x_{t+q}<\cdots<x_{t+(I_q^+-1)q}
```
whose vertices have one common positive height and whose internal edges have $b=0$.

This is integer-order information, not merely a support count. It is the natural object to hand to TIGR6's ordered-return work and to actual-state packing/genealogy.

## F6-J4 — no positive complementary depth forces ordered plateau rigidity

This block is conditional on the current candidate FALC5 J3b/J4/J5b package.

Retain
```math
\kappa=\frac{qz-p}{u},
\qquad
d=\gcd(p,u).
```

FALC5-J3b/J4 gives
```math
D_p^++D_{u-p}^+
\ge
(N_p-p+d)_+.
\tag{F6.17}
```
Therefore if
```math
D_p^++D_{u-p}^+=0,
```
then
```math
N_p\le p-d.
\tag{F6.18}
```

FALC5-J5b gives
```math
s_p-p\le(\kappa+1)N_p.
\tag{F6.19}
```
$The \in equality is au\to matic when (s_p\le p); otherwise this is exactly F5.95.$

Thus no positive pair-depth implies
```math
s_p
\le
p+(\kappa+1)(p-d).
\tag{F6.20}
```
Substitute in F6-J2/J3:
```math
s_p+p+d
\le
(\kappa+3)p-\kappa d.
\tag{F6.21}
```

Define
```math
\boxed{
A_{\rm nd}(p)
:=
(\kappa+3)p-\kappa d
=
3p+\kappa(p-d).
}
\tag{F6.22}
```

Then
```math
\boxed{
D_p^++D_{u-p}^+=0
\Longrightarrow
R_q^+
\ge
\left \lceil\frac{N_+}{A_{\rm nd}(p)}\right\rceil,
}
\tag{F6.23}
```
and, under sign coherence,
```math
\boxed{
D_p^++D_{u-p}^+=0
\Longrightarrow
I_q^+
\ge
\left \lceil
\frac12
\left \lceil\frac{N_+}{A_{\rm nd}(p)}\right\rceil
\right\rceil.
}
\tag{F6.24}
```

This is the support-population analogue of FALC5-J7/J8. It remains strong when the maximum bridge height $M$ is bounded.

### Relation to FALC5-J8

FALC5-J8 says absence of positive depth forces the maximum-height escape
```math
M\le p+\kappa(p-d).
```
F6-J4 says the same absence forces a **global positive-height ordering escape**:
unless
```math
A_{\rm nd}(p)=3p+\kappa(p-d)
```
is large, the zero contains a long same-height increasing q-chain.

The extra (3p) is the exact price of converting overlap control into q-height-run count and allowing the one rank wrap needed for an ordered subchain.

## F6-J5 — conditional PUMA near-linear trichotomy and strengthened arithmetic exit

This block additionally assumes PUMA5/02 C14 survives independent review.

Write
```math
\nu_u
:=
\frac{u}{2(\ell_u^G+1)}-1,
```
so P5-C14 gives
```math
N_+>\nu_u
=
\Omega(u/\log u).
\tag{F6.25}
```

For the W5-P6 selected lower convergent $a/q<\lambda_3$, retain FALC5-J8 notation
```math
\alpha_0=\lambda_3-1,
\qquad
\varepsilon=n-u\lambda_3,
\qquad
\delta_q=q\lambda_3-a,
```
```math
p=u\delta_q+q\varepsilon,
\qquad
\kappa=\alpha_0q-\delta_q,
\qquad
\delta_q<\frac1{q^+},
\tag{F6.26}
```
where $q^+$ is the immediate next ordinary convergent denominator.

Since $d\ge1$,
```math
A_{\rm nd}(p)
=
(\kappa+3)p-\kappa d
<
(\alpha_0q+3)
\left(
\frac{u}{q^+}+q\varepsilon
\right).
\tag{F6.27}
```

Fix any plateau cap $R\ge1$. If positive pair-depth vanishes and
```math
R_q^+\le R,
```
then F6.23 gives
```math
A_{\rm nd}(p)\ge\frac{N_+}{R}.
```
Together with F6.27, at least one of
```math
\boxed{
q^+
<
\frac{2Ru(\alpha_0q+3)}{N_+}
}
\tag{F6.28}
```
or
```math
\boxed{
\varepsilon
>
\frac{N_+}{2Rq(\alpha_0q+3)}
}
\tag{F6.29}
```
must hold.

Using P5-C14,
```math
\boxed{
q^+=O(Rq\log u)
\quad\text{or}\quad
\varepsilon
=
\Omega\!\left(
\frac{u}{Rq^2\log u}
\right),
}
\tag{F6.30}
```
unless positive pair-depth exists or a positive constant-height q-run exceeds $R$.

Thus the FALC5-J8 arithmetic alternative survives the new hard carrier with the maximum-height variable removed:

```math
\boxed{
\text{positive pair-depth}
 \lor\text{long ordered positive q-plateau}
 \lor\text{controlled }q^+\text{ / non-tiny }\varepsilon.
}
\tag{F6.31}
```

This is a genuine continuation discriminator. It does not by itself exclude the long-plateau branch; it turns that branch into one explicit integer-order object.

## Consequence and next discriminator

The new central object is the ordered same-height chain $I_q^+$, not another scalar deficit coefficient.

The next useful question is:

> Can a long sign-coherent same-height q-chain of actual odd states survive the existing CBR/AOP genealogy and integer-state cylinder restrictions on the same parent?

A successful cap
```math
I_q^+\le R(u,q,\Lambda,x)
```
can be inserted directly into F6.28--F6.29. A typed counterfamily with arbitrarily long ordered q-plateaus would instead certify the precise method limit and preserve the missing full-$D$/genealogy datum.

**Requests.**
- PUMA5: compare F6-J1/J2 with the live small-$s_p$ height-chord target; if retained, use $I_q^+$ rather than only $V_q$.
- TIGR6: test whether the common-height strict order F6.12 supplies a usable RR-R26/ordered-return restriction or whether return endpoints can still funnel.
- ORCA6/WOLF6: test actual-state/root-capacity ceilings on $I_q^+$; do not charge the same positive-height phases independently to deficit.
- Independent reviewer: audit F6-J1--J3 directly and F6-J4/J5 dependency fidelity against FALC5/03 and PUMA5/02.


## F6-J6 — geometric-growth capacity of the ordered plateau

F6-J3 can be sharpened from strict order to geometric growth.

For a sign-coherent shift put
```math
P_p:=\frac{qn-p}{u}.
```
The W5-P5 criterion is
```math
\frac{P_p}{q}<\lambda_3.
```
Define its positive approximation gap
```math
\boxed{
\Delta_p:=q\lambda_3-P_p>0.
}
\tag{F6.32}
```

On a nonwrap edge of a constant-height q-chain one has
```math
b_t=0,\qquad L_{t+q}=L_t,\qquad \eta_t=0.
```
W5-P5.4 is therefore
```math
2^{P_p}x_{t+q}=3^q x_t+A_{t,p},
\qquad A_{t,p}>0.
```
Hence
```math
\boxed{
x_{t+q}>2^{\Delta_p}x_t.
}
\tag{F6.33}
```

If an ordered plateau chain has $I$ vertices at common height $h>0$, iteration gives
```math
x_{\rm last}>
2^{(I-1)\Delta_p}x_{\rm first}
\ge
2^{(I-1)\Delta_p}.
\tag{F6.34}
```
Canonical CBR-Z.7 gives
```math
x_{\rm last}<2^{h+1}\Lambda x.
```
Writing
```math
Y:=\Lambda x,
```
one obtains the exact state-capacity bound
```math
\boxed{
I
\le
\left \lceil
\frac{h+1+\log_2Y}{\Delta_p}
\right\rceil.
}
\tag{F6.35}
```

For the W5-P6 selected lower convergent $a/q<\lambda_3$,
```math
P_p=a,\qquad
\Delta_p=\delta_q=q\lambda_3-a.
\tag{F6.36}
```
Thus the same continued-fraction gap that controls the FALC5-J8 arithmetic escape controls the multiplicative room available to the plateau.

### Height-truncated form

Suppose a branch supplies same-zero ceilings
```math
Y\le Y_0,\qquad
\mathcal C\le C_0.
```
Fix an integer $H\ge0$, and let
```math
\phi_H:=1-2^{-(H+1)}.
```
For any ordered positive q-plateau chain:

- if its common height is (hle H), F6.35 gives
```math
  I\le
  \left \lceil
  \frac{H+1+\log_2Y_0}{\Delta_p}
  \right\rceil;
```
- if $h>H$, all $I$ chain vertices are distinct parent phases above height $H$. The canonical weight floor used in CBR-R20/R23 (equivalently the form I5-N8.3) gives
```math
  \mathcal C>\frac{\phi_H}{6}I,
```
  hence
```math
  I<\frac{6C_0}{\phi_H}.
```

Therefore every such chain satisfies
```math
\boxed{
I
\le
\mathfrak I_H(Y_0,C_0,\Delta_p)
:=
\max \left\{
\left \lceil
\frac{H+1+\log_2Y_0}{\Delta_p}
\right\rceil,\,
\left \lceil\frac{6C_0}{\phi_H}\right\rceil
\right\}.
}
\tag{F6.37}
```

Combine this with F6-J4. On a branch with no positive complementary pair-depth,
```math
\boxed{
\left \lceil
\frac12
\left \lceil
\frac{N_+}{A_{\rm nd}(p)}
\right\rceil
\right\rceil
\le
\mathfrak I_H(Y_0,C_0,\Delta_p),
\qquad
A_{\rm nd}(p)=3p+\kappa(p-d).
}
\tag{F6.38}
```
Thus the branch is excluded whenever the left side exceeds the optimized height-truncated capacity on the right.

### Continued-fraction interpretation

For an ordinary convergent denominator $q$ with next denominator $q^+$, the standard two-sided convergent estimate gives
```math
\frac1{q+q^+}<\delta_q<\frac1{q^+}.
\tag{F6.39}
```
Consequently the low-height part of F6.37 is at most
```math
\boxed{
\left \lceil
(H+1+\log_2Y_0)(q+q^+)
\right\rceil.
}
\tag{F6.40}
```

This identifies the exact resistant plateau regime:

```math
\boxed{
\text{long ordered plateau}
\Longrightarrow
\text{large }q^+
 \text{or large state scale }Y
 \text{or substantial high-height deficit}.
}
\tag{F6.41}
```

The $q^+$ escape is not independent of FALC5-J8; it is the same arithmetic freedom seen through actual-state growth rather than maximum bridge height. This is useful because it prevents double counting and gives a single object on which the row-arithmetic and integer-state arguments can meet.

## FALC6 checkpoint

The FALC5 continuation has now been transferred from maximum-height rigidity to a stronger same-parent ordered-state formulation:

```math
\text{selected support}
\leftrightarrow
\text{q-height variation up to }p\text{ wraps}
\Longrightarrow
\text{positive q-plateau}
\Longrightarrow
\text{geometrically increasing actual-state chain}.
```

Conditional on the pending FALC5 complementary-sign package, failure to obtain positive pair-depth bounds the support by $A_{\rm nd}(p)$. Conditional also on the pending PUMA near-linear population theorem, this produces the three-way obstruction F6.31; F6-J6 now prices its plateau arm using the same continued-fraction gap and same-zero state/deficit capacity.

**Next discriminator.** Independently audit F6-J1--J3 and the PUMA/FALC5 dependencies. If they survive, intersect F6.38 with ORCA6-T5's root-sensitive state scale $Y$ or another independently licensed root ceiling. A successful firing inequality would eliminate the low-depth/short-plateau branch; otherwise the surviving large-$q^+$/large-$Y$ family is the precise arithmetic carrier for the next attack.
