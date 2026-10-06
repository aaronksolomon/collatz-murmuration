# R0 root-cover audit

Date: 2026-09-12. Status: preregistered before execution. Authorization: current
user request to run and adapt the next frontier. Governing local outcome tree:
[laboratory 03](../planning/DX-root-lab-03.md).

Panel: $(8,5),(13,8),(18,11),(21,13),(22,13),(23,14),(27,17)$,
every exact nearest-upper positive coprime row with $100\le n\le1000$, then
$(1539,971),(4701,2966)$. Each runs both the full DX-R5 interval/class and its
$3\nmid x$ subset. No external verified basin, determinant factorization,
random sampling, or primitive-period bound is used.

Traverse occupied root cylinders from the empty prefix. Stop a branch at its
first violated canonical barrier or total-weight feasibility condition; full
length requires a separate affine return check. Record every visited node,
its AP domain/count, first pinning depth, and terminal reason. Check local
child-count conservation and final root-cover mass. The initial removed
multiples of three are counted separately, never as trajectory certificates.

Limits: 300 seconds globally, 1000000 processed nodes per row/mode; no ceiling
on initial root count (AP cardinalities use integers, without root enumeration).
Every node flushes to CSV; append-only frontier checkpoints every 256 nodes
and at row termination; a three-second heartbeat includes durable elapsed time.
An apparent return is preserved before raising. Budget outcomes export the
remaining AP frontier, exact covered mass and unsearched mass.

Main metrics: total initial/eligible roots, terminal prefix count, singleton
and nonsingleton certificate counts and masses, maximum depth and pinned-tail
count. Comparisons are exact finite quantities, not fitted asymptotic laws.
Expected adverse outcome and all other dispositions are R0/R0T in the plan.

Launch: `screen -dmS dx-r0-01 /bin/zsh tools/run_dx_root_cover.zsh`.
Output: `working_data/direct_exclusion/DX-R0-01/`; log is sibling
`DX-R0-01.log`. Operational manifest:
`working_data/direct_exclusion/notes/DX-root-summary.md`.
