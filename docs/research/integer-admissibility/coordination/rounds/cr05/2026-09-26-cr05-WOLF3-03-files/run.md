# WOLF3/03 — bounded two-sided capacity audit

Owner: WOLF3; prepared 2026-09-26 08:36 -07:00 (America/Los_Angeles).  
Parent: [WOLF3/03](../2026-09-26-cr05-WOLF3-03-work.md).  
Status: preregistration; no research execution in this continuation yet. Author analytic TS1–TS4 are published candidates, not independently accepted claims. The published commit time is the authoritative preregistration order.

## Named question and scope

Check the vulnerable interfaces of [two-sided component capacity](results/two-sided-component-capacity.md): incoming ternary plus outgoing dyadic congruences at one center; record-determined centered/clamped windows; the exact original-valley component count; the covering padding and rapid-link incidence; and the finite first-passage code mass. These are bounded interface checks, not an R1 survivor search, a larger LA census, or evidence of a new nontrivial cycle.

Sources: unchanged canonical baseline `3f09e84da43121ac087f819c1a263f63df805fa4`; TS1 first partial commit `6650742c08fa4ad9bb15a74d408b337953ec2584`; TS2–TS4 proof commit `ef2c77c7be37f7f6d16141c8144b0a695bc12d6e`; BEAR2/02 BF7a blob `8af8c0a58587b2d8c428d0fc745a5988591ac91b`.

## Finite domains, predicates and counters

1. **Arithmetic.** Every positive exponent word of length 1 through 5 with entries in {1,2,3,4}; every central split including empty past/future. Construct three positive entrance representatives of its exact odd-terminal cylinder and run the integer recurrence. Check all intermediate exact valuations, the past/future affine residues, and divisibility of pairwise central-state differences by `3^past_steps * 2^future_exponent_sum`. This is an OPEN-word interface audit, not periodic admission.
2. **Arrangement.** Every cyclic rise-spacing list of length 1 through 5 with entries in {2,3,4,5,6,7}, all valley bases zero; additionally every binary base assignment for lists of length at most three. For cutoffs h in {0,1} and all q from 1 through min(16,u-9), compute short level links, maximal components and all centered/clamped windows. Check one count per original valley; window containment and split; whole-cover duration at most q+8; at most two noncontained boundary links; equality of summed rapid-cover incidence; load at most q+5; and TS4 on all-base-zero cases. These spacing/base lists are abstract controls, not asserted mechanically legal or R1 admitted. Also check the explicit 20 controls `[4]*k+[6,6]`, q=4k, for 1<=k<=20: two-sided K=k+1 versus forward population one.
3. **Mechanical scale.** Every core row with 3<=u<=24, every cyclic start, q from 1 through min(5,u-9), and every binary height word of length q+1. Retain locally legal words; for each split whose central height is zero, check the exact future exponent sum and `4 * 3^past_steps * 2^future_exponent_sum > 3^q`. Check mechanical floor/ceiling increments and the at-most-q+1 mechanical factor count, including seam crossings. This is local geometry/scale evidence only; no integer trajectory is asserted for these height words.
4. **Code mass.** With exact Fraction weights and r=19/11, t=1/32, verify the branching mass `78901075/79235168 < 1`. Compute first-passage mass for target lengths 1 through 44 and verify it is at most one. Independently enumerate every decorated first-passage leaf for target lengths 1 through 12, compare the exact leaf mass to the recurrence, and check the overhang at most four. Verify the five-offset code-mass normalization for q in 1 through 40. These are code counts, not independent source choices.

## Command, resources and stop rule

Code will be preserved at `code/check_two_sided_capacity.py` before execution. Environment: supplied local Python 3 standard library only, isolated startup with `-S`; no dependency installation, paid calls, network computation or external dispatch.

From this artifact directory:

```text
ulimit -v 262144
timeout 30s python -S code/check_two_sided_capacity.py > outcomes/two-sided-audit.json 2> outcomes/checkpoints.jsonl
```

One run, operational deadline 30 seconds, intended memory ceiling 256 MiB, fewer than ten million recorded predicate instances. Stop immediately on assertion failure, exceeded counter/deadline, or completed domains. Print a checkpoint after each completed section and preserve it on interruption. No automatic expansion or rerun is included. Routine file inspection, syntax checks, hashing and publication are not research execution.

## Intended evidence and interpretation

Deliver the exact checker, compact terminal JSON and section checkpoints. Append the observed interpreter, exit condition, counters, elapsed time and hashes here after execution. A passing run is only supporting evidence for the finite interfaces; TS1–TS4 still need independent semantic review. In particular the abstract arrangement controls do not demonstrate a full R1 witness or strict separation from every possible forward-only capacity method.
