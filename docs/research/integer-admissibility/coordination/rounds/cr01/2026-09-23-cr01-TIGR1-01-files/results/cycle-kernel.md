# Cyclic integer transport: finite motifs, sharp energy, and a parent-hull barrier

Date: 2026-09-23. Status: candidate analytic statements with author proofs; independent review and canonical promotion pending. This file follows the [results-file standard](../../../../../results-file-standard.md) as a coordination staging artifact, not a canonical results surface. Lane-local labels below are not promoted theorem IDs. [Owning work](../../2026-09-23-cr01-TIGR1-01-work.md).

## Common Result Context

Locally let $0<A<B$ be integers, $D=B-A$, $h\in\mathbb Z_{>0}$, and $r\in\mathbb Z$. A finite directed relation has states in $r+h\mathbb Z$ and labels

```math
x\longrightarrow y,\qquad \rho_{x,y}=By-Ax.
\tag{TIGR1-C}
```

An edge's endpoints and label refer to the SAME witness. Labels need not be positive until explicitly required. For a directed simple cycle $x_0,\ldots,x_{d-1}$, all states are distinct and $x_d=x_0$. Put

```math
\rho_s=Bx_{s+1}-Ax_s,\qquad
\mathcal W=\max_s\rho_s-\min_s\rho_s,\qquad
\mathcal R=\max_sx_s-\min_sx_s.
```

Expectation and variance on a cycle use the uniform distribution on its $d$ edges. A nonzero nonnegative circulation means edge masses with equal incoming/outgoing mass at every vertex. Such a finite circulation decomposes into directed simple cycles: follow positive-mass edges until a vertex repeats, subtract the minimum mass around that cycle, and repeat; each subtraction removes at least one positive-mass edge.

For length-$n$, weight-$u$ Collatz blocks, specialize $A=3^u$, $B=2^n$, $D>0$; actual integer blocks obey TIGR1-C. A sound outer relation may have extra edges. None of the general statements asserts that an outer label is attained by a legal parity block.

## Imported interfaces and overlap

[PS.1–PS.3](../../../2026-09-22-10-ar02-parent-separator.md) gives fixed-prefix/suffix boundary congruences, an exact middle target, and attained legal hull endpoints. Its status is a coordination analytic return, not newly promoted here.

[RR-R26–R27](../../../../descent-completion/relative-response/results/relative-response-results.md) gives the source-span order-reversal threshold and a conditional multiplied-row cycle from an actual saturated nonlanding survivor population. Numerator spacing below translates exactly to RR-R26 after $\rho=Dx_0+4M$ and $h=2^b$. That first threshold is imported algebra, NOT claimed as new. RR-R31's adjacent-successor statement additionally assumes an absolute exposure bound, a minimal zero parent and supplied nonempty descendant trajectories; the cyclic span-only conclusions below do not use those assumptions.

## TIGR1-K1 — jump and span obstructions

**Bound Result. Status: Proved analytically in the declared model; candidate pending independent review.** For $d\ge2$,

```math
\mathcal W\ge D\mathcal R+2Ah
\ge h\bigl(D(d-1)+2A\bigr).
\tag{TIGR1-K1.1}
```

Every edge with $|x_{s+1}-x_s|=Jh$, $J\ge1$, obeys

```math
\mathcal W\ge h(BJ+A).
\tag{TIGR1-K1.2}
```

In particular $\mathcal W\ge h(A+B)$ is the inherited order-reversal threshold.

**Proof.** The edge entering the minimum state has label at most $D\min x-Ah$; the edge entering the maximum has label at least $D\max x+Ah$. Distinct lattice states give $\mathcal R\ge(d-1)h$, proving K1.1.

For an upward jump $x\to x+Jh$, its label is $Dx+BJh$. The remainder of the cycle crosses the cut between $x$ and $x+h$ downward, with label at most $Dx-Ah$. For a downward jump $x+Jh\to x$, compare its label $Dx-AJh$ with an upward crossing of the cut between $x+(J-1)h$ and $x+Jh$, whose label is at least $D(x+(J-1)h)+Bh$. Subtraction gives K1.2 in both cases.

**Discussion.** A span argument without stationarity cannot charge a return crossing: a leaking chain is not a cycle. In particular RR-R32's affine chains ending at a failed slot are outside that premise.

## TIGR1-K2 — six-motif completeness below a four-unit span

