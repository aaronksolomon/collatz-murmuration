# Tractable Row Atlas — Work Ledger

Date opened: 2026-09-06

Status: active append-only local research ledger

## Seed Context

This workspace asks for a layer-complete account of tractable positive
coprime rows.  Its basic distinction is between static endpoint occupancy and
the several non-equivalent dynamics carried by legal covers, cyclic roots,
RLL paths, adaptive target certificates, and synchronized integral states.

Current direction:
[`TRA-01`](./directions/tra-directions-01.md).
Current compute companion:
[`TRA01-CDIR-01`](./compute-directions/TRA01-CDIR-01.md).

The workspace is local.  It neither selects an IA strategy epoch nor promotes
finite observations to theoretical or empirical results.

## Entry 1: Coverage Audit And Local Program Adopted

**Date:** 2026-09-06

**Status:** user-authorized local strategy design; no probe outcome

The reviewed endpoint artifacts jointly give a complete static canonical
endpoint census for every positive coprime row through $n=28$:

```math
31\text{ rows},
\qquad
4{,}646{,}114\text{ canonical ideals}.
\tag{TRA-W01.1}
```

The constituent finite returns are
[TFT-0](../target-fiber-testing/compute-returns/2026-09-03-TFT-t0-01.md),
[RWZ ED-1](../root-word-zero-exclusion/compute-returns/2026-08-30-RWZ-ed1-01.md),
[EIS FS-3a](../endpoint-image-tractability/compute-returns/2026-08-30-EIS-fs3a-01.md),
and
[EIS FS-3b](../endpoint-image-tractability/compute-returns/2026-08-30-EIS-fs3b-01.md).
This is supporting finite coverage, not a newly promoted result.

Zero is absent on all $31$ rows.  `TFT-R6` analytically explains $22$
root-test exclusions.  The nine root-allowed missing-zero rows are

```math
\begin{gathered}
(8,5,3),(13,8,5),(18,11,7),(21,13,8),(22,13,9),\\
(23,14,9),(27,16,11),(27,17,10),(28,17,11).
\end{gathered}
\tag{TRA-W01.2}
```

Among (TRA-W01.2), only $(22,13,9)$ has a dedicated analytic residual
exclusion, `TFT-R19`; eight mechanisms remain unidentified.  Seven of the
nine are already in the wrapped regime $W_{u,z}>D$.  Static nonzero behavior
is also nontrivial: endpoint multiplicity first occurs at $n=21$, comparable
equal-endpoint ideals first occur at $n=27$, and the finite catalogs contain
both doubleton and tripleton fibers.  These facts supply adversarial controls
rather than a zero-specific explanation.

The exact root-status split and wrapped-row count are independently tabulated
in the
[TFT root-phase census](../target-fiber-testing/compute-returns/2026-09-04-TFT-rp0-01.md).

The audit found no joint all-row classification of:

```math
\text{lift ecology}
\times\text{legal-cover dynamics}
\times\text{cyclic roots}
\times\text{RLL reachability}
\times\text{adaptive certificates}
\times\text{three-root synchronization}.
\tag{TRA-W01.3}
```

Existing detailed studies are row- and layer-specific.  In particular, the
[FRLL endpoint-return cocycle](../fiberwise-rll/compute-returns/FRLL-c01-01.md)
is classified on $(21,13,8)$, while the deepest adaptive zero/control work is
concentrated on $(22,13,9)$.  No actual finite zero fiber exists on which to
observe internal motion; zero can still be studied as a target and through
sound hypothetical-zero necessary systems.

No theorem was found that makes small-row mechanism discovery irrelevant to
larger rows.  `TFT-R22` blocks direct use of the unwrapped binary game in the
wrapped cycle-facing regime, but does not block discovery of an
$n$-independent law.  Conversely, finite recurrence alone supplies no
transport.

`TRA-01` was adopted as a local widening of the research space.  It defines a
per-row `L0`--`L7` completion matrix, an exact all-target lift coordinate, and
six branch-complete nodes:

1. coverage and representation;
2. lift-fiber ecology;
3. marked transition dynamics;
4. adaptive-certificate dynamics;
5. same-necklace three-root synchronization; and
6. scale and theorem transport.

The same-necklace lane uses the exact rotation resonance implied by
`EIS-R1.2`, composite partial resonances as nonzero controls, and a nested
`G0`--`G4` state-feasibility ladder.  The third transport edge is explicitly
reconstructive, so only universal rejection at a proper tier can become a
connector.  The expected adverse output is a geometric triple having a
possibly different `G3` survivor for every two-edge spanning tree, with each
free absolute phase retained for a counterfamily attempt.

`TRA01-CDIR-01` records the compute sequence but authorizes no run: reconcile
the static census, build the all-target lift/cut atlas, complete the symbolic
three-root preflight, test the two-edge synchronization systems that pass its
properness audit, then pursue
legal-transition, adaptive-game, and scale lanes on the same adversarial
strata.

## Entry 2: Static Census And Acceptance Replay

**Date:** 2026-09-06

**Status:** completed probe outcome; supporting evidence.

`TRA-C01-01` accepted 4,646,114 ideals on all 31 common-context rows through
$n=28$. Occupied, root-excluded and residual-hole phase counts are respectively
4,640,995, 400,634,958 and 367,779,024. The exact maximal missing-run
partition has 4,573,152 runs, including 88,732 singleton runs. All nine
residual-zero rows have nonzero aliases under the complete state-indexed cut
function; in increasing $(n,u)$ order their alias counts are

```math
(2,25,108,35,4990,94,65246,20,353).
```

The original run completed in 1,344.509 seconds. Review found that the
independent TFT-0 oracle was hashed but not compared. The subsequent
59.911-second acceptance audit compared all 528,700 oracle endpoints,
validated every stored missing run and nearest-mass/rank entry, and made
3,263,958 direct floor-formula comparisons on the nine zero runs. All checks
passed. Collision pairs and distinct contributing-fiber counts also agreed.
The incomplete upper-layer CSV remains a placeholder, not a verified graph
inventory. Original RSS usage was not measured; declared cap enforcement and
excluded-record checkpoint performance require hardening before source-tool
reuse.

Disposition: `TRA-C0E` and `TRA-C0D`, with `TRA-C1A` on all nine residual
zero rows. The mathematical statements are consolidated in
[TRA finite outcomes](./compute-returns/TRA-finite-01.md); raw inputs,
checks, commands and run history are in the
[single operational manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md).

## Entry 3: Symbolic Cut-Class And Game Transfer

**Date:** 2026-09-06

**Status:** local symbolic derivation; proved and promoted as `TRA-R1`--`R2`.

Writing $S_+(I)=kD+r$, the wrapped cut label is $2k+1,2k,2k-1$ according
as the target phase is below, equal to, or above $r$. Thus equal full cut
functions are exactly maximal missing phase runs and attained singletons.
By `TFT-R21.3`, equal cut functions give the same rejecting ideal intervals,
and therefore identical feasible cell-query trees, retained-population
constraints, interval partitions and target-independent optimum values.

The proof is in [TRA results](./tra-results.md); both results are indexed.
It does not require $W<D$, nor mass injectivity. A zero/nonzero distinction
inside one such class cannot arise from the declared game, even with full
adaptivity. This is not an exclusion impossibility: one policy can reject an
entire class. Target-phase ambiguity and hidden-ideal ambiguity are separate
conditions.

The user-authorized continuation therefore chose the constructive `TRA-C3`
question: determine whether the first two wrapped rows admit family
certificates with every leaf retaining at least two ideals. This choice
preserves the wider atlas and the distinct three-root lane.

## Entry 4: Exact Small Games And Partition Cores

**Date:** 2026-09-06

**Status:** completed probe outcome; supporting evidence.

On $(8,5,3)$ and $(13,8,5)$ the exact game covers all 1,644 target phases
in 208 complete-cut classes. It preserves 485,386 memoized states and
replayed floor-1/2 policies for every feasible class. All occupied controls
are infeasible. The zero-class values $(R_t,d_{t,1},d_{t,2})$ are respectively
$(1,2,+\infty)$ and $(1,5,+\infty)$.

Every one of the 6 missing phases on $(8,5,3)$ has retention one and an
ideal without a rejecting incident edge. For zero's interval $[5,7]$, the
empty ideal has mass zero, while its two neighbors have masses 8 and 9;
their cut labels differ from its own.

On $(13,8,5)$, the 1,532 missing phases split by retention into
$1,144$ with $R_t=1$, $377$ with $R_t=2$, and $11$ with $R_t=4$.
Of the 1,144 retention-one phases, 236 fail incident-edge coverage and 908
have full coverage but no floor-2 tree. Zero's class $[761,786]$ belongs to
the latter group. Thus neither full incident-edge coverage nor ordinary
hole status determines the proper-tree value.

The prescribed core extraction inspected the 2,528 saved states for
$t_0=771$. Among retention-one states with full internal rejecting-edge
coverage, minimum population is 5, attained by 7 states. Their complete
members and first-query child values are preserved. One has lower ideal
$\{3,4\}$ and free cells $\{1,6,9\}$ with $1<6,1<9$, with masses
$(472,760,952,904,1096)$ and cuts $(-1,-1,1,1,1)$.

The [finite report](./compute-returns/TRA-finite-01.md) combines the census
and small games. All preregistrations, source hashes, checks, states and
witnesses are linked by the operational manifest cited in Entry 2.

## Entry 5: Fork Lemma And Next Theory Connector

**Date:** 2026-09-06

**Status:** symbolic extraction; `TRA-R3` proved and indexed; continuation
question remains open.

`TRA-R3` proves that the five-ideal fork with two lower ideals of one odd
cut label and three upper ideals of another has full rejecting-edge
coverage but no nonsingleton rejecting interval partition. Its optimal
depth is two and maximum retained population is one. The obstruction
precedes the partition-to-tree issue. The order-dual statement also holds.

This is a restricted-state theorem. The computed root value on $(13,8,5)$
comes from its complete recurrence; an arbitrary embedded fork does not
by itself force that value, since a root policy may use leaves extending
outside the fork.

The next local theory connector is therefore an **unavoidable-obstruction
family**, not mere existence of an embedded fork. Let $\mathscr U$ be a
family of nonterminal compatible-ideal states such that each allowed first
query has a nonempty child in $\mathscr U$ or in an explicitly certified
terminal obstruction family. Establishing root membership and closure under
the adversary's child choice would yield a structural replacement for the
memoized retention-one proof. The terminal family may include uncovered
singletons and the partition forks only when their restricted-state claim
is applied at the actual current state.

Favored branch: a compact target-uniform family covers every query, yielding
a transportable lower-bound statement. Expected adverse branch: the family
requires the full interval-state catalogue; preserve the first query escaping
each proposed compressed description and retain only the finite DP boundary.
A family lacking root membership or sound child closure is incomplete, not
a theorem. The distinct `TRA-T4` three-root containment/transcript preflight
remains open. No new large graph census or three-root compute is authorized
by the cut equivalence alone; its existing gates still apply.

## Entry 6: Root-Forcing Hall And Signed Adversaries

**Date:** 2026-09-06

**Status:** symbolic theory push; proved and promoted as `TRA-R4`--`R5`.

For same-cut minimal ideals $U$, let $N(U)$ be their same-cut upper Hasse
neighbors. Every proper rejecting interval containing a member of $U$
starts there and consumes a distinct neighbor. Thus $|U|>|N(U)|$ forces
singleton parts at the root, not only on an embedded subinterval. The
potential $|Q\cap U|-|Q\cap N(U)|$ stays positive in some child after
every query and is nonpositive on every proper rejecting terminal. The
dual construction and the overlap-corrected sum of matching deficits give
singleton-count bounds (`TRA-R4`).

For the incidence matrix $H$ of **all** proper rejecting intervals,
`TRA-R5` proves the alternative
$Hx=\mathbf1$, $x\ge0$ versus
$H^{\mathsf T}b\le0$, $\sum b_I>0$, $b\in\mathbb Z^{\mathcal J}$.
The signed alternative gives the same root-preserving adversary and an
exact singleton lower bound. It is broader than Hall but does not cover
fractionally feasible discrete packing failures or partition-to-tree gaps.

This supplies Entry 5's missing root-forcing connector for any row/target
with such a certificate. It does not establish target absence. The
predeclared finite hierarchy is Hall, higher signed obstruction,
fractional/integral gap, then partition/tree gap. Each failed sufficient
test passes its complete instance to the next gate; a solver timeout does
not count as an obstruction. Sparse support is a possible analytic
compression target; a dense support retains only the certified finite
boundary. No uniform row theorem is inferred.

## Entry 7: Latest GPT Response Framework And A New Finite Interface

**Date:** 2026-09-06

**Status:** reviewed imports `RR-R1`--`R8`; local extension `RR-R9`--`R10`
proved and indexed in the [response workspace](../relative-response/relative-response-results.md).

The integrated GPT push expresses a legal child $K\le L$ through the
relative height $k=L-K$ and response
$f=(\mathsf A_{\mathbf g(L)}^{\mathrm{odd}})^{-1}(2^k-\mathbf1)$.
Integrality of $f$ is exactly equality of the two rooted endpoint residues.
It tests a zero descendant only after a zero parent is supplied. Positivity,
the stochastic response geometry and sign-reversal identities also hold
for nonintegral responses; neither an integral child nor a comparable pair
of distinct zeros is supplied by those identities.

`RR-R9` proves that modulus-$m$ solvability sees only
$\gcd(D,m)$-divisibility. For prime $D$, this is vacuous or full relative
neutrality. Modulo $2^b$, the response records exactly
$\min(k_t,b)$, with sharp full-domain reconstruction threshold
$b=\operatorname{ht}(L)$. Thus dyadic observation alone repackages ideal
information; it is not a new modular integrality filter.

`RR-R10` retains a distinct arithmetic possibility: on each such legal
interval, compute attained response extrema and intersect each coordinate
with its common integer-residue progression. An empty coordinate rejects
the entire class; all-singleton candidate boxes permit an exact
power-of-two/source legality check. This can reject a nonsingleton hidden
class and is not ruled out by the reconstruction equivalence.

The authorized bounded connector tests low precisions with full endpoint
labels used only as validation, positive neutral-child controls where they
exist, and parent/point controls. Its adverse payload is the largest
nonreconstructive class whose box retains spurious integer possibilities;
the next debt is the correlated legal-source intersection. Rejection only
on singleton classes is a reconstruction outcome, while generic
nonsingleton rejection is finite relative-fiber capability, not row closure.

## Entry 8: Exact Three-Root Carrier And State Reduction

**Date:** 2026-09-06

**Status:** local symbolic push; `TRA-S1`--`S4` proved and indexed in
[three-root results](./tra-sync-results.md).

The exact observation consists of common critical type, arc lengths and
weights, six critical-prefix/suffix residues, and two exact arc numerators.
Those observations decode both selected arcs and all three critical
prefixes. The sole remaining hidden interval has length
$h=(\ell-k)_+$, fixed weight $b$, and specified
$\rho(H)\pmod{3^U}$. If
$(2^{h-b}-1)(3^b-2^b)<3^U$, it too is decoded. Thus any proper tree must
omit $\ell>k+U\ge u$; at most one of the three trees qualifies (`TRA-S1`).

