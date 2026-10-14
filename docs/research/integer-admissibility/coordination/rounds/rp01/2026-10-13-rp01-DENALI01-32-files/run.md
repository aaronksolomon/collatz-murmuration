# DENALI01/32 bounded check plan

Date: 2026-10-13. Owner: DENALI01. This note precedes computation.

Test the local template-count bound for the canonical Collatz legal-bridge model, using the two previously published rows (n,u,z)=(65,41,24) and (485,306,179). For each row use four deterministic isolated rank-gadget choices: empty, alternating, every third rank, and fixed local-minimum priorities.

Check legal gaps and endpoints, parity-word length and odd count, the aligned five-symbol replacement 10101 to 11100, and eligible replacement counts in physical cyclic windows of lengths 8,16,32,64. Check upper bounds E <= floor(b/8)+8 and p_w(b) <= (b+9)*2^(ceil(b/8)+8). Log all cases and any first counterexample.

Use only a bounded Python standard-library script, at most eight configurations and four windows per configuration, with u <=306 and n <=485. Record the executable and results next to this plan. No packages, remote jobs or Lean execution. These finite checks neither prove full-D integrality nor establish any asymptotic theorem.