# R1 exact cyclic window quotient

Date: 2026-09-12. Status: preregistered before execution; authorized local
continuation under [laboratory 03](../planning/DX-root-lab-03.md), R1/R2 branches.

Ordered $(n,u,\ell)$ panel:
$(27,17,8),(27,17,10),(27,17,11),(100,63,12),(100,63,14),
(100,63,16),(149,94,20)$.
The first three check the independent S1 exhaustive single-cylinder counts;
the last is the S4 unmerged closure control. No arithmetic root screen is
added to the previous single-window predicate.

Exact state at physical depth $b$: total ones, final $\ell-1$ bits, initial
$\ell-1$ bits (or the shorter observed head). Retain multiplicity and one
representative prefix. Apply the S4 transition and, at length $n$, every odd
window crossing the seam. Its odd index is $u$ minus the ones in the final
suffix before the seam. Bounds and residues are exactly DX-R4's single-site
relaxation; no Hall demands or cross-factor transition equations enter R1.

Limits: 300 seconds globally; 250000 states per layer, 6000000 attempted
transitions per pair; commit/flush each chunk of at most 1024 parents and
every two seconds, with a three-second heartbeat. Each completed frontier,
accepted delta, rejected representative and unprocessed-parent offset is
durable. Seam processing flushes every 1024 states and preserves its processed
offset if capped. An independent pair continues after state/transition caps.

Report pre/post-seam exact counts, state/path multiplicities, representative
survivors, and root-domain cardinality of retained heads. Rejection of one
representative under a later predicate does not reject its entire merged state.
If a broad pair is capped, R2 may inspect a declared head-conditioned slice:
the lexicographically first final/longest completed-layer head carrying the
largest path multiplicity (ties by integer head). Its count is conditional,
not full-row coverage. A separate preregistration is required for that run.

Launch: `screen -dmS dx-r1-01 /bin/zsh tools/run_dx_cyclic.zsh`.
Output `working_data/direct_exclusion/DX-R1-01/`; sibling log `DX-R1-01.log`.
Manifest: `working_data/direct_exclusion/notes/DX-root-summary.md`.