For the remaining path, the exact hypothetical integer states have the
form $x_i=(3^{a_i}x+c_i)/2^{j_i}$. All root congruences reduce to one
CRT progression modulo $2^{n-\ell+k}3^U$. Window intersection and at most
three forbidden equality points give an exact state count (`TRA-S2`).
The capped genealogies, and uncapped ones under their range hypotheses,
are consequences, not an additional independent filter. The omitted edge
still supplies the full numerator equation and remains reconstructive.

`TRA-S3` bounds rooted words per canonical phase using the mechanical
numerator and a geometric sum. `TRA-S4` constructs exponentially large
observation carriers with distinct necklaces and canonical phases under
forced-triple hypotheses. Scope audit is crucial: its asymptotic row family
is already root-excluded. It proves the observation model nonreconstructive
somewhere, not that a hard-regime or prime-$D$ state carrier survives.

This completes the symbolic observation/CRT portion of the three-root
preflight. The next bounded audit therefore uses the residual prime rows
$(21,13,8)$ and $(22,13,9)$, not the easy capacity family. Its first domain
is all consecutive-root triples, explicitly smaller than all triples.
Report decoded carriers, multi-necklace/multi-phase carriers, rejection
already at individual-root CRT windows, new two-edge rejection, and any
remaining progression separately. No proper carriers means a finite
reconstruction boundary on that subdomain; it routes to a larger-row
fixed-cylinder carrier test, not a global impossibility claim. A surviving
proper progression exports the exact hidden-word source intersection;
empty progressions export their modular interval certificates.

## Entry 9: Response Weights And The Scalar Baseline

**Date:** 2026-09-06

**Status:** local symbolic push; `RR-R11`--`R12` proved and indexed;
full derivations remain in the response workspace.

`RR-R11` writes every response numerator as a positive integer-weighted
sum over removed cells. Coordinate zero is $4S_+$; prefix transport
multiplies its residue by a unit modulo $D$ in every other coordinate.
Their different real interval bounds are not different modular obstructions.

`RR-R12` gives a legal two-child precision-one class on $(13,8,5)$ with
parent $(0,0,0,0,0,1,1,2,0)$. Its root response box is $\{2\}$ but
coordinate one is empty: $f_1=3f_0/2$ must also be even. Thus coarse
coordinate-zero rejection does not dominate vector boxes. The same example
is already rejected by its finer scalar mass lattice
$[2432,3456]\cap(2432+1024\mathbb Z)$, whose two points are not divisible
by $1631$. This prevents overinterpreting the coordinate improvement as an
independent exclusion channel.

The surviving precise comparison is vector boxes versus scalar tests that
retain the known interval's affine mass lattice and transported congruences.
For a legal interval, each free cell contributes a known positive root
weight; their gcd supplies an immediate scalar congruence baseline. Either
a vector witness survives that stronger baseline, yielding a specific
cross-coordinate gain, or the tests may admit a scalar reduction under
explicit parent/transcript hypotheses. No universal reduction is proved.

## Entry 10: Window Tests Along An Already-Decoded Prefix

**Date:** 2026-09-06

**Status:** symbolic continuation; `TRA-S5` proved and indexed.

The two-edge carrier already knows $Q=B_1B_2p_2$, of length $m+k<n$.
Its CRT progression makes every state along $Q$ integral and gives the
observed parity itinerary. Necessary windows at all these positions pull
back to one additional interval for the initial state. Their emptiness
therefore excludes zero within that carrier without observing the hidden
suffix or the closing edge. Physical carrier ambiguity and hypothetical
state-candidate ambiguity remain distinct.

This adds a missing gate between three-selected-root feasibility and the
unknown-suffix intersection. The universal numerator upper window needs
no external minimum-cycle bound. If a prefix-window survivor remains, the
next supplied analytic condition is the suffix numerator hull
$3^b-2^b\le2^h x_0-3^bY_{m+k}(x_0)
\le2^{h-b}(3^b-2^b)$ for hidden length/weight $(h,b)$. This is a
completion-hull condition using full-lap consistency, not another already-
decoded-prefix test; its observable/properness scope must be audited
separately before adoption. It was not needed in this round.

## Entry 11: Completed Adversary, Response And Root-Carrier Round

**Date:** 2026-09-06

**Status:** six completed probe outcomes; supporting evidence, not promoted
empirical results. One run stopped at its preregistered counterexample.

The Hall/partition audit completed 220 classes: every small-row class and
zero plus two neighboring missing classes on four additional residual rows.
On $(13,8,5)$, the 1,532 missing phases split into 658 Hall-obstructed,
79 requiring higher signed certificates, 407 admitting proper partitions
but no proper tree, and 388 admitting proper trees. No fractional/integral
partition gap occurs on this panel. The four higher obstructions have
checked signed supports of sizes $(14,24,23,21)$. Zero's root Hall witness
has 9 maximal ideals and 8 neighbors. On $(21,13,8)$ and $(22,13,9)$,
zero and both neighboring controls have singleton lower bound 4; the
corresponding tests on $(18,11,7)$ and $(23,14,9)$ do not fire.

The response census classified 14,540 classes on three fixed-parent child
domains of sizes 99, 9,690 and 25,272. At precision two, it rejects 14,
32 and 951 nonsingleton classes; all neutral controls survive. Every
rejection in this first panel already fires at coordinate zero. The
adversarial dominance scan fast-failed after 47 classes on the seventh
small-row parent, with the exact two-child witness of Entry 9; the larger
parent panel was not reached.

The consecutive-root audit covered all 700,910 rooted records on the two
residual prime rows. It found 1,318 and 6,739 proper carriers, respectively;
these cover 2,069 of 9,690 and 9,175 of 22,610 canonical necklaces.
Independent-root CRT windows reject 8,056 proper carriers. No carrier first
rejects at the two observed arc equations. One proper carrier on
$(22,13,9)$ has the unique candidate $(107,161,242)$, while retaining two
necklaces and two canonical endpoint phases. Replaying only its decoded
prefix gives the exit state 350, exceeding its universal upper window 312.
No proper carrier in the declared consecutive panel survives that final
gate. This is conditional family exclusion, not whole-row coverage or a
forced-consecutive-triple theorem.

All exact domains, values and scope boundaries are consolidated in the
[finite report](./compute-returns/TRA-finite-01.md). Source pins, commands,
streams, counters, witness IDs and focused validation are in the
[shared operational manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md).
All new arithmetic/source/control checks passed; all six runs are terminal.

## Entry 12: Local Integration And Remaining Interfaces

**Date:** 2026-09-06

**Status:** user-requested local strategy reconciliation completed.

[TRA-02](./directions/tra-directions-02.md) and
[TRA02-CDIR-02](./compute-directions/TRA02-CDIR-02.md) integrate the latest
reviewed GPT response framework and this round's proved connectors.
TRA-01 and its companion are frozen; the stable local pointer and README
now name one active successor. The all-target, transition, RLL and broader
root-spacing atlas remains in scope. No IA epoch, state packet, canonical
heuristic register or manuscript was changed.

The three open interfaces are distinct: row-independent descriptions of
the signed/decision adversaries; additional response power after stronger
scalar mass-lattice baselines; and coverage/transport of proper root-window
certificates beyond consecutive triples on the finite prime panel. The last
lane has genuine proper conditional exclusions, but partial necklace
coverage and no infinite-row theorem. The first has general method-class
lower-bound statements, not unrestricted analytic intractability. The
response lane has verified nonsingleton rejections and a falsified coarse
dominance claim, but has not forced a neutral child or supplied a zero parent.

## Entry 13: Ambiguity, Windows And Coverage Promotion

**Date:** 2026-09-06

**Status:** user-adopted local strategy reconciliation; no new probe or
theorem promotion.

[TRA-03](./directions/tra-directions-03.md) and
[TRA03-CDIR-03](./compute-directions/TRA03-CDIR-03.md) replace the preceding
local pair, now frozen. The primary question is whether remaining physical
ambiguity can avoid licensed state contradictions across root choices, and
what information is required to make rejection unavoidable. The working
expectation is genuine local constraints with difficult coverage and
composition exceptions, not universal randomness or a reconstruction theorem.

First classify the uncovered part of the existing exact residual rows, then
extend to potentially proper nonconsecutive configurations. TRA-S1 gives
observed arc sum $m<z$, after placing the omitted long arc last; there are
$\binom{z-1}{2}$ candidate positive arc-length pairs per root before the
stronger type and diameter gates. This is complete only for potential
properness, so an independent eligibility inventory distinguishes absent
common-type triples from nonproper observations.

Keep complete physical carriers, hypothetical state relaxations and query
selection transcripts separate. Existential rejecting-query coverage is
not an observable policy. Adaptive survival must retain one consistent
accumulated legal transcript and jointly compatible licensed state data;
independent marginal witnesses do not suffice. The branch successors are
coverage/selector and window-tradeoff theory (C3), or a query-closed
adversary and its smallest escaping query (C4). Finite full coverage,
reconstruction, non-firing, invalid models and incomplete enumeration have
separate dispositions. The stronger scalar response comparison and the
partition/tree implementation gap remain secondary fronts; broader
all-target, transition and RLL exploration remains in scope.

The first compute step is model/replay preflight followed by coverage
classification and the reduced spacing inventory, subject to a concrete
preregistration and separate run authorization. No computation, external
handoff, results-file change or state-packet edit was performed in this pass.

## Entry 14: Single-Root Projection Connector

**Date:** 2026-09-06

**Status:** local symbolic continuation under the authorized coverage and
information-loss audit; TRA-S6 proved and indexed.

A first-critical single-root observation $(k,A,r_2,r_3)$ determines its
prefix and the suffix numerator residue modulo $3^{u-A}$. TRA-S6 gives
the complete physical carrier and a necessary integer-state progression
with windows along that prefix. It is a projection of the three-root
observation: every proper G2 rejection transfers to a proper, possibly
larger single-root carrier. Coupled or longer-prefix rejection need not
transfer. This derives a coarser primitive from the successful gate rather
than assuming more roots supply independent arithmetic power.

The next bounded comparison is full single-root coverage on the same rows,
with transcript-level reconstruction and the original three-root coverage
as controls. Surviving proper carriers export their source residue and
state progression to the joined-transcript question; nonproper exceptions
export an exact information boundary. No whole-row or uniform exclusion
is asserted from the projection theorem alone.

## Entry 15: Pinned-Prefix Policy And Core Theory

**Date:** 2026-09-06

**Status:** local symbolic continuation; TRA-S7 and TRA-S8 proved and indexed.

TRA-S7 states the exact proper-policy recursion when every attainable root
answer has at most one integer candidate. The state consists of the physical
transcript carrier and the partial assignment of pinned prefix states in
one root gauge. Shared positions must agree; distinct positions cannot share
a cycle state on a coprime row. No unobserved transition is licensed. Every
informative nonrejecting child decreases carrier size or enlarges the state
assignment, so finite recursion decides the specified model.

TRA-S8 compresses negative policies: if every query whose answers all remain
proper is constant, and all those state assignments are jointly nonrejecting,
no proper policy wins. The same conclusion holds when every admissible
proper split has a closed-core child, retaining all constant parent data.
A separate first-query obstruction on the full rooted language uses
$0^z1^u$: its critical prefix contains every zero, hence decodes its suffix.
Rotation supplies a singleton answer to any chosen first atomic root query.
This is an elementary overdisclosure boundary, not hard-regime intrinsic
intractability; filtered priors and coarser queries are outside that claim.

The stronger candidate-evolution control uses only the existing deterministic
Collatz branches and TRA-S6's unique necessary root integer. Any zero word
would follow that trajectory, obey the row-state window and parity totals,
and close after $n$ steps. This is expressly outside TRA-S7's observed-prefix
rule. Physical carrier ambiguity and reconstruction of a hypothetical zero
trajectory are kept distinct.

## Entry 16: Completed Coverage, Policy And Evolution Round

**Date:** 2026-09-06

**Status:** six completed probe outcomes; supporting finite evidence,
not promoted empirical results. No source or replay mismatch occurred.

The complete potentially proper three-root spacing audit tested 18,201,050
rooted queries on $(21,13,8)$ and $(22,13,9)$. Its 1,580 and 9,877 proper
carriers all reject; 11,456 reject already at G2 and one at the decoded-prefix
window. Proper coverage is 2,223/9,690 and 10,229/22,610 necklaces. Every
necklace has an eligible triple; the uncovered ones have only nonproper
observations in the complete inventory.

The single-root projection classified all 700,910 rooted words into 116,684
and 247,301 carriers. Of these, 48,732 and 115,865 are proper; 17 and six
retain an integer after their prefix windows. Every necklace nevertheless
has a proper rejecting root elsewhere. All 11,456 preceding G2 certificates
transfer under the checked projection. This is a full finite existential
proper-certificate cover, not a uniform root selector.

On all 23 proper root survivors, the paired audit checked 1,729 answer
fibers. The exact pinned-prefix game uses 35 states: two initial carriers
admit proper rejection after one additional root query; 21 do not admit
any proper rejecting policy in this model. The two compression audits
certify all negatives as 19 constant-answer cores and two one-split core
families. No proper paired rejection first appears at the joint overlap
or distinctness rules.

Candidate evolution covered all 42 state-surviving root carriers. Of the
23 proper cases, 20 fail the state window before a full lap and three need
all 21 generated parity bits under the declared checks. The latter initial
states are 674 (12 rather than 13 odd steps), 337 and 506 (correct row weight
and window, but failed closure). No candidate survives a full lap.

Exact definitions, counts and selected cases are in the
[consolidated finite report](./compute-returns/TRA-finite-01.md).
Commands, source pins, streams, checkpoints, caps and terminal counters are
in the [shared operational manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md).

## Entry 17: Exported Coverage And Model-Boundary Questions

**Date:** 2026-09-06

**Status:** continuation boundary recorded; no strategy-epoch reconciliation.

The positive debt is now precise: obtain a symbolic family/root-cover law
from the single-root residue carrier and state-window inequalities, with
explicit row hypotheses. The finite cover does not choose its root through
an observable policy, nor supply transfer to unbounded prime/full-determinant
rows in the actual cycle window. A complete target-specific separator among
all holes is not required for such a family cover.

The negative debt is narrower than generic intractability. Atomic queries
can overdisclose the phase, while genuinely proper finite initial carriers
can form constant-answer cores. These obstructions do not survive arbitrary
enlargement of the rejection rules: free candidate evolution already rejects
20 proper survivors before a lap. The three full-lap cases export their
exact candidate trajectories and physical carriers, but give no proof that
another analytic test must reconstruct that lap.

All finite games and the declared core compressions are decided; additional
depth in the same model cannot change them. A further compute should test a
specified uniform-cover implication, a coarser observation primitive, or a
new inequality on the preserved full-lap cases, with its information and
window hypotheses stated first. No larger row was added merely to replenish
survivors. The response and wider atlas interfaces remain available; no
external prompt, canonical direction, heuristic or state packet was changed
by this compute round.

## Entry 18: Critical-Root Absorption And Hidden Integer Prehistories

**Date:** 2026-09-07

**Status:** GPT follow-up audited; `TRA-S9`–`TRA-S12` promoted as proved
structural statements and a proved singleton-state conditional reduction.
No computation or strategy reconciliation.

The received “Critical-root absorption and a bounded basis for proper
carriers” is preserved at
[2026-09-07-absorption-return.txt](./snapshots/2026-09-07-absorption-return.txt),
SHA-256 `386e02434cbece0de9320b357d15bc1f31e9a94ad1ea6c57138880c71af9f7f1`.
The [claim and notation audit](./TRA-absorption-audit.md) records the checks.
This is a continuation of the atomic root-observation work, not a new
workspace or a replacement for the response results.

