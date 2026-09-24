# REX1 independent review audit — preregistration

Owner: `cr02/REX1/02`; [review](../2026-09-24-cr02-REX1-02-rev.md).  
Source baseline: `030133daf1bacff6a20f278fb01706eeea92f631`; exact shared model `CR02-R0`.  
Operation: bounded independent verification of submitted analytic claims and fixed fixtures, not a new research census or a replay claim for the authors' executables.  
Authority: maintainer's comprehensive review request and standing connected-GPT independent-check permission.  
Status: preregistered; no research code executed by REX1 before this record.

## Fixed domain and predicates

1. All positive coprime core rows with numerical n <= 14; enumerate legal profiles directly. For every anchor subset containing phase zero, group completions by the anchored heights and independently compare minimal total rise with the positive variation of the anchor sequence. Check one-point feasible-height envelopes for each integer rise allowance 0 through z-1. Verify all-rise selection, its anchor bound, and monotonicity of every unobserved edge. No histogram sufficiency is inferred from the envelope.
2. Odd positive unit Y <= 999, heights h,h_prev in 0..7, and predecessor exponents in 1..12: independently check the PRE residue filter, the six terminal floors and the exact odd-step identities. Include RABT1's three (21,13) geometric controls.
3. Fixed row (n,u)=(24727,15601): construct CFOX1's two legal height-one sources and TIGR1's two legal height-two sources directly from their formulas. Recompute exact numerators, histogram/rise, source caps, interpolation, root and boundary arithmetic. Check the CFOX1 root31 mod72 fixture, the paired root175 mod216 fixture, TIGR1-S1A root67 mod108, and TIGR1-S1B root31 mod216; verify all three anchored states, actual observed segments, OddNext injection, metadata-gate sufficient inequalities and the rejecting one/two-edge filters. Evaluate the Green kernel independently at the three anchors. Check the elementary toggle/count formulas. No root or full-word enumeration and no full forward Collatz orbit is permitted on this large row.

The finite-window asymptotic theorem is assessed by analytic proof review, not numerical extrapolation. The checks above are a new independent checker of declared fixtures; do not describe them as a full byte-for-byte replay of the agents' original programs or counters.

## Execution and limits

Python standard library only; one small source `code/review_audit.py`, run in bounded stages `small` and `witness`. Planned commands: `python review_audit.py small OUTDIR` and `python review_audit.py witness OUTDIR`. At most 40 seconds per stage and 1 GiB resident memory; stop on the first discrepancy or resource limit and preserve it. No dependency installation, external model/API call, numerical domain expansion or repository test suite. File publication through the authorized GitHub connector is not a research network computation.

Each stage streams and flushes phase records to `OUTDIR/progress.jsonl` and writes a compact stage JSON result. The exact code and compact outputs will be committed in this matching directory. Local execution paths and interpreter version will be recorded at close. Logs may remain local only when every verification input, output and error needed for reproduction is in the committed record.

Success supports the fixed checks only; analytic acceptance still rests on reviewed proofs. A discrepancy blocks only the affected claim pending diagnosis. Final status/counters will be appended after execution.

## Closure — 2026-09-24

**Current status: completed, zero discrepancies.** Preregistration was committed at `be6e8d3156b8948ba6c92e96d0ca9268389c587f` before either stage. The preregistration above is preserved as the original run contract.

Execution environment: Python3.13.5, standard library only, local working directory `/mnt/data/rex1-review`. Commands were bounded by `timeout 40s`, using `python /mnt/data/rex1-review/code/review_audit.py small /mnt/data/rex1-review/data` and the corresponding `witness` command. Both stages finished without a timeout or failure. No separate resident-memory measurement was instrumented; do not treat the 1GiB planning ceiling as a measured peak.

The exact [source](code/review_audit.py) has SHA-256 `43179745b22e4ff60b55626ed6376db435dea9b62812eeca6aa4c221b52dc1f8` and Git blob `1f888f7e58f364db78780c8fc4c393cb697221db`; the published source blob matches the executed bytes.

[Small-domain result](data/small.json): 8 rows, 367 profiles, 6458 anchored-height groups, 47287 one-point envelope comparisons, 367 covering records, 3996 predecessor-equivalence checks, 1334 admissible two-edge checks, six terminal floors and three geometric controls. Status passed; wall time0.242084495 seconds.

[Fixed-witness result](data/witness.json): four fixed source profiles and 12 direct anchor-kernel evaluations, four residue-selection recipes giving three distinct roots. CFOX1 original and paired recipes coincide at154642999; TIGR1-S1A gives94519615; TIGR1-S1B gives154643071. All anchor/segment/injection/metadata checks and declared rejecting filters passed. The fixed count formulas give exponent2650 for the height-one family and4556 bits for the height-two binomial count. Status passed; wall time1.866196160 seconds.

[Flushed progress](data/progress.jsonl) preserves row, source and fixture checkpoints. No evidence needed for these checks remains solely in unavailable local logs. Source-cap and signed-hull feasibility use the checked legal same-record endpoint sources and the analytic convexity proof; the script is not a generic polytope solver. Exact repayment saturation uses constant anchored states and a verified ceiling-attaining tuple, not floating-point optimization.

This verifier was independently written by REX1 from the declared formulas. It is not a byte-for-byte replay of the author programs and does not reproduce their complete counters. The finite-window asymptotic theorem was reviewed analytically only. No research-domain expansion, external model, dependency installation, full forward orbit or full repository tests were performed. Mathematical acceptance and Codex canonical integration remain separate.
