# LOP8/14 two-incoming-excursion run

## Preregistration

Authority: continuing the maintainer-authorized bounded fixed-root phase work
while the ten resumed agents research their existing tasks. No paid call,
main E1/E2, new roots, global word search or completed recurrence.

Mathematics: LOP8/14 two-excursion gate, derived by OTTR9 and independently
accepted by IBEX9. CBR-R20.5 and AOP-R13 retain the composed exact incoming
cylinder. Use the same row `(217976794617,137528045312,80448749305)`.

Input: unchanged LOP8/13 `results/roots.jsonl`, SHA256
`0a8bda5921f5c74b1b16b312a94a6940f6c7a52dabc927878a1dae664a1d9ab4`.
Reuse its 30 first-stage rejections without redoing those tests. Extend all
65 retained types at 34 roots. For each nearest pair `(a1,h1)`, enumerate
`1<=a2<=min(85,floor(6u/z)-a1)` and `h2=1,2,3`; first test the combined
canonical height, then the exact composed ternary congruence. The bound
`a1+a2<=10` follows from the retained gap total at most six, not a sampling
choice. Preserve every surviving extended type and per-root first-failure
counters; retain separate roots and original outgoing types.

At most 64 input records and 1755 extension checks; one worker and external
10-second ceiling. Stream/flush every root record. No random seed, dependency
installation, sampled new root or physical-state assignment. A failed input
hash/coverage check stops; no automatic widening or retry of the research run.

Outcome: roots with no extended type reject only for the stated P3 local
model. Survivors are not full fibers, Hall certificates, exact J2 witnesses
or cycles. Compare to the independently proved mod-nine classification;
disagreement is an error to investigate, not evidence of a new phenomenon.

Independent control: reconstruct the valuation word of the two excursions
and evaluate the CBR-R20.5 affine numerator directly, rather than importing
the worker's eliminated congruence. Check suffix heights, extension coverage,
original-type inclusion, mod-nine classification and all summary counts.
These are new-predicate saved-data checks; original scalar/R20/one-excursion
computations are not repeated.

Raw directory: `working_data/LOP8/cr09-two-excursions-20261001/` with
`roots.jsonl`, `summary.json`, `process_status.json`, `run.log`.
Screen: `cr09_lop8_two_excursions`, fresh directory required before log
redirection. Compact output goes to `results/`. Python 3.12.4, standard
library only. Hashes, command, code review and outcome follow below.

## Prelaunch identity and review

OTTR9 derived the local classification; IBEX9 independently accepted its
congruence, necessity/sufficiency and gap-bound scope. LOP8 checked the
elimination and mod-nine arithmetic. OTTR9 separately accepted worker/checker
coverage and preservation. Its counter-label correction is applied: the
checker reports extension candidates, including height-rejected candidates,
not an inflated count of word-congruence evaluations. Explicit-file Ruff
passes after this label-only correction.

Frozen identities:
- `code/two_excursions.py` SHA256 `9aa3afae7c596fd45f28538ac3bf51a0f7fcbc79a04711f5b7114f2963a11bc9`
- `code/verify_two.py` SHA256 `68713fdacfadc142f6a7446fad1976a025b801a780511106a81413dea7e784ec`
- `code/run_guard.py` SHA256 `fa559116363ccca6b636385ddc8a409f4a65f68d86ed71d9b9b7a1b4001e037e`
- `code/launch.sh` SHA256 `dedfe5523fdd9430abcc87312bc4ee7556458516a5fec18c0e62ae6b5d557b99`

Exact launch:

```bash
screen -dmS cr09_lop8_two_excursions /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files/code/launch.sh
```

Status: inspect the registered `process_status.json`, `summary.json` and
`run.log`; preserve partial rows on a cap or nonzero outcome.
