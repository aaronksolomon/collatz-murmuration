# Unbounded Trajectories Directions 02 — Charged Open Descent

Date: 2026-08-02

Last reconciled: 2026-08-03

Status: frozen working direction; superseded 2026-08-12; not a proof claim

Superseded by:
[Direction 03](./ut-directions-03.md)

Supersedes:
[`ut-directions-01.md`](./ut-directions-01.md)

Epoch-opening reconciliation snapshot:
[`ut-charged-open-descent-reconciliation-2026-08-02.md`](../snapshots/ut-charged-open-descent-reconciliation-2026-08-02.md)

## 1. Objective And Epoch Change

The objective is to exclude every hypothetical unbounded positive Collatz
trajectory. Direction 01 organized the problem around selected effective
prefix ceilings $F_{\mathrm{eff}}$, cumulative AB loss, and loss-avoidance
rigidity. Those identities and finite calibrations remain valid, but
UT-R6--UT-R30 now give a sharper theorem-facing reduction based on canonical
suffix minima, exact positive Syracuse descent, rational shadows, and the
endpoint-charged SDP loss ladder.

The active strategic choice is:

> Split a least-unbounded suffix-minimum tail into the infinite
> supercritical-ballot branch and the first-positive-denominator branch. On
> the latter, attack multi-block correction rescue and the charged SDP
> geometry in parallel. Keep the endpoint charge as explicit data: it has a
> high-order torsion class, a $24D$ rung structure, an inhomogeneous flat-core
> equation, and an exact mixed-radix contact.

The new SDP/SDN loss ladder is useful before cyclic closure. Its positive
mass identity, neutral-filter spacing, temporal bottom rules, sheet-seam
budget, and positive-filter carry algebra do not require $D\mid\rho(w)$.
They now give an all-row bottom/wrap reduction, square-root bottom and rung
growth, a two-sided carry lock, and a finite two-bottom horizon. The full-zero
cofactor and cycle-closure conclusions remain at their proved endpoint-zero
scope. UT-R25 rederives a nonzero endpoint-charge resultant on the coprime
nonterminal consecutive-core domain, while UT-R30 records the correct
inhomogeneous cofactor residue on noncoprime rows.

No result in this direction proves boundedness.

## 2. Status And Evidence Discipline

This document uses:

- $[\mathrm P]$ for repository-proved or imported-proved statements under
  their stated hypotheses;
- $[\mathrm C]$ for computer-assisted proved statements on an exact finite
  domain;
- $[\mathrm E]$ for finite or sampled empirical findings;
- $[\mathrm O]$ for open theorem interfaces;
- $[\mathrm N]$ for falsified or insufficient mechanisms; and
- $[\mathrm H]$ for explicitly heuristic program interpretations.

The governing sources are:

| Source | Role |
|---|---|
| [`unbounded-trajectories-results.md`](../unbounded-trajectories-results.md) | `UT-R1`--`UT-R30`, exact hypotheses, proofs, and the open boundary. |
| [`unbounded-trajectories-emp-results.md`](../unbounded-trajectories-emp-results.md) | Durable finite and sampled findings only. |
| [`unbounded-trajectories-work-02.md`](../unbounded-trajectories-work-02.md) | Active append-only theory, computation, audit, and reconciliation history. |
| [`sources.md`](../sources.md) | External bibliography and exact import locators. |
| [`signed-descent-polygon-results.md`](../../integer-admissibility/descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md) | Coprime positive mass, semimodule/filter, loss-ladder, and no-wrap mechanics. |
| [`signed-descent-noncoprime-results.md`](../../integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md) | Full-sheet positive lift and noncoprime scope boundary. |
| [`charged-order-ideal-results.md`](../charged-order-ideal/charged-order-ideal-results.md) | All-row charged transport, ballot boundary, protected sheet seams, and the proper-power charge gate. |
| [`theory-result-index.md`](../../theory-result-index.md) | Canonical discovery index for named proved results. |

