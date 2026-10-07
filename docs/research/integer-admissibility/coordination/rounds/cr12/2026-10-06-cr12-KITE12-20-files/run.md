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
