# R2 cyclic-survivor capacity audit

Date: 2026-09-12. Status: preregistered before execution. Authorized continuation
of [laboratory 03](../planning/DX-root-lab-03.md), R2.

Population: all 531 stored representative words from completed nonempty R1
quotients: $(27,17,8)$ (270 states), $(27,17,10)$ (28 states),
$(100,63,14)$ (233 states). Deterministic implementation representatives are
not uniform draws; their multiplicities are metadata, not statistical weights.

For each representative, replay the cyclic single-window predicate, apply the
DX-R4 nested-domain capacity predicate through its declared window length,
and retain the exact first failure or passing certificate data. Record raw
phase, full word/bridge, and candidate-root count of the retained head under
the DX-R5 interval. At most one representative is tested per merged state;
its capacity outcome is not transferred to other paths in that state.

Limits: 120 seconds globally, every accepted representative durable before
scoring, three-second heartbeat. Source scan counters checkpoint every 100000
records. No full-row enumeration or new sampling. Expected outcome: capacity
adds some rejection but leaves explicit false-positive words. Such a survivor
exports the precise missing cross-factor transition consistency. If all
representatives reject, retain their witnesses; closure of the untested merged
paths remains unresolved. A failed replay or apparent zero suspends the audit.

Launch: `screen -dmS dx-r2-01 /bin/zsh tools/run_dx_capacity_audit.zsh`.
Output `working_data/direct_exclusion/DX-R2-01/`; sibling `.log`; shared
`working_data/direct_exclusion/notes/DX-root-summary.md` manifest.
