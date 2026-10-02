# LYNX10 SC-1 — preregistered bounded open-itinerary replay

Registered 2026-10-02 13:16 -0700, before any research execution in this lineage.
Owner: LYNX10, token `LYNX10-a39adce86b6540e78569d10c67998628`.
Target: [SC/R0 Section 4](../2026-10-02-cr10-LYNX10-02-prop.md), especially the
new equal-factor-to-cyclically-balanced-cycle step on an open integer itinerary.
Not a full-target-family search, whole-row exclusion certificate, or repeat of
KITE's full-parent/filter census. The analytic 4096 proof is not inferred from
this finite replay. Canonical mechanical numerator coprimality is an import,
not a new experimental hypothesis to rediscover.

## Frozen inputs and predicates

1. Mechanical gap rows (u,z)=(5,3),(8,5),(13,8),(17,10), every phase 0,...,u-1,
   state bound H=256. Put h=ceil(log_2 H)=8, k=ceil(hu/(u+z)), m=2k+1.
   For every odd integer start in [1,255], iterate at most m accelerated odd
   steps. Record the longest prefix matching those mechanical gaps and staying
   in [1,H]. A complete length-m prefix with terminal state >2 would falsify
   the bounded open-flat lemma and is a hard failure. Total state cases: 5504.
2. On the same rows/phases and k, examine pairs among the first k+2 starts with
   identical length-k mechanical gap factors. Set p to their separation.
   Verify the resulting p-gap periodic word is cyclically balanced by checking
   every cyclic block length 1,...,p. Record matched-pair counts. This isolates
   the new rigidity bridge, rather than recounting low-cell filters.
3. Fixed unbounded-state negative control: row (u,z)=(5,3), phase zero,
   H=256 and m as above. Solve the exact parity-cylinder entrance congruence
   for the m-gap word, including an odd endpoint, and add one full modulus
   2^(N+1) to the least residue. Check all prescribed gaps and endpoint >2,
   while recording failure of the bound H. This is not a counterexample with
   the bounded-state premise retained.
4. Fixed rational negative control: mechanical zero profile on (u,z)=(17,10).
   Compute exact rational fixed states and two full laps using Fraction.
   Set H_rat to the ceiling of their maximum, h_rat=ceil(log_2 H_rat),
   k_rat=ceil(h_rat*u/n). Verify positivity, the prescribed localized dyadic
   valuations, rational closure, and nonintegrality. Find the first equal
   length-k_rat gap-factor pair among k_rat+2 starts; record the distinct
   bounded rational states and their difference divided by 2^d. The quotient
   has odd denominator but need not be an ordinary integer. This displays the
   omitted ordinary-integrality premise explicitly. Failure to find the
   planned pair is recorded, not repaired by changing the input row.

## Execution contract

One synchronous Python process; standard library only; no internet, installations,
external APIs, paid calls, other agents, central jobs, random input, detached work,
or broadening after an empty result. Total candidate visits capped at 10000,
50 odd steps per trajectory, wall-clock 20 seconds, memory below 128 MiB,
artifacts below 1 MiB. Abort and preserve any exception/counterexample or limit.
Output: exact JSON summary with all control witnesses, input list, count totals,
maximum matching lengths and separate hypothesis flags. Code and JSON will be
saved beside this run file. Raw local bytes will be hashed; repository formatting
changes, if any, will be disclosed. No actual positive-zero parent or GL witness
is claimed by these controls.

No research execution has occurred at registration. This document authorizes
only SC-1 as specified, not a follow-on scan or rerun of an accepted result.