**Bound Result. Status: Proved analytically in the declared model; candidate pending independent review.** Let the width of ALL labels in a finite relation satisfying TIGR1-C be strictly below $h(3B+A)$. Every directed simple cycle is, up to translation of its minimum and cyclic rotation, one of the following rank sequences; a rank $q$ denotes the state $x+hq$:

| Motif | Rank sequence, followed by return to zero | Exact label width divided by $h$ |
|---|---|---:|
| Loop | $(0)$ | $0$ |
| Adjacent pair | $(0,1)$ | $A+B$ |
| Two-step pair | $(0,2)$ | $2(A+B)$ |
| Ascending triangle | $(0,1,2)$ | $2B+A$ |
| Descending triangle | $(0,2,1)$ | $2B+A$ |
| Four-state cycle | $(0,2,3,1)$ | $\max\{B+3A,3B-A\}$ |

Consequently, a nonzero nonnegative circulation exists iff at least one complete compatible motif from this table exists. Each check uses the actual directed edges, not independent scalar label membership. In particular,

```math
\begin{aligned}
d\ge3&\Longrightarrow\mathcal W\ge h(2B+A),\\
d\ge4&\Longrightarrow\mathcal W\ge h(B+3A),\\
d\ge5&\Longrightarrow\mathcal W\ge h(3B+A).
\end{aligned}
\tag{TIGR1-K2.1}
```

**Proof.** K1.2 excludes jumps of three or more under the strict span hypothesis. Translate the minimum to rank zero. For a simple cycle of length greater than two, its two neighbors at the minimum must be distinct; with jumps at most two they are exactly ranks one and two.

Suppose first that the outgoing edge is $0\to1$, so the incoming edge is $2\to0$. For length at least four, the next edge after rank one cannot return to zero or go to rank two and close a triangle. It must be $1\to3$. The labels of $1\to3$ and $2\to0$, after removing the common translation, are $3B-A$ and $-2A$, of difference $3B+A$. This violates the strict span.

The other orientation is $0\to2$ with $1\to0$. For length at least four, the predecessor of rank one must be rank three; otherwise the cycle already closes a triangle. For length at least five, the successor of rank two cannot be zero, one or three, which would close a cycle of length two, three or four. It must be rank four. The edges $2\to4$ and $3\to1$ have labels $4B-2A$ and $B-3A$, again differing by $3B+A$. Thus no length at least five occurs. The only four-state option remaining is $(0,2,3,1)$.

A three-state cycle with jumps at most two uses three consecutive ranks and has the two displayed orientations. Two-state cycles have gap one or two. These arguments give the exhaustive table. Direct substitution gives its widths: for the four-state motif the labels are $2B$, $3B-2A$, $B-3A$, $-A$; taking max minus min gives the stated maximum.

For K2.1, a cycle with only unit jumps has at most two states, so $d\ge3$ requires a jump of at least two. For $d\ge4$, either a jump of at least three already gives $h(3B+A)>h(B+3A)$, or the preceding minimum-state argument produces opposite two-step edges with difference at least $h(B+3A)$. The final inequality follows from the classification argument without needing a global relation. Circulation equivalence follows by cycle decomposition.

**Sharpness.** The triangle attains the first threshold. For $B\le2A$, the four-state motif attains $h(B+3A)$. For $B\le2A$, the five-state formal cycle $(0,1,3,4,2)$ attains $h(3B+A)$. A sufficiently large common translation makes all labels positive. These are sharpness witnesses for the affine-label model, not Collatz cycles.

**Discussion.** This is a bounded-radius cycle certificate for a specified relation. It does not make that relation small to construct, does not supply attained block labels, and does not remove original-row loops. Eliminating only the nonconstant motifs cannot prove original-row exclusion.

## TIGR1-V1 — sharp source-variance cost

**Bound Result. Status: Proved analytically in the declared model; candidate pending independent review.** For every simple cycle with $d\ge2$,

```math
\operatorname{Var}(\rho)
=D^2\operatorname{Var}(x)
+AB\,\mathbb E[(x_{s+1}-x_s)^2],
\tag{TIGR1-V1.1}
```

```math
\boxed{\operatorname{Var}(\rho)\ge h^2\left[
\frac{D^2(d^2-1)}{12}+AB\left(4-\frac6d\right)\right].}
\tag{TIGR1-V1.2}
```

The lower bound is attained for every $A,B,h,d$ by a formal cycle on consecutive lattice states with an appropriate zigzag order.

