# TIGR1/01 bounded affine-cycle checks

Status: preregistered before execution. Owner `cr01/TIGR1/01`; parent [work file](../2026-09-23-cr01-TIGR1-01-work.md). Baseline `77be1aec2deb98cabd2bd5d0ee035a4d0c985ea2`; candidate statements are work Entry 2. Authorization: assigned CR-01 theory plus standing connected-GPT bounded-code permission. This is a formal affine-transport check, NOT a search for actual Collatz cycles or a replay of canonical certificates.

## Domain and predicates

Use exact Python integer arithmetic, standard library only.

1. For consecutive states `0,...,d-1`, `2 <= d <= 8`, enumerate every cyclic ordering fixing the first state at zero. Coefficient pairs `(A,B)` are `(1,2),(2,3),(7,8),(27,32),(243,256),(99,100)`. Compute labels `B*y-A*x`. Check J1, J2, J3, the exact centered-square identity V1, and the integer tour/variance bounds V2. Record minimum label width and attaining ordering, minimum squared-jump energy, and equality cases.
2. Gapped states: all subsets of `{0,...,8}` containing zero, size `2 <= d <= 6`; enumerate every cyclic ordering fixing zero. Use `(A,B)=(7,8)` and the same predicates. These controls check the rank-to-lattice transfer rather than only the equality family.
3. One explicit parent-hull witness construction, if the analytic derivation is ready: on a supplied positive coprime row with fixed `P=11`, `V=10`, construct a finite affine cycle using consecutive states in the CRT class `7 mod 12`. Check boundary congruences, exact mechanical/minimum hull, and every label/target. At most three rows and at most 1,000 states per witness. These are hull witnesses, never represented as legal parity words realizing their middle targets.

Ceilings: at most 300,000 cycle/coefficient checks; no dependencies, network, external services or models; no domain enlargement. Each tool execution has a 45-second ceiling. Progress/compact evidence are written at each completed coefficient/dimension batch and flushed, so interruption leaves a readable partial checkpoint. If a check fails, save the complete coefficient/state/order/label witness and stop; do not launch subsequent phases. Any unexpected predicate ambiguity pauses that phase.

## Outcome branches and evidence

- Counterexample: preserve the full witness and repair only the failed claim; no affected promotion.
- All checks pass: evidence is a bounded author self-check only; the analytic proofs remain the basis of candidate claims and require independent review.
- Extremal width is lower than a hoped-for stronger threshold: preserve its cycle and report the exact scope; no extrapolation from finite minima.
- Parent-hull construction passes: preserve actual row, legal hull and integer seam values, with the missing exact middle-spectrum membership explicit. Failure exports the failed inequality, not an alleged cycle exclusion.

Intended command: `python3 code/cycle_audit.py --output data/cycle-audit.jsonl` from this directory. The exact source and completed evidence will be committed before return. The script will log Python/platform identity and terminal counters; no unavailable local raw stream is a premise. `data/cycle-audit.jsonl` is append-only per batch, with a final terminal record when complete. Any separately used parent-hull checker and its compact witness will be linked here after it exists.

No computation has run at this preregistration commit. Actual environment, counters, hashes, outcome and delivered artifact links will be appended after execution.

## Checkpoint and bounded continuation, before the next execution

The first checker completed 44,278 cycle/coefficient checks with zero discrepancies. Its source is retained unchanged as `code/cycle_audit.py`. The independently derived stronger motif proof is now in [cycle-kernel.md](results/cycle-kernel.md), commit `2fc094e602d7570ad384badc7d000868e89fd638`.

Continuation uses the SAME coefficient/state domain, with no enlargement: `code/cycle_audit_v2.py` additionally checks the length-four and length-five span inequalities and the full six-motif classification. Expected checks remain 44,278, cumulative 88,556, below the original ceiling. This is an author regression, not an independent implementation.