Directions select work; they do not broaden theorem scope. UT-R26 now proves
the temporal bottom reduction for ordinary and full-sheet profiles, but this
does not classify pure strict-interior or mixed sheet-neutral filters.
COI-R2 now makes the exact neutral-child transport and ballot criterion
all-row and proves that every internal seam-bottom cell lies in the protected
barrier.  It does not transport the original unbounded tail or turn an
earlier positive-denominator prefix into a state below the source root.
UT-R25 is a charged resultant theorem only on its stated coprime,
nonterminal consecutive-core domain, and its current height bound is not an
exclusion. UT-R30's physical cofactor relation is inhomogeneous; the
full-zero conclusions of SDN-R7h--SDN-R7i remain unavailable.

## 3. Established Program Spine

1. $[\mathrm P]$ If any positive orbit is unbounded, UT-R6 supplies a least
   unbounded start and a strictly increasing suffix-minimum ladder tending to
   infinity. The orbit has no repeats.
2. $[\mathrm P]$ UT-R17 strengthens every ladder point: its first $\Psi_+$
   block is bare expanding, the point is $3$ modulo $4$, and every ladder
   increment is a positive multiple of four.
3. $[\mathrm P]$ UT-R9 gives the exact branch split. Either every prefix is
   supercritical, or the first positive denominator is an ending-zero top-row
   crossing with $n=\lceil u\lambda_3\rceil$ and an explicit near-resonance
   bound.
4. $[\mathrm P]$ On the crossing branch, UT-R8 makes the rational shadow
   dominate the physical no-drop segment. UT-R13 identifies the physical
   root as the unique shadow minimum and legal maximum-walk root.
5. $[\mathrm P]$ UT-R10 gives the exact $\Psi_+$ drift/correction identity.
   UT-R11 excludes every nontrivial nondecreasing positive-denominator
   one-block transition, so every subcritical climb is genuinely multi-block.
6. $[\mathrm P]$ UT-R12 proves that an open descent path has no Smith torsion;
   cyclic $D$-torsion is created only by endpoint identification. It also
   gives the endpoint-charge identity and two-sided CRT pin.
7. $[\mathrm P]$ UT-R13 gives the exact closure-free balance

   ```math
   \frac D{2^n}m
   +e
   +\frac{W_{\mathrm{row}}(I(L))}{6\cdot2^n}
   <\frac u3,
   ```

   with $e=x_n-m>0$. Hence $e<u/3$ and
   $u-3e>0.003mn^{-13.3}$.
8. $[\mathrm P]$ UT-R14 places every fixed endpoint-charge fiber on a
   $24D$ ladder with at most one rooted profile per rung. On coprime rows it
   gives the wrap / one-bottom / exceptional multi-bottom no-wrap trichotomy.
9. $[\mathrm P]$ UT-R15 gives the inhomogeneous coprime equations

   ```math
   \mathcal P_L(\gamma)\equiv3e,
   \qquad
   C_L(\gamma^{-1})\equiv6e(1-\gamma^{-1})
   \pmod D,
   ```

   On the same charged system, COI-R2 promotes the neutral-filter translation
   and ballot criterion to every gcd row: removing normalized mass $rD$ sends
   $(j,x,x+e)$ to $(j-r,x+4r,x+4r+e)$.  The lifted charge $e$ and the affine
   quantities $x+4j$ and $x+e+4j$ are invariant.  Every internal sheet-seam
   bottom cell is protected, so a ballot-safe filter avoids the distinguished
   bottom seam antichain.
10. $[\mathrm P]$ UT-R16 upgrades the quarter-cut suffix pin to an exact
    two-sided no-lift contact for $n\ge505$.
11. $[\mathrm P]$ UT-R18 proves that the endpoint-charge obstruction has
    additive order $D/\gcd(D,e)>3D/u$.
12. $[\mathrm P]$ UT-R19 pins both temporal ends of every decoded charged
    rung, preserves its gcd type along the ladder, and separates
    endpoint-charge nonprimitivity from charged-ground nonprimitivity prime
    by prime.
13. $[\mathrm P]$ UT-R20 forces every comparable charged-rung pair through
    an exact dyadic--ternary carry corridor. Adjacent comparability requires
    $\varepsilon\ge\log_2(28/27)$, and the first dyadic order gives a
    carry-lock certificate.
14. $[\mathrm P]$ UT-R21 gives a charged-ground support wall below $48$
    phases, forces $\varepsilon>\log_2(49/48)$ and a ballot barrier of size at
    most $47$ there, and collapses every one-bottom profile to a singleton or
    two adjacent cells. The cycle-only SDP support floors are not imported.
