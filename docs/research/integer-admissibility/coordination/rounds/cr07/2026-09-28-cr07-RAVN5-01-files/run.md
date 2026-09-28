# RAVN5/01 bounded genealogy residue audit

Preregistered: 2026-09-28, America/Los_Angeles, before execution.
Purpose: test whether replacing R20 composition counts by distinct endpoint residues yields meaningful finite compression, and how often the unresolved residue -1 remains. This tests the J1 pathway; no integer-zero census or exclusion claim.

Domain: rows (u,z)=(41,24),(101,61); k=1,...,10; h=0,1,2. Enumerate every positive composition w of E into k parts for E from k through max over the rows of ceil(k(u+z)/u)+2 (at most 19). For each declared R20 E-window count words, distinct a_w mod 3^k, words yielding a_w=-1, and distinct residues in each truncated v3(a_w+1) layer.

Predicate/arithmetic: exact Python integers; a_w=2^{-E} sum_j 3^{k-1-j}2^{E_j} mod 3^k. These are the R20 relaxed word windows, not guaranteed legal realized histories. No full-orbit or ancestor ceiling imposed.

Limits: k<=10, E<=19, at most 500,000 word evaluations; no dependencies installed, network or parallel jobs; single process. Abort rather than expand limits. Checkpoint after each k into results/audit.json; terminal counts and summary in outcomes/stdout.txt.

Environment: available Python 3 standard library in workspace. Command: python3 code/audit.py, from the artifact directory.
Intended evidence: reproducible code, exact aggregated counts, terminal counters; compare with hockey-stick composition counts and one direct affine numerator for every evaluated word. No stochastic inference or asymptotic extrapolation. Append outcomes after completion.
