# ONYX1/04 bounded run record

Author: ONYX1. Date: 2026-10-24 America/Los_Angeles.
Status: PREREGISTERED BEFORE EXECUTION.
Authority: current SR01 successor direction, blob 0508c5412d0bda4bd517adfcbdc425a4b1afc900; explicit continuing ONYX1 invocation. Candidate proof published in commit 8d2d4e15333bbf28a1cdba221d5bef2360c7dac9.

## Phase A — fixed arithmetic, five rational controls and bounded native heads

Question: does the determinant-two cut classification give sharp small rational displacements, and can the extremizers' common early head attach to an actual integer minimum in the standalone AOP window?

Fixed row only: n=10456,u=6597. Verify gcd, D>0, 2^1054<3^665, 2^(n+1)<3^(u+1), and all determinant/basis identities with exact integers. Compute the standalone AOP-R2 strict minimum upper ceiling and ordinary grouped-affine minimum lower ceiling; no imported basin.

Scalar control: for each K=1,...,6596 compute N=bit_length(3^K), retaining exactly those N<n for which the complementary power is subunit: 3^(u-K)<2^(n-N). This is 6,596 count tests, NOT a word or trajectory census. Compare the result with the analytic ten pairs (485+1054h,306+665h), h=0,...,9.

Five formal controls only: for h=0,...,4, form the mechanical first-hit prefix with K_h odd positions floor(t log_2 3)=bit_length(3^t)-1, length N_h, then append 1^(u-K_h)0^((n-N_h)-(u-K_h)). Compute the exact prefix maximum R_K, suffix minimum, periodic rational root M_h and displacement E_h from O4.4. Independently compose the full polynomial. Validate each one prescribed native rational profile for exactly n transitions, preserving compact exact checkpoints, minimum/canonical indices and parity/least-period/gcd checks. This is at most 52,280 rational branch updates; no other word is generated and no rational family search is licensed. Preserve roots and displacement as reduced rational numbers and exact even-integer floors. Do not store all rational states.

Integer head test: compare the first 64 source bits of these five fixed words. If identical, test that shared head once; if not, preserve disagreement and test each of the five separately, still at most 320 scalar cylinders. At each length j=0,...,64, compute its exact dyadic entrance residue and the number of integers in the proved minimum interval satisfying m=3 mod4 and 3 not dividing m. Use arithmetic progressions/CRT, not enumeration of the minimum population. Record first empty cylinder, or nonempty at cap. Interval admission is not a target cycle.

For each distinct head, at its last nonempty cylinder immediately before the first empty one, select the smallest at most four allowed integer representatives (or select up to four at j=64 if no empty cylinder occurs). Run precisely 64 ordinary shortcut transitions for these selected starts, at most 20*64=1,280 integer updates; preserve all selected traces, first mismatch with the formal head and first descent. This is a bounded native-local comparison, NOT complete start coverage or a row exclusion. No additional start, longer path or other row is permitted.

## Commands and preservation

Command: python -u probe.py
Environment: available Python 3 standard library only; record exact version at execution. One CPU. Ceiling: 60 seconds, 512 MiB, 1 MiB outputs. Stream progress and preserve logs on exceptions. Exclusive output creation. Files: probe.py, evidence.json, progress.log. run.md is the only preregistration/manifest. A later author checker may verify these same fixed objects and saved traces; do not call that noncoauthor review.

Outcomes: (1) all five positive rational gaps and separated roots validate: retain attained rational counterprofiles and six-case target coverage, without claiming integer cycles; (2) early cylinder miss: isolate the first integer attachment, not universal failure of all first-hit words; (3) cylinder survival: retain actual native shadows and the still-missing suffix/cycle attachment; (4) E_h<=0 or root/parity/check mismatch: preserve failure, correct only affected lemma, no interpretation as a cycle exclusion. No automatic row census, deeper residue, extended word family, installation, paid job, external model, or Lean/Lake execution.
