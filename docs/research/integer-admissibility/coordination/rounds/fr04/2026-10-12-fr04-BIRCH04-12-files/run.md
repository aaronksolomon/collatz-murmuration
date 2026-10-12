# BIRCH04/12 — prerecord of exact captured-hard-union finite audit

- **Identity/date:** user-resumed BIRCH04; 2026-10-12 America/Los_Angeles; **not executed at prerecord**.
- **Mathematical target:** independent exact rational verification of the proposed original-selected intersection \(W(\mathcal C_\ell\cap\mathcal H_\ell)>F-1-T_\ell-U_{\ell,7}\), where \(\mathcal C\) is the adopted FR03-R3 complete-word physically captured *nonroot* source set, \(\mathcal H\) the ELM04-B1.8 compulsory two-way branch \(h\le6\) OR incoming54 contains exponent one, for actual selected \(27\le\ell\le44\). Use \(F=145893750/17\), \(U_{\ell,7}=\lfloor80940545457/(62+\ell)\rfloor/128\), and exact adopted \(T_\ell\) FR03-R3.6; \(T=0\) for \(35\le\ell\le44\). Preserve root weight <1 as a separate conservative subtraction. Compute tables for \(26..44\); verify monotonic positive minimum on \(27..44\), sign at 26, exact closed rational 27 minimum.
- **Falsifiers:** nonpositive bound at any ell >=27; wrong imported T list; failure of exact rational monotonocity; invalid use of independent lower bounds instead of subtraction; mistaken scalar captured definition; attempt to infer 26 or <=25 inclusion. The script checks only arithmetic, not semantic proof or original-source coverage.
- **Execution:** one `python3 cap_intersection.py`, Python standard library `fractions.Fraction`, 19 exact entries; no randomization, enumeration of root classes, Collatz orbit simulation, network, dependencies, installations, or external jobs.
- **Artifacts:** this prerecord, matching `cap_intersection.py` and `result.txt`; mathematical proof, source pinning and guarded scope in the owned BIRCH04/12 work file. Preservation of distinct FR03 captured and SPRUCE CIS sets is mandatory.


## Second prerecord — H=9 length-26 complementary branch

- **Time/order:** recorded after first exact H=7 run and **before** second computation. The initial /12 script and results remain immutable. This second check changes only the comparison height threshold to `H=9` on the same original `ell=26` sources.
- **Purpose:** test the exact rational lower `F-1-T_26 - floor(C8/(62+26))/512`, proving positive captured mass in `{h<=8} union {incoming54 contains e=1}` after all-positive high-height (h=9) capacity is subtracted. Cross-check that H=8 gives a nonpositive lower, so a stronger low-height restriction cannot be inferred by this same simple subtraction.
- **Execution:** one `python3 cap_h9.py` with standard-library fractions; just H=7,8,9 at ell=26, exact rational arithmetic and asserted sign. At most three entries, no orbit computation or search.
- **Preserve:** `cap_h9.py`, `h9-result.txt`, source-pinned mathematical implication in BIRCH04/12, no changes to prior scripts/evidence.

## Outcome records (after the corresponding prerecords)

**First bounded run:** `python3 cap_intersection.py` passed all exact Fraction assertions on ell26..44. At H=7, ell26 is nonfiring: -10010998273/2176. For ell27..44, the strict lower is monotone increasing, with minimum **531898411/1088 > 488877** at ell27. Preserved exact code and all 19 rational rows: [cap_intersection.py](cap_intersection.py), [result.txt](result.txt).

**Second bounded run:** `python3 cap_h9.py` passed all three exact Fraction assertions. At ell26 H=7 and H=8 the lower signs are nonpositive; H=9 gives **6864732083/8704 > 788687**. Preserve [cap_h9.py](cap_h9.py), [h9-result.txt](h9-result.txt).

No orbit simulation, proof assistant execution, random samples, parallel compute or unreported external work was used. Both computations audit only arithmetic derived from ELM04-B1.2 and adopted FR03-R3.6; they do not establish new source-covering premises. The substantive analytic proof and root/compulsory-population guards appear in BIRCH04/12; independent semantic review remains open.
