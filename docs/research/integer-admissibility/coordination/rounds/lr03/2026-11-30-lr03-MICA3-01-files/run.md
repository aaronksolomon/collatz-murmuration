# MICA3 bounded native mechanism check

## Preregistration — 2026-11-30 09:07 -0800

- Authority: Aaron's manual MICA3 invocation; LR03 standing bounded-code allowance.
- Source: LR03 direct at `c6668b193b504d5a14bdbd0b7912527ab82abdc4`, blob `b4da32d3bca1218bb1758b18e05190ccb2255cfc`; frozen LR02 evaluator `lr02-v1`, Git blob `56e62dadf9e3809afb478493cf2896d322008c88`; unchanged `collatz.cycles` and `collatz.word_alignment` from that commit.
- Proposed universal implication tested: on a complete surviving contracting path, if one actual odd visit contributes at least half of the full logarithmic correction, it is among the last two odd sources and the full affine intercept is at most `38/25`. Closure is impossible, and nonclosing shares lie at or below `38/63` or at or above `38/13` according to endpoint direction.
- Domain: every prefix from integer seed 3 through 8192, capped at 512 shortcut steps and terminated before a state at or below two. Test only positive odd count and `3^u < 2^n`. No arbitrary parity words, rotations, substituted least representatives, or future continuations are sampled.
- Predicate: half dominance is checked exactly as `(3*m+1)^2 * 3^u * x >= (3*m)^2 * 2^n * y`, where `m` is the least observed odd source. Every claimed suffix/intercept/share inequality is checked by integers or exact fractions.
- Selection biases: bounded small entrances and prefix windows; no coverage claim for all words, near-critical rows, or long surviving paths. A best value below is only an explanatory contrast in this declared finite panel.
- Preserve: counters, all predicate failures (up to ten, then stop), exact selected seeds/lengths and evaluator records. Select strongest raw-alignment half-dominant witness, longest half-dominant witness, strongest overall alignment contrast, and one half-dominant observed-lift witness if available. Deduplicate by `(seed,length)` while retaining selection reasons.
- Ceiling: 8190 seeds, at most 4,193,280 shortcut transitions, 120 seconds CPU/wall guard, 5 MB owned output. No installation, external service, random source, larger census or automatic extension.
- Favored/adverse/null routes: a failure blocks the theorem and preserves its full request; a nonempty panel provides native branch controls only; no half-dominant or high-alignment cases would close this sampler without implying absence. The proof remains analytic and independently reviewed.
- Command from repository root: `python -u docs/research/integer-admissibility/coordination/rounds/lr03/2026-11-30-lr03-MICA3-01-files/probe.py`; platform execution session with incremental checkpoint JSONL and progress output is the connected-environment detachment equivalent.
- Environment: Python 3.12.14, standard library only. Outputs are exclusive-created and checkpoints flushed after each 512 seeds, including current selected requests.
- LR03 evidence inputs: the probe creates `requests.jsonl`; the unchanged evaluator reads precisely that file and creates `witnesses-01.jsonl`. No LR02 collector or aggregate is used. No frozen finite control census is rerun.

## Outcome

Completed with no extension: 8190 seeds, 443854 shortcut transitions and 363214 eligible prefixes; 51320 were half-dominant. No tested temporal/intercept/share/closure implication failed. All half-dominant cases in this panel descended and had positive raw alignment. The panel is not an all-word proof or a certificate of optimal constants.

Python 3.12.14 completed the panel and four frozen-evaluator records in 2.304 seconds. Platform session `85233` returned exit code zero. Checkpoints were written throughout to `checkpoints.jsonl`; `summary.json` retains selection rules and counters. Exact requests and complete least/observed replay records are `requests.jsonl` and `witnesses-01.jsonl` (four records). No further domain was launched.

Selected explanatory controls: actual `6 -> 5` at 2/1 has root share `1/3`; actual `5673 -> 17` at 121/71 has a dominant last odd source and weak raw alignment; actual lifted `4103 -> 731` at 12/6 survives while its least representative 7 does not; `3643 -> 3644` at 73/46 has approximately 7.81 raw bits and lies outside the half-dominant branch. These are small convergent native controls, not an unbounded counterfamily.

Analytic development during execution strengthened the result beyond the tested fixed ceiling: the arrival argument gives height decay and qualitative uniform length decay within the half-dominant branch. Those are proofs independently reviewed in the primary work; this finite probe does not certify the asymptotic claim.
