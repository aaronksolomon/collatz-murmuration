# SR01 preparation arithmetic — preregistration and run record

Authority: maintainer, 2026-10-22, requested continued-fraction row comparison
and draft laboratory setup. Class: bounded exact parameter-table calculation,
not an itinerary, basin, word, root or cycle search; no research agents invoked.

Before execution: compute the first eight continued-fraction coefficients of
log_2(3), certified by rational lower/upper atanh-series enclosures; evaluate
only the fixed rows (8,5), (27,17), (46,29), (65,41), (84,53), (149,94),
(233,147), (317,200), (401,253), (485,306). Record exact D, rational Lambda,
raw word/necklace counts and the elementary AOP-R2 minimum-state ceiling.
Decimals are explanatory. No factorization, trajectories or word generation.
Limits: standard library, <10 seconds, <100 MB, ten rows, no automatic extension.

Discriminator: distinguish the next principal upper convergent from intermediate
upper approximants and assess finite-row scale. Positive D licenses the row
side only; no certificate of exclusion or cycle existence follows from this table.
If CF enclosures disagree, fail and preserve evidence; do not infer coefficients.
The comparison does not commission any broader computation.

Run: `screen -dmS sr01-param-20261022 /bin/zsh /private/tmp/sr01-param-run.zsh`.
Persistent stdout/stderr: `working_data/CPR1/sr01-parameters/run.log`.
Code and small exact table: this directory's `parameters.py` and `parameters.json`.
Status before execution: prepared. Completion and counts appended below.

## Completed preparation arithmetic

PASS: eight certified continued-fraction digits and ten declared rows. The first
sandboxed screen attempt exited without creating a process/log; the same bounded
command was then launched with sandbox escalation and completed. No partial
mathematical output from the failed launch exists. Code was scoped Ruff-checked
and formatted afterward; formatting changed no mathematics. No trajectory,
root, word or cycle search occurred, and no research agents were invoked.

Output SHA-256: `5276db29ca8f975aa98c7266e0182d3574dd384dd940511e288140b134496cf6`.
