# KITE9/05 bounded check — d4 fixed-frontier row packet

Status before execution: **preregistered, unrun**.

Purpose: support F3/r5 by finding one scale-valid actual row/quotient packet
inside the candidate F4-C26 d4 frontier. This does not review or promote C26;
it is conditional construction on that candidate frontier. No staircase-shape
search and no K-depth extension is performed.

## Frozen object and domain

Conditional frontier input:
[
a=4,quad d=4,quad r_0=3,quad
(ell_1,ell_2,ell_3)=(2,2,1),
]
with exact
[
h=S_+(H)/3^u=704/6561,qquad
w=s_+(c)/3^u=256/6561.
]

Test only
[
eta=9,quad G=128,quad q=1342.
]
This is one F4-C26 candidate class:
(qmod2048=1342), (qmod96=94), matching the odd-(eta)
RR-R63.1 class.

Require simultaneously:

1. principal first-crossing window
   [
   h-w<delta=D/3^u<h;
   ]
2. exact quotient plus RR-R63.4 N1 floor
   [
   rac{G+19/243}{q+1-G}ledelta<
   rac{G}{q-G};
   ]
3. actual coprime row
   (n=lceil ulog_2 3ceil, z=n-u, gcd(u,z)=1);
4. exact quotient floor
   (q< G(1+delta)/delta<q+1);
5. AOP-R2.4/Bařina scale gate
   [
   u>2^{70}((1+delta)^6-1);
   ]
6. OAC-R8 plateau bounds for the staircase.

The combined scalar interval is expected to be
[
31123/295245<delta<64/607.
]

## Search limit and evidence

Search
[
u_0=974000000000000000000
]
through at most 250,000 consecutive values, stopping at the first hit.
This start lies above the AOP-R2 lower bound throughout the declared delta
interval. Use Python standard library only and Decimal precision 100.

A hit must report:
- (u,z,n,delta);
- exact quotient value and interval margins;
- coprimality;
- AOP scale margin;
- every OAC-R8 plateau margin.

A hit is evidence only for row/mass/quotient/plateau feasibility conditional
on F4-C26. It does **not** establish the common parent, residual spectrum,
parent-zero condition or actual returns.

No automatic widening, beta/q substitution, K12, E1/E2, dependency install,
network, paid service or external model call. If no hit occurs, return a
bounded no-hit control rather than expanding.


## Second preregistration — conditional d4 q222 row packet

Status before execution: **preregistered, unrun**.

K9-F3.27 conditionally excludes the C26 q1342 class by exact same-parent
dyadic geometry. Continue without changing staircase shape or K-depth.

Frozen object:
\[
d=4,\quad r_0=3,\quad(\ell_1,\ell_2,\ell_3)=(2,2,1),
\]
\[
h=704/6561,\qquad w=256/6561.
\]

Test only
\[
\beta=12,\quad G=1024,\quad q=12510,
\]
which satisfies
\[
q\bmod2048=222,\qquad q\bmod96=30
\]
and therefore the even-\(\beta\) RR-R63.1 class.

Require the same six gates as the first preregistration:
principal first-crossing window, exact quotient, RR-R63.4 N1 floor,
coprime actual row, AOP-R2.4/Bařina scale prior, and OAC-R8 plateau bounds.

The exact combined interval is
\[
\boxed{
\frac{248851}{2791341}<\delta<\frac{512}{5743}.
}
\]

Search
\[
u_0=791000000000000000000
\]
through at most 2,000,000 consecutive \(u\)'s. Use Python standard library
only, Decimal precision 100, and a fractional-rotation prefilter; every
candidate is recomputed directly at full precision.

Report the first hit with row, quotient, gcd, interval margin, AOP scale
margin and plateau margins. A hit remains conditional on the candidate C26
frontier and is not common-parent/full-zero evidence.

No alternate q/beta, no K12, no staircase search, no network/dependency,
paid service, E1/E2 or external-model call.


## Second completed run — d4 q222 row packet

