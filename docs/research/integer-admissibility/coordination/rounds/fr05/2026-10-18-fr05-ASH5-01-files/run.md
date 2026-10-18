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

## Recorded execution and exact outcome (after preregistration)

Execution: Python 3 standard library, bounded arithmetic only; no endpoint
search, simulation, web resources or Lean. Fixed script:

```python
from fractions import Fraction
from math import comb, floor
u = 137528045312
F = Fraction(145893750, 17)
S10 = Fraction(1023, 512)
for ell in (21, 22, 23, 24):
    exception_cap = 1 + 2560 * comb(23, ell-1) + comb(30, ell-1)
    for T in (4_000_000, 20_000_000, 1_000_000_000):
        q = (u-1) // T
        L = F - exception_cap - 90 - 3*524318 - 56*S10*(1+q)
        pairs = (1 + floor(L/1120)) if L > 0 else 0
        print(ell, T, q, L, pairs)
```

The requested 21–24 part yields:

| ell | Exception cap | T=4,000,000: L | T=20,000,000: L | T=1,000,000,000: L |
|---|---:|---:|---:|---:|
| 21 | 34,578,776 | -34181663431/1088 | -30833165509/1088 | -15006389933/544 |
| 22 | 14,954,831 | -12830811271/1088 | -9482313349/1088 | -4330963853/544 |
| 23 | 5,911,806 | -2992000071/1088 | **356497851/1088** | 588441747/544 |
| 24 | 2,038,361 | **1222308089/1088** | 4570806011/1088 | 2695595827/544 |

For the selected positive cases, strict later-weight bounds are respectively
`356497851/1218560` (at least 293 pairs) and
`1222308089/1218560` (at least 1004 pairs).
The ell=23/T=4,000,000 failure was preserved, not silently replaced by an
optimistic short span. ell=21/22 have a cap already exceeding F, even before
any clock/edge deletion. The ell=25 case was deliberately not evaluated
with the two-exception formula because (41,24) is unavailable there;
FR04-R9 gives a distinct adopted high-Q route for 25.

**Disposition:** arithmetic supports the proposed *necessary* shortened
matching with R9 compensation at ell=23/24; it does not prove any
universal occupied-weight upper. Analytic proof, root allowance and scope
are in [ASH5/01](../2026-10-18-fr05-ASH5-01-work.md#ash5-s1--candidate-short-length-exceptional-source-sieve-and-compensated-matching).
Independent semantic review remains pending.
