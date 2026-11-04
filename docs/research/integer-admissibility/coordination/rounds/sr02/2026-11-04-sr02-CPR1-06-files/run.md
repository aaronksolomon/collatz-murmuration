# SR02 fixed promotion verification

2026-11-04. Baseline `776215545`. Operation: saved-certificate validation and
fixed arithmetic checks within the authorized integration, not a research probe.
Domain: displayed fragment/cap inequalities and exactly four supplied 64-bit
heads at 703,1055,1583,2111. No new native trajectories, parity-word population,
E64 cover reconstruction, A10 replay, or external service. Standard Python
integer/Fraction arithmetic; expected under one second and 100 MB. A failed
identity blocks only the affected promotion and must be disclosed; do not extend
the domain to compensate. Existing SRNP adopted certificates are reused.

Command from repository root:

```sh
uv run python docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-04-sr02-CPR1-06-files/verify_core.py
```

Output: `checks.json` alongside the checker, including exact four-head margins,
all predicates, interpreter and code/input hashes. Its affine endpoint checks
certify native admission by the proved no-denominator-cancellation lemma.
The two 12-integer residue checks only verify displayed rounding constants.

Outcome: PASS,46 fixed checks. Initial local-Python3.9.6 receipt is preserved
as `checks-python39.json`. Independent static reviewer confirmed code and
receipt scope, then requested the repository environment. The identical checker
was rerun with `uv run python`; `checks.json` records Python3.12.16 and the same
46 passing predicates/four head identities. This environment-only replay did
not broaden the domain.

The initial project-environment receipt is retained as
`checks-python312-initial.json`. The checker then received style-only changes
(sorted imports, typed named price function replacing a lambda, formatting).
The final project-environment execution used `.venv/bin/python` after a uv cache
lock prevented the scoped lint invocation; `.venv/bin/ruff check` passes.
`checks.json` is the final receipt; all46 predicates and four head records match
the earlier project-environment receipt exactly. No library code was changed.
