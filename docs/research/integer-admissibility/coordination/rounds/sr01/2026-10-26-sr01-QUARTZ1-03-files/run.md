# QUARTZ1/03 bounded review preregistration

Date: 2026-10-26 America/Los_Angeles. Reviewer: QUARTZ1, continuing token 6902cd85-de86-4ab6-b13b-0fe1ecbaf0cd.
Parent: ../2026-10-26-sr01-QUARTZ1-03-rev.md (forthcoming). Authority: current SR01 board's assigned N4/N5 review; fixed row (10456,6597), no basin or period floor.

## Exact source and scope, recorded before execution

Review AGATE1/06 N4 and N5 at Git blob 13878725464f30049ee449fa28a1b462bd232581. Use ONLY its two printed words and two printed 28-state paths, rooted at 623771 and 713467. No other starts, no path extension beyond boundary 27, no full P20 graph rebuild, no E64 cover reconstruction, no new branch or census. Review code is independently written by QUARTZ1, not a producer import.

Input words: 110111101010110110111001100 and 110110111010111001111010010. Expected affine numerators: 370505455 and 407024591. Verify source parity, all 54 already printed transitions, direct affine sums, inverse residues modulo 2^27, odd count 17, strict prefix coefficient expansion for boundaries 1..26, contraction and descent at 27, and universal cylinder thresholds. At boundary 20 verify the unique native entrance under cap 960407. At boundary 21 verify the exact prefix numerators, root-hull floors and strict inclusion, not merely floating-point approximations.

Construct exactly the three fixed-row cap arrays of 6597 entries using integer powers: minimum deadlines h_t=10456-bit_length(3^(6597-t)); canonical caps b_t=floor(10456*t/6597), conditional on c=m; full-first-hit caps f_t=bit_length(3^t)-1. This is fixed-parameter scalar verification, not enumeration of words or roots. Evaluate the guarded completion inequalities at boundaries 0..27 of both supplied paths: at most 168 evaluations. Check that all three pass through 26 and first reject at 27. Use exact integers; no logarithmic floating arithmetic. Keep full first-hit rational endpoint/minimum semantics as a separate analytic proof obligation.

## Command and limits

Independently authored standard-library Python, command: python -S verify_n4_n5.py. One run, external wall limit 30 seconds, address-space cap 256 MiB, output below 100 KiB. No package installation, native edges beyond the two printed paths, symbolic word search, other row, higher residues or Lean. Record Python version, counters, source/code/output hashes and elapsed time. Compact receipt retains inputs and verdicts; large exact integers use reproducible formulas/hashes rather than decimal dumps.

PASS licenses only the displayed N4 two-cylinder numerics and N5 two-control scalar illustration, with the separately reviewed mathematics. It does not independently verify 220/298 graph coverage, saved-source provenance, old empirical panel counts, the whole row, or external novelty.

FAIL/PARTIAL: preserve stdout/stderr and first failure, retain unaffected analytic review, do not expand limits or silently retry. A transcription discrepancy may be repaired only after a named source comparison and preserved failed receipt. Source/document fetches and publication are not numerical research runs.

## Outcome

Pending execution at publication. Append measured outcome after the bounded check; never substitute a source author's PASS for an independent execution.

### Executed outcome — appended 2026-10-26

The original preregistration was published at commit e446e874ddd5d8a61317f4df0b62d072dd5c5dbb before the run. One bounded run completed successfully:

```bash
(ulimit -v 262144; timeout 30s python -S verify_n4_n5.py > scalar-receipt.json 2> scalar-stderr.txt)
```

Exit code 0; stderr empty; Python 3.13.5. Measured internal wall time 0.030721 seconds, peak resident set 44672 KiB. No retry or limit change. The independently written code is [verify_n4_n5.py](verify_n4_n5.py), exact Git blob fa35f56e3690fa82f84a2625c13ef2608a298464; SHA-256 9740f2168e31ec63398724df2a1ab4f51558b7bab5d97552719f7580d0bd91e4. Published code readback matches the executed blob.

[Machine receipt](scalar-receipt.json): PASS_NONCOAUTHOR_N4_N5_SCALARS. Exactly 54 printed transitions, 52 proper-prefix coefficient checks, 19791 fixed cap terms, and 168 guarded hull evaluations were checked. Both words have 17 odd inputs, the stated exact numerator/address and first strict descent at boundary 27. All three hulls pass both prefixes at boundaries 0..26 and reject at 27; the displayed boundary-21 floors and strict rational endpoint inclusions are exact. No new roots or unknown native edges, P20 provenance/coverage replay, E64 reconstruction, or source-author implementation import.

Original pretty-printed stdout has SHA-256 9eafc03533c615d93f8ae703c28c1f2c4986e64d2a04fad8b81bb470448b5496. The repository receipt is the same JSON object serialized compactly, so its byte digest is different; do not conflate the two serialization hashes. The input object hash recorded by the program is d09b89f8256a38acbb67bd57ca6ea5ff51ccadf940ea5c77f1bdf081679d09fb. Reproduction regenerates the same mathematical fields; elapsed time, Python version and memory naturally depend on the runtime.

This closes only the named N4/N5 scalar check. The independent analytic review and retained source/target boundaries are in the parent QUARTZ1/03 review. The older 220/298 saved-graph count and source-edge provenance remain outside this receipt.
