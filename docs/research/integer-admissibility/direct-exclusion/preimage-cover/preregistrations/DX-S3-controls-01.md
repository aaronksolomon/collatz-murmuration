# DX-S3 adversarial cylinder controls 01

Date: 2026-09-12. User-authorized continuation under
[S3](../planning/DX-small-lab-02.md); preregistered before launch.

Rows $(149,94),(485,306),(997,629)$. First replay all 128 original full-domain
uniform controls per row from `DX-L2-uniform-01/rows.csv`. Separately, for each
row select the longest S2-scale-02 accepted prefix with at least 256 legal
completions, breaking ties by lexicographically smallest prefix. If absent,
record non-firing supply and do not substitute another selection. Keep the
chosen prefix, integer-root domain, pinning flag and exact completion count.

Generate 32 independent uniform completions per selected prefix by branch
probabilities proportional to the exact legal continuation counts. Sampling
with replacement; seed $20260912+100000n+i$ for draw $0\le i<32$. Preserve
duplicates and report distinct counts. Total at most 480 controls.

Evaluate shortest canonical-prefix, single-odd-cylinder and residue-aware
capacity rejection for $1\le\ell\le\min(32,n-1)$, with unchanged exact
integer bounds. Root-depth uses the full interval $[A,B]$; local cylinders
use positive-state lower bound one. Full numerator phase is an audit, not a
filter. Preserve every full bridge and rejecting cylinder witness. No whole-
row coverage claim from either control population.

Outcomes: survival exports the full local-feasibility/inter-window compatibility
witness; complete rejection exports shortest witnesses and whether they lie
inside the fixed prefix. Missing supply and partial runs retain exact counters.
Any apparent positive zero stops after durable recording for independent audit.

Runtime ceiling 900 seconds, DP at most 2000000 cells per row. Heartbeats every
three seconds, per-record CSV flush and durable selection events. Runner
`tools/run_dx_cylinder_controls.zsh`, detached session `dx-s3`.
Outputs `working_data/direct_exclusion/DX-S3-01/`, sibling `.log`; shared
manifest `notes/DX-small-summary.md`. Focused tool tests only. No empirical
promotion or strategy reconciliation.
