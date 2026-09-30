# PUMA7/01 bounded run record

Created: 2026-09-29 16:05 -07:00 (America/Los_Angeles).
Owner: PUMA7.
Purpose: bounded adversarial calibration of candidate P4 against canonical CBR-R32.9.

## Planned run

Domain: eligible coprime rows with $2^{u+z}-3^u>1$, initially $2\le u\le12$;
legal bridge physical-gap words generated exactly from the canonical mechanical
increments by the recurrence $L_{t+1}=L_t+a_t-g_t\ge0$, with
$L_0=L_u=0$. This is a legal-carrier search only; divisibility
$D\mid\rho(w)$ and actual integer-cycle states are deliberately **not** imposed.

Predicate: compare the canonical CBR-R32.8/R32.9 necessary test with PUMA7
P4.10-P4.12 on the same row, exact gap histogram/transition word and supplied
strict state ceiling $B$. Seek a carrier on which CBR-R32.9 passes while
P4.12 fails. Such a result demonstrates strictness of the relaxation only,
not existence or exclusion of a zero.

Ceilings: scan integer $B$ from 4 through 512 unless a smaller witness is
found early. Numeric limits: $u\le12$; no open-ended search. Enumerate legal
gap words recursively and stop after the first compact strictness witness,
while retaining aggregate counters.

Implementation: Python 3 standard library only, exact integer arithmetic;
no external services or dependency installation. The script independently
implements $m(g)=v_3(2^g-1)$, CBR-R25.3/R32.6-R32.9 and P4.1-P4.12.
Intended evidence: a minimal/small explicit legal gap word and exact capacities,
or a bounded negative result motivating a pivot. Candidate evidence only;
independent semantic review remains required.

Command-equivalent: run the recorded Python enumeration in the current analysis
environment with the above bounds. Checkpoints: row, legal-word count, first
strictness witness if found.

## Outcome — 2026-09-29 16:12 -07:00

The bounded search found strict P4-vs-CBR-R32 carriers, but the adversarial
strongest-prior follow-up materially narrows their significance.

Preferred compact calibration:

- eligible row: $(u,z)=(8,5)$, $D=1631$;
- mechanical increments: $(0,1,0,1,1,0,1,1)$;
- nonmechanical legal physical-gap word:
  $(0,0,0,1,1,1,1,1)$;
- bridge heights:
  $(0,0,1,1,1,1,0,0,0)$, so $M=1$;
- $m_{\rm mech}=14501/1631$ and the canonical CBR-R29 same-source
  ceiling gives $B=\lceil2^{M+1}m_{\rm mech}\rceil=36$;
- $\rho(w)=10865>D$, but $D\nmid\rho(w)$: this is a legal-carrier
  calibration, not an integer zero.

Canonical CBR-R32 has one positive odd gap value $g=1$ with $n_1=5$,
$K_1=3$ and repair tail caps
```math
(Q_1,Q_2,Q_3)=(5,2,1).
```
There is no surcharge, so $H_{\max}=0$, and CBR-R32.9 attains exactly
$5+2+1=u=8$: the relaxation passes.

For P4 at $k=1$, all five current gaps belong to the one class
$\gamma=(0,1\bmod2)$. Four are followed by $h=1$ and one by $h=0$.
The exact-next-gap successor capacities are
```math
\min(4,\lceil36/(2^3\cdot3)\rceil)=2,\qquad
\min(1,\lceil36/(2^2\cdot3)\rceil)=1.
```
Thus $\widehat Q_1=3$ instead of $Q_1=5$; the later tails remain
$\widehat Q_2=2,\widehat Q_3=1$. Hence
$\widehat C_{\rm CRT}=6<u$, so P4 excludes this supplied bridge/window.

This establishes that P4 is not merely an algebraic rewriting of CBR-R32.

**Strongest-prior adversarial result.** The same calibration is already
excluded by CBR-R29.1: $3^3\ge2^M m_{\rm mech}$, while the cyclic
length-3 gap factors are not all distinct. I therefore added a bounded
follow-up requiring the canonical same-source ceiling, enough coarse
three-free state capacity ($B\ge3u$), and CBR-R29 factor uniqueness.
Across 98,655 nonmechanical legal words in the recorded eligible rows
$u\le12$ (discarding cases with canonical $B>512$), **no** carrier was
found for which CBR-R32 passed and P4 failed while CBR-R29 also passed.
This is computational evidence only, not a dominance theorem.

An earlier first-hit scan within the same recorded bounds found the smaller
legal carrier $(u,z)=(5,3)$, $g=(0,0,1,1,1)$, $B=15$ after 4,501
bridge/ceiling evaluations. The $(8,5)$ calibration is retained instead
because $B=36$ is the canonical same-source ceiling and coarse three-free
packing is not itself contradictory.

