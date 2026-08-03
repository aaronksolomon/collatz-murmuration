# Charged Order-Ideal Bridge Work Ledger

Opened: 2026-08-03

Status: active append-only ledger

## Seed Context

The user authorized one strong test of whether the endpoint-charge-zero
specialization could turn cyclic OAC descent and charged-open UT descent into
one program.  The imported theorem state was:

1. `OAC-R1`--`OAC-R6`, giving the common coprime/noncoprime full-zero
   weighted ideal, rung ladder, atom language, no-wrap/exposed split, and
   conditional cycle closure;
2. `UT-R12`--`UT-R15`, giving the open Smith boundary, endpoint charge,
   charged ladder, coprime translation, and ballot barrier;
3. `UT-R18`, `UT-R29`, and `UT-R30`, giving target order, all-row carry and
   atom mechanics, and the physical noncoprime cofactor gate; and
4. `SDN-R7`, giving sheet-period/proper-power reduction on the cyclic side.

The round was deliberately bounded.  It could open a common theorem layer
without automatically replacing IA Direction 07 or UT Direction 02.  A
global program merger required an actual common counterexample descent, not
only similar formulas.

## Entry 1: Lifted-Charge Fiber Chosen As The Common Object

**Status: completed 2026-08-03 as COI-R1.**

The residue class $c=[\rho]_D=[2^ne]_D$ loses the physical endpoint lift.
The correct common object fixes the integer displacement $e$ and uses

```math
4S(I)=M_{u,z}-Dx-2^ne.
```

For the unique $G_e\in\{1,\ldots,D\}$ with
$4G_e\equiv M_{u,z}-2^ne\pmod D$, every decoded realization lies on

```math
S(I_j)=G_e+jD,
\qquad
x=X_{\star,e}-4j.
```

At $e=0$, this is exactly OAC-R2.  On a noncoprime row, `SDN-R7e` supplies
$G_0=D_{\mathrm{cof}}G_0^{\mathrm{red}}$.  Thus the scalar and typed ideal
algebra genuinely unifies across both charge and gcd.

Residue zero and physical closure were separated.  Residue zero makes the
word integer-admissible at $q=\rho/D$; it need not make a different chosen
realization close.  All later statements therefore retain lifted $e$.

## Entry 2: Neutral Transport And Ballot Protection Promoted All-Row

**Status: completed 2026-08-03 as COI-R2.**

The translation part of UT-R15 does not use the coprime Knight unit.  On any
typed row, removing a neutral filter of normalized mass $rD$ gives

```math
\rho(K)=\rho(L)+4rD,
```

and the universal cylinder congruence gives

```math
(j,x,x+e)
\longmapsto
(j-r,x+4r,x+4r+e).
```

The exact invariants are $e$, residue charge, $x+4j$, and $x+e+4j$.
This exposed the main orientation fact: rung descent is gauge transport and
raises the physical start.  The $4r$ start increase cancels the $rD$ mass
decrease exactly in the open loss budget.

The ballot proof was also isolated from UT-R15's coprime Knight clauses.  It
uses only the temporal exponent count and integer heights, so it holds on
typed sheet rows.  A child is ballot-safe exactly when it retains the
height-one cells at

```math
\left\{\frac{tz}{u}\right\}
\le
\frac{t\varepsilon}{u}.
```

Every internal noncoprime seam phase has fractional part zero.  Hence every
distinguished bottom seam cell is protected, and a ballot-safe neutral sheet
filter cannot use the bottom seam antichain.  This is a new exact reduction
for the UT sheet-child interface, but a barrier hit still does not by itself
prove descent below the source root.

## Entry 3: Fixed-Boundary And Zero-Fiber Singularity Separated

**Status: completed 2026-08-03 as COI-R3.**

Appending $x_k-x_0=e$ to the rectangular open descent matrix gives one
square matrix, independent of the right-hand side $e$, with Smith form

```math
\operatorname{diag}(1,\ldots,1,D).
```

