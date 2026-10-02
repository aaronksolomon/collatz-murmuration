# PUMA10-OD-1 — bounded exact decoder replay

Preregistered 2026-10-02 13:46 -0700 (America/Los_Angeles; runtime clock checked).
Owner: continuing PUMA10. Authority: maintainer's CR10 resume and the standing connected-agent portable tier. This is not a central experiment or external job.
Status: **completed once; receipt below**. The original registration was published before execution.
Theory objects: [P10–P12 / OD-R0](../2026-10-02-cr10-PUMA10-08-work.md), source commit `ed4f86fb184dfbc8be5ab01ae124118b6e4b83b8`; [P13](../2026-10-02-cr10-PUMA10-09-work.md), source commit `2a7b4d7ebd931e1d3b2886ab0c6f99af76ce2cb0`.

## Domain, predicates and deterministic inputs

Two fixed three-block gap-exponent partitions, both on n=8,u=5:

1. ((1,2),(1),(1,3)): the FALC F7 exact-product control partition.
2. ((1),(1,2),(1,3)): the P12 residual-integrality countercontrol partition.

For each, use only root seeds (7,11,19,23,31,43,47,59,71,91,107,139,155). Record whether the root supplies its exact first block before decoding; do not count a failed root baseline as a new exclusion. For h>0, enumerate the positive divisors d of N=PQ C2 C3, with e=N/d. Require N<=1000000; any larger input is recorded skipped/unresolved, not split into another run.

Check the P10 endpoint formulas and both integrality congruences. Whenever they pass, independently realize the prescribed odd steps and compare exact products, positivity, oddness and 3-freeness. At depths 1,...,u-1 compare the actual entire cyclic incoming-label test against P11's root condition plus one divisor class. Check P12's residual modulus for every applicable divisor, including the explicit root-7,d=25 fractional-endpoint countercontrol. Replay the root-11,d=65 FALC witness with its known depth-two admission/depth-three failure. Do not assert full CBR/AOP feasibility from these weaker controls; licensed phase ceilings and all R28 gates are not imposed by this finite replay.

Check P13 on every decoded integer candidate at each retained depth. Separately include the single algebraic closure calibration root 1, blocks ((2),(2),(2)). This repeated trivial cycle lies outside the primary coprime strip and violates source injectivity; it is explicitly labeled auxiliary and is not a full-prior witness.

Finally check only the complementary-divisor positivity lemma on odd 3-free integers a,b<=25, their positive divisor pairs de=ab, and m=2*3^k for k=1,2,3. This is an auxiliary integer lemma domain, not a cycle search. Include the fixed sharpness control (a,b,d,e,m)=(7,1,1,7,6), which concerns that factor lemma only.

## Limits and environment

One local CPU process; Python 3.13.5; standard library only; exact integers and fractions. No installation, network during execution, paid calls or external dispatch. All root inputs and scaffolds above are fixed; no randomness or enlarged panel.

At most 25000 aggregate visited records, counting root cases, trial-divisor iterations, decoded divisor candidates and incoming/micro-lemma comparisons. This is below the standing 100000 ceiling. Integer N ceiling is 1000000; maximum odd-step scaffold length 6 physical steps for the auxiliary or 8 for primary, maximum 5 odd phases; incoming k<=4 in primary. Hard process CPU cap 10 seconds, address-space cap 256 MiB, external wall cap 20 seconds. Smaller host limits take precedence.

A visit or numeric-limit failure is an incomplete frontier, not rejection. On an assertion/exception save status, counters and the current case, then fail. Save progress after each fixed-root case and after the auxiliary micro-lemma pass. There is no automatic retry or cap enlargement.

## Command and evidence

Code: [code/odd_divisor_check.py](code/odd_divisor_check.py).
Output: [results/od-r0.json](results/od-r0.json).

```sh
python code/odd_divisor_check.py --output results/od-r0.json
```

