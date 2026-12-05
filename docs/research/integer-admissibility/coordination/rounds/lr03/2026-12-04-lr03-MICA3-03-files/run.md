# MICA3/03 finite control

## Preregistration, 2026-12-04, America/Los_Angeles

The boundary-exponent construction predicts the two shifted boundaries 392 and 243 at k=5, j=3, A=49. Its forward steps appear to join at m=31 through the same 661 → 992 connector used in MICA3/02 §7.2, with a changed original entrance. Test the finite claim that one complete critical parent survives a small positive band at these parameters. The analytic Subspace Theorem argument does not use this example. This is a hand-selected positive control discovered before execution. It supplies no frequency or asymptotic estimate.

Use the unchanged LR02 evaluator (SHA256 `944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae`) and pinned package dependencies from main at `6dfa19f9e1ace20065fac69a08861e64e054181d`. One request only: seed 391, length 15, expected row (15,9), original phase, zero offset. Expect 391,587,881,1322,661,992,496,248,124,62,31,47,71,107,161,242. Check all states, first arrival, source and endpoint distinctness, survival, actual lift, root share, contraction, indexed minimum correction ≥ one third, and band [1/32,63/32], with exact rational arithmetic. An arithmetic mismatch or unsuccessful join retracts the example only. Stop after this request, record failures, do not select another seed. No search or external model call.

Local standard-library Python 3.12, 15 supplied transitions, at most one separate least-address replay, 30 seconds per invocation, 100 KiB output limit. Use the evaluator CLI from the repo root with this directory's requests.jsonl and --output witnesses-01.jsonl. Verification can replay the same request once. The only input is this directory's requests.jsonl; collection includes its explicitly named witnesses-01.jsonl. No collector or prior-cohort rerun.

## Outcome

Preregistration commit `a184ef3adce0326365aa01508eb736db3a45f8dd`. Python 3.12.16; the pinned evaluator hash matched before running. CLI and the independent exact-field checks below both exited 0 within the 30-second timeout. One selected window, 15 transitions, lift zero, all 16 states distinct, zero mismatches. The complete JSONL output is 1633 UTF-8 bytes. No other windows were evaluated. Raw bits 0.06748258078058789 are a display of the exact error 4882432/5116235.

```bash
python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py docs/research/integer-admissibility/coordination/rounds/lr03/2026-12-04-lr03-MICA3-03-files/requests.jsonl --output docs/research/integer-admissibility/coordination/rounds/lr03/2026-12-04-lr03-MICA3-03-files/witnesses-01.jsonl
python3 - docs/research/integer-admissibility/coordination/rounds/lr03/2026-12-04-lr03-MICA3-03-files/witnesses-01.jsonl <<'PY'
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from math import log2

record = json.loads(Path(sys.argv[1]).read_text())
actual = record['least']
def ratio(key):
    entry = actual[key]
    return F(int(entry['numerator']), int(entry['denominator']))
states = list(map(int, actual['states']))
assert states == [391,587,881,1322,661,992,496,248,124,62,31,47,71,107,161,242]
assert len(set(states)) == 16 and min(states) == 31 and states.index(31) == 10
assert actual['full_native_join'] and actual['survives_above_two']
assert actual['source_distinct'] and actual['odd_source_distinct']
assert (actual['start'], actual['least_positive_address'], actual['lift']) == ('391', '391', '0')
assert (actual['n'], actual['u'], actual['word']) == (15, 9, '111010000011111')
assert ratio('theta') == F(19683,32768) and not actual['exact_closure']
assert ratio('correction_product') == F(7929856,7696053) < F(94,93)**3
assert F(1,32) < ratio('root_share') == F(233803,5116235) < 1
assert ratio('root_relative_error') == F(4882432,5116235)
print('All checks passed. Raw bits:', -log2(ratio('root_relative_error')))
PY
```

The evaluator requires a fresh output path when reproducing. [Request](requests.jsonl) · [official witness](witnesses-01.jsonl).
