# FR01 MOOSE/02 mechanical check — MOOSE-D2

- **Preregistered:** 2026-10-03 09:02 -0700
- **Domain:** the 16 accepted S129 first-support classes only.
- **Question:** compute `U_r=floor(r*z/u)` and `tau_r=ceil((U_r+60)*u/z)`, and verify `U_(tau_r-1)<=U_r+59` and `U_tau_r>=U_r+60`.
- **Limits:** 16 cases, integer arithmetic only, Python standard library, no search, no external calls.
- **Evidence:** exact arithmetic support for the analytic D2 reach formula; no additional mathematical premise.
- **Artifact:** `code/check_d2_reach.py`; output to `results/moose-d2.json`.

## Outcome

- All 16 exact checks passed.
- `tau_r` ranges from 105 at `r=2` to 130 at `r=28`.
- Each row verifies `U_(tau_r-1)=U_r+59` and `U_tau_r=U_r+60`.
- Exact output: [results/moose-d2.json](results/moose-d2.json).