Thus $e=0$ is not a further rank singularity inside the fixed-boundary
family.  The rank/cokernel change occurs when any endpoint relation is added
to the free open path.  Zero is instead singular in its target and decoder:
the target order collapses to one, and on noncoprime rows cofactor
divisibility switches on.  A physical positive first crossing obeys the
opposite cofactor condition.

This led to the precise description “regular affine specialization,
singular arithmetic/dynamical stratum.”

## Entry 4: Proper-Power Charge Gate Proved

**Status: completed 2026-08-03 as COI-R4; new exact divisibility gate.**

For $w=v^m$, the odd geometric cofactor

```math
C_m
=
\frac{2^{mN}-3^{mU}}{2^N-3^U}
```

divides both the full determinant and numerator.  The endpoint equation then
forces $C_m\mid e$.  Hence $C_m\nmid e$, and in particular
$0<|e|<C_m$, excludes a repeated word on any realized finite segment.  On a
physical rising first crossing, $0<e<mU/3<C_m$ supplies this gate.

At $e=0$, cofactor cancellation supports the SDN proper-period reduction
used by OAC.  A strict first-positive-denominator word is already primitive
because its shorter base would give an earlier positive denominator, so the
physical first-crossing corollary is a consistency check rather than the
only proof of primitivity.  The new content is the divisibility restriction
on arbitrary repeated realized segments.

## Entry 5: Least-State Cycle Cut Placed In The Charged System

**Status: completed 2026-08-03 as COI-R5.**

A least-period positive cycle rooted at its least state has a first prefix
with $D_t>0$.  The crossing ends in a zero-bit and lies on the top row.  If
the cut occurs before the full period, it is a rising charged first crossing
with a normalized legal profile, followed by a finite return continuation.
Its possible mechanical profile remains a separate virtual-rung boundary.
If the cut occurs at the full period, it is an endpoint-zero
strict-first-crossing loop.

This is the cleanest finite common framing: cycles and hypothetical
unbounded tails both produce the same charged first-crossing object.  What
differs is the continuation boundary.  A cycle supplies a return word; an
unbounded counterexample supplies a selected future tail.  Neither datum is
contained in the finite ideal.

## Entry 6: Architecture Disposition

**Status: completed 2026-08-03; common theorem workspace accepted, global
program merger rejected at current theorem strength.**

The push succeeded as a finite charged order-ideal unification and failed as
a unified well-founded descent.  A cycle child is automatically another
closed word; an open child at $x+4r$ has no proved relation to the future of
the parent endpoint $x+e$.  Collatz dynamics is not invariant under this
additive translation.

The current disposition is therefore:

1. retain this workspace as the common algebra, protected-boundary, and
   singularity layer;
2. continue OAC and UT as separate closure fronts;
3. import COI-R2's all-row child/ballot theorem and COI-R4's proper-power
   gate into future UT reasoning;
4. reopen a merged program only after continuation transport, original-orbit
   realization, or a ballot-failure descent theorem is proved; and
5. run no computation until such a theorem supplies a precise falsification
   predicate.

No probe or external model run was performed.  Independent algebra,
dynamics, and singularity audits agreed on the theorem scopes recorded in
the proof audit and results file.

## Entry 7: Canonical Placement Under Unbounded Trajectories

**Status: completed 2026-08-03; organizational move only, with no theorem or
strategy change.**

The workspace was moved from the research root into
`unbounded-trajectories/charged-order-ideal/`. The charged first-crossing
problem motivated the unification test, UT is the primary consumer of the
all-row transport and protected-ballot results, and the nested location makes
the bridge visible beside the active trajectory results, directions, and
ledger.

The placement does not narrow mathematical scope. The results remain a
cross-program theorem layer, the OAC/SDP/SDN sources remain explicit, and
both the IA root and OAC workspace retain direct links to this canonical
location. Repository navigation, the theorem index, UT sources, UT Direction
02, and all relative links inside the moved workspace were updated. No stale
root-level copy or redirect was retained.
