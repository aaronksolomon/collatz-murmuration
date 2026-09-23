# Stationary affine cycle kernels and the legal-hull boundary

Date: 2026-09-23. Status: analytic proofs independently checked by CINT1; staged integration, not a main-branch promotion. Proposed labels RR-R36–RR-R39. The abstract relation below is NOT assumed to consist of actual Collatz blocks.

This file follows the [results standard](../../../../results-file-standard.md). Provenance: [TIGR1 proof return](../../../coordination/cr01/2026-09-23-cr01-TIGR1-01-files/results/cycle-kernel.md), [TIGR1 ledger](../../../coordination/cr01/2026-09-23-cr01-TIGR1-01-work.md), [CINT1 review](../../../coordination/cr01/2026-09-23-cr01-CINT1-01-work.md). The existing [RR-R26](relative-response-results.md) order-reversal threshold is an overlap, not a new result here. The legal parent hull used in RR-R39 is the [PS.2 position-hull reduction](../../../coordination/2026-09-22-10-ar02-parent-separator.md), rederived in the proof below.

## Common Result Context

The following are theorem-local scalar transport parameters, not new canonical row symbols: $0<\alpha<\beta$, $\Delta=\beta-\alpha$, and lattice spacing $s>0$. A finite directed relation has states in $r+s\mathbb Z$, with label

```math
c(x,y)=\beta y-\alpha x.
\tag{RR-KC.1}
```

Its labels have width $W$. A simple cycle has $m\ge2$ distinct states and span $R$. For Collatz block applications specialize $\alpha=3^u$, $\beta=2^n$, $\Delta=D$. Actual block realization, inherited carrier constraints and any zero-parent hypotheses are additional requirements, never supplied by (RR-KC.1). The cycle length $m$ is distinct from the sheet divisor $\gcd(n,u)$.

## RR-R36 — Width, span, and single-jump barriers

**Bound Result. Status: proved for the declared affine lattice relation.** Every simple cycle obeys

```math
W\ge\Delta R+2\alpha s
\ge s\bigl(\Delta(m-1)+2\alpha\bigr).
\tag{RR-R36.1}
```

Every edge in that cycle with jump magnitude $Js$ satisfies

```math
W\ge s(\beta J+\alpha).
\tag{RR-R36.2}
```

In particular, if $W<s(2\beta+\alpha)$, the only possible cycles are loops and adjacent two-cycles. The weaker threshold $s(\alpha+\beta)$ for any nontrivial cycle is already the RR-R26 reversal argument after changing label normalization.

**Proof.** An edge into the maximal state $M$ starts at most at $M-s$, so its label is at least $\Delta M+\alpha s$. An edge into the minimal state $a$ starts at least at $a+s$, so its label is at most $\Delta a-\alpha s$. Subtract. Distinct lattice states have span at least $(m-1)s$.

For an upward edge $x\to x+Js$, its label is $\Delta x+\beta Js$. On the return path there is an edge crossing from above $x$ to at most $x$, whose label is at most $\Delta x-\alpha s$. For a downward jump, the return path has the reversed crossing and gives the same difference. This proves (RR-R36.2). The strict width gate excludes jumps of two or more lattice units; a path graph has no simple cycles of length at least three. Loops must be checked separately.

## RR-R37 — Six-motif circulation kernel

**Status: proved under the strict width gate $W<s(3\beta+\alpha)$.** Up to cyclic rotation and translation, every simple cycle, including loops, is one of

```math
(0),\quad(0,1),\quad(0,2),\quad(0,1,2),\quad
(0,2,1),\quad(0,2,3,1),
\tag{RR-R37.1}
```

with entries denoting lattice units. Their respective label widths divided by $s$ are

```math
0,\quad\alpha+\beta,\quad2(\alpha+\beta),\quad
2\beta+\alpha,\quad2\beta+\alpha,\quad
\max(\beta+3\alpha,3\beta-\alpha).
\tag{RR-R37.2}
```

A nonzero nonnegative circulation in a supplied finite relation exists exactly when at least one compatible displayed motif is present.

