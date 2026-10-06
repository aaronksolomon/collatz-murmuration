# Complete periodic R1 false admission and missing second-step compatibility

Date: 2026-09-26. Status: Canonical; proved results, with certificate support as identified below.
Primary source: LYNX2 CW1–CW3. Independent semantic and exact-certificate review: HAWK2/08; final source/prior review: REX1/02.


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

## RR-R52.1 — a complete periodic false admission of frozen R1

**Status: Computer-assisted proved.**

On
```math
(n,u,z)=(65,41,24),\qquad
D=2^{65}-3^{41},
\tag{RR-R52.1-eq1}
```
there is a CR03-R1 record with
```math
H=2,\quad g=2,\quad R=3,\quad
(c_0,c_1,c_2)=(2,25,14),
\tag{RR-R52.1-eq2}
```
```math
O=\{1,3,11\},\qquad
A=\{0,1,2,3,4,11,12,40\}.
\tag{RR-R52.1-eq3}
```

The observation policy is the original all-rise selector with
$\ell=2$, $K=9$, $M=3$ and observed factors $W_t=11$.
The original heights on $A$ in order are $(0,0,1,1,2,1,2,1)$.
Define, for $0\le t\le40$,
```math
L_t^{(k)}=
\begin{cases}
0,&t=0,1,\\
2,&4\le t\le3+k\ \text{or}\ 12\le t\le25-k,\\
1,&\text{otherwise},
\end{cases}
\qquad L_{41}^{(k)}=0.
\tag{RR-R52.1a}
```

Its entire deterministic carrier consists of exactly seven legal profiles $L^{(k)}$, $1\le k\le7$. The two nonincreasing height-two plateaus have counts $k$ and $14-k$, so the fixed histogram gives completeness analytically.

All other intervals are fixed between equal-height original anchors; thus no additional profiles are omitted.

At root
```math
x=383
\tag{RR-R52.1-eq5}
```
the positive distribution on profiles $k=2,4,6$
```math
(\pi_2,\pi_4,\pi_6)
=
\frac{(48911658584,85136678725,60229486179)}
{194277823488}
\tag{RR-R52.1-eq6}
```
has mean numerator $383D$ and one periodic Green response with original tuple
```math
(383,575,863,1295,1943,1039,1559,1021)
\tag{RR-R52.1-eq7}
```
at phases $0,1,2,3,4,11,12,40$.

**Proof.** Original SUC at phase 4 removes $k=1$; PRE at phase 11
removes $k=7$. On the remaining five profiles, the only variable
original transfers are $3\to11$ and $11\to40$. With endpoint states
$r,s$ and heights $b,a$, define
```math
P=3^{q-p}2^{2-b},\quad Q=2^{m_q-m_p+2-a},\quad
C_{p,q}(L)=\sum_{i=p}^{q-1}2^{m_i-m_p}3^{q-1-i}2^{2-L_i}.
\tag{RR-R52.1b}
```
Their demanded means $Qs-Pr$ are $29986$ and $1079051446563014$.
For $k=2,4,6$ the innovation pairs are
$(36178,1035724522552886)$,
$(30130,1075220061257270)$ and
$(24754,1119652542299702)$; the displayed weights meet both demands.
The other transfers are fixed, including $8\cdot383=3\cdot1021+1$.
The cyclic multiplier is not one, so the periodic response is unique.
The finite certificate cited below checks the remaining clause evaluations
and the seven deterministic residues exactly.

Every frozen R0/R1 clause passes simultaneously:

- exact same-record legal-source hull and histogram;
- PS root window and boundary pins;
- distinct positive odd-unit original states;
- actual observed cylinders and both injections;
- original PRE and one-generation SUC with joint support;
- metadata/root-loss/old scalar gates;
- G1/G17/G18 profile screens.

The specialized G25 table is inapplicable because $g=2$.

