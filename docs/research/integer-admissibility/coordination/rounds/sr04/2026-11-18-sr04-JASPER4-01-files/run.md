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
