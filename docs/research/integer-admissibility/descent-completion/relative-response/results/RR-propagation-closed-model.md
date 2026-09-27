# Propagation-closed periodic corridor fiber — PCF-R0

Date: 2026-09-26. Status: Canonical comparator definition and imported-proved soundness; no theorem ID.
Source: ORCA3/01 Entry 10, independently reviewed in cr05f1/REX1/01.


This file follows the [results standard](../../../../results-file-standard.md).

## Common Result Context

The domain and all original mean/root/tuple gates are those of the
[frozen CR03-R1 comparator](RR-screened-carrier-model.md), importing
[CR03-R0](RR-saturated-carrier-model.md) unchanged. Work on the positive
coprime core: $n>u>0$, $\gcd(n,u)=1$, $D=2^n-3^u>0$,
$m_t=\lfloor nt/u\rfloor$, $a_t=m_{t+1}-m_t-1$.
A record $\theta$ fixes the legal height profiles $L$, maximum $H$, histogram,
original rises and anchors $A$, and terminal stratum. One distribution on
complete profiles supplies $y_t=\mathbb E\,2^{-L_t}$ and the periodic response
$2^{1+a_t}v_{t+1}=3v_t+y_t$. At a support-pinned height $h_t$ write
$X_t=2^{h_t}v_t$; integrality is required at original anchors and
must be certified before propagation at any other phase. The root is $x=v_0$;
$\rho(L)$ denotes the deterministic numerator, so a deterministic zero at
root $x$ means $\rho(L)=Dx$. No support atom inherits the mean root.

The propagation semantics are fixed in the definition below.

## Domain and depth one

Fix one positive-rise frozen CR03-R1 record $\theta$, candidate root $x$ and supplied complete original tuple $x_A$. The mechanical singleton remains inherited.

Let
```math
\mathcal C^{[1]}(\theta,x,x_A)
=
\mathscr C_\theta^{\rm scr}(x,x_A)
\tag{PCF-R0.1}
```
be the literal R1 support carrier. Saturate the seed set as described below without filtering the depth-one carrier.
Let $I_1$ contain every original anchor and every frozen-R1 one-generation successor position, each with its common support-pinned height and actual mean integer state.

Every frozen R0 mean/root/tuple/source clause and every R1 per-profile global screen remains imposed.

## One propagation round

Suppose phase $t\in I_k$ has common support height $h$ and certified positive odd-unit integer state $X$. Put
```math
e=\nu_2(3X+1),\qquad
h'=h+1+a_t-e,\qquad
X'=(3X+1)/2^e.
\tag{PCF-R0.2}
```
If $h'\notin[0,H]$, reject. Otherwise retain only profiles with
```math
L_{t+1}=h',
\tag{PCF-R0.3}
```
and certify $t+1$ with state $X'$. Coincident predictions must agree.

Before and after these successor steps, saturate every corridor whose complete legal height profile is carrier-fixed and whose two endpoints are already certified integers. The RR-R49 two-ended denominator argument makes every interior normalized state an actual positive odd unit. Saturation certifies positions but does not independently change the carrier.
All states refer to the SAME candidate mean response. A support restriction
means testing membership in the convex hull of the restricted carrier at that
same mean, not renormalizing a distribution and silently changing its root or tuple.
A contradictory certified state, height, or empty carrier rejects.

Applying all current certified bases simultaneously gives $\mathcal C^{[k+1]}$ and $I_{k+1}$.

Define
```math
\mathscr R^{[k]}(\theta,x)
=
\left\{
y\in\mathscr R^{\rm CR03-R0}(\theta,x):
y\in\operatorname{conv}
\{2^{-L}:L\in\mathcal C^{[k]}(\theta,x,x_A(y))\}
\right\}.
\tag{PCF-R0.4}
```

## Fundamental properties

```math
\mathscr R^{[1]}=\mathscr R^{\rm CR03-R1},
\qquad
\mathscr R^{[1]}\supseteq\mathscr R^{[2]}\supseteq\cdots.
\tag{PCF-R0.5}
```

Every genuine zero survives every depth by its point mass: each propagated state/height is its actual OddNext continuation, and every saturated corridor is its actual fixed corridor.

If every temporal phase becomes certified/support-pinned, the nonempty carrier has one complete height profile $L$; the source is $2^{-L}$, and periodic root compatibility is exactly
```math
\rho(L)=Dx.
\tag{PCF-R0.6}
```
Thus full propagation coverage determinizes into an actual zero.

## Resource interpretation

At every depth, split the surviving non-rising portions into primitive blocks at certified fixed positions. Local block states retain exact innovations and additive per-profile resources: histogram counts, change count and DX-R17 effective-height counts. The complete carrier is the finite set of local block tuples whose total resource vector passes the frozen R1 profile screens and local terminal restrictions.

This resource representation is part of PCF-R0; independent expected-resource marginals are only an outer relaxation.

## Scope

PCF-R0 uses only forward OddNext propagation from already certified same-mean integer states plus fixed-corridor saturation. It adds no backward generation, new observation, arbitrary PRE iteration, basin gate or atom-specific root. It claims no universal finite depth, row exclusion or converse from nonemptiness to a zero.

## Source map

[ORCA3 PCF-R0, Entry 10](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-ORCA3-01-work.md#entry-10--pcf-r0-shared-object-receipt);
[REX1 independent verification](../../../coordination/rounds/cr05f1/2026-09-26-cr05f1-REX1-01-rev.md).
The properties are proved in [RR-R53](RR-propagation-cycle-core-results.md).
Canonical draft intake: `8af14818`.
