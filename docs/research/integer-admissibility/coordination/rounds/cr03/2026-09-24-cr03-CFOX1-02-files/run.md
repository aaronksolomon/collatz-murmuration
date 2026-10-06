# CFOX1 CR-03 — bounded four-source construction check

Status: preregistered locally before execution. Publication blocked; see [work](../2026-09-24-cr03-CFOX1-02-work.md). Shared model: CR03-R0, RABT1 Entry 2, initially inspected blob c2def7037eb14af137ecbab37418a8b5ce92b75e. No later revision silently imported.

## Exact domain / predicate

Exactly rows (65,41), (485,306), (24727,15601). Test at most four transfer lengths floor(u/q), q in {32,24,20,16}. Four-corner legal family: fixed initial rise from zero to height three, one interior two-rise island from height one to three, two falling corridors, terminal gap one. Complete rise R=5, H=3, c0=3. Each transfer changes equal-length blocks in the two corridors at the same adjacent height pair, preserving the complete histogram and rise locations.

Choose the first interior mechanical 0110 pattern at or after floor(u/2). Choose the four transfer-block starts by extrema of normalized floating-point kernel block sums in four disjoint temporal windows. Floating point selects candidates ONLY; all eventual geometry, root/interior-anchor moments, coefficients, clauses and rejections use exact integers/Fraction. Failure of the selection to produce the desired signs is an ordinary failed recipe, never proof of absence.

At each recipe test the nearest five members of each of two root CRT classes to the central root, then the nearest five members of each of two interior-anchor CRT classes in a vertical slice. This is a maximum of 100 root/anchor pairs per recipe, not a full root/word census. Stop after the first exact survivor on a row. For candidates retained by exact square-intersection inequalities, verify all original anchors, observed factors/endpoints, both injections, predecessor support (using a common legal supporting height), successor source alignment and joint residual inventory/rise screens, full same-record corner legality/histogram, PS window and metadata gates. Preserve the first failed clause and geometric widths otherwise.

## Limits / branches

Maximum 120 CPU seconds, 512 MiB memory, 12 recipes, 1200 candidate pairs, 400000 cyclic recurrence checks; no packages/network/API/models, no repository full tests. Standard library only. Stream each recipe and persist JSONL/receipt before the next. An exception or resource limit preserves partial counters and stops. No panel enlargement after failure.

Survivor -> exact recipe, common source and clause receipt; prove the parameterized mechanism or retain as a finite witness. Failure -> precise first rejecting clause or insufficient vertical/root lattice width; no blanket emptiness claim. Outside geometry -> mark control ineligible. No numerical outcome promotes a theorem.

## Execution / artifacts

Planned source code/four_source.py, command `python code/four_source.py --out data`. Planned output data/receipt.json and data/progress.jsonl, sufficient to regenerate exact coefficients from integer recipe data. Full large numerators can be regenerated rather than dumped; hashes are not proof. Terminal counters, environment, actual artifacts and status appended after execution.

## Completed first run / contribution-path reconciliation

The first run completed locally: 9 recipes, 1 candidate integer pair, 67300 corner recurrence checks, 15601 common Green checks, one survivor, zero certificate discrepancies; CPU 14.916831969 s, peak RSS 96428 KiB, Python 3.13.5. Geometry-ineligible or unhit rounding recipes are not exclusions. Source/evidence bytes are retained. A later main read revealed an already returned CFOX1/01; before delivery this UNPUBLISHED local pair was assigned CFOX1/02. This changes no executed code or evidence, and does not rewrite the remote /01.

## Fixed-receipt arithmetic verification — before execution

Replay ONLY the delivered successful recipe (24727,15601), s=7802, d=487, block starts (354,6781,10771,12324), x=57888895 and middle state=212697263. Independently form the root and rotated middle numerators by DIRECT SUMMATION rather than the first checker's Horner/odd-state recurrence. Recover exact mixing coefficients and positivity. Verify recorded corner hashes, local-state values from saved evidence, exact next-generation failure, and the omitted DX-R1 global factor gate. This is fixed-certificate validation, not a new search or enlarged row panel. Standard library; at most 150000 additional sum terms, 45 CPU seconds; keep the same 512 MiB memory ceiling. Output `data/fixed-audit.json` and source `code/fixed_audit.py`. No new parameter scan or theory extrapolation is authorized by this validation.

## Terminal validation / actual delivery

Status: completed, both locally executed paths. The fixed direct-sum audit passed all checks:140409 sum terms, CPU5.177159060 seconds, peak RSS93980 KiB. First-run counters are above; total observed CPU across the two independent arithmetic implementations was20.093991029 seconds. The direct-sum implementation is by the same author, not independent scientific review. No domain enlargement followed.

Actual artifacts: `code/four_source.py`, `code/fixed_audit.py`, `data/receipt.json`, `data/progress.jsonl`, `data/fixed-audit.json`, `stdout.log`, `fixed-audit.log`, and `results/two-corridor-boundary.md`. All are in the delivered local pair. The two source files passed Python syntax compilation. The temporary process.pid and generated bytecode are not included in the integration patch.

Source and deterministic evidence SHA-256 values:

- `fixed_audit.py`: `86a95def5ae5727ff7a3587e49838371bb0fb453bcf59194572758ab534f8df1`
- `four_source.py`: `80cea20096875ba7d86f45a8e6f7727adf9263e39a74cad201b23d46e55dc900`
- `fixed-audit.json`: `f97265dd4eeec116f0a80d745e7589263f9631541585824345cb87d79738ff64`
- `progress.jsonl`: `29496b311f89681689a4fff58c600f0ca87a700f8eed6aad3844657bcdb493d5`
- `receipt.json`: `9530a61a5480cb6f26399242a3cd1ae30c877b2f3e2809888de3621c9439f976`

Publication: NOT pushed. The exposed connector has no write action and the direct Git route failed. A new-file patch is supplied for normal Codex integration after review; it edits no existing /01 or canonical file.