**Proof.** The distributions of $x_s$ and $x_{s+1}$ coincide. Expanding both sides of V1.1 proves the identity; that identity alone is all-real and not an integer obstruction.

For sorted lattice states,

```math
\operatorname{Var}(x)
=\frac1{d^2}\sum_{i<j}(x_{(j)}-x_{(i)})^2
\ge\frac{h^2(d^2-1)}{12}.
```

Let $q_s\ge1$ be the absolute jumps in sorted rank. Physical jumps have magnitude at least $hq_s$. A closed tour visiting both extreme ranks has total absolute rank variation at least $2(d-1)$. Since $q^2\ge3q-2$ for every positive integer $q$,

```math
\sum_s(x_{s+1}-x_s)^2
\ge h^2\sum_s q_s^2
\ge h^2(4d-6).
\tag{TIGR1-V1.3}
```

Substitute into V1.1. Consecutive states in the cyclic order $0,1,3,5,\ldots$, followed by the positive even ranks in descending order and return to zero, have only jumps one and two and total variation $2(d-1)$. They attain both inequalities simultaneously.

**Discussion.** A same-witness upper variance bound below V1.2 would reject that cycle carrier. A separately optimized label histogram, unconditioned marginal variance, or logarithmic repayment cost is not that upper bound. Mixtures of cycles require cycle decomposition or a separately proved stationary-mixture inequality; their total support size cannot simply replace $d$.

## TIGR1-H1 — unbounded-period survivors inside the actual PS hull relaxation

**Bound Result. Status: Proved conditional on the displayed row gate; candidate pending independent review.** Specialize

```math
n=u+z,\quad0<z<u,\quad\gcd(n,u)=1,\quad
A=3^u,\quad B=2^n,\quad D=B-A>0,
\qquad u\ge400,\quad D\le A/4.
\tag{TIGR1-H1.1}
```

Use the actual canonical legal parent carrier with fixed prefix $P=11$ and suffix $V=10$. Its full-numerator hull has attained endpoints

```math
\begin{aligned}
\rho_-&=A+B/4-3\cdot2^{u-1},\\
\rho_+&=\rho(w_{\mathrm{mech}})
=\sum_{t=0}^{u-1}2^{\lfloor tn/u\rfloor}3^{u-1-t}.
\end{aligned}
\tag{TIGR1-H1.2}
```

Define the sound hull relaxation on positive integer seam states by

```math
x,y\equiv7\pmod{12},\qquad
\rho_-\le By-Ax\le\rho_+.
\tag{TIGR1-H1.3}
```

For EVERY integer $4\le d\le\lfloor A/D\rfloor$, this relation contains a directed simple $d$-cycle. All its states lie in the actual canonical root window

```math
\rho_-/D\le x_s\le\rho_+/D=m_{\mathrm{mech}}.
\tag{TIGR1-H1.4}
```

All its edge labels are in one common parent hull, and each associated middle target is an integer in the attained middle interval. Moreover the construction attains V1.2 and has

```math
\mathcal W=
\begin{cases}
12\bigl(4A+(d-3)D\bigr),&d\text{ even},\\
12\bigl(4A+(d-2)D\bigr),&d\text{ odd},
\end{cases}
\qquad \mathcal W\le60A.
\tag{TIGR1-H1.5}
```

These are survivors of the explicitly declared hull/CRT/integer-endpoint/cyclic-coherence relaxation. They are NOT asserted to satisfy exact middle-spectrum membership, the complete GC signed placement system, all DX/RR tests, or actual Collatz transitions inside the middle.

**Proof.**

1. The mechanical positions are $m_t=\lfloor tn/u\rfloor$. Since $1<n/u<2$, the mechanical word starts $11$ and ends $10$. It is the maximum legal completion of this fixed boundary carrier. PS gives middle length $b=n-4$, weight $v=u-3$, minimum $3^v-2^v$, and full numerator

   ```math
   \rho(PWV)=c+12\rho(W),\qquad
   c=5\cdot3^{u-2}+2^{n-2}.
   ```

   Substitution gives H1.2. Both extrema are actual legal completions; no convexified placement is used to derive the extrema.

