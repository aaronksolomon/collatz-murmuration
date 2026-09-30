# ORCA8/02 exact single-case prior comparison

Date: 2026-09-30.
Owner: ORCA8.
Source head at preregistration: `c51fa6545d139015a5ef93afca907e4b9b0cea5e`.

## Purpose

Test the earliest O2/O3 activation case ((u,z,H,k)=(27,16,0,1)) against
the exact applicable same-root canonical baseline, without widening the prior
ORCA8/01 census. Candidate O2/O3 remain conditional pending KITE7/06 audit.

## Frozen computation

Command:

    python orca8_02_case.py

Environment: Python standard library only, exact integers and
`fractions.Fraction`; no floating-point decision predicates.

Domain and limits:

- exactly one row: (u=27,z=16,n=43), (D=2^{43}-3^{27}>1);
- exact mechanical root and (Lambda);
- enumerate only (0le hle 8), (1le k<u) for CBR-R20/O2
  root-feedback bands, stopping once domination of the target O2 band is decided;
- evaluate row-only CBR-R29/R33 quantities needed for comparison;
- no histogram enumeration for CBR-R25/R32 unless a concrete histogram is
  forced by the target activation; candidate-dependent CBR-R28 source floors
  are classified by quantifier rather than fabricated;
- no randomization, network access, external models or paid calls.

## Intended evidence

1. exact endpoints of the O2 root-feedback band induced by the activation;
2. exact search for an accepted CBR-R20 band that contains that O2 band;
3. row-only CBR-R29/R33 quantities sufficient to identify any stronger generic
   support consequence;
4. a compact certificate naming the first absorbing prior or, if none is found,
   the surviving O2-only interval requiring histogram/source-dependent comparison.

The calculation is a strongest-prior diagnostic only. It does not establish
O2/O3 soundness before independent review and cannot claim whole-row exclusion
from candidate-dependent priors.


## Outcomes — single-case execution

Executed the preregistered exact checker on the single frozen row. No domain or
limit expansion was used. The comparison stopped once an unconditional canonical
prior strictly dominated the candidate, so no histogram/source-dependent
CBR-R25/R28/R32 enumeration was performed.

Key exact outputs:

- row: (D=1170495537221),
  (Lambda=8796093022208/7625597484987),
  (m_{m mech}=53749761723047/1170495537221);
- candidate (H=0,k=1): (W=2,c=16,kappa=12,G=24);
- candidate O3 root upper:
  (422372496299389/9363964297768approx45.1061626111);
- candidate O2 (b=16) endpoint:
  (22876792454961/549755813888approx41.6126430627), below the
  candidate lower endpoint, so the forbidden band is not ordered;
- old pre-O2 (H=0,k=3): (W=9,c=2,G=18), root upper
  (407121301329415/9363964297768approx43.4774512571);
- CBR-R31.7 exact root ceiling:
  [
  U_{31}=Lambdaleft(rac52+rac{81}{Lambda^9-1}ight)
  approx38.6094357154.
  ]
- exact decision certificate: (U_{31}<39<45<U_{m O3}), and
  (U_{31}<U_{m old}<U_{m O3}).

Conclusion: **named prior domination by CBR-R31.7**. The first O2/O3 activation
has no full-prior novelty even if its pending independent audit accepts it.
The same-chain old (k=3) bound already dominates as a secondary check.

Published checker: [orca8_02_case.py](orca8_02_case.py).
