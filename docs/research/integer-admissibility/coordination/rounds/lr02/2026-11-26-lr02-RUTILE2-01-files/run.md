# RUTILE2 bounded run record — 2026-11-26

Status: preregistered, before new search. Scope is LR02 discovery, not enumeration or canonical promotion.

## Validation and environment

The exact shared evaluator `evaluate.py` is reconstructed byte-for-byte from GitHub (blob 56e62dadf9e3809afb478493cf2896d322008c88; SHA-256 944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae). The execution container has no GitHub DNS/network; Python 3.13.5 standard library only. The exact `word_alignment.py` blob ff5af6a797d56c6e8182ecc01c69b54d6bae902f and verbatim relevant initial definitions of `cycles.py` (source blob 8295b66ac1773c2700456e985a1833ed8fe13f25) were transcribed into the required checkout layout, with the unused remainder of cycles.py omitted. No change to scoring or replay logic. The locally reproduced five fixed controls have exact Git blob 867546150f315ad42b8e3f5dafe0f6d9bd7fcb15, identical to frozen controls.jsonl, and the regression assertions passed; the transcribed check script has a whitespace/text difference from the source, not claimed byte-identical. These five fixtures are setup, not a candidate search. Use actual shared evaluator output only, with the exact evaluator hash. Codex should reproduce from a normal checkout.

## Domain, prediction, discriminators

Native shortcut words on rows (485,306) and (62,39); fixed seed-window origins 11750041759 and 41/108 respectively. Take the state at anchor offset s and attach two equal-length one-odd inverse motifs `1000...` and `0010...` of length k=3..8, sharing the complete chronological suffix from the anchor. The pair is valid iff its exact inverse entrances are positive integers; require exact row counts, and retain failures of source distinctness/survival separately. This is a narrow, deliberately biased common-future generator, not uniform over words, inverse paths, minima, or low addresses. It favors early merging, and a failure to find a 485 pair cannot rule out other inverse histories. Check whether moving the initial odd by two positions changes correction/root share in the predicted direction without changing recovery; a large common-tail minimum should make the change tiny. Test if sparse reverse count checkpoints from the actual global minimum constrain the incoming additive debt tighter than a uniform odd-source floor (and identify the remaining width). This compares predictive partial information, not a second independent correction cost or a full path reconstruction. The controls are additional calibration, not new examples.

## Command and limits

From repo root: `python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-RUTILE2-01-files/arrival.py --out docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-RUTILE2-01-files`. No packages installed. Use exact shared evaluator to emit selected requests and witnesses-01.jsonl. Seed state generation is limited to 620 steps for ONYX and 100 steps for each short origin; anchor offsets 0..63 for ONYX and 0..15 for each short origin; k=3..8; at most 576 (64+16+16)*6 pair attempts, at most 1152 prefix branches. Stop at 20 seconds wall time (external timeout) and never extend limits automatically. Record per-origin row mismatch, inverse-integrality, survival and distinctness counts; preserve first and last eligible pair per origin (at most 12 witnesses), or one complete non-surviving contrast if no eligible pair exists (within same cap). Keep exact requests and evaluator records, and compute exact Fraction envelopes at reverse checkpoint strides 16, 64 and full prefix for selected witnesses and fixed controls only. No other seed scans, inverse-tree expansion, exhaustive row campaign, or paid work. The five setup fixtures took below one second; the limits are conservative and small.

Checkpoints: after run record actual counters, selected exact evidence and whether the count skeleton resolves the target; publish a useful analytic result regardless of sample outcome. Stop at the preregistered attempt/time/output cap.

## Run 1 result

Completed within external 20 s timeout. 576 pair attempts, 573 row mismatches and three inverse-integrality failures; zero eligible or complete paired records. No witness shard was uploaded for an empty selection. The controls were evaluated at reverse checkpoint strides 16, 64 and full prefix; see work §3. Executed arrival.py Git blob e6758e279eda8a0058c99d667eb25ad732d01cf2 (verified remote). Re-run regenerates exact diagnostics and requests/shard outputs into an empty owned directory after copying the frozen controls into controls-replay.jsonl. Python 3.13.5, exact evaluator unchanged.

## Run 2 preregistration — actual deeper excursions

