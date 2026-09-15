# TRA Alphabet Frontier 01

Date: 2026-09-08. Status: preregistered before frontier evaluation.
Authorization: user's intelligent four-step continuation, TRA-05/E4.
The completed 21-instance panel has no all-proper phase-gain point; its
noncontrol dyadic precisions are already nonproper at zero ternary precision.
This audit settles the intervening first-query alphabet using exact monotonicity.

## Connector And Complete Domain

Retain the complete full-rooted prior, coarse key and G0/G1 gates of
`TRA-coarse-01`. Put, locally,

```math
L=n+u-\lfloor\log_2D\rfloor,\qquad
\beta=\left\lfloor\frac{L-z}{2}\right\rfloor.
```

The word $1^\beta0^z1^{u-\beta}$ has a singleton answer whenever
$b\ge\beta$. If $L-z$ is even, its critical prefix contains the first
$\beta$ ones and all $z$ zeros; the disclosed first $\beta$ ones force
the rest of this prefix. If odd, the critical type overshoots $L$ by one,
forcing its last bit to be one and the intervening $z$ zeros. In both cases
the undisclosed remainder is all ones. Refinement in $c$ preserves the
singleton. On the two rows, $\beta=4,2$.

Every increasing precision refines the physical partition; a nonproper
answer cannot acquire two necklaces/phases in a child. Thus all-answer
properness is a down-set. Test $b=0,1,2,3$ on row 21 and $b=0,1$ on row 22;
for each $b$, scan $c=0,\ldots,u=13$ and stop after the first nonproper
partition. Higher $c$ are covered by refinement; $c>u$ adds no information.
All $b\ge\beta$ are covered by the explicit singleton, not an enumeration.
This covers every nonnegative precision pair of the declared alphabet.

On a first-bad partition, preserve all memberships through the source/key
join and an offending answer. Gates may be skipped there: only proper
predecessor partitions need full G0/G1 evaluation. For each proper partition
record every answer, candidate counts, phase gains relative to its same-$b$
zero-ternary parent, and strongest survivor. Replay type-only outcomes and
the extreme-word cutoffs. No physical word is discarded by the arithmetic
gates. The original near-threshold forecast is already scored; this is an
exact completion, not a second independent confirmation of that forecast.

## Branches

- No proper phase-gain point: complete first-query alphabet no-gain statement
  for the two rows and declared gates, with exact frontier witnesses; no
  unrestricted analytic/reconstruction conclusion.
- Proper phase-gain point: finite nonreconstructive rejection leverage;
  retain all survivors. Before any adaptive run, require a shared candidate
  transport and accumulated-transcript properness connector. A second query
  at a physically decoded offset may use its exact connecting arc, not bits
  inferred only from a hypothetical integer. This is the named next gate.
- Proper all-answer rejection: independent finite certificate replay. The
  known fine-prefix survivors are controls against an implementation that
  invents such a rejection under these relaxed gates.
- First-bad at $c=0$: preserve it; all precisions at this $b$ are inadmissible.
- Cap/discrepancy: preserve completed boundaries and precise current source
  cursor/partition; no claim for its unfinished portion, repair before extension.

## Operation

Tool `tools/probe_tra_frontier.py`, wrapper `tools/run_tra_frontier.zsh`;
deterministic. Reuse the two full-source SHA256 pins from `TRA-coarse-01`.
Also pin its case summary
`815fa0f41e650e4b48cdda63f39b42dbe0bba60742ee3070194844e052927223`
and candidate CSV
`d795fc773b69576023b6a688b772162cf0f77b7c39caa8b2f610212d7e7110ba`;
candidate traces are replayed deterministically, not resampled.

Maximum 84 partition builds over the existing 700,910 source records;
early first-bad stopping is exact. Cap 120 seconds, 64 MiB output, 3 GiB
RSS. Stream source/aggregation cursors, complete answers, first-bad witnesses,
candidate controls, case/frontier summaries and checkpoints at most 1.5
seconds apart. Pin preregistration/tool before evaluation; exclusive prefix
`TRA-frontier-01` in `working_data/tractable-row-atlas/`.

Launch `screen -dmS tra-frontier-01 /bin/zsh tools/run_tra_frontier.zsh`;
status `tail -n 3 working_data/tractable-row-atlas/TRA-frontier-01.log`.
Record in the shared `TRA-c01-01-summary.md`; consolidate with this round's
entrance/order/coarse outcomes, not a separate empirical result.
