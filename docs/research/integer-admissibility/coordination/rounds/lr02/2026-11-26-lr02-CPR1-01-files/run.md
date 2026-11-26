# LR02 setup validation record

Owner CPR1/Codex; setup baseline `668f5368272f7026680874209448ba32c652309b`.
Operation: bounded fixed-fixture validation of the shared evaluator and collection,
not a candidate search. No external models, new literature audits or researcher
invocations. The active research allowance is specified separately in round intake.

Environment: Python 3.12.16 from the existing repository virtual environment,
standard-library-only scripts. No installation. Source dependencies at baseline:

- `collatz/cycles.py`: Git blob `8295b66ac1773c2700456e985a1833ed8fe13f25`.
- `collatz/word_alignment.py`: Git blob `ff5af6a797d56c6e8182ecc01c69b54d6bae902f`.

Inputs: exactly five published/control fixtures from `check_controls.py`, one
explicit lift, one adjacent swap pair, two short native-word fixtures, seed-window
and malformed-input checks, and the elementary fixed 485 cap. No generated search
population, ranking campaign or inferred coverage. Commands terminate after these
fixtures; output is a small JSONL plus check summary. No long job or detachment.

From repo root, with a fresh temporary destination:

```bash
python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/check_controls.py --output /tmp/lr02-final-controls.jsonl
python3 docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/collect.py --output /tmp/lr02-final-collection.jsonl
```

The final fixed fixture return is preserved as `controls.jsonl`, with
`checks.json` as the check summary. Code hash is embedded in every witness;
the source modules above are pinned here. Code formatting/lint is scoped to
these three scripts only. No full repository test suite is selected.

Initial test-draft corrections: the one-bit word `1` is expanding, so the
positive-determinant fixture uses length two; the two-step word from 41 is `10`,
not `11`. Both were fixture expectation mistakes, not empirical discoveries.
Seed/lift type validation now rejects coercion from fractional or Boolean input.
These corrections and formatting precede final frozen fixture generation.

Outcome and final checks are recorded in the setup receipt after completion.