2. For every term of $\rho_+$,

   ```math
   2^{\lfloor tn/u\rfloor}3^{u-1-t}
   >\frac A6\left(\frac BA\right)^{t/u}\ge A/6.
   ```

   Also $\rho_-<21A/16$ since $B\le5A/4$. Consequently

   ```math
   \rho_+-\rho_->\left(\frac u6-\frac{21}{16}\right)A>63A
   \quad(u\ge400).
   \tag{TIGR1-H1.6}
   ```

3. For even $d\ge4$, choose the rank cycle
   $(0,2,4,\ldots,d-2,d-1,d-3,\ldots,1)$.
   For odd $d\ge5$, choose
   $(0,1,3,\ldots,d-2,d-1,d-3,\ldots,2)$.
   Put $\eta_s=Bq_{s+1}-Aq_s$. Direct extremization of the two-step upward/downward labels, using $B\le2A$, gives

   ```math
   \max\eta-\min\eta=
   \begin{cases}4A+(d-3)D,&d\text{ even},\\
   4A+(d-2)D,&d\text{ odd}.
   \end{cases}
   ```

   For even $d$, the maximum is $D(d-4)+2B$ and minimum is $3D-2B$. For odd $d$, the maximum is $D(d-4)+2B$ and minimum is $-2A$. These formulas also check the endpoint cases $d=4,5$.

4. Set $h=12$ and choose $r\equiv7\pmod{12}$ such that

   ```math
   \rho_- -12\min\eta\le Dr\le\rho_+-12\max\eta.
   ```

   The interval for $Dr$ has length $\rho_+-\rho_- -\mathcal W$.
   Since $dD\le A$, $\mathcal W\le60A$, and $12D\le3A$, H1.6 makes this interval longer than the grid step $12D$. Such an $r$ exists. It is positive because $\rho_->0$ and $\min\eta<0$.
   The distinct states $x_s=r+12q_s$ give labels $Dr+12\eta_s$ in the required hull. The edge entering the minimum state has label at most $D\min x$; the edge entering the maximum has label at least $D\max x$. Thus H1.4 follows from the hull inequalities.

5. The common state class is exactly the fixed-boundary CRT class: $x\equiv3\pmod4$ makes $(9x+5)/4$ integral, while $y\equiv1\pmod3$ makes $(4y-1)/3$ integral. The two integer cut states are positive. Therefore

   ```math
   \operatorname{MidTarget}(x,y)
   =\frac{By-Ax-c}{12}\in\mathbb Z
   ```

   and H1.2–H1.3 put it in the actual attained middle hull. Each chosen rank cycle has unit/two-unit jumps and total rank variation $2(d-1)$, so it also attains the sharp variance formula.

**Discussion.** The normalization reveals the precise barrier. Writing $\delta=D/A$, the constructed label variance divided by $144A^2$ equals

```math
\frac{\delta^2(d^2-1)}{12}+(1+\delta)\left(4-\frac6d\right).
\tag{TIGR1-H1.7}
```

Along positive coprime upper-approximant rows with $u\to\infty$ and $\delta\to0$, choose $d\to\infty$ with $d\delta\to0$. Then $\mathcal W/(12A)\to4$ and $\operatorname{Var}(\rho)/(144A^2)\to4$, despite unbounded distinct-state period. The conditional family is nonvacuous, for example along upper continued-fraction approximants to $\log_2 3$, where $0<n-u\log_2 3<1/u$.

Thus this exact stationary integer relaxation does not force a source cost growing linearly with the number of states at scale $A$. Its sharp quantized cost can remain bounded. The surviving missing clause is NOT stationary balance, distinctness, the fixed CRT seam, or the actual root/hull cap. It is attainment by compatible legal discrete middles and any stronger joint placement information that is actually licensed. This does not refute a cost theorem retaining those additional hypotheses.

## Open boundary and source map

K2 supplies a finite motif certificate only for a carrier with the stated narrow width; H1 shows a scalable surviving family outside that regime. V1 is a sharp necessary cost, not a universal upper budget. No original-row zero is excluded merely by removing longer cycles. No theorem here settles full zero occupancy, proves MCC, supplies all-row coverage, or transfers coprime exclusion to every noncoprime primitive word.

Source baseline and exact reviewed/unreviewed boundaries are in the [work file](../../2026-09-23-cr01-TIGR1-01-work.md). PS supplies the only legal-hull input to H1; K1/K2/V1 are proved directly above. RR-R26/R27/R31/R32 are comparator and scope inputs, not hidden existence premises. No finite computation is a premise of any proof in this file.
