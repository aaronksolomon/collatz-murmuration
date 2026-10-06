# OTTER12 independent audit: bidirectional binary run propagation

Private noncoauthor analytic audit of the root's proposed sharpening of
PUMA12-P12-RUN1. No identity claim, remote write, numerical experiment,
enumeration, or additional growth variation was undertaken.

## Source and disposition

Input: local `otter-peer-puma6.md`, PUMA12/06, whose stated source cutoff is
`3f85c38cb65cde3f2044dbb9f5d9efc1571a12c5`. This receipt uses its
P12-RUN.1--.7 statements and verifies the run-shell and height calculations
below. The parent supplied the proposed bidirectional consequence for
independent audit. This is not an exhaustive priority search.

**Accepted:** the reverse recurrence, distance-to-anchor height bound,
individual run bounds, exact even/odd sums, universal run-count inequality,
and the all-`u>=10^6` conclusion `r>=19`.

**Necessary index guard:** write `lambda_0=lambda_r=0` separately. The
strict height inequality applies to `1<=i<=r-1`; at the anchor its right
side is zero and the height equals zero. The strict run caps do apply to
every `i=0,...,r-1`.

The conclusion concerns one actual nontrivial positive odd-integer binary
cycle and its least odd period. It is not asserted for arbitrary rational
cycles, whose dyadic valuations do not by themselves provide these real
integer-state lower bounds.

## 1. Accepted input on one cycle

Write the maximal cyclic exponent runs as


```math
1^{B_i}2^{C_i},\qquad i\in\mathbb Z/r\mathbb Z,
\qquad B_i,C_i\ge1.
```


Here r counts runs of each symbol, so there are `2r` maximal runs in total
and `u=sum_i(B_i+C_i)`. Let the canonical legal height satisfy


```math
g_t=e_t-1=a_t+L_t-L_{t+1},\qquad
a_t\in\{0,1\},\qquad L_t\ge0.
```


Height is nondecreasing along a one-run and nonincreasing along a two-run.
A phase of height zero therefore gives a start of a maximal one-run of
height zero: move to the start of its one-run if it is on a one-run, or
to the end of its two-run otherwise. Index this boundary by zero and put


```math
\lambda_i=L(\text{start of }1^{B_i}),\quad
\mu_i=L(\text{start of }2^{C_i}),\quad
\lambda_0=\lambda_r=0.
```


Consequently


```math
0\le\mu_i-\lambda_i\le B_i,
\qquad
0\le\mu_i-\lambda_{i+1}\le C_i.
\tag{P1}
```


Import the TRA-S135 same-cycle window
`0<X_t<2^(L_t+1)M`, and write `K=log_2(M+1)>0`.

The exact run shells used by PUMA are correct. Across a maximal one-run,
`X_exit+1=(3/2)^B(X_start+1)`, and its exit has outgoing exponent two,
so `v2(X_exit+1)=1`. Thus `v2(X_start+1)=B+1`. Across a maximal two-run,
`X_exit-1=(3/4)^C(X_start-1)`; the exit has exponent one, so
`v2(X_exit-1)=1` and `v2(X_start-1)=2C+1`.

All states in this nontrivial integer cycle exceed one. The positive
integer lower bounds from these valuations, combined with the TRA window,
therefore give


```math
\boxed{B_i<\lambda_i+K,
\qquad C_i<\frac{\mu_i+K}{2}.}
\tag{P2}
```


This verifies the input caps at the precise scope used by the proposal.

## 2. Forward and reverse propagation from the same anchor

The one-run inequality in (P1) and its cap in (P2) give


```math
\mu_i\le\lambda_i+B_i<2\lambda_i+K.
```


Since `lambda_(i+1)<=mu_i`,


```math
\lambda_{i+1}<2\lambda_i+K.
\tag{P3}
```


For the reverse direction, use the two-run decrease in (P1):


```math
\mu_i-\lambda_{i+1}
\le C_i<\frac{\mu_i+K}{2}.
```


Rearranging gives `mu_i<2 lambda_(i+1)+K`. Since `lambda_i<=mu_i`,


```math
\boxed{\lambda_i<2\lambda_{i+1}+K.}
\tag{P4}
```


There is no assumption of symmetry of the actual dynamics here; the
reverse inequality comes from the distinct two-run shell cap.

