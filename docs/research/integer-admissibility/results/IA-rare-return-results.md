# Integer admissibility — rare returns and local mechanicality

Date: 2026-10-07. Status: canonical, audited finite and conditional asymptotic
results. This file follows the [results standard](../../results-file-standard.md).
Codes IARR-R1–R5 are globally scoped; all auxiliary notation below is local.

The source is the IBEX12 rare-return chain, independently reviewed in
[HERON12/14](../coordination/rounds/cr12/2026-10-07-cr12-HERON12-14-rev.md).
[CPR1/01](../coordination/rounds/cr12/2026-10-07-cr12-CPR1-01-int.md)
records consolidation and arithmetic verification. No single-row exclusion is
an input.

## Common Result Context

Let $(X_t)_{t\in\mathbb Z/u\mathbb Z}$ be one positive odd integer cycle of
least odd period $u$, with positive integer exponents $e_t$:

~~~math
2^{e_t}X_{t+1}=3X_t+1,\quad
n=\sum_{t<u}e_t,\quad X_t>K=2^{71}.
\tag{IARR-C1}
~~~

Indices are lifted cyclically when an interval crosses the root. The canonical
root need not be the numerical minimum. No exponent-alphabet gcd assumption
is imposed. Define the fixed shell

~~~math
\alpha=\log_2 3,\quad P=10439860591,\quad Q=6586818670,\quad
\gamma=P-Q\alpha,\quad
\eta_*=\gamma-Q\log_2(1+1/(3K)).
\tag{IARR-C2}
~~~

