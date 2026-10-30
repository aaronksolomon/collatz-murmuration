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


## Second discriminator — static run-parity intersection (preregistered)

After the fixed-region class was excluded by E64 composition, the next class
allows arbitrary ordering of A=1110 and B=10. Its analytic native lattice is
m=1351 mod1440 at the minimum. A broader conditional grammar permits every
maximal odd run to have odd length, with exactly one even input separating
runs. Modulo5, every such run-block acts as x -> 2x-1. On this row z=3859
forces block entrances1mod5; native cyclic block entrances are also odd and
1mod3, hence1mod30. At the minimum their native odd-run length is
nu_2(m+1), required odd by the grammar.

Exact static domain: the SAME70 integers in the already accepted E64 receipt
blob9472ec3c754365fe9c0eee1031b03d1dbf0d1868. No new integer trajectory,
root interval, horizon, row, or orbit certificate.
Predicates: m=1351mod1440; and m=1mod30 AND nu_2(m+1) odd.
Preserve all1mod30 members with their exact valuations, both intersections,
source hash, and the six-member prefix through5456 used in Entry4.
Also verify the eight fixed terminal B-run endpoint bounds from the analytic
A/B lemma and the r=4 initial-run arithmetic at the existing globalcap.

Command: python -u verify_run_parity.py.
Limits:30s,128MiB,<20KiB output; standard library; single pass over70 entries,
eight endpoint scalars, no automatic expansion. Sourcecopy e64-input.json is
exactly the retrieved accepted receipt. Outputs run-parity-receipt.json and
flushed stdout. If either intersection is nonempty, preserve it as a counter
to emptiness; do not infer cycle attainment or extend the list. If empty,
the conclusion requires the analytic same-cycle grammar/lattice transfer,
which receives independent noncoauthor review. This is a new scoped
composition of prior data, not a new E64 coverage proof.

An independent noncoauthor checker may evaluate these same finite predicates
on the pinned source, using divisibility rather than floating logarithms.
No broader computation is authorized.

## Final outcomes and provenance qualification

The first producer and its separately implemented checker both completed
with exit 0 inside the preregistered limits. The independent review accepts
the exact adjacent endpoint thresholds, monotone distributed schedules,
and complete three-block cylinder coverage followed through the first
failing block of each admitted root. Its receipt and review are preserved
as independent-receipt.json and review.md. No wider grammar or root interval
was searched.

The second producer completed with exit 0 and receipt status
`complete_static_composition`. Its single pass over the same 70 accepted
E64 roots found both preregistered intersections empty and preserved all
six roots congruent to 1 modulo 30, their exact valuations, the eight
terminal endpoint scalars, and the initial-four-A arithmetic. The number
of new trajectory updates was zero.

The second independent checker also completed with exit 0, approximately
0.00074 s, and status `PASS_INDEPENDENT_STATIC_PREDICATES`. It used repeated
division and odd-part reconstruction for the valuations and a separate
finite residue check for the endpoint scalars. Evidence is preserved in
independent_run_parity.py, independent-run-parity.json and run-parity-review.md.
The analytic transfer from the same cyclic grammar to the static predicates,
and the subsequent two-bit rational escape, received a separate noncoauthor
review in ab-lattice-review.md. These reviews reuse accepted E64 coverage;
they do not reconstruct or enlarge that orbit certificate.

**Correction to the preregistered source-copy wording:** e64-input.json is
JSON-identical, but not byte-identical, to the retrieved immutable receipt.
The local copy has one additional final newline. The immutable source blob
`9472ec3c754365fe9c0eee1031b03d1dbf0d1868` contains 1921 bytes with SHA-256
`7806679411c5342266346260079a8f4f8d40169911f3107cf512773e865ffacd`;
the executed local input contains 1922 bytes with SHA-256
`ad6a071f90536fbf7fc69f91bf1e522190ab5dafc49ab374f995e33772341c01`.
The independent checker verifies this precise one-byte difference and both
original hashes after removing only that added newline. Scientific input
values are unchanged; executed inputs and receipts remain unmodified.

Final execution disposition: both bounded discriminators completed, all
dependent arithmetic checks passed, and no background job remains. The
full SR02 target is unresolved. Research continuation requires the next
owned successor and a fresh record for any new computational discriminator.



