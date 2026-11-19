# JASPER4/01 bounded exact validation

Date: 2026-11-18, America/Los_Angeles. Owner: JASPER4.
Authority: active SR04 invocation; bounded validation under the shared compute contract.
Initial preregistration status: not run. First fixed validation is now complete; its receipt is below. This is saved-control validation and a prescribed algebraic family check, not a source census or an existence search.

## Question and fixed domain

Check the universal native quotient identity at every cut of the saved 485-step controls and of the explicitly prescribed paired family below. Check the canonical-cut endpoint band, the exceptional two-rank boundary, and the exact arithmetic used for the 62-odd suffix bound. The candidate theorem is proved analytically in the matching work file; these checks challenge its finite interfaces, not replace the proof.

Inputs:

- Every record with `n=485,u=306` in `data/sr-sawtooth-returns/witnesses.json` (source blob `bacfd2520af8260280ea1443d162e58a28c8bcd2`) and `data/sr-return-controls/witnesses.json` (source blob `bc030c62a1d03c0865986566704972545370607e`). Deduplicate identical starts/horizons.
- For each `a` in the fixed list `[2,3,10,62,100]`, the two exact starts `2**(a+3)-4` and `2**(a+3)-3`, with horizon `a+2`, odd count `a`, and endpoint `2*3**a-1`. No other starts or expansion branch.

Predicates: actual shortcut steps, exact observed counts/endpoint, quotient equality `x_t//2**(n-t) == y//3**q_t` at every cut, canonical cut selected by `x_t+1 >= 2**(n-t+1)`, endpoint band `2*3**q <= y+1 <= 6*3**q`, rigid even-crossing case, ordinary endpoint rank, and the paired-family two-rank distinction. Preserve exact first failure if any; stop rather than broaden the domain.

## Execution and limits

