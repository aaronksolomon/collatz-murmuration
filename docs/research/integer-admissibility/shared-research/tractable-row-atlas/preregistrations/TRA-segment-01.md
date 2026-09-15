# Cyclic Segment Allowances 01

Date: 2026-09-10. Preregistered before population evaluation.
Authorization: user requests the logical compute sequence with contained
theory connectors. Governing local branches: work 02, Entry 17.

## Predicate And Preflight Correction

For segment length $N$ and weight $U$ use the exact rational
$S(N,U)=2^{-N}\prod_{j=1}^U(3-1/(2j+1))$.
For each word, maximize over all cyclic starts and $1\le N\le n$.
Record the first maximizing segment, exact maximum, and strict threshold
passes at $H=1,2,3,5,17$. These are hypothetical negative terminal upper
bounds, not positive candidate values or actual terminal interfaces.

The strengthened bound has $S(1,1)=4/3>1$. Thus Entry 17's possible
failure at allowance one cannot occur on these positive-weight rows.
This is an analytic non-firing control, not a successful necessity probe.
The meaningful outputs are the exact minimum allowance and its distribution,
especially failures at $H=2$ and above. Expected adverse branch: small
worst-case allowances, including inside admissible coarse survivors.

A nonrepeating actual magnitude path cannot depart from one and has
distinct odd departures. Their increasing order is bounded below by
$3,5,\ldots,2U+1$, proving $y_N/y_0\ge S(N,U)$. This dominates the
TRA-S89 cutoff bound by ordering the departure factors: the cutoff
relaxation additionally pays for magnitude one and replaces larger
factors by its floor. No actual negative model or terminal upper bound
is inferred from the composition score.

## Exact Population And Controls

Use all 9690 and 22610 saved canonical necklaces on $(n,u)=(21,13)$
and $(22,13)$, respectively. Read `TRA-root-01-necklaces.jsonl`.
Join all profiles in surviving children of admissible parents from
`TRA-couple-01-cases.csv` and `TRA-couple-01-children.jsonl`.
Exclude descendants of the inadmissible parent. Expect 40 surviving
children; audit their properness and complete profile join.
This subgroup is a physical observation survivor, not a zero population.

Check source counts, unique words, composition, canonical prefix inequality,
every maximizing segment, and independent rational maximum replay on
profiles congruent to one modulo 997 and all group extrema. Unit controls
include rotation invariance and direct-versus-ranked enumeration.
Record source/tool/preregistration hashes before scanning.

## Branches

- Failure at one: identity/model discrepancy, since the odd-bit control
  proves impossibility; preserve witness and stop.
- Small minimum allowance: preserve exact maximizing coverage and all
  minimizers in raw rows; next local theory asks whether balanced or
  bounded-discrepancy words give a uniform small-allowance counterfamily.
  Restrict any conclusion to this composition gate; survivor membership
  and hypothetical-zero membership are separate.
- Large allowances throughout: preserve the smallest margins; next debt is
  an actual negative representation with terminal bounds below those margins.
- Survivor-only difference: retain the exact subgroup and ambient controls;
  no statistical zero-selectivity claim.
- Empty/missing join, incomplete source or failed replay: retain completed
  records/cursor and repair before a survivor or exhaustive assertion.

No automatic larger census. A proved counterfamily would close only the
declared unrestricted segment-gate claim. A non-firing interface exports
the missing magnitude/model premise, not a general method limit.

## Operations

Tool `tools/probe_tra_segment.py`; wrapper `tools/run_tra_segment.zsh`.
Session `tra-segment-01`; launch
`screen -dmS tra-segment-01 /bin/zsh tools/run_tra_segment.zsh`.
Check `tail -n 3 working_data/tractable-row-atlas/TRA-segment-01.log`.
Exclusive prefix `working_data/tractable-row-atlas/TRA-segment-01`.
Outputs: words and histogram CSVs, events JSONL, checkpoint JSON and log.
Deterministic; no seed. Ceiling 180 seconds, 64 MiB outputs, 3 GiB RSS.
Flush/fsync and stdout checkpoint every 1.5 seconds at row chunks of 128.
Partial runs retain every completed word and extrema plus source cursor.
Shared manifest: `working_data/tractable-row-atlas/TRA-c01-01-summary.md`.
