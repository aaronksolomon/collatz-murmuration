# FLINT3/01 fixed native-path verification

## Preregistration — 2026-12-03 22:15 -0800 (America/Los_Angeles)

**Class and question.** Fixed-list verification, not candidate generation,
optimization, a basin run or a census. Check the individual paths cited by
VSLC1/02 and two explicit native instances of the cut-class audit in FLINT3/01
§3. These decide whether the examples support the stated distinctions;
they cannot establish maxima or an unbounded retained family.

**Authorization.** Assigned active connected LR03 review and its standing
bounded-code allowance. The source snapshot is
bd5a361981a246956e0c4739487feeb709d59086. All new code/output belongs to the
FLINT3/01 pair; no canonical code, evaluator or peer artifact is changed.

**Fixed requests (seed, length, expected row).**
216/16/(16,10); 216/17/(17,10); 145/13/(13,8); 191/13/(13,8);
432/24/(24,15); 961/31/(31,15); 19/5/(5,3); 51/5/(5,3).
Every offset is zero. The first six are precisely the supplied example
parameters. The last two have the same word 11001, actual lifts zero and one,
and cut after prefix 11. There are exactly eight requests and 124 supplied
native steps; the evaluator also replays the least representative of the
51 request, for 129 total state transitions.

**Source/evaluator.** Reuse unchanged
../../lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py, SHA256
944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae,
schema lr02-v1. Its imported canonical files are read-only at the same
baseline. No LR02 collector is invoked. The complete LR03 input list for
this verification is requests.jsonl in this directory; no other witness
shard contributes to these summaries.

**Predicates.** Verify counts, native joins, actual starts/lifts, survival,
source distinctness and exact root/share/error/correction fields. Confirm
that the extra halving after 216's 16-step path leaves its entire odd-source
list and correction product unchanged. For word 11001 verify prefix/suffix
congruences, the combined cut modulus 72, and equality of the interval-to-
lattice-width ratios at entrance and cut for kappa=1/4. A singleton intersection
must remain labeled a finite candidate, not exclusion.

**Limits and stopping.** Eight requests only, at most 150 replay transitions,
30 seconds wall time, 1 MiB total output, Python standard library.
Stream/flush one official record and one progress line per request.
Stop on mismatch or a limit; preserve partial records and report the
mismatch. Do not silently expand or repair a domain. No external services,
dependency installation, secondary scoring implementation or formal proof.

**Execution.** From repository root:
python -u docs/research/integer-admissibility/coordination/rounds/lr03/2026-12-03-lr03-FLINT3-01-files/verify.py
The platform command session provides resumable observation if the run
outlasts the initial yield. The code writes witnesses-01.jsonl after every
request and writes summary.json only after all checks pass; run.log records
progress. Record interpreter, source hashes, counts and elapsed time below.

**Outcome routing.** A mismatch restricts the cited example and is disclosed.
Successful replay validates only those paths and their exact comparisons.
The local-only VSLC1 extremal/census assertions remain unverified regardless
of this result; no recommendation will depend on them. The fixed-count
decay explanation, if used, will be proved analytically.


## Outcome — fixed verification completed

Completed in 0.059874854 seconds under Python 3.12.16, exit 0.
Eight requests checked 124 supplied native steps and 129 total evaluator
transitions, including the additional least-representative replay for x=51.
All eight observations have exact native joins, survive above two and have
distinct observed states. Zero mismatches; no extra inputs or domain expansion.

The two 216 windows have identical ten-source lists and exact correction
product 1687552/1594323; their raw bits are 1.096295130754459 and
0.07087861317446248. The singleton control and lifted control have cut
states 44 and 116, giving modulus 72. Both entrance/cut width ratios
are exactly 93/140. All displayed decimals derive from exact rationals.

Code SHA256: 6edb66108f497994e255ece7395dfad0629d65d7ca807c314152edb24fbf997d.
Request SHA256: f2e471a9ba2e4021546c915273ffc385c92f7a1ac8a7a574f55275e65fa51828.
Frozen evaluator SHA256: 944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae.

Preserved outputs: requests.jsonl, verify.py, run.log, witnesses-01.jsonl,
summary.json and this run record. The owned directory contained 35,726 bytes
at completion before this outcome entry. No census maximum or asymptotic
claim is certified by the run.
