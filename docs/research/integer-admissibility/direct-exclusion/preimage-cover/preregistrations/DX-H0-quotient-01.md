# H0 exact shared-endpoint quotient

Date: 2026-09-13. Preregistered before launch; authorized local laboratory 04.

Use $(n,u)=(217976794617,137528045312)$ only for exact rational slope/legality.
No huge determinant or mechanical word is constructed. Root-bit refinement
starts from $(q,e)=(0,0)$. For each added root bit $\beta$, put
$v=e+\beta3^q$, append parity $v\bmod2$, update endpoint with $T(v)$, and
test the canonical prefix barrier. Merge equal $(q,e)$, retaining root count
and two distinct low-root representatives when present.

Depths 0 through 32, with a 250000-state layer ceiling, 4000000 transition
ceiling and 180 seconds globally. These are ceilings, not required targets.
Every complete layer must agree with the independent DX-R6 prefix count.
Record exact counts, multiplicity histogram, all layer states, merge witnesses
and transition deltas; flush at most 512 parents per chunk and every two
seconds; heartbeat every three seconds. A cap leaves the last whole frontier,
processed-parent offset and accepted delta, never a spurious final count.

Controls: exhaustive low-root enumeration in focused tests, including replay
of colliding representatives under common free quotients. Scope: identical
future deadline conditions, not identical periodic return targets.

Launch: `screen -dmS dx-h0-01 /bin/zsh tools/run_dx_history_quotient.zsh`.
Output `working_data/direct_exclusion/DX-H0-01/`, sibling log; operational
manifest `working_data/direct_exclusion/notes/DX-history-summary.md`.
