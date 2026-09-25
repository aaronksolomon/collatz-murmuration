# BEAR2/02 — bounded integer-island audit

Owner: BEAR2; [primary](../2026-09-25-cr04-BEAR2-02-work.md).  
Created: 2026-09-25 08:05 -07:00 (America/Los_Angeles).  
State: preregistered before research execution in this resumed block.  
Authority: active CR04 re-entry and standing bounded-code permission. No dependency installation, external jobs, paid calls, parallel agents or expanded census.

## Exact domain and intended evidence

A. For all coprime core rows with 12<=u<=64 and log_2(3)<n/u<8/5 (tested by exact integer powers and 5n<8u), generate the greedy next-rise-at-first-eligible-after-four schedule. For q=2,...,12 whenever its complete padded window fits, enumerate the fall choices of each intersected height-one corridor. Verify the padded mechanical-context decoder, physical length floor(q*n/u)-1, the same-context union bound by the product of (spacing-1), and the full factor bound (q+6) M(q), where M(q)=max{3^a 4^b:4a+5b<=q+4}. No full R1 survivor or cycle is assumed. These are exact local legal completions.

B. For positive odd entrances X=1,3,...,127 and exponent words of lengths 1,...,5 over {1,2,3}, evaluate X_next=(3X+1)/2^e using fractions.Fraction. Whenever the final value is a positive odd integer, verify that all intermediate values are integral and every nonterminal odd-step state has the correct parity. This is a nonvacuous check of the two-ended denominator lemma, not a periodic gluing test or an independent proof.

C. Construct the explicit mountain / short rigid block / long-corridor exchange family on the two fixed rows (n,u)=(2024,1277),(24727,15601). Inspect three same-histogram legal profiles obtained by moving the fixed-cardinality variable cells. Verify the complete rise record, histogram, terminal gap, height, linear variable-cell count, and residual corridor/height graph cycles. Check G1/G17/G18 through the sufficient integer inequalities in the analytic proof, not a floating-point entropy comparison. Compute exact mechanical numerator/root ceiling and the finite factor-test values; report pass or failure literally. Do not search roots or solve an LP.

D. Check the proposed dyadic uniform cutoff at integer k=40,...,100, using q=ceil(24k/19)+2, the exact M(q), and integer versions of the stated inequalities. This only checks the written analytic induction; it does not extend a failed cutoff by trial.

## Bounds and execution

CPython standard library; fractions, itertools, math, hashlib, json, pathlib, time. No new packages. A single invocation, with hard stops at 2,000,000 expanded local words or 40 elapsed seconds. A stop or discrepancy must be reported as partial/failure with terminal counters, not rerun at an enlarged limit. Local working directory /mnt/data/bear2_02. Command:

```text
python code/integer_island_audit.py --output data/integer-island-audit.json --seconds 40 --max-words 2000000
```

Checkpoints: completed row/phase, exact bounds, counters, code SHA-256, elapsed time, first failure or terminal completion flag. Intended deliverables: executed source, JSON output and appended run receipt under these owned paths. Numerical evidence supports candidate analytic statements and is not independent mathematical review.

## Outcome

Pending. No research execution preceded this registration.
