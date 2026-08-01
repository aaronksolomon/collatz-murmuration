# Signed Direct-Obstruction Snapshot — Provenance

Date: 2026-07-31

Status: **local provenance companion; not part of the theory-agent
submission**

Theory-facing artifact:
[`negative-direct-obstruction-snapshot-2026-07-31.md`](./negative-direct-obstruction-snapshot-2026-07-31.md)

## Governing Records

- Proved/imported results:
  [`negative-determinant-cycles-results.md`](../negative-determinant-cycles-results.md),
  especially NDC-R7--NDC-R10c.
- Append-only round record:
  [`negative-determinant-cycles-work.md`](../negative-determinant-cycles-work.md),
  Entry 7.
- CTF sign audit:
  [`negative-determinant-ctf-sign-audit.md`](../negative-determinant-ctf-sign-audit.md).
- Theory-result registry:
  [`theory-result-index.md`](../../../theory-result-index.md).

## Finite Census

- Factual summary:
  [`brox_direct_n20_20260731_summary.md`](../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731_summary.md).
- Raw streamed rows:
  [`brox_direct_n20_20260731.csv`](../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731.csv).
- Event stream:
  [`brox_direct_n20_20260731_events.jsonl`](../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731_events.jsonl).
- Checkpoint and metadata:
  [`brox_direct_n20_20260731_checkpoint.json`](../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731_checkpoint.json),
  [`brox_direct_n20_20260731_metadata.json`](../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731_metadata.json).
- Detached log and launcher:
  [`brox_direct_n20_20260731.log`](../../../../../working_data/negative_determinant_cycles/brox_direct_n20_20260731.log),
  [`run_brox_direct_n20_20260731.zsh`](../../../../../working_data/negative_determinant_cycles/run_brox_direct_n20_20260731.zsh).
- Implementation and focused tests:
  [`probe_negative_brox_direct.py`](../../../../../tools/probe_negative_brox_direct.py),
  [`test_probe_negative_brox_direct.py`](../../../../../tests/test_probe_negative_brox_direct.py).

Detached launch:

```bash
screen -dmS neg-brox-20260731 /bin/zsh \
  working_data/negative_determinant_cycles/run_brox_direct_n20_20260731.zsh
```

Underlying command:

```bash
uv run python tools/probe_negative_brox_direct.py \
  --max-length 20 \
  --output-prefix working_data/negative_determinant_cycles/brox_direct_n20_20260731 \
  --heartbeat-seconds 2 \
  --checkpoint-rows 500
```

The detached run completed normally. Focused verification passed:

```text
uv run pytest tests/test_probe_negative_brox_direct.py -v
2 passed

uv run ruff check tests/test_probe_negative_brox_direct.py tools/probe_negative_brox_direct.py
All checks passed!
```

Math-notation checks, offline local-link checks, formatting checks, and
`git diff --check` also passed at packaging time.

## External Mathematical Sources

- Thomas Brox,
  [“Collatz cycles with few descents”](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9229.pdf),
  *Acta Arithmetica* **92** (2000), 181–188,
  DOI 10.4064/aa-92-2-181-188; especially Theorem 1.1, Corollary 1.2,
  Lemma 3.1, and Remark 2.3.
- R. P. Steiner, “A theorem on the Syracuse problem,” in *Proceedings of
  the Seventh Manitoba Conference on Numerical Mathematics and Computing*
  (University of Manitoba, 1977), *Congressus Numerantium* **20**, Utilitas
  Mathematica, 1978, 553–559.
- John L. Simons,
  [“A simple (inductive) proof for the non-existence of 2-cycles of the
  $3x+1$ problem”](https://pure.rug.nl/ws/portalfiles/portal/177946633/A_simple_inductive_proof_for_the_non_existence_of_2_cycles_of_the.pdf),
  *Journal of Number Theory* **123** (2007), 10–17,
  DOI 10.1016/j.jnt.2006.05.011; main theorem and Section 6.
