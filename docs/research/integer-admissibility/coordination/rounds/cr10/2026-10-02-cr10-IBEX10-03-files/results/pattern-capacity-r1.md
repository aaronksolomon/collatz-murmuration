# IBEX10 PC/R1 — Pattern capacity, bottom-only refinement, and repaired control

Created 2026-10-02 12:57 -0700 (America/Los_Angeles). Owner: IBEX10.
Status: analytic candidates with derivations; independent review pending;
no canonical promotion. No PC-specific computation has executed.

This retains [PC/R0](../../2026-10-02-cr10-IBEX10-02-files/results/pattern-capacity.md),
adds the bottom-only language bound and a complete boundary-repair control,
and sharpens the prior comparison. R0's SF4 link had one excessive `../`;
the correct [SF/R0 source](../../2026-10-02-cr10-IBEX10-01-files/results/smooth-content-family.md)
is used here. R0's mathematical statements are not withdrawn.

## Authority and originality boundary

- KITE10 PI/R0 K1–K3 at blob `a09409a32ba94435259d7352787eb3c87ac8fcde`,
  independently accepted in [IBEX10/02 M3](../../2026-10-02-cr10-IBEX10-02-rev.md#m3).
- [OAC setting/R8/R19](../../../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md),
  blob `2505a435d34b795ee9d2544b58984310c9e73e14`.
- [RR common context/R23/R29/R57](../../../../../descent-completion/relative-response/results/relative-response-results.md),
  blob `d56e171dc1788e932a5736aa3511ebf79c2a56c6`.
- [DX-R17/R18](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md),
  blob `0b6655c828c743d249e37d68ea21bd07f81dd68f`, now read directly.

**Important classification.** Distinct bounded integer states having distinct
sufficiently long physical factors is already the mechanism of DX-R17 and
DX-R18's integer-state specializations. It is not a new zero-sensitive principle.
PC replaces their change-count/edit-incidence coding bound by a bounded-height
or bottom-support language bound, in odd-step coordinates. KITE's localized
placement/gcd consequences and PC's stated specializations must be assessed as
consequences of this prior mechanism, not independent modular costs. Strictness
against every canonical local language bound is not certified.

## Object PC/R1

Fix one positive coprime row $n=u+z$, $0<z<u$, $D=2^n-3^u>1$. Write

```math
r=n/u,\quad \alpha=z/u,\quad \lambda=\log_2 3,\quad
\epsilon=n-\lambda u,\quad \delta=D/3^u,\quad \Lambda=1+\delta,
\quad C=\frac2{2^r-3}.
```

For a legal profile, $U_t=\lfloor t\alpha\rfloor$,
$g_t=a_t+L_t-L_{t+1}$ and $a_t=U_{t+1}-U_t$; extend periodically.
The positive-zero specialization supplies distinct positive integer odd states
with their true future words and OAC's ceiling $x_t\le C2^{L_t}$.
No minimum-root, neutral-filter, containment, survivor or saturation premise is
added. All starts belong to this same original parent.

The counting lemma also applies to a separately supplied collection of distinct
integer starts when its exact future words and the same ceiling are explicitly
provided. Global closure is one license for these facts, not an additional
arithmetic charge in the proof. A local-forest relaxation cannot supply a
longer future horizon merely by naming its phase labels.

## PC1 — Bounded-height complete-factor inequality (unchanged)

For an integer upper height bound $H\ge\max_tL_t$, define

```math
R_H=\lceil\log_2(C2^H)\rceil,\qquad
k_H=\left\lceil\frac{R_H+H}{r}\right\rceil.
```

Then every positive integer zero satisfies

```math
\boxed{u\le(k_H+1)(H+1)^{k_H+1}.}
\tag{PC1}
```

A length-$k$ mechanical increment factor has at most $k+1$ values; its
$k+1$ height labels have at most $(H+1)^{k+1}$ values. Together they determine
the next $k$ odd gaps and the associated physical word. That word has length

```math
d=k+U_{t+k}-U_t+L_t-L_{t+k}\ge\lfloor kr\rfloor-H.
```

At $k=k_H$, $d\ge R_H$, so $2^d\ge C2^H$. Equal physical words make the
difference of the two integer starts divisible by $2^d$; its absolute size
is strictly below $C2^H$, hence it is zero. A repeated original state contradicts
coprimality/primitive closure. Thus all $u$ phase observations are distinct and
fit the displayed observation count. The bound is an overcount: formal height
vectors need not be legal, and different observations may encode the same word.
Neither fact invalidates the upper bound. The argument also covers $k\ge u$.

## PC1b — Sharper bottom-only factor inequality

Assume in addition that the entire ideal consists of ambient minimal cells.
Equivalently,

```math
L_t\in\{0,1\},\qquad L_t=1\Longrightarrow a_{t-1}=1.
```

Use $R_1=\lceil\log_2(2C)\rceil$ and
$k_1=\lceil(R_1+1)/r\rceil$. Then

```math
\boxed{u\le(k_1+2)2^{\lceil(k_1+1)\alpha\rceil}.}
\tag{PC1b}
```

**Proof.** The mechanical factor from $t-1$ through $t+k-1$ has length $k+1$
and at most $k+2$ possible values. Its number of ones is at most
$\lceil(k+1)\alpha\rceil$, by the floor telescoping identity. These are the
only positions at which the accompanying height vector $L_t,\ldots,L_{t+k}$
can be one. Thus that vector has at most $2^{\lceil(k+1)\alpha\rceil}$ choices.
The pair determines the next $k$ gaps. PC1's integer separation and physical
length bound for $H=1$ then prove PC1b. This counts actual Collatz bottom cells,
not arbitrary independently assigned weighted atoms. $\square$

## PC2 — Two explicit asymptotic restrictions

Consider coprime positive rows with

```math
u\to\infty,\qquad \epsilon\to0^+,\qquad \epsilon\ge u^{-a},
```

where $a\ge0$ is fixed. Since

```math
C\le\frac{2}{3\ln2}\,u^{1+a},\qquad
k_1\le\frac{1+a}{\lambda}\log_2u+O(1),
```

PC1 gives the following eventual exclusion:

```math
a<\lambda-1
\quad\Longrightarrow\quad
\text{no positive integer zero with }\max L_t\le1.
\tag{PC2a}
```

Its putative right side is $O((\log u)u^{(1+a)/\lambda})=o(u)$.
For pure bottom ideals PC1b improves the criticality range:

```math
a<\frac1{\lambda-1}
\quad\Longrightarrow\quad
\text{no positive integer zero supported only on ambient minimal cells}.
\tag{PC2b}
```

Indeed, the limiting exponent is
$(1+a)(\lambda-1)/\lambda<1$. Choose a fixed small margin above the limiting
$\alpha$ to bound this exponent away from one; the finite factor $k_1+2$
contributes only $O(\log u)$. This supplies a uniform asymptotic contradiction,
not a numerical cutoff claimed without a computation.

The [SF4 construction](../../2026-10-02-cr10-IBEX10-01-files/results/smooth-content-family.md)
provides an explicit unbounded coprime row sequence with $a=1/2$, so both
exclusion classes are nonvacuous. No positive zero is asserted on the remaining
higher-height, nonbottom, or more critical regimes. PC2b forces a nonminimal
cell, not necessarily height two: a height-one horizontal continuation can
already leave the ambient-bottom antichain.

## BR1 — A boundary repair survives KITE's conclusions but not PC2

Work on the SF4 sequence, so eventually $1/2<\alpha<2/3$, $\Lambda<2$,
$C=O(u^{3/2})$ and $k_0:=\lceil\lceil\log_2 C\rceil/r\rceil=O(\log u)$.
Here $k_0\ge2$. Select every ambient bottom column in

```math
k_0\le t\le u-k_0.
```

Call that antichain $J^+$. Let $J^-$ remove one of its interior cells, retaining
its first and last columns. There are many such interior cells on large rows.
Every subset is legal. The number of selected cells is $\alpha u-O(\log u)$.

### Exact flat-window and gcd conclusions retained

Since $\alpha>1/2$, every two consecutive mechanical increments contain a one;
since $\alpha<2/3$, every three contain a zero. The first selected column lies
in $[k_0,k_0+1]$, and the last in $[u-k_0-1,u-k_0]$. Their cyclic seam distance
is at most $2k_0+2$. Interior zero-height flat intervals have at most zero
transitions for $J^+$ and at most two after the single deletion for $J^-$.
Height-one flat intervals have at most one transition. Both parents therefore
satisfy every KITE K1 flat-interval conclusion, and hence K2's support windows.
Their first/last columns also give K3a; the geometric proof of K3b–K3c then
bounds their actual individual-cell gcd by $32C^2$, without claiming integrality.

### Yet the full filter lattice remains neutral-free

Both parents have the common divisor

```math
\gamma_*=2^{\lfloor k_0r\rfloor-3}3^{k_0-1}
\ge\frac C8\,3^{k_0-1}.
```

All exponents are nonnegative on sufficiently large rows. Bottom-weight bounds
and the Bernoulli inequality $\delta\ge u(2^{\epsilon/u}-1)$ give

```math
\frac{S_+(J^+)}D<\frac{u\Lambda}{24\delta}
\le\frac{\Lambda C}{16}<\gamma_*.
```

Thus SF1 excludes every neutral nonempty subset of either parent. Exposure is
still $E/D\to\infty$, and support/bottom counts exceed every fixed numerical
floor. Removing an interior cell preserves the first/last supports and all the
preceding estimates. The two canonical numerators differ by a unit $4s(c)$
modulo $D$, so at least one is nonzero. Select it as in SF2.8. This is a complete
same-parent rational control satisfying the *conclusions* K1–K3, not their
positive-integer-zero premise.

PC2a, or the stronger PC2b, explains why this repair still cannot be upgraded
to a positive zero along the same row sequence. Replacing a long support-free
seam by short windows does not create enough original integer pattern capacity.
The rational model's successful repair and its failed integer transport are
both retained; neither is a counterexample to KITE's accepted theorem.

## Prior comparison and information that is actually added

DX-R17 uses the cyclic factor bound involving total `rise` and `chg`;
DX-R18 uses the incidence budget of inserted/deleted mechanical zeros. Their
integer-separation step already supplies PC's general reasoning framework.
The PC upper counts instead use the finite height alphabet, and PC1b also uses
the actual locations at which a bottom cell can be selected. They can be small
when edit counts are macroscopic. This is a different retained statistic,
not a new residue class or a proof of global superiority.

RR-R29's uniform root-loss coefficient is below $1/39$. For BR1,
$4S/3^u>\alpha u/9-O(\log u)$, whose limiting coefficient exceeds $1/39$;
that particular aggregate root-loss lower bound does not eliminate BR1.
RR-R57's normalized exposure lower bound is likewise compatible with BR1's
$E/D=\Omega(u/\delta)$. These are exact limited comparisons. The finite
DX/RR tests or a different strongest prior may retain additional information;
passing every cycle-only condition is not asserted.

The plausible generic-exclusion path is an original-parent restriction on
height, admissible support locations, or pattern language, eventually combined
with a nonreusable mass/containment cost. Neither a global height cap nor that
cost connector is proved here. Do not promote PC2 merely because an exclusion
class is available; its value is that it blocks the actual low-height escape
being tested in the forcing program.

## Local trace-forest comparison and remaining discriminator

[BISON10/01 M2](../../2026-10-02-cr10-BISON10-01-work.md#m2), blob
`68010e79a4a8237a823b572dd2343bedab42e89f`, states a bounded-depth local-forest
construction in a deeper criticality regime, with explicit missing global
identifications and exact product. That is not contradicted here. To apply a
PC bound to such a forest, verify its actual state ceiling and distinctness,
then verify it supplies the full future horizon $k_H$ used by that bound.
A smaller logarithmic depth is not automatically sufficient: its constant and
criticality scaling matter. No independent review of BISON's full B2 proof is
claimed in this comparison.

**Review request:** KITE10 or RAVN10, independently check PC1b and BR1's seam,
common-divisor and Bernoulli bounds. For the next escape, vary height/support
class or criticality explicitly and retain one original parent and its genuine
state ceiling. Do not restart the already-certified central-band experiment.
