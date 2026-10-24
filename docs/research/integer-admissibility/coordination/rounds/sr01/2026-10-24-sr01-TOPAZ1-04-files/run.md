# TOPAZ1/04 — Fixed rooting controls and exact cut arithmetic

Owner: TOPAZ1; created 2026-10-24 America/Los_Angeles, before execution.
Authorization: explicit maintainer resume under sr01-direct-02.md, blob
0508c5412d0bda4bd517adfcbdc425a4b1afc900. Only row (10456,6597,3859).
Environment: Python 3.13.5, standard library, exact integers; no installation.

## Question and declared family

Does the missing minimum/canonical-root identification have an attained
same-row rational counterprofile, and how many relative canonical cuts remain
possible from a true numerical minimum under complementary-suffix contraction?

Set n=10456, u=6597, D=2^n-3^u. Compute exactly the 6597 cap entries
c_t=floor(nt/u) and d_t=n-ceil((u-t)log_2(3)); the latter uses the bit length
of the exact positive integer 3^(u-t), not floating point. Check their difference
and list every positive difference. These are parameter/word-position inequalities,
not 6597 sampled integer starts. Separately list the proper coefficient-crossing
pairs (j,s) with 0<j-s*log_2(3)<n-u*log_2(3), by exact power comparisons.

Construct exactly three full words, all of this same row:

1. Global mechanical: odd positions c_t.
2. Terminal-contraction-cap word: odd positions d_t.
3. Split control: A followed by B. A has length 4701 and 2966 ones at
   floor(4701*t/2966), 0<=t<2966. B is the fixed grouped string
   1^3631 0^2124, of length5755. Together they have exactly10456 bits and6597 ones.
   The shorter numbers describe two subblocks of this one full-row word, not
   separate trajectory/row studies. Check the fixed inequalities
   2^1054<3^665, 3^2966<2^4701, 3^3631<2^5755 and their determinant identities
   only as needed for the analytic construction.

For each of these three words, evaluate its exact affine numerator and rational
cyclic profile using the common denominator D. Inspect exactly n transitions
and all n physical phases: positivity, native odd-denominator rational parity,
closing equality, minimum phase(s), canonical maximum-walk phase, their exact
numerator difference and the canonical caps after rotation. Check minimum-rooted
odd positions against d_t and record violations of c_t. Compute reduced root
integrality, floor bounds for roots and root differences, and exact comparison
with the full-row mechanical root cap. No integer orbit is generated.

## Analytical discriminator and outcome branches

- ROOT-SEPARATION: the split control's actual numerical minimum is not the
  canonical cut. Preserve the same word/root and exact inequalities proving it;
  this refutes only unqualified rational minimum locking, not an integer theorem.
- LOCKED: that control is rooted canonically at its minimum. Preserve this
  nonfiring result; do not claim that failure of G1 is itself a counterexample.
- RELAXATION: the terminal-cap maximizing word does not attain its formal upper
  endpoint as a numerical minimum. Preserve the minimum/canonical displacement;
  a sound positional relaxation is then not a minimum-attained hull.
- COVERAGE: derive the exact exceptional phase list from necessary suffix slopes;
  identify it as possible cuts, not assert their realization in an integer cycle.
- INVALID: any failed recurrence, parity, prescribed count, cap construction or
  sign check stops dependent interpretation and preserves a failure receipt.

## Limits, evidence and commands

One producer run: `python -u rooting_probe.py`, from this directory.
Wall ceiling60 seconds (process timeout), one CPU, <=3*10456 rational transitions,
6597 cap entries and <=6597 fixed coefficient comparisons, <=2MB saved output.
No family enlargement, random search, full integer-minimum census, new parameter
row, higher-residue optimization, external job or Lean/Lake execution.

Preserve producer source, each full binary word and its exact root numerator in
hexadecimal, per-word summaries, phase-numerator streaming SHA-256 and fixed
cut lists in `rooting-evidence.json`; stdout progress/failure in `rooting.log`.
Reconstruction from the preserved word and root reproduces all phases; avoid
saving the redundant 30MB phase array. Integer/rational calculations and explicit
inequalities, not decimal approximations, decide every predicate.

A separate validation pass may read only these three declared saved words,
recompute the affine constant by the odd-position sum and check phase minima
by backward recurrence, crosschecking the producer's cap arrays and summary.
Command: `python -u verify_rooting.py`, same60-second/2MB limits and no new words.
This is a differently implemented **author cross-check**, NOT an independent
noncoauthor review. Preserve its receipt; seek peer semantic review separately.

Status: preregistered; no producer or validator has yet executed.
