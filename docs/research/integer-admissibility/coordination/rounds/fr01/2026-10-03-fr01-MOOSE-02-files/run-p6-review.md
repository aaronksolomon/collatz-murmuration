# FR01 MOOSE/02 independent review run — OKAPI-P6

- **Preregistered:** 2026-10-03 09:21 -0700
- **Owner/reviewer:** MOOSE, non-coauthor of OKAPI-P6.
- **Review target:** OKAPI/01 Entry 12, carrier P6-R and target-only P6-Z, including the fixed `{11,12}` block-coverage panel.
- **Exact arithmetic:** verify `B_R^7>2` and `B_Z^6>2` using the published outward bounds `delta_+`, `m_+`, reviewed D2 support floor, and rational arithmetic.
- **Coverage:** for `F_h={s:[sz]_u<=floor(u/h)}`, `h in {7,6}`, compute exact min/max overlap of the `W` translated cyclic residue intervals for `W in {11,12}` by endpoint sweep. Do not enumerate the frontier phase set. Record one avoiding residue for each failing 11-panel.
- **Limits:** 4 coverage panels, at most 24 interval endpoints each; constant-size exact integers/Fractions; Python standard library only; no network/dependencies; no search outside the preregistered `{h,W}` panel.
- **Evidence rule:** acceptance requires both arithmetic inequalities and exact 12-block coverage, with an 11-block gap as the sharp-panel control. Semantic transfer to defect coefficients is reviewed separately from these calculations.
- **Artifacts:** source `code/review_okapi_p6.py`; result under `results/`.

## Outcome

- PASS: exact rational checks give `B_R^7>2` and `B_Z^6>2`.
- PASS: every 12-phase block meets both `F_7` and `F_6`; minimum overlap is 1.
- Sharp fixed-panel controls: an 11-phase avoiding block exists for each set.
- Independent avoiding residues match the author evidence: `87066549035` for `F_7`, `90341026304` for `F_6`.
- Exact panel output: [results/moose-p6-review.json](results/moose-p6-review.json).
- Semantic disposition recorded in MOOSE/02: P6-R accepted at R1/R2 carrier scope; P6-Z accepted only at its genuine-target scope.
