# Carry-55 Transfer: Compute Outcome Report

Date: 2026-09-09. Status: both phases complete; supporting probe outcomes.

The canonical-ceiling audit finds a baseline-only slack interval for every
tested rank and known tail throughout the positive-$D$ slope interval.
The targeted physical panel has no component survivors: only three hidden
histories occur, and all fail the required component weight. These are
separate conditional-ceiling and finite-realization statements.

## Definitions And Imported Tail Data

A binary word records shortcut parity in temporal order, with
$T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. For zero-based
one positions $\operatorname{OnePos}_i(H)$,

```math
\rho(H)=\sum_{i=0}^{|H|_1-1}
2^{\operatorname{OnePos}_i(H)}3^{|H|_1-1-i},\qquad
T_H(x)=\frac{3^{|H|_1}x+\rho(H)}{2^{|H|}}.
```

A complete row has length $n$, weight $u$, $z=n-u$,
$D=2^n-3^u$, and $\lambda_3=\log_2 3$. Its canonical orientation requires
$n|w_{[0,t)}|_1-ut\ge0$ for every prefix length $t$.
The full cycle-facing zero condition remains $D\mid\rho(w)$.

Use $H_k^-=(101)^k1001100$. The imported carry-55 tails end in one and obey

```math
|H_{\mathrm{tail},m}|_1=m,\qquad
\rho(H_{\mathrm{tail},m})=7\cdot3^m-2^{m-3}.
```

| $m$ | $H_{\mathrm{tail},m}$ | Minimal length | Minimum slack $\ell_0$ |
|---:|---|---:|---:|
| 5 | $1000110101$ | 10 | 8 |
| 14 | $10110110110011110001011$ | 23 | 12 |
| 15 | $101101101101001110101011$ | 24 | 12 |
| 146 | $(101)^{47}10H_{\mathrm{def}}$ | 223 | 80 |

Here $H_{\mathrm{def}}$ is the following length-80, weight-51 word, with
$\rho(H_{\mathrm{def}})=5\cdot3^{51}-1$:

```text
01110111100111110111011110110011111111110010011110000100101111010011001101010101
```

The imported carry-55 head lift gives the replacement in Phase 1 with
one excursion (one contiguous interval of unequal prefix weights).
It does not supply canonical or critical-window admission. The additional
Phase 2 length $m=197$ is the first member of the proved all-slack failure
family $m=5+192j$, $j\ge1$: no carry-55 tail exists there. That theorem is
an input to panel selection, not an inference from this finite computation.
In Phase 2, $\operatorname{Surp}\in\{0,1\}$ is the excess component weight
above its first critical prefix weight.

## Phase 1: Canonical Transfer Across Known Tails

**Supporting probe outcome; exact template-ceiling domain.** Use the
known tails at $m\in\{5,14,15,146\}$, defined above, and every $2\le k\le32$. Let
$\ell_0=\operatorname{TailLen}_m+3-m$, $N_*=3k+7+m$, $U=2k+3+m$.
Compare, for every integer $\ell\ge\ell_0$,

```math
W=H_k^-1^m0^\ell,\qquad
\widetilde W=0^6(101)^{k-2}1001101111
H_{\mathrm{tail},m}0^{\ell-\ell_0}.
```

Define $\operatorname{Need}_H(x)=
\max(0,\max_i(\operatorname{OnePos}_i(H)-xi))$, with zero-based
one ordinals, and the exact integer canonical thresholds

```math
\ell_H(x):=\max\{\ell_0,
\lceil xU-N_*+\operatorname{Need}_H(x)\rceil\},\qquad
\Delta\ell(x):=\ell_{\widetilde W}(x)-\ell_W(x).
```

Conditional on an already canonical compatible prefix and complete row
with $x=n/u$, a word passes the canonical ceiling exactly when
$\ell\ge\ell_H(x)$. The baseline-only range is therefore
$\ell_W(x)\le\ell<\ell_{\widetilde W}(x)$.

All 124 pairs were completed over $3/2\le x\le2$, with 552 affine
envelope pieces and 11208 exact integer-threshold cells, counting open
intervals and singleton endpoints separately. All 8786 cells intersecting
$\lambda_3<x<2$ have $\Delta\ell(x)>0$. The attained extra-slack
values on this positive-D slope interval are

| $m$ | $\ell_0$ | Ranks | Attained $\Delta\ell$ |
|---:|---:|---:|---|
| 5 | 8 | $2\le k\le32$ | $1,2,3,4,5,6$ |
| 14 | 12 | $2\le k\le32$ | $2,3,4,5,6,7$ |
| 15 | 12 | $2\le k\le32$ | $3,4,5,6,7$ |
| 146 | 80 | $2\le k\le32$ | $5,6,7$ |

Throughout the audited ranks and $\lambda_3<x<2$, the complete saved
envelopes agree with

```math
\operatorname{Need}_W(x)
=\max\{2-x,\ 3k+7-(2k+3)x\}
\qquad(m\in\{5,14,15,146\}),
```

and, for each $m\in\{14,15,146\}$,

```math
\operatorname{Need}_{\widetilde W}(x)
=\begin{cases}
9-x,&k=2,\\
\max\{8-x,\ 3k+3-(2k-3)x\},&3\le k\le32.
\end{cases}
```

Thus the new tails contribute no additional active ceiling facet on the
positive-D slope interval; the displayed replacement-head constraints
give its whole envelope there. For $m=5$, the envelope instead is