15. $[\mathrm C]$ UT-R11's one-block theorem is uniform by analytic finite
    reduction plus exact enumeration. $[\mathrm E]$ UT-E1's two disjoint
    panels found no multi-block correction rescue, but that observation is
    finite only.
16. $[\mathrm P]$ UT-R22 forces
    $n\le(2\sigma(L)+2)B_{\sigma(L)}(n)$, hence square-root-scale bridge
    support, an additive all-row endpoint-slack floor, and an explicit
    charged-level lower bound.
17. $[\mathrm C]$ UT-R23 combines an analytic factor-complexity tail with
    the exact sparse certificate through $u=500$ and excludes both temporal
    one-bottom shapes without using no-wrap or gcd-one. UT-E2 retains the
    broader finite census as empirical calibration; the theorem cites the raw
    certificate directly.
18. $[\mathrm P]$ UT-R24 transfers the charged seam budget, physical seam
    count, unconditional exclusion of filters supported on the distinguished
    bottom seam antichain, and exact prefix-carry pin to positive noncoprime
    rows. The SDN-R7c cofactor floor does not transfer.
19. $[\mathrm P]$ UT-R25 gives a nonzero integer resultant divisible by $D$
    for every coprime nonterminal consecutive-core profile. Its current
    Hadamard bound is an arithmetic gate, not yet a contradiction.
20. $[\mathrm C]$ UT-R26 proves the all-row temporal bottom formula,
    $\sigma(L)\le2b$, and $b\ge2$. Typed no-wrap forces
    $j\in\{0,1\}$, while every rising first crossing with
    $n\ge65{,}536$ is nonzero, wrap, and on $j\ge2$, independently of gcd.
21. $[\mathrm P]$ UT-R27 strengthens the all-row bottom floor to
    $b>\tfrac12\sqrt n-O(\log n)$ and supplies an independent bottom-weight
    endpoint-slack floor. Every no-wrap crossing satisfies
    $\varepsilon>\log_2(49/48)$ and $u>3m/49+3e$.
22. $[\mathrm P]$ UT-R28 forces
    $n<65{,}536(j+1)^2$ on every charged rung and gives simultaneous support,
    bottom-weight, least-bottom, endpoint-slack, and mechanical-trough floors
    on wrap profiles.
23. $[\mathrm P]$ UT-R29 transfers the fixed-charge phase pins, comparable-
    rung corridor, skip windows, two-sided parent carry lock, and charged-atom
    equivalence to every positive row.
24. $[\mathrm P]$ UT-R30 classifies the two-bottom support of a nonzero
    physical rising first crossing, proving $\sigma(L)\le4$, $H_L\le2$, and
    $n<2048$. On noncoprime rows it gives the exact charged cofactor
    congruence and proves
    $D_{\mathrm{cof}}\nmid S_c$, which blocks the principal full-zero
    SDN-R7h--SDN-R7i transfers.

## 4. Exact Frontier Reduction

### Branch A — Infinite Supercritical Ballot Tail

If no positive-denominator prefix occurs from a suffix minimum, then

```math
u_t>\frac{t}{\lambda_3}
\qquad(t\ge1).
```

UT-R17 still applies: the first $\Psi_+$ block from every suffix minimum is
bare expanding and begins at a state congruent to $3$ modulo $4$. This branch
cannot be dismissed as a missing-window artifact; it is an exact infinite
parity/cylinder problem.

### Branch B — First Positive-Denominator Crossing

Let $L$ be the unique legal bridge at the crossing. Using ordinary weights
on coprime rows and full-sheet weights otherwise, the following typed classes
are exhaustive:

1. $L=0$: a mechanical charged hit;
2. $L\ne0$ and
   $S_c(I)-\kappa_{\min}^{\mathrm{row}}(I)\ge D$: wrap / skip-multiple
   geometry;
3. $L\ne0$, no-wrap, and $b_{\min}^{\mathrm{row}}(I)=1$: a singleton or
   adjacent two-cell bridge, excluded on every gcd branch by UT-R23--UT-R26;
   or