The certified logarithm/approximant premises in
[CB-R5–R6](../../cycle-bounds/cycle-bounds-results.md#cb-r5--exact-approximant-certificate)
give

~~~math
0<\eta_*<\gamma<1/1025,\qquad Q<2^{33}.
\tag{IARR-C3}
~~~

The bound $X_t>K$ is the retained verified-basin hypothesis. Summing the
logarithmic recurrence yields
$n/u=\alpha+u^{-1}\sum_t\log_2(1+1/(3X_t))<2$.
Least period implies distinct states at distinct phases.

The other imported theorem is
[CC-R11](../../cycle-bounds/cycle-bounds-results.md#cc-r11--explicit-two-log-denominator-lower-bound):
for positive integers $N,U$ with $N\ln2-U\ln3>0$,

~~~math
N\ln2-U\ln3>
\exp[-13.3(0.46057+\ln U)].
\tag{IARR-C4}
~~~

These premises remain fixed across every family in IARR-R5.

## IARR-R1 — literal rare-event count and return bounds

**Status: Proved conditional** on the common context.
**Bound Result.** Put

~~~math
\delta_t=\log_2(1+1/(3X_t)),\quad
\eta_t=\gamma-Q\delta_t,\quad y_t=\{Q\log_2 X_t\},\quad
c_t=\mathbf1_{\{y_t<\eta_t\}}.
\tag{IARR-R1.1}
~~~

Then

~~~math
y_{t+1}=y_t-\eta_t+c_t,\quad
J:=\sum_{t<u}c_t=Pu-Qn,\quad
\eta_*<J/u<\gamma.
\tag{IARR-R1.2}
~~~

Enumerate the $J$ phases with $c_t=1$ in cyclic order. Every consecutive
rare-return length $\ell$ obeys

~~~math
\frac{1-\gamma}{\gamma}<\ell<
\frac{1+\gamma}{\eta_*}.
\tag{IARR-R1.3}
~~~

**Proof.** Multiplying the logarithmic recurrence by $Q$ gives
$Q\log_2X_{t+1}=Q\log_2X_t+P-Qe_t-\eta_t$.
Since $0<\eta_*<\eta_t<\gamma<1$, fractional parts give the stated binary
carry. Summing around the cycle and using
$\sum_t\delta_t=n-u\alpha$ gives $J=u\gamma-Q(n-u\alpha)=Pu-Qn$.
Averaging $\eta_*<\eta_t<\gamma$ proves the density bounds.

On the interval from one rare phase up to but excluding the next, the sum
of $c_t$ is one and both endpoint $y$ coordinates lie in $[0,\gamma)$.
Thus $1-\gamma<\sum_I\eta_t<1+\gamma$. Bounding the sum above by
$\ell\gamma$ and below by $\ell\eta_*$ proves IARR-R1.3. $\square$

## IARR-R2 — exact-word uniqueness and repeated-return balance

**Status: Proved conditional** on the common context.
**Bound Result.** Set

~~~math
m=\lfloor1/\gamma\rfloor,\qquad \theta=1/\gamma-m.
\tag{IARR-R2.1}
~~~

An exact consecutive rare-return exponent word that occurs at two distinct
rare starts must have length $m$ or $m+1$. These are called critical lengths.
For $1\le r<J$, take $r$ consecutive critical returns and let $B$ be the
number of length-$m+1$ returns. If the complete ordered tuple of exact
return words occurs at two distinct starts, then

~~~math
|B-r\theta|<1,\qquad
B\in\{\lfloor r\theta\rfloor,\lceil r\theta\rceil\}.
\tag{IARR-R2.2}
~~~

**Proof.** An exact exponent word $W$ of length $L$ and total exponent $E$
has, with $E_i$ the sum of its first $i$ exponents,

~~~math
2^EY=3^LX+\rho_W,\quad
\rho_W=\sum_{i=0}^{L-1}2^{E_i}3^{L-1-i},\quad
\Delta_W=\log_2(1+\rho_W/(3^LX)).
\tag{IARR-R2.3}
~~~

Two occurrences on the integer cycle satisfy $2^E\mid X'-X$.
Since $E-E_i\ge L-i$,

~~~math
\frac{\rho_W}{3^L2^E}
\le2^{-L}\bigl(1-(2/3)^L\bigr)<2^{-L}.
\tag{IARR-R2.4}
~~~

For an interval of $r$ consecutive rare returns,
$r-\gamma<\sum_I\eta_t<r+\gamma$, so
$Q\Delta_W>(L-1)\gamma-r$.
If the latter is positive, put
$a_W=((L-1)\gamma-r)/Q>0$. Then every source of this same return tuple lies in

~~~math
0<X<\frac{\rho_W}{3^L(2^{a_W}-1)}.
\tag{IARR-R2.5}
~~~

Apply IARR-C4 with $N=(L-1)P-r$ and $U=(L-1)Q$.
They are positive integers because $N-U\alpha=Qa_W>0$.
Using $\ln2<1$, $\ln2>1/2$, $Q<2^{33}$ and
$13.3(0.46057)<9(56/81)<9\ln2$ gives

~~~math
\frac1{2^{a_W}-1}<\frac2{a_W}
<2^{482}L^{13.3}<2^L\qquad(L\ge1024).
\tag{IARR-R2.6}
~~~

For the final inequality, its logarithmic margin at $L=1024$ is
$1024-482-133=409>0$, and the derivative of
$L-13.3\log_2 L$ is positive there and thereafter.
IARR-R1.3 and $\gamma<1/1025$ ensure $L>1024$.
Consequently IARR-R2.5 has width less than $2^E$; it cannot contain two
distinct integer sources separated by a multiple of $2^E$.

For a single return, repetition therefore implies $(L-1)\gamma<1$,
where equality is excluded by irrationality of $\gamma$.
Together with $L>1/\gamma-1$, this leaves exactly $m,m+1$.

For $r$ critical returns, $L=rm+B$ and

~~~math
\gamma(B-r\theta-1)<Q\Delta_W<
\gamma(B-r\theta+1).
\tag{IARR-R2.7}
~~~

Positivity of $\Delta_W$ forces $B-r\theta>-1$. If $B-r\theta>1$,
the preceding source-window argument forbids repetition. Equality at $1$
is excluded by irrationality of $\theta$. This proves IARR-R2.2.
Overlapping windows and root crossings preserve these identities; distinct
starts have distinct sources by least period. $\square$

**Compute Support.** The fixed shell and exponential constants are checked by
[CPR1's fixed-certificate record](../coordination/rounds/cr12/2026-10-07-cr12-CPR1-01-files/run.md).
The general inequality in IARR-R2.6 is proved above, not sampled numerically.

**Discussion.** This is a restriction on repeated exact words. It does not
assert that every return is critical or that all critical words are equal.

## IARR-R3 — finite repetition threshold at fixed return scale

**Status: Proved conditional** on the common context.
**Bound Result.** For each fixed integer $r\ge1$, define

~~~math
T_r=\left\lceil4r/\eta_*\right\rceil,\qquad N_r=2^{T_r}-1.
\tag{IARR-R3.1}
~~~

Then

~~~math
J>2(N_r^r+rN_r)
\Longrightarrow
\text{two distinct all-critical $r$-windows share the same exact return tuple}.
\tag{IARR-R3.2}
~~~

Their long-return count satisfies IARR-R2.2.

**Proof.** Call a return light if its exponent mass is at most $T_r$.
The total exponent mass is $n<2u<2J/\eta_*$, so fewer than $J/(2r)$
returns are heavy. Positive integer compositions of mass at most $T_r$
number $N_r$; hence there are at most $N_r$ exact light words.
Each light noncritical word occurs at most once by IARR-R2.
Thus fewer than $J/(2r)+N_r$ rare positions are heavy or noncritical.
Each such position belongs to $r$ cyclic $r$-windows. More than
$J/2-rN_r$ windows are all-light and all-critical, and at most $N_r^r$
exact tuples occur. The displayed threshold gives repetition by pigeonhole
and also ensures $J>r$. $\square$

**Discussion.** The onset depends on $r$. This is not a uniform assertion for
growing windows in one finite cycle.

## IARR-R4 — exact second-level carry and closure identity

**Status: Proved conditional** on the common context.
At rare phase $t_j$ let
$z_j=y_{t_j}/\gamma\in[0,1)$, let $\ell_j$ be its return length and
$b_j=\ell_j-m\ge0$. Define

~~~math
\xi_j=\frac Q\gamma
\log_2\left(1+\frac{\rho_j}{3^{\ell_j}X_{t_j}}\right)>0.
\tag{IARR-R4.1}
~~~

Then

~~~math
z_{j+1}=z_j+\theta-b_j+\xi_j,\qquad
b_j=\lfloor z_j+\theta+\xi_j\rfloor,
\quad
\sum_jb_j=J\theta+\frac Q\gamma(n-u\alpha).
\tag{IARR-R4.2}
~~~

**Proof.** The rare-shell endpoint equation is
$y_{t_{j+1}}-y_{t_j}=1-\ell_j\gamma+Q\Delta_j$.
Divide by $\gamma$ and substitute $\ell_j=m+b_j$.
The floor identity follows from $z_{j+1}\in[0,1)$.
Finally $\sum_jb_j=u-mJ$ and $J=Pu-Qn$ imply
$u-J/\gamma=(Q/\gamma)(n-u\alpha)$. $\square$

**Discussion.** This is one renormalization of the same cycle closure
identity. The correction is positive for every return, including noncritical
returns, and is not a second resource.

## IARR-R5 — conditional asymptotic local mechanicality

**Status: Proved conditional.**
**Bound Result.** Fix the shell and basin in the common context and assume a
hypothetical sequence of such cycles with $u_k\to\infty$.
Then $J_k\to\infty$. For each fixed integer $R\ge1$, a proportion $1-o(1)$
of the cyclic length-$R$ blocks of the second-level sequence $b_j$ belongs
to the at most $R+1$ mechanical factors

~~~math
b_i=\lfloor x+(i+1)\theta\rfloor-\lfloor x+i\theta\rfloor,
\qquad x\in[0,1).
\tag{IARR-R5.1}
~~~

Moreover

~~~math
\frac1{J_k}\sum_jb_j\longrightarrow\theta,\quad
\frac{n_k-u_k\alpha}{J_k}\longrightarrow0,\quad
\frac{n_k}{u_k}\longrightarrow\alpha,\quad
\frac{J_k}{u_k}\longrightarrow\gamma,\quad
\frac1{J_k}\sum_j\xi_j\longrightarrow0.
\tag{IARR-R5.2}
~~~

For every fixed $\varepsilon>0$,
$J_k^{-1}\#\{j:\xi_j\ge\varepsilon\}\to0$.

**Proof.** Fix an exponent-mass cutoff $T\ge1$ and put $N_T=2^T-1$.
Heavy returns have proportion less than $2/(\eta_*T)$.
At most $N_T$ light returns are noncritical, by IARR-R2. Thus

~~~math
\frac{\#\{\text{noncritical returns}\}}J
<\frac2{\eta_*T}+\frac{N_T}J.
\tag{IARR-R5.3}
~~~

For fixed $r$ with $J>r$, at most $r$ windows meet each heavy or
noncritical return. On the remaining windows, an unbalanced exact critical
tuple occurs at most once, and at most $N_T^r$ tuples are available. Therefore

~~~math
\frac{\#\{\text{unbalanced length-$r$ windows}\}}J
<
\frac{2r}{\eta_*T}+\frac{rN_T+N_T^r}J.
\tag{IARR-R5.4}
~~~

First let $k\to\infty$ at fixed $r,T$, then let $T\to\infty$.
Every fixed-$r$ unbalanced-window density tends to zero.

IARR-R1 bounds every $b_j$ by one fixed finite constant. If
$H_k=\sum_jb_j$, cyclic averaging of length-$r$ window sums gives mean
$rH_k/J_k$. Balanced windows have discrepancy less than one; the bounded
$b_j$ control the vanishing fraction of other windows. Hence
$\limsup_k|H_k/J_k-\theta|\le1/r$ for each fixed $r$.
Allowing this mathematical parameter to be arbitrarily large proves
$H_k/J_k\to\theta$. IARR-R4 then proves all remaining limits in IARR-R5.2.
Positivity of $\xi_j$ and Markov's inequality give its stated tail conclusion.

Fix $R$. The finite union of bad subwindows of lengths $1,\ldots,R$
contaminates density zero of the $R$-blocks. In each remaining block all
subinterval discrepancies from slope $\theta$ are less than one; in
particular its entries are binary. Write $S_k=\sum_{i<k}b_i$ and
$p_k=S_k-k\theta$ for $0\le k\le R$. Then
$\max p_k-\min p_k<1$, and because $p_0=0$,
$[\max p_k,1+\min p_k)$ is a nonempty subinterval of $[0,1)$.
Every $x$ in it has $S_k=\lfloor x+k\theta\rfloor$.
The $R$ distinct threshold points $-k\theta\bmod1$ partition the possible
intercepts into at most $R+1$ factors, proving IARR-R5.1. $\square$

**Discussion.** The limits fix the shell, then fix local scale and mass
cutoff, then take the family limit, then the cutoff limit. There is no
uniform assertion for $R=R_k\to\infty$. Only the average correction tends
to zero; total correction and the arithmetic contribution of the sparse
exceptional positions remain uncontrolled.

## Open boundary

These theorems exclude neither a finite row nor all cycles. They do not
permit deletion of exceptional positions from the exact numerator or
endpoint condition. Local critical-cylinder accommodation remains the
separately scoped IBEX18 I45–I46 control, with HERON's explicit repair.

## Source map

| Canonical result | Source / independent audit |
|---|---|
| IARR-R1 | IBEX11 I27–I28, IBEX12 I31; HERON14 A3-F1 |
| IARR-R2 | IBEX17 I41–I43, IBEX19 I47–I48; HERON14 A3-F2/F5 |
| IARR-R3 | IBEX19 I49; HERON14 A3-F6 |
| IARR-R4 | IBEX18 I44; HERON14 A3-F3 |
| IARR-R5 | IBEX20 I50–I52; HERON14 A3-A1/A2/A3 |

The [independent audit](../coordination/rounds/cr12/2026-10-07-cr12-HERON12-14-rev.md)
pins each exact source blob. CPR1's source baseline is 2171b15c.
