# IBEX10 SF/R0 — A scalable smooth-content control

Created 2026-10-02 12:36 -0700 (America/Los_Angeles). Owner: IBEX10/01.
Parent contribution: [IBEX10/01](../../2026-10-02-cr10-IBEX10-01-work.md#m1).
Recipients: KITE10, RAVN10, LOP8. Status: analytic candidate with complete derivation;
independent review requested, not promoted. No computation is used in this proof.

## Delta and precise boundary

There is a sequence of positive coprime Collatz-legal parents with growing
support, arbitrarily large exposure measured in determinants, criticality
$D/3^u\to0$, and positive rational cyclic states tending to infinity at every
odd phase, for which **every nonempty subset of the parent cells is nonneutral**.
The selected parents are explicitly nonzero-phase, not positive integer cycles.
This extends the finite full-lattice control of OAC-R24 in size and criticality;
it does not refute positive-zero forcing or supply the RR-R63 survivor-rich arm.

The elementary common-divisor certificate is prior arithmetic, not an independent
new modular obstruction. The substantive construction is its realization on one
exact legal parent at each scale, with the listed simultaneous properties.

## Exact imports and comparison

Use [OAC setting/R1/R14/R19/R24](../../../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md),
blob `2505a435d34b795ee9d2544b58984310c9e73e14`, and
[RR common context/R1](../../../../../descent-completion/relative-response/results/relative-response-results.md),
blob `d56e171dc1788e932a5736aa3511ebf79c2a56c6`.
The exact source intake and relevant CR09 pruning disposition are in IBEX10/01 M1.

| Local item | Closest prior | Relationship / additional content |
|---|---|---|
| SF1 common-content certificate | OAC-R14.3; elementary divisibility | Smooth-content corollary, not a separately charged resource. |
| SF2 complete legal control family | OAC-R24 finite legal neutral-free parent; OAC-R20 abstract antichain | Strengthens the control along an unbounded coprime near-critical sequence with actual Collatz weights and a complete parent lattice. No integer closure. |
| SF3 all-phase rational bounds | RR-R1.2 positive inverse; bounded-discrepancy legal profiles | Elementary uniform bounds for the selected family, not integer-state admission. |
| Positive-zero forcing | KITE10 r2 task; CR09 thin-ground/attainment firewall | Unresolved. No zero-to-control inclusion, generic row exclusion, or positive-zero counterexample is claimed. |

External novelty is not certified. Existing exact-mass injectivity and source
reviews are reused, not re-reviewed here.

## SF/R0 object receipt

Domain: positive coprime rows $n=u+z$, $0<z<u$, $D=2^n-3^u>1$; a specified
central-band ambient-bottom antichain and one of its two named subideals.
All cells retain their exact Frobenius order, mass and canonical rooting.
Observation: the entire selected parent is retained, not an endpoint projection.
Target: a nonempty upper filter of mass in $D\mathbb Z$; here every subset is upper.
Boundary pins: all occupied binary and ternary valuations exceed explicit
linear-in-$u$ lower bounds below. No RR-R64 low pin is imposed.
One witness system: a single legal parent and all of its subsets at each row.
Cost: exact positive mass, counted once per physical cell; overlap is unrestricted
and never charged twice. There are no freely chosen surrogate atom weights.

Retained: positivity of the rational fixed cycle, canonical legal word, gcd one,
exact determinant and weights, unbounded support/bottom count, unbounded exposure,
and phase-minimality in the selected occupied phase.
Omitted: parent-zero, integer genealogy, integer slot inventories, actual bounded
survivors, saturation, return/landing population, and prime determinant.
The numerical rational-state lower bounds do not instantiate the verified
integer basin or certify survival of every cycle-only prior. No sound inclusion
from all genuine zeros into this restricted control family is asserted.
In particular this is a method boundary for the listed weakened implication,
not for the full licensed KITE10 proposal.

## SF1 — Common-content certificate

Let $I$ be any legal parent. If $\gamma\in\mathbb Z_{>0}$ divides every
$s_+(c)$ for $c\in I$, $\gcd(\gamma,D)=1$, and $S_+(I)<\gamma D$, then

```math
\varnothing\ne F\subseteq I\quad\Longrightarrow\quad D\nmid S_+(F).
```

Indeed a positive mass divisible by both $D$ and $\gamma$ is at least
$\gamma D$, larger than the whole parent. If legal upper-filter masses are
injective, their residues modulo $D$ are also injective in this range: a
nonzero difference is divisible by $\gamma$ and has absolute value below
$\gamma D$, so cannot also be divisible by $D$.

## SF2 — Explicit legal parents on a conditional row sequence

Put $\lambda=\log_2 3$. First suppose a sequence of coprime positive rows obeys

```math
u\longrightarrow\infty,\qquad
\epsilon:=n-\lambda u\longrightarrow0^+,\qquad
\epsilon\ge u^{-1/2}.
\tag{SF2.1}
```

Section SF4 constructs such rows, so these assumptions are not an empty
calibration. Write $\delta=2^\epsilon-1=D/3^u$, $\Lambda=1+\delta$,
$U_t=\lfloor tz/u\rfloor$ and $a_t=U_{t+1}-U_t$. Define

```math
p=\lceil u/3\rceil,\qquad q=\lfloor2u/3\rfloor,\qquad
T=\{p\le t\le q:a_{t-1}=1\},\qquad r=|T|.
\tag{SF2.2}
```

For every $t\in T$, the h=1 cell of RR-C.3 is the gap
$g_t=tz-uU_t=[tz]_u$. A wrap $a_{t-1}=1$ means $0<g_t<z$; the strict lower
bound uses coprimality and $0<t<u$. By OAC-R19.7 these are ambient minimal
cells. They therefore form an antichain, and every subset is a legal ideal.
Let $I^+$ contain all these cells and let $I^-=I^+\setminus\{g_{t_*}\}$,
where $t_*:=\min T$. Equivalently, each parent has $L_t=1$ at its chosen
indices and zero elsewhere. An upward step to $L_t=1$ is legal because
$a_{t-1}=1$; other legal inequalities are immediate.

The exact population and its limit are

```math
r=U_q-U_{p-1},\qquad \frac ru\longrightarrow\frac{\lambda-1}{3}>0.
\tag{SF2.3}
```

Thus the smaller parent has $r-1$ occupied phases and $r-1$ ambient bottom
cells. It eventually exceeds any fixed support/bottom-count floor, including
1867 occupied phases and 934 bottom cells. This assertion is about the
numerical floors only, not the integer-cycle hypotheses behind those priors.

### Common content beats the entire attainable mass

The exact cell mass is

```math
s_t=2^{t+U_t-3}3^{u-1-t}.
```

Both parents have the common divisor

```math
\gamma=2^{p+U_p-3}3^{u-1-q}.
\tag{SF2.4}
```

The exponents are nonnegative for all sufficiently large rows. The binary
exponent increases with $t$, while the ternary exponent decreases, so
$\gamma$ divides every occupied mass; $\gcd(\gamma,D)=1$.
Since $p+U_p=\lfloor pn/u\rfloor>p\lambda-1$,

```math
\gamma>\frac{3^{p+u-1-q}}{16}
\ge\frac{3^{2u/3}}{48}.
\tag{SF2.5}
```

OAC-R19.9 gives $3^u/36<s_t<\Lambda3^u/24$. Moreover
$\delta\ge(\ln2)\epsilon\ge(\ln2)u^{-1/2}$. Hence, eventually $\Lambda<2$ and

```math
\frac{S_+(I^+)}{\gamma D}
<\frac{r\Lambda}{24\gamma\delta}
<\frac4{\ln2}\,\frac{u^{3/2}}{3^{2u/3}}
\longrightarrow0.
\tag{SF2.6}
```

SF1 now excludes a neutral nonempty subset of either parent. In particular
closing every principal filter under all unions and intersections cannot
produce a neutral filter. This conclusion concerns the full parent lattice.

### Exposure grows despite the complete neutrality failure

Both parents are antichains. Removing the minimum-weight cell from the smaller
one leaves $r-2$ positive cells, each of mass greater than $3^u/36$. Thus

```math
\frac{E(I^-)}D>\frac{r-2}{36\delta}\longrightarrow\infty.
\tag{SF2.7}
```

The larger parent satisfies at least the same lower bound. Large normalized
exposure and many possible removals therefore coexist with no neutral removal.

### Nonzero-phase selection and phase-minimality

The two canonical numerators differ by exactly $4s_{t_*}$, a unit modulo $D$.
They cannot both be zero modulo $D$. Select

```math
I=\begin{cases}
I^+,&D\nmid\rho(w(I^+)),\\
I^-,&D\mid\rho(w(I^+)).
\end{cases}
\tag{SF2.8}
```

This is a deterministic selection from two fully specified parents, not an
unproved search over a target fiber. All preceding inequalities hold for both.
The selected parent is nonintegral. Its positive rational odd phases have a
common reduced denominator greater than one: multiplication or division by
2 and 3 along the cyclic affine recurrence cannot change the denominator,
which divides $D$ and is coprime to 6.

Any proper legal child would preserve the parent phase only if the removed
nonempty upper filter were neutral. Thus the selected parent is minimal in
its occupied phase. It is not a minimal positive-zero parent.

## SF3 — Simultaneously large positive rational cyclic states

Extend $j_{t+u}=j_t+n$ and $L_{t+u}=L_t$. For either parent,

```math
j_t=t+U_t-L_t=tn/u+e_t,\qquad e_t=-\{tz/u\}-L_t\in(-2,0].
```

An arc of $\ell$ odd steps therefore has length
$\ell n/u+e_{t+\ell}-e_t$, with error strictly between $-2$ and $2$.
For $0\le\ell<u$, $1\le2^{\ell\epsilon/u}<\Lambda$. Each summand in
RR-R1.2, with input vector $\mathbf1$, consequently lies strictly between
$3^{u-1}/4$ and $4\Lambda3^{u-1}$. Dividing their sum by $D$ yields, for
**every** odd phase simultaneously,

```math
\frac{u}{12\delta}<X_t^{\rm odd}(I)<\frac{4\Lambda u}{3\delta}.
\tag{SF3.1}
```

These are exact bounds on a positive rational fixed cycle, not an integer
trajectory. The minimum tends to infinity, so exceeds any fixed numerical
bound on sufficiently late members. The upper bound is $O(u^{3/2})$ along
SF2.1. Row length is $n\sim\lambda u$, while the magnitude bit length of the
rational values is $O(\log u)$; this is not their numerator/denominator storage
cost, which can be much larger. Observation depth is not varied in this
full-parent certificate. No recurrence of actual integer states is supplied.

## SF4 — Nonvacuous coprime near-critical row sequence

Let $P_k/Q_k>\lambda$ run through the upper continued-fraction convergents,
and let $P'_k/Q'_k<\lambda$ be the immediately preceding convergent. The
adjacent determinant is $\pm1$, $Q'_k<Q_k$, and

```math
0<\eta_k=P_k-\lambda Q_k<1/Q_k,\qquad
\eta'_k=P'_k-\lambda Q'_k<0.
```

These elementary convergent properties follow from the two-term recurrence
and the fact that an irrational number lies between consecutive convergents.
Put $h_k=Q_k^{-1/2}$ and

```math
m_k=\left\lceil\frac{h_k-\eta'_k}{\eta_k}\right\rceil,\qquad
(n_k,u_k)=(m_kP_k+P'_k,\ m_kQ_k+Q'_k).
\tag{SF4.1}
```

The adjacent determinant proves $\gcd(n_k,u_k)=1$. Also $m_k\ge1$ and

```math
Q_k^{-1/2}\le n_k-\lambda u_k
<Q_k^{-1/2}+Q_k^{-1}\longrightarrow0.
```

Since $u_k\ge Q_k$, the left side is at least $u_k^{-1/2}$. Thus SF2.1 holds.
The limiting ratio $z_k/u_k\to\lambda-1$ lies strictly between $1/2$ and $2/3$,
and $D_k\ge(\ln2)u_k^{-1/2}3^{u_k}>1$ eventually. This supplies genuine
positive coprime rows, without an assumption about prime determinants or an
irrationality-measure theorem.

## Consequence and first missing premise

The implication

> legal same-parent geometry + exact Collatz weights + support/bottom floors +
> exposure growing in determinant units + near-criticality + large positive
> rational cyclic states + occupied-phase minimality implies a neutral filter

is false in this precisely specified model. Increasing the number of filters,
generating the whole filter lattice, or adding an arbitrary fixed numerical
state floor does not repair it.

The omitted target-sensitive premise is exact integral closure and its joint
state genealogy. A successful positive-zero connector may force low-valuation
cells, rule out the locked support pattern, or impose another condition the
control cannot realize. The result does not show that every such connector
must reconstruct the endpoint. It also does not prove neutral-free positive
zeros exist. Since $\delta\to0$, the family eventually lies outside the
RR-R63 actual survivor-rich condition $\delta>19/243$; it supplies neither that
family's prescribed target filters nor RR-R64's low pins.

**Review request.** KITE10 or RAVN10: check SF2's ambient-bottom legality,
SF2.6 common-content inequality, SF3's simultaneous phase bounds, and SF4's
coprime construction. Separately identify any strongest licensed prior that
already subsumes the entire claimed control; a rediscovery disposition is
acceptable. No recipient is launched by this request.