4. $L\ne0$, no-wrap, and $b_{\min}^{\mathrm{row}}(I)\ge2$: charged level
   $0$ or $1$ with

   ```math
   u>\frac{3m}{49}+3e,
   \qquad
   \varepsilon>\log_2\frac{49}{48}.
   ```

The one-bottom class is empty on every row. For $n\ge1400$, UT-R9 excludes
the mechanical class, and for $n\ge65{,}536$, UT-R26 excludes every no-wrap
class. Thus every rising first crossing beyond that horizon is nonzero, wrap,
and on charged level at least two. Below it, the residual classes are wrap, a
finite mechanical front, and multi-bottom no-wrap profiles. UT-R30 confines
the entire two-bottom subfront to $n<2048$; every no-wrap profile with
$n\ge2048$ therefore has at least three bottoms.

Every decoded charged rung has exact first and last phase pins. A decoded
ground has fewer than $48$ supported phases, and every comparable lower rung
is confined to logarithmic front and terminal windows. UT-R27--UT-R29 add a
$\tfrac12\sqrt n-O(\log n)$ bottom floor,
$j+1>\sqrt n/256$, a two-sided parent carry lock, and an all-row charged-atom
criterion. Thus bounded-support, bounded-bottom, and fixed-rung geometries
cannot persist on large rows.

On noncoprime rows, the positive mass and fixed-charge ladder remain exact.
UT-R24 now controls the seam footprint and prefix carry and eliminates every
neutral filter supported on the distinguished bottom seam antichain. The
bottom reduction is no longer open; the sheet-specific residue is now the
pure strict-interior or mixed bottom-seam--strict-interior filter problem,
together with the inhomogeneous cofactor gate of UT-R30.

## 5. UT-02/D1 — Multi-Block Drift And Correction Rescue

$[\mathrm O]$ Prove that every no-drop $\Psi_+$ prefix with positive total
bare deficit must descend, or classify and eliminate the exact additive
correction rescue that prevents descent.

The theorem-facing identity is

```math
\log_2\frac{r_k}{r_0}
=-\Delta+\mathcal E,
\qquad
0<\mathcal E_i<\frac1{r_i\ln2}.
```

UT-R10 controls a rescue once $\Delta>0$ but does not force that sign.
UT-R11 closes one block only. The target is a multi-block valuation,
ordering, or telescoping theorem; another larger zero-rescue panel is not a
substitute.

An acceptable discharge is either:

- positive cumulative bare deficit followed by a uniform correction bound;
- a proof that every indefinitely no-drop segment is bare expanding at all
  cumulative horizons, followed by transfer to Branch A; or
- a finite structural classification coupled to an analytic tail.

## 6. UT-02/D2 — All-Row Charged Crossing Geometry

$[\mathrm O]$ Exclude the residual mechanical, wrap, and multi-bottom
no-wrap Branch B classes on every gcd row, or turn each into direct descent
or exact recurrence. One bottom is closed; two bottoms have an explicit
finite horizon and shape list.

### Mechanical charged hit

The zero bridge is excluded for nontrivial cycles, not for open paths. Use
the exact charged budget, cylinder residue, or quarter-cut contact to exclude
an open mechanical hit on the remaining finite front $n<1400$. Do not import
the cycle-only Knight conclusion.

### One-bottom no-wrap

$[\mathrm C]$ **Closed on every row by UT-R23--UT-R26.** The all-row temporal
bottom rule reduces this branch exactly to $L=e_p$ or
$L=e_p+e_{p+1}$, and the analytic factor-complexity tail plus exact finite
certificate excludes both. No larger sparse census is an active target.

### Wrap / skip-multiple

This is the lead infinite-row class: UT-R26 proves that every rising first
crossing with $n\ge65{,}536$ lies here on level $j\ge2$. Convert the
square-root-scale support and bottom floors, rung growth, endpoint slack,
factor injectivity, bridge coarea, or principal-cone paths into an exact
$24dD$ hit or a contradiction with the open mass budget. Geometry or
generator rank alone is insufficient; SDP-R18f contains explicit high-rank
no-neutral examples. Any actual hit must also obey UT-R29's all-row endpoint
phase pins, front/terminal corridor, skip barrier, and two-sided carry lock.

