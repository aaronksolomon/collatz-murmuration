# CFOX1 CR-02 — bounded common-witness replay

Status: completed within the preregistered limits; supporting self-check, not independent review or promotion.  
Owner: `cr02/CFOX1/01`; [work](../2026-09-23-cr02-CFOX1-01-work.md).  
Shared model: **CR02-R0**, RABT1 receipt commit `76a9d49d71cefe1cbd4a37b30a2c19ca5bd34c2a`, blob `9debbb21d27ee605d63b73c2919be362ffe56fc5`.  
Theory baseline: `79b1b0f91000035fe973aa520c36409d2a67ad89` (CFOX1 Entry 2).  
Preregistration: commit `c888d8ac8960db91ce59b36781052f608aae3958`, before execution.  
Authority: maintainer-assigned CR-02 and standing bounded supporting-code permission.

## Exact domain and predicate, as preregistered

Replay the analytic two-site construction on EXACTLY the four rows `(8,5)`, `(65,41)`, `(485,306)`, `(24727,15601)`. The first three are small/near-critical controls, not presumed in the theorem domain. Determine every domain gate using integers, including `4096*(2**n-3**u) <= 3**u`. A row outside a hypothesis is an outside-domain control, not a falsification and not a survivor claim.

For every row where the source construction is defined, verify the mechanical pattern, both legal binary-height sources, common histogram/rise and fixed observations. For theorem-eligible rows, construct exactly ONE root by the displayed arithmetic-progression rounding formula, and verify: strict interpolation; exact PS/root pins; every R0 metadata gate; ALL cyclic Green equations using scaled integer numerators; common anchored odd/unit/distinct states; observed actual length-two segments; OddNext injectivity on all THREE anchors; exact equality of the pointwise-maximal repayment tuple with R0's budget; and the displayed two-bit source-clause rejection. Do not enumerate roots, legal words, or missing cycles.

Independent arithmetic paths: one-position Horner numerators versus rotated odd-state recurrence, and actual T/OddNext iteration versus symbolic formulas. The full source and compact recipe certificate `(n,u,x,record,checks)` regenerate every source coordinate and exact integer check. Huge rational numerators are recorded by bit length/hash because the exact generator is included; no unavailable raw dataset is required.

## Limits, outcomes and preservation

Standard-library Python only; no install, network calculation, external model/API or repository test suite. Maximum 60 CPU seconds, 256 MiB working data, 50000-bit inputs and 200000 explicit recurrence checks. Execute with streamed row/progress messages and an append-only JSONL checkpoint before the next row. On a limit or exception preserve completed/partial counters and the failing row, and stop dependent checks. No domain enlargement follows either success or a null control panel.

Discrepancy → preserve the exact first failing clause and correct the analytic statement before further work. Outside-domain row → preserve which hypothesis failed. Valid witness → use only as a self-check of the parameterized proof, not independent promotion. Additional observations rejecting the displayed source → retain the exact clause, not an S1/coverage conclusion.

## Executed command and terminal outcomes

Reference environment: Linux connected container, Python 3.13.5, standard library. From the files directory:

```bash
python code/r0_witness_check.py --out data
```

Progress was flushed at each row and every 2048 odd phases; the JSONL checkpoint and current receipt were persisted before proceeding. Runtime resource units in this exact source follow Linux `resource.ru_maxrss` (KiB); a different operating system may require adapting that operational memory-limit check, not the arithmetic proof.

All four rows completed. `(8,5)` fails the construction's size/slope hypotheses. `(65,41)` and `(485,306)` have valid paired legal sources but fail the declared determinant-ratio gate; they are not counterexamples. `(24727,15601)` is eligible and gives the complete R0 witness:

```text
root x = 154642999
odd anchors (0,1,15600) = (154642999,231964499,206190665)
observed T^2 endpoints = (347946749,154642999)
height-one count = rise = 6474; zero-height count = 9127
exact observed repayment product = 1855715992 / 1855715985
```

Terminal counters: four completed rows; one eligible witness; 15601 common Green edge checks; 31202 independent rotated odd-source edge checks; four actual shortcut steps. Zero discrepancies. CPU 13.444948 seconds; peak resident memory 97708 KiB. No root/word census or further numerical scale-up followed.

The paired inverse-height S1 and the fixed-seam-window extension were subsequently proved analytically in [seam-window-boundary.md](results/seam-window-boundary.md). They were NOT added to this frozen numerical panel. Its root's residue computation is direct arithmetic; no new computational search is asserted.

## Delivered artifacts and exact source identity

| Artifact | Role / availability |
|---|---|
| [code/r0_witness_check.py](code/r0_witness_check.py) | Exact executed source, committed at `782194b32dc9735f546e53272e755b7f02e9af3f` |
| [data/receipt.json](data/receipt.json) | Four-row compact evidence and exact witness recipe, committed at `971b49efb34a329506b317e25f6c60ebbe621460` |
| [results/seam-window-boundary.md](results/seam-window-boundary.md) | Later analytic paired strictness / finite-window proof; not a compute outcome |
| `stdout.log`, `data/checkpoints.jsonl` | Small original local logs in the conversation run bundle; not claimed as tracked Git files; not needed beyond the committed source/receipt for reproduction |

Fetched Git blob of the source and the Git hash of the local executed bytes both equal `f1de6bdba1a0e1ed78ea3f57916a5996c8814220` (10587 bytes). Source SHA-256: `0deb9ae31c951e9df9794c880ab9d1170bc05f08c355eac52e61c34407d33ffd`. Local receipt SHA-256: `0b2e891cee5cf05b594c9af848c296eaea8d22f9af8c9a51668d77dee86627fa`; its exact integer content is deterministic, while time/RSS fields are environment-dependent. No proof depends on the hashes alone; the recurrence and source-construction checks are in the executable.

Pre-write main `7f61a7fbe4c9ca3cf9b2b1e435f82c4be5c148c7` contains only teammate advances beyond the last owned proof publication; those paths are preserved. Codex independently reviews/replays promotion-critical statements. This manifest records bounded self-check completion, not theorem promotion.
