# Histogram ceiling audit 01

Date: 2026-09-14. Status: preregistered before launch.
Authorization: user requested creation of the geometric-complexity workspace
and starting the local investigation. Owner: this workspace.
[Direction](../directions/GC-directions-01.md), node G0.

## Predicate and branches

For each canonical legal bridge compare the same DX-R4 cylinder-group Hall
test with ceilings from DX-R7, GC-R1 and the diagnostic exact rational
profile, respectively:
```math
\lfloor2^{L_t}X_t^{\mathrm{odd}}(0)\rfloor,\qquad
\lfloor2^{L_t}\overline Y_t(c)\rfloor,\qquad
\lfloor X_t^{\mathrm{odd}}(L)\rfloor.
```
At each declared depth, group odd starts with the same physical block and
require enough positive integers in each nested bounded residue domain.
The comparison uses precisely the same domains except for their ceilings.

The exact profile is a reconstruction diagnostic, not a proposed lossy
certificate. Store its full-$D$ numerator separately; phase zero is never
used to select or reject controls. Every apparent zero or failed bound is
persisted and stops the sequence for an independent audit.

| Outcome | Payload | Disposition |
|---|---|---|
| Histogram rejects extra controls, with survivors | Old/new domains and exact witnesses; all survivors | G1, common legal placement of the histogram |
| No incremental rejection | Strongest tightening and least-slack survivor | G1; scoped non-firing at these depths |
| All baseline survivors reject | Exact finite/sample scope, certificates and histogram multiplicities | G2, class inequality and coverage |
| Mechanical baseline is empty | Earlier depths and first empty baseline | No incremental-power claim for that stratum |
| Histogram survives but exact-profile ceiling rejects | Bridge, histogram and the strict capacity gap | G1 must distinguish losses from relaxing placement |
| Exact-profile ceiling also survives | Full simultaneous marginal integer domains | G1b: determine the first independently required transition relation absent from these marginal domains; refinement of the ceiling alone cannot reject this specimen |
| Time/resource cap | Last candidate, accepted rows, summaries and counters | Partial evidence only; any extension needs an updated resource declaration |
| Formula/cardinality/monotonicity failure | Exact failing candidate and checkpoint | Audit and repair before further phases |

Expected outcome, recorded in advance: incremental rejection with survivors
on at least one declared row/depth. The exhaustive census also counts
histogram multiplicities, distinguishing an informative coarse statistic
from singleton histogram classes; this does not audit the combined transcript.

## Domain and exact run

Adversarial controls first, on
```math
(n,u)\in\{(27,17),(100,63),(149,94),(485,306),(997,629)\}.
```
Per row: 128 independently seeded uniform weak-composition draws rerooted
canonically; 16 draws at each height cap $1,2,4,8,16$ using the existing
biased legal-walk sampler; the mechanical bridge; and six deterministic
capped maximal bridges with caps $1,2,4,8,16,z$. This gives 215 accepted
draws per row; repetitions are retained and counted as draws.
Seed $20260914$; exact per-candidate seed recorded in the CSV and event stream.
These are controls, not zero samples or a population exclusion estimate.

Then enumerate all legal bridges on $(13,8),(18,11),(22,13)$, with expected
cardinalities $99,1768,22610$, respectively. Total planned records:
$1075+24477=25552$. Cylinder depths $\ell\in\{4,8,12,16,20\}$ with $\ell<n$.
No basin floor or external finite-basin verification is used.

Report both the whole panel and the subset surviving the previous
scalar/global-factor/localized-factor tests. Store support, components,
height, rise, change count, exact dyadic occupancy, histogram, all ceilings,
exact tightening ratios, per-depth pass flags and first Hall witnesses.
Summary columns give row, frame, depth, domain size and three survivor counts.

Launch from repository root:
```bash
screen -dmS gc-histogram-01 /bin/zsh tools/run_gc_histogram.zsh
```
Runtime ceiling 600 seconds; $n\le1000$, at most 30000 enumerated bridges per
row, declared sample counts as above. Kernel preparation checks every 32
phases and the common heartbeat flushes every three seconds. Candidate-start
events preserve the next input; accepted CSV records flush individually.
Kernel, ceiling, recurrence, monotonicity and exhaustive-count audits are
exact integer/rational checks.

Outputs: `working_data/geometric_complexity/GC-histogram-01/rows.csv`,
`summary.csv` and `events.jsonl`; log at
`working_data/geometric_complexity/GC-histogram-01.log`.
Single [operational manifest](../../../../../../working_data/geometric_complexity/notes/GC-summary.md).
Status checks: `screen -ls` and
`tail -5 working_data/geometric_complexity/GC-histogram-01.log`.