No actual-zero divisibility was imposed in the search. The result changes
PUMA7's next action: seek a restriction that can beat or complement
CBR-R29, rather than promoting P4 as a generic closure route.

## Planned P5 extension — 2026-09-29 16:18 -07:00

Domain remains inside the existing bounded run limits. Test the binary-gap
subclass $g_t\in\{0,1\}$ on eligible legal bridges with $u\le12$ and the
canonical same-source ceiling
$B=\lceil2^{M+1}m_{\rm mech}\rceil\le512$.

Predicate: find a nonmechanical legal bridge for which the applicable
CBR-R29 factor-uniqueness condition is satisfied, but the analytic P5 binary
criterion
```math
2^k<z,\qquad B\le8\cdot3^k
```
fires for some $k<u$. Record the smallest compact example in enumeration
order. This is a bounded strictness calibration, not a zero search; no
$D\mid\rho(w)$ condition is imposed.

Implementation: reuse the exact legal-word generator already recorded; no
new dependencies or larger numeric limits.


## Planned ENT strictness carrier search — 2026-09-29 18:18 -07:00

Purpose: find a compact **legal binary-gap bridge** certifying that
PUMA-ENT adds a restriction after actual CBR-R29 factor uniqueness is imposed.

Domain:
- eligible coprime rows with $2^{u+z}-3^u>1$;
- $2\le u\le20$;
- physical gap words $g_t\in\{0,1\}$ with exactly $z$ ones;
- exact legality from $L_{t+1}=L_t+a_t-g_t$, $L_0=L_u=0$.

For each legal bridge:
1. compute $M$, exact $m_{\rm mech}$ and $S=2^Mm_{\rm mech}$;
2. set $r_S=\lceil\log_3S\rceil$ exactly by integer/rational comparisons;
3. require $r_S<u$ and actual cyclic factor complexity
   $p_{\mathbf g}(r_S)=u$, so the bridge **passes the CBR-R29 factor
   requirement** at its first forced depth;
4. test the exact binary ENT necessity
   ```math
   u\le2^{H_2(z/u)r_S}.
   ```
Seek the first carrier violating step 4.

This is a legal-carrier calibration only. It does **not** impose
$D\mid\rho(w)$ or assert an integer cycle. The intended evidence is strict
method separation: CBR-R29 factor uniqueness actually holds on the carrier,
while the entropy refinement would reject an integer-zero realization.

Limits: enumerate at most all binary words for eligible rows $u\le20$ and
stop at the first compact witness. Python standard library only; exact
Fractions for row/state-scale arithmetic. No external services or paid calls.


## ENT strictness search outcome — 2026-09-29 18:24 -07:00

The planned search completed over all eligible rows with $u\le20$.

Counters:
- legal binary-gap words examined: **14,410**;
- words with $r_S<u$ and actual CBR-R29 factor uniqueness
  $p_{\mathbf g}(r_S)=u$: **331**;
- ENT violations among those: **0**.

The closest value of
```math
\log_2u-H_2(z/u)r_S
```
was about $-0.251629$, at $(u,z)=(3,2)$ with
$\mathbf g=(0,1,1)$, $M=0$, $m_{\rm mech}=23/5$, $r_S=2$.

More importantly, the intended search target is now recognized as
**logically impossible**, not merely absent in this bounded census:
ENT.1 is proved directly from the exact condition
$p_{\mathbf g}(r)=u$. Therefore an actual gap word that passes CBR-R29
uniqueness necessarily satisfies the entropy cardinality inequality.

**Correct interpretation:** ENT is a nontrivial scalar/structural corollary
of CBR-R29 uniqueness, improving the published coarse $2^r$ projection,
but it is not an independent same-bridge arithmetic gate beyond the full
CBR-R29 theorem. The computation is retained only as a sanity check of the
finite formulas.

Checker:
[entropy_carrier_search.py](code/entropy_carrier_search.py).


## Planned P15 same-bridge R29 realization search — 2026-09-29 18:29 -07:00

Purpose: test whether the two-step future congruence P15 has a **legal
same-bridge strictness witness** beyond the full CBR-R29 factor-uniqueness
condition, not merely a scalar parameter gap.

Domain:
- eligible coprime rows with $D=2^{u+z}-3^u>1$;
- $2\le u\le22$;
- exact binary physical-gap words $g_t\in\{0,1\}$ with exactly $z$ ones;
- canonical legality $L_{t+1}=L_t+a_t-g_t\ge0$, $L_0=L_u=0$;
- nonmechanical words only.

For each bridge compute exact
```math
S=2^M m_{\rm mech}.
```
Seek an integer $1\le k<u-3$ such that:

