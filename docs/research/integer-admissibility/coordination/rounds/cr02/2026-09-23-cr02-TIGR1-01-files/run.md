# TIGR1/01 inverse-height cut and R0 witness audit

Owner: `cr02/TIGR1/01`; [work](../2026-09-23-cr02-TIGR1-01-work.md). Status: preregistered before execution. Mathematical target: work Entry 2. Frozen comparator: `CR02-R0` in RABT1/01 Entry 2, source blob `9debbb21d27ee605d63b73c2919be362ffe56fc5`. Code baseline before this record: `545bb957077142f02e2ba8efcb7d8425dc5a440d`. This is bounded exact verification of a symbolic construction, NOT a root/cycle search or an enlarged census.

## Domain, predicates and bounds

Python standard library only, exact integers/Fraction. No dependencies, network services or external models.

1. Local inverse rule: every odd Y in [1,1001] prime to three, a in {0,1}, anchored height h_s in [0,7], predecessor height h in [0,12]. Check equivalence of the displayed modulo-nine rule with a positive odd unit integer predecessor at exponent k=1+a+h-h_s>=1. Check the six exponent-residue table. At most 100,000 local tests.
2. Terminal forcing: x=67+108j, 0<=j<1000. Check exclusion of all predecessor heights 0,1,2 at g=1; check that no two predecessor heights both in [0,3] supply the two exact unit edges with mechanical increments (0,1). At most 20,000 two-edge tests. Also audit the six-class one/two-edge necessary-height table modulo nine, using the same bounded values.
3. Constructed CR02-R0 witness: inspect only rows (65,41), (485,306), (24727,15601), with u<=16000. Calculate the exact analytic row gate u>=192, 19/12<n/u<8/5, 3^u>=15000D. Only a row passing the gate is asserted to instantiate the parameterized S1 construction. Outside-gate rows are recorded as such, not failures or claimed witnesses. Construct the two explicitly prescribed legal profiles with common histogram/rise and peaks at 4 versus 6; no enumeration of legal profiles or integer roots. Select ONE root in the residue class by the closed floor formula, form the exact rational source mixture, and verify every R0 clause or a directly proved sufficient condition for it. Use exact weighted sums/recurrence identities for Green, not a floating-point feasibility solver.

Ceilings: three fixed rows, at most 16000 positions each, no full Collatz trajectories beyond the one-step observation and the three anchored OddNext values. One execution <=45 seconds. Emit and flush one JSONL checkpoint after each completed finite phase and each row; a failure records the full finite witness and halts. Preserve partial output. No scale-up follows a pass or null outcome.

## Outcomes and durable evidence

- Failed algebra or R0 clause: preserve witness, halt affected claims; repair only the defect before another explicitly recorded audit.
- Local equivalences pass and a constructed R0 witness passes: supporting same-author exact audit, not independent review or canonical promotion. Analytic proof remains the claim's basis.
- Row fails the analytic parameter gate: record the exact failed condition, not a false S1 certificate. No replacement-row search.
- Baseline witness is already rejected by an imposed comparator: report this and withdraw strictness for that witness; do not silently weaken R0.

Intended command: `python3 code/inverse_height_audit.py --output data/audit.jsonl` from this directory. Exact source, a compact construction certificate and output will be committed before return. Large integers may be encoded as hexadecimal or represented by exact reproducible formulas plus hashes; no unavailable raw stream will be a premise. The full exponential carrier is represented by its generator and count formula, never enumerated.

No research execution has occurred at this preregistration. Actual environment, terminal counts, hashes and artifact links will be appended after the bounded run.

## First terminal receipt

The above preregistration was committed at `b5abaf66638d992d481f2e5147b33032f459ad85` before execution. Completed in 0.437 seconds using available Python 3.13.5, standard library only (repository target 3.12 was not separately executed). Counts: 69,472 local predecessor tests; 6,012 residue checks; 3,000 one-edge checks; 17,014 two-edge checks; three fixed rows; one fully checked R0 witness; zero discrepancies. Rows (65,41) and (485,306) fail the declared analytic gate and were recorded as outside-gate, not substitute witnesses. No larger run followed.

