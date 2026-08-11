# SZA All-Window Gluing And Holonomy Preregistration

Date: 2026-08-09

Status: preregistered active Spike I; no all-window intersection inspected at registration

On input ordinal $19{,}468$ of the $(27,17)$ CRT/amplitude extension, fix the
uncovered entrance $11$. Enumerate every proper two-sided window, expand its
exact `a2` progression below the recorded cap, and intersect the candidate
sets. Record the smallest incompatible family if the intersection is empty.
For every common amplitude, reconstruct every amplitude determined by the
covering windows and record each arc defect, the full rooted circuit holonomy,
their exact integer unit ratio when defined, and gcd with $D$.

An empty intersection is a local gluing rejection. A nonempty intersection
with nonzero normalized holonomy is a local-consistency/global-closure witness.
Zero holonomy is the only surviving exact circuit candidate. This finite
targeted computation makes no theorem claim.

The rank-three companion normalizes every stored local omitted-edge defect by
the dyadic product of its two-window block and verifies `SZA-R11.2` against
the independently composed rooted full-circuit holonomy. It records exact
gcd and additive order for all stored candidates.

## Detached Run

- session: `sza_window_glue_20260809`
- launcher: `tools/run_sza_window_gluing_holonomy_20260809.zsh`
- log: `working_data/sparse_zero_avoidance/sza_window_gluing_holonomy_20260809.log`
- output prefix: `working_data/sparse_zero_avoidance/sza_window_gluing_holonomy_20260809`

Rank-three companion:

- session: `sza_rank3_holonomy_20260809`
- launcher: `tools/run_sza_rank_three_holonomy_20260809.zsh`
- log: `working_data/sparse_zero_avoidance/sza_rank_three_holonomy_20260809.log`
- output prefix: `working_data/sparse_zero_avoidance/sza_rank_three_holonomy_20260809`
