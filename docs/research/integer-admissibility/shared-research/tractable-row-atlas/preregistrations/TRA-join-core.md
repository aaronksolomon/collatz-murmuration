# TRA-Join-Core — Constant-Answer Adversary Audit

Date: 2026-09-06

Status: preregistered; authorized C4 symbolic-compression continuation.

Audit all 23 completed TRA-join-01 initial carriers and their exact query
models, not a selected negative subpanel. A query is admissible when every
nonempty physical answer fiber is proper. Record all admissible splitting
queries. If there are none, every admissible answer is constant on the
initial carrier. Join all those pinned-prefix state assignments.

If that union is consistent and nonrejecting, it certifies that no proper
policy can reject: the physical carrier never changes under admissible
queries, their entire state information is consistent, and any other query
has a nonproper answer. Record that constant-answer core, every excluded
query's nonproper-answer witness and the full union assignment. This is a
reconstruction/non-firing limitation of the declared model, not a cycle.

If an admissible query splits, preserve its partition for a stronger
invariant; if the constant union rejects, preserve its first conflict.
Compare every certificate with the exact game outcome; disagreement is
model-invalid. The full finite DP certificate remains the reference for
uncompressed negative cases. No larger game or new row is launched here.

Inputs: completed `TRA-join-01-cases.jsonl`, `TRA-join-01-outcomes.jsonl`
and checkpoint, hashed before use. Tool: `tools/audit_tra_join.py`;
tests: `tests/test_audit_tra_join.py`; wrapper: `tools/run_tra_join_core.zsh`.
Session: `tra_join_core`; launch:
`screen -dmS tra_join_core /bin/zsh tools/run_tra_join_core.zsh`.
Outputs: `working_data/tractable-row-atlas/TRA-join-core-*`; status through
session, checkpoint and log. No seed. Caps: 30 seconds, 3 GiB RSS, 16 MiB
data; output and progress flush at most 1.5 seconds apart. Preserve partial
cases on signals or caps. Use the existing shared operational manifest.