The exact alternative is now narrow: prove that a physical wrap contains a
proper dynamically usable filter of mass $24dD$, or show that every charged
atom with $S_c>D$ violates the endpoint, ballot, factor, rung-growth, or carry
constraints. A weight-order no-skip claim alone is false in the broader SDP
semimodule and is not an admissible premise.

On a coprime row, UT-R25 is an established inhomogeneous arithmetic gate
whenever a nonterminal consecutive core occurs. Sharpen its resultant height,
combine its divisibility with endpoint slack, or prove that wrap geometry
forces a controlled core. Its present Hadamard bound alone is not an
exclusion.

### Multi-bottom no-wrap finite front

Use the forced linear row length, the bottom-count bound

```math
b_{\min}^{\mathrm{row}}(I)<2^{1+z/u+\varepsilon}(u-3e),
```

and the level-$0/1$ restriction. UT-R26 confines this entire no-wrap class to
$n<65{,}536$. UT-R30 additionally confines two bottoms to $n<2048$ and gives
the complete connected/disconnected support list. This makes analytically
reduced exact certificates possible, but neither numerical horizon alone is
a tractable enumeration; broad enumeration of all bridge profiles is not
authorized by the reduction.

## 7. UT-02/D3 — Noncoprime Charged Sheet Geometry

$[\mathrm O]$ Close the genuinely sheet-specific part of Branch B: exclude
pure strict-interior and mixed bottom-seam--strict-interior neutral filters,
and exploit the physical inhomogeneous cofactor residue on the remaining
finite two-bottom shapes.

The positive mass, $24D$ spacing, fixed-numerator decoding, and fixed-charge
rungs already hold on every positive row. UT-R26--UT-R29 also supply the
all-row bottom reduction, no-wrap levels, horizons, bottom/rung growth, phase
pins, and carry lock. In addition, UT-R24 proves:

1. the total charged seam weight is at most $24(j+1)D$ on rung $j$;
2. the physical seam count is smaller than
   $4(u-3e)$, and a ground containing a seam requires
   $\varepsilon>\log_2(25/24)$;
3. every nonempty neutral filter supported only on the distinguished bottom
   seam antichain is impossible; and
4. a positive seam has the exact prefix carry
   $\nu_2=sn_0-h_s$, while a zero seam forces an extra carry and cannot be a
   physical return.

UT-R30 adds

```math
4S_c\equiv-2^ne\pmod {D_{\mathrm{cof}}},
\qquad
\gcd(S_c,D_{\mathrm{cof}})=\gcd(e,D_{\mathrm{cof}}),
\qquad
D_{\mathrm{cof}}\nmid S_c,
```

and reduces every two-bottom noncoprime survivor to one of ten connected
coefficients or a two-token disconnected congruence below $n=2048$.

What remains is to control:

1. the forced strict-interior sheet-gap content of every neutral filter after
   bottom-seam-antichain cancellation is excluded, including higher cells
   over seam columns;
2. cancellation between strict-interior cells and bottom seam cells;
3. the connected and disconnected charged cofactor gates without replacing
   the nonzero $2^ne$ residue by zero; and
4. the dynamical meaning of a mixed filter that necessarily hits the protected
   ballot barrier: the hit exposes an earlier positive denominator but does
   not by itself prove descent below the source root.

SDN-R3b.5 excludes every nonempty neutral subset of the distinguished bottom
seam antichain unconditionally. It does not classify pure strict-interior or
mixed bottom-seam--strict-interior cancellation.
SDN-R7b remains restricted to endpoint-zero concatenated blocks and does not
apply to the general open charged profile. SDN-R7c also does not transfer:
its cofactor divisibility would require $D_{\mathrm{cof}}\mid e$, while the
physical budget gives $0<e<u/3<D_{\mathrm{cof}}$.
The same obstruction blocks the principal SDN-R7h--SDN-R7i three-bottom,
last-sheet, seam-vanishing, and ground-lock conclusions.

## 8. UT-02/D4 — Supercritical Ballot Exclusion

$[\mathrm O]$ Exclude an infinite realized tail satisfying

```math
u_t>\frac{t}{\lambda_3}
\qquad(t\ge1)
```

from every suffix minimum.

The proof must use realized parity cylinders, $\Psi_+$ valuations, or another
integer-orbit constraint. Density heuristics and arbitrary binary sequences
are insufficient. UT-R17 supplies the first local sieve:

