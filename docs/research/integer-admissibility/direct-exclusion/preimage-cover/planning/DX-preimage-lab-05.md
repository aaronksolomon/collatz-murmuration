# Legal-preimage laboratory 05

Date: 2026-09-13. Status: completed local round, authorized by the user's request
for H6. Scheduled P0/P1/P2/P3 are complete; no remaining job.
Primary goal: general structural laws, exact overlap control and method limits.
Finite row exclusion and performance are laboratory controls, not the endpoint.
Imports: [DX-R8–R10](../results/DX-factor-results.md) and
[work Entry 13](../work/DX-work-01.md). No program-level reconciliation.

## Universal starting class

Let $\mathscr U_h$ contain the nonempty binary words of length at most $h$
whose every nonempty prefix of length $b$ and weight $q_b$ has
$3^{q_b}>2^b$. This is row-independent and implies the lower-barrier condition
$nq_b>ub$ for every positive-$D$ row. It is a sufficient class of ancestry
segments, not all row-legal segments or cyclic completions.

For $P\in\mathscr U_h$, length $a$, weight $q$, entrance $r$ and endpoint $e$,
```math
x\equiv e\pmod{3^q},\quad x>0
\Longrightarrow y=r+2^a\frac{x-e}{3^q}
=\frac{2^a x-\rho(P)}{3^q},\quad0<y<x,\quad T^a(y)=x.
```
For $x\equiv3\pmod4$ the ancestor also lies in $3+4\mathbb Z$ (including
the one-bit word separately). The ternary classes are nested or disjoint;
preserve an actual ancestry word for each retained class. Density of covered
integers is not automatically density conditional on surviving parity tests.

Failure transfers from the smaller ancestor with its positive prefix allowance.
An ancestor need not be cyclic or nondivisible by three. Do not screen away
its required actual failure certificate on a cycle-only argument.

## Outcome tree

| Node / discriminator (adverse first) | Preserved payload | Successor / terminal conclusion |
|---|---|---|
| P0: ternary union gains diminish or stay incomplete | Exact disjoint classes, depth increments, shortest residual addresses | P1 tests their interaction with actual finite barrier survivors; export the infinite-depth union/complement question. |
| P0: union nearly covers the nonmultiples of three | Exact measure and overlap-free certificate language | P1 counts actual representative closure; no conversion of raw density to survivor density. |
| P0: grammar/state ceiling | Complete earlier-depth covers and partial current frontier | P1 uses only the last complete library; exact unenumerated grammar debt retained. |
| P1: representative counts remain a positive fraction or grow rapidly | Exact primitive roots and representative fibers across sizes/slopes | Terminal limitation of the declared ancestry graph on the tested sets; P2 probes the conditional large-bit population. |
| P1: substantial closure reduction | Exact smaller-root forest and all representatives | P2; ask which symbolic invariant makes that compression uniform. |
| P2: surviving roots avoid most short maps | Exact avoided addresses, conditional frequencies and hard examples | Terminal finite-depth residual class; no claim about arbitrary-length ancestry. |
| P2: many maps exist but representatives remain numerous | Full ancestry chains, overlap and representative certificates | Export whether the residue language has a smaller generative quotient; do not count only tail-work savings. |
| P2: few representatives suffice in the panel | Deduplicated chains and verified failure transfer | Finite family cover only; state the remaining general coverage theorem explicitly. |
| Any: ancestry, overlap, closure-invariance or replay mismatch | Source and target, word, failed equation | Stop dependent phases and repair the precise model; no favorable inference. |

Pre-run near-worst prediction: valid universal transfer and some exact coverage,
but substantial primitive or hard residual classes. Test separately whether
the apparent complexity is grammar size, a ternary union boundary, or coupling
between binary forward survival and ternary ancestry. No universal intractability
claim follows from a finite cover's slow growth.

Theoretical objectives: exact domain/antichain formula; inherited lower-barrier
legality; well-founded representative reduction; a precise all-depth residual
question. Conditional enhancements requiring extra hypotheses remain separate.

## P3 connector: first inverse multiplicative crossing

Every upward ancestry word has a suffix corresponding to the first reverse
crossing $3^q>2^b$; before that crossing $3^{q_j}\le2^j$. Its image class
contains the longer word's class. Count these first-crossing words by depth,
weight them by $3^{-q}$, and use the exact P0 union for the short part.
For $A=(1+\sqrt3)/(2\sqrt2)<31/32$, the weighted tail beyond depth $H$ is
at most $32(31/32)^{H+1}$, by an exponential tilt of all binary words.

| P3 discriminator | Payload | Successor / terminal conclusion |
|---|---|---|
| Corrected all-depth upper bound is below $2/3$ | Exact first-crossing counts, finite antichain and rigorous tail | A positive-Haar-measure unit residual for this universal map language; P1/P2 test actual integer coupling. |
| Upper bound reaches/exceeds $2/3$ | Exact excess and already-subtracted overlaps | Terminal failure of this union bound, not full coverage; export the remaining long/short overlap equation. |
| Primitive-suffix reduction or weighted recurrence fails a control | Shortest contradictory word or count | Suspend the all-depth inference; keep P0's independently exact finite union. |

This is a ternary Haar-measure statement. A countable union's measure bound
does not by itself bound the natural density of its positive-integer trace,
nor its density conditional on forward survival. Those are separate debts.

## Completed disposition

P0/P1/P2 take the incomplete-union/substantial-core branch. P3 establishes
a positive all-depth Haar residual for the universal language. The exact
forest theorem and a backward-primitive entropy lower bound are recorded in
[DX-R11–R14](../results/DX-preimage-results.md); the strict-record
specialization reconnects to existing CCA-R9, not a new minimum-root theorem.
Supporting finite outcomes and the precise residual questions are preserved
in [work Entries 14–16](../work/DX-work-01.md), with the
[operational manifest](../../../../../../working_data/direct_exclusion/notes/DX-preimage-summary.md).

Exported interface P4 is the **positive-integer, forward-survival trace of
the ancestry residual**, with zero-target-only certificate generation kept
separate from generation of the whole survivor set. Entry 16 fixes its
discriminators and payloads. Longer catalogs alone do not discharge this
interface; no new probe is launched by this completion record.