1. P15 is in its strict two-step transition strip:
   ```math
   9\cdot3^k<S\le16\cdot3^k;
   ```
2. the binary P15 firing population contradicts the bridge:
   ```math
   2z-u>2^k;
   ```
3. actual CBR-R29 passes at its first forced factor depth. In this strip
   $\lceil\log_3S\rceil=k+3$, so require
   ```math
   p_{\mathbf g}(k+3)=u.
   ```
   Distinct cyclic factors at this depth imply distinctness at every larger
   depth, hence the actual R29 factor condition is satisfied.

This search deliberately does **not** impose $D\mid\rho(w)$ or CBR-R20
root-band passage. A hit certifies legal same-bridge strictness over the
full CBR-R29 factor requirement only; integer-zero existence and applicable
R20/root gates remain separate debts.

Limits: exhaustive binary legal words through $u=22$ or stop on first compact
hit. Python standard library and exact rational arithmetic only. Record row,
gap word, height profile, $S$, $k$, exact factor count and numerator
divisibility status for calibration.


## P15 same-bridge R29 search outcome — 2026-09-29 18:36 -07:00

The recorded exhaustive binary search through $u\le22$ completed.

Counters:
- eligible rows reached by the search: **62**;
- binary words inspected after row-level P15 firing preselection:
  **1,192,396**;
- nonmechanical legal binary bridges: **56,926**;
- bridge/$k$ evaluations in the strict scalar strip
  $9\cdot3^k<S\le16\cdot3^k$: **9,936**;
- hits also satisfying the actual first-forced CBR-R29 condition
  $p_{\mathbf g}(k+3)=u$: **0**.

The closest factor-complexity ratio was $19/21$ on row $(u,z)=(21,13)$,
at $k=2$, $M=3$, with
```math
S=
\frac{547990534136}{6719515981}
\approx81.5521,
```
inside the strip $81<S\le144$. One representative legal gap word is
```text
001101000011111110111
```
with height profile
```text
0,0,1,0,0,1,0,1,1,2,3,2,2,2,1,1,0,0,1,0,0,0.
```
Its candidate numerator is not divisible by $D$; as throughout this run,
integer-zero membership was not imposed.

**Disposition.** The search supplies no same-bridge strictness witness for
P15 over the full CBR-R29 factor condition in the binary subclass through
$u=22$. It does not prove domination: length-$(k+3)$ uniqueness only implies
multiplicity at most two for a length-$(k+2)$ binary factor, whereas P15's
future-CRT condition can force multiplicity one. But legality plus the
state-scale strip strongly suppress the required factor complexity in this
bounded census.

This is a method warning. P14/P15 remain candidate arithmetic lemmas, but a
generic headline requires either a proof that a nonbinary carrier activates
them or a theorem separating their future-parity constraint from the R29
factor-complexity consequences.

Checker:
[p15_binary_r29_search.py](code/p15_binary_r29_search.py).


## Planned P15 low-nonbinary realization extension — 2026-09-29 18:43 -07:00

Extend the preceding same-bridge test in two directions:

1. include the valid P14 boundary $k=0$, where the incoming word is empty,
   future $11$ fixes the center state modulo $32$, and the strict ordinary
   factor-packing strip is $9<S\le16$;
2. enumerate general legal bridges with small nonbinary excess
   $e=z-s$, not only binary gap words.

Domain:
- eligible coprime rows, $3\le u\le18$;
- legal bridges generated exactly by
  $0\le L_{t+1}\le L_t+a_t$, $L_0=L_u=0$;
- retain only profiles with $e$ small enough that P15.7 can actually
  contradict:
  ```math
  2z-u-(k+4)e>2^k
  ```
  for at least one $0\le k<u-3$.

For every retained bridge and such $k$, require:
```math
9\cdot3^k<S=2^Mm_{\rm mech}\le16\cdot3^k,
```
and test the actual first-forced CBR-R29 condition
```math
p_{\mathbf g}(k+3)=u.
```
A hit is a legal same-bridge separation between P15 and the full R29
factor requirement. Divisibility $D\mid\rho(w)$ and CBR-R20/root passage
remain deliberately untested.

Enumeration is bounded to $u\le18$ and prunes partial paths whose accumulated
nonbinary excess already exceeds the row's maximum P15-compatible value.
Standard-library Python, exact rational arithmetic, stop at first compact hit.


## P15 low-nonbinary realization outcome — 2026-09-29 18:49 -07:00

The recorded extension through $u\le18$ completed.

Counters:
- eligible rows with a potentially firing P15 depth: **40**;
- low-excess legal profiles generated after exact partial-path pruning:
  **328,118**;
