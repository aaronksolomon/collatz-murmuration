# FIR04/10 preregistration — CHNEAR semantic arithmetic audit and HG20/near-pair conjunction

Date: 2026-10-12 America/Los_Angeles. Identity FIR04 (existing claim). This is a bounded mathematical certificate, not numerical discovery search.

## Inputs

- WILLOW04/06 CHNEAR/r1, blob `8e0a15fe6b554521723a05a60343ea67e4e1083a`; all-length CN.1–3/7/10 and captured CN.8–9.
- Adopted FR03-R6 (original selected weight and clock-prefix loss), FIR04/04 HG-spectrum with rigorous `s>=1920000 -> Gamma>=20`, derived from reviewed OAK04-J3.
- Fixed row `u=137528045312`, `F=145893750/17`, and original root/head guards.
- Check exactly the numeric floors, rational margins, matching counts, strictness and literal same-set guard. No full word search or time evolution.

## Reproducible bounded run

Python 3 standard library `fractions.Fraction`, `math.floor`, and integer arithmetic, script `near_pair_audit.py`. For CHNEAR, test original prescribed T values 4_000_000, 300_000, 60_000, 100_000, 20_000, and new T values 21_000 and 25_000 on only the fixed row. Compute floor((u-1)/T), exact lower rational weights, and endpoint-disjoint pair count floor(L/2)+1 for strict lower L. Verify chosen statements and no rounding error.

Resource: <=7 fixed T values and <=4 exact rational weight lower comparisons, no network access, no installations, no Lean/Lake execution. Output `result.txt`, code saved `near_pair_audit.py`.

Falsifiers: a mismatched quotient or constant in CHNEAR source; loss of a source after head (early trim overlap); an improperly doubled count; a nonpositive new Gamma20 near-pair lower; an unproved intersection with ELM's hard union or CIS set. The algebraic premises and semantic same-witness conditions are audited separately; a PASS result certifies arithmetic only.

Run only after this prerecord is visible in main.