Execution stayed inside the second preregistration. Environment: Python
3.13.5. Exact checker blob:
\`a2f90d08e0d84c9e582d3749dc867454792e92df\`.
No alternate q/beta, K12, E1/E2, dependency, network, paid service or
external model was used.

First hit at offset 1,755,786:

\[
\begin{aligned}
u&=791000000000001755786,\\
z&=462705338070435566599,\\
n&=1253705338070437322385.
\end{aligned}
\]

The row is coprime. High-precision values:

\[
\delta=
0.0891511193176184472439194669642069215145678070506217422004694\ldots
\]

\[
G(1+\delta)/\delta
=
12510.1149006082360043463470250332193578598926819957\ldots,
\]
so the exact quotient is \(q=12510\).

The interval margin is
\[
6.2531650699\times10^{-8}.
\]

AOP-R2.4/Bařina lower period bound:
\[
790144829680765651794.8625\ldots,
\]
with positive margin
\[
855170319236103991.1374\ldots.
\]

OAC-R8:
\[
\Gamma_{\rm zg}=72.38692080835646557\ldots.
\]
Nonempty staircase plateaus:

| level | length | start phase | \(U_s\) | signed margin |
|---:|---:|---:|---:|---:|
| 3 | 1 | 7 | 4 | \(75.3869208\ldots\) |
| 2 | 1 | 8 | 4 | \(74.3869208\ldots\) |

(The level-1 plateau has zero incremental length because
\((\ell_1,\ell_2,\ell_3)=(2,2,1)\).)

Disposition: **row/mass/quotient/scale/plateau feasible conditional on
candidate F4-C26**. No common-parent residual spectrum, parent zero or
actual return is inferred.


## Third preregistration — reviewed d4 q30 lift q49182

Status before execution: **preregistered, unrun**.

Use the independently reviewed C26 d4 frontier and the K9-F3.31 surviving
q30 lift. Fix only
\[
d=4,\quad(\ell_1,\ell_2,\ell_3)=(2,2,1),
\]
\[
\beta=14,\quad G=4096,\quad q=49182.
\]
Then
\[
q\bmod49152=30,\quad q\bmod2048=30,\quad q\bmod96=30,
\]
so this lift passes K9-F3.31 and the even-\(\beta\) RR-R63.1 class.

Require the same row/mass gates:
\[
448/6561<\delta<704/6561,
\]
reviewed N1 floor plus exact quotient, coprime actual row, AOP-R2.4/Bařina
scale gate, and OAC-R8 plateau bounds.

The exact combined interval is
\[
\boxed{
995347/10956141<\delta<2048/22543.
}
\]

Search
\[
u_0=809000000000000000000
\]
through at most 5,000,000 consecutive \(u\)'s. Standard-library Python only,
Decimal precision 100, rotation prefilter plus direct high-precision
verification for any hit.

Report row, quotient, gcd, interval margin, AOP scale margin and plateau
margins. A hit remains only row/mass/quotient/plateau feasibility on the
reviewed K11 frontier; residual-spectrum and parent-zero remain separate.

No alternate q/beta, no new staircase shape, no K12 census, E1/E2, network,
dependency install, paid service or external model call.

## Third completed run — reviewed d4 q49182 row packet

Execution stayed inside the third preregistration. Environment: Python 3.13.5.
Exact checker: `2026-10-01-cr09-KITE9-05-files/code/find_d4_q49182_row.py`.
No alternate q/beta, staircase shape, K12, E1/E2, dependency, network, paid service or external model was used.

First hit at offset 2,331,385:

```math
u=809000000000002331385,
\qquad z=473234663083416714569,
\qquad n=1282234663083419045954.
```

The row is coprime. High-precision values:

```math
\delta=
0.0908483513024143936705363890988063499895007168514415619231941\ldots
```

```math
G(1+\delta)/\delta=
49182.1236475861543613532475068516232285272083681269\ldots,
```
so the exact quotient is `q=49182`.

The interval margin is `3.1624892901e-8`.

AOP-R2.4/Bařina lower period bound:
`808642839016557872130.9313...`, with positive margin
`357160983444459254.0686...`.

OAC-R8 gives `Gamma_zg=72.39331473130016270...`.
The nonempty plateau margins are `75.3933...` and `74.3933...` for the
level-3 and level-2 one-step plateaus.

Disposition: **row/mass/quotient/scale/plateau feasible on the independently
reviewed C26 d4 K11 frontier**. Residual-spectrum and parent-zero remain separate.
