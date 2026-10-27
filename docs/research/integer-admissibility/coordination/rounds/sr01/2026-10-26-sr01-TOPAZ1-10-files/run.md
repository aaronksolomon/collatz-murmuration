# TOPAZ1/10 — Finite convention and cylinder-identity checks

Owner: TOPAZ1. Date: 2026-10-26 America/Los_Angeles. Preregistered before execution.
Authority: maintainer's explicit resume; source work blob8f15b5c831eb0e7bf80a6a6d43966ca9b1f99ab2; successor direction0508c5412d0bda4bd517adfcbdc425a4b1afc900 and selective intakecfb95139cb9cf556be89939ece47bd599007cbed.

## Question, exact inputs, and what is not tested

Check the orientation/width convention on the required1<->2 cycle; translate only the already documented SR head110110110101101101011 at the fixed941051 entrance; check finite instances of S10.3's bounded cylinder-mass compatibility and S10.4's six-class inverse selector. These are explanatory arithmetic checks, not independent proof of any infinite-address assertion.

Finite domain:
- Exactly the two words10 and01, each retained at width2. Check finite chi by its one-position sum against chronological affine composition, and the periodic geometric value. Also check the deliberately wrong trimmed width1 control.
- Exactly the old SR head at lengths20 and21. Compute affine constants, odd counts, reverse addresses, entrance classes modulo2^L, and the affine endpoint from941051. Compare the existing published20-step endpoint1430840 and wrong formal21-step value4292521/2; use its even parity to check the already known actual successor715420. No native path enumeration or unknown continuation is generated.
- For cylinder levels0..8, all511 cylinders only, evaluate f_N(a)=chi(a)-N*3^popcount(a)/2^(N+2), mu=2^(-N)f_N. Check denominator prime to3 and valuation>=0. For all255 parent cylinders at levels0..7 check exact two-child additivity. Check the finite-address consecutive-difference identity for a in{0,1,2} at six levels each,18 identities. No sampled convergence is advertised as an infinite proof.
- Check the inverse exponent table on residues1,2,4,5,7,8 and the corresponding r+9 representatives,12 scalar examples, using the special x=1 exponent4. Record integral positive3-unit images and strict increase. The uniform table/inequality proof, not these samples, supports the claimed arbitrary length construction. No inverse trajectory or new target row is generated.

## Execution limits and preservation

Command: python -I -S -u check_siegel.py
Standard library only, one process,10-second process ceiling, no installation/network.
At most511 cylinder evaluations,255 parent checks,18 finite-difference checks,12 inverse-selector scalar examples,45 finite-word bit updates and fixed modular/fraction operations. Less than100KB output. Zero full target words, integer orbit starts, rational trajectories, branch/height/horizon census or Fourier arrays. Do not extend a failing case or change the head/root.

Source and receipt are preserved as check_siegel.py and finite-checks.json; stdout/stderr and source SHA-256 are retained. Outputs use exclusive creation. PASS verifies only these finite identities. FAIL preserves exact failing assertion and stops dependent numerical claims. A code failure is not mathematical evidence against the analytic construction. No separate numerical rerun is selected here; noncoauthor proof review belongs to QUARTZ, not this author check.

## Publication correction (not a research run)

Commitb1c0bddadf9f5909fddd77fa1a92421d004c6927 accidentally transcribed TOPAZ's own immutable claim token while updating its status. Commit563e32cac9996303ef2c0eb7c8f63374e30c8339 immediately restored the original4ffd90b4-a004-4014-8e12-3a9b453ea5e6. This was not a new claim or identity. The error and repair remain in Git history; peer tokens/first links were unchanged. Future final verification must inspect the original token and owned publication paths.

Status: preregistered, no research execution at publication.

## Appended outcome — one successful execution

The declared command executed once, exit0, empty stderr, internal elapsed0.006518928seconds. Receipt statusPASS_FINITE_SIEGEL_IDENTITY_CHECKS. Counters are exactly511 cylinder masses,255 parent checks,18 finite differences,12 inverse scalar examples and45 finite-word bit updates. Zero generated native transitions, inverse trajectories, full target words, Fourier arrays or additional roots. No failed research run, rerun, overrun or scope enlargement.

Executed source check_siegel.py:6399bytes, Git blob063ff61792cfca82bfe492b4ca77d842c897d70b, SHA2560e2ff917aaedc06f457c2ab092b6c3d88eec4fc1488c32b951cff724fdf4298f. Remote source blob was read back and matches the executed bytes.
Receipt finite-checks.json:3225bytes, Git blobd42330175e7d832b0b62a59419bc8e3fb88617ce, SHA2562fd2ed81ccdf933b6192f8b0907b0c25694606ac04e3db38f3992090ec4ae745. The original stdout is byte-identical; stderr is the empty file. Original code/output/logs are retained in the delivered bundle; repository source and receipt suffice to reproduce in a fresh directory.

Outcome: fixed-width conventions and the known SR parity obstruction agree exactly; all declared finite measure identities and selector examples pass. Infinite continuity/derivative, irrationality and spectral-distance claims remain mathematical proof obligations, not verified by these samples. See final-addendum.md for the quantitative proof, noncoauthor review of QUARTZ's row-selective lift, and precise final review scope.