- profile/$k$ evaluations satisfying both the P15 contradiction and scalar
  strict strip $9\cdot3^k<S\le16\cdot3^k$: **32,171**;
- hits also satisfying actual first-forced CBR-R29 factor uniqueness
  $p_{\mathbf g}(k+3)=u$: **0**.

The closest factor-complexity ratio was $14/16$ on row $(u,z)=(16,13)$,
at the newly included $k=0$ boundary, with $e=2$, $M=3$ and
```math
S=\frac{5683121320}{493824191}\approx11.5084
```
inside $9<S\le16$. A representative legal gap word is
```text
0111101000121112
```
with height profile
```text
0,0,0,0,0,0,0,0,1,2,3,2,1,1,1,1,0.
```

**Disposition.** No bounded same-bridge P15-vs-full-R29 realization was found
even after adding $k=0$ and low nonbinary excess. This is not a proof of
domination. It motivates an analytic strongest-prior comparison: under
$p_{\mathbf g}(k+3)=u$, repeated clean $(\alpha,11)$ factors can survive only
by taking distinct next-gap symbols, which themselves consume the same
nonbinary excess $e$. Quantifying that extension cost is the next
discriminator.

Checker:
[p15_low_excess_search.py](code/p15_low_excess_search.py).


## Planned P14 binary high-weight future-block census — 2026-09-29 19:05 -07:00

Purpose: test broader P14 future-block selections for a legal same-bridge
strictness witness after the $\ell=2$, $\beta=11$ searches failed.

Domain:
- eligible coprime rows, binary physical-gap bridges, nonmechanical;
- $u\le22$;
- future lengths $\ell=2,\ldots,6$;
- for each $\ell$, select future binary blocks of Hamming weight
  ```math
  w\ge m_\ell
  :=
  \left\lfloor\ell\log_2(3/2)\right\rfloor+1.
  ```
  Let
  ```math
  A_\ell=\sum_{j=m_\ell}^{\ell}\binom{\ell}{j}
  ```
  be their number of possible future types.

For a past length $k\ge0$, P14 makes every selected $(\alpha,\beta)$ class
multiplicity one under the common threshold
```math
S=2^Mm_{\rm mech}
\le2^{\ell+m_\ell}3^k.
```
Thus the actual selected future-block population $N_{\ell}$ must satisfy
```math
N_\ell\le A_\ell2^k.
```
Seek legal bridges violating this population bound in the strict arithmetic
strip
```math
3^\ell3^k<S\le2^{\ell+m_\ell}3^k.
```

Because $2^{\ell+m_\ell}<3^{\ell+1}$ for these $\ell$, the first CBR-R29
forced uniqueness depth in the strip is $r=k+\ell+1$. Require the **actual**
condition
```math
p_{\mathbf g}(r)=u
```
so a hit is a same-bridge separation over the full R29 factor requirement.

No $D\mid\rho(w)$ or CBR-R20 root-band condition is imposed. Bounded
standard-library Python, exact row/state arithmetic, stop at first hit.


## P14 binary high-weight census outcome — 2026-09-29 19:12 -07:00

The recorded binary census through $u\le22$, future lengths
$\ell=2,\ldots,6$, completed.

Counters:
- eligible rows: **62**;
- binary words inspected: **1,192,469**;
- nonmechanical legal binary bridges: **56,933**;
- selected future-population / strict-strip evaluations: **33,800**;
- hits satisfying actual first-forced CBR-R29 uniqueness: **0**.

The closest carrier reached factor complexity $21/22$:
```math
(u,z)=(22,13),\quad
M=1,\quad
S=\frac{352172882170}{2978678759}\approx118.2312.
```
For the $\ell=2$ selection it has $m_\ell=2$, $A_\ell=1$,
$k=2$, selected future population $N_\ell=7$, and first forced R29
depth $r_0=5$, where $p_{\mathbf g}(5)=21$ rather than $22$.
One representative gap word is
```text
0101011001110001101111
```
with height profile
```text
0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,1,1,1,1,1,0,0,0.
```
The same census also produced $21/22$ near misses for the $\ell=4$
selection; $\ell=3$ reached $19/21$. No qualifying strict-strip evaluation
occurred for $\ell=5,6$ within this bounded domain.

**Disposition.** Broadening from exact future $11$ to every supercritical
binary future block did not locate a legal same-bridge separation from the
actual CBR-R29 factor requirement through $u=22$. The one-factor deficit in
the closest examples makes legal factor realization—not local CRT capacity—
the present bottleneck.

This remains bounded evidence only. P14's analytic CRT statement and the
P16 local prior separation are not refuted.

Checker:
[p14_binary_future_search.py](code/p14_binary_future_search.py).
