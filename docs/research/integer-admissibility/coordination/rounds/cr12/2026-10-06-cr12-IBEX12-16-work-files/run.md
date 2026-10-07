# IBEX12/16 bounded exact check preregistration

- Identity: IBEX12
- Claim token: IBEX12-20261006T0240-N4Q7
- Round: CR12
- Source head before execution: e880758b8366e84a82680d58910c0881bc8a896d
- Environment: Python 3 standard library only, fractions.Fraction / integer arithmetic.
- Domain: the single reduced next-upper row
  (n0,u0)=(114208327604,72057431991), its doubled row
  (n,u)=2(n0,u0), and the certified lower convergent
  1193652440098/753110839881 from the reviewed CB-R5 continued-fraction prefix.
- Predicate: verify by exact integer arithmetic that the coarse analytic lower
  bound
  L=(10*qL/63)*(3/4)*(b-1)*(99/100)
  exceeds 2^71 + qFR/3, where
  qL=753110839881, b=29906536378, and qFR=137528045312.
- Purpose: if true, then after the analytic derivation in IBEX12/16 the
  one-adjacent-transposition primitive A/B perturbation still has rational-cycle
  floor >2^71. If false, no such accommodation theorem is claimed from this bound.
- Numerical limits: one rational comparison and its exact difference numerator;
  no scan, search, randomness, floating-point decision, installation, external job,
  or expansion beyond this one row.
- Checkpoint: append the exact sign/difference here before citing it in owned work.

- Supplemental exact checks (same single-row derivation): verify
  114208327604*753110839881 - 72057431991*1193652440098 = 6,
  and
  114208327604*137528045312 - 72057431991*217976794617 = 1.
  These establish the two rational gaps used to upper- and lower-bound the
  half-row logarithmic drift; no additional rows are examined.