**Proof.** RR-R36 excludes jumps of magnitude at least three. In a cycle of length at least three, the predecessor and successor of its minimum zero must be the distinct states one and two. If the outgoing edge is $0\to1$ and the incoming edge is $2\to0$, a cycle of length at least four must next use $1\to3$. These two labels differ by $3\beta+\alpha$, forbidden. Only the triangle remains. In the other orientation, $0\to2$ and $1\to0$, a cycle of length at least four must enter one from three. If it has at least five states, two cannot go directly to three and must instead go to four. The labels of $2\to4$ and $3\to1$ differ by $3\beta+\alpha$, again forbidden. Thus only the displayed reverse triangle or four-cycle remains. Two-cycles have spacing one or two. Direct substitution gives the widths. Every finite nonnegative circulation decomposes into directed simple cycles, proving the last assertion.

**Bound Result.** Without imposing the strict gate in advance, the argument gives

```math
m\ge3\Rightarrow W\ge s(2\beta+\alpha),\qquad
m\ge4\Rightarrow W\ge s(\beta+3\alpha),\qquad
m\ge5\Rightarrow W\ge s(3\beta+\alpha).
\tag{RR-R37.3}
```

The triangle threshold is sharp. If $\beta\le2\alpha$, the four-cycle shown above and the five-cycle $(0,1,3,4,2)$ attain the latter two thresholds. The result simplifies cycle detection ONLY after a sound finite edge relation and its width have been supplied; it neither constructs that relation cheaply nor proves absence of diagonal edges.

## RR-R38 — Stationary variance identity and sharp lattice cost

**Bound Result. Status: proved for one common stationary edge distribution.** If the incoming and outgoing state marginals coincide and have finite variance, then

```math
\operatorname{Var}(c)=\Delta^2\operatorname{Var}(x)
+\alpha\beta\,\mathbb E[(y-x)^2].
\tag{RR-R38.1}
```

For the uniform distribution on a simple $m$-cycle of lattice spacing $s$,

```math
\operatorname{Var}(c)\ge
s^2\left[\frac{\Delta^2(m^2-1)}{12}
+\alpha\beta\left(4-\frac6m\right)\right].
\tag{RR-R38.2}
```

The lower bound is sharp for consecutive lattice states in a zigzag order with two jumps of magnitude one and all remaining jumps of magnitude two.

**Proof.** Equal marginals give equal means and variances. Expand the variance of $\beta y-\alpha x$ and use $\mathbb E[(y-x)^2]=2\operatorname{Var}(x)-2\operatorname{Cov}(x,y)$. For ordered distinct states, the pairwise-difference formula for variance gives $\operatorname{Var}(x)\ge s^2(m^2-1)/12$. Replace each jump by its rank distance $j\ge1$. A cyclic tour from the lowest to highest rank and back has total rank variation at least $2(m-1)$; since $j^2\ge3j-2$, its squared-jump sum is at least $4m-6$. Actual state gaps are at least $s$ times rank gaps. Substitute in (RR-R38.1). Consecutive states with the stated zigzag attain both inequalities.

This bound concerns ONE simple-cycle size $m$. Substituting the total support of a mixture of short cycles is invalid. Independently optimized source and state marginals cannot be inserted as if they supplied one stationary witness. Physical-horizon endpoint injectivity of an odd inventory alone does not give stationarity on that same inventory.

## RR-R39 — Arbitrarily long integer circuits in the attained legal parent hull

**Status: proved as a method limit for the stated hull/CRT/root-window model.** Assume

```math
n=u+z,\quad 0<z<u,\quad\gcd(u,z)=1,\quad
\alpha=3^u,\quad\beta=2^n,\quad D=\beta-\alpha,\quad
u\ge400,\quad0<D\le\alpha/4.
\tag{RR-R39.1}
```

Fix the actual canonical prefix $P=11$ and suffix $V=10$. The attained full-word numerator hull for all legal middles is

```math
\rho_- =\alpha+\beta/4-3\cdot2^{u-1},\qquad
\rho_+=\rho(w(0))=\sum_{t=0}^{u-1}2^{\lfloor tn/u\rfloor}3^{u-1-t}.
\tag{RR-R39.2}
```

Consider the OUTER relation on positive states $x,y\equiv7\pmod{12}$ defined only by

```math
\rho_-\le\beta y-\alpha x\le\rho_+.
\tag{RR-R39.3}
```

