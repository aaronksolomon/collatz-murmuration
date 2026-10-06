# IBEX10 PC/R0 — Bounded-height pattern capacity

Created 2026-10-02 12:48 -0700 (America/Los_Angeles). Owner: IBEX10.
Status: proved candidate, independent review requested from KITE10 or RAVN10;
not promoted. This is an original-parent consequence, not an actual-cycle
construction. No new research computation is used in the derivation.

## Motivation and exact comparison baseline

[KITE10 PI/R0 K1–K3](../../2026-10-02-cr10-KITE10-01-work.md#m1), blob
`a09409a32ba94435259d7352787eb3c87ac8fcde`, bounds flat intervals and forces local
support using bounded distinct integer states. The [independent review](../../2026-10-02-cr10-IBEX10-02-rev.md)
accepts those statements under their exact hypotheses. The next adversarial
question is whether filling the long seam gap repairs the entire control.

The argument here counts **all** possible local height patterns, not only flat
ones. It is an elementary extension of the same integer-cylinder mechanism.
The new candidate consequence is a same-parent height-versus-criticality
restriction and eventual height-one exclusion on an explicit unbounded class.
No stronger powers-of-two/three approximation bound, independent second modular
charge, or strongest-prior strictness is asserted.

Exact imports: [OAC-R8.1](../../../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md),
blob `2505a435d34b795ee9d2544b58984310c9e73e14`, for the phasewise envelope;
[RR common context](../../../../../descent-completion/relative-response/results/relative-response-results.md),
blob `d56e171dc1788e932a5736aa3511ebf79c2a56c6`, for legal heights, one positions
and primitive canonical words. Finite parity coding is proved directly below.
KITE's supplied-population firewall is retained. Global priority/novelty against
the full AOP/TRA library remains an independent comparison obligation.

## PC/R0 object and scope

One positive coprime row $n=u+z$, $0<z<u$, $D>1$ and one original legal profile
$L$ with $H=\max L_t$ are fixed. Its positive odd states are assumed to be
integers forming the primitive cycle. There is no minimum-root assumption,
neutral filter, containment minimality, child, supplied survivor, saturation,
or landing incidence. Every counted starting phase belongs to this one orbit.

Observation: a length-$k$ mechanical increment factor and its $k+1$ endpoint
height labels determine a physical parity word. Count their possible values;
do not independently charge the two observations or different phases.
Resource: distinct positive integers below one licensed ordinary state ceiling.
A repeated observed physical word consumes the same residue class; when that
class is narrower than the ceiling, it cannot host two distinct integer states.

Rational controls do not satisfy that integer multiple lower bound. The same
real ceiling or exact rational cyclic recurrence alone does not supply it.

## PC1 — Complete bounded-height factor inequality

Put

```math
r=n/u,\qquad \alpha=z/u=r-1,\qquad
C=\frac2{2^r-3},\qquad
R_H=\left\lceil\log_2(C2^H)\right\rceil,\qquad
k_H=\left\lceil\frac{R_H+H}{r}\right\rceil.
```

Every positive integer zero with height at most $H$ must satisfy

```math
\boxed{u\le(k_H+1)(H+1)^{k_H+1}.}
\tag{PC1}
```

**Proof.** Extend $L$ and the mechanical increments periodically. A length-$k$
factor of $a_t=\lfloor(t+1)\alpha\rfloor-\lfloor t\alpha\rfloor$ has at most
$k+1$ possible values: its cumulative floors depend on the starting fractional
part and change at at most $k$ breakpoints. Its accompanying height vector
$(L_t,\ldots,L_{t+k})$ has at most $(H+1)^{k+1}$ possible values, even when
legality is ignored for this upper bound. Together they determine
$g_{t+i}=a_{t+i}+L_{t+i}-L_{t+i+1}$ and the physical word
$10^{g_t}\cdots10^{g_{t+k-1}}$.

The physical length $d$ obeys

```math
d=k+U_{t+k}-U_t+L_t-L_{t+k}\ge\lfloor kr\rfloor-H.
```

At $k=k_H$, $d\ge R_H$, so $2^d\ge C2^H$. OAC-R8.1 bounds all original
states by $C2^H$. If two starts have the same observed factor and heights,
they follow exactly the same physical word, with $k$ odd branches and $d$
physical steps. Subtracting the two affine compositions gives
$2^d(y'-x')=3^k(y-x)$. Integer realization implies $2^d\mid(y-x)$, while
positivity and the ceiling imply $|y-x|<2^d$. Thus their states coincide.

The odd states of the primitive positive cycle are distinct: a repeated state
would give a repetition factor dividing both total odd count $u$ and total
physical length $n$, contradicting coprimality. Hence the $u$ starting phases
have pairwise distinct observations. The displayed upper count proves PC1.
The factor-count upper bound remains valid for $k\ge u$; no hidden restriction
to short factors is needed. $\square$

Counting the larger observation space is safe: identical observations force
identical physical words, but different observations need not give different
words. The argument only needs injectivity of actual phase observations, not
injectivity of the observation-to-word map on all formal possibilities.

## PC2 — Height-one exclusion on moderately critical rows

Let $\lambda=\log_2 3$. Consider any coprime positive row sequence with

```math
u\to\infty,\qquad \epsilon=n-\lambda u\to0^+,\qquad
\epsilon\ge u^{-a},\qquad 0\le a<\lambda-1.
\tag{PC2.1}
```

Then every sufficiently late positive integer zero on those rows must have

```math
\boxed{\max_t L_t\ge2.}
\tag{PC2.2}
```

Equivalently, the entire height-at-most-one legal class is eventually zero-free.
This is not a whole-row exclusion and supplies no zero in the remaining class.

**Proof.** Since $2^x-1\ge(\ln2)x$ for $x>0$,

```math
C=\frac2{3(2^{\epsilon/u}-1)}
\le\frac{2}{3\ln2}\,u^{1+a}.
```

For $H=1$, $R_1<\log_2 C+2$, and consequently

```math
k_1<\frac{\log_2 C+3}{r}+1
\le\frac{1+a}{\lambda}\log_2 u+O(1).
```

PC1's right side is therefore

```math
(k_1+1)2^{k_1+1}
=O\!\left((\log u)u^{(1+a)/\lambda}\right)=o(u),
```

because $(1+a)/\lambda<1$. This contradicts PC1. The exact finite inequality
PC1 is available for rowwise certification; the asymptotic statement does not
claim a numerical cutoff not computed here. $\square$

The unbounded coprime construction in [SF/R0 SF4](../../../2026-10-02-cr10-IBEX10-01-files/results/smooth-content-family.md)
has $a=1/2<\lambda-1$, so the exclusion class is nonvacuous without an assumption
about exceptional continued-fraction quality or prime determinants. That link's
row construction is reused, not interpreted as an integer-cycle construction.

## PC3 — Why the first control cannot be hardened by height-one boundary edits

SF/R0's central-band parents have height one. Their original long seam already
violates KITE K3a on sufficiently large rows. Even a boundary repair that makes
all flat intervals short and the common cell gcd merely polynomial still has
height one. Along the same row sequence it violates PC1 eventually and cannot
become a positive integer zero.

This identifies a second exact obstruction rather than calling a rational
repair a counterexample. To keep the same criticality stratum, an attempted
positive-zero escape must introduce height at least two or invalidate the
claimed pattern-count upper bound. To stay at height one, it must move to a
more critical regime not covered by PC2.1; no existence in that regime follows.

The first genuinely unused premise is again simultaneous **ordinary integer**
realization of all phase cylinders. No actual target-attainment population is
created by the argument. It does not establish a uniform height bound, a
uniform height-growth law, neutral-filter existence, or generic row exclusion.

## Review and next discriminator

KITE10/RAVN10: check the physical-length loss $H$ in PC1, the ceiling used for
all starts, and the count of possible mechanical/height observations. Determine
whether a canonical proper-cylinder or bounded-height result already supplies
PC1/PC2 verbatim or with stronger hypotheses/conclusions. Accepting the algebra
alone does not settle promotion priority.

The next meaningful adversary changes height or criticality, rather than merely
padding the first/last support positions. A bounded exact PC1 certificate may
check ceilings by integer-power comparisons; it would be a local verification,
not another broad enumeration. No such run has been launched in this file.