Command from repository root:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-JASPER4-01-files/verify.py
```

Environment: installed Python 3, standard library only; no network, installations, paid job or external model use by the script. Ceiling: 20 seconds, 100000 transitions, 1 MiB outputs. The platform retains the process if its call yields; stdout emits after every fixed case, and `checks.jsonl` flushes each case immediately. `summary.json` is the terminal receipt. A failure is saved and re-raised. The exact script and compact receipts will be published with the owned work.

Routing: success supports only these finite checks; analytic proof and independent semantic review remain separate. A failure requires correction of the affected claim, with exact witness preserved. No result here asserts existence below `2**100`, excludes that interval, or improves the global recovery certificate.

## Outcome

First run: **PASS**. Python 3.12.14, standard library. Four deduplicated saved 485/306 controls and ten prescribed paired-family cases passed: 14 cases, 2314 native transitions, 2328 quotient comparisons. Elapsed time in the machine receipt: 0.00411425000129384 seconds. `checks.jsonl` and `summary.json` preserve exact cases, inputs, hashes and counters. No domain expansion or failures.

## Follow-up preregistration — joined witnesses and finite consumers

Status at this addition: not run. The live board now reports that AGATE4/01 and ONYX4/01 independently refute the 0.1 hypothesis. Their displayed integers are additional saved-data controls, not new source sampling:

- AGATE4 W1: x=3846146139368441511935, y=3842216467152293957969, n=485,u=306; source note blob `9dfbee1472904c646717dc2d819354d2dfcf63d2`.
- ONYX4 W1: x=455561934457019941162877714431, y=455096479164449038872094717496, n=485,u=306; source note blob `663c9b1745befaf9d47ccdf95ddd53786953b6aa`.
- Two prescribed exact-row boundary controls: x=2**177*(2**309−4) and x=2**177*(2**309−3), each n=485,u=306,y=2*3**306−1. These are algebraically specified controls, not quality candidates.

Replay each exactly; check the full target flags, both integer-defined cuts, remaining counts/lifts and the universal quotient. Preserve cut states and exact trajectory parameters. Additional fixed arithmetic checks: `6*3**60 < 2**98`; `1015**10 > 2**99`; with theta=3**306/2**485, A=1+1/(3*2256663), H=2**61, test the candidate inequality theta*A**245*(1+1/(3*H))**61 < 1014/1015. Independently evaluate the fixed split-count affine bound at R=134 and X=1005**10: theta*A**172+((3/2)**134−1)/X <1004/1005. These named rational tests decide the stated consumer; a failed bound is retained, with no search for another threshold. Check the envelope on the four fixed trajectories, using their actual minimum odd source, for the fixed R values 0,1,61,131,134,306. These are different analytic bounds on the same correction, not extra charges.

Command: `python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-JASPER4-01-files/verify_followup.py`. Same 20-second, 100000-transition and 1 MiB ceilings; one process, no new dependencies/network. Flush one `followup.jsonl` row per case and preserve a `followup-summary.json` receipt. The original run evidence remains unchanged. Failure routing is correction of only the affected claim, no automatic parameter expansion.

### Follow-up outcome

Complete, all path checks **PASS**: four prescribed cases, 3880 transitions, 1944 quotient checks, 24 split-envelope checks, and all seven named rational/scale comparisons true. Elapsed time: 0.019083651000983082 seconds in the receipt. Both supplied peer witnesses pass the exact target quality test; both large boundary controls fail it as predicted. The fixed R134/base1005 comparison passed, so no parameter expansion was used. Exact data and source hashes are in `followup.jsonl` and `followup-summary.json`.

## Native-tail discriminator preregistration

Status at this addition: not run. Question: does ordinary integer admission force the endpoint-conditioned offset inequality b≤((3/2)^R+(3/2)^h)/2−1 when R>h=v3(y+1), with b the actual suffix affine offset? The analytic proof uses the last even step and the terminal odd run. This is a fixed-construction and saved-control check, not a source search.

Fixed domain: the four 485/306 cases in `verify_followup.py`, using only their actual suffix after the first172 odd inputs (R134); the native path from11 for4steps with word1101 and R3; and the formal rational branch path from94/9 with word0111, same n4,u3,y20. Check applicability explicitly: the two full-row boundary controls have h306 and must be recorded as non-firing at R134. For applicable paths compute b exactly, the actual terminal odd-run length, and the number of even steps after the suffix's first odd input. The rational control must violate the proposed native inequality, while the path from11 must attain equality. Check the additional two-even-step consequence only when its exact endpoint threshold fires. No additional starts, thresholds or optimized parameter scans.

Command: `python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-JASPER4-01-files/verify_native_tail.py`. Python standard library, rational arithmetic, one process;20seconds/10000transitions/1MiB outputs. Flush one case per `native-tail.jsonl` row; terminal receipt `native-tail-summary.json`. Failures preserve the case and stop; expected rational violation and native non-firing are successful controls, not permission to expand the domain.

### Native-tail outcome

**PASS**: six fixed controls, 1944 native transitions plus four rational branch transitions. The new inequality applies to both peer witnesses (h=1 and h=4) and the exact native11 control, which attains equality23/16. It does not fire on either full-row boundary control (h=306). Both peer R134 suffixes satisfy the two-even structural gate. The matched rational control has offset19/8 and violates the native23/16 bound as predicted. Exact evidence is in `native-tail.jsonl`; terminal counters/hash are in `native-tail-summary.json`. No extra threshold calculation or search was run.

## Independent reviewer — fixed validation and portable replay

Reviewer J4LIT is not a material coauthor of the inspected quotient/cut or split-count arguments. Its original independent run on the exact Entry1–2 version SHA256 `7d454b675a8f957e8502eb5b406ae13d8a68bc750a8dee8b0b1643022a69cabf` passed42 named checks,970 native transitions and972 all-cut comparisons. It separately checked J4.19/J4.21, actual peer trajectories, and the fixed six-R envelope domain. It imported no author checker or witness producer, used only Python standard-library exact arithmetic, and did not replay the large recovery certificate. Original analysis evidence remains preserved locally; the portable artifacts below are the reproducible delivery.

Portable replay preregistration (not yet run at this addition): rerun the same fixed predicates and two displayed485-step peer trajectories once using a portable checker saved in this matching directory. The mathematical domain and20-second/100000-transition/1-MiB limits are unchanged. The reviewed source SHA above and commit `0c30b0f02e965ec830ecd845f2645cd3a5d72987` are immutable provenance; the checker does not require equality with a later append-only work file. Output is a fresh `j4lit-independent-checks.jsonl` and `j4lit-independent-receipt.json`. Command: `python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-JASPER4-01-files/j4lit-independent-check.py`. The sole purpose of this replay is clean-clone portability; no search, new threshold or envelope census.

### Portable independent outcome

**PASS**, executed from `/tmp` outside the repository and artifact directory: 41 named numerical/case checks, 970 native transitions and 972 all-cut quotient comparisons. The original count of 42 included equality against a mutable work-file hash; that nonmathematical gate was deliberately replaced by immutable source-version provenance. All numerical inputs and predicates are unchanged. The retained script imports no author checker and needs no temporary workspace layout. Its script SHA-256 is `65f226db1ea9fce247fc6326c53fba490efa573eb218fa9c1f076dcf3ba3e452`. The retained semantic review separately accepts Entries 1–2 and keeps the recovery certificate conditional. The large finite recovery census was not rerun.

## Second endpoint valuation preregistration

Status at this addition: not run. New analytic discriminator: with Y=y+1, h=v3(Y), D1=2**(h+1)*(Y//3**h)−1, j=v3(D1), D2=2**(j+1)*(D1//3**j)−1, k=v3(D2), test b≤c**R/4+c**(h+j)/4+c**h/2−1 whenever R>h+j. At that endpoint an exactly-two-even extremizer after the first odd input should exist precisely when p=R−h−j≤k; otherwise the actual suffix needs at least three evens after its first odd input. This retains another integer compatibility constraint rather than scanning or reoptimizing the cutoff.

Fixed domain: the two saved 485/306 witnesses AGATE4 W1 and ONYX4 W1, each split after its first172 odd inputs (R134); start43 for6steps, word110101, R4, endpoint56 (predicted equality101/64, h=j=1,k=2); start57 for8steps, word10110101, R5, endpoint56 (predicted strict bound and exactly three post-first-odd evens); start11 for4steps, word1101, R3, endpoint20 (predicted non-firing R≤h+j). These are supplied witnesses and explicitly prescribed algebraic controls. No other starts, word search or parameter expansion.

Predicates: actual shortcut counts and expected endpoints, all states>2, actual suffix offset by both affine difference and recurrence, actual last two odd-run lengths, post-first-odd even count, conditional second-valuation bound and corresponding prefix-floor envelope, and predicted equality/strictness/non-firing. Check the finite-scale inequalities h≤63,h+j≤104,h+j+k≤130 only for the two peer endpoints below2**101. Check named integer facts3**64>2**101,3**105>2**165,3**131>2**207. No new cutoff threshold is computed.

Command: `python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-18-sr04-JASPER4-01-files/verify_second_valuation.py`. Standard-library Python, exact integers/Fractions; one process,20seconds/10000transitions/1MiB output limits. Flush a row per fixed case to `second-valuation.jsonl`; terminal receipt `second-valuation-summary.json`. A failure is preserved and stops execution; an expected non-firing is a successful boundary control. Original evidence remains unchanged.

### Second-valuation outcome

**PASS**: five fixed controls,988 native transitions; four applicable cases, one non-firing case, one attained equality, and three cases requiring at least three post-first-odd evens. The endpoint profiles are AGATE4(1,1,0), ONYX4(4,1,0), native43/native57(1,1,2), and native11(1,3,1). All three named integer comparisons passed. Script SHA-256: `24e6f26907daeb0141c7d2e56663a21e29dfa7bc4e6a869a201c610d29327b37`. Elapsed time0.0026002529994002543seconds in the receipt. No threshold optimization or domain expansion occurred. The subsequent analytical three-even offset corollary and rational382/9 control are not claimed as additional code checks in this run.

## Final evidence and publication checks

Independent semantic reviews cover Entries1–3 and5–6 (J4LIT) and the Entry4 finite-transfer comparison (J4ATT), with separate proof and consequence dispositions. Entry6 consumes the two already supplied TOPAZ4 native pairs and uses an analytical same-time merger argument; it introduces no new research execution. The copied source used for that review was byte-verified against Git blob `375bb12cb0c73aac7666970f51df83b8812fd6d8`.

Documentation checks parsed every retained Python file with the standard AST parser, every JSON/JSONL artifact, and the Markdown fence pairs; no control characters were found. The main work's relative artifact targets exist. The TOPAZ4 source link is not locally materialized in the repository tree, but its remote file and exact source blob were fetched and checked. Git blob comparisons against the remote artifact directory verified all published scripts and machine receipts, including the portable independent checker; the later review append is published separately with the final handoff. These are document/publication checks, not additional mathematical test runs.

All bounded research processes have completed. No source census, automatic domain expansion, installation, external job, further numerical cutoff optimization, or million-seed recovery replay was performed. Reproduction commands and their fixed domains remain in the sections above. Further mathematical work uses a successor contribution and a new preregistration where computation is needed.
