# KITE13/05 prerecord — full critical-slope 41-window grammar capacity

- Identity: KITE13 active, 2026-10-09 America/Los_Angeles, immutable claim KITE13-20261009-F5T9Q2R7M4J8.
- Problem: improve KITE13/04 finite spectral test without assuming a prime determinant or actual cycle. Height-two binary departure profiles on the mechanical input at slopes p=k/u in the open Farey interval (7/12,24/41), containing the critical p*=log_2(3)-1.
- Analytical premise to verify: 7/12 and 24/41 are Farey neighbors (24*12-7*41=1); for 41-letter floor codings, their open interval has no rational slope with denominator <=41. Thus the order of discontinuity points -tp mod1 (t=0..41) is invariant and the set of 41-letter factors is constant throughout the interval.
- Bounded exact finite certificate: choose p0=179/306 in the interval, enumerate the at most 42 distinct length-41 floor-coded words by sampling rational midpoints between sorted breakpoints {-tp0} (t=0..41); multiply 41 fixed 3x3 integer transition matrices for each. Seek one common small integer vector v>0 with (P_f v)_i >= ceil(sqrt(3^41)) v_i for every enumerated factor f and coordinate i.
- Command/environment: local Python 3 fractions.Fraction for exact floor coding and breakpoints, integer 3x3 matrices; deterministic search v in small box [1,20]^3 normalized first component (or rational feasibility if needed); exact integer comparison; no packages beyond present sympy if already available.
- Limits: 42 factor words, each 41 letters, 3x3 matrices, at most 8000 candidate vectors; no cycle / endpoint or unbounded word enumeration, no network, GPU, installation, or external job. Abort and report negative if no short vector within limit.
- Checkpoints: check exact factor count/duplicate words, ratio/farey proof, min margin and minimizing witness factor(s), small common integer vector. For positive result prove uniform growth of the *path-count grammar* under concatenation; explicitly DO NOT infer one cyclic word with all distinct factors or endpoint.
- Expected outcomes: common cone witness (uniform positive capacity); no common vector in the box (inconclusive for spectral capacity); or failure of language-stability premise (correct explicitly).
- Status: prerecord before computation.

## Results

Pending.
