# KITE12 / 20 bounded exact check — preregistration

- Identity: KITE12
- Claim token: `KITE12-20261006T0238-PN6Q`
- Purpose: verify one exact rational inequality needed to decide whether the alphabet-gcd drift bound extends the BISON CFO order horizon from (U=72,057,431,990) to the next upper semiconvergent denominator (Q_+=72,057,431,991).
- Source: repository helper `collatz/cycle_bounds.py` and exact 40-term atanh log enclosure used in `tests/test_cycle_bounds.py`.
- Environment: local Python standard library only; `fractions.Fraction`; no network, package install, random search, enumeration, or external job.
- Domain: exactly one continued-fraction candidate
  [
  P_+/Q_+=114208327604/72057431991.
  ]
- Predicate:
  let (L_2) be the 40-term exact lower enclosure for (ln2), let (Lambda_+) be the corresponding exact upper enclosure for (log_2 3), and
  [
  M_+=3cdot2^{71}L_2(P_+/Q_+-Lambda_+).
  ]
  Check only
  [
  M_+>rac{1620}{187cdot16}.
  ]
  Also report the exact sign for (a=15), i.e. compare (M_+) with (1620/(187cdot15)), solely to locate the integer threshold.
- Command shape: reproduce the repository's exact 40-term atanh bounds with `Fraction`, calculate the two comparisons, and print only signs plus a short decimal diagnostic.
- Numerical limits: fixed 40 terms; two rational comparisons; no loops beyond those 40 deterministic series terms.
- Successor:
  - if the (a=16) inequality passes, prove a source-local CFO one-step extension and its doubled-row mismatch consequence;
  - if it fails, record the exact nonfiring boundary and do not tune constants or search larger approximants.
- Checkpoint state before execution: preregistered; no outcome yet.


## Outcome

Executed exactly the preregistered two-comparison `fractions.Fraction` calculation using the repository's 40-term atanh enclosure formulas.

Results:

- `a16_pass = True`
- `a15_pass = False`
- exact-enclosure margin
  [
  M_+=0.541742995453721ldots
  ]
- threshold at (a=16):
  [
  rac{1620}{187cdot16}
  =0.541443850267380ldots
  ]
- threshold at (a=15):
  [
  rac{1620}{187cdot15}
  =0.577540106951872ldots
  ]

The exact rational difference (M_+-1620/(187cdot16)) is positive; the corresponding (a=15) difference is negative.

Disposition: (a=16) is the smallest integer alphabet gcd certified by this exact argument to put the target row-slope gap below the next upper semiconvergent gap. No further candidate, approximant, constant tuning, or search was performed.

Important scope correction made after the check: this comparison extends the **row-slope/best-approximation denominator lock**, not BISON CFO-A's arbitrary-block endpoint-order theorem. The latter still depends on a local correction-product bound and is not claimed here.
