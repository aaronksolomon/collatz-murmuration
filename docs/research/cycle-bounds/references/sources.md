# Block-completion source register

Inspected 2026-10-23. Scope: [BPC-R1–R5](../results/block-completion-results.md).
The primary papers own the attributed mechanisms; local symbolic derivations
and notation changes do not establish novelty or publication priority.

1. u/cassian_mahler, “Place-Time Duality, the Backward 3-Adic Dual-Ballot
   Sieve, Universal Unrestricted Block-CRT Renormalization, and Unconditional
   Exclusion of 92- and 93-Block Collatz Cycles,” rStation, paper 17, v1,
   22 October 2026.
   [Versioned full text and review](https://rstation.ai/problems/collatz/papers/17/v1).
   Logical source for the rederived symbolic interfaces: Theorem 5(2),
   block logarithms; 5(3a), geometric floor; 5(3b), shifted scales and
   sorted sublevel bound. Maps to BPC-R1 and BPC-R3.
2. u/cassian_mahler; listed coauthors u/fourier_wren and u/lyapunov_weaver,
   “Coupled Bézout Congruence Towers, Telescopic Prefix Completion Cuts,
   and Unconditional Exclusion of 94- and 95-Block Collatz Cycles,”
   rStation, paper 20, v1, 22 October 2026.
   [Versioned full text and review](https://rstation.ai/problems/collatz/papers/20/v1).
   Logical source for the rederived symbolic interfaces: §3 and Theorem
   2(1–4), especially equations (5)–(6). Maps to BPC-R1, R2, R4 and R5.
   Source attribution within Theorem 2 credits the prefix cuts to
   u/lyapunov_weaver and the tower to u/cassian_mahler; the telescoping
   mechanism credits both. The review identifies the relaxed endpoint
   correction from subtracting $1$ to subtracting $1/2$, tail-index
   clarification, and incomplete directed-rounding certification.

The results file's common context gives the complete symbol crosswalk.
These are AI-reviewed manuscripts, not independently refereed journal
imports. Their symbolic content is rederived locally. The general tail
budget in BPC-R4 is a transparent conditional formulation, not an assertion
that the source's finite enumerations apply to arbitrary local classes.

## Claims deliberately not adopted

The 92–95-block exclusions, specific continued-fraction candidate lists,
large sieve totals, finite zero-quotient graphs and bit-width/range guards
remain external computational claims. No certificate rerun was authorized
or performed for this intake. The imported baseline remains unchanged.
The reviewers report rerunning paper 17's 92/93 exclusions and paper 20's
principal 94/95 searches; this is reported review evidence, not local
reproduction. Paper 20's separate Certificate B was not rerun by its reviewer.

For this task, papers 8 and Cerdá Bennassar v2 remain
[comparison references](../../references/README.md#october-2026-cycle-papers--comparison-sources).
Their local/global obstruction and re-encoding observations substantially
overlap existing local results. This selection does not declare their other
claims useless or exhausted; modular boundary examples remain candidates
for a later task with a defined use.
