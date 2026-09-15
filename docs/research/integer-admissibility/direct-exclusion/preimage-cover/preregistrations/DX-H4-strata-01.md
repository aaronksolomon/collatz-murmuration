# H4 weight-stratified true tails

Date: 2026-09-13. Preregistered before launch; laboratory 04 continuation.

Partition $\mathscr S_{75}$ by exact odd weight $q=48,\ldots,75$.
Compute each population $c_{75,q}$ by the independently checked legal-prefix
recurrence. For each stratum with at most 2000 roots exhaust its ranks;
otherwise draw 2000 independent uniform ranks with replacement. Seed
2026091303. Persist stratum, its population, rank and root before replay.
All fixed H1 horizons and independent screens remain unchanged.

Report each stratum separately; the pooled panel is not uniform. Exact
closure is permitted only for an exhausted stratum. At most 56000 roots,
300 seconds; flush each accepted and completed root, progress every 256,
three-second heartbeat. Partial strata keep exact completed counts and
cannot support exhaustive claims. All branches map to H4 in laboratory 04.

Launch: `screen -dmS dx-h4-01 /bin/zsh tools/run_dx_weight_tails.zsh`.
Output `working_data/direct_exclusion/DX-H4-01/`, sibling log, shared manifest.
