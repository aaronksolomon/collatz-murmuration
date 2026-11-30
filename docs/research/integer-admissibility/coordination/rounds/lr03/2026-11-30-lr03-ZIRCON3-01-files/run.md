# ZIRCON3/01 bounded exact-fixture run record

## Preregistration — before execution

- **Owner / authority:** ZIRCON3, manually invoked LR03 researcher; standing connected-GPT bounded-code allowance in coordination/AGENTS.md and the LR03 local contract. No external model call, installation, enumeration or resource expansion.
- **Scientific object:** [ZIRCON3/01 §§2–3,7–8](../2026-11-30-lr03-ZIRCON3-01-work.md), first publication commit `f65786ca4956467330339f566e163abee67d3a47`. This run checks exact algebra and edge-case bookkeeping. It does not test an asymptotic universal claim by sampling or derive an empirical maximum.
- **Baseline:** required source intake at `7daaf9e409faf1a97d264b97f6e93f724172876b`; current publication checkpoint `80b78a1e919ed751d3108bed7276082f257a1fa6`. The local directory is a source mirror, not a Git checkout. Only owned code/input/evidence files are new. Frozen evaluator bytes are restored from the original fetched content and verified before execution.
- **Universal implication under test:** for every displayed native contracting fixture, the rational profile has one reduced denominator and the actual cuts satisfy `q*x_i-a_i = 2^(n-i)*3^u_i*e`, with integral `e=(x-y)/gcd(rho,D)`. At its rational minimum, retained two-bit alignment implies the stated sign-sensitive integral numerator inequality. Exact closure is exempt only from the nonzero-discrepancy lower bound; nonclosing integral-root paths are not exempt.
- **Adverse outcome:** any failed exact identity, sign guard, survival provenance, phase index or expected fixture datum stops the affected interpretation; preserve the witness/error and correct the dependent statement before further work. **Favored/null outcome:** all fixtures agree; this validates implementation and scope bookkeeping only. Existing controls and proper powers acquire no novelty from rerunning.
- **Selection bias:** nine explicit, analytically selected fixtures, not an exhaustive or random population. No adaptive seed choice, word mutation, factorization, census or search. Three reproduce selected frozen LR02 controls; two are small closure controls; three lifted powers expose the least/actual difference; one ascending control has negative raw bits and lies outside every retained positive band.

## Inputs and exact limits

The only fresh request input is [requests.jsonl](requests.jsonl). The frozen comparison source is `../../lr02/2026-11-26-lr02-CPR1-01-files/controls.jsonl`; its selected 108, 41 and 485 witnesses are reproduced, not collected as an LR03 aggregate.

| Request | Actual entrance or word | Length / row | Purpose |
|---|---|---|---|
| 1 | seed 108, offset 0 | 8 / (8,5) | Retained descending two-bit control. |
| 2 | seed 41, offset 0 | 62 / (62,39) | Longer retained descending two-bit control. |
| 3 | seed 11750041759, offset 0 | 485 / (485,306) | Weak aligned inherited ONYX control; no attained maximum claim. |
| 4 | seed 19, offset 0 | 8 / (8,5) | Ascending control, share 503/247 above 2; positive-part score is zero. |
| 5 | seed 1, offset 0 | 2 / (2,1) | Exact closure and failure of above-two survival. |
| 6 | seed 2, offset 0 | 2 / (2,1) | Other phase of the small exact cycle, also not eligible. |
| 7 | word (01)^2, lift 1 | 4 / (4,2) | Integral root with nonclosing actual lift. |
| 8 | word (01)^8, lift 1 | 16 / (16,8) | Same known proper-power control at larger length. |
| 9 | word (01)^32, lift 1 | 64 / (64,32) | Same known control, larger exact integers. |

The nine actual paths total 751 transitions and 760 cut states. The evaluator also retains/replays the least representatives. Ceiling: nine requests, at most 1,600 replay transitions in total, at most 2,000 actual-cut checks, 30 seconds wall time, and 2 MB output. Use Python standard library only. No dependency installation. A per-request progress line and flushed JSONL output preserve partial evidence.

## Evaluator, command and preservation

