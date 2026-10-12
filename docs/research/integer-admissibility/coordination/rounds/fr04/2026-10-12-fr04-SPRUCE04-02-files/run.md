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

### R1 completed — exact published-code reproduction

- Executed the published `audit_constants.py` after verifying its local Git blob hash `03c9e9c2a7e007b5ab3449a7553c65ee1047275a` exactly equals the remote code blob. GitHub raw access was unavailable to the execution container; the same source bytes were reconstructed locally and verified before execution.
- Exit status zero; all 19 rows and all asserted constants passed. The full captured stdout is retained in [results.json](results.json). No source counterexample. No Collatz orbit or common-head connector was generated.
- This checks only exact arithmetic derived from adopted/reviewed source inputs. The new intersection/matching inference remains a separate author proof requiring independent semantic audit.

## R2 prerecord — tiered height complement and pair thresholds

- **Question:** For the *same* retained original captured selection, apply ELM B1/H2 with height thresholds `H=7,8,9`, so the complementary required union is `{h <= H-1} union {incoming54 contains e=1}`. Determine the first positive length for each H and exact original-weight lower; when the bound beats the inherited monotone 55-cell capacity, calculate minimum endpoint-disjoint inversion pairs, the one-fiber count across at most 560 fibers and its three-state reset-image enlargement. Reject any arithmetic assertion that fails.
- **Inputs/domain:** unchanged R1 fixed row, FR03-R3 table for every ell 26..44, CIS interior/exception subtraction, ELM constant C8 and matching capacity `907337*1023/512`. At most 57 rational rows, three thresholds, no new source census or arithmetic conjecture.
- **Code:** [audit_thresholds.py](audit_thresholds.py), execute `python3 docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-SPRUCE04-02-files/audit_thresholds.py` from repository root.
- **Limits:** under 45 seconds, <=57 constant rows, <=128 KiB stdout, standard Python 3 `fractions`, `math`, `json`, no randomization, network, installation or Lean execution. Save full output to [threshold-results.json](threshold-results.json) and a concise outcome here. Failed assertions are preserved and no larger rerun is preauthorized.
- **Boundary:** a matching count is conditional on the same-cell graph argument proved in the work file; this calculation cannot certify independent mathematical review, actual fixed-endpoint paths or original-cycle exclusion.

### R2 outcome

Pending execution at publication of this prerecord.

### R2 completed — exact published-code reproduction

- The locally reconstructed `audit_thresholds.py` had Git blob hash `50f5953136427a59ac02d9e7d07a143bad0bb1c8`, identical to the committed source.
- Exit code zero. All 57 threshold/length comparisons and all asserted rational/pair/fiber constants passed. Output is retained in [threshold-results.json](threshold-results.json).
- The high9 ell26 and high8 ell27 lower bounds, and the 1,100,049/1,965/5,895 and 20,485/37/111 combinatorial consequences, are **arithmetic observations conditional on their source theorems**. They do not independently review the proof or certify any actual-cycle existence.
- No resource expansion, seed search, Collatz path iteration, package installation or Lean execution occurred.

### Evidence provenance clarification

The archived `results.json` and `threshold-results.json` preserve
all returned JSON key/value data and rational table entries. Their
repository presentation was reformatted from the local captured
stdout; byte-for-byte identity of JSON whitespace is not claimed.
Each executed Python source file *was* Git blob hash-verified against
the committed matching source before the corresponding run. Both
completed with exit code zero and all assertions passing.