For `1<=i<=r-1`, induction in each direction from
`lambda_0=lambda_r=0` gives


```math
\lambda_i<(2^i-1)K,
\qquad
\lambda_i<(2^{r-i}-1)K.
```


Let `d_i=min(i,r-i)`. Then


```math
\boxed{\lambda_i<(2^{d_i}-1)K\quad(1\le i\le r-1),}
\tag{P5}
```


with `lambda_0=0` retained separately. Also
`C_i<(mu_i+K)/2<lambda_i+K`, and (P2) gives the same cap for `B_i`.
Thus for every run pair, including the anchor,


```math
\boxed{B_i<2^{d_i}K,\qquad C_i<2^{d_i}K.}
\tag{P6}
```


For `i=0` this follows directly from `lambda_0=0`, not from an invalid
strict zero-height inequality. If `r=1`, (P5) has an empty index set and
(P6) remains valid.

## 3. Exact sums and the resulting run-count bound

Summing (P6) on the same cycle gives


```math
u<2K S_r,\qquad
S_r:=\sum_{i=0}^{r-1}2^{\min(i,r-i)}.
\tag{P7}
```


For `r=2k`, the middle distance k occurs once and every distance from
one to `k-1` occurs twice. For `r=2k+1`, every positive distance through
k occurs twice. Hence


```math
\boxed{
S_{2k}=3\cdot2^k-3\quad(k\ge1),\qquad
S_{2k+1}=4\cdot2^k-3\quad(k\ge0).}
\tag{P8}
```


These exact formulas agree with the proposal, including the cases
`r=1` and `r=2`. In both parity cases,


```math
S_r\le3(2^{r/2}-1).
```


The even case is equality; the odd case uses `4<3 sqrt(2)`. Since K is
positive, (P7) implies


```math
\boxed{u<6K(2^{r/2}-1),
\qquad
r>2\log_2\!\left(1+\frac{u}{6K}\right).}
\tag{P9}
```


All strict signs are justified by the strict run caps. No disjoint
resource or pair-energy addition is involved: the run pairs themselves
partition the period.

## 4. The stated onset `r>=19`

The imported TRA bound and the binary fact `n<2u` imply


```math
M<\frac{1000}{3}u(2u)^{13.3}.
```


The source's convenient relaxation is valid:


```math
K<14.3\log_2u+23=:F(u).
\tag{P10}
```


For example, with `A=(1000/3)2^13.3`, one has `A+1<2^23`, and for
`u>=1`, `A u^14.3+1<2^23 u^14.3`. This proves (P10) without evaluating
a real logarithm numerically.

Suppose `r<=18`. Equation (P9) gives


```math
u<6K(2^9-1)=3066K<3066F(u).
\tag{P11}
```


The function `u/F(u)` is increasing for `u>=10^6`, since its derivative
has the sign of `F(u)-14.3/ln(2)>0`. At the onset,
`10^6<2^20`, so


```math
F(10^6)<14.3\cdot20+23=309,
\qquad
3066\cdot309=947394<10^6.
```


Thus `u>3066F(u)` throughout this onset domain, contradicting (P11).
Therefore


```math
\boxed{u\ge10^6\quad\Longrightarrow\quad r\ge19.}
\tag{P12}
```


Equivalently, such a target has at least thirty-eight alternating maximal
runs. This verification uses elementary inequalities and exact arithmetic,
not a new computation or scan.

## 5. Prior and scope disposition

Credit the exact run shells, canonical zero-boundary selector, TRA window,
and forward propagation to PUMA12/06 P12-RUN1 and its cited prerequisites.
The inspected source propagates only forward and derives
`u<2K(2^r-1)` and `r>=11` at this onset. The accepted OTTER sharpening
uses the already available two-run cap to propagate backward from the
same zero boundary; its consequence is (P8)--(P12). This is a strict
improvement over that inspected one-direction bound, not a claim of
exhaustive repository or external novelty.

The result is binary. It does not control the full arbitrary exponent
alphabet, produce an MR inversion, force denominator one in a rational
cycle, or settle the common hard problem. It is compatible with the
previously accepted FR zero-inversion transfer: its heights can vary, and
it requires many runs rather than a dyadic-order defect.

**Independent audit state: accepted at the displayed scope; complete.**
