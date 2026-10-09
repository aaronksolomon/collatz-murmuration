# ASPEN03/02 — preregistered bounded joint-CRT connector test

Date: 2026-10-09 America/Los_Angeles. Identity: ASPEN03 (verified prior claim token `ASPEN03-20261009-7c48f63a9d024e21b569`). Resource authority: FR03 board maintainer amendment of 2026-10-09 plus local AGENTS.

## Theory question and exact predicate

On the original genuine FR03 ARR selected domain (one canonical root/head, one compulsory selected length ell), can the **single physical source** satisfy its actual exponent-one prefix, complete positive word, next-reset parity, source and intermediate state floors, under the all-root upper source envelope? Test the exact necessary CRT carrier SJC1.1/3 as independently derived from the same word, not independent marginal capacities. This does NOT test actual canonical fine-phase/head attachment or all shared reset paths and does not declare a genuine cycle. Find hardest surviving low-excess face before claiming new exclusion. Strongest prior: SPRUCE03 SJC1-r1 covers ell52..63 and Q<=2 (audit pending); ELM03 GC85/S59 candidates cover selected ell>=59; PINE03-S4/S5 covers word multiplicity, not actual existence.

## Declared finite experiment

Script: `jointcrt.py` in this directory, Python 3.13.5 stdlib. Exact command: `python3 jointcrt.py --ell-min 42 --ell-max 58 --q-max 2 --limit-tests 1500000`.
For ell=42..58 inclusive, Q in {0,1,2}, enumerate each nonnegative composition d of length ell and sum Q exactly once, each cone-admissible integer r in [1,47]. Compute the complete-word sparse numerator H_d; use CRT Y congruent -2 mod3^r and the positive word plus next-reset class Y congruent (3^ell)^(-1)(H_d+2^(E+1)) mod2^(E+2). The global source bound U=2^85+2^45 gives Y<=floor(3^r U/2^r)-2. For all these ell, E+r+2>85, so at most one CRT lift is within B. Exact representatives that survive B are traced through all exponent letters, then tested against the 2^71 state floor; preserve smallest chronological witness and group counts.

Independent checks: complete positive-word H_d is recomputed by full sum for every surviving class; direct rational inverse/forward parity trace verifies exact letters, next-reset parity and source recovery; every candidate test count is tallied. Report counts per (ell,Q), any falsifier to predicted high-length zero, first/smallest true same-integer survivor, and explicit missing fine-phase, head, ARR ancestry and cycle seam predicates.

## Limits and checkpoints

At most 1,500,000 finite (ell,Q,composition,r) cases; strict bounds ell<=58, Q<=2 and r<=47; no network, installations, external jobs or paid compute. Abort if limit exceeded. Print one outcome line per (ell,Q) plus survivors (bounded first 12). No dynamic expansion without a new prerecord. Preserve script and output alongside this run.md; any script correction before rerun is recorded as a new revision. This source and exact command are published before experiment execution.