Executed source `code/inverse_height_audit.py`: Git-blob SHA1 `81ccc97c9b5252c87dd6d603bf46344755cfc848`, SHA256 `d0c300b7e85d21e5f6f015bcd53c4f741e3c50b92bd507954aae1abb39b49e85`. Artifact delivery is pending at this receipt. The compact generator certificate will replace the need to transmit the large rational interpolation fraction; the code regenerates that fraction exactly.

## Phase 4 preregistration — stronger paired height-one S1

This phase is declared BEFORE its execution. Read CFOX1/01 Entry 2 at blob `11cebe452421252ba1e82ea5e1858f9101d1121f`. Reuse its legal height-one source pair and policy (ell,K,M)=(2,3,2). Strengthen only the theorem's row gate to 8192D<=3^u and choose the one root x=31 mod216 in its root interval by a direct floor formula. This is a parameter slice of CR02-R0, not a changed shared revision. The interval width 256*3^u/(6561D)>216 supplies that root. It also has x=31 mod108, so the two-predecessor necessary table forces a height at least two, contradicting this record's H=1.

Inspect ONLY the same three fixed rows above, at most 16000 positions each. Verify both legal vertices, same histogram/rise, exact interpolation and PS hull, every R0 metadata gate, the three anchored states and their OddNext images, both actual two-step segments, and the absence of a two-predecessor integer realization with both heights at most one. Check the symbolic independent-toggle carrier construction by its local admissibility rules and generator, NOT by enumerating its exponential choices. At most three new constructed witnesses; no root scan or long trajectories. Use exact integers/Fraction and standard library only; <=45 seconds; checkpoint each row; preserve failure and stop if any clause fails.

Intended second command: `python3 code/height_one_audit.py --output data/height-one-audit.jsonl`. The same favored/adverse/null dispositions apply. The arithmetic predecessor rule is inherited; the discriminator is strictness against the frozen full R0 witness system, including the exact GC-R7 height-one hull and actual observed segments. No phase-4 execution has occurred at this append.

## Final terminal receipt and artifact map

**Completed; delivery complete.** Phase 4 was preregistered at `2e19d6f1dcfd9ba35ae103ad5ef079dfda40d378` before execution. It completed in 0.367 seconds on the same Python/platform, checking the same three rows: two outside-gate records and one exact height-one R0 witness at (24727,15601), with zero discrepancies. Its root is 154643071, histogram (9127,6474), rise 6474, and its same-record legal family has at least 2^2650 profiles. Both observed two-step segments and all three OddNext images pass; the local two-predecessor realization with H=1 is empty. This is a self-check of S1, not independent review or a row-exclusion run.

| Delivered artifact | Contents |
|---|---|
| [inverse_height_audit.py](code/inverse_height_audit.py) | Exact executed PRE/table and height-two R0 checker |
| [height_one_audit.py](code/height_one_audit.py) | Exact executed paired height-one R0 checker; imports the preceding local module |
| [audit.jsonl](data/audit.jsonl) | Original streamed first-run outcomes, including 95,498 local/table checks |
| [witness-compact.json](data/witness-compact.json) | Exact height-two profile generator, root, interpolation formula, hashes and expected certificate |
| [height-one-audit.jsonl](data/height-one-audit.jsonl) | Original streamed phase-4 outcomes |
| [height-one-witness-24727-15601.json](data/height-one-witness-24727-15601.json) | Exact height-one generator, root, interpolation formula, hashes and expected certificate |
| [inverse-height.md](results/inverse-height.md) | Analytic proofs and complete shared-model/prior comparison; no finite run is a premise |

The first run also generates `data/witness-24727-15601.json` with the full hexadecimal interpolation fraction. That longer generated file is intentionally not committed: the compact certificate supplies its exact generator and fraction formula, and the delivered checker recreates it. Its filename in the preserved JSONL is a local-output event, not a claim that this generated file is tracked. No unavailable input or external raw stream is needed to reproduce either run.

Second executed source: Git-blob SHA1 `d0d5af905c7b64ab596f55034aacf7ebabd1b89d`, SHA256 `9563321609b9d1cd398e2b31225a9ae973627bf575ec7a6483539b7ef6dac60c`. Both fetched GitHub source blob hashes match the executed source bytes. Exact source commits: `0eb7fdf` and `713b9bd`; proof `7317689`; last compact evidence `099a767`. All other paths are untouched. Reproduce to fresh output filenames to avoid appending duplicate run events. No dependency install, external model, root census, full repository test suite or domain enlargement was performed.