**Proved advance.** On the positive coprime row, with one fixed physical
prior, take any compatible proper transcript of atomic first-critical root
observations. Cut at an unobserved bit. Within a component, the earliest
ternary residue determines every later observed residue:

```math
c_j=[2^{-\ell}(3^B c_{j_0}+\rho(w[j_0:j)))]_{3^{U_j}},\qquad
U_j\le U_{j_0}+B,
\quad\ell=j-j_0,\quad B=|w[j_0:j)|_1.
```

Positive charge makes critical endpoints nondecreasing. The transport uses
rational fixed coordinates and holds on nonzero words too. A query entirely
inside observed bits therefore has a constant full answer. Each critical
interval has charge $>u$, the whole circle has charge $2u+z<3u$, and a
minimal interval cover cannot contain five members. Thus the observed union
has at most two components and at most four original observations determine
the **same physical carrier and bit union** (`TRA-S9`–`TRA-S10`). This is
a uniform structural bound, not a four-query adaptive policy or runtime bound.

`TRA-S11` proves that a decoded component $Q$ reduces to its full binary
prefix congruence, earliest ternary residue, and the common necessary state
window at every observed prefix position and exit. The four-observation
basis preserves these joined constraints and certificates derived from the
same data. Hidden edges and primitive distinctness are not silently added
to the displayed component progression. Two components are not independent
physical completions.

**Proved conditional reduction.** If there is one component and its
necessary integer set is $\{x_*\}$, put $y_*=T_Q(x_*)$, $q=|Q|$,
$B_Q=|Q|_1$, $N=n-q$, $U=u-B_Q$ and $U_0=u-A$, where $A$ is the
earliest critical prefix weight. Its exact prior-restricted hidden words
satisfy

```math
\rho(H)\equiv2^{-q}(Dc_{j_0}-3^U\rho(Q))\pmod{3^{U_0}},\qquad
|H|=N,\quad |H|_1=U.
```

Each is a genuine positive integer prehistory of $x_*$ with entrance

```math
\operatorname{PreIn}_H(x_*)=(2^Nx_*-\rho(H))/3^U
\equiv y_*\pmod{3^{B_Q-A}},\qquad
\rho(QH)-Dx_*=2^q3^U(y_*-\operatorname{PreIn}_H(x_*)).
```

`TRA-S12` proves actual integer parity backward step by step. It follows
that the carrier contains a zero exactly when some hidden entrance equals
$y_*$. The received fictitious notation $\rho(H_*)$ was replaced by an
explicit scalar closure target; no realizing word is assumed. Hidden
prehistories may still violate unseen state windows or distinctness.

**Proposed continuation, open and not adopted as strategy.** Seek a
structural incoming-state separation
$y_*\notin\{\operatorname{PreIn}_H(x_*):H\in\operatorname{Hidden}_\tau\}$
from coupling the observed forward segment to the legal common-terminal
prehistories. The return proposes neither enumerating all hidden words nor
requerying absorbed interior roots. It does not establish this separation,
its inevitability across root choices, an actual-cycle-window transfer, or
a generic prime-$D$ exclusion. If one component is insufficient, the
two-component branch must preserve the common physical prior and connecting
words. A surviving entrance match is exact closure in the stated singleton
branch; surviving necessary windows without such a match remain only
candidates. These are the precise retained objects for further theory.

The existing policy failures and candidate-evolution controls remain scoped
as before. The basis theorem compresses observation information, not
independent prior constraints or hypothetical trajectory computation. Results,
audit and index were synchronized; no direction, packet, heuristic,
navigation or manuscript was changed.

## Entry 19: Backward Generator For A Pinned Hidden Family

**Date:** 2026-09-07

**Status:** local symbolic connector `TRA-S13` proved and indexed; no probe.

Review of the absorption return confirms its fixed-prior physical-carrier
scope and the distinction between a four-observation basis and a four-query
policy. To make its one-component prehistory interface computable, `TRA-S13`
gives the exact fixed-length/fixed-weight inverse recursion using
$v\mapsto2v$ and the positive odd inverse $(2v-1)/3$ when $v\equiv2\pmod3$.
Intersect generated entrances with $y_*+3^{B_Q-A}\mathbb Z$ and retain
$Q\operatorname{Word}_N(v)\in\Omega_{j_0}$. This reproduces precisely the
physical hidden family; a fixed entrance determines a unique hidden word.

Restricting all inverse-path states to $[1,V]$ gives the necessary
hidden-window family. Its emptiness rejects zero; membership of $y_*$ is
still exact closure, not a new separation theorem. The filtered family must
not replace physical necklace/phase ambiguity. This is an exact enumerator,
not a complexity bound. Prior checks and path-sensitive distinctness cannot
be dropped by memoizing only lengths, weights and integer states.

The intended first falsification is whether any saved proper pinned carrier
retains a complete hidden-window prehistory. Such a witness defeats universal
window-only emptiness and exports its entrance geometry to a separation
question. It does not defeat every zero-conditional strengthening.

## Entry 20: Boundary And Prehistory Scaling Reconciliation

**Date:** 2026-09-07

**Status:** user-requested local theory/compute strategy design; TRA-04 and
its fourth compute companion active as design only. No numerical run.

[TRA-04](./directions/tra-directions-04.md) replaces the completed coverage
and policy direction; [TRA04-CDIR-04](./compute-directions/TRA04-CDIR-04.md)
freezes its predecessor. Local navigation now points to one current pair;
the stale folder indexes naming the first epoch active were corrected.

The new order is exact prehistory/absorption replay, hidden-window fast
failure on the existing hard carriers, and only then a bounded scaling
feasibility test. Boundary extensions may reveal nontrivial entrance
precision; initial single-root observations have modulus one. Existential
proper transcript branches are not restricted to branches of successful
all-answer-proper policies. Basis compression preserves information, not
constant runtime or the independence of two component choices.

The scaling question is whether worst rejection horizons and hidden-family
cost shrink or persist after state pinning, not whether the already-proved
modulus/window separation grows. The canonical-root envelope offers a
candidate-seeded frame without a full row census; the inverse generator
checks physical realization and retains the canonical prior. These candidates
are not a uniform sample of legal words. Incomplete maxima, missing hard
strata, expanding reverse frontiers and regime splits have explicit branches.
No threshold-tuning program or general complexity claim is adopted.

Expected window survivors export their full prehistories, forward exit,
entrance progression and failed simple hull. Empty families export complete
pruning certificates and a transport debt. Impossible observations,
nonproper carriers and vacuous entrance congruences are distinct nulls.
Two-component survivors route to a joint-generator theorem before further
compute; relative-response/scalar comparison, coarser queries, selection,
cut games and legal/RLL dynamics remain open alternatives.

No new state packet, external prompt, empirical promotion, manuscript change
or program-level direction replacement was made. The first concrete run
still requires a preregistration and separate authorization.

## Entry 21: Prospective Hidden-Window Forecast

**Date:** 2026-09-07

**Status:** user-requested prediction design; no new predicate evaluation,
implementation or numerical run.

[Forecast 01](./preregistrations/TRA04-forecast-01.md) fixes the 23 proper
initial state-survivor carriers as the first prediction panel. It separately
predicts at least one nonempty hidden-window family with the unmatched exit
inside the formula-only envelope, and at least one strictly pruned positive
prehistory family. These need not occur in the same carrier; report that
intersection as well as exact counts. This weak forecast does not quantify
closeness to worst case or predict a scaling exponent.

All-empty families contradict the survival prediction; an unchanged window
filter contradicts the constraint prediction. Caps, replay failures and
symbolically forced predicates are unresolved/invalid or non-discriminating,
not successes. Known absent zero, modulus-one congruences and full-lap forward
controls cannot count as new confirmation. The forecast and source panel
will be pinned with the run preregistration before new evaluation; outcomes
will be appended without rewriting the prediction. Boundary and scaling
forecasts require their own fixed domains before those outcomes are inspected.

## Entry 22: Initial Hidden-Window Round

**Date:** 2026-09-07

**Status:** completed supporting probe outcome; P0 replay passed on all
42 retained initial carriers. No empirical/theoretical compute promotion.

For the proper carriers on $(21,13)$ and $(22,13)$ respectively, positive
hidden-family totals are $(60,30)$ and window-valid totals $(42,0)$;
HardCount is $(1,0)$ and PruneCount $(8,6)$. The fixed-weight residue census,
independent inverse generator and saved complete memberships agree. No match
occurs. All exact window-family hulls omit the forward exit.

The only proper formula-envelope survivor has $x_*=47$, $y_*=206$,
$N=12$, $U=6$, and hidden entrances $\{257,258,259\}$, all window-valid.
Its complete physical carrier contains three necklaces/phases. The formula
envelope rejects the other 22 proper cases; this does not certify uniform
row coverage or a proper adaptive policy.

The [shared manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md)
preserves the preregistration, 42-case table, all paths and source pins.

## Entry 23: Forecast Assessment And Conditioned Bound

**Date:** 2026-09-07

**Status:** prospective forecast assessed; contained symbolic connector
`TRA-S14` proved and indexed. No scaling outcome yet.

Both weak predictions in Forecast 01 hold: one hard family survives and
14 proper families are pruned. They are not witnessed by the same carrier.
This is narrow support, not a measured universal near-worst law: the original
envelope already rejects 22 of 23, and the two rows behave differently.

The residual case suggests conditioning the same numerator bound on actual
forward parity. `TRA-S14` proves the necessary residual bound at every depth,
without enumerating hidden entrances. Here $206\to103\to155$ has prefix
$01$; the remaining length/weight are $(10,5)$ and the required numerator is
$2^{10}47-3^5 155=10463>2^5(3^5-2^5)=6752$.
Thus two hypothetical forward bits already reject this case. This is a
symbolic certificate, not proper physical refinement, and no early-horizon
law follows. It routes the finite envelope branch to its T1 baseline question.

The next contained compute replays this bound on the original panel, then
performs only canonical candidate-pool/first-critical availability preflight
on arithmetically selected larger rows. It must preserve hard candidates and
missing physical-realization work, not call candidate-only observations proper.

## Entry 24: Conditioned Bounds And Canonical Availability Round

**Date:** 2026-09-07

**Status:** completed supporting compute round; bounded inverse cases remain
partial. No empirical promotion or asymptotic claim.

The conditioned-envelope replay rejects 22 proper initial carriers at hidden
depth zero and the remaining one at depth two. The arithmetic larger-row
preflight tests 20,015 candidate integers on 15 rows, with nine complete
canonical pools and six truncated at 2500. Exactly 127 reach the first-critical
gate. Their source rows and full counts are in the consolidated finite report.

Canonical realization classifies those 127 as 94 noncanonical prefixes,
20 complete empty generators, two nonproper singleton families and 11 capped
generators. Early exact-prior suffix pruning resolves two of the caps as empty;
the final classification is $(94,22,2,9)$. No proper physical carrier is
certified on this selected frame; the nine caps leave properness unresolved.

Both singleton controls replay under early pruning. The other 11 candidates
and those controls all fail a forward-conditioned numerator bound, at depths
30--85. For the nine remaining inverse caps the forward depths are 50--85,
while reverse enumeration reaches depths 28--32 before its stated limits.
These are different algorithms and directions of traversal, not a lower bound
on decision complexity. No full-row census or inverse budget increase occurred.

The failed realization launch asserted 147 instead of the correct source sum
127 and stopped before physical evaluation; its outputs are retained. The
rerun used exactly the same source selection. The shared operational manifest
records this repair, test-fixture corrections, all source pins and frontiers.

## Entry 25: Availability Boundary And Scoped Next Debt

**Date:** 2026-09-07

**Status:** contained symbolic translation and post-round interpretation;
the adopted local route reaches its declared bounded-attempt endpoint.

Early canonical pruning is exact: a suffix of length $d$ and weight $b$
leaves prefix walk $ud-nb$, so require $ud\ge nb$ at each reverse depth.
Together with the observed prefix this is CRF-R6/R6a's full canonical prior.
The refinement made two capped cases decidable without increasing resources.
It did not manufacture a proper large-row carrier.

The useful distinction is now explicit: physical-carrier generation may be
expensive for the declared enumerator while its integer candidate has a short
forward rejection. Neither reconstruction necessity nor general analytic
intractability follows. The small-row forecast holds weakly, but its sole hard
case is eliminated by two additional hypothetical parity steps. Calling the
entire round near-worst would hide this favorable finite simplification.

For the nine unresolved generators, preserve $(n,u,x)$:
$(100,63,31/47/71/91/103)$ and $(149,94,703/1055/1583/2111)$, with their
fixed prefixes and durable reverse frontiers. T1's exact debt is a
count/predicate-preserving compression of this canonical fixed-count inverse
recurrence, or a proved proper-family construction supplying a new frame.
Simply expanding the budget is not the successor. No P3 scaling forecast
or proper-carrier scaling run opened. Larger omitted canonical integers and
other physical priors remain untested, not excluded; the two-component and
other retained local interfaces are not closed by this availability outcome.


## Entry 26: Incoming Order And Ancestral Rejection

**Date:** 2026-09-07

**Status:** symbolic integration of the external GPT return; six proved
or explicitly conditional theorem groups, with an open frontier proposal.
No computation or strategy reconciliation.

