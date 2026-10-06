# RAVN5/01 bounded genealogy residue audit

Preregistered: 2026-09-28, America/Los_Angeles, before execution.
Purpose: test whether replacing R20 composition counts by distinct endpoint residues yields meaningful finite compression, and how often the unresolved residue -1 remains. This tests the J1 pathway; no integer-zero census or exclusion claim.

Domain: rows (u,z)=(41,24),(101,61); k=1,...,10; h=0,1,2. Enumerate every positive composition w of E into k parts for E from k through max over the rows of ceil(k(u+z)/u)+2 (at most 19). For each declared R20 E-window count words, distinct a_w mod 3^k, words yielding a_w=-1, and distinct residues in each truncated v3(a_w+1) layer.

Predicate/arithmetic: exact Python integers; a_w=2^{-E} sum_j 3^{k-1-j}2^{E_j} mod 3^k. These are the R20 relaxed word windows, not guaranteed legal realized histories. No full-orbit or ancestor ceiling imposed.

Limits: k<=10, E<=19, at most 500,000 word evaluations; no dependencies installed, network or parallel jobs; single process. Abort rather than expand limits. Checkpoint after each k into results/audit.json; terminal counts and summary in outcomes/stdout.txt.

Environment: available Python 3 standard library in workspace. Command: python3 code/audit.py, from the artifact directory.
Intended evidence: reproducible code, exact aggregated counts, terminal counters; compare with hockey-stick composition counts and one direct affine numerator for every evaluated word. No stochastic inference or asymptotic extrapolation. Append outcomes after completion.

## First outcome and second bounded discriminator

First run completed: Python 3 standard library, 128121 word evaluations, all k=1..10, 60 records, no failures. Distinct-residue compression is substantial, but residue -1 survives every tested raw E-window. Code/data will accompany the contribution.

Second run preregistered before execution: same two rows, k<=10, h<=2, same E<=19 and word limit 500000. Add the exact legal-prefix criterion for each distinct mechanical k-window and initial height 0..h, requiring terminal height 0..h. Check existence by max prefix deficit and endpoint-height interval; do not enumerate integer orbits. At most 50 million prefix comparisons; stop if exceeded. Record raw and legal word/residue counts, unresolved residue -1 counts and one witness word/phase/initial height if it survives. Command: python3 code/legal_audit.py > outcomes/legal-stdout.txt. Checkpoint after each k in results/legal-audit.json.

This tests whether R20's discarded *ordered* prefix legality, rather than a second congruence factor, removes the deepest repair-compatible ancestry. Finite counts alone cannot give uniform exclusion.

## Legal-prefix outcome and negative-shadow cross-check plan

Second run completed: 128121 words, 26121396 prefix comparisons, all 60 records. At k=7 and 10, no legal history in either row with endpoint heights <=2 has residue -1; raw E-windows retain that residue. No asymptotic claim.

Third bounded run preregistered: verify the unresolved-history counts through deterministic negative Collatz paths ending at -1, using the analytically derived bound N < 2^(h+1) Lambda (1+k/3) for the starting magnitude. Same 60 row/k/h combinations; exact rational ceiling; abort if ceiling exceeds 500; <=300000 negative steps. For each odd N in the bound, iterate x -> (3x+1)/2^v2(3x+1) for k steps, retain endpoint -1 and the same exact legal-prefix criterion. Compare distinct word counts with the second implementation's unresolved_words. Command: python3 code/shadow_check.py > outcomes/shadow-stdout.txt. Output results/shadow-check.json. This is a structurally different finite code cross-check, not independent mathematical peer review.

## Terminal outcome

All three jobs completed. Negative-shadow check: all 60 unresolved-history counts match; 6132 negative steps; maximum strict starting-magnitude ceiling 132. No limit was expanded. Code, exact JSON records and terminal text are linked in the owning contribution's Finite calibration and reproducibility section. The completed jobs are not running in the background.
