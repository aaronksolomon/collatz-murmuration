# ONYX3/01 — bounded exact edit-law falsification

Preregistered 2026-11-13, America/Los_Angeles, before implementation execution.
Authority: actual ONYX3 invocation under operational SR03 and the connected-GPT
bounded-computation allowance. Owner: ONYX3. Status: **not run**.

## Question and fixed domain

Can a native forward-orbit oracle falsify the proposed one-swap transport law,
or the equal-count merging criterion and its minimal-edit/span claims?
The proofs remain analytic; this is bounded validation, not a discovery census
or evidence for a universal precision limit.

1. For every chronological binary word of length 2 through 10, exchange each
   occurrence `01` with `10`. Use the least positive native entrances and each
   independently shifted by zero or one full source modulus. Verify the exact
   transport/return equations, valuations and integer spacing bounds against
   direct native iteration. This tests all four lift pairs per oriented edge.
2. For every unordered pair of distinct binary middles of equal length 1 through
   8 and equal weight, retain adjacent-transposition distance at most 3. Compare
   the middle numerator difference with the divisibility criterion after each
   prefix of length 0 through 3. For divisible pairs, construct the two positive
   native witnesses using the shared-lift rule and each suffix in
   `['', '0', '1', '01', '10', '11']`. Directly iterate both paths. Check the
   claimed minimum distance (2 at prefix weight zero, 3 otherwise) and the
   distance-three changed-bit span at least `3**k + 3`. No inference about
   excluded lengths, generic populations or optimal quality is authorized.
3. Fixed symbolic-family instances only: prefix `1**k`, `0 <= k <= 4`, with
   the distance-three family at odd positions `(0,3**k)` and `(1,3**k+2)`;
   and one-odd transport lengths `1 <= r <= 2*3**k`. Check the exact divisibility
   minimum, positive native realizations at the minimum, and the fixed paths
   starting at 4/5 and 51/49. The common suffix choices are the same as above.

The source class is determined by the standard affine formula; the validation
oracle iterates the actual map and compares every source parity independently.
All arithmetic is Python integer arithmetic. No random seed, float-based
predicate, external theorem implementation, new dependency, Lean or network job.

## Execution and preservation

Exact command from repository root:

```bash
timeout 30s python -u docs/research/integer-admissibility/coordination/rounds/sr03/2026-11-13-sr03-ONYX3-01-files/verify_edit_laws.py
```

Use the platform execution-session equivalent of a detached monitored run;
redirect its transcript to `run.log` in this same owned artifact directory.
Ceilings: one CPU process, 30 seconds wall time, 128 MiB target memory, no
parallel workers. The script writes flushed JSONL checkpoints after each word
length / middle length, and a flushed witness CSV when a new representative
`(prefix weight, middle length, distance)` class is attained. Partial failures,
interrupts and assertion inputs are preserved. Do not enlarge this domain
automatically on any outcome.

Artifacts: `verify_edit_laws.py`, `checks.jsonl`, `witnesses.csv`, `run.log`.
The script itself specifies all inputs and the finite domain; its final event
records Python identity and counters. SHA-256 fingerprints and the execution
outcome will be appended after completion. All named artifacts will be published
under this directory before the actual return.

## Outcome routing

- **Adverse:** a native-path or inequality failure stops the run, preserves
  both words and states, and restricts the affected analytic claim.
- **Expected:** no failure, with radius-two coalescence at zero prefix weight
  and radius-three coalescence at positive prefix weight. This supports only
  implementation and finite interface validation; proofs carry the theorem.
- **Null:** no coalescence in a finite stratum is reported without extrapolating
  to larger middle spans. The exact symbolic family is the positive control.
- **Invalid:** source or oracle disagreement is an implementation/model error,
  not a mathematical obstruction; repair only that implementation within the
  same preregistered domain and record any rerun.

No raw external data or third-party PDFs are required. No canonical code, ledger,
index or result file is modified; the local SR03 ownership rule governs this run.
