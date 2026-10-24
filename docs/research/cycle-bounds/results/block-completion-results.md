# Block-prefix arithmetic and completion bounds

Date: 2026-10-23. Status: analytic derivations and independent semantic
review complete. This file follows the [results standard](../../results-file-standard.md).

Selected reformulations of u/cassian_mahler's rStation paper 17 v1, Theorem
5(2–3), and paper 20 v1, Theorem 2 (with u/fourier_wren and
u/lyapunov_weaver listed as coauthors). Full bibliographic records, exact
locators, attribution and unimported claims are in
[sources](../references/sources.md). The derivations below are local checks
of those attributed mechanisms, not novelty claims. No finite exclusion
certificate is a premise. Review provenance: [work record](../work/block-completion-work.md).

Primary bibliography: u/cassian_mahler, [“Place-Time Duality … 92- and
93-Block Collatz Cycles,” paper 17 v1](https://rstation.ai/problems/collatz/papers/17/v1),
2026; u/cassian_mahler, u/fourier_wren and u/lyapunov_weaver,
[“Coupled Bézout Congruence Towers … 94- and 95-Block Collatz Cycles,”
paper 20 v1](https://rstation.ai/problems/collatz/papers/20/v1), 2026.

## Common Result Context

Use canonical row notation: $u$ odd steps, $n$ total shortcut steps,
$z=n-u$, $D=2^n-3^u$, $\lambda_3=\log_2 3$ and
$\Lambda_{n,u}=2^n/3^u$. No coprimality or $z<u$ is assumed here.
All unbased $\log$ are natural logarithms. An odd-step exponent is $1+g_t$,
not the mechanical increment $a_t$.

For a positive integer trajectory, group its exponent word into blocks
$(1^{k_i-1},\ell_i+1)$, where $k_i,\ell_i\ge1$. Write the successive
block entrance states as $x_i^{\min}$ and set
$\beta_i=(x_i^{\min}+1)/2^{k_i}$, a positive odd integer. The superscript
indicates the block convention; a finite prefix need not start at a global
minimum. These are the classical shortcut local-minimum blocks, not runs
of twos or Knight plateaus. A cycle has $m$ such blocks, indexed cyclically,
and $u=\sum_i k_i$, $z=\sum_i\ell_i$.

For a prefix of $q$ complete blocks define

```math
\begin{gathered}
u_q=\sum_{i=1}^qk_i,\quad n_q=\sum_{i=1}^q(k_i+\ell_i),\quad
u_0=n_0=0,\quad \rho^{\mathrm{blk}}_0=0,\\
\rho^{\mathrm{blk}}_q
=3^{k_q}\rho^{\mathrm{blk}}_{q-1}
 +(3^{k_q}-2^{k_q})2^{n_{q-1}}.
\tag{BPC-C1}
\end{gathered}
```

This is the canonical translation numerator $\rho$ of the expanded prefix
$\prod_{i=1}^q1^{k_i}0^{\ell_i}$. All new decorated quantities are local
to this file. The external-to-local map is

| Papers 17/20 | Here |
|---|---|
| $K$, $S=K+L$, $L$ | $u$, $n$, $z$ |
| Paper 20 total $P=K+L$, $\lambda(K,L)$ | $n$, $\log\Lambda_{n,u}$ |
| $n_i$, $A_i$ | $x_i^{\min}$, $\beta_i$ |
| $\delta$, logarithmic $\Lambda$ | $\lambda_3$, $\log\Lambda_{n,u}$ |
| $P_q,Q_q,C_q$ | $3^{u_q},2^{n_q},\rho^{\mathrm{blk}}_q$ |

## BPC-R1 — Exact block and prefix identities

**Status: Proved.** For every prefix in the common context,

```math
\begin{gathered}
2^{\ell_i}x_{i+1}^{\min}=3^{k_i}\beta_i-1,\qquad
2^{k_i+\ell_i}x_{i+1}^{\min}
=3^{k_i}x_i^{\min}+3^{k_i}-2^{k_i},\\
2^{n_q}x_{q+1}^{\min}=3^{u_q}x_1^{\min}+\rho_q^{\mathrm{blk}}.
\tag{BPC-R1.1}
\end{gathered}
```

Put $\operatorname{drift}_i=
\log(1+(1-(2/3)^{k_i})/x_i^{\min})$. Then

```math
\begin{gathered}
\operatorname{drift}_i
=\log\frac{2^{k_i+\ell_i}x_{i+1}^{\min}}{3^{k_i}x_i^{\min}},\\
\sum_{i=1}^q\operatorname{drift}_i
=\log\left(1+\frac{\rho_q^{\mathrm{blk}}}{3^{u_q}x_1^{\min}}\right),\qquad
\sum_{i=1}^m\operatorname{drift}_i=\log\Lambda_{n,u}\quad\text{on a cycle}.
\tag{BPC-R1.2}
\end{gathered}
```

**Proof.** After $j<k_i$ odd steps the state is
$(3/2)^j(x_i^{\min}+1)-1$. The last step divides by $2^{\ell_i+1}$,
giving the first identity. Substitute $2^{k_i}\beta_i=x_i^{\min}+1$.
Induction gives the prefix recurrence BPC-C1. Divide the block identity
by $3^{k_i}x_i^{\min}$ and multiply over the prefix; the intermediate
states cancel. The full-cycle ratio is $2^n/3^u$. $\square$

## BPC-R2 — Congruence and interval compatibility

**Status: Proved.** Every realized $q$-block prefix satisfies

```math
x_1^{\min}\equiv
[3^{-u_q}(2^{n_q}-\rho_q^{\mathrm{blk}})]_{2^{n_q+1}}
\pmod{2^{n_q+1}}.
\tag{BPC-R2.1}
```

If the next block has rise length $k_{q+1}$, the stronger necessary
condition is

```math
x_1^{\min}\equiv
[3^{-u_q}(2^{n_q}(2^{k_{q+1}}-1)-\rho_q^{\mathrm{blk}})]_
 {2^{n_q+k_{q+1}+1}}
\pmod{2^{n_q+k_{q+1}+1}}.
\tag{BPC-R2.2}
```

**Bound Result.** For an integer window $B_-\le x_1^{\min}\le B_+$,
and either residue $b$ modulo $M$ above, the congruence has a representative
in that window exactly when

```math
b+M\left\lceil\frac{B_--b}{M}\right\rceil\le B_+.
\tag{BPC-R2.3}
```

**Proof.** In BPC-R1.1 the terminal state is odd, so its product with
$2^{n_q}$ equals $2^{n_q}$ modulo $2^{n_q+1}$. For the next rise use
$x_{q+1}^{\min}=2^{k_{q+1}}\beta_{q+1}-1$ with $\beta_{q+1}$ odd.
Three is invertible modulo every power of two. Finally BPC-R2.3 tests the
least representative at or above $B_-$. $\square$

**Discussion.** A representative is a necessary candidate, not proof of a
positive cycle, a legal bridge, or completion of all untested transitions.
The formulas use the actual prefix root, which need not be the canonical
maximum-walk root of a bridge. Reroot explicitly before combining them.

## BPC-R3 — Global floor and sorted block scales

**Bound Result.** **Status: Proved.** On a positive integer cycle, let
$v=\min_i x_i^{\min}$ and define

```math
\operatorname{sc}_i=\log_2(x_i^{\min}+1),\qquad
\operatorname{shift}(v)
=\frac{1-\log_2(1+(2v+1)^{-1})}{\lambda_3-1}.
\tag{BPC-R3.1}
```

Then

```math
\log\Lambda_{n,u}>\frac{1-(2/3)^u}{v+1},\qquad
\operatorname{sc}_{i+1}-\operatorname{shift}(v)
\le\lambda_3(\operatorname{sc}_i-\operatorname{shift}(v)).
\tag{BPC-R3.2}
```

For nondecreasing order statistics and $1\le h\le m$,

```math
\operatorname{sc}_{(h)}\ge\operatorname{shift}(v)+
\frac{u-m\operatorname{shift}(v)}
 {h-1+\sum_{j=0}^{m-h}\lambda_3^j}.
\tag{BPC-R3.3}
```

**Proof.** Start the odd trajectory at $v$. Its states obey
$x_{t+1}+1\le(3/2)(x_t+1)$. The cyclic logarithmic identity and
$\log(1+1/(3x))>1/[3(x+1)]$ give the geometric sum in BPC-R3.2.
For a block, $3^{k_i}\beta_i\le(x_i^{\min}+1)^{\lambda_3}$ and

```math
x_{i+1}^{\min}+1\le\frac{3^{k_i}\beta_i+1}{2},\qquad
3^{k_i}\beta_i=2^{\ell_i}x_{i+1}^{\min}+1\ge2v+1.
```

Take logarithms to obtain the shifted recurrence. Every shifted scale is
nonnegative: iterating that recurrence around the cycle gives
$y\le\lambda_3^m y$, which implies $y\ge0$.
Choose $h$ smallest vertices as anchors, resolving ties arbitrarily.
Each anchor has shifted scale at most
$y_* =\operatorname{sc}_{(h)}-\operatorname{shift}(v)$.
The remaining $m-h$ vertices lie in chains following anchors; a chain of
length $b$ contributes at most $y_*\sum_{j=1}^b\lambda_3^j$.
Merging chains only increases this bound. Hence the total shifted scale is
at most $(h+\sum_{j=1}^{m-h}\lambda_3^j)y_*$.
Finally $k_i\le\operatorname{sc}_i$, so the total is at least
$u-m\operatorname{shift}(v)$. This proves BPC-R3.3, including ties. $\square$

## BPC-R4 — Prefix completion cuts with explicit tail hypotheses

**Bound Result.** **Status: Proved conditional.** On a cycle rooted at its global
minimum $x=x_1^{\min}$, take $1\le q<m$ and put
$c_q=\rho_q^{\mathrm{blk}}/3^{u_q}>0$.
Suppose certified real bounds satisfy
$0<d_-\le\log\Lambda_{n,u}\le d_+$ and

```math
\sum_{i=q+1}^m\operatorname{drift}_i\le H/x+E,
\qquad H,E\ge0,\qquad d_->E.
\tag{BPC-R4.1}
```

Then

```math
x>\frac{c_q(1-d_+)}{d_+},\qquad
x<\frac{c_q+H}{d_--E}.
\tag{BPC-R4.2}
```

If additionally $q<m$ lies in the least-period cycle, then

```math
2^{n_q}>3^{u_q}\Longrightarrow
\rho_q^{\mathrm{blk}}>(2^{n_q}-3^{u_q})x.
\tag{BPC-R4.3}
```

**Proof.** BPC-R1 gives the prefix drift $\log(1+c_q/x)$.
The remaining drift is positive. Use
$c_q/(x+c_q)<\log(1+c_q/x)<c_q/x$ for the two sides and rearrange.
For BPC-R4.3, least period and minimal rooting give $x_{q+1}^{\min}>x$;
substitute in BPC-R1.1. $\square$

**Discussion.** The tail starts at block $q+1$, whose entrance has already
been reached; omitting its contribution is invalid. One sufficient way to
certify BPC-R4.1 is to cover all remaining entrances by $H$ states bounded
below by $x$ and other states with reciprocal lower-bound sum at most $E$,
using $\operatorname{drift}_i<1/x_i^{\min}$. Such a coverage certificate
is a hypothesis, not inferred from a finite sample. Round lower endpoints
down and upper endpoints up if deliberately using conservative integer
windows. No floating-point enclosure is supplied here.

## BPC-R5 — Last-block telescoping and safe endpoint bound

**Status: Proved.** For $q\ge0$ and the following realized block,

```math
\begin{aligned}
\sum_{i=1}^{q+1}\operatorname{drift}_i
={}&\log\left(1+
 \frac{\rho_q^{\mathrm{blk}}+2^{n_q}}{3^{u_q}x_1^{\min}}\right)\\
&+\log\left(1-
 \frac1{2^{\ell_{q+1}}x_{q+2}^{\min}+1}\right).
\end{aligned}
\tag{BPC-R5.1}
```

**Bound Result.** If $x_i^{\min}\le B$, $B$ is an integer and
$\lfloor(B+1)/2^{k_i}\rfloor\ge1$, let $\beta_{\max}$ be the largest
odd integer at most that floor. Then

```math
x_{i+1}^{\min}\le
\left\lfloor\frac{3^{k_i}\beta_{\max}-1}{2^{\ell_i}}\right\rfloor
\le\left\lfloor\frac{3^{k_i}(B+1)}{2^{k_i+1}}-\frac12\right\rfloor.
\tag{BPC-R5.2}
```

**Proof.** Multiply the prefix ratio from BPC-R1 by the next block ratio.
Use $2^{n_q}(x_{q+1}^{\min}+1)=3^{u_q}x_1^{\min}
+\rho_q^{\mathrm{blk}}+2^{n_q}$ and
$2^{k_{q+1}}(2^{\ell_{q+1}}x_{q+2}^{\min}+1)
=3^{k_{q+1}}(x_{q+1}^{\min}+1)$, then take logarithms.
For the endpoint use oddness and $\beta_i\le\beta_{\max}$, followed by
$\ell_i\ge1$. If the floor defining $\beta_{\max}$ is zero, no block is
possible. $\square$

## Open boundary and source map

These conditions do not prove that all compatible intervals become empty,
nor exclude 92–95 blocks. They are usable on unrestricted positive integer
cycles; rational bridge controls do not automatically satisfy the integer
congruences. A numerical bound needs a coverage proof and certified arithmetic.

| Local statement | Source and translation boundary |
|---|---|
| BPC-R1 | Paper 17 Theorem 5(2); paper 20 §3 prefix recurrence and block logarithm |
| BPC-R2 | Paper 20 Theorem 2(1–2); direct state-residue form replaces its bit-toggle implementation |
| BPC-R3 | Paper 17 Theorem 5(3a–b); explicit anchor proof handles the sorted-chain step |
| BPC-R4 | Paper 20 Theorem 2(3), equation (5); tail budget made an explicit hypothesis and indexing repaired |
| BPC-R5 | Paper 20 Theorem 2(4), equation (6), and reviewer endpoint correction; no search constants imported |
