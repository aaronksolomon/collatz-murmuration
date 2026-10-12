# SPRUCE04/02 — preregistered finite exact constant audit

- **Owner and authority:** SPRUCE04, explicitly resumed FR04 research invocation; Python standard library only. This prerecord is committed **before** running any numerical verification.
- **Mathematical source:** adopted FR03-R3.2/R3.6 missed-capture bounds `T_ell`, reviewed SPRUCE04-CIS-r1 one-union interior/excursion bound, reviewed ELM04-B1/H2 all-positive high-height upper, and the reviewed fixed-row 55-cell Bezout/LIS inequality from MAPLE03/09 and SPRUCE04-CIS-M4.
- **Question/falsifier:** Check exact rational inequalities for each integer selected length `ell=26..44`, never presume any particular length occurs. Compute `L_ell=F-991-T_ell-N_ell-floor(C8/(62+ell))/128`; verify the uniform positive lower for 27..44, the stronger bound for 32..44, and that the purported ell26 extension is nonfiring. Check exact `Cmono=907337*1023/512`, integer matching threshold `nu>=20485`, and 560-fiber pigeonhole `>=37`. Any mismatch blocks these claimed constants and requires a corrected scoped statement.
- **Finite domain:** One exact fixed row `u=137528045312,z=80448749305`; the publicly listed FR03-R3 exact values for lengths 26..34, zero for 35..44; exceptional `N_ell=binom(30,31-ell)` only for 26..31; 19 fixed lengths, no source enumeration or search.
- **Code/command:** [audit_constants.py](audit_constants.py), run `python3 docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-SPRUCE04-02-files/audit_constants.py` from repo root.
- **Limits:** 45-second cap; at most 19 table rows, 128 KiB output, 10 MiB useful memory; no random input, network, installation, generator, root census, Collatz path iteration or Lean execution. Environment: standard Python 3 with `fractions`, `math`, `json` only.
- **Evidence:** exact rational fractions and integer thresholds printed to stdout and retained as [results.json](results.json) after execution, plus checker source and this prerecord. A failure prints its assertion and stops with nonzero exit code; preserve partial output. No larger rerun is preauthorized.
- **Scope:** This audit checks the numerical implications of stated, independently reviewed *source* bounds, not their mathematical proofs, the unproved matching's source inclusion, or any attained integer gap. The mathematical work file retains the full proof and independent-review requirement.

## Outcome

Pending execution as of this prerecord.
