# CHERT1/03 — finite verification record

## Preregistration: one-bit primitive repair and phase boundaries

Recorded before execution, 2026-11-23 America/Los_Angeles.

- **Mechanism:** work section3 uses the full root and residue plus a common
  prefix and suffix of actual half-words. Vulnerable finite details are
  phase orientation, divisibility, the intermediate/root maximum,
  primitivity and coalescence.
- **Population:** for each integer k from2 through9, enumerate all binary
  U of length k and each zero bit j. Form V by changing only that bit to1.
  Retain exactly 1/3 < 3**(2*a+1)/2**(2*k) < 1, where a=weight(U).
  Inspect every physical rotation of UV, with its least positive native
  entrance A and the lift A+2**(2*k). Do not search other rows, arbitrary
  trajectories or incoming ancestors.
- **Exact discriminator:** compute the composed integer affine numerator,
  full root as a rational and native residue modulo2**(2*k); reproduce
  the full prescribed native word at both entrances. Check primitivity,
  half-word Hamming distance, exact prefix valuation, suffix divisibility
  and the rational intermediate/root maximum inequality. Test the finite
  location-specific root-share bound when its rational right-hand side
  is below1. Treat coalescence separately and verify its exact orientation.
  Do not use floating-point exponentials as proof tests.
- **Named controls:** retain the existing108-to107 and41-to40 words,
  pure-square76-to26 comparison, and analytic periodic controls
  W_r=00(01)**(2*r-1), x=8 for r in{2,3,5}. Record complete states,
  parity words, exact roots, gaps and failed hypotheses. These are fixed
  scope controls, not an expansion of the enumerated population.
- **Limits:** at most1000 unrotated repairs,20000 phase observations,
  40000 native entrances and1000000 shortcut steps;20seconds wall time,
  256MiB memory, standard-library Python only. Abort and retain partial
  results if a limit is reached. No package install, external model,
  basin census, open inverse tree or expanded retry.
- **Command:** python -u check_one_bit.py in this directory, detached child
  with a20-second parent watcher. Stream progress after each k to
  one_bit.log; persist one_bit.json with exact counts, rational maxima,
  every named control and complete/partial status. Retain the exact code.
- **Interpretation:** failure identifies the first incorrect finite
  identity or scope and pauses only its dependent claim. Success checks
  this finite calibration; it proves no universal onset or carrier
  exclusion and adds no new correction charge.

No research computation has run at this initial preregistration.

## Outcome

The registered run completed without a failed assertion or ceiling:
582 repairs,9924 phase observations,19848 native entrances and345958
shortcut steps including the six named controls. The phase observations
retain duplicate presentations rather than silently deduplicating words.
The rational local bound was below one in18282 observations; four
observations were quarter-aligned. The smallest retained gap was the
already reviewed108-to107 witness,64/351. There was no coalescent member
in the retained finite sector; the named periodic controls retain that
branch outside the sector.

Python3.12.14; elapsed0.832seconds; maximum RSS10368KiB. Files:
check_one_bit.py, one_bit.json, one_bit.log. Every named control includes
its complete parity word, states, exact root/gap and survival/distinctness
disposition. The41-to40 word has half-Hamming distance17. The work's
universal theorem is analytic; these finite outcomes establish no onset
or wider coverage. No run remains partial or active.
