# TOPAZ2/01 bounded arithmetic and repair-language checks

Date: 2026-10-30 America/Los_Angeles.
Owner: TOPAZ2; immutable token TOPAZ2-71a61112-5eb8-4e9d-9947-180396c5160a.
Authorization: actual maintainer invocation of SR02 and the standing bounded-code
permission in SR02 AGENTS. This is one fixed-row repair study, not a row census.

Source baseline: SRNP blob 94c51247dee8be2cc1463d585cac57c8612497fb;
SRAT blob dda26f5427b55aac9c179a15e02db4944cf015a2; frozen SR02 direct
18f2cd34fb4679848818d3a46a9ff702be69953f. Python 3.12.14, standard library only.
No installations, network computation, external model, Lean/Lake, or extension
of the specified row/root/word domains is authorized by this record.

## Preregistration — before execution

Run the companion verify_repairs.py once, with these three phases.

1. **Endpoint-extent scalars.** For M in {960407,68052}, evaluate exactly the
   necessary inequalities
   16^1369 <= 11*27^r*(M+r)+19*16^r, 0<=r<=1369,
   and 4^s*M >= 3^2490+2*3^s-2^s, 0<=s<=2490.
   Report their first possible r,s and the failed immediate predecessor.
   The predicates come from the separately count-preserving class
   H(1110)^(1369-r)(10)^(2490-s)J with |H|=4r,wt(H)=3r,
   |J|=2s,wt(J)=s. Passing these bounds is not attainment.

2. **Distributed-run bounds.** In the larger blockwise count-preserving class,
   the first 1369 length-four blocks each contain three ones and the final
   2490 length-two blocks each contain one one. For each
   M in {960407,68052,4092}, evaluate the exact longest-run envelopes:
   16^(k+a)+19*16^k <= 27^k*(11*M+38) for an unchanged 1110 run of a blocks
   beginning after k four-bit blocks; and
   3^(k+b) <= 4^k*(M-1) for an unchanged 10 run of b blocks preceding
   k two-bit blocks at the return end. Greedily maximize reachable unchanged
   runs between modified blocks, until reaching the fixed 1369/2490 boundaries.
   Record the complete greedy envelope schedule and minimum required number of
   modified blocks. This checks necessary bounds only, not a native survivor.

3. **Complete two-choice head grammar.** For every word in {1110,1101}^k,
   1<=k<=10, compute the exact affine inverse cylinder. Intersect it with
   integer roots 605<=m<=4092, m=3 mod4, 3 not dividing m.
   At most 2046 grammar nodes and 40 bits per word. Preserve every admitted
   root/cylinder in CSV, depth counts, and the first empty depth, if any.
   This is the complete prefix language of the declared rational repair family
   with four-bit blocks 1110/1101 and two-bit blocks 10/01, the last two
   two-bit blocks fixed as 10. Its analytic root cap is <4093.
   No extension past depth 10, no general integer trajectory scan.

Favored outcome: exact endpoint/distributed cost and an empty grammar depth
give scoped repair restrictions. Adverse outcome: surviving native cylinders
are preserved as explicit controls and the missing attachment is exact later
return in this fixed grammar. Null/invalid outcome: a failed derivation or
certificate check blocks only its dependent claim; preserve all evidence and
return to the exact inequality/cylinder predicate. Neither failure nor success
authorizes a wider height, horizon, grammar or row.

Resource ceiling: 30 seconds wall time, 512 MiB memory, <2 MiB compact output;
one process, no randomized input. Progress is flushed after each fixed phase
and each grammar depth; CSV rows are flushed at each depth. JSONL events and
CSV are created before phase work so an interrupted run retains partial data.
Use the platform exec session as the connected-environment equivalent of the
detached/checkpointed run. No long-running job is planned.

Command from this directory:
python -u verify_repairs.py
Outputs: repair-events.jsonl, repair-receipt.json, head-cylinders.csv.
Status before execution: preregistered, not run.

## Outcome

Pending execution. Append the result; do not replace this preregistration.

### Phase result — producer completed

The producer completed all three fixed phases, exit 0, in approximately 0.10 s.
Endpoint thresholds are (r,s)=(1147,1964) at M=960407 and (1148,1966)
at M=68052. Distributed envelope costs are respectively (21,16), (22,17),
and (23,18) at M=4092. The two-choice head language is empty at depth6;
its last surviving depth5 root is2215. The JSON receipt, JSONL progress and
CSV retain the fixed complete domain. This is author computation, not an
independent proof review or canonical adoption.

### Independent verification preregistration

A noncoauthor internal reviewer may independently verify the SAME scalar
claims and the SAME finite grammar, without expanding row, cap, or depth.
Use a separate checker with:
- exact adjacent-threshold comparisons and analytic monotonicity;
- independent evaluation of the supplied distributed schedules or equivalent
  monotone-reach induction, at the three already listed caps;
- the eight 3-block words in {1110,1101}^3, using direct block composition,
  and native forward replay of all resulting roots in[605,4092] until at
  most six four-bit blocks. All eight cylinders use modulus4096>4092,
  so this small table is a complete coverage certificate for the original
  depth6 claim. Preserve the three excluded residues and all five admitted
  controls and their first failing blocks.
Ceiling30 s,512 MiB,<1 MiB output,Python standard library,no installations.
Save independent_checker.py, independent-receipt.json and review.md in this
same owned directory. This supplements the evidence route, not the domain.