However each of the seven deterministic profiles has
```math
\rho(L^{(k)})\not\equiv0\pmod D.
\tag{RR-R52.1-eq9}
```
Thus the complete record contains no deterministic zero at any root while frozen R1 admits a periodic common source at root 383.

This is a false admission of the relaxation, not a Collatz cycle.

## RR-R52.2 — same-tuple source freedom

**Status: Proved.**

The five jointly screened profiles $k=2,\ldots,6$ admit two independent signed affine response relations. For any
```math
0<\epsilon,\eta\le1/100
\tag{RR-R52.2-eq1}
```
the weights
```math
p_3=\epsilon,\qquad p_5=\eta,
\tag{RR-R52.2-eq2}
```
```math
p_2=\pi_2-\frac{132\epsilon+72\eta}{119},
\quad
p_4=\pi_4+\frac{5(\epsilon+\eta)}7,
\quad
p_6=\pi_6-\frac{72\epsilon+132\eta}{119}
\tag{RR-R52.2-eq3}
```
remain positive, sum to one, and preserve the same root and complete original tuple.

Successive source differences among $k=2,\ldots,6$ occur on four disjoint coordinate pairs and are linearly independent. Hence the admitted source set contains a genuine two-dimensional same-tuple family.

This is compatible with RR-R48's count-rank bounds: low count-exchange rank need not imply source atomicity or low affine source dimension.

## RR-R52.3 — the explicit missing second-step compatibility

**Status: Proved.**

Frozen R1 propagates only one OddNext generation from each original anchor. In the witness above, original anchor $4$ has
```math
X_4=1943,\qquad h_4=2.
\tag{RR-R52.3-eq1}
```
R1's first successor is
```math
2915@2.
\tag{RR-R52.3-eq2}
```
A genuine second step requires
```math
h_6
=
2+1+a_5-\nu_2(3\cdot2915+1)
=3>H.
\tag{RR-R52.3-eq3}
```
The same defect occurs after original anchor 12.

More generally, on a genuine zero with global maximum $H$, an original anchor at height $H$ with
```math
(a_t,a_{t+1})=(0,1),\qquad x_t\equiv7\pmod8
\tag{RR-R52.3-eq4}
```
cannot occur: the first two odd valuations are both one and the second predicted height is $H+1$.

Therefore the following diagnostic refinement is zero-sound: from every original tuple compute two successive OddNext heights and require them to remain in $[0,H]$. It is repeated known DX-R24 arithmetic, not a new transition law.

At the displayed record/root the original tuple is fixed, so this second-step cap rejects every R1 witness there, not merely the displayed source mixture.

## Verification support

**Compute Support.** The exact obligation is simultaneous satisfaction of
all frozen R0/R1 clauses at the displayed record/root and nonzero residues
for all seven deterministic profiles. Durable certificate:
[LYNX2 full clause derivation](../../../coordination/rounds/cr05/2026-09-26-cr05-LYNX2-02-files/results/periodic-r1-witness.md);
[independent HAWK2 certificate and review](../../../coordination/rounds/cr05/2026-09-26-cr05-HAWK2-08-rev.md).


HAWK2/08 independently reconstructed the complete carrier and every frozen R1 clause without using LYNX2's discovery implementation. Deterministic numerator residues and the second-step failures were independently regenerated.

The finite H<=1 rejection on the same row from LA1–LA4 remains useful supporting calibration but is deliberately not allocated another standing result ID in this integration.

## Scope

RR-R52 proves that frozen R1 is not exact, identifies genuine periodic same-tuple fractional freedom, and exposes one concrete zero-necessary compatibility omitted by the model. It does not prove depth two sufficient on arbitrary rows/heights, reject every root of the displayed record by that cap, or supply any positive integer cycle.

## Source map

[REX1 final verification and pruning](../../../coordination/rounds/cr05/2026-09-26-cr05-REX1-02-rev.md).
CW1–CW3 source proof blob: `f7cd0fed175530a480414495e513a20a9063095a`.
Canonical draft intake: `8af14818`. No frozen comparator was changed.
