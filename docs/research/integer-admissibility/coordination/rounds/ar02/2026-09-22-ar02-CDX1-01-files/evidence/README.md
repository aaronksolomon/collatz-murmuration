# Collatz IA: direct parent-head exclusion

Date: 2026-09-22

Read `research-return.md` for the theorem, exact scope, proof, verification
record, and distinction between parent exclusion and descendant rejection.
This is a locally checked research return, not a canonical repository promotion.
No repository files were changed.

## Main verified finite obligation

Every integer

    x = 71106568281083 + i * 2^48,  0 <= i < 2^27

has a shortcut-Collatz prefix of length N <= 482 with

    65 * OddCount_x(N) - 41 * N <= 0.

Combining this exhaustive certificate with the project's TRA-HC assumptions,
TRA-S113 reference head, and TRA-S127 canonical prefix inequality excludes
PrefDown_17 and yields r <= 30 and FirstShift <= 46. This does not exclude all
parents in the row; the earlier-support classes are not covered.

## Reproduce the complete 134,217,728-root check

Requires a C++17 compiler supporting unsigned 128-bit integers (for example,
GCC or Clang). There are no external library dependencies. This is an
exhaustive computation, not a random sample. Explicit arithmetic overflow
checks cause failure rather than wrapping.

    g++ -O3 -std=c++17 verify_head48.cpp -o verify_head48
    ./verify_head48 > reproduced-direct.txt
    ./verify_head48 affine > reproduced-affine.txt

Both modes must print PASS and exit with status 0. Compare their outputs with
`head48-direct.txt` and `head48-affine.txt`. The only difference between those
supplied execution logs is the mode label. Each run verifies complete root
coverage and a rejection for every root. Direct mode starts at each root;
affine mode initializes after the independently calculated common head.
Both share the subsequent shortcut-step implementation.

## Independent arbitrary-precision checks

Python 3.9 or later, standard library only:

    python verify_small.py > reproduced-B59.txt
    python verify_small.py --exact-shift 67 > reproduced-s67.txt
    python verify_small.py --exact-shift 65 > reproduced-s65.txt

The default checks the complete common 59-bit subpanel of 65,536 roots. The
other commands check exact first-mismatch classes, not common-head panels.
The supplied Python logs agree with the matching C++ subpanel summary and
with the separately generated exact-shift witnesses.

## Contents and provenance

- research-return.md: analytic reduction, finite result, new frontier lemma,
  admitted-trial count, and ACK of concurrent coordination return 07.
- verify_head48.cpp: complete exact-integer finite-obligation verifier.
- head48-direct.txt / head48-affine.txt: complete verification summaries and
  rejection-depth histograms from the two full runs.
- verify_small.py and python-*.txt: independently implemented arbitrary-
  precision checks and their execution outputs.
- prefix-B*.json: summaries/histograms for the completed nested common-head
  panels. These are supplemental data, not individual per-root witnesses.
- heads-s65.json / heads-s67.json: individual first-rejection witnesses for
  the exact-shift thin classes.
- manifest-sha256.json: integrity hashes for the bundled files. Hashes verify
  file identity, not the mathematical correctness of the result.

The source map in the research return gives the exact repository paths.
The newest coordination source inspected was 07 at commit
`eacafc8895c767e161cb88a1d2762f5d01727874`. Its general seam decoder is
acknowledged; the new contribution here is the independent parent-only
finite certificate and its stated consequences. Independent project review
is still appropriate before promotion.
