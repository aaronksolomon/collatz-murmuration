# CFOX1 CR-02 — bounded common-witness replay

Status: preregistered; no research execution yet.  
Owner: `cr02/CFOX1/01`; [work](../2026-09-23-cr02-CFOX1-01-work.md).  
Shared model: **CR02-R0**, RABT1 receipt commit `76a9d49d71cefe1cbd4a37b30a2c19ca5bd34c2a`, blob `9debbb21d27ee605d63b73c2919be362ffe56fc5`.  
Theory baseline: `79b1b0f91000035fe973aa520c36409d2a67ad89` (CFOX1 Entry 2).  
Authority: maintainer-assigned CR-02 and standing bounded supporting-code permission.

## Exact domain and predicate

Replay the analytic two-site construction on EXACTLY the four rows `(8,5)`, `(65,41)`, `(485,306)`, `(24727,15601)`. The first three are small/near-critical controls, not presumed in the theorem domain. Determine every domain gate using integers, including `4096*(2**n-3**u) <= 3**u`. A row outside a hypothesis is an outside-domain control, not a falsification and not a survivor claim.

For every row where the source construction is defined, verify the mechanical pattern, both legal binary-height sources, common histogram/rise and fixed observations. For theorem-eligible rows, construct exactly ONE root by the displayed arithmetic-progression rounding formula, and verify: strict interpolation; exact PS/root pins; every R0 metadata gate; ALL cyclic Green equations using scaled integer numerators; common anchored odd/unit/distinct states; observed actual length-two segments; OddNext injectivity on all THREE anchors; exact equality of the pointwise-maximal repayment tuple with R0's budget; and the displayed two-bit source-clause rejection. Do not enumerate roots, legal words, or missing cycles.

Independent arithmetic paths: one-position Horner numerators versus rotated odd-state recurrence, and actual T/OddNext iteration versus symbolic formulas. Deliver the full source and a compact recipe certificate `(n,u,x,record,checks)`, sufficient to regenerate every source coordinate and exact integer check. Huge rational numerators may be recorded by bit length/hash because the exact generator is included; no unavailable raw dataset is required.

## Limits, outcomes and preservation

Standard-library Python only; no install, network calculation, external model/API or repository test suite. Maximum 60 CPU seconds, 256 MiB working data, 50000-bit inputs and 200000 explicit recurrence checks. Execute with streamed row/progress messages and an append-only JSONL checkpoint before the next row. On a limit or exception preserve completed/partial counters and the failing row, and stop dependent checks. No domain enlargement follows either success or a null control panel.

Discrepancy → preserve the exact first failing clause and correct the analytic statement before further work. Outside-domain row → preserve which hypothesis failed. Valid witness → use only as a self-check of the parameterized proof, not independent promotion. Additional observations rejecting the displayed source → retain the exact clause, not an S1/coverage conclusion.

## Planned execution and artifacts

Source: `code/r0_witness_check.py`. Command from this directory: `python code/r0_witness_check.py --out data`.

The connected container executes the bounded check with immediate progress flushing; if needed it uses a persistent session. Planned committed payloads: source; `data/receipt.json` containing all four row dispositions and reproducible witness parameters. Local stdout/checkpoints remain in the conversation bundle unless sufficiently small for the compact receipt. This map will be replaced by the actual terminal paths, counters, interpreter identity and hashes after execution. No artifact is claimed delivered by this preregistration.
