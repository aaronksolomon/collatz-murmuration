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
