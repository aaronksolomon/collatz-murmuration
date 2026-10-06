# GC joint-placement audit 02

Date: 2026-09-14. Status: preregistered; user authorized one further local round.
Owner: geometric complexity. Governing nodes:
[G1/G1b](../directions/GC-directions-01.md); imports
[GC-R3–R4](../results/GC-response-results.md).

## Question and expected adverse branch

Does fixing the heights visible in a cylinder, then sharing one residual
histogram across multiple state demands, add rejection? Expected outcome:
partial or zero incremental rejection, with legal placement or integer
transition compatibility still absent. A known bridge supplies each
certificate's data; no aggregate transcript is claimed nonreconstructive.

## Fixed domain and predicates

Reuse the completed G0 CSV without new sampling. Select every structurally
admitted histogram survivor in four strata:
$(100,63,4),(149,94,8),(485,306,12),(997,629,8)$, where the last coordinate
is physical cylinder depth. Expected counts $44,106,114,7$.

At an odd phase $t$, the anchored-window ceiling fixes $L_0$ and all
heights at odd starts inside the forward length-$\ell$ physical window,
including $L_t$. These values are determined by $t,L_t$ and the observed
word; retain their explicit indexed values. Residual rearrangement gives
the marginal ceiling. Compare its Hall audit to the G0 histogram and
floor-exact profile audits.

For each common-cylinder group, sort sites by anchored-window ceiling then
phase. Test every nonempty initial subset. Compare GC-R3.3's integer sum
demand to three common-placement upper bounds: no anchors (relaxation
only, weights fixed from the specimen), root plus tested sites, root plus
the union of tested windows. The latter two fix all physical scale factors.
Preserve first failure and minimum exact slack in each mode, together with
sites, anchors, demand and exact upper bound. Always verify upper bound
against the specimen's rational-state sum.

Reconstruction calibration: enumerate all legal bridges on $(13,8),(18,11)$.
At root phase $0$, depths $2,4,6,8$ below $n$, partition by
(histogram, actual length-$\ell$ prefix). Stream members, then record each
class's legal size, exact maximum root state, conditioned rearrangement
bound, relaxed permutation count and dimension. A nonsingleton class is
local carrier evidence only, not an adaptive-transcript theorem.

## Dispositions fixed before run

| Discriminator | Payload | Successor / scoped conclusion |
|---|---|---|
| Joint sum rejects a marginal survivor | Exact demand, weighted coefficients through sites, anchored data and rational upper bound | G2: derive a class inequality, with separate zero-coverage debt. |
| Only anchored marginals improve | First new marginal witness and joint comparisons | G1: isolate remaining legality constraints absent from permutations. |
| All tests leave survivors, including oracle survivors | Complete retained bridges and exact margins | G1b: integer edge/closing relation is missing; GC-R4 bounds only the tested relaxation. |
| Calibration carrier has multiple legal completions and a gap | Extremizing bridges, legal count, relaxed bound | G1: quantify legal-versus-permutation support gap. |
| Calibration class singleton or bound already exact | Decoder class or extremizing completion | Terminal reconstruction or tightness for this carrier; do not infer a universal barrier. |
| No selected input, timeout, model violation | Exact selection counters/checkpoint/witness | Null or partial outcome; no population claim. Formula/count violations suspend downstream work. |

## Execution and preservation

Input: `working_data/geometric_complexity/GC-histogram-01/rows.csv`.
Output: `working_data/geometric_complexity/GC-joint-02/`, records split
between `rows.csv` (large controls) and `carriers.csv` (calibration classes);
`members.csv` preserves calibration members as generated.
No random seed beyond the retained input seeds. Time ceiling 600 seconds,
3-second stdout/disk heartbeats, accepted rows and witnesses flushed.
Detached session `gc-joint-02` via `tools/run_gc_joint.zsh`.
Command: `.venv/bin/python -m tools.probe_gc_joint --input working_data/geometric_complexity/GC-histogram-01/rows.csv --output working_data/geometric_complexity/GC-joint-02 --seconds 600`.
Operational status and exact counters go in the existing
`working_data/geometric_complexity/notes/GC-summary.md`.

## Conditional continuation — legal envelope

Registered after the first phase and before continuation execution.
The first phase took the declared G1 branch: anchored marginal gain,
no joint incremental rejection, and non-singleton calibration classes with
strict relaxed-versus-legal support gaps. GC-R5 supplies a new exact connector
for the missing legal placement constraints.

Repeat the same 271 controls and identical calibration domains, adding
GC-R5's cyclic anchor-to-position upper caps to every nonempty anchored
support optimization. The unanchored comparison remains unchanged.
No new panel or deeper windows. Heap assignment is exact for this relaxation,
not a solver of the full legal completion problem.

Expected branch: partial or zero gain, with residual legal/prefix gap.
If such a gap survives, preserve the exact legal maximum and capped maximum;
the next question is whether future-anchor lower bounds or adjacent-height
constraints account for it. If all gaps close, preserve the maximizing
completions and conclude equality only on the census. New joint rejection
routes to G2's inequality/coverage debt. Singleton classes remain a
reconstruction branch. Arithmetic failures or timeout have the original
audit/partial dispositions. This is the final compute phase of this round.

Session `gc-envelope-02` via `tools/run_gc_envelope.zsh`.
Same command with `--envelope` and output
`working_data/geometric_complexity/GC-envelope-02`; separate log
`working_data/geometric_complexity/GC-envelope-02.log`, 600-second ceiling.
The `relaxed_count` and `relaxed_dimension` CSV fields continue to describe
the uncapped permutation relaxation only.
