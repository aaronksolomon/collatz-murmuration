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
