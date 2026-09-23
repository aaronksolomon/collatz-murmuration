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
