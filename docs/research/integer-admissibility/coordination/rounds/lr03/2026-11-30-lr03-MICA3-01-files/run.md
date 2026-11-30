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

## Frozen-byte provenance correction and bounded replay preregistration

ZIRCON3/01 §17, blob `fce6abd1b10fe07698d0bd00495c27a7e40d92cd`,
identified that the recorded evaluator hash is the frozen file plus one trailing
newline. A direct comparison with the three source blobs at the frozen scientific
commit confirms that local materialization added exactly one newline to each
file; no other byte differed. The original records accurately hash the file
actually executed, but descriptions of that execution as byte-identical to the
frozen source were too strong. The original records and published text are retained.

| Source | Frozen Git blob | Frozen SHA256 | Originally executed SHA256 |
|---|---|---|---|
| LR02 `evaluate.py` | `56e62dadf9e3809afb478493cf2896d322008c88` | `944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae` | `0e2cac2905400a8abf641ad1ce64f914e6e4d7ffa75715f009370f6591ddfa5e` |
| `collatz/cycles.py` | `8295b66ac1773c2700456e985a1833ed8fe13f25` | `eee56de0f116a31dab1457b43d40c0d0fde038be6de13ec33212e9674ac7e4dd` | `27eda28d34703e2aa175728e5bef2739bdcc7865ea56de176118e1a972527e7b` |
| `collatz/word_alignment.py` | `ff5af6a797d56c6e8182ecc01c69b54d6bae902f` | `e8e7e17be9ed6597c16218e1ef2898db6bbb2d9d39ba660dc17e8b1a4b850412` | `ef426bdddc1d1bdd9af3601c265ac636d38735ee8ce1c873c743898a1db24852` |

Replay scope: restore the local source mirror to these exact frozen bytes and
evaluate only the four existing requests from `requests.jsonl`. There is no
new seed, word, selection, panel or algorithm. The replay must compare every
record field against `witnesses-01.jsonl`, allowing only the evaluator hash to
change. Any other difference stops acceptance and is reported.

Command from repository root:
`python -u docs/research/integer-admissibility/coordination/rounds/lr03/2026-11-30-lr03-MICA3-01-files/replay.py`.
Ceiling: four requests, 30 seconds, 1 MB new output. Python 3.12.14 and standard
library only, with exclusive output creation. Preserve `witnesses-01.jsonl`;
the preferred byte-exact replay shard is `witnesses-02.jsonl`, with its checks
in `provenance-replay.json`. The explicit LR03 inputs remain these two owned
shards representing the same four requests; do not count their duplicate
observations as eight distinct witnesses or run the LR02-only collector.

### Replay outcome

Passed in 0.042550 seconds, exit code zero. All three local source hashes now
match the frozen blobs exactly. The four replay records differ from their
originals only in `evaluator_sha256`; every request, state, least/observed join,
guard, exact fraction and reported metric is identical. The original shard
SHA256 is `fef1956322b7e492e5c6514d4d58d5686e38f12ece35aeb1f4a8cd73a21079ee`;
the byte-exact replay shard SHA256 is
`db97b14736560153ba300e793db41eb4bc69a2565095adefc15871703162e5b9`.
This repairs provenance without extending the sampled population or changing any
mathematical conclusion or original panel counter.
