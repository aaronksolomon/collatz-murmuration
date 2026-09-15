# TRA Window Certificate Check 01

Date: 2026-09-08. Status: preregistered before independent verification.
Authorization: current user continuation; verification of `TRA-window-01`.

Recompute its entire finite domain $5\le n\le4095$, not just saved
survivor rows. Parameterize critical feasibility by prefix weight $A$ rather
than rank, with $2A\le L+1$ and $U=u-A-s=2k+3$. Compare every retained
row/rank context and padding interval with the saved certificate.

Independently enumerate hidden terminal integers
$x\in[1,V]$ in the progression
$x\equiv2^{-N}\rho(H_k^-0^\ell)\pmod{3^U}$.
Recover the entrance from the affine numerator equation, replay actual
steps without importing the original parameter or trajectory functions,
and discard only histories that violate $[1,V]$. Every remaining terminal
must match exactly one original parameter test. Recompute component weight,
window and critical-type predicates in the same declared priority order;
compare full states and dispositions. This is certificate verification,
not a new row panel or forecast.

Source SHA256 pins:

- Rows: `aa45074ab0267ab5aaffa99fbec05d885908870fa807b81313364e0a9fc8c351`.
- Padding contexts: `b95c9fd0985e8830283316c8f954b4ef6727d2c9210ae5dfbeb4556d13eaa25c`.
- Terminal tests: `08050330d02b9ebcd6f9a34e4dd62fd4b4d4a321a6dd6f655fdccb6bd4847477`.

All coverage/replay identities matching discharges finite obligation
TW-DENSE-WINDOW for this explicit family. A discrepancy preserves the first
countercase and blocks any uniform exclusion claim; repair is its successor.
A cap preserves completed row coverage and terminal cursors, with no claim
for the unfinished portion. A new component survivor blocks the exclusion
and exports its exact physical-carrier/properness audit obligation.

Tool `tools/probe_tra_wcheck.py`, wrapper `tools/run_tra_wcheck.zsh`;
exclusive output prefix `TRA-wcheck-01` in `working_data/tractable-row-atlas/`.
Cap 180 seconds, 128 MiB output, 3 GiB RSS and 1000000 terminal checks.
Stream per-length counts, every passing-hidden-window replay and any first
discrepancy, plus events/checkpoints at most 1.5 seconds apart. Pin tool,
preregistration and the shared streaming harness before evaluation.
Launch `screen -dmS tra-wcheck-01 /bin/zsh tools/run_tra_wcheck.zsh`;
status `tail -n 3 working_data/tractable-row-atlas/TRA-wcheck-01.log`.
Use the existing shared operational manifest and one round-level ledger entry.
