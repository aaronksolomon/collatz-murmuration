# DX-S2 scale and reconstruction audit 02

Date: 2026-09-12. Authorized continuation of
[S2](../planning/DX-small-lab-02.md). Preregistered before launch.

## Domain and discriminator

Replay the seven S0–S2 calibration rows, then all 348 positive coprime
nearest-upper rows with $100\le n\le1000$ from the completed L0 domain.
Exact row selection uses $n=(3^u).\mathrm{bit\_length}$, retaining $D>1$,
$0<n-u<u$ and $\gcd(n,u)=1$. No sample, fitted threshold or basin bound.

Use the same canonical-prefix family recurrence and interval as S2-01, but
screen the necessarily known root congruence $x\equiv3\pmod4$ from depth zero.
S2-01's counts at depths at least two are unchanged; its earlier root-pinning
flags were conservative ambient-cylinder flags. The replay makes exact
pre-pinning versus post-pinning coverage auditable. Record both cylinder and
effective root modulus, parent candidate count and parent pinning status.

Discriminators: first singleton-root depth, depth at which all remaining
cylinders are pinned, total rejected legal family mass whose parent is not
pinned, first empty depth, and full-length survivors/periodic returns. Record
the actual integer roots and prefixes remaining at the longest survival depth.
Distinguish root reconstruction from enumeration of all legal words.

Expected branch: very large family coverage followed by a thin pinned-root
tail. S2's existing adversarial branch exports root-window size, rejection
depth and missing pre-pinning elimination. Full-length nonreturn survivors
are terminal finite endpoint witnesses, not a failure to audit closure.
Any apparent periodic zero stops for independent audit. Partial/capped rows
export exact unsearched completion mass and the unsatisfied resource bound.

## Resources and outputs

Runner `tools/run_dx_prefix_scale.zsh` launches as
`screen -dmS dx-s2-scale /bin/zsh tools/run_dx_prefix_scale.zsh`.
Each row: at most 2000000 visited nodes, 100000 candidate roots, 2000000
DP cells; entire sequence: 1200 seconds. The DP is allocated per row and
released before its successor. Upper bound $n=1000$ keeps the matrix below
these cell ceilings. Stream every accepted/pruned prefix, every completed
depth, and three-second heartbeat. Preserve partial rows on interruption.

Outputs `working_data/direct_exclusion/DX-S2-scale-02/`, log
`working_data/direct_exclusion/DX-S2-scale-02.log`; shared operational manifest
`working_data/direct_exclusion/notes/DX-small-summary.md`. No new empirical
promotion or program-level document reconciliation.