**Source:** [received return](./snapshots/2026-09-07-incoming-return.txt);
[claim and symbol audit](./TRA-incoming-audit.md). The snapshot is unchanged.
Promotions are [TRA-S15–S20](./tra-sync-results.md#tra-s15-common-terminal-pointwise-order-and-exact-merger)
and the theory result index. Existing `TRA-S12`–`TRA-S14` supply the exact
hidden language, inverse generation and forward-conditioned filtering;
these imports are not new claims of this return.

For the singleton one-component carrier retain
$N=n-q$, $U=u-B_Q$, $M_{\mathrm{in}}=3^{B_Q-A}$, its full rotated prior,
common terminal $x_*$, and required closing entrance $y_*$. Define
$H\preceq_{\mathrm{in}}\widetilde H$ by coordinatewise comparison of the
ordered hidden one-positions. `TRA-S15` proves

```math
H\preceq_{\mathrm{in}}\widetilde H
\Longrightarrow
\operatorname{PreState}_{H,j}(x_*)\ge
\operatorname{PreState}_{\widetilde H,j}(x_*)\quad(0\le j\le N).
```

For distinct words the inequality is strict until immediately after the
last differing bit, then equality holds. The adjacent-swap proof permits
positive rational intermediate words; strict merger uses determinism on
the original integer histories. This common-terminal theorem does not
contradict `RR-R6`'s crossing cyclic profiles.

`TRA-S16` reduces downward-closed vector tests to
$\operatorname{MaxIn}_\tau$, the maximal words of the exact hidden language,
and proves two-sided state-window order convexity. It neither bounds that
frontier's size nor reduces closure equality to its maximal elements.
`TRA-S17` proves the whole-carrier implication

```math
\exists H,j:\operatorname{PreState}_{H,j}(x_*)\in\operatorname{CertAnc}_n
\Longrightarrow\nexists w\in\mathcal C_\tau:D\mid\rho(w),
```

conditional on every certified ancestor avoiding eventual entry into any
least-period-$n$ cycle. Coprimality makes every zero cycle on this row have
least period $n$. A cycle-minimum bound alone is insufficient to certify
the basin premise; no numerical threshold is imported.

`TRA-S18` gives return time $k-j$ from an incoming/incoming meeting at
offsets $j<k$, and time $i+N-j$ from an incoming/observed meeting. A positive
time below $n$ rejects the carrier. The observed endpoints give time zero
at $(i,j)=(0,N)$ and closure time $n$ at $(q,0)$. For nonperiodic $x_*$ all
incoming meetings are synchronized and the only incoming/observed meeting
is the zero-time identity. This non-firing statement does not certify
nonperiodicity.

`TRA-S19` classifies every ordered unit entrance gap:

```math
\operatorname{PreIn}_H(x_*)-\operatorname{PreIn}_{\widetilde H}(x_*)=1
\iff
H=1^m00H_{\mathrm{tail}},\quad
\widetilde H=0\,1^{m-1}01H_{\mathrm{tail}}\quad(m\ge1).
```

At $B_Q=A$, a prior-permitted switch stays in the carrier and lowers all
pre-merger states. If the original word is zero, its switch is nonzero,
since its full numerator changes by the unit $2^q3^U$ modulo $D$.
This is a conditional proper pair, not a realized counterexample or a
universal availability theorem. For $B_Q>A$, entrance congruence forbids
unit gaps. `TRA-S20` supplies the conditional delayed-one family

```math
0^k1\,0^\ell H_{\mathrm{tail}}
\longmapsto0^{k+\ell}1H_{\mathrm{tail}},\qquad
\Delta\rho=2^k(2^\ell-1)3^{U-1},\qquad
\Delta\rho\equiv0\pmod{3^{u-A}}
\iff2\cdot3^{B_Q-A}\mid\ell.
```

Length, block availability and the full switched-prior test remain premises.
Upper-window survival is preserved; lower-window survival is not asserted.

**Notation corrections:** incoming states use $\operatorname{PreState}$,
entrances retain $\operatorname{PreIn}$, one-positions use
$\operatorname{OnePos}$, and surplus is written $B_Q-A$. These replace the
received collisions with $Z$, $\eta$, $\pi$ and $v$. The prior is locally
$\operatorname{Prior}_\tau:=\Omega_{j_0}$. Physical carrier words are tested
by $D\mid\rho(w)$, not intersected with the canonical bridge-zero set.
The audit records the remaining local renamings.

**Received forward proposal, not adopted direction:** seek a structural
restriction on the synchronized maximal incoming frontier. The declared
adversarial case is survival of the necessary windows with only same-clock
mergers and no certified ancestor. Preserve the exact hidden prior,
$M_{\mathrm{in}}$, $x_*$, $y_*$ and its frontier; the successor question is
whether legal residue structure forces an ancestral obstruction or a
restriction that excludes the specific entrance $y_*$. Frontier upper-window
infeasibility or a certified ancestral witness already terminates in
whole-carrier exclusion. If the frontier statistic is vacuous or purely
reconstructive, retain the exact target-membership problem and its unresolved
compression debt; no exclusion or efficient frontier construction follows.
The conditional switch families are constraints on proposed separation,
not a resolution of this remaining question. Numerical bounding remains
prohibited unless it clearly supplies a generic row-exclusion mechanism.
No canonical directions, packets or heuristic text are changed by this entry.


## Entry 27: Compensated Ternary Exchanges

**Date:** 2026-09-08

**Status:** external theory integration; `TRA-S21`–`TRA-S26` and the
canonical-prior subresult `TRA-S23a` proved in their stated domains.
The proposed splitting direction remains unadopted; no compute run.

**Source:** [unchanged return](./snapshots/2026-09-08-exchange-return.txt),
[verification and notation audit](./TRA-exchange-audit.md),
[results](./tra-sync-results.md#tra-s21-context-cost-and-compensated-splicing).
Existing `TRA-S12` supplies the received hidden-language and closure
identities; these are not promoted again.

For disjoint equal-composition block alternatives, set local surplus
$\operatorname{Surp}=B_Q-A$ and contextual exchange

```math
\operatorname{Exch}_i
=2^{\operatorname{Len}_i}3^{-\operatorname{Ones}_i}
\frac{\rho(W_i^1)-\rho(W_i^0)}{3^{|W_i^0|_1}}.
```

`TRA-S21` proves that changing a set $J$ subtracts
$\sum_{i\in J}\operatorname{Exch}_i$ from the baseline entrance. Subject
to the full prior, membership is exactly divisibility of that sum by
$3^{\operatorname{Surp}}$; closure is the stronger equality to the baseline
entrance minus $y_*$. An isolated local unit gap requires zero preceding
one-count and zero surplus. Thus the leading `TRA-S19` mode cannot be
repeated freely after fixed odd history.

`TRA-S22` proves that distinct effective valuations below surplus fix the
corresponding choices. A residue-preserving comparison at a lower depth
requires repeated minimal valuation and cancellation of its leading units.
Disjoint valuation-zero local gaps give at most one chart word per fiber
at positive surplus, or two at zero surplus. This counts only one chart.

`TRA-S23` partitions any pair's balanced excursions into inclusion-minimal
residue-preserving circuits under excursion-splice closure. Ordered
endpoints admit a monotone circuit path; every intermediate state vector
stays between theirs, preserving common two-sided windows. `TRA-S23a`
verifies splice closure for full rooted priors and fixed canonical-root
priors on coprime rows without extra nonlocal restrictions.

`TRA-S24` supplies the exact two-excursion arithmetic example with local
gaps $(1,21)$ and contextual exchanges $(1,56)$. At surplus one, neither
single change is admissible but their sum $57$ is. The four numerators
$(11,20,515,524)$ are exact symbolic evaluations; no probe was run.
Actual hard-carrier realization remains conditional.

`TRA-S25` clears denominators to the cyclic group of order
$3^{\operatorname{DenDepth}+\operatorname{Surp}}$ and bounds circuit arity
by that order. `TRA-S26` attains it for every fixed surplus and positive
denominator depth using explicit unrestricted binary charts. Only the
baseline and all-changed word lie in the baseline fiber; at zero surplus
all other chart words have nonintegral entrances. Both endpoint histories
exist for compatible positive terminals. This is not a construction under
the joint critical-prefix, canonical and hard-window hypotheses and does
not exclude bypasses outside the chart.

**Reconciliation:** incoming notation retains `PreIn`, `PreState`, `Hidden`
and the fixed prior. New quantities use descriptive local operators
`LocGap`, `Exch`, `Eff`, `Bal`, `DenDepth` and `Clr`; received $s,r,\sigma,
\lambda,\eta,Z$ are not repurposed. The full mapping is in the audit.

**Received proposal and branch payloads:** the open transfer asks whether
actual legal geometry and critical windows force large compensated trades
to split through other compatible histories. The proposed SC2 predicate is

```math
\begin{aligned}
\operatorname{Hidden}_\tau^V
&:=\{H\in\operatorname{Hidden}_\tau:
\operatorname{PreState}_{H,j}(x_*)\le V\ (0\le j\le N)\},\\
H\in\operatorname{Hidden}_\tau^V\setminus
\operatorname{Max}_{\preceq_{\mathrm{in}}}(\operatorname{Hidden}_\tau^V)
&\Longrightarrow\exists\widetilde H\in\operatorname{Hidden}_\tau^V:
H\prec_{\mathrm{in}}\widetilde H,\quad
\#\operatorname{Exc}(H,\widetilde H)\le2,
\end{aligned}
```

where `Exc` is the balanced-excursion decomposition. Preserve the physical
carrier separately from this analytically filtered language.

- **SC2-pass:** complete memberships, maximal frontier and an outgoing
  witness for every nonmaximal word certify finite monotone reachability.
  Successor question: prove a uniform legality/window splitting theorem;
  neither frontier-size control nor target exclusion follows from this pass.
- **SC2-fail:** retain a local maximum under all one/two-excursion moves,
  a larger compatible word, and the minimum excursion count over every
  larger word in the complete retained language. Successor question:
  establish a bypass-resistant family under the actual hard-carrier
  hypotheses, rather than irreducibility only in a selected chart.
- **SC2-null:** an empty language certifies whole-carrier exclusion;
  singleton/antichain languages make SC2 vacuous. Preserve that exact
  classification and target relation. Any transfer question must then concern
  a separately justified comparable hard-carrier family, not count vacuity
  as support for splitting. An incomplete census cannot certify either
  universal SC2 or minimal failure arity; preserve its unexamined domain and
  leave the exact whole-carrier decision unresolved.

The received suggestion to use the historical 23 proper prefix survivors
needs a scope correction. Entries 22–23 already exclude all their targets:
22 at envelope depth zero and the last after two forward bits. Some
window-filtered incoming languages remain nonempty, so the panel can test
finite geometry but is not an unresolved hard-carrier frame. No new frame,
preregistration or run is created. The next proposal remains hard theory on
joint legality/window transfer; numerical bounding is prohibited unless it
clearly yields a generic row-exclusion mechanism. Canonical directions,
packets, navigation and heuristic text are unchanged by this integration.


## Entry 28: Whole-Fiber Covers And Small Legal Escape

**Date:** 2026-09-08

**Status:** external theory integration as `TRA-S29`–`TRA-S32` and corollary `TRA-S28a`; a clear
new escape proposal is recorded, not promoted to adopted strategy. No probe.

**Source:** [received return](./snapshots/2026-09-08-cover-return.txt),
[scope and symbol audit](./TRA-cover-audit.md),
[results](./tra-sync-results.md#tra-s28a-upper-window-invariance-of-monotone-reachability).
The received hidden-language and terminal identities remain imports from
`TRA-S12`; no new full-determinant closure test is claimed.

**Imported proved:** concurrent local `TRA-S28` shows that a surviving history's entire upward cone
is unchanged by upper-window filtering:

```math
H\in\operatorname{Hidden}_\tau^V
\Longrightarrow
\{\widetilde H\in\operatorname{Hidden}_\tau^V:H\preceq_{\mathrm{in}}\widetilde H\}
=\{\widetilde H\in\operatorname{Hidden}_\tau:H\preceq_{\mathrm{in}}\widetilde H\}.
```

Consequently maximality and minimum excursion arity are unchanged. The
explicit path consequence is added as `TRA-S28a`: every bounded-excursion
monotone reachability set is unchanged from this starting history. Positivity was already
licensed by the carrier. Additional lower bounds above one and nonmonotone
conditions are outside the statement. The previous proposed role of upper
windows in selecting intermediate upward moves is therefore unnecessary;
windows still select which starting histories survive.

**Proved:** `TRA-S29` treats a thin pair: each moving one shifts by one,
except the last moving one, which shifts by two. If the endpoints have
the same residue modulo $3^{U+\operatorname{Surp}}$, their interval in the
complete fixed-composition residue fiber contains only those endpoints.
This remains true after any prior intersection containing both. A greatest
unit-shift index has unique lowest ternary valuation, which proves the
interval exclusion. No splice closure is required.

`TRA-S30` constructs such covers with every excursion count $m\ge3$ and
fixed surplus. Earlier positions are multiples of
$2\cdot3^{m+\operatorname{Surp}-2}$; a final exponent cancels their
geometric sum modulo $3^{m+\operatorname{Surp}-1}$. Thus every monotone
path between the specified endpoints needs an $m$-excursion edge, including
paths allowed to use words outside the original chart. Compatible positive
terminals give genuine histories. The example

```math
\operatorname{OnePos}(H^-)=(0,6,11),\quad
\operatorname{OnePos}(H^+)=(1,7,13),\quad N=14,\quad x_*=20
```

has numerators $(2249,8594)$ and entrances $(12053,11818)$, with difference
$235$. These are symbolic evaluations, not a computation round. The general
family is not shown to satisfy joint critical-prefix, canonical and actual
cycle-window conditions; unrestricted residue fibers are not silently
promoted to proper observation carriers.

**Proved:** `TRA-S31` gives a one-excursion upward escape from every lower
endpoint of this family, moving the first one from zero to
$2\cdot3^{\operatorname{Surp}}$. The escape shares the residue but lies
outside the endpoint interval. Any ordinary fixed canonical-cut embedding
of the pair also admits this escape, because adjacent mechanical ceilings
have gaps at most two. If the starting history survives its upper windows,
so does the escape. Extra nonlocal prior restrictions can change admission.
Hence this counterfamily does not refute SC2.

**Proved:** `TRA-S32` classifies thin same-residue pairs whose actual upper
one-position gaps are at most two. Necessarily surplus is zero and the pair
is $0^\ell1^m00H_{\mathrm{tail}}$ versus
$0^\ell0\,1^{m-1}01H_{\mathrm{tail}}$, with one balanced excursion.
In particular a thin multi-excursion obstruction cannot have its upper word
at the ordinary mechanical suffix ceiling. Merely lying below that ceiling
is not the theorem's hypothesis. This uses canonical geometry without
identifying canonical and minimum-state roots.

**Symbol reconciliation:** retain terminal-explicit `PreIn`/`PreState`,
`Hidden`, `Prior`, `Surp` and incoming order. Use local `Fib` for unrestricted
arithmetic fibers, `OneCeil` for canonical ceilings, `Step` for the exponent
period and $H^{\mathrm{esc}}$ for the escape. Received $\Pi,R_m,S,r,h$
are not reused for these new objects. The snapshot remains unchanged.

**Received new direction — small legal escape:** the proposed discriminator
is the same SC2 property, now stripped of redundant upward-window tests:

```math
\begin{gathered}
H\in\operatorname{Hidden}_\tau^V,\qquad
\exists\widetilde H\in\operatorname{Hidden}_\tau:
H\prec_{\mathrm{in}}\widetilde H,\\
\exists H^{\mathrm{esc}}\in\operatorname{Hidden}_\tau:
H\prec_{\mathrm{in}}H^{\mathrm{esc}},\qquad
\#\operatorname{Exc}(H,H^{\mathrm{esc}})\le2\ ?
\end{gathered}
```

This is a proposed theory refinement, not authorization to replace current
directions or launch a probe. Its selective outcome tree is:

- **E1, adversarial case:** a surviving nonmaximal history has no one- or
  two-excursion exit anywhere in the retained carrier. Preserve its complete
  prior and residue, a larger compatible word, and an exhaustive certificate
  partitioning blocked exits by residue failure, canonical position failure
  or additional prior restriction. This refutes SC2 on the declared domain;
  E2 asks whether the witness extends to a family under the joint hard-carrier
  hypotheses. A chart or endpoint-interval cover alone is not this witness.
- **E3, escape case:** a legal small escape exists for every surviving
  nonmaximal history in the declared domain. Preserve the escape rule and
  proof, or complete finite memberships and outgoing witnesses if only a
  finite statement is available. E4 is the uniform escape theorem for the
  actual retained hard-carrier class. Once uniform, the terminal conclusion
  is monotone reachability of some maximal element; frontier size, search
  complexity and exclusion of the exact entrance $y_*$ remain separate debts.
- **E5, non-firing case:** no surviving nonmaximal start exists. Preserve
  emptiness or the exact surviving maximal family; the escape implication
  is vacuous. Empty hidden-window language gives carrier exclusion, while
  surviving maximal starts retain the target-membership question. This
  establishes no splitting or escape evidence. Incomplete carrier coverage
  leaves E1/E3 undecided and must retain the unexamined domain explicitly.

The expected obstruction is below the mechanical ceiling with every small
escape blocked by residue, canonical headroom or another explicitly retained
constraint. Its existence and impossibility both remain open. The source
correctly treats the historical 23 carriers only as possible finite geometry
controls: their targets are already excluded. No new numerical bound, probe,
state packet, direction epoch, heuristic or navigation update is made here.

## Entry 29: Entrance Budget And Physical Exchange Transfer

**Date:** 2026-09-08

**Status:** local proved connectors `TRA-S27`, `TRA-S28`, `TRA-S33` and
`TRA-S34`; user-adopted four-step local continuation
[TRA-05](./directions/tra-directions-05.md). The concurrently integrated
external return remains separately recorded in Entry 28.

For the singleton-component context, the exact physical hidden language is
generated by the fixed-weight entrance interval in the incoming progression,
actual forward terminal/weight checks and the unchanged prior. For $U>0$,

```math
|\mathcal C_\tau|\le
\left\lceil\frac{2^{n-q}x_*}{3^{u-A}}\right\rceil.
```

Extending the component by $\ell$ bits at the same earliest root, $x_*$
and $A$ multiplies the unrounded budget by $2^{-\ell}$, not the actual
carrier size. Window clipping is subsequent; integer pinning is not physical
reconstruction. This gives a finite enumeration connector, not a generic
polynomial algorithm.

`TRA-S28` proves that upper windows preserve the entire upper cone of every
surviving history, hence its maximality and minimum upward excursion count.
Their role in SC2 is selecting starting histories, not creating bypasses.
The new external covers and their separate small escapes in Entry 28 are
consistent with this reduction.

For $m$ disjoint nontrivial exchange blocks, `TRA-S33` gives

```math
m\le\min\{U,N-U\},\qquad
m<\operatorname{DenDepth}+1+\sqrt{2(N-U)/\log_2 3}.
```

Linear physical arity requires linear denominator depth; the deep-context
branch can make this bound non-improving. `TRA-S34` combines first-critical
overshoot with `CC-R11`. An unchanged `TRA-S26` chart can fit only at
$(k,\operatorname{Surp},m)=(1,0,3)$; an unchanged `TRA-S30` construction
requires $m+\operatorname{Surp}\le6$. These are necessary transfer gates,
not existence claims at the remaining parameters. Denser constructions and
odd padding remain open; no generic bounded-arity theorem follows.

**Adopted order and exact debts:** finish the nine capped canonical families
by the forward entrance sieve; classify target hull geometry; test all
upward escapes in complete physical carriers, not endpoint intervals; then
coarsen the critical-root alphabet if this frame is empty or reconstructive.
The terminal tradeoff is whether useful rejection survives without any
nonproper answer. Its adaptive successor must preserve accumulated-transcript
properness. Failed realization exports exact empty intervals, failed SC2
exports every blocked bypass, and non-firing coarsening exports its complete
answer partition. Full trees and gates are in TRA-05; no unrecorded large-row
scaling or unrestricted analytic-hardness claim is adopted.

## Entry 30: Entrance, Order And Complete Coarse-Frontier Round

**Date:** 2026-09-08

**Status:** completed exact probe outcomes; supporting evidence, not promoted
empirical results. Mathematical details are consolidated in
[the finite report](./compute-returns/TRA-finite-01.md); commands, pins,
streams, resource totals and replay checks are in the
[shared manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md).
Preregistrations: entrance 01, order 01, coarse 01 and frontier 01.

The forward entrance sieve exhausts 148079 primary entrances over the nine
formerly capped canonical cases. All nine canonical carriers are empty:
eight have no positive fixed-count history; $(100,63,71)$ has one unrestricted
entrance, 3175, whose canonical prefix first fails at position 94. Both old
singleton controls replay. The 127 putative observations now split as
$94+31+2$ noncanonical-prefix / unrealized-canonical / singleton cases.
Six of the original larger candidate pools remain truncated.

The complete 42-carrier order audit covers 109 histories and 320 ordered
distinct pairs. All 23 proper positive families satisfy the two-excursion
escape predicate. Maximum cover / minimum-escape maxima are $(2,1)$ on
row 21 and $(3,2)$ on row 22. The proper window subfamilies have ten
nonvacuous one-excursion passes, two singletons and 11 empties. Every
surviving upper cone is unchanged by filtering. These targets were already
forward-rejected before this audit.

The initial 21-instance coarse panel replays all 363985 fine carriers from
700910 rooted words. Its noncontrol dyadic budgets are already nonproper
at $c=0$. The cutoff/refinement connector `TRA-S35` then permits an exact
all-precision frontier with 32 partition builds, including six first-bad
boundaries. First nonproper ternary precisions are $(5,4,3,3)$ at dyadic
budgets $0,1,2,3$ on row 21, and $(6,5)$ at budgets $0,1$ on row 22.
All higher dyadic budgets fail by the explicit singleton gate.

Across all 26 all-proper precision pairs, the coarse CRT/decoded-prefix
gate G0 rejects no answer. The actual first-critical type/window gate G1
has new ternary rejection gains at 19 proper precision pairs. At
$(n,u,b,c)=(22,13,0,5)$, all 841 answers are proper; 790 reject and 51
survive, each with one integer. Their rooted populations are 458184 and
39236. The surviving key $(k,A,r_3)=(9,5,188)$ has 4536 rooted words,
4220 necklaces and 4220 phases while retaining only integer 188.

All four runs complete within their caps; source, identity, fine-partition,
type-only, singleton and monotonicity controls pass. Only the four new
focused test files were run, not the full suite.

## Entry 31: First-Query Boundary And The Adaptive Connector

**Date:** 2026-09-08

**Status:** theory/strategy synthesis of the adopted four-step continuation.
`TRA-S35` is proved and indexed; finite outcomes retain Entry 30's scope.

`TRA-S35` exhibits an extreme-word singleton at every dyadic precision
$b\ge\operatorname{DyadGate}$ and proves that all-answer properness is
downward closed under precision refinement. Together with clipped ternary
saturation at $c=u$, it makes the frontier computation exhaustive for this
first-query alphabet on the two rows. It does not govern an adaptively
restricted or canonical-only prior.

**Prediction audit:** the preregistered no-joint-event forecast passes on
its initial near-threshold panel. Its failure is already due to dyadic/type
overdisclosure at $c=0$; it is not evidence against all smaller precisions.
The exact completion finds genuine G1 phase gains. Hence the broad claim
that useful rejection always forces physical reconstruction is false in
this model, while the weaker G0 first-query primitive has an exact finite
non-firing boundary. The contrast is between declared arithmetic primitives,
not a generic complexity lower bound or a special statistical zero signature.

**Next connector:** for coarse observations at roots 0 and $j$, with the
connecting arc $P$ physically disclosed, preserve the full physical child
intersection and the shared hypothetical candidate set. Here $G(o)$ denotes
the selected sound root gate, specifically $G_1$ in the proposed audit:

```math
J(o_0,o_1)=\{x\in G(o_0):T_P(x)\in G(o_1)\}.
```

Empty $J$ soundly rejects; every attainable child of an admissible query,
including rejecting children, must retain two necklaces and two phases.
For the same-root refinement $j=0$, $P$ is empty and this is intersection
of the candidate sets. For $j>0$, hypothetical G1 bits alone do not supply
a physically disclosed connecting arc. Any comparison using independent
root integers instead of this transport is only a relaxation.

With effective ternary precisions $c'_0,c'_1$ and $a=|P|_1$,

```math
c'_1\le c'_0+a
\Longrightarrow
r_{3,1}\equiv2^{-j}(3^a r_{3,0}+\rho(P))\pmod{3^{c'_1}}.
```

This follows from the exact rooted affine transport: the second ternary
answer is then already determined. New type/dyadic information may still
matter. Genuine additional ternary precision requires $c'_1>c'_0+a$.
Separately, a physical transcript locating all $z$ zeros reconstructs its
word. Apply both gates before building a larger adaptive game.

The concrete surviving frame is the 51 pinned but proper row-22 answers at
$(b,c)=(0,5)$, not the empty larger canonical cases. First audit a conditional
same-root precision refinement, or establish a genuinely disclosed arc
before a displaced-root query. A proper new rejection exports its surviving
children; a nonproper child exports its full accumulated carrier; a
non-firing transported candidate exports its integer and compatible words.
Full fine-prefix G1 survivors already forbid a complete same-root G1-only
closure tree: preserve those as adversarial controls, not rediscover their
survival by increasing precision. Further exclusion needs either genuine
cross-root coupling or an independently justified stronger arithmetic
predicate. This is a precise local opening, not an automatic larger-row run.

A directly connected alternative avoids spending a round rediscovering the
same-root obstruction: row 22 at $(b,c)=(1,4)$ has 604 proper answers,
534 G1 rejections and 70 survivors. A second root at offset one has a
physically disclosed connecting bit. With actual effective precision four
at the first root, request nominal ternary precision five if that bit is
zero and six if it is one; audit clipping at the second root and retain
only claims whose effective precision exceeds $4+|P|_1$. This is the
one-bit connected frame for testing new ternary information and
joint candidate transport. If every such query has a nonproper child,
preserve those children as a boundary of this declared policy family; if
all transported candidates survive, preserve them as a non-firing outcome;
if a proper joint rejection occurs, preserve its remaining branches.
No outcome would by itself settle the full adaptive game.

For this row, $k+A\in\{14,15\}$ and $A\le k$ give $u-A\ge6$ at
every root, so budgets four, five and six are never clipped. Under the
known one-bit arc, the proposed second ternary datum is exactly one more
first-root ternary digit, while its dyadic datum supplies a second first-root
bit. Therefore compare the coupled predicate with the same-root $(2,5)$
precision refinement before calling any gain genuinely cross-root. The
extra second critical type/window information is the remaining candidate
connector. The complete frontier above concerns fixed first-query precision
pairs, not type-dependent precision rules.

## Entry 32: Connected Observations And Exact Dense Fibers

Date: 2026-09-08. Status: local symbolic continuation, independently audited.
The most recent integrated external return remains the whole-fiber cover
push recorded in Entry 28; no later return was found. Its distinction
between covers, whole-fiber escape and actual-window transfer is retained.
New proved statements are in `tra-sync-results.md` and the theory index.

`TRA-S36` identifies the row-22 connected query exactly with same-root
$(2,5)$ precision plus zero to two physical endpoint bits. For its refined
first-root candidate set $B$ and second-root set $S$, `TRA-S36a` proves

```math
J\ne\varnothing\iff(B\ne\varnothing\ \land\ S\ne\varnothing).
```

Indeed physical residues force
$4\cdot3^{5+a}\mid2y-3^a x-a$, whereas $x,y\in[1,312]$ give
absolute residual at most $935<972$. This rules out an independent
transport-only obstruction in the declared connector, not other alphabets.

`TRA-S37`–`S38` give dense thin covers and a complete numerator-lift sieve.
Writing $H_r^-=(101)^r1001100$, $H_r^+=(011)^r0100101$,
$(N,U)=(3r+7,2r+3)$, the numerator difference is $3^{U+1}$ and the
cover has $r+2$ excursions despite only one upper gap exceeding two.
The sieve tests at most $\lceil2^{N-U}/3^s\rceil$ lifts at surplus $s$,
with both weight and exact numerator replay.

`TRA-S37a`, `S40`–`S41` explain and exhaust this family analytically.
The blocks are two cuts of $-7\to-10\to-5\to-7$. Every compatible
word maps a negative integer affinely to $-35/32$, forcing $3r+2$
actual negative-integer steps before a five-bit defect. A finite tail table
and amplitude growth bound classify every entrance. For $r\ge1$,

```math
\mathcal F_{r,0}=\{H_r^-,11100(101)^{r-1}00101,H_r^+\},\quad
\mathcal F_{r,1}=\{H_r^-,H_r^+\},\quad
\mathcal F_{r,s}=\{H_r^-\}\ (s\ge2).
```

The middle word is incomparable with the lower one. Thus the only upward
escape at surplus zero or one has arity $r+2=(N-1)/3$: no uniform
bounded-excursion escape theorem holds for unrestricted residue fibers.
This is an analytic classification, not promotion of the finite run.

`TRA-S39` embeds the padded endpoints into proper canonical two-root
critical carriers on $(n,u,z)=(7r+9,4r+5,3r+4)$, $r\ge3$.
Their observed component already has no universal-window integer state.
`TRA-S42` supplies the contrasting bypass: for $r\ge2$ and common
padding $\ell\ge6$,

```math
B_{r,\ell}=0^6(101)^{r-2}1001101010101\,0^{\ell-6},\qquad
\rho(B_{r,\ell})-\rho(H_r^-0^\ell)=49\cdot3^{U+2}.
```

It is a one-excursion escape at surpluses zero, one and two. For the
canonical embedding $\ell=2r-4$, it is canonically legal for $r\ge6$.
Six added zeros suffice independently of rank; six is not claimed minimal.
The mechanism is the negative ancestor $448\to224\to112\to56\to28
\to14\to7$, admitted by the enlarged defective suffix. Neither family
establishes an obstruction in a window-surviving canonical carrier.

## Entry 33: Connected, Dense And Padding Compute Round

Date: 2026-09-08. Status: complete probe outcomes; supporting evidence.
Local preregistrations: `TRA-couple-01`, `TRA-dense-01`, `TRA-pad-01`.
The shared operational manifest is
`working_data/tractable-row-atlas/TRA-c01-01-summary.md`; the consolidated
mathematical return is `compute-returns/TRA-finite-01.md`.

Connected audit: 70 first-answer parents, 71940 rooted words, 482 full
children; 29 admissible closed parents, 40 admissible surviving parents,
one inadmissible parent. There are 403 baseline rejections, 38 additional
endpoint rejections and 41 surviving children. The one nonproper child
is rejected but still invalidates its parent. Every rejected child has
an empty second marginal; 37 endpoint gains fail bits and one fails a
window. Ten of the 29 parent closures require endpoint gains.

Unpadded audit: all $r=0,\ldots,12$, $s=0,1$; 174687 numerator lifts,
66 fiber records, 28 upward alternatives. Every $r\ge1$ case has only
$H_r^+$ above $H_r^-$ and minimum arity $r+2$. At $r=0$ the minima
are one and two. These finite observations preceded the analytic exhaustion
in Entry 32 and are now independently explained by it.

Padded audit: $r=3,4,5,6$, padding $2r-4$, surplus one; 99564 lifts,
59 fiber records, 39 upward alternatives. Fiber sizes are $(2,6,25,26)$;
minimum escape arities $(5,1,1,1)$, while cover arities remain $(5,6,7,8)$.
No canonical or state-window filter was applied to these arithmetic fibers.
All three probes finished within their preregistered ceilings; all 18
focused tests and Ruff pass. No full test suite or ambient row census ran.

## Entry 34: Prediction Audit And The Surviving Interface

Date: 2026-09-08. Status: user-authorized local strategy assessment.
TRA-05 remains the governing local outcome tree; no program epoch,
state-packet, heuristic-register or external-handoff update is made.

The connected-query forecast of endpoint gains with admissible survivors
holds. Its absence of a refined-marginal joint-only obstruction is now
forced by a theorem and earns no empirical prediction credit. The unpadded
forecast that cover arity would overstate minimum escape was false on all
positive-rank cases, then analytically falsified uniformly. The distinct
padding forecast—some small bypass after embedding—holds and has a uniform
six-zero identity. These are separate predictions, not one retrospectively
successful use of “near-worst.”

The new boundary is sharper in both directions. Bounded-excursion incoming
repair fails uniformly in unrestricted fibers, but the counterfamily itself
has a compact exact classification: move arity is not description complexity
or a lower bound on arbitrary analysis. Canonical critical legality permits
large covers, but constant padding can destroy escape resistance. None of
this distinguishes the global zero fiber or proves a general analytic no-go.

The remaining transfer question is now specific. For a proper canonical
critical transcript with a surviving necessary component integer state,
take a window-valid hidden history. Can its minimum upward escape arity
grow without bound, or does survival impose a uniform bound under explicit
prior hypotheses? `TRA-S15` says upper windows cannot remove an upward
escape above a surviving history. A useful window theorem must therefore
exclude the difficult **base histories**, not claim that clipping their
upper cones creates repair. Our two explicit constructions do not answer
this: one misses the canonical embedding, and the other has an empty
component state set and admits a simple padded bypass.

Next local theory node TW preserves either a realizable growing-arity family
with its complete no-bypass proof, or an explicit window/legality inequality
excluding such base histories. An empty finite state population is a
non-firing realization outcome, not evidence for a uniform escape bound;
its payload must be the exact failed component-state constraints and a
specified replacement prior. A proved uniform bound would still need the
endpoint/target connector before any row-closure claim. No further census
is queued. The coarse adaptive-policy and other retained fronts remain open.

## Entry 35: Local Result Review And Window-Bound Integration

Date: 2026-09-08. Status: user-requested review and result integration.
Reviewed the local additions `TRA-S27`–`TRA-S44`, including `TRA-S28a`,
`TRA-S36a` and `TRA-S37a`, against their definitions, derivations and
existing imports. The received cover return retains its separate provenance
in `TRA-cover-audit.md`; the later local derivations are not attributed to
that external return.

The entrance sieve, upper-cone identities, thin-cover valuation argument,
sparse-family length restrictions and coarse-query normalization retain
their stated scopes. The dense-fiber exhaustion in `TRA-S41` uses the
explicit five-bit tail table and amplitude inequalities, rather than a
finite-run extrapolation. Its unrestricted upward-escape obstruction and
`TRA-S42`'s padded bypass are compatible: padding changes the full fiber.
The canonical examples in `TRA-S39` and `TRA-S42` still have empty
necessary component state sets. None proves a window-surviving hard carrier
or a general computational lower bound.

Two additional local theorems were present in the results file but absent
from the theory index and this ledger. Both are now integrated:

- **Proved (`TRA-S43`).** A positive history shadowing $k$ repetitions of
  a negative periodic word with parameters $(m,b,-a)$ has entrance
  $2^{mk}j-a$ and exit $3^{bk}j-a$, for a positive integer $j$.
  The dense lower family's longer actual parity prefix gives
  $V\ge6\cdot9^k-10>4\cdot9^k$ for $k\ge1$. Its compatible terminal
  parametrization follows by substituting the exact dense numerator.
  The result now explicitly declares the integer domains, negative-map
  extension, absence of row assumptions and a tagged general window bound.
- **Proved using imported CC-R11 (`TRA-S44`).** For a dense lower hidden
  word $H_k^-0^\ell$ after a decoded component containing its earliest
  first-critical prefix, at surplus zero or one, a positive hidden history
  inside the universal row window requires $n\le4095$, $k\le376$.
  First-critical geometry gives $u<4k+2\operatorname{Surp}+d_2+8$.
  Combining the shadow bound with $V<2^{d_2}(3/2)^u$ gives
  $23k<48d_2+36\operatorname{Surp}+84$. The imported denominator bound
  then gives $n<(5720+6020\log_2n)/23$; monotonicity beyond $4096$
  proves the finite cutoff. The universal ceiling and $d_2$ are explicit
  beside the statement, and its parameter hypotheses are tagged.

The finite bound needs no canonicality, physical properness, surviving
component integer, prime determinant or closure assumption. It is a
necessary restriction on this one family, not an exhaustive exclusion of
the remaining finite domain or a bound for arbitrary hidden words.

The connected, dense and padding summaries agree with the recorded
operational manifest and retain their finite domains in
`compute-returns/TRA-finite-01.md`. They remain supporting evidence; no
additional empirical or computer-assisted theorem promotion is made.

Validation: all 36 tests in the seven new entrance, order, coarse,
frontier, connected, dense and padding test files pass using the existing
project environment. Document checks find 189 unique equation tags,
47 named results represented in the theory index, balanced results-file
fences and existing local link targets; `git diff --check` passes.
These checks do not replace the symbolic proof review. No probe or full
test suite ran. This integration updates only the results file, theory
index and append-only ledger; strategy reconciliation remains separate.

## Entry 36: Exhaustive Dense-Window Compute Round

Date: 2026-09-08. Status: complete exact probe outcomes, independently
verified. Local preregistrations: `TRA-window-01`, `TRA-wcheck-01`.
The shared manifest is `working_data/tractable-row-atlas/TRA-c01-01-summary.md`;
the mathematical report is `compute-returns/TRA-finite-01.md`.

On every positive coprime row $5\le n\le4095$, test dense lower histories
$(101)^k1001100\,0^\ell$, $k=1,\ldots,376$, surplus $s=0,1$, all
padding permitted by the first-critical type, and every positive integer
history permitted by its exact terminal progression and upper window.
The row domain contains 1097025 positive rows, including 667482 coprime
ones. Necessary peak/type gates retain 54 rows, 85 $(n,u,k,s)$ cases,
595 padding contexts and 105 typed hidden-window histories. All 105 obey
their hidden windows. Their forced components have first failures

```math
100\text{ weight},\qquad1\text{ first-critical type},\qquad
4\text{ component window};\qquad0\text{ survivors}.
```

The largest retained context has $n=73$ and rank eight; nonempty terminal
progressions reach $n=65$ and rank seven. The case
$(n,u,k,s,\ell,j)=(27,17,1,1,0,177)$ has hidden entrance $5657$,
terminal $1343$, component exit $5453$ and $V=26017$. Its component
weight and both windows pass, but its actual critical type $(13,9)$
does not have the required weight $11$.

The independent checker covers the full row domain through critical
weight, then tests 2062 terminal integers using the ternary progression
instead of the original shadow parameter. It recovers exactly the same
contexts, 105 hidden-window histories, full paths and component failures.
No canonicality, properness or additional residue filter is needed.
Both runs complete within their preregistered ceilings. Their raw
certificates and hashes are preserved in the manifest and verifier.

## Entry 37: Uniform Family Exclusion And Shadow Dilution

Date: 2026-09-08. Status: local theory continuation and certificate
integration; `TRA-S45`–`S46` are recorded in the results file and theory
index. The earlier review in Entry 35 is preserved unchanged.

**Proved (`TRA-S45`).** Let a hidden word contain a repeated fixed
negative integer period with total odd mass $M$, negative periodic point
$-a$, and let $R=U-M$ denote its other odd mass. With surplus $s$,
$\lambda_3=\log_2 3$, and $3^M\ge2a$, window survival requires

```math
(2-\lambda_3)M
<\lambda_3d_2+2(\lambda_3-1)(R+s+1)+1.
```

The result states the exact effective row bound when $R+s$ is bounded.
Thus replacing the three-cycle shadow by another fixed negative period,
while keeping only bounded other odd mass and surplus, cannot give an
unbounded-row window-surviving family. External zero padding does not
evade this restriction. The repeated block need not start the hidden word.

**Proved with analytic reduction and exact finite certificate
(`TRA-S46`).** `TRA-S44` reduces all embeddings of the padded dense lower
family at surplus zero or one to a finite domain. Entry 36 exhausts its
necessary histories and forced components, discharging the named
TW-DENSE-WINDOW obligation. Consequently this entire family fails the
critical component/hidden window conditions on every standing positive
coprime row. This is stronger than rejection of the earlier chosen
canonical embedding and needs no determinant-factor assumption.

This promotion uses the exhaustive certificate to complete a uniform
family-exclusion proof, not sampled absence or the size of a run. It is
not a purely analytic exclusion of the finite domain. The exact peak
identity in `TRA-S43` now explicitly covers the whole padded hidden path.
No general escape-arity bound, zero-fiber exclusion or computational
complexity lower bound follows.

## Entry 38: The Remaining Escape Connector

Date: 2026-09-08. Status: user-authorized local continuation assessment;
no program-direction, state-packet or navigation reconciliation.

TW now has a genuine family-specific window obstruction, rather than just
an empty state sample: negative-cycle shadowing enforces exponential
positive-state cost, and first-critical geometry plus the denominator
bound makes that cost unaffordable beyond an effective scale. The small
remaining cases fail before canonicality and properness. This sharpens
severity without proving that all difficult histories are shadows.

The expected failure of this known construction was preregistered, so its
absence earns no new prediction credit. The useful payload is the uniform
exclusion and the additional-odd-mass inequality. Unbounded escape might
still use growing additional odd mass or surplus, row-dependent negative
periods/amplitudes, or distributed nonperiodic structure. Constant zero
padding or a different fixed negative cycle with a bounded defect is no
longer an adequate replacement strategy.

There is a precise algebraic connector for the first alternative. For
$H_k^\pm$ of weight $U=2k+3$ and any common suffix $B$ of weight $b$,
the existing concatenation identity gives

```math
\rho(H_k^+B)-\rho(H_k^-B)=3^{U+b+1}.
```

Thus the enlarged endpoints still share their residue fiber at surplus
zero or one, and their prescribed interval still has arity $k+2$.
This does not control the full upper cone: extra suffix freedom can create
new small escapes. In contrast, a common prefix $P$ of weight $b$ gives
difference $2^{|P|}3^{U+1}$; congruence at the enlarged modulus requires
$b+s\le1$. Growing odd mass cannot simply be prefixed to the old pair.

The selective successor is **TW-M**: can growing odd mass in a common
suffix retain large *minimum* escape arity and allow an integer window
realization? A first candidate class is $B=1^t0^\ell$ with $t$ growing
with $k$; retaining terminal zeros avoids the immediate canonical failure
of a word ending in one. No viability of this class is asserted.

- A small escape exports its explicit word and numerator identity to a
  uniform suffix-bypass question; it is not evidence against other families.
- Persistent large minimum arity requires a complete cone certificate,
  then its exact window/critical realization test. Failure there exports
  the failed integer inequalities, not a general bounded-repair claim.
- A proper canonical window survivor requires both full no-bypass and
  integer-history certificates before it challenges bounded repair.
- A singleton, maximal endpoint or cost-limited cone is not an escape
  lower bound; preserve that exact degeneracy or unfinished lift interval.

This is a connector ready for a separately preregistered bounded test,
not an additional census launched in this round. The target/endpoint
connector and the other coarse-policy fronts remain separate open debts.


## Entry 39: Odd-Suffix Stabilization And Growing Slack

Date: 2026-09-09. Status: external GPT theory integration as `TRA-S47`–
`TRA-S52` and `TRA-S52a`; no new computation or strategy reconciliation.

The [received return](./snapshots/2026-09-09-odd-suffix-return.txt) is
preserved unchanged. The [audit](./TRA-odd-suffix-audit.md) records proof,
notation and scope checks; the [results](./tra-sync-results.md#odd-suffix-context)
and theory index contain the promoted statements. The previous proposed
odd-suffix connector in Entry 38 is advanced without rewriting that entry.

**Proved, exact interface (`TRA-S47`).** For
$W=H_{\mathrm{head}}1^m0^\ell$, every larger same-composition word has
nondecreasing suffix displacements between zero and $\ell$. Reading them
backward gives

```math
\operatorname{SufCarry}_0=0,\qquad
\operatorname{SufCarry}_{j+1}
=\frac{2\operatorname{SufCarry}_j+2^{\operatorname{Shift}_{m-1-j}}-1}{3}.
```

Residue admission is exactly integral carries plus the head condition
$\rho(\widetilde H_{\mathrm{head}})\equiv
\rho(H_{\mathrm{head}})-2^{N_0}\operatorname{SufCarry}_m
\pmod{3^{U_0+\operatorname{Surp}}}$, with head length
$N_0+\operatorname{Shift}_0$. The interface range depends only on slack,
not the dense-core rank or odd-run length. The complete word and retained
prior remain necessary; this is not a target-equality decoder.

**Proved, stabilization and head barrier (`TRA-S48`–`TRA-S49`).** The only
reachable recurrent modes are displacement words $0^m$ and $1^{m-1}2$;
all other paths form a finite exceptional language at fixed slack. An
effective $\operatorname{StabLen}(\ell)\ge2$ exists, and two suffices
for $0\le\ell\le5$. The shifted recurrent interface $(1,1)$ requires
an ordered one-slot extension of $H_k^-$ with residue
$\rho(H_k^-)-2^{3k+7}$. A complete six-bit symbolic head-tail analysis
proves this impossible even at surplus zero. No numerical search or
negative-cycle classification is used in that head barrier.

**Proved, complete cone persistence (`TRA-S50`).** For $k\ge1$ and
$m\ge\operatorname{StabLen}(\ell)$,

```math
\operatorname{UpFib}_{\operatorname{Surp}}(H_k^-1^m0^\ell)
=\begin{cases}
\{H_k^-1^m0^\ell,H_k^+1^m0^\ell\},&\operatorname{Surp}=0,1,\\
\{H_k^-1^m0^\ell\},&\operatorname{Surp}\ge2.
\end{cases}
```

Minimum strict upward escape arity is $k+2$ at surplus zero or one.
This is over the whole residue cone, not a chart. A prior retaining both
endpoints preserves it; positive-window realization and canonical admission
are not proved. For slack zero through five, every odd suffix length at
least two is covered. Only exceptional transient interfaces can produce
new suffix-created words for the dense head.

**Proved, two-shadow transfer restriction (`TRA-S51`–`TRA-S52a`).** Let
$\lambda_3=\log_2 3$. Joint root and first-critical-exit windows imply

```math
\log_2x_*<
(\lambda_3-\lambda_3^{-1})(U+\operatorname{Surp})
+(2-\lambda_3^{-1})d_2+(1-\lambda_3^{-1})\theta,
\qquad0\le\theta<2.
```

For an actual $H_k^-1^m0^\ell$ history, positive integers $j,b$ satisfy
$3^{2k+2}j-2^{m+5}b=1$ and
$x_*=(3^{m+1}b-1)/2^\ell$. Their two separate lower estimates yield

```math
\operatorname{RateGap}(2k+m)
<\ell+(2-\lambda_3^{-1})d_2
+9+\lambda_3\operatorname{Surp}-(5+\operatorname{Surp})/\lambda_3,
\qquad
\operatorname{RateGap}
=\frac{\lambda_3+1-\lambda_3^2}{\lambda_3(\lambda_3+1)}>0.
```

The full component window bounds its extra length by
$\log_2V+2\operatorname{Surp}$. Combining this with first-critical
geometry and `CC-R11` gives an explicit inequality
$n<C_1\ell+C_2d_2+C_3$ for either surplus zero or one, with the coefficients
spelled out in `TRA-S52a`. Thus each fixed slack permits only an effectively
finite row, rank, suffix-length and integer-history domain. This handles
simultaneous growth of both odd masses; it does not assume bounded
`RestOdd` as in `TRA-S45`.

**Corrections and limits:** the source's claimed equivalence of its two
terminal lower estimates and their common maximum inequality is only a
weakening; the result remains valid. The recurrent-state proof is stated
for reachable fixed states, not arbitrary occurrences of their numerical
carry at another label. The length-one shifted displacement has interface
$(2,1)$; interface $(1,1)$ is asserted only at stabilized lengths at least
two. Effective finiteness is not emptiness or an affordable compute budget.
The zero-padding certificate `TRA-S46` does not cover the added odd run.

**Symbol reconciliation:** head $A$ becomes $H_{\mathrm{head}}$; critical
weight $A$ is preserved. Suffix length is local $m$, surplus remains
`Surp`, and comparison words are $\widetilde W$. `Shift`, `SufCarry`,
`Room`, `SufExceptions` and `StabLen` describe the automaton. Rate constants
use `RootRate`, `DefRate`, `TermRate`, `RateGap` and `OddConst`; received
$S,Z,R,\gamma,\kappa,\Delta$ are not repurposed. The full mapping is in
the audit, and no new global notation is reserved.

**Received forward proposal, not adopted direction:** at fixed slack, a
sufficiently long odd suffix preserves large arity but gives only a finite
possible critical-window domain. The scalable open branch is growing slack
and its exceptional transient interfaces. Preserve the following branches:

- **OS-F, fixed-slack realization:** the suggested slice is $k\ge1$,
  $m\ge2$, $1\le\ell\le5$, surplus zero or one, on all standing rows.
  A positive witness must preserve a singleton
  $\operatorname{CompState}_\tau(Q)$, actual component/lower histories,
  both endpoint prior admissions and physical properness. `TRA-S50` then
  certifies the full no-bypass statement without a cone census. The successor
  is the exact target/endpoint question; such a witness alone is not zero.
- **OS-E, exhaustive empty slice:** an exact certificate covering the full
  finite reduction proves uniform exclusion on that declared slice/prior.
  It does not exclude all fixed slacks, suffix length one, or growing slack.
  Preserve the exact failed integer/type/window conditions and pass them
  to OS-G as constraints on a scalable construction.
- **OS-G, growing-slack transfer:** classify which exceptional interfaces
  $(\operatorname{Room},\operatorname{SufCarry}_m)$ admit ordered legal
  heads and actual critical-window states. A forced small escape must carry
  its whole-word residue, order and prior proof. A surviving large-arity
  family must have complete no-bypass and integer-realization certificates.
  Either payload answers a precise branch of the remaining escape question;
  neither follows merely from a finite interface count at fixed slack.
- **OS-N, non-firing or underpowered:** a singleton/maximal prior intersection
  supplies no strict-escape lower bound; preserve that classification.
  An uncompleted finite search retains its unexamined domain, not an empty
  result. Large effective cutoffs alone justify no run and no exclusion;
  the successor remains a structural reduction of the preserved head and
  integer constraints, or the OS-G theorem question.

No numerical cutoff or probe is launched. The user's numerical-bounding
restriction remains active except where a bound clearly supplies a generic
row-exclusion mechanism. Current strategy, packets, heuristics and navigation
are not updated by this return integration.


## Entry 40: Fixed-Slack Feasibility Pilot

Date: 2026-09-09. Status: user-authorized bounded compute round, partial
intended domain; supporting evidence only. Governing branches OS-F/OS-N
from Entry 39. No result-index or strategy promotion.

[Preregistration](./preregistrations/TRA-odd-feas-01.md) records the
conservative fixed-slack reduction $n<262144$, obtained from exact rational
upper estimates in `TRA-S52a`. The bound is sufficient, not optimized;
no unrestricted scan of that domain was launched. A 45-second pilot targeted
all standing rows through $512$, every eligible $k\ge1,m\ge2$, slack
one through five and surplus zero or one. Its exact integer progression
simultaneously enforces the two-shadow equation, terminal integrality and
both hidden peaks, then replays the forced component.

The cap completed all lengths through $308$: 3783 coprime rows, 9266055
typed contexts, 347 nonempty progressions and 779 positive hidden-window
histories. All fail the component conditions: 747 weight, 32 first-critical
type. The partially scanned length $309$ adds 51608 contexts and no
histories; the exact pending cursor is preserved. All nonempty progressions
occur at $n\le111$, maximum core rank ten and odd suffix length fifteen.
The mathematical domain and one material case are in
[the finite report](./compute-returns/TRA-finite-01.md#fixed-slack-odd-suffix-pilot).
No canonical/properness assumption is needed for this completed-domain
relaxation exclusion. Nothing above the completed range is excluded.

Five focused parameter tests compare the CRT sieve with explicit small
integer-history domains. Independent post-run replay checks all 779 saved
paths and first component failures. Ruff and `git diff --check` pass.
The [shared manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md)
records the source hashes, exact command, failed sandbox-only screen launch,
successful detached launch, terminated session, logs, CSVs, JSONL paths,
checkpoint and final counters. Peak RSS is 23838720 bytes and elapsed time
45.003 seconds. No full test suite ran.

The measured cost is dominated by millions of typed contexts with empty
integer progressions, not by trajectory replay. This implementation does
not make the full fixed-slack domain a quick computation. Its preserved
OS-N successor is structural pruning of those empty progressions before
any separately authorized larger run; no increase in resource ceiling or
new theory direction is adopted from the partial outcome.


## Entry 41: Larger-Row Fixed-Slack Sample

Date: 2026-09-09. Status: user-authorized completed sampling round;
supporting evidence, with exact necessary row gates distinguished.

[Preregistration](./preregistrations/TRA-odd-sample-01.md) fixes seed
20260909, six lengths in each of ten bands from 309 through 262143,
and the two largest eligible coprime weights at each length. This favors
near-determinant-boundary rows; it is not uniform row sampling.
The complete realized schedule spans $325\le n\le248352$.

Of 120 rows, all 72 selected above 4096 fail the conservative necessary
mass interval derived from `TRA-S52` and first-critical geometry. The
remaining 48 rows receive 3072 distinct sampled core/suffix pairs and
30720 slack/surplus subcontexts. Type admission rejects 15185; the other
15535 have empty exact positive-integer/hidden-peak progressions. No history
reaches component replay. The largest gate-passing row is $(4090,2579)$.
No all-context exclusion is inferred for these 48 rows or for unsampled rows.
This is a non-firing history sample, not a measured component failure rate.

The [finite report](./compute-returns/TRA-finite-01.md#larger-row-fixed-slack-sample)
gives the mathematical domain and counts. The
[shared manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md)
records schedule, streams, seed, hashes, detached command, final counters
and an independent sieve in the other integer parameter. That sieve confirms
all 15535 empty progressions. Two focused row-selection/big-population tests
and Ruff pass. Runtime is 1.443 seconds, peak RSS 25100288 bytes. No full
test suite, additional sample or theory/strategy promotion is performed.


## Entry 42: Signed Suffix Encoding And Positive-D Scope

Date: 2026-09-09. Status: external theory integration as `TRA-S53`–
`TRA-S56` and `TRA-S55a`; no computation or direction reconciliation.

[Received return](./snapshots/2026-09-09-signed-return.txt),
[proof/symbol/scope audit](./TRA-signed-audit.md),
[results](./tra-sync-results.md#signed-suffix-interface-context).
The user's concern about negative excursions is resolved by restricting
their role: the signed trajectory is an auxiliary encoding of a suffix
carry, with explicit incoming-word and positive-history consequences.
No negative-D row program, independent negative-cycle classification or
negative convergence assumption is adopted.

**Proved interface (`TRA-S53`).** For carry `Carry = SufCarry_m`, the
isolated suffix has numerator $3^m(\operatorname{Carry}+1)-2^m$.
It has the actual length-$m$ signed parity prefix from
$-(\operatorname{Carry}+1)$, followed by a unique length-$\ell$ defect
word. If the signed prefix has `ShEven_m` even steps and terminal magnitude
`ShMag_m`, that word must have exactly

```math
|H_{\mathrm{def}}|_1=\operatorname{ShEven}_m,\qquad
\rho(H_{\mathrm{def}})
=3^{\operatorname{ShEven}_m}\operatorname{ShMag}_m-1.
```

These conditions are equivalent to isolated suffix admission. Head
congruence, the retained prior and the exact closing entrance remain
separate. Extra slack supplies positions, not arbitrary odd mass or numerator.

**Proved physical connector (`TRA-S54`).** `Room` equals the dyadic
valuation of the isolated numerator. If it is smaller than $m$, it equals
$\nu_2(\operatorname{Carry}+1)$; put
$\operatorname{OddSeed}=(\operatorname{Carry}+1)/2^{\operatorname{Room}}$.
For the existing positive parameter $b$ the actual extended-head state is
$3\cdot2^{m-\operatorname{Room}}b-\operatorname{OddSeed}$. Positive slack
makes $b$ odd, so this positive state shares exactly $m-\operatorname{Room}$
parity bits with the negative seed and then disagrees. If room is at least
$m$, no physical shadow prefix follows: the isolated code's zeros were
formal padding, possibly covering earlier head ones in the real word.

**Proved pruning (`TRA-S55`–`TRA-S55a`).** Capture of the signed seed by
$-1$ within $m$ steps forces carry zero or one at every slack. The unit-defect
numerator has only an all-zero tail or $01$ followed by zeros, proving the
classification. The existing one-slot head barrier eliminates carry one;
carry zero retains the original $k+2$ escape. Thus any smaller escape from
$H_k^-1^m0^\ell$, $k\ge1,m\ge2$, at surplus zero or one, must avoid
signed capture through step $m$. This necessary condition is uniform in
slack but does not force an escape in the noncapture branch.

**Proved constructive exception (`TRA-S56`).** A head with room three
and carry 55 satisfies the uniform head congruence for $k\ge2$.
Any weight-$m$ tail ending in one with numerator
$7\cdot3^m-2^{m-3}$ yields a one-excursion bypass with numerator change
$441\cdot3^{U_0+m}$. In particular,

```math
H_k^-1^5 0^\ell\prec_{\mathrm{in}}
0^6(101)^{k-2}1001101111\,1000110101\,0^{\ell-8}
\quad(k\ge2,\ \ell\ge8)
```

preserves surpluses zero, one and two and changes the entrance by minus
441. Its negative seed $-56$ encodes the explicit finite itinerary through
$-28,-14,-7,-10,-5$; the relevant defect word has weight four and numerator
$404=5\cdot3^4-1$. The negative period itself is not the conclusion.
The construction lies in the unrestricted full cone; canonical admission
and a positive-D critical-window realization have not been supplied.
It is compatible with fixed-slack stabilization because it precedes that
slack's eventual stabilized regime.

**Reconciliation and corrections:** use `IsoSuffix`, `ShMag`, `ShWord`,
`ShEven`, `OddSeed`, `TailLen` and existing terminal-explicit state operators.
Avoid received $D$-based word names, $a_j$ for shadow magnitude, $r$ for
room and $V$ for a connector word. Formal padding is not physical genealogy;
for slack above eight the minimal displayed isolated example has extra
trailing zeros. No substantial algebraic claim required rejection. The
negative-to-positive transfer hypotheses are explicit beside the results.

**Received forward proposal, limited to positive-D relevance:** couple
exact defect-tail existence to the ordered head congruence, canonical
ceilings and actual critical component. For carry 55 the three residue
classes of $m$ give explicit numerator families from its signed period;
none guarantees tails for further lengths. Preserve these branches:

- **SI-C, capture:** a verified hit of minus one by step $m$ reduces to the
  two old modes; preserve the finite itinerary and head-barrier application.
  Terminal conclusion: this carry supplies no smaller escape. No assertion
  about uncaptured carries is implied.
- **SI-T, tail/head admission:** an exact tail and head produce an explicit
  small escape. Preserve the complete word, numerator change, order and
  prior tests. SI-P then asks whether every relevant positive-D survivor
  admits such an escape, or which canonical/critical condition blocks it.
- **SI-E, empty interface:** failure of the exact tail equation or ordered
  head congruence prunes that interface only. Preserve its exact obstruction
  for a uniform interface-exclusion theorem, not a negative-dynamics census.
- **SI-P, physical transfer:** an admitted escape with a surviving base
  inherits upper windows; its different entrance still needs the target
  connector. A blocked escape retains the failed physical condition and
  the full remaining cone question. A no-bypass survivor requires an exact
  positive integer/critical/prior witness and complete cone certificate;
  a negative itinerary or an unrestricted same-residue pair is insufficient.

The return neither explains the last two compute outcomes nor excludes
unexamined rows. No new census, numerical bound, empirical promotion,
canonical strategy, state packet or navigation update is made. Broad
negative-excursion work without one of these explicit positive-domain
payloads remains outside the present task.

## Entry 43: Carry-55 Tail And Canonical Ceiling Audit

Date: 2026-09-09. Status: completed bounded probe outcome; supporting evidence.
User authorized this round after Entry 42. Preregistered
[TRA-c55-01](preregistrations/TRA-c55-01.md); exact statement in the
[finite compute return](compute-returns/TRA-finite-01.md#carry-55-tail-and-canonical-admission-audit);
[operational manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md#carry-55-bounded-audit--2026-09-09).

Of 125 exact tail targets $4\le m\le128$, precisely $m=5,14,15$ have
solutions, with $(\operatorname{TailLen}_m,\ell_{\min})=(10,8),(23,12),(24,12)$.
All other tested targets fail at every length, not merely below a slack
cutoff: their numerator bounds the last occupied bit position. Forced-bit
recursion and the dyadic numerator decoder agree, as does the equivalent
signed-defect encoding in all 125 cases. Negative itineraries serve only
as this algebraic cross-check.

For $m=5$, all 31 ranks $2\le k\le32$ replay strict incoming order,
one excursion and numerator difference $441\cdot3^{2k+8}$. The full
canonical requirement on $3/2\le n/u\le2$ is preserved as 95 exact affine
intervals and compact formulas in the compute return. With
$\operatorname{Need}_H(x)=\max(0,\max_i(p_i(H)-xi))$,
canonical admission after an already legal compatible prefix is exactly
$N-(n/u)U\ge\operatorname{Need}_H(n/u)$.
The minimum-slack bypass ends in one and therefore fails the canonical
endpoint condition for $n>u$; additional zeros are necessary. Exact extra
headroom is the difference of the preserved upper/lower envelopes.

Terminal dispositions: C55-T/C55-E preserve three constructive tail
certificates and 122 all-length failures; C55-P/C55-B preserve the exact
additional ceiling constraints and minimum-slack endpoint obstruction.
No decoder disagreement, truncation, joint physical census, row exclusion
or result promotion. Both focused tests and Ruff pass. No direction,
state-packet, navigation or manuscript update.

## Entry 44: Arithmetic Isolation And Finite Periodic Carry Limits

Date: 2026-09-09. Status: external second-follow-up theory integration;
`TRA-S57`–`TRA-S62`, including `TRA-S57a`, `TRA-S60a` and `TRA-S61a`,
proved with explicit domain/model hypotheses. Comparative direction
reconciliation awaits the preceding response promised by the user.

[Received text](snapshots/2026-09-09-periodic-return.txt),
[claim and scope audit](TRA-periodic-audit.md),
[results](tra-sync-results.md#arithmetic-defect-context).
The source is preserved verbatim, including its unresolved pasted-file
references. No outside theorem is imported: the rational parity argument
is derived directly. Negative and rational dynamics remain auxiliary
encodings of the suffix numerator, with physical transfer kept separate.

**Proved arithmetic content.** For a positive integer magnitude and defect
weight $b$, an ending-in-one word with numerator
$\operatorname{Mag}3^b-1$ is exactly the actual first-arrival word from
$-\operatorname{Mag}+3^{-b}$ to zero (`TRA-S57`). Rationals with odd
denominator in $(-1/3,0)\cup(0,\infty)$ never reach zero (`TRA-S57a`).
A successful tail of length $\operatorname{DefLen}\ge2$ consequently gives

```math
\operatorname{DefWeights}(\operatorname{Mag})\cap
\left(b+2^{\max\{1,\operatorname{DefLen}-2\}}\mathbb Z\right)=\{b\}.
```

The shared dyadic prefix sends another congruent exponent $b'$ to
$(3^{b-b'}-1)/2^{\operatorname{DefLen}}$; its sign and interval exclude
zero arrival (`TRA-S58`). This handles both larger and smaller exponents.
Every arithmetic progression therefore has an infinite failure
subprogression (`TRA-S60`), and successive refinement simultaneously
avoids finitely many positive-slope affine defect rays (`TRA-S60a`).
No effective discovery bound or density estimate is asserted.

**Proved carry consequence.** The existing eight-bit defect word
$00110101$ gives $4+64j\notin\operatorname{DefWeights}(5)$ for $j\ge1$.
Thus carry 55 cannot fire at any slack when $m=5+192j$ (`TRA-S59`). This
is a symbolic infinite-family consequence, not an extension of the old
$m\le128$ probe. The received assertion of a success at $m=146$ has no
supplied witness yet and is not promoted or used as a premise. A verified
case there would be compatible with this failure progression.

**Conditional method limit.** For any fixed finite set of carries at
least two whose actual signed orbits have certified eventual periods,
every progression of suffix lengths contains an infinite subprogression
where all those carries lack isolated suffix codes at every slack
(`TRA-S61`). Signed capture removes the minus-one branch; every remaining
period has an even step and hence yields a positive-slope affine defect
ray after period alignment. Arbitrary adaptive choice within the set
cannot repair simultaneous nonexistence. The finite-state consequence
(`TRA-S61a`) requires deterministic finite state, time-homogeneous rules
and eventually periodic inputs; bounded external data alone are insufficient.

At surplus zero or one, carry zero has only the inherited $k+2$ strict
escape and carry one has no ordered head. Therefore, above
$H_k^-1^m0^\ell$, the simultaneous progression defeats any fixed excursion
budget below $k+2$ using the specified carry set plus zero and one
(`TRA-S62`). This concerns complete unrestricted residue cones and any
prior intersection; it neither produces an actual surviving lower word
nor excludes small escapes with new carries.

**Received forward proposal; not yet adopted as a direction.** A
finite-repertoire escape arm must handle its common arithmetic failure
family by actual-domain exclusion, a carry outside that repertoire or a
different target-specific rejection. Adding finitely many certified
periodic carries changes the failure progression but cannot remove this
obligation. Preserve the following branch dispositions for reconciliation:

- **PA-W, physical intersection:** fix the carry set, its period
  certificates and a common failure progression. The discriminator is
  existence of a baseline on that progression with a compatible positive
  integer critical component, retained canonical prior and all required
  hidden/component windows. A uniform incompatibility proof is terminal
  exclusion of that family's physical intersection; preserve its exact
  hypotheses and inequality or arithmetic obstruction. A surviving case
  preserves the row, component, prior, baseline, state trajectory and
  progression certificate and passes to PA-E. A finite or non-firing sample
  preserves only its exact domain and residual integer progressions;
  successor PA-U is the uniform emptiness/nonemptiness question for that
  same explicitly described domain, not a claim of general exclusion.
- **PA-E, complete-cone escape or rejection:** for a surviving physical
  baseline, a claimed small escape must have a carry outside the fixed
  repertoire and pass head congruence, order, excursion budget and full
  prior/window tests. Preserve the complete new word and interface if it
  does; successor PA-G is whether such new carries can be supplied over
  the whole retained family. A claimed absence of small escapes requires
  a complete-cone certificate, not failure of the old finite list. Preserve
  that certificate as a terminal budget obstruction for the stated carrier.
  A target-specific rejection must preserve its exact cycle-facing
  predicate and certificate; it terminates only the domain it excludes.
- **PA-G, uniform carry supply:** the discriminator is a theorem producing
  physically admitted budget-respecting escapes on every remaining
  baseline, or an explicit counterfamily with a proved failed interface.
  Preserve either the theorem with all physical hypotheses, or the
  counterfamily and its precise head/prior/window obstruction for PA-U's
  uniform physical-domain question. An isolated additional success is
  only a witness, not uniform supply; a finite enlarged periodic repertoire
  still has the `TRA-S61` obstruction.

The expected adverse branch is a simultaneous all-slack failure progression
whose physical realization is undecided. Its exact open intersection is
retained canonical carriers, actual critical/window histories and that
progression. Window survival still does not impose the hidden closing
entrance. No negative convergence assumption, determinant factorization,
prime-row exclusion, computation, empirical promotion or canonical
direction/state-packet/navigation/manuscript change is made in this pass.

## Entry 45: Valuation Ladder, Late Tail And Return Reconciliation

Date: 2026-09-09. Status: selective integration of the preceding external
return, received after Entry 44; `TRA-S63`–`TRA-S64` proved. Comparison
of the two returns is complete; no new research direction is adopted.

[Source snapshot](snapshots/2026-09-09-ladder-return.txt),
[verification and reconciliation audit](TRA-ladder-audit.md),
[results](tra-sync-results.md#tra-s63-exact-valuation-ladder-and-minimal-defect-slack).
The user requested only surviving useful content and canonical symbol
reconciliation; numbering continues in current receipt order.

**Proved additional criterion (`TRA-S63`).** Starting from
$\operatorname{DefRem}_0=\operatorname{Mag}3^b-1$, the next one-position
is forced to be $\nu_2(\operatorname{DefRem}_i)$ and its contribution is
$2^{\operatorname{OnePos}_i}3^{b-1-i}$. Exactly $b$ steps with positive
pre-step residuals and zero final residual are necessary and sufficient
for a defect word. The positions strictly increase; every longer word
only appends zeros. `TRA-S53` therefore gives exact isolated admission
at slack $\ell$ iff the ladder succeeds and
$\ell\ge\operatorname{DefLen}(\operatorname{Mag},b)$, for positive
signed even count $b$. At zero even count the separate condition is
magnitude one. Head/prior/window and closing tests remain outside this gate.

**Verified late symbolic family (`TRA-S64`).** The supplied 80-bit word,
its 51 one-positions, direct numerator and independently replayed residual
ladder agree exactly:

```math
\rho(H_{\mathrm{def}})=5\cdot3^{51}-1
=10768469815377788831553734,\qquad
H_{\mathrm{tail},146}=(101)^{47}10H_{\mathrm{def}},
\quad\operatorname{TailLen}_{146}=223,\quad\ell_{\min}=80.
```

The specified 146-step shadow replay agrees with $000(101)^{47}10$,
has 51 even steps and ends at minus five; the reconstructed tail has
weight 146 and numerator $7\cdot3^{146}-2^{143}$. `TRA-S56` supplies
a strict one-excursion bypass for every $k\ge2$, $\ell\ge80$, at
surpluses zero, one and two, with entrance shift minus 441. These were
fixed-witness arithmetic checks, not a suffix-length search. The prior
$m\le128$ compute outcome is unchanged; no empirical promotion is made.

**Selective reconciliation.** The shadow pullback, carry-55 three rays
and tail uniqueness already occur in `TRA-S53`, `TRA-S56`, `TRA-S57`
and `TRA-S61`; they receive no duplicate named results. The alternate
state recurrence is valid but unnecessary beside the explicit residual
criterion. Received $a,z,N_i,p_i,L(a,z)$ become family-local `Mag`,
$b$, `DefRem_i`, `OnePos_i`, `DefLen(Mag,b)`; existing shadow operators
are retained. No new global symbol is reserved.

The $m=146$ case resolves Entry 44's missing-witness status. It refutes
absence of all successes after 128, but not eventual absence after some
unspecified larger threshold. It is compatible with failure at every
$m=5+192j$, $j\ge1$, and with the finite periodic-repertoire theorem.
Neither finiteness nor infinitude of the complete success set is settled.
Fixed-slack stabilization also remains valid: this particular successful
length precedes stabilization at its slack.

**Reconciled surviving proposal.** The earlier return's conditional
successful-tail transfer question is retained, but it is not a complete
strategy. Keep the two distinct arithmetic branches:

- **Successful tail:** preserve the minimal tail and exact slack threshold.
  A compatible ordered head, canonical prior and actual window-valid
  baseline permit the specific bypass only after its full admission tests.
  If those tests pass, PA-G from Entry 44 asks for uniform admitted supply
  on that surviving family. If they fail, preserve the failed head/ceiling
  predicate and the baseline separately. Failure of this replacement does
  not reject the baseline: PA-E retains the complete remaining cone,
  alternative-carry and independent target-rejection questions. A proof
  of baseline incompatibility instead terminates precisely that physical
  subfamily by PA-W.
- **Common failure progression:** preserve the finite carry set, actual
  period certificates and simultaneous all-slack failure progression.
  PA-W still asks whether it intersects the exact canonical critical/window
  domain. Uniform empty intersection is a terminal family exclusion. A
  surviving baseline goes to PA-E with those carries excluded, requiring
  a new carry, another sound rejection or a complete budget-obstruction
  certificate. Non-firing finite checks leave the exact residual domain
  for PA-U; they are not a physical exclusion or an escape theorem.

Thus additional fixed-carry successes are useful witnesses but cannot
alone cover the growing-odd direction. The actual physical intersection
remains the active TW-level question; the earlier two-way proposal is
incomplete when a baseline survives but a selected bypass fails. No
direction epoch, state packet, navigation, manuscript or compute program
is changed, and no larger census is authorized or run.

## Entry 46: Known-Tail Canonical Transfer Audit

Date: 2026-09-09. Status: completed user-authorized probe outcome;
supporting evidence, exact on the declared template-ceiling domain.
[Preregistration](preregistrations/TRA-c55-ceil-01.md),
[compact return](compute-returns/TRA-finite-01.md#carry-55-canonical-transfer-across-known-tails),
[operational manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md#carry-55-canonical-transfer-audit--2026-09-09).

The 124 pairs at $m=5,14,15,146$, $2\le k\le32$ were completed over
$3/2\le x\le2$, with every integer slack above the corresponding tail
minimum represented by exact ceiling thresholds. There are 552 affine
pieces and 11208 threshold cells, with open cells and singleton endpoints
separate. All 95 old $m=5$ control pieces agree. Independent direct maxima
and threshold checks agree; each pair has strict incoming order, one
excursion and numerator difference $441\cdot3^{2k+3+m}$.

All 8786 cells intersecting $\lambda_3<x<2$ have a positive difference
between bypass and baseline minimum canonical slack. For $m=5,14,15,146$
the attained gap sets are respectively $\{1,\ldots,6\}$,
$\{2,\ldots,7\}$, $\{3,\ldots,7\}$ and $\{5,6,7\}$.
For the three newly audited tails, the replacement-head envelope alone
is active on this positive-D slope interval: $9-x$ at $k=2$ and
$\max\{8-x,3k+3-(2k-3)x\}$ at $3\le k\le32$.
Every saved affine piece agrees with those compact formulas in that
domain. The late case $m=146,k=2$ has baseline threshold 98 and bypass
threshold 105 throughout $127/76<x<122/73$.

The CE-G disposition preserves exact conditional baseline-only slack
ranges and binding head constraints. This is not a physical counterexample:
compatible complete rows/prefixes and actual positive-integer critical
histories were not tested. Rank coverage stops at 32, and only the four
specified tails are included. The other proposed compute phase was not run.

The detached session completed in 7.825 seconds, with 25264128-byte peak
RSS and 574662 streamed data bytes. Three focused tests, Ruff and wrapper
syntax pass; source/input pins are unchanged. No full test suite, theory
or empirical promotion, direction change or new handoff was performed.

## Entry 47: Targeted Carry-55 Physical Feasibility Panel

Date: 2026-09-09. Status: completed user-authorized phase-2 probe outcome;
supporting evidence, complete on the selected finite domain.
[Preregistration](preregistrations/TRA-c55-phys-01.md),
[compact return](compute-returns/TRA-finite-01.md#carry-55-physical-feasibility-on-a-targeted-row-panel),
[operational manifest](../../../../working_data/tractable-row-atlas/TRA-c01-01-summary.md#carry-55-physical-feasibility-panel--2026-09-09).

The panel includes all 4067 rows selected by taking the two largest
eligible coprime weights at every length $5\le n\le2048$,
$2\le k\le32$, $m=5,14,15,146,197$ and surplus zero or one.
Known-tail slacks are selected around the exact phase-1 baseline/bypass
thresholds; the failure length 197 uses its preregistered fixed and
baseline-threshold slacks. Row selection is deterministic and biased
toward the determinant boundary, not exhaustive over weights.

Of 1260770 base contexts, 1201875 fail the minimum-slack type gate.
The remaining 412207 selected-slack tests have 95292 additional type
failures and 316915 typed integer-progressions, of which 316912 are
empty. Typed counts for $m=5,14,15,146,197$ are respectively
$12437,16276,17200,67812,203190$.

The only three histories share
$(n,u,k,m,\operatorname{Surp},b,j)=(65,41,4,5,1,495977,8601)$ and use
$\ell=8,9,10$. Their forced components each have weight 19 instead of
25; all first fail component weight. There are no component survivors,
no downstream canonical-bypass tests and no closing matches. In particular,
the longer successful-tail and failure-length branches are non-firing
before history replay, not measured component failure rates.

Exact first/step/upper-bound certificates are saved for every typed
context, and the independent progression in the other integer parameter
agrees throughout. The closest empty cases by the preregistered bound-to-
first ratio are retained for every suffix length; the compact return
includes the late successful length and the proved failure length.
The terminal dispositions are PH-E for empty progressions and PH-R for
the three rejected histories. No proper-carrier, actual canonical
transfer or uniform physical-exclusion claim is promoted.

The detached session finished in 11.836 seconds, with 25919488-byte peak
RSS and 74702130 streamed data bytes. All scheduled rows and integer
populations completed without sampling or truncation. Independent post-run
replay of all recorded transitions and weight failures agrees. Four focused
tests, Ruff, wrapper syntax and whitespace checks pass; all source/input
pins are unchanged. No larger panel, full test suite, empirical/theory
promotion, direction update or new handoff was performed.

A definition added to the earlier carry-55 prompt had the canonical-prefix
sign reversed. It is corrected to $n|w_{[0,t)}|_1-ut\ge0$, matching the
existing repository helper and both probes. Their envelope formulas and
run arithmetic were already consistent with this sign and are unchanged.


## Entry 48: Ledger Handoff After Workspace Reorganization

Date: 2026-09-09. Administrative handoff; no theorem, compute outcome or
research direction changed. Entries 1--47 remain unchanged.

The active ledger continues in [work 02](tractable-row-atlas-work-02.md).
It imports the existing local direction, results and final physical-feasibility
boundary. Routine detailed returns now live under
`working_data/tractable-row-atlas/compute-returns/`; their original paths
remain resolvable through the repository IA relocation record.
