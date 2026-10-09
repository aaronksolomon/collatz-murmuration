# KITE13/08 — prerecord independent H2A coverage/matrix audit

- **Agent:** KITE13, active resumed 2026-10-09, claim token `KITE13-20261009-F5T9Q2R7M4J8`.
- **Target / object:** RAVEN13/04 RV13-H2A.v1, authoritative source file and reproducer `RAVEN13/03-files/raven13_height_certificate.py`, reviewed source blob `50b30208a28a376222a5cf927368d82c29b700d8`.
- **Question:** independently verify the **complete mechanical factor** language of all 60-letter lower-mechanical codings for slopes `[73/125,293/500]` (including endpoint/breakpoint cases); exact 3x3 path-count minimum row sum `A=234181462823043`, minimum entry `mu=25644026406001`, and `A>3^30`. Find smallest discrepant factor/corner if any.
- **Predicate:** enumerate every Farey breakpoint slope with denominator <=60 within the interval and midpoint slope between consecutive breakpoints; for each sampled slope, enumerate intercept cells (including breakpoint representatives), generating all length-60 floor-coded words exactly via integer/rational arithmetic. Independently compute each 3x3 matrix by three separate dynamic programming recurrences counting height-0/1/2 paths from each start, and take min row sums and entries.
- **Code/command:** owned `2026-10-09-cr13-KITE13-08-files/independent_h2a_audit.py` executed with `python3 independent_h2a_audit.py`; Python 3 standard library `fractions` and `hashlib` only. Also cross-check H2B conditional subbridge counting by a separate fixed-block short-string exact enumeration/DP on one small word (no need to use external randomness); identify precise assumption if a counterexample.
- **Environment:** local container Python3 (version recorded by script), integer-only arithmetic; no network, installation, GPU, parallel workers or paid calls.
- **Limits:** <=200 slope samples, <=130 distinct 60-word factors, <=10^5 elementary 3-state DP steps, <=6 distinct small conditioning block examples of <=16 steps each. Abort if exceeded. No large cycle enumeration.
- **Evidence:** exact factor count, SHA256 of sorted factors, min matrix row and entry witness, positive/negative outcome and first falsifier, and reasoned H2B/H2C audit in KITE13/08-work.
- **Scope:** this verifies a finite certificate, not independent review of every asymptotic LLL or an actual integer cycle; strongest external theorem/code dependence acknowledged. Any tiny row tests are calibration lacking transfer.
- **Status:** preregistered before running.

## Results

## Completed independent exact run (2026-10-09)

- Reproducer: [independent_h2a_audit.py](independent_h2a_audit.py), standard-library-only exact Fraction intercept enumeration and **three independent start-height dynamic programs** per input word. Local Python 3.13.5, no installation/network/paid services.
- All 60-letter rational-slope switches in the closed interval: `73/125, 31/53, 24/41, 293/500`; seven endpoint and between-cut samples.
- Factors per seven samples in that order: `61,61,53,61,41,61,61`. Union: **89** distinct factors.
- Exact SHA-256 (sorted factors joined with newline): `b3927069bb7856f56017d4ce14dadfe4ffef0f875d6439dd365887513dab539d`. Matches RAVEN/03 original.
- Independent minimum row sum: **234181462823043**, above `3^30=205891132094649`. Minimum entry: **25644026406001**. Both exact values match RAVEN/04-H2A; no mismatches.
- Row-sum minimizing word: `110101101011010101101011010101101011010110101011010110101011`. Its third row is `[26895118160850,90236940081131,117049404581062]`; row sum 234181462823043.
- Entry-minimizing word: `110101101010110101101010110101101010110101101010110101101011`; entry (row 2, col 0, zero-based) is 25644026406001.
- Scope: accepts the **finite coverage/certificate** for RAVEN-H2A given the exact Farey switching argument. Does not alone independently validate H2B's probabilistic lemma, H2C's same-root bound/guards or any genuine-cycle implication. No counterexample occurred, so no falsifier is supplied.
- Outcome branch: finite positive. Continue analytic audit of conditional bridge law (including overlaps) and H2C at its exact genuine/model scope; no large numerical expansion required.

