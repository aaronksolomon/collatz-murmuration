# TRA-Sync-Prefix — Known-Word Window Replay

Date: 2026-09-06. Authorized continuation of the completed TRA-Sync-01
carrier audit; preregistered before execution.

The preceding exact panel has one proper G3 survivor. Its observation
already determines a prefix $Q$ of length $q=m+k<n$. Strengthen the state
test only by the necessary state windows along this **already decoded**
prefix; no hidden suffix or omitted closing edge is observed.

For each surviving progression and every $0\le j\le q$, set
$a_j=|Q_{[0,j)}|_1$, $c_j=\rho(Q_{[0,j)})$ and
$x_j=(3^{a_j}x+c_j)/2^j$. Intersect the base progression with

```math
\max_j\left\lceil\frac{2^j-c_j}{3^{a_j}}\right\rceil
\le x\le
\min_j\left\lfloor\frac{2^jV-c_j}{3^{a_j}}\right\rfloor,
```

using the same universal numerator window $1\le x_j\le V$ as before.
Replay the original integer candidate's full known-prefix trajectory and
the first failing window, if any. Verify the known-prefix bit congruences,
the affine recurrence, and the carrier's existing multiple-phase scope.

- Empty strengthened progression: preserve the exact pullback interval,
  first failing known state and multiple-phase carrier. This is a proper
  decoded-prefix window rejection on that carrier, not full row closure.
- Surviving progression: preserve it and its valid known trajectory;
  export the still-unknown fixed-length, fixed-weight suffix source
  intersection. No additional full-word equation is used as a proper test.
- No input survivor, mismatched source or failed replay: non-firing or
  invalid as appropriate; do not infer new exclusion.

Exact domain: every proper G3 survivor in TRA-Sync-01's complete carrier
JSONL, with no outcome-based subsampling. The standalone prefix-window
identity is documented as `TRA-S5`; this replay is supporting evidence.

Tool `tools/probe_tra_sync_prefix.py`, focused tests of the same stem,
wrapper `tools/run_tra_sync_prefix.zsh`, session `tra_sync_prefix`.
Prefix `working_data/tractable-row-atlas/TRA-sync-prefix`.
Record the input hash; append exact prefix states and final decisions to
JSONL, plus a one-row-per-carrier CSV, log and checkpoint. Stream while
scanning excluded input records. Caps: 30 seconds, 1 GiB RSS, 16 MiB
output. No seed, no source-profile enumeration.
