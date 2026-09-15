# H5 variable-time certificate cache

Date: 2026-09-13. Preregistered before launch; laboratory 04 H5 extension.

Replay the saved H1-01, H2-01 and H4-01 inputs, each in recorded order.
For each, run fresh all-root and initially screened cohorts; the latter
requires $x\ge2^{71}$ and $3\nmid x$. Deduplicate roots within each cohort.
Verify every recorded itinerary and first lower-barrier failure independently.

At every visited depth $75\le b<F$ query a cache keyed by the actual integer
$T^b(x)$. A stored future with $d$ steps and $c$ odd steps is reusable if
$nq_b-ub<ud-nc$ and $b+d\le n$. Store only independently verified suffixes
of earlier roots, after scoring the current root. Each entry retains the
greatest threshold encountered, its length, source root and source depth.
The common large-row horizon leaves all tested certificate lengths in scope.

Ceilings: 200000 cached integer states, deterministic FIFO eviction on new
insertion, 180 seconds globally. A ceiling-induced eviction is a bounded-cache
outcome, not an invalid proof or exhaustive no-coalescence claim. New stronger
certificates replace old entries without resetting their FIFO position.

Persist every accepted input before replay, each root's first reusable
certificate and allowance margin, independent tail length $F-75$, and the
suffix work a lookup could skip. This is shadow scoring: independent replay
is still performed to audit soundness, so savings are not runtime benchmarks.
No skipped prefix-generation/pinning cost is credited. Summary separates
duplicates, screening, cache hits, evictions, and unresolved inputs.
Flush each row, progress every 256 inputs, three-second heartbeat. All branches
map to H5 in the local plan; stop on any replay/certificate discrepancy.

Launch: `screen -dmS dx-h5-01 /bin/zsh tools/run_dx_tail_reuse.zsh`.
Output `working_data/direct_exclusion/DX-H5-01/`, sibling log, shared manifest.

Execution repair before mathematical scoring: attempt 01 stopped on its first
output row because input-file `source` and witness-root `source` collided in
the output schema. Rename the latter `witness_root`; a full-cohort regression
test covers emission and deduplication. Preserve attempt 01; unchanged panel,
order and ceilings rerun as session `dx-h5-02`, output `DX-H5-02/` and sibling
log, using the same runner. No mathematical inference uses attempt 01.