- **Unchanged evaluator:** `../../lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py`, Git blob `56e62dadf9e3809afb478493cf2896d322008c88`, SHA256 `944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae`. The verifier refuses a hash mismatch. Import its `evaluate_request`; do not fork its score or schema.
- **Library sources:** `collatz/cycles.py`, blob `8295b66ac1773c2700456e985a1833ed8fe13f25`; `collatz/word_alignment.py`, blob `ff5af6a797d56c6e8182ecc01c69b54d6bae902f`; empty `collatz/__init__.py`. Only standard-library portions are used.
- **Owned checker:** [verify.py](verify.py). It performs independent rational/integer identities downstream of the unchanged evaluator. Diagnostic quantities are not an alternative alignment score.
- **Command, from repository root:** `python -u docs/research/integer-admissibility/coordination/rounds/lr03/2026-11-30-lr03-ZIRCON3-01-files/verify.py`.
- **Execution surface:** connected-GPT managed exec, with short yield and persisted output per request, as the platform equivalent for this bounded subsecond/short fixture run. Standard output/error are preserved as `progress.log`; the verifier writes partial JSONL immediately. Any actual runtime/interpreter difference will be recorded below.
- **Explicit LR03 shard:** [witnesses-01.jsonl](witnesses-01.jsonl), exactly nine unchanged `lr02-v1` records when completed. This is the only new shard in this run. The LR02-only `collect.py` is not used and no LR03 aggregate is claimed.
- **Derived output:** [diagnostics.jsonl](diagnostics.jsonl), exact cut summaries; [verification.json](verification.json), terminal status/counters and input hashes; [progress.log](progress.log), progress and errors. Every actual record uses `observed_or_lifted` when present and otherwise the exact matching `least`; both evaluator records remain preserved.
- **Additional fixed check:** in the 108 fixture verify the three actual `11` endpoint pairs (27,62), (31,71), (47,107), the common affine relation and a nonzero 2-by-2 minor showing rank exactly two. This addresses only the narrow automatic-rank inference in §7–8 of the work note.

## Outcome

Not executed at preregistration. Append actual status, counters, hashes, elapsed time, review and publication receipt here after the bounded run. Do not overwrite this preregistration or silently add cases.

### Completed fixed run and bookkeeping correction

The exact registered nine requests completed successfully under Python 3.12.14 in 0.0376 seconds, with no failure or cap reached. The unchanged evaluator hash matched. All nine records were preserved; exact checking covered **660 actual cut states and 651 actual transitions**. The preregistration's totals of 760/751 were an addition error: its individual nine lengths and request list were correct, and no request was added or changed. The correct counts remain below every registered ceiling. The actual output/progress total, including the final report, is 47,443 bytes (below both 2 MB and the checker's 2 MiB guard).

The command was the registered `python -u .../verify.py`, piped through `tee .../progress.log` to preserve the same per-request stdout. The managed call returned normally; there is no background process. The successful terminal report is `verification.json`. Its progress counts agree with the two JSONL files.

The 108 and 41 paths retain two bits. The 485 control is weakly aligned but outside that band. The ascending 19 control has error 256/247 greater than one and therefore tests the negative-raw-bit/zero-positive-part branch; **no fixture exercises the retained ascending multiplier-5 inequality**. That branch is supported by its independently reviewed proof. Both small closing controls fail above-two survival and check only the algebraic exception, not an eligible nontrivial closing path. All three lifted powers have q=1, e=1, survive above two, and have nonsurviving least representatives. Their complete actual records remain separate. All 660 rational-cut identities, denominator/positivity checks, monotone relative-error checks and selected-minimum inequalities passed. The 108 rank-two context certificate passed.

A saved-data equality check found the reproduced 108, 41 and ONYX 485 `least` objects exactly equal to their frozen LR02 control objects. No evaluator rerun or new seed was needed for that comparison. An independent noncoauthor statically reviewed the verifier and saved outputs, accepted their consistency and explicitly identified the ascending-retention coverage limit above; that review did not rerun the experiment.

| Artifact | SHA256 |
|---|---|
| verify.py | `97323279397f2d21b95ec4099b617c32486a5f636c8c10eb3c707bc204b7a7c4` |
| requests.jsonl | `8014c6beec7d2131b9e879c8f1b82d5fda290bd1955052d900b66f1aaa5313ac` |
| witnesses-01.jsonl | `56ee22e7543f9638a5e624a472852dfed869e3665c47b58863165f5162b10b8c` |
| diagnostics.jsonl | `7b46af78a3139c2e31935756c61241d694c57e0b4c713d3147ddb0078015e181` |
| verification.json | `9d1ea47b564bed5fe63c4a85379d84fc76d877d55aec11a6061641b6cf70810c` |
| progress.log | `1ee24a93207484c22aa13d2bc16bfd2c657ed7bb31eeb64271070c04e9d84afa` |

The preregistration was published at `29ed713bffd7c0737bbae03a6c5ea24baa4940f1`; all six code/input/evidence artifacts were published sequentially, ending at `093beb3de7824199e1b519594819006aee657048`. No new evaluator, collector or score was introduced. This run is complete; further asymptotic claims rest on the mathematical proof, not these fixtures.