The source will be published before executing its identical local copy. Record code/output hashes, terminal counters, actual stop status and the publication/execution sequence below afterward. No complete repository suite or independent mathematical review is implied.

## Outcome routing

Any discrepancy in the decoder, incoming equivalence, cancellation or threshold pauses the affected claim and publishes the smallest fixed witness. Exact replay success supports the algebra only; it does not establish external novelty, uniform full-prior rejection or a cycle. A residual-integrality false positive preserves the missing modulus and supports P12's boundary. After this run pursue an analytic residual question or relevant peer correction, not more roots or a larger census.

<a id="completed"></a>
## Completed receipt — 2026-10-02 13:54 -0700

Publication/execution order: registration commit `26ac104a3eab2a8f3373b619dc7fc92e91c10288`; source commit `709b7bda04e66fdf14f8c211198934952c01de59`; one local execution began **13:49:25 -0700** and returned **13:49:26 -0700**; complete evidence published at `fd5a7dc40af309789ce7795920740808706a761f`. The executed local source was checked against Git blob `f53332556a7bbd9b56f6addb21d6652a2896ddbb` before execution. Remote output blob `87b8ccfbb656d3615196768ef5e4867fa970c32d` was read back and matches the published local compact bytes.

**Outcome:** all registered fixed roots, both primary scaffolds, the one explicitly auxiliary closure calibration and the auxiliary complementary-divisor cases exhausted. No assertion failed, no N-cap case was skipped, no resource limit was reached and no panel was enlarged. Actual process CPU was 0.007378895 seconds. This was author execution, not independent mathematical review.

| Counter | Actual total and scope |
|---|---|
| Aggregate visited records | 8288 of the 25000 registered ceiling |
| Root cases | 27: 26 primary plus one out-of-strip repeated-trivial-cycle calibration |
| Failed actual-first-block baselines | 6; recorded separately, not credited as new rejection |
| Trial-divisor iterations | 6991 |
| Decoded divisor candidates | 281 |
| Integral endpoint pairs | 16: 15 primary and one auxiliary |
| Incoming-label comparisons | 62 candidate/depth comparisons |
| Incoming passes | 10 candidate/depth records, including 8 nonclosed records; not ten distinct witnesses |
| First congruence alone false positives | 4; the P12 required-residual control is among them |
| P13 antecedent met in primary domain | **0**; no claimed empirical primary-domain confirmation of the closing theorem |
| P13 antecedent met in auxiliary calibration | 1; out of the coprime strip and noninjective, not a full-prior witness |
| Complementary-factor comparisons | 927; 121 threshold firings and 126 nontrivial below-threshold aliases |

The existing FALC root-11,d-65 control replays exactly, with endpoints (247,371,371,209), incoming depths one/two and failure at three/four, and first-moment defect -36. Its known CBR/stronger-prior failures remain. The P12 root-7,d-25 control decodes a genuine second block 139 -> 209 -> 157 but third-block endpoints 1727/5 and 973/5, so the missing integrality condition is essential. The small maximum-minus-one counterexample concerns only the complementary-factor lemma, not every OD/R0 hypothesis.

Source SHA-256: `183d6550875cf38523d6d7459f9f28b78b4dbf912138e92aa4e1aa87eaa1a91f` (12155 bytes).
Original generated, pretty-printed output SHA-256: `e12944a35796786c11125508c21750514587bdd2a5c215ee41e2e38741af7407` (21206 bytes).
Published **losslessly whitespace-compacted** JSON SHA-256: `0849c0c4bcfae5b9c2316e21242d1275ed55903c962cd4220cc97e7d8ae34165` (12018 bytes).
The two parsed output objects were checked equal locally; compaction changes no field or numeric value. Replay timing/environment fields are run-specific; compare mathematical records/counters rather than expecting new execution bytes to match an old CPU timestamp.

The bounded question is complete. No more execution is running or authorized by this receipt. P10–P13 remain proof candidates pending a non-coauthor review; the exact replay neither supplies the missing connected carrier nor upgrades any control to a full-prior cycle witness.
