# CFOX1/01 — bounded transport calibration

Status: active; original phases 1–3 completed; the bounded phase-4 refinement below is preregistered before its execution.  
Owner: `cr01/CFOX1/01`; [work](../2026-09-23-cr01-CFOX1-01-work.md).  
Source baseline: `b2ebdbb30d6f7d994e985fc1fe9f7d83c03bb55b`.  
Authority: user-assigned CR-01 theory work; standing connected-GPT bounded-code authorization.

## Domain, predicates and limits

1. Exhaust all least cylinder roots `0 <= r < 2**ell` for `1 <= ell <= 16`. Compute the actual shortcut word, weight and endpoint; independently check the affine numerator identity. Locate equal `(ell, weight, endpoint)` fibers with distinct words, especially odd-start and canonical-prefix controls. Store aggregate counts and the first small witnesses, not a large word dump.
2. Exhaust canonical legal words on exactly `(n,u) = (8,5), (13,8), (19,12), (21,13), (22,13)`, using increasing one positions `j_t <= floor(t*n/u)`. For physical depths in `{3,5,8,12}` smaller than `n`, compare full entrance-cylinder Hall to same-grade endpoint-fiber Hall on the odd starts. Use exact floor rational-state ceilings as a diagnostic oracle; these are at least as strong as GC pointwise ceilings, but are NOT the complete signed GC common-placement or PS endpoint system. The exact rational profile supplies no purported integer-cycle witness. Retain the first strictness fixture per case and a constructive entrance assignment plus a failed endpoint-fiber inequality.
3. Fixed analytic-family fixtures and independently checked identities may use integers of at most 4096 bits and at most 10000 evaluations, including the `001`/`100` diamond, odd-start diamonds found in phase 1, cross-factor sum bounds, and the finite-horizon wide-domain survivor construction.

No statistical sampling, paid API, network computation, dependency installation, external model, basin lookup, or extension of this panel. Hard ceilings: 120 seconds total CPU for the series, 256 MiB working data and 1000000 legal words. Stop and preserve partial counters at a limit; do not enlarge domains after a null result.

## Branches

- Strict transport-only separation: retain exact words, ceilings, entrance assignment and offending image fiber; then prove its parameterized mechanism and explicitly audit missing current-baseline/zero coverage.
- No eligible legal strictness: retain exhaustive scoped counts and the small arithmetic controls; conclude only the specified panel/model result, not universal dominance.
- Canonical-prefix same-grade map injective or sparse: retain quantitative counts; investigate the analytic reason or show the mechanism needs selected nonroot phases.
- A formula/check disagrees: preserve the smallest counterexample and halt dependent probes until the lemma is corrected.
- Wide-domain survival: retain a constructive common-horizon assignment and the omitted phase-alignment clause; prove the model-specific depth/cap limitation without claiming an obstruction to all analytic methods.

## Execution and artifacts

Planned source: `code/transport_probe.py` (standard-library Python; exact integers/Fraction only). Planned command, from this directory: `python code/transport_probe.py --out data`.

The connected container executes bounded chunks with progress flushed after every depth and row/depth group; JSONL checkpoints are persisted before continuing. A container session or detached process is used if needed, with stdout/stderr retained locally. Record interpreter, actual command, terminal counters, elapsed CPU and hashes here after execution. No imported ignored repository data are needed.

Planned committed payloads: exact source; compact aggregate/fixture JSON; checkpoint log sufficient to distinguish complete and partial runs. Large exhaustive word lists will not be generated. Any optional artifact not actually produced will be removed from the terminal artifact map rather than described as delivered.

## Executed original phases

- `python code/transport_probe.py --out data`: complete, 131070 cylinder roots, 35058 legal words, 1000 elementary-diamond parameters, 4.529553 CPU seconds. Output `data/transport.json`; progress `data/progress.jsonl`. Same-grade endpoint Hall added no rejection on this exact legal panel. This did NOT evaluate full cross-grade image Hall.
- `python code/repair_check.py data`: complete fixed phase-3 audit, 1000 odd/unit diamond parameters and 1959 inventories over nine cases; 0.027806 CPU seconds. Output `data/repair.json`. It verifies the coupled collision-repair lower bound against each finite exact optimum, including one empty non-merging case. This is author self-check, not independent review.

These commands used the connected container and standard-library Python. Exact source and compact outputs will be committed before the lane returns; at this checkpoint only the preregistration and work are remote. Local stdout logs duplicate the compact checkpoints and will be explicitly classified in the terminal artifact map.

## Phase 4 — exact compressed image-Hall refinement (preregistered)

Theory discriminator, selected BEFORE execution: image domains are initial segments of ternary residue cylinders. Distinct such cylinders are nested or disjoint. Their finite membership atoms, crossed with endpoint-ceiling intervals, give an exact finite capacity-flow model without enumerating the endpoint integers. Filtering input states by `3 ∤ x` removes one ternary child cylinder from each image domain; the same atom construction remains exact.

This is a new proved-model refinement, not a larger row/depth census. Revisit ONLY the 23 row/depth/word instances that passed original entrance Hall (regenerate inside the unchanged five-row panel if needed). Compare (a) original entrance Hall, (b) complete image Hall, (c) entrance Hall with input multiples of three removed, and (d) complete image Hall with that SAME unit filter. Do not attribute a unit-screen rejection to transport. Preserve each instance's exact word, domains, original/unit entrance witnesses when feasible, and any compact Hall-deficient index set with independently counted union size. The floor-state diagnostic remains weaker than the full signed GC/PS system and is not a claimed current-baseline parent survivor.

Source/command: `code/flow_check.py`, `python code/flow_check.py data`; it may import the exact phase-1 source for the unchanged generator and cylinder functions. Validate its atom counts and feasibility against direct endpoint enumeration on these 23 instances and at most six fixed small mixed-grade fixtures, with at most 100000 enumerated endpoints across the validation (not a new integer-root search). Persist `data/flow.json` after every instance. Same total 120-second/256-MiB ceilings apply; no further panel extension.

Branches: strictness exports an actual old-feasible domain assignment plus an exact deficient union; no strictness exports complete scoped counters and the analytic compression/wide-domain limit; any flow/direct discrepancy halts the phase and preserves the first fixture. Neither outcome authorizes a larger search or implies a full-row exclusion. Baseline before this refinement: `7c4892976666ae11c39aa59bd9c13b73961773f3`; intervening changes concern only teammate-owned files and are preserved.