Motivation: MICA2's board request and SRRA-R7/R8. Instead of expanding the failed one-odd generator, use native sliding windows: detect consecutive hits of weight u at fixed n with interior all strictly above or below u, maximum excursion depth >=2. Prediction to challenge: extending the SRRA-R8 unit-depth monotonic direction from sign of count excursion alone may fail; preserve actual start/end paired windows, exact direction of alignment change and entire intermediate count trace. Compare 485/306 with 62/39, not pooled across rows.

Origins for 485/306: ONYX published seed 9780657630 (offset 14 control), 75128138247 (offset 52 control), source delay-witnesses.json blob 80b0225940949a2a9568ae34bbfbc42c981048dd. For 62/39: 41 and 108 frozen control origins, plus fixed exploratory seeds 871 and 6171 (chosen before search, deliberately nonuniform). For each 485 origin or exploratory small origin inspect offsets 0..96 inclusive (97 windows); for 41,108 offsets 0..16 inclusive (17). Total <=422 inspected windows and <=6*(485+96) native steps (much less for small rows). No expansion, basin census, inverse tree, or new seeds. Select the first eligible deep negative and deep positive excursion for each row (if present), at most four paired excursions/eight exact witness records. If no eligible excursion for a direction, record counts/rejection/failure; retain first incomplete count excursion per row as a summarized failure if relevant. Each paired endpoint must be a complete native least-address window with all states >2 and distinct sources. Retain full parity words and states via shared evaluate_request and source seed+offset; all selected windows are exact same-path pairs, no assumed cyclic seam. Count and endpoint statistics are exact, not an alignment ranking. Wall time 20 s, no packages or external jobs.

Command: from repo root run `timeout 20s python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-RUTILE2-01-files/excursions.py --out docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-RUTILE2-01-files`. Read only current board/peer results for further interpretation. At completion record total attempted windows, return-depth counts, selection, and exact provenance. Stop at limits.


## Run 2 result and exact artifacts

Completed within declared timeout; exactly 422 windows inspected, three eligible deep lower-count excursions, zero eligible deep upper-count excursions. Two pairs (four records) retained under first-eligible selection per row/direction. Counts are counts of complete weight returns between successive row hits; neighboring hits are plateaux, not excursions. No extrapolation outside the fixed origins.

| Seed | Row | Windows | Hits | Plateaux | Lower returns by depth | Upper returns by depth | Final incomplete interval and count range |
|---|---|---:|---:|---:|---|---|---|
| 9780657630 | 485/306 | 97 | 8 | 4 | 1:2 | 1:1 | 14–96, 293–306 |
| 75128138247 | 485/306 | 97 | 16 | 9 | 1:3,6:1 | 1:2 | 74–96, 301–306 |
| 41 | 62/39 | 17 | 1 | 0 | none | none | 0–16, 33–39 |
| 108 | 62/39 | 17 | 2 | 0 | none | 1:1 | 3–16, 34–39 |
| 871 | 62/39 | 97 | 0 | 0 | none | none | no row hit |
| 6171 | 62/39 | 97 | 14 | 7 | 1:2,2:1,7:1 | 1:2 | 95–96, 38–39 |

Selection: seed 75128138247 offsets 16,52 (depth 6); seed 6171 offsets 1,69 (depth 7). The third eligible depth-two lower return is omitted by the selection cap, not rejected for poor alignment. All selected endpoints pass least-address, survival and distinct-source tests. See work §5 for paired prefixes and exact-data interpretation.

- Executed excursions.py blob 659e467a0d074205df7cc85a8862748cdeaa1797 (verified remote).
- requests-excursions.jsonl blob a060aa3fada1e4546b9fe6490fdf021d2bad8f76; witnesses-02.jsonl blob 1b15e7d9989b2e1ef432628cb972cb4d42e6e9ed. Both are exact Python output bytes: connector transfer serialization was independently recreated and matched the actual local Python-output Git blob hash before publication, and remote readback verified both hashes. No alternate scoring/evaluation is asserted.
- The full local excursions.json diagnostic (blob b0bb9db1cae4a476a4db6f681b300c0a98457e3d) is not committed; regenerate via the exact published generator. The selected count traces are reconstructible from the origin/offsets and paired prefixes in work §5. All retained full parity words and state lists are published in the common evaluator shard.

Final review: two noncrossing lower excursions, no repeatability or 485-wide claim. The next targeted crossing cohort is unexecuted. No additional search beyond these two declared budgets.