```math
\operatorname{Need}_{\widetilde W}(x)=
\begin{cases}
\max\{9-x,25-11x\},&k=2,\\
\max\{8-x,3k+3-(2k-3)x,3k+19-(2k+7)x\},&3\le k\le32.
\end{cases}
```

All 124
pairs retain strict incoming order, one excursion and numerator difference
$441\cdot3^U$. None of these slope/slack cells asserts an attainable row
or prefix, a positive-integer critical/window history, a full retained
carrier or closing-entrance equality. No rank beyond 32 or other tail is
covered. This is an exact conditional ceiling gap, not a physical
counterexample to canonical transfer from actual surviving histories.

## Phase 2: Physical Feasibility On A Targeted Row Panel

**Supporting probe outcome; complete on the selected finite panel.** For
each $5\le n\le2048$, select the two largest eligible coprime weights
$n/2<u<n$, $D=2^n-3^u>1$, or all if fewer exist. This gives 4067 rows;
other weights are not covered. Use every $2\le k\le32$,
$m\in\{5,14,15,146,197\}$ and $\operatorname{Surp}\in\{0,1\}$.
The baseline is $H_k^-1^m0^\ell$.

For the four successful lengths, use the preceding section's exact
thresholds at $x=n/u$ and the distinct slacks

```math
\{\ell_0,\ell_W,\ell_{\widetilde W}-1,
\ell_{\widetilde W},\ell_{\widetilde W}+1\}.
```

For $m=197$, compute the same baseline threshold with minimum slack one
and use the distinct slacks
$\{1,5,12,80,96,128,\ell_W,\ell_W+1,\ell_W+7\}$.
Set $U=2k+m+3$, $N=3k+7+m+\ell$, $q=n-N$,
$A=u-U-\operatorname{Surp}$,
$L=n+u-\lfloor\log_2D\rfloor$ and
$V=\lfloor2^{n-u}(3^u-2^u)/D\rfloor$.
Type admission requires $A\ge1$ and some
$q_0\in\{L-A,L+1-A\}$ with $q_0\ge A$ and
$q\ge q_0+\operatorname{Surp}$.

On every typed context enumerate all positive integers $b,j$ satisfying

```math
3^{2k+2}j-2^{m+5}b=1,\qquad
x_*=(3^{m+1}b-1)/2^\ell\in\mathbb Z_{>0},\qquad
6\cdot9^k j-10\le V,\quad3^{m+1}b-1\le V.
```

These are exactly the integral hidden histories obeying the hidden-state
window. Replay the forced length-$q$ component from $x_*$, requiring
weight $u-U$ and a first critical prefix of weight $A$ within $Q$.
Here the first critical prefix is the shortest prefix whose length plus
weight is at least $L$. Require every component state to lie in $[1,V]$
and its exit to be congruent modulo $3^{\operatorname{Surp}}$ to the
hidden entrance $2^{3k+2}j-7$. Baseline canonicality and the selected bypass
are downstream predicates; neither is used to count a component failure.

Of 1260770 base contexts, 1201875 fail the type gate even at minimum
slack. The remaining contexts generate 412207 distinct selected-slack
tests, of which 95292 fail the type-length gate. The exact remainder is

| $m$ | Typed contexts | Nonempty progressions | Hidden-window histories | Component survivors |
|---:|---:|---:|---:|---:|
| 5 | 12437 | 3 | 3 | 0 |
| 14 | 16276 | 0 | 0 | 0 |
| 15 | 17200 | 0 | 0 | 0 |
| 146 | 67812 | 0 | 0 | 0 |
| 197 | 203190 | 0 | 0 | 0 |
| **Total** | **316915** | **3** | **3** | **0** |

All three histories have

```math
(n,u,k,m,\operatorname{Surp},b,j)=(65,41,4,5,1,495977,8601),
\qquad \ell\in\{8,9,10\}.
```

Their hidden entrance is 140918777, their terminals are respectively
$1412372,706186,353093$, and each forced component has weight 19
instead of the required 25. Thus every history first fails component
weight; no canonical-bypass test is reached.

For empty progressions, let $b_{\mathrm{first}}$ be the first positive
CRT-compatible parameter and $b_{\max}^{\mathrm{joint}}$ its joint
peak-bound upper limit. The largest
$\max(0,b_{\max}^{\mathrm{joint}})/b_{\mathrm{first}}$ among the typed
empty contexts for $m=146$ and $m=197$ occurs respectively at

```math
\begin{array}{c|c|r}
m&(n,u,k,\ell,\operatorname{Surp})&b_{\max}^{\mathrm{joint}}\\\hline
146&(661,417,28,80,1)&41111\\
197&(848,535,32,1,0)&17
\end{array}
```

with respective first parameters

```math
\begin{aligned}
b_{\mathrm{first},146}&=156086816631435657361242224236991487177944900862547,\\
b_{\mathrm{first},197}&=2389980816669962308661157877475.
\end{aligned}
```

This ratio is only a descriptive comparison of empty intervals. There
is no component failure-rate measurement for $m=14,15,146,197$, because
no histories reach replay there. The panel produces no canonical transfer
witness, physical counterexample or realized carry-55 failure-length
baseline. It excludes this relaxed component realization only on the
specified rows, ranks, suffix lengths and selected slacks; other row
weights, larger ranks and unselected slacks remain unexamined. No full
retained-observation prior or proper-carrier assertion follows.
