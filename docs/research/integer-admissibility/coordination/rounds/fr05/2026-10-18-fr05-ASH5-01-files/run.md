# ASH5/01 — preregistered exact rational check

Author: ASH5; 2026-10-18 America/Los_Angeles.
Status: preregistration **before** executing the bounded arithmetic check.
Remit: mathematical confirmation only; no large search and no experimental cycle exclusion.

## Domain and discriminator

Use adopted FR04-C1–C7, R2.1–2.2, R6.1–R6.4 and R9.1–R9.3. Check the
two resonant aggregate reset words (R,G)=(41,24) and (53,31)
on selected lengths ell=21,22,23,24,25 (the (12,7) word cannot occur for
ell>11). Verify per-exception source-weight caps using the existing
word-capture/HWX estimates, then substitute into R6.1 with m=20,
tau=524318, and T in {4,000,000; 20,000,000; 1,000,000,000}.

Predictions to challenge: ell23 at T=20,000,000 and ell24 at T=4,000,000
should preserve strictly positive post-exception R6 mass, despite potential
failure at ell22. Determine exact rational L and floor-based pair counts.
A failure is recorded as scope falsification, not repaired by an expanded panel.

## Bounded command and environment

Python 3 standard library `fractions.Fraction`, `math.comb`; 5 lengths
times 3 preset spans, no external/network input. Formula constants:
u=137528045312; F=145893750/17; S10=1023/512.
For ell<=24 the (41,24) word multiplicity is C(23,ell-1);
the (53,31) multiplicity is C(30,ell-1).
Use conservative exception bound
`E_ell=1+2560*C(23,ell-1)+C(30,ell-1)`, where the added unit
covers the possible canonical root in the HWX weighted source capacity.
For ell25 the (41,24) exception is unavailable, and this formula is
not used to claim a result there.

Set `L=F-E_ell-90-3*524318-
56*(1023/512)*(1+floor((u-1)/T))`.
Print exact rational L and floor( L/1120 ) for each prescribed pair.
This is an arithmetic validation of a proposed analytic reduction, not a
certificate of original-source inclusion or of any occupancy upper.

## Outcome policy

If L>0, propose a new **conditional necessity**: remove exceptional sources
from the same original selection before applying R6; derive one same-height/
cell/ordinal-parity matching and R9's opposite-sign connector compensation.
Do not claim exclusion or additive weight across lengths. If L<=0, retain
the exact failure and test a logically different bound before expanding
finite checks. Require independent mathematical review of root treatment,
source-height cap, exception classification and matching reuse.