Phase 3 now has an explicit analytic construction: H1's zigzag states and CRT translation. Use the single calibration row `(n,u)=(485,306)` and at most three periods selected from `4,5,1000`, provided its exact fitting inequality passes. The general H1 theorem has `u>=400`; this smaller calibration is admitted ONLY by checking its exact hull-fitting inequality, not by claiming it satisfies that gate. Code `parent_hull.py` checks every edge, every cut congruence, positivity, the real root cap, exact middle-hull membership and the variance/width formulas. It may also compute the first prescribed block's actual `n` shortcut steps to exhibit the missing exact middle attainment; this bounded one-block check is diagnostic only, not a basin search or a full-row exclusion.

Commands: `python3 code/cycle_audit_v2.py --output data/cycle-audit-v2.jsonl`; `python3 code/parent_hull.py --output data/parent-hull.jsonl`. Failure preserves the exact case before stopping. Raw per-batch streams remain local until the final artifact map is recorded; a compact transported summary plus the complete checkers is sufficient to reproduce every reported count and witness. No claim depends on an unavailable raw stream.

## Terminal record — completed and evidence delivered

**Status: complete.** Initial and extended audits each checked 44,278 formal cycles (35,478 consecutive-state/coefficient cases and 8,800 gapped-state cases). Total 88,556 cycle/coefficient checks, zero predicate discrepancies. The second audit includes the six-motif classification. It is a same-author regression, not independent verification.

The parent-hull checker completed three witnesses on `(485,306)`, of periods `4,5,1000`: 1,009 exact edge checks, zero discrepancies. Their root intervals are respectively `24679..24715`, `24691..24739`, and `24679..36667`, all in the fixed CRT class modulo 12 and below the actual root cap `72058`. Every edge satisfies the two integer boundary conditions, its full numerator is inside the fixed `11`/`10` carrier's exact attained hull, and its middle target is an integer inside the middle hull. The variance bound is attained exactly.

The direct fitting inequality, not the coarse theorem gate, licenses these examples: `u=306<400`, and the period-1000 witness also has `1000>A/D`. The actual first 485-step trajectory from `24679` ends at `1` with 249 odd steps, not the prescribed endpoint `24703` with the required grade 306. From `24691` it ends at `1` with 238 odd steps. These diagnostic mismatches exhibit the missing middle attainment; they do not exclude the complete row.

Environment: Python `3.13.5 (main, Jul 15 2026, 20:25:40) [GCC 14.2.0]`, Linux `6.18.44-x86_64-with-glibc2.41`; standard library only. Each run completed within its 45-second tool ceiling. Batch records were flushed during execution. No interrupted, unresolved or overflow case occurred. No further search was launched.

**Delivered artifacts:** [initial checker](code/cycle_audit.py), [extended checker](code/cycle_audit_v2.py), [parent-hull checker](code/parent_hull.py), [compact evidence](data/audit.json), [candidate proofs](results/cycle-kernel.md). The compact evidence records every coefficient/period minimum, exact witness reconstruction parameters, source hashes and raw-stream hashes. All three committed source Git blob IDs were compared against the exact executed bytes and matched: `60015be3b620171bbf5b8553bfaa2cb32725d369`, `4ed4a1a3c0e62dadbf088d3467b83ddaabbfb649`, `b66f7c21e9d4cd1c0dd64d803c72ce0830c770f8`.

Raw per-batch JSONL/log streams are local-only supporting records; the earlier paths are output arguments, not promises that raw streams are committed. The transported compact evidence and complete checkers regenerate all reported cases, including full large-integer labels and the actual diagnostic parity word. No analytic claim uses unavailable raw evidence. Output files are opened exclusively, so use fresh paths when reproducing.

Delivery commits: proofs `2fc094e602d7570ad384badc7d000868e89fd638`; initial source `ae07c4c6fa7dbf3a73df6681c81eedd30f2ce029`; extended source `dd58c2b99e80e0e2d3fbc377e250b53229a18f21`; hull source `e17865ff20ea2e2c3eca47e6268ce7aa76380329`; evidence `5528890ca9fab68af782e959e788d1c747d5ef55`. The initial preregistration was `0f8590e2604c1cf09c3384e4d308f9df2ea74a4a`; the continuation was recorded before execution in `80d758a078fc29262a696162fc8bb61405de76bb`.
