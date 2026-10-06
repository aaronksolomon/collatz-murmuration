# TRA-Evolve-01 — Candidate-Evolution Boundary Control

Date: 2026-09-06

Status: preregistered user-authorized C4 scope audit. This deliberately
enlarges the rejection rules beyond the TRA-S7 pinned-observed-prefix game;
its outcomes must not overwrite that game's declared scope.

Use every 42 state-surviving TRA-root-01 carrier: 29 on $(21,13,8)$ and
13 on $(22,13,9)$, including all 23 proper carriers. Pin the complete source
stream and checkpoint. Each carrier has one necessary integer candidate.
Replay only that integer, not any hidden member word, through at most $n$
applications of $T_0(x)=x/2$ or $T_1(x)=(3x+1)/2$ according to its parity.

Soundness is conditional: a zero word in the carrier would have this root
state by TRA-S6 and therefore this deterministic trajectory. It must stay
in $[1,V]$, have no repeated state before step $n$, use exactly $u$ odd and
$z$ even steps, and return to its initial state at step $n$. At each step,
classify the first failure in this order: row-state window; exhausted odd
or even count; repeated state before $n$; then final closure. Stop at the
first failure. Record all simultaneous failed predicates as well as the
primary classification. A surviving $n$-step cycle is a model-invalid or
exceptional finding requiring full replay and a pause, not silent exclusion.

Check all generated bits lying within the already-observed prefix. Record
whether rejection occurs strictly before $n$ or only after a full lap's
parity itinerary has been generated. The physical observation carrier is
unchanged, but pinned-state deterministic continuation reconstructs a
hypothetical zero itinerary; it is not a new proper-query policy. A
pre-lap rejection refutes extending the restricted game's no-go to this
stronger primitive. A full-lap rejection is a reconstructive control, not
a new uniform analytic exclusion. Preserve all 42 trajectories and counts
by properness and original row; do not select only fast failures.

Tool: `tools/probe_tra_evolve.py`; tests: `tests/test_probe_tra_evolve.py`;
wrapper: `tools/run_tra_evolve.zsh`; session: `tra_evolve_01`.
Launch: `screen -dmS tra_evolve_01 /bin/zsh tools/run_tra_evolve.zsh`.
Output prefix: `working_data/tractable-row-atlas/TRA-evolve-01`.
Caps: 30 seconds, 3 GiB RSS, 16 MiB data. No seed. Pin inputs, exclusive-
create outputs and stream accepted trajectories, counters and progress
with a 1.5-second flush interval. Preserve partial data on signals/caps.
Use the existing shared operational manifest and finite report.