For every integer $4\le m\le\lfloor\alpha/D\rfloor$, this relation contains a simple $m$-cycle. All its states lie in the actual hull root window $[\rho_-/D,\rho_+/D]$. Both cut states are integral and every prescribed middle target is integral and lies in the attained legal middle HULL. Exact middle attainment is NOT asserted.

**Proof of the hull and pins.** A legal canonical one-position sequence has $j_t\le\lfloor tn/u\rfloor$. With prefix $11$ and the last one fixed at $n-2$, putting the middle ones as early as possible gives $1^{u-1}0^{n-u-1}10$ and the lower numerator in (RR-R39.2). Mechanical positions give the upper endpoint, since the mechanical word begins $11$ and ends $10$. The complete position constraints are strict increase plus those deadlines, so both endpoints are attained.

For $w=PWV$ the numerator is

```math
\rho(w)=c_*+12\rho(W),\qquad
c_*=5\cdot3^{u-2}+2^{n-2}.
\tag{RR-R39.4}
```

For $x,y\equiv7\pmod{12}$ the prefix cut $(9x+5)/4$ and suffix cut $(4y-1)/3$ are integers. Moreover $(\beta y-\alpha x-c_*)/12$ is an integer. The full hull inequalities are exactly its middle-hull inequalities after this affine normalization.

**Proof of the circuits.** For even $m$, take the ranks
$0,2,4,\ldots,m-2,m-1,m-3,\ldots,1$.
For odd $m$, take
$0,1,3,\ldots,m-2,m-1,m-3,\ldots,2$.
Use states $r+12q$ at these ranks and write $\eta=\beta q_{\rm next}-\alpha q$ for their normalized labels. Directly checking the jumps gives

```math
12(\max\eta-\min\eta)=
\begin{cases}
12[4\alpha+(m-3)D],&m\text{ even},\\
12[4\alpha+(m-2)D],&m\text{ odd}.
\end{cases}
\tag{RR-R39.5}
```

This is at most $60\alpha$ in the stated range. Every mechanical numerator term is strictly greater than $\alpha/6$, whereas $\rho_-<21\alpha/16$. Thus

```math
\rho_+-\rho_->(u/6-21/16)\alpha>63\alpha.
\tag{RR-R39.6}
```

The allowable translation interval

```math
\rho_--12\min\eta\le Dr\le\rho_+-12\max\eta
\tag{RR-R39.7}
```

has length greater than $3\alpha\ge12D$. Therefore it contains $Dr$ for an integer $r\equiv7\pmod{12}$. The lower endpoint is positive, since the edge into rank zero has negative $\eta$. Every resulting edge obeys (RR-R39.3). For the maximal cycle state, its incoming label is at least $D$ times that state; for the minimal state, its incoming label is at most $D$ times that state. The two hull endpoints consequently bound all states by the stated root window. The previous paragraph supplies both CRT pins and the integral middle target.

**Bound Result. Sharp near-critical normalized boundary.** Along sufficiently large upper continued-fraction approximants to $\log_2 3$, $D/\alpha\to0$. Choose $m\to\infty$ with $mD/\alpha\to0$. These same circuits satisfy

```math
\frac{W}{12\alpha}\longrightarrow4,\qquad
\frac{\operatorname{Var}(c)}{144\alpha^2}\longrightarrow4.
\tag{RR-R39.8}
```

The first limit follows from (RR-R39.5). Consecutive lattice states and the zigzag attain RR-R38.2, giving the second. Irrationality of $\log_2 3$ follows from unique prime factorization; its upper convergents give infinitely many coprime positive rows and the indicated limit.

## Scope and dependency boundary

RR-R36–RR-R38 are genuine quantitative refinements of the stationary affine model. RR-R39 prevents upgrading them to a period-growing divergence claim in the PS legal-hull model: the model admits arbitrarily long common-state circuits at bounded normalized width and variance. The omitted hypothesis is not merely integer seams or a bounded root: both are present. It is membership of each target in the DISCRETE legal middle spectrum with compatible internal trajectories and any further simultaneous GC/DX/RR constraints.

The construction does not refute those stronger constraints, the transported-integer-segment results in [DX-R19–DX-R23](../../../direct-exclusion/preimage-cover/results/DX-transport-results.md), or any unrestricted exclusion method. A realization theorem for the outer edges is not supplied. No neutral-child existence or all-row zero-fiber exclusion follows.
