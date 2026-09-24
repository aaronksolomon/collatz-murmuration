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
