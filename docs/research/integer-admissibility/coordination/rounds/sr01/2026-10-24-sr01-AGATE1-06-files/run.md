# AGATE1/06 bounded supporting run record

Author: AGATE1. Date:2026-10-24 America/Los_Angeles.
Authority: explicit maintainer resume under SR01 board20:39:50; successor direction0508c5412d0bda4bd517adfcbdc425a4b1afc900.
Status: **Phase A preregistered before execution**. Prior evidence immutable.

## Phase A — Do already recorded coalescences reject deeper-repair escapes?

The exact input is `producer-run-repaired/roots.jsonl` from the mounted
`SR01_AGATE1_05_exact_evidence.zip`, SHA-256
`c435c81de8b111142e5198ccea0b429e85c777c558a37391e758699a543b4864`.
It contains298 roots in the reviewed P20 family: H1-admissible first20 source
bits, integer interval[479990,959978], residues7/11 modulo12. Original reasons
are218 missed deadlines and80 depth-at-least-two escapes. No new root is selected.

Construct a finite deterministic graph using ONLY the recorded source histories.
Reconstruct and check each recorded20-bit native head from its explicit root,
and verify the saved `states_after_seed`/`bits_after_seed` edges. This repeats at
most6932 already certified native transitions. A source vertex has at most one
successor; a conflicting record is INVALID. Record every edge's original root,
source position and input-file line. Do not compute T at a graph leaf.

For each of the298 exact roots, follow existing graph edges only, at most one
visit per vertex before stopping on a repeat. Stop at the first genuine target
rejection: state below its ORIGINAL root; state repeated at distance less than
10456; or a coefficient-contracting proper prefix outside the ten exact pairs
(485+1054i,306+665i),0<=i<=9. Record the prefix length and odd count. A depth-two
H1 escape is not itself rejecting. If a path reaches an unsupplied outgoing edge,
record OPEN_FRONTIER, not nonreturn or a guessed continuation. If a path reaches
10456, check exact odd count/return and retain a potential target for independent
review; the graph budget below may prevent reaching this branch.

Compare rejection/continuation to each old individual record, especially the80
previously open deeper repairs. Deduplicate edges and quantify actual compression.
No original whole-root branch is declared excluded unless its independent full
coverage is proved; P20 is only the explicit bounded prefix class.

## Resource and output limits

Standard-library Python, one process;30-second wall alarm,256MiB peak resident
memory, at most298 input rows,6932 verified source transitions,7230 vertices,
6932 distinct edges and2,200,000 graph-edge traversals total. Every native-map
calculation must verify an existing head bit or recorded edge. **Zero unknown
native edges**, no extra starts, no rational profiles, no wider repair language,
no standalone extension of an old trace. No installation, external jobs or Lean.

Command: `python -u saved_graph.py --input INPUT --out NEW_EMPTY_DIRECTORY`.
Outputs: summary.json, graph.json, root-results.jsonl, run.log; target<3MiB.
Exclusive file creation; emit/flush each root result; preserve partials/errors.

A separate author checker may reconstruct each graph-derived witness from the
input records and verify its source-edge provenance, original-root predicates,
complete298-root accounting and reported compression. It must use the SAME graph
and no unknown edge. Replaying a certified edge is author validation, not
noncoauthor review. Additional verification is limited to the same source6932
native edges and2,200,000 existing-edge traversals,30 seconds/256MiB.

## Declared outcomes and limits

GAIN: at least one old depth-two escape receives a genuine N2 rejection by
coalescence. Save exact root-to-edge-to-rejection chains and distinguish complete
P20 exclusion from a partial gain. No automatic expansion follows.

NULL: no previously open escape is rejected. Preserve all open frontiers and
state that deterministic joining supplied no additional rejection in this
unchanged evidence graph. A graph leaf has a mathematically unique successor,
but that unobserved successor is not certified by this experiment.

PARTIAL/INVALID: a hash, recurrence, bit-count, duplicate-successor, boundary or
resource check fails. Preserve partials; do not call incomplete roots complete
coverage. Any rerun needs a recorded specific repair and unchanged domain.

The lead's parallel root-anchored repair/hull comparison is analytic only.
New code experiments require a later explicit preregistration; this record
licenses no automatic wider/deeper H1 sweep or full minimum census.