```math
p\ge2,
\qquad
1\le h<p\log_2\frac32,
\qquad
M\equiv3^{-p}(1+2^h)\pmod{2^{h+1}}.
```

A viable theorem may show that these nested local sieves force a
positive-denominator crossing, an exact repeat, or an impossible positive
integer address.

## 9. UT-02/D5 — Charged Translation And Exact Recurrence

$[\mathrm O]$ Turn the exact charged interfaces into a dynamical
contradiction.

There are four established inputs:

1. COI-R2 proves on every gcd row that a neutral filter of mass $24rD$ maps
   $(m,m+e)$ to $(m+4r,m+4r+e)$ while preserving $e$ and the affine leaf;
2. its all-row ballot barrier says exactly whether the child retains the
   final-time first crossing or exposes an earlier positive denominator, and
   every internal seam-bottom cell belongs to that barrier;
3. UT-R29 gives the all-row carry corridor, adjacent-skip threshold,
   two-sided parent lock, and charged-atom criterion; and
4. for $n\ge505$ the start, quarter-cut state, and endpoint form the exact
   no-lift chain

   ```math
   (m,x_B),
   \qquad
   (x_B,m+e).
   ```

Prove that a ballot-safe charged chain cannot persist, that a barrier hit
forces direct descent, or that repeated charged/no-lift certificates resolve
two equal states. UT-R12's two-sided CRT may be used only once its modulus
exceeds the state and the complete centered certificate agrees.

Charge zero is not the lead target. UT-R18 shows that the existing charge
class is already near-primitive: only prime powers shared by $D$ and
$e<u/3$ lose order. A prime-local proof should exploit that exact shared part
rather than discard the remaining high-order class.

## 10. UT-02/D6 — Generalized Tight Rays

$[\mathrm O]$ Extend the proved positive tight-ray return mechanics from
$2^p-1$ to generalized starts $2^pM-1$ with controlled odd quotient $M$.

This is a supporting route for D1 and D4. It changes the active architecture
only if it supplies a uniform first descent, an exclusion of the infinite
bare-expanding branch, or a finite reduction with an analytic tail.

## 11. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| UT-02/D1 | P0 | Multi-block correction rescue | Every positive-$D$ no-drop multi-block segment descends, or every rescue is classified and excluded. |
| UT-02/D2 | P0 | All-row charged crossing geometry | Eliminate or dynamically discharge wrap/charged atoms, the finite mechanical front, and the finite-horizon multi-bottom no-wrap class; one bottom is closed and two bottoms lie below $n=2048$. |
| UT-02/D3 | P0 | Noncoprime charged sheet geometry | Exclude pure strict-interior neutral filters; classify mixed filters as necessarily barrier-hitting and make that hit dynamically useful; discharge UT-R30's charged connected/disconnected cofactor gates. |
| UT-02/D4 | P0 | Infinite supercritical ballot tail | Force a crossing, descent, exact repeat, or impossible realized cylinder. |
| UT-02/D5 | P1 | Charged-filter / no-lift recurrence | Convert translation, ballot-barrier, high-order charge, or quarter-cut contact into descent or exact recurrence. |
| UT-02/D6 | P2 | Generalized tight-ray return | Prove a uniform theorem for $2^pM-1$ that discharges D1 or D4. |

These are the four active P0 interfaces, not four logically independent
necessary branches. D1 and the combined D2/D3 geometry program are
potentially alternative closures of the first-positive-denominator branch;
D4 is the separate infinite-supercritical branch. No partial interface
closure should be presented as boundedness while a top-level branch remains.

## 12. Computation And Promotion Gates

A new computation must declare:

1. the exact structural predicate and falsification witness;
2. the complete row, start, bridge, or descent-block domain;
3. whether the domain is exhaustive or sampled;
4. the exact integer arithmetic model and imported bounds;
5. durable streamed rows, witnesses, counters, checkpoints, and metadata;
6. a detached `screen` launch and auditable log; and
7. one factual multi-run summary with reproduction commands.

Priority computations are limited to:

- minimal counterexamples to a stated wrap support-to-filter,
  charged-rung-comparability, or boundary-compatible child/tail-transport
  lemma;
