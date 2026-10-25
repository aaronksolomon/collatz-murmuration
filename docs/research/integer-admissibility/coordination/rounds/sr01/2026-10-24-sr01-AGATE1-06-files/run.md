# AGATE1/06 bounded supporting run record

Author: AGATE1. Date:2026-10-24 America/Los_Angeles.
Authority: explicit maintainer resume under SR01 board20:39:50; successor direction0508c5412d0bda4bd517adfcbdc425a4b1afc900.
Status: **Both preregistered phases completed; outcomes below.** Prior evidence immutable.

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

## Phase A outcome and author validation

Both selected programs ran once with exit0; no failed attempt or rerun.
Producer source SHA-256 f299c2bdb7c8a5cf4c9059c1c26ab7d754a31a46725157c038c0c3cd4475517b.
It replayed6932 old source transitions and formed6447 distinct edges on6722
vertices, with275 leaves. There were485 duplicate edge observations. Its298
walks used6957 existing-edge traversals. Four roots acquired additional already
recorded edges; two old deeper escapes623771 and713467 strictly descend at27.
The other78 deeper escapes remain OPEN_FRONTIER. Maximum path remains39;
maximum individual extension is12 known edges. Unknown native edges/new roots:0.
Elapsed0.112s; peak resident102648KiB. Outputs below3MiB.

The alternate source-provenance checker uses direct affine head composition,
checks every graph edge/origin and every complete stopping witness, and passes
all298 roots with6932 source replays and6957 graph traversals. It also composes
the two known27-bit descent words into exact reusable residue/threshold rules;
no new native trajectory is generated by that algebra. Checker SHA-256
15b2adffbf095697349eecbaa14c15e9587aa14f6a5747a08e6af732e91c50bb.
These are author checks, not independent noncoauthor acceptance.

Exact output hashes:
- graph.json:8e54a52c6338c61ab3cd04f3ffa986b663888d7501241482ff3a0932af7872ea
- root-results.jsonl:691d992cc6c8ccd03bdbb5af83b45fc4899123e8ad38a3411dfb24f7650fc355
- summary.json:f40823aeff0dbe009f71acd721f7cc2bce041acc91dbcc5c80ae61e819ea986f

The exact summary is published as graph-summary.json; full graph/paths and the
original hash-matching input are preserved in the local delivery bundle and
reproducible with the two published scripts. No complete-family exclusion is
inferred from the two added rejects.

## Phase B preregistration — compare the two transferred witnesses to the strongest hulls

Selected solely from Phase A's two new rejections: m=623771 and713467. Use only
their already saved graph paths through27, source hash691d992cc6c8ccd03bdbb5af83b45fc4899123e8ad38a3411dfb24f7650fc355.
Generate no native-map transition, no start, no new word or rational profile.

For0<=j<=27 compare the same actual prefix/root/endpoint to:
(a) the justified minimum-root suffix deadlines h_t=n-bit_length(3^(u-t));
(b) the canonical b_t=floor(nt/u) hull, conditional on c=m;
(c) the full-period-first-hit f_t=bit_length(3^t)-1 hull.
Always check counts, observed caps and next-odd deadline before numerator bounds.
Retain lower/upper and feasibility failures separately. At boundary21 record
exact rational root-interval endpoints by numerator formula/fingerprint and
certified floors, plus whether the integer root lies strictly between them.
This will distinguish information gained from reused actual future edges from
a stronger inequality on an unchanged prefix. Do not call a conditional c=m
hull a universal minimum-root bound.

Also check the two27-bit words' proper coefficient prefixes and exact affine
residue/threshold identities. This is at most54 small-prefix comparisons, not
additional trajectories. Retain any disagreement with the prior certificate.

Limits:30s/256MiB standard-library process, three6597-term reference arrays and
at most168 prefix/hull evaluations, two endpoint computations per hull at21,
zero native transitions. Command:`python hull_compare.py --graph-results INPUT
--output NEW_RESULT.json`. Exact integer arithmetic only; decimal displays
optional and nondecisive. Preserve source/output and any failure.

GAIN-INFORMATION: old prefix21 passes applicable hulls while the reused later
prefix fails. Report an actual information extension, NOT an independent new
scalar obstruction. ABSORBED: the prior prefix already rejects under a valid
stronger hull; revise claimed gain accordingly. FIXED-ENTRANCE-HULL CONTROL:
if the f-root interval strictly contains m at21, preserve that explicit bounded
integer observation vector, rational endpoint attainment and certified failure
at27, while crediting the existing BISON/IA convex-projection mechanism.
No result permits another larger/deeper prefix study by default.

## Phase B outcome and complete execution accounting

One run, exit0, PASS_FIXED_SAVED_HULL_COMPARISON; no retry/failure.
Source SHA-2565cfad44474cef1193600c04b868732b7853439f20d1aad2bfbe68e3e4b009b4e.
It formed19791 fixed reference terms and evaluated168 guarded prefix/hull pairs.
Native transitions/new roots:0. Elapsed0.089s; resident guard passed.

All three hulls pass both actual paths through boundary26 and first fail the
next-odd deadline at27. The two full-first-hit rational root intervals at21
strictly contain their fixed integer entrances; their endpoint floors are
[1627,959223] and[1779,959375]. Both first20-bit addresses equal the original
m below2^20. Both known27-bit words have every proper coefficient prefix
expanding and the recorded27th endpoint strictly below the root. Exact values,
all boundaries, formulas/fingerprints and first failures are preserved.

Full output SHA-256:f741a7adecf46f619f64255d10a95339bcbb05866efee143c40281075025144d.
The compact repository file reserializes selected values and identifies this
full-output hash; it is not falsely asserted byte-identical to the full output.

Thus Phase B records an information gain by native-edge transfer, no stronger
scalar rejection on the same prefix, and two fixed-entrance convex-hull controls.
Parent N3's equivalence and delivery's projection boundary/TOPAZ review are
analytic deductions using these existing exact comparisons, not additional runs.

Totals:13864 replays of already certified source transitions across producer
and author checker;13914 existing-graph traversals;19791 cap terms;168 hull
comparisons. **No unknown native edge, newly selected root, full rational profile,
new full word family, broader row, installation, external job or Lean check.**
All selected scopes have terminal outcomes. New source/composition/projection
claims remain candidates pending noncoauthor delta review. The input H1 review
is reused only for its own coverage and old records.