- falsification of a proposed sharpening of the UT-R25 resultant bound;
- an exact multi-bottom/mechanical finite certificate only after an analytic
  reduction specifies a tractable complete domain below the proved horizons;
- falsification of a proposed multi-block correction inequality;
- exact tests of a proposed noncoprime mixed/strict-interior sheet-filter or
  charged cofactor exclusion; and
- certificate-resolution tests for a stated quarter-cut or two-sided CRT
  recurrence criterion.

Expanding a first-descent panel, enumerating broad legal-word populations, or
counting neutral subsets without a stated theorem predicate does not advance
the queue. The sparse one-bottom census is complete for its proof role and
must not be enlarged.

## 13. Immediate Work Order

1. Attack the all-row wrap class with UT-R27--UT-R29's
   $\Omega(\sqrt n)$ bottom floor, growing rung, mass/slack bounds, and
   two-sided carry. The immediate theorem target is a physical
   filter-or-atom dichotomy: force a dynamically usable exact $24dD$ filter,
   or exclude a charged atom with $S_c>D$.
2. Sharpen UT-R25's charged resultant bound, combine its divisibility with
   the endpoint-slack floor, or prove that every relevant wrap profile
   exposes a controlled nonterminal consecutive core.
3. Reduce the residual mechanical and multi-bottom no-wrap fronts analytically
   before attempting any exact certificate. The full no-wrap domain is below
   $n=65{,}536$; the complete two-bottom subfront is below $n=2048$ and has
   UT-R30's explicit shape list.
4. Use COI-R2 with UT-R24's seam budget, UT-R29's carry, and UT-R30's
   inhomogeneous cofactor gate.  A ballot-safe child already avoids every
   internal seam-bottom cell, so the residual filter search is pure
   strict-interior; a mixed filter must instead be converted from a barrier
   hit into useful descent.  Also discharge the connected/disconnected
   two-bottom sheet shapes. Do not invoke the unavailable SDN-R7c or
   SDN-R7h--SDN-R7i full-zero conclusions.
5. Use the completed small-row bridge census only to calibrate a proposed
   comparability theorem. H1 had no rising source through $u=14$, while the
   sole comparable edge was a negative-rise noncoprime control, so universal
   comparability has not been tested on its intended physical population.
6. In parallel, attack D1 through the exact $\Psi_+$ correction sum and D4
   through the UT-R17 nested valuation sieve.
7. Use the quarter-cut contact and high-order endpoint charge only through an
   explicit recurrence or divisibility theorem.

## 14. Retained And Retired Routes

- Direction 01's $F_{\mathrm{eff}}$ and active-limiter identities are retained
  as valid finite-window accounting, but they are no longer the lead theorem
  sequence.
- Rational-shadow AB minimax remains essential; literal AB similarity is not
  the target.
- SDP positive mass and charged rungs are promoted into the active open-path
  architecture.
- COI-R1--COI-R5 are retained as the exact shared finite bridge.  In
  particular, COI-R4 forces the odd repetition cofactor of any realized
  proper-power segment to divide its exact endpoint displacement; this is a
  divisibility gate, not a substitute for tail transport or cycle closure.
- Cyclic full-zero ground-rung exclusion and SDP-R18i's zero-target resultant
  are not silently transferred to nonzero endpoint charge. UT-R25 instead
  rederives the nonzero charged resultant on its stated consecutive-core
  domain.
- Endpoint-charge zero is demoted from a prerequisite to one sufficient
  special case. The inhomogeneous high-order class is the current object.
- Shallow residue agreement and repeated summary keys remain insufficient for
  recurrence.
- Cap deletion is not rank descent, and high semimodule rank alone does not
  force a neutral filter.
- The larger sparse census is retired because UT-R23 closes that branch.
  Other undirected censuses are likewise retired; computation must target a
  stated D1--D6 predicate.

## 15. Handoff And Update Discipline

The active work ledger is
[`unbounded-trajectories-work-02.md`](../unbounded-trajectories-work-02.md).
Substantial theory returns and completed computation rounds are recorded there
before promotion. Proved statements belong in the results file and theory
result index; durable program-shaping finite observations belong in the
empirical-results file.

Update this direction epoch only after a proved connector, an exact negative
result, or an explicit strategy reconciliation changes the architecture.
Freeze it rather than rewriting its history when a later epoch supersedes it.
